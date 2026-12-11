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
    zed-extensions.url = "github:DuskSystems/nix-zed-extensions";
  };

  outputs =
    inputs@{
      nixpkgs,
      home-manager,
      ...
    }:
    let
      pkgs = import nixpkgs {

        system = "x86_64-linux";
        overlays = [
          inputs.fenix.overlays.default
          inputs.helix-flake.overlays.default
          inputs.llm-agents.overlays.shared-nixpkgs
          (
            final: prev:
            let
              getPkg = src: name: src.packages.${prev.stdenv.hostPlatform.system}.${name};
            in
            {
              codex = prev.callPackage ./codex.nix { };
              opencode = prev.llm-agents.opencode;
              codex-acp = prev.llm-agents.codex-acp.override { inherit (final) codex; };
              wakatime-ls = getPkg inputs.wakatime-ls "default";
              helix =
                (inputs.helix-flake.packages.${pkgs.stdenv.hostPlatform.system}.default.override {
                  grammarOverlays = [
                    (_: prev: {
                      perl = prev.perl.overrideAttrs (oldAttrs: {
                        postPatch = (oldAttrs.postPatch or "") + ''
                          substituteInPlace src/bsearch.c \
                            --replace-fail 'void *bsearch(' 'static void *tsp_bsearch('
                          substituteInPlace src/tsp_unicode.h \
                            --replace-fail 'bsearch(' 'tsp_bsearch('
                        '';
                      });
                    })
                  ];
                }).overrideAttrs
                  (oldAttrs: {
                    cargoBuildFlags = (oldAttrs.cargoBuildFlags or [ ]) ++ [
                      "--features"
                      "steel"
                    ];
                  });
              steel = getPkg inputs.steel "default";
            }
          )
        ];
        config.allowUnfree = true;
      };

      baseTools = with pkgs; [
        bat
        bottom
        cachix
        cargo-binstall
        cargo-update
        delta
        difftastic
        dotter
        dust
        fastfetch
        fd
        fzf
        gh
        git
        helix
        hyperfine
        jq
        just-lsp
        kdlfmt
        lazygit
        mergiraf
        ripgrep
        steel
        systemd-manager-tui
        uv
        wakatime-cli
        wget
        yazi
        zellij
        zoxide
      ];
      buildTools = with pkgs; [
        sccache
      ];
      linkers = with pkgs; [
        mold
        wild-unwrapped
      ];
      rustTools = with pkgs; [
        cargo-expand
        # cargo-semver-checks
      ];
      llmTools = with pkgs; [
        claude-code
        codex
        opencode
        codex-acp
        github-copilot-cli
      ];
      baseLs = with pkgs; [
        marksman
        nil
        nixd
        nixfmt
        prettier
        taplo
        tombi
        wakatime-ls
        typos-lsp
        vscode-json-languageserver
      ];
      tsTools = with pkgs; [
        emmet-ls
        oxfmt
        oxlint
        pnpm
        tailwindcss-language-server
        vtsls
      ];
      dockerTools = with pkgs; [
        docker-language-server
        dockerfile-language-server
        dockerfmt
      ];
      pythonTools = with pkgs; [
        ty
        ruff
      ];

      defaultPkgs = baseTools ++ buildTools ++ baseLs ++ llmTools;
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
      commonModules = [
        ./home.nix
      ];
    in
    {
      homeConfigurations."huli@huli-panasonic" = home-manager.lib.homeManagerConfiguration {
        inherit pkgs;
        modules = commonModules ++ [
          singBoxModule
          (_: {
            home.username = "huli";
            home.homeDirectory = "/home/huli";
            home.packages = defaultPkgs;
          })
        ];
      };
      homeConfigurations."root@huli-panasonic" = home-manager.lib.homeManagerConfiguration {
        inherit pkgs;
        modules = commonModules ++ [
          singBoxModule
          (_: {
            home.username = "root";
            home.homeDirectory = "/home/root";
            home.packages = defaultPkgs;
          })
        ];
      };
      homeConfigurations."Huliiiiii@pca-workstation" = home-manager.lib.homeManagerConfiguration {
        inherit pkgs;
        modules = commonModules ++ [
          inputs.zed-extensions.homeManagerModules.default
          (
            {
              config,
              lib,
              pkgs,
              ...
            }:
            let
              proxyExports = ''
                export HTTP_PROXY="http://127.0.0.1:7891"
                export HTTPS_PROXY="$HTTP_PROXY"
                export http_proxy="$HTTP_PROXY"
                export https_proxy="$HTTPS_PROXY"

                export NO_PROXY="127.0.0.1,localhost,::1"
                export no_proxy="$NO_PROXY"
              '';
              runnerPath = [
                "${config.home.homeDirectory}/.local/bin"
                "${config.home.homeDirectory}/.local/share/pnpm"
                "${config.home.homeDirectory}/.cargo/bin"
                "${config.home.homeDirectory}/.nix-profile/bin"
                "/run/wrappers/bin"
                "/run/current-system/sw/bin"
              ];
              zedDelta = inputs.delta-ai.packages.${pkgs.stdenv.hostPlatform.system}.default;
              zedExtensions =
                inputs.zed-extensions.legacyPackages.${pkgs.stdenv.hostPlatform.system}.zed-extensions;
            in
            {
              home.username = "Huliiiiii";
              home.homeDirectory = "/home/Huliiiiii";
              home.packages =
                defaultPkgs
                ++ tsTools
                ++ rustTools
                ++ dockerTools
                ++ pythonTools
                ++ linkers
                ++ [
                  (pkgs.fenix.complete.withComponents [
                    "cargo"
                    "clippy"
                    "rust-src"
                    "rustc"
                    "rustfmt"
                  ])
                ]
                ++ (with pkgs; [
                  podman-compose
                  clang
                  podman-tui
                  racket
                  nodejs
                  bun
                  pkg-config
                  rust-analyzer-nightly
                  llm-agents.agent-browser
                  nethogs
                  yarn-berry_4
                  sing-box
                ]);
              systemd.user.services."cachix-watch-store-huliiiiii" = {
                Unit = {
                  Description = "Cachix watch-store (huliiiiii)";
                  Wants = [ "network-online.target" ];
                  After = [ "network-online.target" ];
                };

                Service = {
                  ExecStart = "${pkgs.cachix}/bin/cachix watch-store huliiiiii";
                  Restart = "always";
                  RestartSec = 2;
                };

                Install = {
                  WantedBy = [ "default.target" ];
                };
              };
              home.file.".local/bin/codex" = {
                executable = true;

                text = ''
                  #!${pkgs.runtimeShell}

                  ${proxyExports}
                  exec ${config.programs.codex.package}/bin/codex "$@"
                '';
              };
              home.file.".local/bin/delta-ai" = {
                executable = true;

                text = ''
                  #!${pkgs.runtimeShell}

                  ${proxyExports}
                  exec ${zedDelta}/bin/delta "$@"
                '';
              };
              xdg.configFile."systemd/user/delta-ai-runner.service".force = true;
              systemd.user.services.delta-ai-runner = {
                Unit = {
                  Description = "Delta personal runner";
                };
                Service = {
                  ExecStart = "${config.home.homeDirectory}/.local/bin/delta-ai runner serve --name pca";
                  Environment = [ "PATH=${lib.concatStringsSep ":" runnerPath}" ];
                  Restart = "on-failure";
                  RestartSec = 30;
                };
                Install.WantedBy = [ "default.target" ];
              };
              programs.zed-editor-extensions = {
                enable = true;
                packages = with zedExtensions; [
                  # dockerfile
                  emmet
                  html
                  just
                  lua
                  nix
                  oxc
                  tsgo
                ];
              };
            }
          )
        ];
      };

    };
  nixConfig = {
    extra-substituters = [ "https://cache.numtide.com" ];
    extra-trusted-public-keys = [ "niks3.numtide.com-1:DTx8wZduET09hRmMtKdQDxNNthLQETkc/yaX7M4qK0g=" ];
  };
}
