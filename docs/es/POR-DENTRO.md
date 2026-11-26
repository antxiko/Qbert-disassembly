# Por dentro

## Empezar

Para reproducir este desensamblado hace falta Python 3, GNU make y
[Pasmo](https://pasmo.speccy.org/). La imagen del cartucho **no viaja en este
repositorio**: cada cual pone la suya.

```
qbert.rom    32.768 bytes
sha256       bd253f3285b3bf31501cd34f593f35ed3b9adfc6eb44c360c6fd59f8ab2c3684
```

Con el fichero en la raíz del repositorio:

```
make            # listado, verificación, coherencia y tests
```

### Qué hace cada paso

| orden | qué hace |
|---|---|
| `make comprueba` | comprueba el sha256 de la ROM |
| `make listado` | traza el flujo y genera `src/qbert.asm` desde el binario y las notas |
| `make verify` | reensambla el listado y compara el sha256 con el de la ROM |
| `make sanity` | comprueba que ningún dato sale como código y que no queda un byte sin asignar |
| `make test` | los tests |
| `make densidad` | cuántas instrucciones llevan comentario, rutina a rutina |
| `make imagenes` | dibuja las imágenes de la web desde la ROM |
| `make coteja` | coteja esas pantallas con los volcados de openMSX |
| `make web` | genera las páginas HTML y comprueba los enlaces |

`make verify` es el que decide: tiene que acabar con `OK: reproducible byte a
byte`.

### Dónde está cada cosa

| fichero | qué es |
|---|---|
| `src/qbert.notes` | los nombres, los comentarios y los bloques de datos, anclados a dirección |
| `src/qbert.entries` | los puntos de entrada que el trazado no puede deducir, cada uno con su porqué |
| `src/qbert.nocode` | las zonas que no son código aunque el trazado pueda entrar |
| `src/qbert.asm` | el listado comentado, generado |
| `tools/z80trace.py`, `tools/mkasm.py` | el trazador y el generador del listado |
| `tools/graficos.py` | los dos formatos del cartucho: el RLE de la VRAM y los guiones de texto |
| `tools/sonido.py` | recorre los datos de sonido tal como los lee el motor |
| `tools/pantallas.py`, `tools/imagenes.py` | montan cada pantalla desde las tablas y la pintan |
| `tools/coteja.py`, `tools/coteja_todo.py` | el cotejo con los volcados de openMSX |
| `tools/omsx_*.tcl`, `tools/lanza_*.sh` | las sondas de openMSX: ver [En el emulador](POR-DENTRO.html) |

Las páginas: [El juego](EL-JUEGO.html), [El cartucho](POR-DENTRO.html),
[El código](POR-DENTRO.html), [Hallazgos](CURIOSIDADES.html),
[En el emulador](POR-DENTRO.html) y [Preguntas abiertas](CURIOSIDADES.html).

## El cartucho

32 KB sin mapeador, en las páginas 1 y 2 (`0x4000`-`0xBFFF`). INIT pone la
página 2 en la misma ranura que la 1 (`0x405E`), y escribe 1, 2 y 3 en
`0x6000`, `0x8000` y `0xA000`, las escrituras de banco de los mapeadores de
Konami, que aquí no hacen nada.

### Las cabeceras

`0x4000`: "AB" e INIT en `0x405E`. `0x4010`: la cabecera del Konami Game
Master, "CD" y RC-746, con siete campos: la variable de escena y la escena del
menú de nivel (`0xE000`, 3), la fase que elige el Game Master y cuántas hay
(`0xE114`, 50), las vidas (`0xE110`), el récord (`0xE105`), la puntuación
(`0xE10B`), un segundo marcador que el juego no lee (`0xE108`) y los bits de
modo (`0xE002`).

### El mapa de la ROM

| desde | hasta | qué |
|---|---|---|
| `0x4025` | `0x50A6` | el armazón, las escenas, el marcador, los mandos, la fuente, los logotipos y el motor de sonido |
| `0x50A6` | `0x61DD` | los datos de sonido: dos instrumentos, 93 entradas y las secuencias |
| `0x61DD` | `0x9093` | el juego: la fase, los saltos, los cubos, los bichos, el duelo, la presentación |
| `0x90A7` | `0x97DB` | los gráficos del duelo y del piedra-papel-tijera |
| `0x97DB` | `0xA7AD` | los 50 tableros de 9 × 9 |
| `0xA7AD` | `0xA7FE` | el tablero de la bonificación |
| `0xA7FE` | `0xAABC` | los cubos: 3 estilos de 26 cubos de 3 × 3 casillas |
| `0xAABC` | `0xAFBC` | los sprites de los bichos y de Q\*bert |
| `0xAFBC` | `0xB09A` | los tiles de los cubos que giran y del cubo acabado |
| `0xB09A` | `0xBFE7` | la presentación y los menús, en RLE |
| `0xBFF6` | `0xC000` | la marca oculta de Konami |

El reparto entero, byte a byte, está en `src/qbert.notes`: el código son 11.743
bytes y los datos 21.025, y no queda ninguno sin explicar.

### La RAM

| dirección | qué |
|---|---|
| `0xE000` / `0xE001` | la escena y su paso |
| `0xE002` | el modo: bit 6 partida, bit 5 duelo, bit 0 bonificación |
| `0xE003` | el contador de cuadros |
| `0xE008` / `0xE009` | el mando 1: recién pulsado y pulsado |
| `0xE010`-`0xE08F` | los cuatro canales de sonido |
| `0xE105`-`0xE107` | el récord, en BCD |
| `0xE10B`-`0xE10D` | la puntuación, en BCD |
| `0xE110` / `0xE111` | las vidas y la fase, en BCD |
| `0xE200`-`0xE2BF` | 24 objetos de 8 bytes: los dos Q\*bert (dos sprites cada uno) y los bichos |
| `0xE2C0` | los diez huecos de los cubos que giran |
| `0xE32F` / `0xE330` | el mando 2 |
| `0xEB00` | los 26 cubos del estilo de la fase |
| `0xEC00` | el tablero de 9 × 9; el bit 6 marca los cubos acabados del primero y el 5 los del segundo |
| `0xEC51` | el tiempo, en BCD |
| `0xED00`-`0xEFFF` | la copia de la tabla de nombres |

Cada objeto: estado, velocidad, estado otra vez, paso del arco, Y, X, patrón y
color. Los estados están en `0x6D35`.

### La VRAM

SCREEN 2 con los registros de `0x46F0`: nombres en `0x3800`, patrones en
`0x2000`, color en `0x0000`, atributos de sprites en `0x3B00` y patrones de
sprites en `0x1800`, con sprites de 16 × 16.

Los tiles 0 a 15 tienen el patrón a cero y el color 0x00-0x0F: cada uno es un
bloque macizo de ese color, y son las **caras** de los cubos. Los tiles
0x40-0x87 llevan todos el mismo triángulo (`0x6286`) con dos colores cada uno
(`0x628E`): son las **aristas**. Un cubo de 3 × 3 casillas es una combinación de
caras y aristas.

### Los formatos

- **El RLE de la VRAM** (`0x46A0`): 0x00 acaba, 0x01-0x7F repite el byte
  siguiente, 0x81-0xFF copia literales y 0x80 cambia de dirección.
- **El guion de texto** (`0x4685`): una dirección de la tabla de nombres y los
  caracteres; 0xFE salta a otra dirección y 0xFF acaba. Con la máscara a cero
  borra el mismo rótulo. `0x871C` es igual pero escribe en la copia de la RAM.
- **El sonido** (`0x4D2D` y `0x4E0F`): dos modos, efecto (volumen y periodo por
  paso) y música (notas con octava, duración, decaimiento e instrumento), y
  0xFE para bucles y subrutinas.

`tools/graficos.py` y `tools/sonido.py` leen los tres, y cada bloque de datos
del listado acaba exactamente donde acaba su formato.

## El código

El listado es `src/qbert.asm`: 5.939 instrucciones, 4.636 con comentario
(78,1 %), 788 rutinas (444 con nombre propio), ninguna rutina por debajo del 10 % y ningún
destino de `call` sin nombre. Reensambla byte a byte.

### El armazón

INIT deja un `jp` en H.KEYI y se queda en un `jr $`: **todo el juego corre en
la interrupción** del VDP (`0x4025`). En cada cuadro suena el sonido; la escena
solo corre si el cuadro anterior acabó (`0xE005`), con las interrupciones
abiertas para que el sonido no se pierda.

El armazón es el de The Goonies y Yie Ar Kung-Fu II: `tools/porta_nombres.py`
encuentra aquí, por firma de instrucciones, sus rutinas de guion, de RLE y de
fuente. El motor de sonido y el juego son de este cartucho.

### Las escenas

`0x40C5` reparte por `0xE000` con la tabla de `0x40E3`:

| escena | qué |
|---|---|
| 0 | el logotipo de Konami, que se destapa línea a línea |
| 1 | la presentación: Q\*bert en la recreativa, el título y 1PLAYER/2PLAYERS |
| 2 | la demostración |
| 3 | el menú de nivel |
| 4 | el principio de fase: LEVEL, STAGE o READY, y el montaje |
| 5 | la partida |
| 6 | TIME OVER o GAME OVER |
| 7 | GAME OVER, con el CONTINUE de F5 |
| 8 | fase acabada: la siguiente, o la bonificación |

Cada escena es una cadena de `djnz` sobre su paso (`0xE001`). Como `djnz`
con B=0 da 0xFF y salta, **el paso 0 es el último bloque de la cadena**: cada
escena empieza por el bloque que la prepara.

Sin partida, la escena vuelve a `0x441E`, que mira si se pulsa algo: en el
logotipo o la demostración salta al título; en el título, las direcciones
cambian de opción y el disparo empieza.

### La partida

`0x68E6` es el cuadro de juego: la tabla de sprites (con los planos rotando
cada cuadro para repartir el parpadeo cuando hay más de cuatro en una línea),
un cuarto de la tabla de nombres, una de las cuatro comprobaciones de línea
(filas, columnas y las dos diagonales, una por cuadro), los mandos de los dos
Q\*bert, los choques, el movimiento de los 24 objetos, los cubos que giran, la
vida escondida, y, si no hay bola verde, la salida de los bichos, sus
decisiones y el tiempo.

Los objetos se mueven según su estado (`0x6D35`): quieto, saltando a la
izquierda o a la derecha, entrando por arriba, cayendo por un lado, bajando a
la fila de `0xE29C`, huyendo o cayendo muerto. El salto sigue uno de los cinco
arcos de `0x6F9E` (normal, largo y el de caer muerto) y avanza la X uno y dos
píxeles alternos: una columna de cubos cada 16 pasos.

Al posarse Q\*bert, `0x708E` hace girar el cubo: toma uno de los diez huecos de
animación, pinta nueve tiles con los colores de las caras sacados de dos
plantillas (`0x727A`, `0x729F`) y ocho cuadros después `0x715A` deja el giro
nuevo y mira si ya es como el modelo.

### El sonido

Cuatro canales de 0x20 bytes: los tres del PSG y uno de efectos que, cuando
suena, se queda con los registros del tercero. Los sonidos del 0x01 al 0x16 son
efectos de un canal; de 0x17 en adelante, músicas de tres canales que usan tres
entradas seguidas de la tabla de `0x52E2`. El 0x56 es la pausa: antes de sonar
guarda los canales, y al quitar la pausa vuelven.

### El código que no se ejecuta

Doce trozos a los que no llega nadie, declarados como tales en
`src/qbert.entries` y ejecutados en openMSX (ver [En el emulador](POR-DENTRO.html)): un visor de patrones (`0x6757`), dos copias de la lectura
de teclas (`0x705E`, `0x7068`), la lectura de VRAM (`0x4643`), un intercambio
de bytes (`0x45FD`), tres restos del duelo (`0x821A`, `0x8275`, `0x833C`)
y otros cuatro. Y un bucle muerto en `0x44A5`: la fase del Game Master
comprobada justo después de borrarla.

## En el emulador

Las imágenes se montan desde la ROM, no se capturan. openMSX sirve para dos
cosas: **cotejar** esas imágenes con la VRAM de verdad y **probar** lo que dice
el código de la partida.

Todo con openMSX y la máquina `C-BIOS_MSX1_JP`, un emulador cada vez.

### El cotejo

`tools/omsx_vuelca.tcl` vuelca la VRAM, la RAM de `0xE000` a `0xFFFF` y los
registros del VDP en los segundos que se le digan, pulsando espacio donde haga
falta. `tools/omsx_fase.tcl` arranca la partida en la fase que se quiera:
escribe la fase en `0xE111` en el `call monta_la_fase` de `0x4209`, una sola
vez, y vuelca unos segundos después.

`tools/coteja_todo.py` monta cada pantalla con `tools/pantallas.py` y la
compara con su volcado: la tabla de nombres entera, el patrón y el color de
cada tile que se usa, los sprites que se ven y sus patrones. De la RAM del
volcado salen el tiempo, las vidas, los objetos y el turno de los sprites de
ese cuadro.

| pantalla | diferencias |
|---|---|
| logotipo de Konami | 0 |
| título | 0 |
| fase 1 | 0 |
| fase 11 | 0 |
| fase 21 | 0 |
| fase 41 | 0 |
| fase 50 | 0 |
| duelo, fase 31 | 0 |
| bonificación tras la 3 | 0 |
| visor de `0x6757` sobre la fase 1 | 0 |
| visor de `0x6757` sobre el título | 0 |

En los dos visores se comparan los tiles que monta cada pantalla; los demás son restos de las anteriores. El título, además, se monta encima de la VRAM del logotipo de Konami: nueve de sus tiles conservan el color que les dejó el logotipo.

Dos trampas de medida. La tabla de sprites se escribe al principio del cuadro
y los objetos se mueven después: un volcado tomado a mitad de cuadro tiene la Y
de la RAM un paso por delante de la de la VRAM. Y la copia de la tabla de
nombres se vuelca por cuartos, uno por cuadro: una cifra del tiempo puede ir un
cuadro por detrás.

### Las pruebas

`tools/omsx_prueba.tcl` lee una lista de órdenes a tiempo (escribir un byte,
pulsar una tecla, volcar) y `tools/lanza_prueba.sh` la corre. Las cinco que
hay en `tools/pruebas/`:

| prueba | qué se hace | qué pasa |
|---|---|---|
| `linea.txt` | en la fase 1, cinco cubos de la fila 4 marcados como acabados | fase acabada (pasos 2, 4 y 5 de la partida) y el tiempo se cobra: 430 puntos por 43 segundos |
| `vida.txt` | la racha de tres a 1, 1, 1 | sale el objeto en la Y de Q\*bert, cruza, y las vidas pasan de 2 a 3 |
| `continue.txt` | sin vidas y con el tiempo a 1 | GAME OVER; con F5, otra vez la partida con dos vidas de reserva |
| `pausa.txt` | F1 dos veces | el tiempo se queda en 99 hasta el segundo F1 |
| `bonus.txt` | fase 3 y fase acabada | el bit 0 del modo se enciende y empieza la bonificación |

### Los doce trozos que no llama nadie

`tools/omsx_huerfanos.tcl` los ejecuta en una partida, uno por cuadro: en
`0x40C5` apila la vuelta, salta al trozo con los registros que necesita y
apunta lo que ha hecho. El último es el visor, y el emulador se queda en pausa
con él en pantalla (`tools/lanza_huerfanos.sh`).

| trozo | qué hace |
|---|---|
| `0x640D` | con la fase 0x23 devuelve A=09: el mínimo entre la fase menos uno y 9 |
| `0x45FD` | intercambia 4 bytes entre HL y DE |
| `0x4643` | prepara la lectura de VRAM y deja en C' el puerto 0x98 |
| `0x705E` | guarda el mando 2: con A=05, 0xE32F=05 y 0xE330=05 |
| `0x7068` | lee E, S, F y C: con la E pulsada, A=01 (arriba) |
| `0x722C` | el cubo bajo Q\*bert contra el modelo: no es igual |
| `0x77CC` | escribe 0x5A en catorce objetos seguidos |
| `0x833C` | el otro jugador no está cayendo (con un jugador no hay otro) |
| `0x9032` | el objeto de la vida contra el segundo sprite: no se tocan, y avanza un píxel |
| `0x821A` | quita una vida (de 2 a 1) y pinta el marcador del duelo |
| `0x8275` | pone a Q\*bert a caer muerto: estado 12 y el arco de caer |
| `0x6757` | el visor de patrones |

### Lanzarlo

```
tools/lanza_vuelca.sh work/v1 "6 12" "10"
tools/lanza_fase.sh "11 0 0 3"
tools/lanza_prueba.sh tools/pruebas/vida.txt
tools/lanza_huerfanos.sh
make coteja
```

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**49** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 22 | 241 | `guion_rle` (0x46A0) |
| [Penguin Adventure](https://antxiko.github.io/PenguinAdventure-disassembly/es/) | 20 | 232 | `destapa_una_linea_del_logotipo` (0x494E) = `destapa_una_columna` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 18 | 213 | `guion_rle` (0x46A0) |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 18 | 181 | `guion_rle` (0x46A0) = `descomprime` |
| [Konami's Synthesizer](https://antxiko.github.io/KonamiSynthesizer-disassembly/es/) | 18 | 195 | `guion_rle` (0x46A0) = `rle_a_vram` |
| [Konami’s Game Master 2](https://antxiko.github.io/GameMaster2-disassembly/es/) | 17 | 208 | `lee_cursores_espacio_y_select` (0x472D) = `th_teclas_1` |
| [Nemesis 2](https://antxiko.github.io/Nemesis2-disassembly/es/) | 17 | 204 | `destapa_una_linea_del_logotipo` (0x494E) = `logo_aparece` |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 16 | 173 | `guion_rle` (0x46A0) = `descomprime_a_vram` |
| [Metal Gear](https://antxiko.github.io/MetalGear-disassembly/es/) | 16 | 237 | `pon_el_mezclador` (0x506D) = `mezclador` |
| [Nemesis / Gradius](https://antxiko.github.io/Nemesis-disassembly/es/) | 16 | 187 | `pon_el_mezclador` (0x506D) = `pon_la_mezcla` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
