{
  stdenvNoCC,
  stdenv,
  fetchurl,
  jq,
  makeWrapper,
  patchelf,
}:

stdenvNoCC.mkDerivation (finalAttrs: {
  pname = "codex";
  version = "0.177.1";
  src = fetchurl {
    url = "https://github.com/openai/codex/releases/download/rust-v${finalAttrs.version}/codex-package-x86_64-unknown-linux-musl.tar.gz";
    hash = "sha256-rd3aVOSGpB44twB3HUuw2hodUcx3orV9vQ6/sI8Gq/M=";
  };

  nativeBuildInputs = [
    jq
    makeWrapper
    patchelf
  ];
  dontUnpack = true;
  dontFixup = true;

  installPhase = ''
    runHook preInstall

    package="$out/libexec/codex"
    mkdir -p "$package" "$out/bin"
    tar -xzf "$src" -C "$package"
    patchelf --set-interpreter "${stdenv.cc.bintools.dynamicLinker}" \
      "$package/codex-resources/voice/bin/codex-voice-host"

    # Keep daemon copies of this package off the standalone update channel.
    jq --arg version "$version+nix" '.version = $version' \
      "$package/codex-package.json" > codex-package.json
    mv codex-package.json "$package/codex-package.json"

    makeWrapper "$package/bin/codex" "$out/bin/codex" \
      --add-flags "-c check_for_update_on_startup=false"
    ln -s ../libexec/codex/bin/codex-code-mode-host "$out/bin/codex-code-mode-host"

    runHook postInstall
  '';

  meta.mainProgram = "codex";
})
