# Por dentro

## Empezar

### Lo que hace falta

`pasmo` y `z80dasm` para ensamblar y desensamblar, y Python 3 para las
herramientas. Nada más.

El cartucho no viaja con este repositorio: hay que poner el propio, con el
nombre `pippols.rom` en la raíz del proyecto. Son 16384 bytes exactos, con este
sha256:

    ad011203f1295bf75fc30423cead68e12f96169ffeb9f13474303d9a553e41f7

Con cualquier otro volcado el listado no vuelve a ensamblar. `make comprueba`
lo dice en una línea.

### Los comandos

```sh
make          # traza, genera el listado y lo comprueba todo
make verify   # ensambla el listado y compara su sha256 con el del cartucho
make sanity   # lo que el reensamblado no puede cazar
make test     # los 28 tests sobre el listado, que no necesitan el cartucho
make imagenes # rehace las imágenes reconstruidas
make medir    # mide en openMSX lo que cuesta el scroll
make web      # las imágenes y estas páginas
```

`make` encadena los cuatro primeros. Si todo va bien, la línea que importa es
ésta:

```
  ensamblado : 16384 bytes  ad011203...553e41f7
  original   : 16384 bytes  ad011203...553e41f7
OK: reproducible byte a byte
```

### Qué hay en cada carpeta

| | |
|---|---|
| `src/pippols.asm` | el listado comentado, generado; nunca se edita a mano |
| `src/pippols.notes` | las anotaciones: etiquetas, comentarios, cabeceras y rangos de datos, ancladas a direcciones |
| `src/pippols.entries` | los puntos de entrada que el trazado no puede deducir, cada uno con su justificación |
| `src/pippols.nocode` | las zonas que el trazador no debe leer como código |
| `tools/` | el trazador, el generador del listado, las comprobaciones y las herramientas de dibujo |
| `tests/` | 28 tests sobre el listado, las anotaciones y la web |
| `docs/` | esta web |
| `work/` | lo que `make` va dejando por el camino |

### Cómo se lee el listado

Cada rutina tiene un nombre en mayúsculas y un comentario que dice qué hace y
qué recibe. Los bloques de datos se llaman `DATA_<uso>`, llevan la anchura de
su estructura y una explicación de qué son y de cómo se sabe. Las direcciones
son las de verdad del cartucho en la página 1: 0x4000-0x7FFF.

Para cambiar cualquier cosa se edita `src/pippols.notes` y se vuelve a lanzar
`make`: el listado se regenera y las comprobaciones dicen si sigue en pie.

### Cómo está hecho

El trazador (`tools/z80trace.py`) sigue el flujo desde el punto de entrada de
la cabecera y desde lo que declara `pippols.entries`: la interrupción y los
destinos de los despachadores, que saltan por tablas. Lo que no es código se
deja como hueco, y cada hueco se cierra buscando la instrucción que lo lee
(`tools/quien_apunta.py`, `tools/refs.py`) y comprobando que el formato encaja
con lo que hace el código que lo consume.

Lo que no se puede leer, se mide. `tools/graficos.py` rehace en Python el fondo
—las tiras, el generador de los 192 caracteres, el descompresor del mapa y el
volcado de la tabla de nombres— y dibuja la pantalla: si la lectura estuviera
mal, saldría ruido. Y `tools/omsx_scroll.tcl` mide en openMSX, con el reloj del
Z80 emulado, lo que cuesta cada fotograma.

### Reproducibilidad

- ensamblar devuelve el sha256 del cartucho
- ningún rango declarado como datos sale como código en el trazado
- ningún punto de entrada cae dentro de un rango de datos
- los 16384 bytes están asignados: 9099 de código, 7285 de datos, 0 sin identificar

## El cartucho

### La cabecera y la máquina

Los dieciséis primeros bytes son la cabecera que lee la BIOS:

```
4000  41 42        "AB", la firma de un cartucho
4002  4A 40        INIT = 0x404A
4004  00 00 00 00 00 00   STATEMENT, DEVICE y TEXT a cero
400A  00 x6        relleno
```

Con la cabecera en 0x4000 la BIOS mapea el cartucho en la **página 1**
(0x4000-0x7FFF) y salta a INIT al terminar de arrancar. De ahí el programa ya no
vuelve: INIT escribe `jp 0x4010` en el gancho H.KEYI (0xFD9A) y se queda en un
`jr $` de dos bytes en 0x4074. El juego entero corre dentro de la interrupción,
un paso por fotograma.

De RAM se usa desde 0xE000, con la pila en 0xF000, así que basta un MSX de 16 KB.

### La memoria de vídeo

