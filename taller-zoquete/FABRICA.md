# Cómo hacer un Short de Zoquete

## Formato LARGO (desde el 25 de diciembre): manda sobre todo lo de abajo
Medido el 25 de diciembre: 5 de los 6 virales de referencia duran de 108 a 178 s, con unas 11 palabras por frase, 3,3 palabras por segundo y UN solo narrador. Los nuestros duraban de 21 a 48 s, con 4 o 5 palabras por frase, 4,5 palabras por segundo y una interrupción de Zoquete cada 2 a 5 s. La celda rosa del canal (80 s) conserva al 73 % de la gente hasta el final.
- Duración: 75 a 110 s. Un narrador cuenta la historia seguida y en segunda persona ("Compras una casa vieja y en el sótano hay…").
- Frases de 9 a 14 palabras, unidas con "así que", "pero", "y entonces". Velocidad de voz más tranquila: 3,3 a 3,8 palabras por segundo.
- Zoquete es el protagonista que lo vive. Habla 3 o 4 veces como mucho, nunca para cortar la explicación.
- Cadena: problema, solución, la solución crea otro problema peor; al menos cuatro eslabones. El final responde a la primera frase.
- La suscripción se pide UNA vez, al final, en una frase corta.
- Menos texto gigante, círculos y confeti: solo en los dos o tres golpes de la historia.
- Pasa la medición antes de grabar: palabras por frase, palabras por segundo y cambios de voz.

## Formato anterior (24 de diciembre)
- Motivo: la celda rosa (historia real, 80 s) se vio 87 s de media; los cortos de 25 s, unos 10 s.
- Ejemplo completo: `shorts/24-fuga`. Una sola historia real de 50 a 80 s, con un misterio en la primera frase que se resuelve al final. Zoquete es un personaje DENTRO de la historia, no alguien que la comenta.
- Pon `// ARTE` en la primera línea de `escena.js` para cargar `taller/arte.js`: `hum` (personas), `pz` (Zoquete con placa), `papel`, `muro`, `suelo`, `sombra`, `luz`, `haz`, `lamp`, `motas`, `borr`, `tubo`.
- Cada escena: fondo, personajes, primer plano y una luz. Cambio visual cada segundo, más o menos.
- La suscripción se pide dentro de la historia (hacia el segundo 13) y al final. Nada de pedirla en el arranque.
- Comprueba los datos reales en dos fuentes y no digas lo que no puedas confirmar.
- Hoja de control: `herramientas/hj.py <episodio> [líneas] [fotogramas por línea]`.

## Pasos

0. Si no existe `/home/user/zoquete/taller`: clonar la rama `videos` y ejecutar `bash taller-zoquete/preparar.sh`. T=/home/user/taller-tmp
1. **Tema.** `python3 -I $T/sem.py` lista los Shorts en español con más visitas subidos esta semana. Elegir uno que encaje: regla absurda ("En mi pueblo…"), cárcel o historia real sorprendente, fecha del calendario, o segunda parte de lo que mejor vaya en el canal. Copiar la estructura, nunca el guion palabra por palabra ni los dibujos.
2. **Datos.** Las historias reales se comprueban con dos fuentes antes de escribir.
3. **Guion** (`shorts/NN-nombre/guion.py`, copiar el formato de `20-uvas`). Acción desde el fotograma 0, sorpresa antes de 1 s, primera frase de menos de 1,8 s, Zoquete responde a los 2 s. 20-35 s; hasta 50 si es una historia. Sin números sueltos ni palabras que se confundan al oírlas. Cierre: un remate, "like y suscríbete" ligado al chiste y una pregunta para que comenten.
4. **Voces:** `cd /home/user/zoquete; python3 taller/voces.py $T/voz shorts/NN` (repetir líneas: añadir `3,7`). Repetir o cambiar las que bajen de 0,9.
5. **Animación** (`escena.js`): copiar las piezas de `18-casa`, `19-rotulador` o `20-uvas`.
6. **Música:** una canción CC0 sin usar en `taller/musica/NN-nombre.mp3` (repositorio SoundSafari/CC0-1.0-Music). Después `python3 taller/mezcla.py shorts/NN`.
7. **Revisar los dibujos:** `python3 $T/hoja.py NN` y mirar `$T/H_NN.png`: nada cortado, nada tapado.
8. **Vídeo:** `bash $T/todo_v6.sh NN`, unos 90 s; mejor en segundo plano.
9. **Comprobar:** `bash $T/ver_v6.sh NN` (1080x1920, -14 LUFS, pico por debajo de -1) y `python3 $T/oye_v6t.py NN` (0,9 o más).
10. **Publicar:** copiar a la raíz de la rama `videos` como `NN-nombre.mp4` con el número siguiente, añadirlo al final de `calendario.json` y enviarlo al usuario como `NN.mp4`.

