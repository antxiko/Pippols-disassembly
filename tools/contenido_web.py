#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Pippols'
EDITOR = ''
ANIO = 1985
REPOSITORIO = 'https://github.com/antxiko/Pippols-disassembly'

CARACTERES = 192
CODIGO = 9099
DATOS = 7285
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
PANTALLAS = 18

PIE_LEGAL = {'es': '<em>Pippols</em> lo publico Konami en 1985 para MSX; su numero de catalogo es RC-729. El cartucho firma tres veces: el <b>KONAMI</b> grande que sube al arrancar, y dos <b>©KONAMI 1985</b> escritos con la fuente, uno bajo el titulo y otro al pie del panel del marcador. No hay creditos ni iniciales en ninguna parte del binario. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion.', 'en': '<em>Pippols</em> was published by Konami in 1985 for the MSX; its catalogue number is RC-729. The cartridge signs itself three times: the big <b>KONAMI</b> that rises at boot, and two <b>©KONAMI 1985</b> written in the font, one under the title and one at the foot of the score panel. There are no credits and no initials anywhere in the binary. All rights in the game remain with their holders. This is preservation, study and documentation work.'}

PORTADA = {
    'es': dict(
        titulo='Pippols (1985) — desensamblado comentado',
        claim='Un cartucho de 16 KB de 1985 que mueve la pantalla de pixel en pixel en un modo de vídeo que no tiene desplazamiento. Lo consigue teniendo el fondo ocho veces en la memoria de vídeo y repintando la pantalla entera cada fotograma, y eso se lleva tres cuartas partes del tiempo de la máquina.',
        ficha=['Konami · <b>1985</b>', 'Cartucho <b>RC-729</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>ad011203…</b>'],
        h_num='El juego en cifras',
        cifras=[('100 %', 'del binario explicado'), ('18', 'pantallas del mundo'), ('192', 'caracteres para el scroll'), ('9.099', 'bytes de código'), ('7.285', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentación y preservación sobre un juego de 1985: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ni una captura de pantalla.</b> Todas las imágenes están dibujadas repitiendo lo que hace el cartucho: se reconstruye la memoria de vídeo con sus mismas copias y se vuelven a montar los caracteres y el mapa con sus mismas tablas. Lo demás —el listado y las cifras— sale del binario y se reproduce con <code>make</code>.',
    ),
    'en': dict(
        titulo='Pippols (1985) — a commented disassembly',
        claim="A 16 KB cartridge from 1985 that moves the screen one pixel at a time in a video mode with no scrolling at all. It manages it by keeping the background in video memory eight times over and repainting the whole screen every frame, and that takes three quarters of the machine's time.",
        ficha=['Konami · <b>1985</b>', 'An <b>RC-729</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>ad011203…</b>'],
        h_num='The game in numbers',
        cifras=[('100%', 'of the binary explained'), ('18', 'screens in the world'), ('192', 'characters for the scroll'), ('9,099', 'bytes of code'), ('7,285', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work on a 1985 game: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso='<b>There is not one screenshot here.</b> Every picture is drawn by repeating what the cartridge does: video memory is rebuilt with its own copies and the characters and the map are put back together with its own tables. Everything else —the listing and the numbers— comes from the binary and is reproducible with <code>make</code>.',
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo'),
     ('THE-PIXEL-SCROLL.html', 'EL-SCROLL-AL-PIXEL.html', "Pippols' pixel scroll", 'El scroll al pixel de Pippols',
      'pippols (Konami, RC-729, 1985) moves the background one pixel at a time on',
      'pippols (Konami, RC-729, 1985) mueve el fondo de pantalla de pixel en')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'logo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('ochofases_0.png',
  '0x569E — la misma ventana del fondo en los ocho desplazamientos. Entre una y la siguiente sólo '
  'cambia el número de carácter, en 24',
  '0x569E — the same window of background at the eight offsets. Between one and the next only the '
  'character number changes, by 24'),
 ('fases_0.png',
  '0x56B5 — los 192 caracteres de una fase: cada fila es un desplazamiento, y las cuatro últimas '
  'de cada mitad son las costuras que hacen que el dibujo siga siendo continuo',
  "0x56B5 — one stage's 192 characters: each row is one offset, and the last four of each half are "
  'the seams that keep the drawing continuous'),
 ('ochofondos.png',
  '0x571E — las ocho fases de fondo, una al lado de otra: cinco juegos de tiras y un intercambio '
  'de tintas (0x577D) para las 18 pantallas',
  '0x571E — the eight background stages side by side: five sets of strips and an ink swap (0x577D) '
  'for the 18 screens'),
 ('pantalla_0_0.png',
  '0x5384 — la fase 0, las flores. La pantalla entera armada con las tablas del mapa: trece tramos '
  'de seis piezas de cuatro columnas',
  '0x5384 — stage 0, the flowers. A whole screen assembled from the map tables: thirteen stretches '
  'of six four-column pieces'),
 ('pantalla_1_0.png',
  '0x5384 — la fase 1, los árboles verdes',
  '0x5384 — stage 1, the green trees'),
 ('pantalla_4_0.png',
  '0x5384 — la fase 4: los mismos árboles con otras tintas, sin un byte de dibujo nuevo',
  '0x5384 — stage 4: the same trees with different inks, without one new byte of drawing'),
 ('pantalla_2_0.png',
  '0x5384 — la fase 2, los árboles altos en azul',
  '0x5384 — stage 2, the tall trees in blue'),
 ('pantalla_5_0.png',
  '0x5384 — la fase 5: los mismos, en rojo',
  '0x5384 — stage 5: the same ones, in red'),
 ('pantalla_3_0.png',
  '0x5384 — la fase 3, los moáis, con el camino abriéndose en el centro',
  '0x5384 — stage 3, the moai, with the road opening up in the middle'),
 ('pantalla_6_0.png',
  '0x5384 — la fase 6: los moáis en verde',
  '0x5384 — stage 6: the moai in green'),
 ('pantalla_7_0.png',
  '0x5384 — la fase 7, las flores de dos colores; es el único juego de tiras con las cuatro '
  'distintas',
  '0x5384 — stage 7, the two-colour flowers; the only set of strips with all four different'),
 ('pantalla_0_4.png',
  '0x5312 — la misma fase 0, cuatro pixeles más abajo. Es todo lo que hay que cambiar para '
  'desplazar la pantalla: el número de carácter',
  '0x5312 — the same stage 0, four pixels lower. That is all it takes to scroll the screen: the '
  'character number'),
 ('sprites.png',
  '0x5E67 — los 64 sprites de 16x16 tal como quedan en la VRAM: el enanito, los doce bichos, los '
  'objetos, los rótulos de puntos y los disparos',
  '0x5E67 — the 64 16x16 sprites as they end up in VRAM: the little fellow, the twelve creatures, '
  'the objects, the points labels and the shots')]
