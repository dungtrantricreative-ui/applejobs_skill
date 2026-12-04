# High-Craft 2D Motion Graphics & Infographic Patterns

## 1. Deterministic Spring & Easing Curves (Zero `requestAnimationFrame`)

Never move UI, text, or SVG elements linearly. Compute every transform purely from `timeSeconds` inside `poseAt(t)`:

```js
// Deterministic damped spring (0 -> 1) for crisp UI & Kinetic Typography
export function spring(t, startTime, { stiffness = 180, damping = 18 } = {}) {
  const dt = Math.max(0, t - startTime);
  if (dt === 0) return 0;
  const omega = Math.sqrt(stiffness);
  const zeta = damping / (2 * omega);
  if (zeta < 1) {
    const wd = omega * Math.sqrt(1 - zeta * zeta);
    return 1 - Math.exp(-zeta * omega * dt) * (Math.cos(wd * dt) + (zeta * omega / wd) * Math.sin(wd * dt));
  }
  return 1 - Math.exp(-omega * dt) * (1 + omega * dt);
}
```

## 2. Staggered Kinetic Typography (3–6 Frame Offset)

Never pop an entire sentence or group onto screen on the same frame. Stagger words or lines by `0.08s–0.14s` (`2–4 frames` at 30fps) with a `104% -> 100%` overshoot or upward mask reveal:

```js
function poseKineticWords(t, startTime, wordEls) {
  wordEls.forEach((el, i) => {
    const p = spring(t, startTime + i * 0.09, { stiffness: 220, damping: 16 });
    el.style.opacity = String(Math.min(1, p * 1.4));
    el.style.transform = `translateY(${(1 - p) * 28}px) scale(${0.96 + p * 0.04})`;
  });
}
```

## 3. Vox-Style Highlighter Sweep & SVG Path Drawing

Drive SVG `stroke-dashoffset` and CSS `clip-path` deterministically from `smoothstep(start, end, t)`:

```js
function drawSvgPath(pathEl, pathLength, t, start, end) {
  const p = smoothstep(start, end, t);
  pathEl.style.strokeDasharray = String(pathLength);
  pathEl.style.strokeDashoffset = String(pathLength * (1 - p));
}

function sweepHighlight(markEl, t, start, end) {
  const p = smoothstep(start, end, t);
  markEl.style.clipPath = `inset(0 ${(1 - p) * 100}% 0 0)`;
}
```

## 4. Animated Data Charts & Counters

Interpolate bar heights, donut arcs, and numeric counters with `easeOutCubic` so data lands with weight, and highlight the winning bar with accent color while dimming others:

```js
const value = Math.round(targetValue * easeOutCubic(clamp((t - start) / dur, 0, 1)));
counterEl.textContent = value.toLocaleString("vi-VN");
```

## 5. Staging & 2.5D Parallax

Keep **one focal idea per beat**: dim (`opacity: 0.25`) or slide out old cards before introducing new ones, and apply subtle `3–5%` scale push-in across background/midground/foreground layers.
