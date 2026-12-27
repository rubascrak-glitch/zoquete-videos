
## Miniaturas de los vídeos largos (estilo elegido por el usuario)
3D real con luz de sol, colores naturales (la primera versión la rechazó por «muy saturada»), una cara enorme de susto en el centro, vecinos a los lados mirando, pueblo desenfocado y texto de 3 o 4 palabras arriba, en blanco con la palabra clave en amarillo. La imagen enseña el momento que cuenta el título.
1. Blender como módulo: `uv venv -p 3.13 bl && uv pip install -p bl/bin/python bpy==5.3.1 pillow shapely`.
2. La escena (personajes, gorros, mano, pueblo, cámara) está en `taller/mini3d.py`. Prueba: `bl/bin/python taller/mini3d.py prueba.png 640 12`; final: `… final.png 1920 36`.
3. `python3 taller/mini_texto.py final.png miniatura.jpg 'TEXTO BLANCO' 'AMARILLO' 152 112` (menos de 2 MB).
