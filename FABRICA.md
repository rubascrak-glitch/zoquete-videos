
## Miniaturas de los vídeos largos (estilo elegido por el usuario)
3D real con luz de sol, colores naturales (la primera versión la rechazó por «muy saturada»), **simple: un solo protagonista asustado y una sola amenaza**, con el pueblo detrás, y texto de 3 o 4 palabras arriba, en blanco con la palabra clave en amarillo. Se tiene que entender sin conocer el canal: nada de nombres propios (nadie sabe quién es Periko), ni en la miniatura ni en el título.
1. Blender como módulo: `uv venv -p 3.13 bl && uv pip install -p bl/bin/python bpy==5.3.1 pillow shapely`.
2. La escena (personajes, gorros, mano, pueblo, cámara) está en `taller/mini3d.py`. Prueba: `bl/bin/python taller/mini3d.py prueba.png 640 12`; final: `… final.png 1920 36`.
3. `SAT=1.65 DOS=44 python3 taller/mini_texto.py final.png miniatura.jpg 'EN ESTE' 'PUEBLO...' 166 122 3` (texto en dos líneas arriba a la izquierda; menos de 2 MB). Al usuario le gusta con colores vivos, fondo con detalle y blancos limpios. El título termina la frase de la miniatura, no la repite.

## Voz clara (desde el Episodio 1)
En `guion.py`: `VOZ=.82` (habla más despacio), `PAUSA=.19` (respira entre frases), `TOMAS=6`, `CLARA=1` (música y efectos bajan más cuando hay voz). `DICE={'palabra':'como suena'}` si una palabra sale mal. No poner efectos justo encima de la palabra clave: mejor en `'fin'`. Evitar frases de una o dos palabras sueltas («Nada.»). Repasar siempre con `oye3d.py` y mirar las frases por debajo de 0,85 (los números en cifra bajan la nota sin estar mal).
Chistes que funcionan: remate corto tras la frase, un personaje que contesta al narrador y chistes que vuelven más tarde.

## Fórmula de los «Día N» desde el Día 4 (la pidió el usuario el 28 de diciembre)
«Que los shorts sean como el del Día 1, pero presentando algunos seguidores, que si no, no se suscriben» y «sobre todo hay que mejorar la retención». Ejemplo completo: `shorts/35-dia4`.
1. **Primer segundo: una pregunta que le toca a quien mira** («Esta casa está vacía. Y puede ser la tuya»), no un resumen del vídeo anterior. Se tiene que entender sin haber visto otro Día.
2. **La regla del Día 1**, en una frase: «aquí, cada suscriptor es un vecino».
3. **Cinco seguidores reales**, sacados de los comentarios, con su nombre en grande: qué pidió y un remate visual. Unos dos segundos y medio cada uno; ningún chiste necesita conocer el canal.
4. **Suscríbete con premio** («mañana esta puerta lleva tu nombre»), después «comenta cómo te hago» y la estantería con los nuevos, siempre en ese orden.
5. **El último segundo contesta la pregunta del primero** y enlaza con él (aquí: «la casa sigue libre» – «¡Ocupado!»).
6. Entre 24 y 28 segundos, con un cambio de plano o un golpe cada segundo, y «hus hus hus» hacia la mitad.
No repetir nombres ni chistes de los días anteriores. Los nombres, solo de pila o apodo.
