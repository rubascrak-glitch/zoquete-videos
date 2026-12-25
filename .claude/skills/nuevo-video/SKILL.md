---
name: nuevo-video
description: Proceso fijo para crear cada vídeo largo del canal (tema, miniatura, título, guion, revisión cada 15 segundos, final enlazado y lectura de datos). Usar al empezar, escribir o revisar cualquier vídeo del canal.
---
# Nuevo vídeo, paso a paso

Método sacado del vídeo `7iBBMzJmhi8` (Argo YTA). Se copia la estructura, nunca frases, imágenes ni datos. No se escribe el guion hasta tener miniatura y título.

## 1. Diagnóstico del vídeo anterior
Pedir a la persona dos números de YouTube Studio y arreglar primero lo que falle:
- CTR por debajo del 6 %: fallan miniatura y título.
- Duración media por debajo del 25-30 %: falla el guion. Buscar en la gráfica de retención el segundo exacto de cada caída.
(Son los umbrales de Argo, no cifras oficiales.) Con el primer vídeo no hay datos: saltar.

## 2. Miniatura primero, título después
- Tres propuestas de miniatura. Una sola cosa en la imagen: lo que pasa en el vídeo. Tres palabras como mucho, que digan lo que el título no dice.
- Prueba de un segundo: reducir a 168x94, tapar el título. Si no se entiende de qué va, se descarta.
- Buscar en Nexlev los vídeos con más visitas del tema y copiar la FORMA del título. Comprobar las visitas con `youtube_video_details`: el buscador las devuelve cortadas.

- La miniatura enseña algo que pasa en el vídeo, nunca algo que el vídeo desmiente (la primera mostraba coches en el espacio y el guion dice que no llegas).
- Formas que funcionan: antes/después con el mismo objeto en las dos mitades, o un solo objeto enorme con una cifra. `motor/mini_calle.py` (fondo) y `motor/mini_texto2.js` (letras).
- Verla también CON el título debajo, a tamaño de móvil: la imagen contesta a la pregunta del título y se ve de quién habla (si el título dice «la Tierra», la Tierra sale). Causa a un lado y efecto al otro funciona bien (`motor/mini_tierra.py` + `motor/mini_texto3.js`).
- Para los vídeos de «cómo crecer», el dueño quiere: fondo azul, el número de pasos enorme en letra plana con borde negro a la izquierda (sin personaje ni letras 3D), UNA palabra enorme arriba («cópialo») y un portátil con la cifra real y una subida (`portatil` en `motor/estudio.py` + `motor/mini_guru.js` con NUM y PASOS). El título no repite el número de pasos, y la descripción avisa de que la curva es un dibujo.
- Los vídeos de «cómo crecer» van en el canal «Crece Sin Cara» (`canal/crece-sin-cara/`), con su personaje 2D: el gurú con cabeza de tele. Nada de peones ni personaje en 3D.
- Dejar dos versiones para usar «Probar y comparar» en YouTube Studio.

## 3. Primeros segundos
- Escribir tres arranques. Marcar en rojo cada frase que no sea lo que promete la miniatura y quitarla.
- Frase 1: lo que la persona vino a ver. Frase 2: abre una pregunta que se responde quedándose. Sin saludo ni presentación.

## 4. Mitad del vídeo
- Cada 10-15 segundos algo que no se espera: dato, giro o pregunta.
- Abrir la siguiente pregunta antes de cerrar la anterior.
- Generar la voz y pasar `python3 motor/revisa.py linea.json`. El programa solo caza lo mecánico: leer también cada trozo y marcar en rojo el que no aporte nada nuevo. Reescribir hasta que no quede ninguno.

## 5. Final
- La respuesta principal va al final de verdad. Prohibido "en resumen", "para terminar" y "gracias por ver".
- Última frase: una pregunta que responde OTRO vídeo nuestro. Decidir ese vídeo antes de publicar.

## 6. Lo que casi nadie hace
- Cada minuto, al menos una cosa que solo podría decir el dueño del canal: opinión, broma o algo que le pasó.
- Las anécdotas se le piden a la persona. No inventar vivencias y presentarlas como reales.
- Nada de guion de IA tal cual ni copia de un viral: YouTube puede no monetizarlo por contenido reutilizado.

