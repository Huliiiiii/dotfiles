{
  stdenvNoCC,
  stdenv,
  fetchurl,
  jq,
  patchelf,
}:

stdenvNoCC.mkDerivation (finalAttrs: {
  pname = "codex";
  version = "0.180.0";
  src = fetchurl {
    url = "https://github.com/openai/codex/releases/download/rust-v${finalAttrs.version}/codex-package-x86_64-unknown-linux-musl.tar.gz";
    hash = "sha256-LLi8w5KrfVoY52e71zUPvYjUma2iXWunuq8z3BC3DLI=";
  };

  nativeBuildInputs = [
    jq
    patchelf
  ];
  dontUnpack = true;
  dontFixup = true;

  installPhase = ''
    runHook preInstall

    package="$out/libexec/codex"
    mkdir -p "$package" "$out/bin"
    tar -xzf "$src" -C "$package"
    voiceHost=codex-resources/voice/bin/codex-voice-host
    patchelf --set-interpreter "${stdenv.cc.bintools.dynamicLinker}" \
      "$package/$voiceHost"
    voiceHash=$(sha256sum "$package/$voiceHost" | cut -d ' ' -f 1)
    jq --arg path "$voiceHost" --arg hash "$voiceHash" '.sha256[$path] = $hash' \
      "$package/codex-resources/voice/manifest.json" > manifest.json
    mv manifest.json "$package/codex-resources/voice/manifest.json"

    ln -s ../libexec/codex/bin/codex "$out/bin/codex"
    ln -s ../libexec/codex/bin/codex-code-mode-host "$out/bin/codex-code-mode-host"

    runHook postInstall
  '';

  meta.mainProgram = "codex";
})