SCREEN 2, con los ocho registros de 0x43FD:

| registro | valor | qué dice |
|---|---|---|
| R0 | 0x02 | modo gráfico 2 |
| R1 | 0xE2 | 16 K, pantalla e interrupción encendidas, sprites de 16 × 16 |
| R2 | 0x0E | tabla de nombres en 0x3800 |
| R3 | 0x7F | tabla de color en 0x0000 |
| R4 | 0x07 | tabla de patrones en 0x2000 |
| R5 | 0x76 | atributos de sprite en 0x3B00 |
| R6 | 0x03 | patrones de sprite en 0x1800 |
| R7 | 0xE4 | tinta 14 sobre fondo 4 |

En SCREEN 2 la pantalla está partida en **tres tercios** de ocho filas, y cada
tercio tiene sus propios 256 patrones. Pippols carga los tres **iguales**, de
modo que un número de carácter significa lo mismo esté en la fila que esté; sin
eso, el fondo se rompería al cruzar la fila 8 o la 16.

Los 256 caracteres se reparten así:

| caracteres | qué son |
|---|---|
| 0x00-0x0F | fondo liso y adornos fijos (0x00 y 0x0C son la pareja vacía) |
| 0x09-0x0A | el suelo, que cambia en cada pantalla |
| 0x10-0x39 | la fuente: diez cifras y veintiséis letras |
| 0x40-0xFF | **los 192 del fondo que se desplaza** |

Esos 192 son la razón de ser del cartucho: ocho copias del mismo juego de 24
caracteres, cada una bajada un pixel más. Están explicados en
[El scroll al pixel](EL-SCROLL-AL-PIXEL.html).

Lo que va a la VRAM viene comprimido con un RLE de tres órdenes (0x43AE): un
byte de mando, y si es 0 termina, si tiene el bit 7 a cero repite ese número de
veces el byte siguiente, y si lo tiene a uno copia esos bytes tal cual. Con
0x80 empieza otro bloque con dirección nueva. La fuente, por ejemplo, ocupa 264
bytes en el cartucho y 336 en la VRAM; los patrones del logotipo de KONAMI, 151
y 216.

### Los sprites

Los 52 patrones comunes se descomprimen de una vez en 0x1880 (0x5E67), y los
del jugador se cargan aparte: hay **26 bloques** en la tabla de 0x643A, y en
cada fotograma se sube a 0x1800 el que corresponda al juego de sprites que toque
—andando, sentado en el trono, muriéndose—, que es lo que hace que el enanito se
anime sin gastar patrones de sobra.

La tabla de atributos lleva 32 sprites: el jefe, cuatro del jugador, diez
enemigos, siete objetos, dos disparos propios y tres enemigos. El orden en que
se escriben **cambia de un fotograma a otro** (0x7F83), un fotograma primero los
enemigos y al siguiente los objetos, para que el límite del MSX de cuatro
sprites por línea no tape siempre a los mismos.

![Los sprites del cartucho](../imagenes/sprites.png)

### El mapa de la RAM

| dirección | qué guarda |
|---|---|
| 0xE000/0xE001 | estado y subestado del programa |
| 0xE005 | el candado de la interrupción |
| 0xE010-0xE039 | los tres canales de sonido, 14 bytes cada uno |
| 0xE043-0xE048 | récord y puntos, tres bytes BCD cada uno |
| 0xE050 | vidas |
| 0xE060-0xE0EF | el buffer de la tabla de nombres: 24 filas de 6 bytes |
| 0xE100/0xE101 | la posición en la fase, en pixeles |
| 0xE103 | la fase de fondo (0-7) |
| 0xE11C | el desplazamiento de 0 a 7 pixeles dentro del carácter |
| 0xE120-0xE126 | el jugador: estado, sentido, animación, Y, X y sprites |
| 0xE132 | en qué pantalla del mundo se está (0-17) |
| 0xE1B0-0xE1C7 | tres disparos enemigos de 8 bytes |
| 0xE1E0-0xE1EF | los dos disparos del jugador |
| 0xE200-0xE29F | los diez enemigos, 16 bytes cada uno |
| 0xE400-0xE42F | los siete objetos, 6 bytes cada uno |
| 0xE500-0xE91F | las 44 piezas del mapa, 24 filas cada una |
| 0xEA00-0xEABF | las cuatro tiras del fondo y sus cuatro de color |

La ficha de un enemigo son 16 bytes: tipo, subestado, animación, contador, Y, X,
patrón, color, las fracciones de Y y de X, la velocidad en Y y en X en coma fija
de 8.8, y el objetivo. Un tipo negativo quiere decir que se está muriendo.

