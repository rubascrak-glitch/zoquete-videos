
## Miniaturas de los vídeos largos (estilo elegido por el usuario)
3D real con luz de sol, colores naturales (la primera versión la rechazó por «muy saturada»), **simple: un solo protagonista asustado y una sola amenaza**, con el pueblo detrás, y texto de 3 o 4 palabras arriba, en blanco con la palabra clave en amarillo. Se tiene que entender sin conocer el canal: nada de nombres propios (nadie sabe quién es Periko), ni en la miniatura ni en el título.
1. Blender como módulo: `uv venv -p 3.13 bl && uv pip install -p bl/bin/python bpy==5.3.1 pillow shapely`.
2. La escena (personajes, gorros, mano, pueblo, cámara) está en `taller/mini3d.py`. Prueba: `bl/bin/python taller/mini3d.py prueba.png 640 12`; final: `… final.png 1920 36`.
3. `SAT=1.65 DOS=44 python3 taller/mini_texto.py final.png miniatura.jpg 'EN ESTE' 'PUEBLO...' 166 122 3` (texto en dos líneas arriba a la izquierda; menos de 2 MB). Al usuario le gusta con colores vivos, fondo con detalle y blancos limpios. El título termina la frase de la miniatura, no la repite.

## Voz clara (desde el Episodio 1)
En `guion.py`: `VOZ=.82` (habla más despacio), `PAUSA=.19` (respira entre frases), `TOMAS=6`, `CLARA=1` (música y efectos bajan más cuando hay voz). `DICE={'palabra':'como suena'}` si una palabra sale mal. No poner efectos justo encima de la palabra clave: mejor en `'fin'`. Evitar frases de una o dos palabras sueltas («Nada.»). Repasar siempre con `oye3d.py` y mirar las frases por debajo de 0,85 (los números en cifra bajan la nota sin estar mal).
Chistes que funcionan: remate corto tras la frase, un personaje que contesta al narrador y chistes que vuelven más tarde.

## Fórmula de los «Día N» desde el Día 4 (la pidió el usuario el 28 de diciembre)
«Que los shorts sean como el del Día 1, pero presentando algunos seguidores, que si no, no se suscriben», «que todos los vídeos duren como de 45 s a 1 minuto», «cuida la retención» y «que se parezcan mucho más al Día 1». Ejemplos completos: `shorts/35-dia4`, `36-dia5` y `37-dia6`.
1. **Arranque del Día 1**: letrero rojo «DÍA N», vuelo sobre el pueblo con el gigante y el cartel de ZOQUETELANDIA con los vecinos que hay (segundo y medio).
2. **La regla**: «aquí, cada suscriptor es un vecino», con la multitud y el contador.
3. **La pregunta del día**, antes del segundo 6, y que le toque a quien mira («solo queda una casa vacía, y puede ser la tuya»). Se entiende sin haber visto otro Día.
4. **Cinco seguidores reales** de los comentarios, con su nombre en grande: qué pidió y un remate visual, unos dos segundos cada uno.
5. **La historia avanza a la vista** hasta el segundo 35, con un marcador en pantalla (visitas, pistas, campanadas): tres intentos, cada uno más absurdo, y «hus hus hus».
6. **Suscríbete con premio**, la tapa de los 50.000 con los ojos verdes, y «comenta cómo te hago» con la estantería (corta), en ese orden.
7. **El último segundo contesta la pregunta** y enlaza con el principio.
8. Entre 45 y 60 segundos, con un golpe o un plano nuevo cada uno o dos segundos. Música del Día 1 («A Kwela Fella», y «Profound Mystery» en los momentos de misterio).
9. **Miniatura vertical** (`miniaturas/dia-N.jpg`, `taller/minis.py` + `DIA='DÍA N' node taller/portada.js … 1 540 960`): un protagonista y una amenaza, cartel rojo «DÍA N» y dos o tres palabras blancas y amarillas. Todo entre los píxeles 240 y 1680, que es lo que enseña Instagram.
No repetir nombres ni chistes de los días anteriores. Los nombres, solo de pila o apodo.

## Personajes 3D (solo para los videos que lo pidan)

`G3=1` delante de `render3d.js` cambia `teatro.js` por `teatro3.js` + `muneco.js`: personajes con volumen a partir de las mismas opciones de `zq()`, sombras suaves, rayos de luz y mas color. Boca `malo`, `ojoC` (color de ojos) y el monstruo (`mon`,`mt`) solo existen ahi. Los shorts siguen en 2D sin esa variable.

