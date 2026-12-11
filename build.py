# Genera docs/index.html a partir de template.html y slides.json (orden de láminas = orden en el lienzo de Figma).
import json, re
order = json.load(open('slides.json'))
# Láminas cuyo fondo en Figma es un video (relleno de video) -> MP4 en docs/video
full = {'8:330': 'logo-respiracion', '4053:447': 'logo-evolucion', '6162:411': 'monograma',
        '20:5': 'historias', '6130:411': 'paleta', '6167:421': 'pesos'}
# Video dentro de un rectángulo: (archivo, x, y, w, h) en px del frame 1920x1080
partial = {'34:6660': ('posts', 1010, 140, 696, 800)}
code = {'22:6487': 'muestrario.html'}  # capa de código interactiva
title = lambda n: re.sub(r'^\d+\s*—\s*', '', n).replace('(pendiente)', '').strip()
secs, thumbs = [], []
for i, s in enumerate(order, 1):
    nn = f'{i:02d}'; t = title(s['name']).replace('"', '&quot;')
    # 3840 px para pantallas retina; 1920 px (-m) para móvil y pantallas normales
    inner = (f'<img src="img/{nn}.webp" srcset="img/{nn}-m.webp 1920w, img/{nn}.webp 3840w" sizes="(orientation: portrait) 100vw, min(100vw, 177.78vh)" '
             f'alt="{t}" width="3840" height="2160" loading="{"eager" if i <= 2 else "lazy"}" decoding="async">')
    if s['id'] in full:
        inner += f'<video class="full" data-src="video/{full[s["id"]]}.mp4" muted loop playsinline preload="none"></video>'
    if s['id'] in partial:
        v, x, y, w, h = partial[s['id']]
        inner += f'<video style="left:{x/19.2:.4f}%;top:{y/10.8:.4f}%;width:{w/19.2:.4f}%;height:{h/10.8:.4f}%" data-src="video/{v}.mp4" muted loop playsinline preload="none"></video>'
    if s['id'] in code:
        inner += f'<iframe data-src="{code[s["id"]]}" title="Muestrario tipográfico interactivo"></iframe>'
    secs.append(f'<section class="s" id="{nn}"><div class="slide">{inner}</div></section>')
    thumbs.append(f'<a href="#{nn}" class="th"><img src="img/t{nn}.webp" alt="" loading="lazy" width="480" height="270"><span>{nn}</span></a>')
html = open('template.html').read().replace('{{SLIDES}}', '\n'.join(secs)).replace('{{THUMBS}}', '\n'.join(thumbs)).replace('{{N}}', str(len(order)))
open('docs/index.html', 'w').write(html)
print('ok', len(order))
