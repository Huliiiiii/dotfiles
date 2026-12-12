{
  description = "Home Manager configuration of Huliiiiii";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
    home-manager = {
      url = "github:nix-community/home-manager";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    fenix = {
      url = "github:nix-community/fenix";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    llm-agents.url = "github:numtide/llm-agents.nix";
    wakatime-ls = {
      url = "github:mrnossiom/wakatime-ls";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    helix-flake = {
      url = "github:mattwparas/helix/steel-event-system";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    steel = {
      url = "github:mattwparas/steel";
      inputs.nixpkgs.follows = "nixpkgs";
      inputs.systems.url = "github:nix-systems/x86_64-linux";
    };
    delta-ai = {
      url = "github:zed-industries/delta-nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs =
    inputs@{
      nixpkgs,
      home-manager,
      ...
    }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs {
        inherit system;
        overlays = [
          inputs.fenix.overlays.default
          inputs.llm-agents.overlays.shared-nixpkgs
          (
            final: prev:
            let
              getPkg = src: name: src.packages.${prev.stdenv.hostPlatform.system}.${name};
            in
            {
              codex = prev.callPackage ./packages/codex.nix { };
              opencode = prev.llm-agents.opencode;
              codex-acp = prev.llm-agents.codex-acp.override { inherit (final) codex; };
              wakatime-ls = getPkg inputs.wakatime-ls "default";
              helix = import ./packages/helix.nix {
                helix = getPkg inputs.helix-flake "default";
              };
              steel = getPkg inputs.steel "default";
            }
          )
        ];
        config.allowUnfree = true;
      };

      singBoxModule = { pkgs, ... }: {
        systemd.user.services.sing-box = {
          Unit = {
            Description = "sing-box proxy";
            After = [ "network.target" ];
          };

          Service = {
            ExecStart = "${pkgs.sing-box}/bin/sing-box run -c %h/.config/sing-box/config.json";
            Restart = "always";
          };
          Install = {
            WantedBy = [ "default.target" ];
          };
        };
      };
    in
    {
      checks.${system} = nixpkgs.lib.mapAttrs (
        _: home: home.activationPackage
      ) inputs.self.homeConfigurations;

      homeConfigurations."huli@huli-panasonic" = home-manager.lib.homeManagerConfiguration {
        inherit pkgs;
        modules = [
          ./home.nix
          singBoxModule
          (_: {
            home.username = "huli";
            home.homeDirectory = "/home/huli";
          })
        ];
      };
      homeConfigurations."root@huli-panasonic" = home-manager.lib.homeManagerConfiguration {
        inherit pkgs;
        modules = [
          ./home.nix
          singBoxModule
          (_: {
            home.username = "root";
            home.homeDirectory = "/home/root";
          })
        ];
      };
      homeConfigurations."Huliiiiii@pca-workstation" = home-manager.lib.homeManagerConfiguration {
        inherit pkgs;
        extraSpecialArgs = { inherit inputs; };
        modules = [
          ./machine/pca-workstation.nix
          ./home.nix
        ];
      };
    };
  nixConfig = {
    extra-substituters = [ "https://cache.numtide.com" ];
    extra-trusted-public-keys = [ "niks3.numtide.com-1:DTx8wZduET09hRmMtKdQDxNNthLQETkc/yaX7M4qK0g=" ];
  };
}
