# Olavé — Branding Deck (web)

Versión web del Branding Deck de Olavé (Figma `Om6JzeXUabahCTp1r8F26d`, página "Olavé — Branding"), por Omónimo Design House.
Publicada en https://omonimo-design-house.github.io/Olave_Branding/ (GitHub Pages sirve la carpeta `docs/`).

- `docs/img/NN.webp`: láminas exportadas de Figma a 3840×2160 (y `NN-m.webp` a 1920×1080 para móvil), en el orden del lienzo (filas de arriba abajo, izquierda a derecha). `tNN.webp` son miniaturas del índice.
- `docs/video/`: láminas que en Figma tienen un video de fondo (logo, evolución tipográfica, monograma, posts, historias, paleta, pesos).
- `docs/muestrario.html`: capa de código interactiva de la lámina 76 (muestrario tipográfico), autocontenida.
- `slides.json` + `template.html` → `python3 build.py` regenera `docs/index.html`.

Navegación: flechas o scroll, `I` abre el índice, `F` pantalla completa, `#NN` en la URL enlaza una lámina.

## Versión 2 (monograma y emblema)

Las láminas del monograma y el emblema (23, de la 43 a la 81) tienen una segunda versión exportada de la página "Olavé — Branding 2" de Figma (`img/NN-v2.webp`, `img/NN-v2-m.webp`). En esas láminas aparece abajo el control "Comparar versiones": Versión 1, Comparar (deslizador entre las dos) y Versión 2. Atajos: `1`, `2` y `c`. La lista está en `v2` dentro de `build.py`; el video propio de la V2 de la lámina 43 es `video/monograma-v2.mp4`.
