# Cómo hacer un Short de Zoquete

## Formato nuevo (desde el 24 de diciembre): úsalo por defecto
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
