# Lo que el cartucho dibuja

Cada una de estas imágenes es el cartucho repetido fuera de él: las tiras del fondo se descomprimen como las descomprime la ROM, los 192 caracteres se generan con el mismo bucle y el mapa se monta con las mismas tablas. Debajo de cada pie está la dirección de la rutina de donde sale.

![0x569E — la misma ventana del fondo en los ocho desplazamientos. Entre una y la siguiente sólo cambia el número de carácter, en 24](../imagenes/ochofases_0.png)

*0x569E — la misma ventana del fondo en los ocho desplazamientos. Entre una y la siguiente sólo cambia el número de carácter, en 24*

![0x56B5 — los 192 caracteres de una fase: cada fila es un desplazamiento, y las cuatro últimas de cada mitad son las costuras que hacen que el dibujo siga siendo continuo](../imagenes/fases_0.png)

*0x56B5 — los 192 caracteres de una fase: cada fila es un desplazamiento, y las cuatro últimas de cada mitad son las costuras que hacen que el dibujo siga siendo continuo*

![0x571E — las ocho fases de fondo, una al lado de otra: cinco juegos de tiras y un intercambio de tintas (0x577D) para las 18 pantallas](../imagenes/ochofondos.png)

*0x571E — las ocho fases de fondo, una al lado de otra: cinco juegos de tiras y un intercambio de tintas (0x577D) para las 18 pantallas*

![0x5384 — la fase 0, las flores. La pantalla entera armada con las tablas del mapa: trece tramos de seis piezas de cuatro columnas](../imagenes/pantalla_0_0.png)

*0x5384 — la fase 0, las flores. La pantalla entera armada con las tablas del mapa: trece tramos de seis piezas de cuatro columnas*

![0x5384 — la fase 1, los árboles verdes](../imagenes/pantalla_1_0.png)

*0x5384 — la fase 1, los árboles verdes*

![0x5384 — la fase 4: los mismos árboles con otras tintas, sin un byte de dibujo nuevo](../imagenes/pantalla_4_0.png)

*0x5384 — la fase 4: los mismos árboles con otras tintas, sin un byte de dibujo nuevo*

![0x5384 — la fase 2, los árboles altos en azul](../imagenes/pantalla_2_0.png)

*0x5384 — la fase 2, los árboles altos en azul*

![0x5384 — la fase 5: los mismos, en rojo](../imagenes/pantalla_5_0.png)

*0x5384 — la fase 5: los mismos, en rojo*

![0x5384 — la fase 3, los moáis, con el camino abriéndose en el centro](../imagenes/pantalla_3_0.png)

*0x5384 — la fase 3, los moáis, con el camino abriéndose en el centro*

![0x5384 — la fase 6: los moáis en verde](../imagenes/pantalla_6_0.png)

*0x5384 — la fase 6: los moáis en verde*

![0x5384 — la fase 7, las flores de dos colores; es el único juego de tiras con las cuatro distintas](../imagenes/pantalla_7_0.png)

*0x5384 — la fase 7, las flores de dos colores; es el único juego de tiras con las cuatro distintas*

![0x5312 — la misma fase 0, cuatro pixeles más abajo. Es todo lo que hay que cambiar para desplazar la pantalla: el número de carácter](../imagenes/pantalla_0_4.png)

*0x5312 — la misma fase 0, cuatro pixeles más abajo. Es todo lo que hay que cambiar para desplazar la pantalla: el número de carácter*

![0x5E67 — los 64 sprites de 16x16 tal como quedan en la VRAM: el enanito, los doce bichos, los objetos, los rótulos de puntos y los disparos](../imagenes/sprites.png)

*0x5E67 — los 64 sprites de 16x16 tal como quedan en la VRAM: el enanito, los doce bichos, los objetos, los rótulos de puntos y los disparos*