## Montaje con ritmo (así lo quiere el dueño del canal)
- Subtítulos dentro del vídeo, siempre: frases de hasta 25 letras que entran con rebote, cifras en amarillo, peligro en rojo y claves en azul. `motor/captions.py` los saca de la voz.
- Zoom seco al cambiar de frase, empujón en cada corte, temblor y destello en los impactos (`HIT` en `motor/monta.js`). Destellos suaves y separados, por la gente con fotosensibilidad.
- Algo nuevo en pantalla cada 3-4 segundos de media y nunca más de 10 sin cambio (`LISTA=1` en `monta.js` saca los momentos).
- Música de verdad, con batería, bajo y la melodía del canal (`motor/musica.py`), que cambia de ánimo en cada parte y se calla un instante antes de los golpes. Unos 10 dB por debajo de la voz medidos entre 300 y 6.000 Hz, que es lo que suena en un móvil: los fondos graves no se oyen.
- Efectos en cada corte, zoom y cifra, sin tapar la voz. Comprobar con una transcripción automática.
- Orden: `captions.py` -> `SUBS=subs.json LISTA=1 monta.js` -> `sonido.py ... eventos.json subs.json` -> `SUBS=subs.json monta.js`.
- Revisar el vídeo entero en miniaturas y buscar manchas negras: la cámara puede meterse dentro de un objeto.

- Zooms variados, nunca el mismo dos veces seguidas: golpe al centro, a un tercio, alejarse, rebote, giro suave, lento y triple; y cada corte entra de una forma (`ZO` y `EN` en `motor/explica.js`).

## Vídeos de «cómo crecer» (así los quiere el dueño)
- Tono de gurú con humor, pero sin inventar títulos, ingresos ni resultados propios.
- Demostrar cada paso con un vídeo REAL de otro canal que haya funcionado, con visitas comprobadas y fecha. Nunca sacar los vídeos propios con pocas visitas.
- No usar imágenes del otro canal: recrear la escena con muñecos, decir en pantalla que es una recreación y enlazar el original.
- Comparar el vídeo bueno con los flojos del mismo canal: así se ve qué cambió.

## Versión vertical (TikTok, Shorts, Reels)
- ESTILO ACTUAL, pedido por el dueño: profesional, tipo After Effects, sin personaje ni dibujos. `motor/pro.js` + `videos/04-cortos/escenas_pro.js` + `sonido_pro.py`: fondo negro con textura, letra Inter que entra desenfocada, contadores que ruedan, paneles, gráficas y planos 3D del vídeo largo. Los datos inventados de los paneles llevan la etiqueta «Ejemplo». Lo del gurú de la tele que sigue abajo es el estilo anterior.
- Dura unos 3 minutos y nunca más de 2:59, para que valga también en Shorts. Es 2D: el gurú con cabeza de tele y las escenas dentro de su pantalla.
- Guion aparte, no un recorte del largo: el gancho en la primera frase, algo nuevo cada segundo o dos y el cierre manda al vídeo entero.
- Ejemplo completo en `videos/03-tiktok-6-pasos/`. Orden: `voz.py` -> `captions.py` -> `vertical.js ... lista ev.json` -> `sonido.py` -> `vertical.js ... i/8` por trozos. Con `hoja` se ven imágenes sueltas y con `portada` se saca la portada.
- La portada dice lo mismo que el título (tema, «sin cara» y la cifra), con todo dentro de los 1080x1440 centrales, que es lo que enseña la cuadrícula del perfil.
- Nada importante en los bordes: arriba 130 px, abajo 400 px y a la derecha 140 px los tapa la aplicación.

## Antes de publicar
- Más de 8 minutos. Cada dato, con su fuente en la descripción.
- Imagen realista en 3D, sin personaje. Créditos de los modelos que lo exijan.
- Marcar en YouTube el contenido alterado o sintético si procede, y decir que la voz es de IA si lo es.
