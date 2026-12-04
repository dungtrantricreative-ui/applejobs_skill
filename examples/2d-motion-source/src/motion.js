export const clamp = (value, min = 0, max = 1) => Math.min(max, Math.max(min, value));

export const lerp = (from, to, amount) => from + (to - from) * amount;

export function smoothstep(value) {
  const x = clamp(value);
  return x * x * (3 - 2 * x);
}

export function easeOutCubic(value) {
  const x = clamp(value);
  return 1 - (1 - x) ** 3;
}

export function spring(time, start, { stiffness = 175, damping = 20 } = {}) {
  const dt = Math.max(0, time - start);
  if (dt === 0) return 0;
  const omega = Math.sqrt(stiffness);
  const zeta = damping / (2 * omega);
  if (zeta < 1) {
    const wd = omega * Math.sqrt(1 - zeta * zeta);
    return 1 - Math.exp(-zeta * omega * dt) * (
      Math.cos(wd * dt) + (zeta * omega / wd) * Math.sin(wd * dt)
    );
  }
  return 1 - Math.exp(-omega * dt) * (1 + omega * dt);
}

export function phase(time, start, duration) {
  return easeOutCubic((time - start) / duration);
}