## Límite de Windsor y retención (28 de diciembre de 2026)
- El plan gratis de Windsor deja **10 acciones de escritura al día** en YouTube (subir, cambiar textos, miniatura, contestar: todo cuenta). Se renueva a las 9:00 de España. Orden: primero la subida del «Día N», sus etiquetas y su miniatura; después, programar vídeos largos; lo que sobre, para comentarios.
- DÍA 1: 82,7 % de retención media y 253 suscriptores con 3.744 visitas. Es el modelo de los «Día N». Los «En Mi Pueblo» quedan entre 68 y 92 %; las curiosidades, entre 57 y 72 % y casi sin suscriptores.
- Pedidos nuevos para el Día 7 en adelante: Alfredo (trepamuros), Olga (villana de capa verde o monstruo), Lucía, Tito (villano), Antuan (guitarra), Ángela (gatito bebé con chupón), Eider (chancla con su nombre), Gelo y Gela (hielo), Génesis, Javier, Beatriz (bigote y sombrero), Cucho (monstruo de la alcantarilla), «chamba» (caballero), David, Adriana (una sola gafa), Alfred (bombero), Marce (hamburguesa con lentes y sombrero), Anely (boina), Leo.
- Cambio de numeración: el usuario publicó el DÍA 4 el 28 de diciembre a las 22:15. DÍA 5 (33) = 29 de diciembre; DÍA 6 = el gigante dormido, para el 30 (posición 36, 36-dia6.mp4, shorts/38-dia6; lo sube el usuario la noche del 29); el de Nochevieja (34, shorts/37-dia6) pasa a ser DÍA 7, el 31; DÍA 8 = 1 de enero.
- Vecinos ya presentados en el DÍA 6: Chamba, Antuan, Eider, Olga, Ángela, Marce y Alfredo (con escena), y en la estantería Tito, Cucho, Adriana, Leo, Beatriz, Anely, Génesis, Lucía, Javier, David, Gela, Alfred y Crismar.
- Recurso nuevo del DÍA 6: un medidor («RUIDO») siempre a la vista que sube y baja con cada vecino, y una amenaza (el gigante) presente detrás en todos los planos.
- El DÍA 6 sale el 29 de diciembre a las 22:00 (lo pidió el usuario). El 30 queda sin «Día»; el DÍA 7 sigue el 31 a las 14:00.
- PORTADAS de los shorts (pedido el 29 de diciembre: mejor composición y más saturación): 1) personajes GRANDES, que llenen el ancho; uno grande y otro pequeño delante; arriba el cartel «DÍA N» y abajo el texto, inclinado -3°, sin tapar caras ni manos. 2) `NN-mini/escena3d.js` dibuja t=0 (todo), t=1 (sin personajes) y t=2 (personajes en magenta) con `utiles/vermini.sh`. 3) `taller/color_portada2.py` recorta, pone borde claro, rayos de luz y color (dia, tarde, noche o puerta): `utiles/compon.sh`. 4) Textos con `portada.js` y PLANO=1 INC=-3: `utiles/textos.sh`.
- NUMERACIÓN FINAL (29 de diciembre, tarde): el usuario quiere DOS vídeos el 30. DÍA 7 = penaltis contra el gigante (posición 37, 37-dia7.mp4, shorts/39-dia7), a las 14:00. DÍA 8 = las doce campanadas (posición 34, 34-dia8.mp4, shorts/37-dia6), a las 22:30 (hora que pidió el usuario). Lo anterior que diga otra cosa queda anulado. El siguiente es el DÍA 9.
- Aprendido de los archivos yt-* que mandó el usuario: la primera frase plantea ya el peligro (sin presentaciones), el texto de los 2 primeros segundos no repite la frase, la última frase enlaza con la primera (bucle), la miniatura (3 palabras o menos) no repite el título, título de unos 45 caracteres con un número y como mucho dos palabras en mayúsculas además de «DÍA N».
- Vecinos usados en el Día 7: Arthuro, Martín, el kiwi, Luis, la chismosa, la patata, William, Jeyms, Miguel, Cocodrilo, Adam, Sofía, Clover, Sopitas 2, Nahima, Elizabeth, Mario, Alison, Lisandro, Frida. En el Día 8, nuevos: Vanessa, Neftalí, Capitán, Joaquín, Mateo, Andryks, Rebeca, Nacho.
- Chistes gastados: el zapato que sale volando, la patata que grita hus, el balón que desaparece y vuelve, el reloj que se para otra vez.
- Pedidos nuevos (29 de diciembre) para el Día 9 en adelante: Chamba (caballero, ya salió en el 6), reportero, Mauro (rayo), Lucía (moño), Héctor (león de espinas que dice hus hus), poli argentino con flor, Mimi (giganta con moño), vecino peruano, Juanito (sombrero, vaqueros y ojos rojos), Pepe Juan, Samuel (vecino de bloques «Robloxiano»), Cristian (jugador de videojuegos), Misty (chica gata), vaquero de rodeo mexicano, capibara, Matthew (gato en una caja mansión), melena larguísima y barba gigante, Leo (cactus), marciano, mini cubo.
- El usuario publicó el vídeo largo de los dobles (Bi5h3rv-rtQ) el 29 de diciembre a las 18:00.
- **Tercer vídeo largo (52-ruido)**: «En Este Pueblo Si Haces 1 RUIDO… Desapareces», continuación de los dobles, pedido el 29 de diciembre. Lo sube el usuario a mano. Mismo aspecto 3D que el de los dobles; el doble lleva los ojos lilas para distinguirlo. Miniatura: `mini3d_ruido.py` + `mini_ruido.py` (poses en 3/4, texto «SHHH...»; al usuario le gustan inclinadas y muy saturadas). Acaba con un tercer Zoquete llamando a la tapa: es el gancho del siguiente. La tapa de la fuente de los Días sigue siendo a los 50.000.
- El tercer vídeo largo (8:07) se entregó al usuario el 29 de diciembre a las 20:50; lo sube él. Lo subió el usuario a las 21:38 en privado (6B6HR3TQIAY); no tocarlo salvo que lo pida.

