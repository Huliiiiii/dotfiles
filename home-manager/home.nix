{ pkgs, ... }:
{
  home.packages = with pkgs; [
    # Base tools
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
    uv
    wget
    yazi
    zoxide

    # Build tools
    sccache

    # Language servers and formatters
    nil
    nixd
    nixfmt
    prettier
    taplo
    typos-lsp
    vscode-json-languageserver

    # LLM tools
    codex
  ];

  home.stateVersion = "25.11";
  home.sessionVariables = {
    SCCACHE_BASEDIRS_GIT_ROOT = "true";
    SCCACHE_ALLOW_INCREMENTAL = "1";
    DISABLE_TELEMETRY = "1";
  };
  programs.home-manager.enable = true;
  programs.direnv = {
    enable = true;
    nix-direnv.enable = true;
  };
  nix.gc.automatic = true;
}
