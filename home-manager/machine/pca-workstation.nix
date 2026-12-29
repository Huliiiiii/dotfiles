{
  config,
  inputs,
  lib,
  pkgs,
  ...
}:
let
  rust = pkgs.fenix.complete.withComponents [
    "cargo"
    "clippy"
    "rust-src"
    "rustc"
    "rustfmt"
  ];
in
{
  home.username = "Huliiiiii";
  home.homeDirectory = "/home/Huliiiiii";

  home.packages = with pkgs; [
    # JS World
    oxfmt
    oxlint
    pnpm
    yarn-berry_4
    nodejs

    # Rust
    rust
    rust-analyzer-nightly
    cargo-expand
    # cargo-semver-checks

    (stdenvNoCC.mkDerivation (finalAttrs: {
      pname = "subrosa";
      version = "0.3.0";
      src = fetchurl {
        url = "https://github.com/rebasedinc/subrosa/releases/download/subrosa-v${finalAttrs.version}/subrosa-x86_64-unknown-linux-gnu.tar.gz";
        hash = "sha256-jB00qkHWFFEoniYYh4jdW5KQZenZPtDehvBX5Cc+fTc=";
      };

      nativeBuildInputs = [ autoPatchelfHook ];
      buildInputs = [ stdenv.cc.cc.lib ];

      installPhase = ''
        runHook preInstall
        install -Dm755 sr "$out/bin/sr"
        install -Dm644 LICENSE "$out/share/licenses/subrosa/LICENSE"
        runHook postInstall
      '';

      meta.mainProgram = "sr";
    }))

    # Docker
    docker-language-server
    dockerfile-language-server
    dockerfmt
    podman-compose
    podman-tui

    # Python
    ty
    ruff

    # Linkers
    mold
    wild-unwrapped

    pkg-config
    clang

    # Linux tools
    nethogs

    racket
    llm-agents.agent-browser
    sing-box
  ];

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

  home.file =
    let
      proxyExports = ''
        export HTTP_PROXY="http://127.0.0.1:7891"
        export HTTPS_PROXY="$HTTP_PROXY"
        export http_proxy="$HTTP_PROXY"
        export https_proxy="$HTTPS_PROXY"

        export NO_PROXY="127.0.0.1,localhost,::1"
        export no_proxy="$NO_PROXY"
      '';
    in
    {
      ".local/bin/codex" = {
        executable = true;

        text = ''
          #!${pkgs.runtimeShell}

          ${proxyExports}
          exec ${config.programs.codex.package}/bin/codex "$@"
        '';
      };

      ".local/bin/delta-ai" = {
        executable = true;

        text =
          let
            zedDelta = inputs.delta-ai.packages.${pkgs.stdenv.hostPlatform.system}.default;
          in
          ''
            #!${pkgs.runtimeShell}

            ${proxyExports}
            exec ${zedDelta}/bin/delta "$@"
          '';
      };
    };

  xdg.configFile."subrosa/config.toml".text = ''
    [toolchains]
    nightly-${pkgs.fenix.complete.rustc-unwrapped.version} = "${rust}"
  '';

  xdg.configFile."systemd/user/delta-ai-runner.service".force = true;
  systemd.user.services.delta-ai-runner = {
    Unit = {
      Description = "Delta personal runner";
    };
    Service = {
      ExecStart = "${config.home.homeDirectory}/.local/bin/delta-ai runner serve --name pca";
      Environment =
        let
          runnerPath = [
            "${config.home.homeDirectory}/.local/bin"
            "${config.home.homeDirectory}/.local/share/pnpm"
            "${config.home.homeDirectory}/.cargo/bin"
            "${config.home.homeDirectory}/.nix-profile/bin"
            "/run/wrappers/bin"
            "/run/current-system/sw/bin"
          ];
        in
        [ "PATH=${lib.concatStringsSep ":" runnerPath}" ];
      Restart = "on-failure";
      RestartSec = 30;
    };
    Install.WantedBy = [ "default.target" ];
  };
}
