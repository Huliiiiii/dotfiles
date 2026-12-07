{
  home.stateVersion = "25.11";
  home.sessionVariables.DISABLE_TELEMETRY = "1";
  programs.home-manager.enable = true;
  programs.direnv = {
    enable = true;
    nix-direnv.enable = true;
  };
  nix.gc.automatic = true;
}