### Plantilla que mejor funciona: «tapas un fallo y aparece otro peor»
«Haces X y ya tienes Y. Pero… Así que pones… Eso se llama…». Cada eslabón: problema → arreglo → nombre real de la pieza → problema nuevo y gracioso. Mínimo 4 eslabones, un personaje que vuelve (la paloma), y un final que responde a la primera frase. Ejemplo hecho: `29-chimenea`.
Canales que la usan (en inglés, unos dos meses de vida): You Made It, You Built It, Anectory, The Building Box, You Build and Fix, You Change History. Temas probados: piscina, sótano, carretera, tejado, presa, cueva, fosa séptica, puente.
Voz: en guion.py `VOZ=.86;VELOZ=.94;AIRE=.95` da unas 3,75 palabras por segundo. `AVISO=-1` quita el aviso de suscribirse a mitad.

## Regla de ideas (manda sobre lo demás)
El usuario solo quiere ideas que ya estén petando. Antes de escribir un guion:
1. Ejecuta `python3 -I /home/user/taller-tmp/peta.py` (cópialo de `herramientas/`, junto a `comp.py`) y mira las visitas por hora de los Shorts recientes.
2. Elige un tema con más de 100.000 visitas en dos canales distintos, como mínimo, y mejor si uno es de esta semana.
3. Busca el tema concreto: si hay decenas de copias recientes con unas 1.000 visitas (Alcatraz, el hombre del aeropuerto), está quemado; elige otro.
4. Guarda los enlaces y las visitas y enséñaselos al usuario con el vídeo.
5. Copia la idea y la forma de contarla, no el guion ni los dibujos, y comprueba los datos.
6. Vale en español o en inglés (lo dijo el usuario): si ha explotado en inglés, se cuenta en español. `herramientas/copias.py "tema"` dice cuántas copias hay ya y con qué visitas.
7. NexLev (plan gratis): funcionan `search_shorts_niche_finder_channels` (canales nuevos con `firstUploadAfter`), `get_video_transcript` y `get_bulk_video_transcripts` (2 al día) para leer la estructura.
Canales nuevos de los que sacar temas (todos animación, empezaron hace menos de 4 meses): The Why Side, TheRealWhy, Things Explained, Weird Scenarios, QuirkyShift, Curious Q, Peekr3D, Curiously Engineered.
Estructura que se repite: gancho con peligro o contradicción en la primera frase, una explicación por imagen, "y hay algo peor" a la mitad y última frase corta con giro. Entre 38 y 70 segundos.
Ejemplo de formato: `shorts/26-bolos` (objeto cotidiano con un secreto).

## ESTILO ACTUAL (desde el 26 de diciembre): decorado 3D + personajes 2D

Lo pidió el dueño del canal: «a partir de ahora escenarios 3D y personajes 2D como Zoquete y los stickmans». Todos los vídeos nuevos van así.

