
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