- Más pedidos (noche del 29 de diciembre): Rafael (pelo blanco, lentes y chamarra roja), Samantha, Pumpkin Hat (italiano con calabaza), sandía, Stevan (planta, lo ha pedido dos veces), Salomé (patinadora), Samuel (naranja con balón de básquet), Marta (salchicha en la cabeza, lo repite), Pancho (sombrero de vaquero), Amaro (geógrafo, gorro azul y ropa de países), Arito (dinosaurios), doctor Andryks (lo repite), Alex (ajedrez), David (forzudo), Teté (portero con tenis), Sopitas 2 (amarillo con orejas de gato).
- DATO CLAVE (29 de diciembre): el Día 1 dio 1.212 suscriptores con 11.720 visitas (10 de cada 100) y se ve un 75,6 %; el Día 2, 34 con 3.214 (1 de cada 100) y un 68,3 %. El Día 1 promete en el título y en la primera frase que CADA SUSCRIPTOR ES UN VECINO; los siguientes no. El Día 9 debe volver a esa promesa: título con «suscriptor» y «vecino», primera frase igual de directa y ver cómo aparece un vecino nuevo por cada suscriptor. Faltan datos de los Días 3 a 6.
- VÍDEO DEL BAÑO (`40-dia9`, 30 de diciembre, posición 39): calcado al Día 1 plano a plano, pero al revés: allí eran tan POCOS que…, aquí son TANTOS que… Sin número de Día: el usuario lo sube a mano. El próximo Día con número sigue siendo el 9. Vecinos ya usados: Rafael, Pancho, Mimi, Leo, Juanito, Alex, Amaro, Cristian, Salomé, Stevan, Samuel y Marta. Chistes usados: torre de dormidos y estornudo, buenos días a todos hasta la noche, cola de tres vueltas, empujar el baño a otro pueblo, «ojalá sea otro baño» y «¿queda papel?». Quien está en el baño es lo que vive debajo de la fuente (ojos verdes): al abrir la tapa, no hay nadie.
- Comparar sus suscriptores por cada 100 visitas con los del Día 1 (unos 10): si se acerca, la fórmula es la promesa «cada suscriptor es un vecino» en título y primera frase.

## Retención: lo que dicen los datos reales (30 dic)
- Casi todas las visitas vienen del feed de Shorts: si el arranque no engancha, YouTube deja de enseñarlo.
- Fuga 1: segundos 4 a 8, cuando se presenta a vecinos por su nombre (Día 1: -21 puntos; Día 2: -31).
- Fuga 2: el «suscríbete y comenta» largo (-14 a -17 puntos cada vez).
- Lo que aguanta: el peligro (tapa, mano) y una historia con principio y final (La Haces Tú: 64 % cerca del final; Día 1: 39 %).
- Reglas: peligro antes del segundo 4; nada de listas de nombres; «suscríbete» de 2 s como mucho, en plena tensión y con el mejor chiste DESPUÉS; plano nuevo cada 1,5 s o menos; el final enlaza con el principio.
- Virales 61 a 70 (posiciones 40 en adelante) hechos con estas reglas.

**Duración de los Shorts (petición del 30 de diciembre): de 30 a 50 segundos.** Sustituye a cualquier duración anterior.

