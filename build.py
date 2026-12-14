# Genera docs/index.html a partir de template.html y slides.json (orden de láminas = orden en el lienzo de Figma).
import json, re
order = json.load(open('slides.json'))
# Láminas cuyo fondo en Figma es un video (relleno de video) -> MP4 en docs/video
full = {'8:330': 'logo-respiracion', '4053:447': 'logo-evolucion', '6162:411': 'monograma',
        '20:5': 'historias', '6130:411': 'paleta', '6167:421': 'pesos'}
# Video dentro de un rectángulo: (archivo, x, y, w, h) en px del frame 1920x1080
partial = {'34:6660': ('posts', 1010, 140, 696, 800)}
code = {'22:6487': 'muestrario.html'}  # capa de código interactiva
sound = {'8:330'}  # videos con pista de audio: se muestra un botón para activar el sonido
# Versión 2 (página "Olavé — Branding 2" en Figma): solo cambian el monograma y el emblema.
# Láminas con V2 -> img/NN-v2.webp; se comparan con el deslizador. Videos propios de la V2 por número de lámina.
v2 = {43, 44, 45, 46, 47, 48, 49, 51, 53, 55, 58, 59, 64, 65, 66, 68, 72, 73, 74, 77, 79, 80, 81}
v2video = {43: 'monograma-v2', 68: 'historias-v2'}
v2partial = {66: ('posts-v2', 1010, 140, 696, 800)}  # mismo recuadro que la V1
title = lambda n: re.sub(r'^\d+\s*—\s*', '', n).replace('(pendiente)', '').strip()
secs, thumbs = [], []
for i, s in enumerate(order, 1):
    nn = f'{i:02d}'; t = title(s['name']).replace('"', '&quot;')
    # 3840 px para pantallas retina; 1920 px (-m) para móvil y pantallas normales
    inner = (f'<img src="img/{nn}.webp" srcset="img/{nn}-m.webp 1920w, img/{nn}.webp 3840w" sizes="(orientation: portrait) 100vw, min(100vw, 177.78vh)" '
             f'alt="{t}" width="3840" height="2160" loading="{"eager" if i <= 2 else "lazy"}" decoding="async">')
    if s['id'] in full:
        inner += f'<video class="full" data-src="video/{full[s["id"]]}.mp4" muted loop playsinline preload="none"></video>'
    if s['id'] in sound:
        inner += ('<button class="snd" type="button" aria-pressed="false" aria-label="Activar sonido">'
                  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path class="w" d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/><path class="x" d="M16 9l6 6M22 9l-6 6"/></svg>'
                  '<span>Activar sonido</span></button>')
    if s['id'] in partial:
        v, x, y, w, h = partial[s['id']]
        inner += f'<video style="left:{x/19.2:.4f}%;top:{y/10.8:.4f}%;width:{w/19.2:.4f}%;height:{h/10.8:.4f}%" data-src="video/{v}.mp4" muted loop playsinline preload="none"></video>'
    if s['id'] in code:
        inner += f'<iframe data-src="{code[s["id"]]}" title="Muestrario tipográfico interactivo"></iframe>'
    cmp = i in v2
    if cmp:
        b = (f'<img src="img/{nn}-v2.webp" srcset="img/{nn}-v2-m.webp 1920w, img/{nn}-v2.webp 3840w" sizes="(orientation: portrait) 100vw, min(100vw, 177.78vh)" '
             f'alt="{t} · Versión 2" width="3840" height="2160" loading="lazy" decoding="async">')
        if i in v2video:
            b += f'<video class="full" data-src="video/{v2video[i]}.mp4" muted loop playsinline preload="none"></video>'
        if i in v2partial:
            v, x, y, w, h = v2partial[i]
            b += f'<video style="left:{x/19.2:.4f}%;top:{y/10.8:.4f}%;width:{w/19.2:.4f}%;height:{h/10.8:.4f}%" data-src="video/{v}.mp4" muted loop playsinline preload="none"></video>'
        inner += (f'<div class="v2">{b}</div>'
                  '<span class="tag t1">Versión 1</span><span class="tag t2">Versión 2</span>'
                  '<div class="knob" role="slider" tabindex="0" aria-label="Deslizar para comparar versión 1 y versión 2" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50">'
                  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l-6 6 6 6M15 6l6 6-6 6"/></svg></div>')
    secs.append(f'<section class="s{" cmp" if cmp else ""}" id="{nn}"><div class="slide">{inner}</div></section>')
    tv = '<i>V1 · V2</i>' if cmp else ''
    thumbs.append(f'<a href="#{nn}" class="th"><img src="img/t{nn}.webp" alt="" loading="lazy" width="480" height="270"><span>{nn}{tv}</span></a>')
html = open('template.html').read().replace('{{SLIDES}}', '\n'.join(secs)).replace('{{THUMBS}}', '\n'.join(thumbs)).replace('{{N}}', str(len(order)))
open('docs/index.html', 'w').write(html)
print('ok', len(order))
