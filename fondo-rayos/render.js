// Uso: node render.js [ancho] [alto] [fps] [salida.mp4]
const { chromium } = require('playwright'), { spawn } = require('child_process'), path = require('path');
(async () => {
  const [w = 1920, h = 1080, fps = 60, out = 'fondo-rayos-loop.mp4'] = process.argv.slice(2);
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'fondo.html') + `?render&w=${w}&h=${h}`);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', fps, '-c:v', 'png', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise(r => ff.on('close', r));
  for (let i = 0; i < 10 * fps; i++) {
    const d = await p.evaluate(t => { draw(t); return cv.toDataURL('image/png').slice(22); }, i / fps);
    if (!ff.stdin.write(Buffer.from(d, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); process.exitCode = await done; await b.close();
})();
