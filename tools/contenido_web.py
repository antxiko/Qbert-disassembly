#!/usr/bin/env python3
"""EL CONTENIDO de la web de este cartucho: lo unico que es de este juego.

md2html.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.

Las cifras estan medidas sobre este cartucho: CODIGO y DATOS los imprime
tools/presupuesto.py (make sanity); INSTRUCCIONES y COMENTARIOS, tools/
densidad.py (make densidad), que da tambien RUTINAS.
"""

NOMBRE = "Q*bert"
CATALOGO = "RC-746"
ANIO = 1986
REPOSITORIO = "https://github.com/antxiko/Qbert-disassembly"

CODIGO = 11743
DATOS = 21025
RUTINAS = 788
INSTRUCCIONES = 5939
COMENTARIOS = 4636


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {
    "es": "<em>Q*bert</em> lo public&oacute; Konami para MSX en 1986, con "
          "licencia del original de Gottlieb; su n&uacute;mero de "
          "cat&aacute;logo es RC-746 y son 32 KB. Todos los derechos sobre el "
          "juego siguen siendo de sus titulares. Este trabajo es de "
          "preservaci&oacute;n, estudio y documentaci&oacute;n, y la imagen del "
          "cartucho no se distribuye.",
    "en": "<em>Q*bert</em> was published by Konami for the MSX in 1986, under "
          "licence of Gottlieb's original; its catalogue number is RC-746 and "
          "it is 32 KB. All rights in the game remain with their holders. This "
          "is preservation, study and documentation work, and the cartridge "
          "image is not distributed.",
}

PORTADA = {
    "es": dict(
        titulo="Q*bert (MSX) - desensamblado comentado",
        claim="Cincuenta pir&aacute;mides de cubos que ruedan como dados, cinco "
              "en l&iacute;nea para pasar de fase, un duelo que se desempata a "
              "piedra, papel o tijera y una vida escondida. Todo dibujado desde "
              "la ROM.",
        ficha=["Konami - <b>(c) Konami 1986</b>",
               "Cartucho <b>RC-746</b> de 32 KB", "<b>MSX</b>",
               "Volcado <b>bd253f32...</b>"],
        aviso="<b>Aqu&iacute; no hay ninguna captura.</b> Todas las "
              "im&aacute;genes est&aacute;n <b>dibujadas desde los bytes de la "
              "ROM</b> con las tablas del propio cartucho: los logotipos, el "
              "t&iacute;tulo, las cincuenta fases, la bonificaci&oacute;n, el "
              "duelo, Q*bert, los bichos y el visor de patrones que no llama nadie. Once pantallas est&aacute;n "
              "<b>cotejadas contra openMSX</b> byte a byte, con 0 diferencias. "
              "El listado y las cifras se reproducen con <code>make</code>, y el "
              "reensamblado devuelve la ROM <b>byte a byte</b>.",
    ),
    "en": dict(
        titulo="Q*bert (MSX) - a commented disassembly",
        claim="Fifty pyramids of cubes that roll like dice, five in a row to "
              "clear a stage, a duel settled by rock, paper, scissors and a "
              "hidden life. All drawn from the ROM.",
        ficha=["Konami - <b>(c) Konami 1986</b>",
               "An <b>RC-746</b> 32 KB cartridge", "<b>MSX</b>",
               "Dump <b>bd253f32...</b>"],
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from "
              "the bytes of the ROM</b> with the cartridge's own tables: the "
              "logos, the title, the fifty stages, the bonus stage, the duel, "
              "Q*bert, the creatures and the pattern viewer nobody calls. Eleven screens are <b>checked against "
              "openMSX</b> byte for byte, with 0 differences. The listing and "
              "the numbers are reproducible with <code>make</code>, and "
              "reassembling gives back the ROM <b>byte for byte</b>.",
    ),
}


