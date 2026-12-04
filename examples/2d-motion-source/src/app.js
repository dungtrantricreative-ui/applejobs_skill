import { DURATION, HEIGHT, renderAt as drawDemo, WIDTH } from './demo.js';

const canvas = document.querySelector('#composition');
const ctx = canvas.getContext('2d', { alpha: false });

export function renderAt(seconds) {
  const time = Math.max(0, Math.min(DURATION - 1 / 30, Number(seconds) || 0));
  if (canvas.width !== WIDTH || canvas.height !== HEIGHT) {
    canvas.width = WIDTH;
    canvas.height = HEIGHT;
  }
  drawDemo(ctx, time);
}

window.renderAt = renderAt;
window.addEventListener('hf-seek', (event) => {
  const time = event.detail?.time;
  if (Number.isFinite(time)) renderAt(time);
});
renderAt(0);
