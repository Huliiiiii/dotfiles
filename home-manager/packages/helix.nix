{ helix }:

(helix.override {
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
  })
