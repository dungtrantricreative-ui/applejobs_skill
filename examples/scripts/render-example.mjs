import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { existsSync } from 'node:fs';
import { mkdir } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';
import { createServer } from 'vite';

const examplesDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const repoRoot = path.resolve(examplesDir, '..');
const options = Object.fromEntries(process.argv.slice(2).filter((arg) => arg.startsWith('--'))
  .map((arg) => {
    const [key, ...value] = arg.slice(2).split('=');
    return [key, value.join('=') || 'true'];
  }));

const example = options.example || '2d-motion-source';
const projectDir = path.resolve(examplesDir, example);
if (!projectDir.startsWith(examplesDir + path.sep)) throw new Error('Invalid example path');
const fps = Number(options.fps || 30);
const duration = Number(options.duration || 12);
if (!Number.isInteger(fps) || fps < 1 || fps > 60) throw new Error('--fps must be an integer from 1 to 60');
if (!Number.isFinite(duration) || duration <= 0 || duration > 120) throw new Error('--duration must be in (0, 120]');
const output = path.resolve(options.out || path.join(projectDir, 'output.mp4'));
const width = 720;
const height = 1280;

let server;
let browser;
let ffmpeg;
let ffmpegDone;
try {
  server = await createServer({
    root: projectDir,
    configFile: false,
    logLevel: 'error',
    server: { host: '127.0.0.1', port: 0, strictPort: false },
  });
  await server.listen();
  const address = server.httpServer.address();
  const browserPath = process.env.CHROMIUM_PATH || (existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined);
  browser = await chromium.launch({
    headless: true,
    ...(browserPath ? { executablePath: browserPath } : {}),
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  page.on('console', (message) => { if (message.type() === 'error') console.error('Browser:', message.text()); });
  await page.goto(`http://127.0.0.1:${address.port}/`, { waitUntil: 'networkidle' });
  await page.waitForFunction(() => typeof window.renderAt === 'function');
  await page.addStyleTag({ content: '#composition { width: 720px !important; height: 1280px !important; max-width: none !important; border: 0 !important; box-shadow: none !important; }' });
  await page.evaluate(() => document.fonts?.ready);
  await page.evaluate(() => window.renderAt(0));

  await mkdir(path.dirname(output), { recursive: true });
  ffmpeg = spawn('ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y',
    '-f', 'image2pipe', '-vcodec', 'png', '-framerate', String(fps), '-i', 'pipe:0',
    '-an', '-vf', 'crop=720:1280:0:0', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-movflags', '+faststart', output,
  ], { stdio: ['pipe', 'ignore', 'pipe'] });
  let ffmpegError = '';
  ffmpeg.stderr.on('data', (chunk) => { ffmpegError = (ffmpegError + chunk.toString()).slice(-6000); });
  ffmpegDone = once(ffmpeg, 'close').then(([code]) => {
    if (code !== 0) throw new Error(`ffmpeg exited ${code}: ${ffmpegError}`);
  });

  const frameCount = Math.ceil(duration * fps);
  for (let frame = 0; frame < frameCount; frame += 1) {
    const seconds = frame / fps;
    await page.evaluate((time) => window.renderAt(time), seconds);
    const image = await page.locator('#composition').screenshot({ type: 'png', animations: 'disabled' });
    if (!ffmpeg.stdin.write(image)) await once(ffmpeg.stdin, 'drain');
    if (frame % fps === 0) console.log(`Rendered ${frame}/${frameCount} frames (${seconds.toFixed(2)}s)`);
  }
  ffmpeg.stdin.end();
  await ffmpegDone;
  console.log(`Saved ${output}`);
} catch (error) {
  if (ffmpeg && !ffmpeg.stdin.destroyed) ffmpeg.stdin.destroy();
  if (ffmpegDone) await ffmpegDone.catch(() => {});
  throw error;
} finally {
  if (browser) await browser.close();
  if (server) await server.close();
}