### De qué está hecho

| | bytes | |
|---|---|---|
| código | 9099 | 55,5 % |
| datos | 7285 | 44,5 % |
| sin identificar | **0** | |

Los datos, por dentro: **1201** son las pistas de música y efectos, **1485** los
patrones de sprite comunes comprimidos y **883** los 26 bloques del jugador,
**647** el mapa entero (el diccionario, la secuencia, los tramos y los planos),
**409** las tiras del fondo con su color, **408** el logotipo de KONAMI y el
título, **358** las listas de objetos de los seis caminos y **264** la fuente.
El resto son tablas de a decenas de bytes: los enemigos que le tocan a cada fase,
las curvas del movimiento lateral, los pasos del salto y las esquinas por las que
entra cada bicho.

Al final del cartucho hay 45 bytes de relleno a 0xFF y, detrás, **nueve bytes**
que no lee nadie: la marca oculta de Konami, el título ピポルス al revés y el 29
de RC-729. Está en [Hallazgos](CURIOSIDADES.html).

## El código

Nueve mil bytes de Z80, con 152 rutinas a las que alguien llama por su nombre y
un armazón que Konami repetía en sus cartuchos de aquellos años: la interrupción
como programa, un despachador que salta por tablas y un reproductor de sonido de
tres canales.

### La interrupción es el programa

INIT (0x404A) prepara el VDP, carga los caracteres fijos, escribe `jp 0x4010` en
el gancho H.KEYI de la BIOS y se mete en un `jr $` de dos bytes en 0x4074. A
partir de ahí el bucle principal no hace absolutamente nada: **todo** —el
sonido, el mando, el jugador, los bichos, los objetos y el scroll— ocurre dentro
de la interrupción, un paso por fotograma.

Lo primero de la interrupción es leer el estado del VDP, que es lo que baja la
petición, y lo último es volver a leerlo por si ha llegado otra mientras tanto.
En medio hay un candado (0xE005): si el paso anterior aún no ha terminado, el
nuevo se limita a dar un paso de sonido y se va. Así la música no se corta
aunque el fotograma se pase de largo, que es algo que aquí pasa a menudo: la
interrupción entera se lleva de media el 73 % del fotograma.

### El despachador

```
	call DESPACHA
	defw destino_0, destino_1, ...
```

`DESPACHA` (0x4043) son seis instrucciones: `add a,a` porque el índice va en
palabras, `pop hl` para recoger la dirección de retorno —que es justo donde
empieza la tabla—, leer de ahí la palabra número A y `jp (hl)`. Se entra con
`call` y no se vuelve nunca. Lo usan cuatro sitios: los estados del programa
(0x4092), los cuatro pasos del final de fase (0x7A70), los seis del trono
(0x7B99) y los seis de la pantalla final (0x7CEB).

Hay un segundo despachador, más barato, para las cosas que van por tipo: un
`push bc / ret` con la tabla **dos bytes por debajo** de su base, para que el
índice pueda empezar en 1 en vez de en 0. Las tres tablas de enemigos (0x6861,
0x6894, 0x68B4) y la de las rutinas de cada fotograma (0x6B58) van así.

### Los ocho estados

0xE000 dice en qué anda el programa, y 0xE001 es un subestado que cada estado va
gastando con `djnz`:

| estado | qué hace |
|---|---|
| 0 | el logotipo de KONAMI subiendo tres filas cada dos fotogramas |
| 1 | el título en pantalla, con su cuenta atrás |
| 2 | el menú: PUSH SPACE KEY parpadeando |
| 3 | arranca la demo |
| 4 | empieza la fase: borra, pinta el marcador y la monta |
| 5 | **jugando**: un paso de partida por fotograma |
| 6 | fin de partida, con el sonido 0x98 |
| 7 | GAME OVER y vuelta al título |

Los estados 0, 1 y 2 se meten en la pila el retorno 0x4184 antes de despachar,
que es un truco para que los tres compartan el manejo del menú sin repetirlo:
al volver, ese trozo mira el mando y arranca la partida si se ha pulsado espacio.

### El paso de la partida

`PASO_DE_PARTIDA` (0x5087) es lo que corre en cada fotograma mientras se juega, y
en este orden: la tabla de sprites, el mando, el jugador, los bichos, los
disparos —los propios y los de ellos—, los objetos, el scroll y los choques. Al
final, `ELIGE_MUSICA` (0x5168) mira en qué anda el jugador y pide la música que
toca; como en cada canal manda el número más alto, se puede pedir cada fotograma
sin miedo a cortar lo que ya suena.

### El sonido