# La cabecera: el rotulo del titulo, dibujado desde la ROM (tools/imagenes.py)
LOGOTIPO = "rotulo.png"
GALERIA = [
    ("titulo.png",
     "El t&iacute;tulo: el r&oacute;tulo en su marco (<code>0x4B95</code>), "
     "Q*bert en la recreativa (el RLE de <code>0xB09A</code> y el guion de "
     "<code>0x8849</code>) y los textos de <code>0x4790</code>. Cotejado "
     "contra openMSX: 0 diferencias.",
     "The title: the logo in its frame (<code>0x4B95</code>), Q*bert at the "
     "arcade machine (the RLE at <code>0xB09A</code> and the script at "
     "<code>0x8849</code>) and the texts at <code>0x4790</code>. Checked "
     "against openMSX: 0 differences."),
    ("fases.png",
     "Las 50 fases, desde sus tableros de 9 &times; 9 (<code>0x97DB</code>, "
     "81 bytes cada uno) y los cubos de su estilo (<code>0xA7FE</code>: uno "
     "para la 1-10, otro para la 11-20 y otro para la 21-50). El cubo de "
     "arriba a la izquierda es el modelo. Cotejadas la 1, la 11, la 21, la 41 "
     "y la 50: 0 diferencias.",
     "The 50 stages, from their 9 &times; 9 boards (<code>0x97DB</code>, 81 "
     "bytes each) and the cubes of their style (<code>0xA7FE</code>: one for "
     "1-10, one for 11-20 and one for 21-50). The top-left cube is the model. "
     "Stages 1, 11, 21, 41 and 50 checked: 0 differences."),
    ("fase-01.png",
     "La fase 1 recien montada, con el marcador, el tiempo y Q*bert en el "
     "primer cubo de su columna (<code>0x64C3</code>).",
     "Stage 1 just built, with the score line, the time and Q*bert on the "
     "first cube of his column (<code>0x64C3</code>)."),
    ("bonificacion.png",
     "La fase de bonificaci&oacute;n: 27 cubos (<code>0xA7AD</code>) y BONUS "
     "arriba. Cotejada tras la fase 3: 0 diferencias.",
     "The bonus stage: 27 cubes (<code>0xA7AD</code>) and BONUS at the top. "
     "Checked after stage 3: 0 differences."),
    ("duelo.png",
     "El duelo en la fase 31: los dos modelos con 1P y 2P encima, y los dos "
     "Q*bert. Cotejado: 0 diferencias.",
     "The duel on stage 31: both models with 1P and 2P above them, and both "
     "Q*berts. Checked: 0 differences."),
    ("qbert.png",
     "Q*bert: dos sprites de 16 &times; 16 superpuestos, amarillo y magenta "
     "(<code>0xACBC</code> a la izquierda, <code>0xADBC</code> a la derecha, "
     "de pie y en el aire), cayendo (<code>0xAF3C</code>) y en la fase acabada "
     "(<code>0xAEBC</code>).",
     "Q*bert: two overlaid 16 &times; 16 sprites, yellow and magenta "
     "(<code>0xACBC</code> to the left, <code>0xADBC</code> to the right, "
     "standing and in the air), falling (<code>0xAF3C</code>) and on a "
     "cleared stage (<code>0xAEBC</code>)."),
    ("qbert-segundo.png",
     "El segundo Q*bert del duelo: los mismos dibujos en azul claro "
     "(<code>0x65CB</code>).",
     "The second Q*bert of the duel: the same drawings in light blue "
     "(<code>0x65CB</code>)."),
    ("bichos.png",
     "Los quince objetos del 4 al 18 con su color de <code>0x65CB</code>, "
     "posados y en el aire: la bola gris, la verde, la amarilla, la tortuga, "
     "la roja, el que gira cubos, el mo&aacute;i, el encapuchado, los seis de "
     "colores y la bola azul.",
     "The fifteen objects 4 to 18 with their colour from <code>0x65CB</code>, "
     "landed and in the air: the grey ball, the green one, the yellow one, "
     "the turtle, the red one, the cube spinner, the moai, the hooded one, "
     "the six coloured ones and the blue ball."),
    ("moai.png",
     "Los dos juegos de dibujos del mo&aacute;i, que se alternan al saltar "
     "(<code>0xAC3C</code> y <code>0xAC7C</code>).",
     "The moai's two sets of drawings, swapped as it jumps "
     "(<code>0xAC3C</code> and <code>0xAC7C</code>)."),
    ("vida-escondida.png",
     "El objeto de la vida escondida: dos sprites, rojo y blanco "
     "(<code>0x9019</code>).",
     "The hidden life object: two sprites, red and white "
     "(<code>0x9019</code>)."),
    ("jan-ken.png",
     "El PON! del duelo, montado desde la ROM: el recuadro de "
     "<code>0x8D3D</code>, las manos y las letras de <code>0x90E3</code>. "
     "Esta no est&aacute; cotejada.",
     "The duel's PON!, built from the ROM: the frame at <code>0x8D3D</code>, "
     "the hands and the letters at <code>0x90E3</code>. This one is not "
     "checked."),
    ("manos.png",
     "Las tres manos (<code>0x8B49</code>): papel, tijera y piedra. La de la "
     "derecha es la de la izquierda reflejada (<code>0x8C5F</code>).",
     "The three hands (<code>0x8B49</code>): paper, scissors and rock. The "
     "right-hand one is the left-hand one mirrored (<code>0x8C5F</code>)."),
    ("visor-fase.png",
     "El visor de patrones de <code>0x6757</code>, que no llama nadie: pone en "
     "cada casilla su n&uacute;mero, 0 a 255 en cada tercio, y as&iacute; "
     "ense&ntilde;a todos los tiles cargados. Sobre la fase 1: las 16 caras, la "
     "fuente, las aristas del estilo, el cubo acabado, el marco y los corazones. "
     "Ejecutado en openMSX y cotejado: 0 diferencias en los tiles que monta la "
     "fase.",
     "The pattern viewer at <code>0x6757</code>, which nobody calls: it puts "
     "each cell's number in it, 0 to 255 in every third, and so shows every "
     "loaded tile. Over stage 1: the 16 faces, the font, the style's edges, the "
     "finished cube, the frame and the hearts. Run in openMSX and checked: 0 "
     "differences in the tiles the stage builds."),
    ("visor-titulo.png",
     "El mismo visor sobre el t&iacute;tulo: los trozos del r&oacute;tulo y de la "
     "recreativa. Cotejado: 0 diferencias.",
     "The same viewer over the title: the pieces of the logo and the arcade "
     "machine. Checked: 0 differences."),
    ("logotipo-konami.png",
     "El logotipo de Konami que se destapa l&iacute;nea a l&iacute;nea al "
     "encender (<code>0x4982</code>, <code>0x494E</code>). Cotejado: 0 "
     "diferencias.",
     "The Konami logo uncovered line by line at power-on (<code>0x4982</code>,"
     " <code>0x494E</code>). Checked: 0 differences."),
]
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'

EDITOR = 'Konami'

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('788', 'rutinas con nombre'), ('78,1 %', 'del listado comentado'), ('11.743', 'bytes de código'), ('21.025', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('788', 'named routines'), ('78.1%', 'of the listing commented'), ('11,743', 'bytes of code'), ('21,025', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]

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
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}
