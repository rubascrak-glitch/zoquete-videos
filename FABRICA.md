
## Miniaturas de los vídeos largos (estilo elegido por el usuario)
De día y con colores vivos; una cara enorme de susto en el centro; vecinos a los lados mirando; texto de 3 o 4 palabras arriba, en blanco con la palabra clave en amarillo y borde negro; fondo 3D desenfocado. La imagen enseña el momento que cuenta el título.
1. Escena en `shorts/50-mini/escena3d.js` (lista `CAPAS`, de atrás a delante, y `TEXTO`).
2. `ANCHO=1 LIMPIO=1 PNG=1 node taller/render3d.js shorts/50-mini hoja CARPETA 1,2,…,2n+3` (n = número de capas).
3. `python3 taller/mini_volumen.py CARPETA n salida.jpg` (da el volumen de muñeco y el color).