## Revisión del 30 de diciembre por la noche (datos hasta el 28)
- **Día 3: 107 % de media** (se ve más de una vez). 24 s, 13 frases, peligro en la primera frase y final que engancha con el principio. Su única caída fuerte (-14 puntos) está en «Hoy salen cien. ¡Para el vídeo y búscate!».
- **Día 4: 61 %.** Pierde unos 35 puntos entre los segundos 4 y 14, que es la lista de vecinos con nombre; otros 9 con «cuando seamos cincuenta mil».
- **Día 1: 76 %, y 10,5 suscriptores por cada 100 visitas.** Día 4: 2,6. Día 2: 1. Día 3: 0,4.
- Regla: arrancar y acabar como el Día 3, prometer como el Día 1 («cada suscriptor es un vecino») y nunca leer listas de nombres.
- Peticiones nuevas: salchicha con patas, porrista con bigote y sombrero, vecina de la chancla voladora, Nils (monstruo morado), Elliot pasa a pizza, Enzo con corona, Abril con vestido rosa, Agustina rosa de pelo largo, Zoe con moño, Sopitas 2 (amarillo, orejas de gato, pescado), gamer, pizza con matcha, Misty (gata), unicornio, Tacorín (reparte tacos), Riki (boina de artista), Nacho (repetir cómo lo quería).

## Suscriptores por vídeo (31 de diciembre, 10:20)
- Dato clave: el Día 1 trajo 1.425 suscriptores con 13.569 visitas (10,5 de cada 100): el 80 % de los 1.775 que se atribuyen a vídeos. Con «Cada suscriptor es un ladrillo» (132), los dos «cada suscriptor es…» suman el 88 %.
- Día 2: 46. Día 3: 27, aunque se ve un 107 %. Día 4: 95 (61 % de media). Curiosidades y «En Mi Pueblo»: de 0 a 8 cada uno. Faltan los datos del vídeo del baño y de los Días 5 a 8.
- Enviados a YouTube el 31 de diciembre: coche Z0qRJIQ7RNU, boxeo 7s1nqkVFzTU, programa gipUW0O543A, con sus portadas; también puestas las de carrera, nube y enfado.
- Portadas de Shorts: en la pestaña Shorts, la imagen «sardefault» es la portada propia y «oar2» es un fotograma automático. Las puestas por Windsor sí salen. El 31 de diciembre faltaban las de los Días 5 y 7.

## Revisión del 31 de diciembre por la noche
- 2.370 suscriptores. Carrera: 1.400 visitas en 8 horas; nube: 1.100 en 3 horas.
- **El vídeo del baño NO repite al Día 1:** con la misma promesa («cada suscriptor es un vecino») lleva 7.100 visitas, pero 2,1 suscriptores por cada 100 (el Día 1, 10,5) y se ve un 55,6 % (el Día 1, 76 %). Dura 46 s; el Día 1, 29 s. La frase trae visitas; por sí sola no trae suscriptores.
- Suscriptores por cada 100 visitas y retención: Día 2, 1,0 y 70 %; Día 3, 0,4 y 106 %; Día 4, 3,5 y 63 %; Día 5, 1,7 y 74 %; Día 6, 1,5 y 52 %. El Día 4 es el segundo mejor: enseña una casa VACÍA que puede ser la tuya.
- Hipótesis para el próximo: menos de 30 s y un hueco vacío que ocupa quien se suscribe (Día 1 y Día 4 juntos). Una sola acción pedida.
- **Carrera, países por personas distintas (hasta las 22:15): Perú 6, Argentina 4, Colombia 4, Venezuela 3, Ecuador 3, Chile 2, México 2, Honduras 2, República Dominicana 2, España 1, Puerto Rico 1, Bolivia 1.** 31 personas de 12 países con unas 1.400 visitas: el que más comentarios da para lo que se ha visto. Buena base para una segunda parte con el marcador real.
- Peticiones nuevas: abuelo gruñón, lobo gris (Mateo), tele, Mr. K (sombrero de copa y bigote), rollo de papel usado, capitán «XD» con 50 soldados de rojo, poni, Pilu, morado con superpoderes, patata en la cabeza, tiara de flores (Valeria), Carmen, Nico, Aaron (hus), regalo, pizzero, alien Venezolo, marciano con gafas, guerrero (Nacho, lo repite mucho), corona (muchos), Misty (la repite mucho). Pedir personajes o famosos con derechos (CR7, Messi, Freddy, Stitch, Spiderman): no.

## 1 de enero de 2027, 11:37
- **LA NUBE («En Mi Pueblo Si Haces LLORAR A Alguien, Te Lleva La NUBE») pasó de 1.100 a 11.000 visitas en una noche** (publicada el 31 a las 19:00). Es el tercer Short que pasa de 10.000. Mirar su retención y sus suscriptores en cuanto lleguen y pensar una segunda parte. La carrera: 1.900. Canal: 2.430 suscriptores.
- En YouTube desde hoy: escalera C6h0NZAa7pY, piedra UOBCAPnTgS8, gato 4O4Vx3u3XYo, con portada. También las portadas de clones, Día 5 y Día 7.
