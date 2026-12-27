
## Miniaturas de los vídeos largos (estilo elegido por el usuario)
3D real con luz de sol, colores naturales (la primera versión la rechazó por «muy saturada»), **simple: un solo protagonista asustado y una sola amenaza**, con el pueblo detrás, y texto de 3 o 4 palabras arriba, en blanco con la palabra clave en amarillo. Se tiene que entender sin conocer el canal: nada de nombres propios (nadie sabe quién es Periko), ni en la miniatura ni en el título.
1. Blender como módulo: `uv venv -p 3.13 bl && uv pip install -p bl/bin/python bpy==5.3.1 pillow shapely`.
2. La escena (personajes, gorros, mano, pueblo, cámara) está en `taller/mini3d.py`. Prueba: `bl/bin/python taller/mini3d.py prueba.png 640 12`; final: `… final.png 1920 36`.
3. `SAT=1.65 DOS=44 python3 taller/mini_texto.py final.png miniatura.jpg 'EN ESTE' 'PUEBLO...' 166 122 3` (texto en dos líneas arriba a la izquierda; menos de 2 MB). Al usuario le gusta con colores vivos, fondo con detalle y blancos limpios. El título termina la frase de la miniatura, no la repite.