- `taller/tresd/mundo.js`: pueblo 3D (calle mayor, plaza con fuente, iglesia, casa azul, pradera de fiestas, Pisa). Se construye con `Obra` (caja, casa, árbol, farola, banderas).
- `taller/tresd/gente.js`: vecinos 2D. `zq({piel,coco,cara,ropa,mouth,inf,...})` es un zoquete; `palo({...})` es un muñeco de palo. `inf:1` lo hincha como un globo.
- `taller/tresd/teatro.js`: luz de `dia` o `tarde`, sombras, humo, agua, confeti, cuerdas, gentío.
- Episodio: `guion.py` (voces y efectos) + `escena3d.js` (planos: cámara, a dónde mira, actores). Ejemplo completo: `shorts/30-presumir`.
- Hoja de prueba: `node taller/render3d.js <ep> hoja <carpeta> t1,t2,...`. Vídeo: `node taller/render3d.js <ep> <carpeta>` (reanuda si se corta) y luego ffmpeg como siempre.
- Antes de la primera vez: `cd taller/tresd && npm i three`.
- Encuadre: el ancho visible es unas 0,5 veces la distancia. Dos personajes juntos piden 8 m o más. Los subtítulos van en y=1470, por debajo de los pies.
- El sonido «hus»: línea `('H','hus hus hus',1,.1)` en el guion; lo crea `taller/hus.py`.
  Es un chillido corto de juguete de goma, siempre en grupos de tres, recreado midiendo el original (no usa audio ajeno). `HUS={linea:segundos}` en el guion fija su duración para que no se mueva el resto.
- **Voz del narrador** (la pidió parecida a la del Reel de referencia): `SID` 5 con `AGUDO={'N':3.5}` en el guion, `VOZ=.9`. Da unos 155 Hz, joven y cercana. Usarla en todos los vídeos nuevos. No clonar voces de otras personas.
- **Todos los objetos van en 3D** (`taller/tresd/objetos.js`: pan, hogaza, cesta, horno, tortilla, croquetas, copa, troncos, movil, reloj, `papel(svg)`). En la mano: `manoR:'@pan;rz=1.12;s=1.12;dz=.06'` (parámetros rx, ry, rz, s, dx, dy, dz, mz, mano=0). Sueltos: `cosa('horno')` y `cosas:{horno:{x,y,z,s}}`. Si falta uno, se añade a `OBJ`.
- Casas con detalle cerca de cámara: `casa(O,x,z,giro,{lujo:1,vigas,balcon,buhar})`; las del fondo, sin `lujo`.
- Si se cambia un modelo hay que borrar los fotogramas anteriores y dibujar de nuevo todo.
- Portada desde una imagen: `node taller/portada.js salida.png imagen.jpg 0 1330 '#FFD21F' 'LINEA 1' 'LINEA 2' 1.06 540 920` (sin los tres últimos valores deja una franja abajo).
- Formato que funciona: «En mi pueblo, si haces X, te pasa Y». Regla absurda, tres vecinos, cada vez más grande, y un final tierno que da la vuelta a la regla. Textos y chistes propios siempre.
- Versiones: `herramientas/dos3d.sh` saca la de Instagram (SEGUIR) y la de YouTube (SUSCRÍBETE, fotogramas finales con `SUSCR=1`). `LIMPIO=1` quita los textos para hacer portadas. Control de voz: `herramientas/oye3d.py`.
- Serie «Día N» (seguidores = vecinos), solo Instagram: `shorts/31-vecinos`. Cada entrega lleva el número real de seguidores del día y 3-5 vecinos con el nombre de quien haya comentado; botón SEGUIR 3 veces y «hus» dos veces. A los 50.000 se abre la tapa de la fuente. No va en `calendario.json`: dice 23 seguidores.
- Dato del 26-12-2026: «Cada suscriptor es un ladrillo» dio 81 suscriptores con 4.597 visitas (1 de cada 57); la pista de hielo, 5 con 3.938. Los vídeos donde el suscriptor cuenta convierten mucho mejor: mantener la serie «Día N». Versión de YouTube del Día 1: `shorts/31-vecinos-yt` (número 28), render con SUSCR=1.