Tres canales de 14 bytes cada uno en 0xE010, y una tabla de **40 sonidos** en
0x4AD8 que apunta a **36 pistas**. El número de sonido dice además cuántos
canales pide: por debajo de 7, sólo el canal C, que es el de los efectos; de 7 a
14, dos; de 15 en adelante, los tres. Y si en un canal ya suena algo con un
número más alto, el nuevo no le quita el sitio.

Una pista es una tira de bytes: el nibble alto es la nota y el bajo la duración,
`0x2n` cambia la duración de las que vengan detrás, 0xFF calla el canal y 0xFE
es fin o salto —con una cuenta de vueltas, que es como se hacen los bucles—. Las
notas salen de quince períodos del PSG (0x4AC9), una octava y tres notas de más,
cada uno el anterior multiplicado por 0,944, que es el semitono; leyendo tres
bytes antes se baja tres semitonos de golpe, y eso es lo que hace el bit 6 del
canal.

### El fondo y el mapa

Aquí está lo que distingue a este cartucho, y tiene su propia página: **[El
scroll al pixel](EL-SCROLL-AL-PIXEL.html)**. En resumen: los caracteres del
fondo están ocho veces en la VRAM, cada copia bajada un pixel más, y desplazar
la pantalla es sumarle 24 al número de carácter y volver a escribir la tabla de
nombres entera, 24 filas por 22 columnas, en cada fotograma.

El camino no se guarda como pantallas, sino en cuatro pisos:

```
posición en pixeles
  --> tramo (0..12) y fila dentro del tramo (0..23)
        --> plano (0x53A2): 10 planos x 13 tramos
              --> tramo (0x5424): 19 tramos x 6 piezas
                    --> pieza (0xE500): 44 piezas de 24 filas
```

Una fase mide trece tramos de 24 filas, o sea 2496 pixeles, y cada tramo son seis
piezas de cuatro columnas puestas una al lado de otra. Las 44 piezas se montan en
RAM pegando grupos de tres filas sacados de un diccionario de 25, con la lista de
índices en 0x550B: **328 bytes para todo el mapa del juego**.

### El jugador y los bichos

El estado del jugador (0xE120) sale directamente del mando por una tabla de
dieciséis entradas (0x5D32), y de ahí cuelga todo: la animación, el sprite que se
carga y hacia dónde sale el disparo. Antes de moverse se mira el carácter que hay
delante con cuatro sondas (0x5B6A), y la comparación se hace contra
`0x40 + 24 × fase` porque los caracteres del fondo cambian de número con el
desplazamiento.

Los bichos son diez fichas de 16 bytes con velocidad en coma fija de 8.8, y doce
rutinas, una por tipo. El motor de persecución (0x6B72) no gira en seco: **acerca
poco a poco** la velocidad actual a la que llevaría al objetivo, y por eso los
bichos describen esas curvas en vez de ir en línea recta al jugador.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**53** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Knightmare](https://antxiko.github.io/Knightmare-disassembly/es/) | 22 | 249 | `PISTA_NOTA` (0x49D6) = `toca_la_nota` |
| [Hyper Sports 3](https://antxiko.github.io/HyperSports3-disassembly/es/) | 20 | 229 | `PISTA_MANDOS` (0x4A31) = `mandato_de_pista_larga` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 18 | 205 | `PISTA_NOTA` (0x49D6) = `toca_la_nota` |
| [King's Valley](https://antxiko.github.io/KingsValley-disassembly/es/) | 16 | 203 | `PISTA_MANDOS` (0x4A31) = `procesa_comando_de_control` |
| [Konami’s Soccer](https://antxiko.github.io/KonamisSoccer-disassembly/es/) | 16 | 176 | `PISTA_NOTA` (0x49D6) = `escribe_el_periodo_y_el_volumen` |
| [Hyper Rally](https://antxiko.github.io/HyperRally-disassembly/es/) | 15 | 158 | `PISTA_NOTA` (0x49D6) = `CANAL_TONO_60BA` |
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 15 | 147 | `ESCRIBE_ROTULO` (0x4393) = `pinta_guion` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 14 | 142 | `ESCRIBE_ROTULO` (0x4393) = `pinta_rotulo` |
| [Yie Ar Kung-Fu](https://antxiko.github.io/YieArKungFu-disassembly/es/) | 14 | 153 | `ESCRIBE_ROTULO` (0x4393) = `dibuja_la_lista` |
| [Konami's Boxing](https://antxiko.github.io/Boxing-disassembly/es/) | 13 | 133 | `ESCRIBE_ROTULO` (0x4393) = `pinta_texto` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
