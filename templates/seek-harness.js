const params = new URLSearchParams(location.search);
const config = {
  seed: Number(params.get('seed') || 1234),
  fps: Number(params.get('fps') || 30),
  duration: Number(params.get('duration') || 10),
  width: Number(params.get('width') || 1920),
  height: Number(params.get('height') || 1080),
};

function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const random = mulberry32(config.seed);
const listeners = [];

function poseAt(t) {
  throw new Error('poseAt(t) must be implemented per project');
}

function drawFrame(t) {
  const clamped = Math.max(0, Math.min(config.duration, t));
  poseAt(clamped);
  for (const listener of listeners) listener(clamped);
}

function renderAt(t) {
  drawFrame(t);
}

function onFrame(listener) {
  listeners.push(listener);
}

function clampDt(value) {
  return Math.min(value, 1 / 30);
}

function seekFromUrl() {
  const value = params.get('t');
  if (value === null) return false;
  renderAt(Number(value));
  window.__ready = true;
  return true;
}

window.addEventListener('error', (event) => {
  window.__runtimeError = String(event.message || event.error);
});
window.addEventListener('unhandledrejection', (event) => {
  window.__runtimeError = String(event.reason);
});

const harness = { config, random, poseAt, drawFrame, renderAt, onFrame, clampDt, seekFromUrl };
window.applejobs = harness;
window.renderAt = renderAt;

if (typeof window !== 'undefined') {
  const ready = seekFromUrl();
  if (!ready) {
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'visible') renderAt(0);
    });
  }
}

export { harness };
