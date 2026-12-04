import * as THREE from 'three';

const W = 720;
const H = 1280;
const DURATION = 12;
const canvas = document.querySelector('#stage');

const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.08;

const scene = new THREE.Scene();
scene.background = new THREE.Color('#eee9df');
scene.fog = new THREE.Fog('#eee9df', 13, 28);
const camera = new THREE.PerspectiveCamera(48, W / H, 0.1, 80);

scene.add(new THREE.HemisphereLight('#f8f1e4', '#766c5c', 1.75));
const key = new THREE.DirectionalLight('#fff1d5', 4.2);
key.position.set(5, 7, 6);
scene.add(key);
const fill = new THREE.DirectionalLight('#aab3ae', 2.0);
fill.position.set(-6, 2, -4);
scene.add(fill);
const warmRim = new THREE.PointLight('#bd6941', 38, 18, 2);
warmRim.position.set(2.8, 3.0, -2.0);
scene.add(warmRim);

const mat = (color, metalness = 0.1, roughness = 0.5) => new THREE.MeshStandardMaterial({ color, metalness, roughness });
const M = {
  iron: mat('#4d4b43', 0.76, 0.29),
  steel: mat('#aaa89d', 0.82, 0.24),
  brass: mat('#ad7845', 0.72, 0.28),
  dark: mat('#282720', 0.3, 0.42),
  paper: mat('#d9cfbb', 0.06, 0.9),
  red: mat('#b84432', 0.34, 0.31),
  glass: new THREE.MeshPhysicalMaterial({ color: '#d9e0dc', roughness: 0.08, metalness: 0.05, transmission: 0.72, thickness: 0.18, transparent: true, opacity: 0.48 }),
};

const floor = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), mat('#d8d0c2', 0, 0.95));
floor.rotation.x = -Math.PI / 2;
floor.position.y = -2.65;
scene.add(floor);

const rig = new THREE.Group();
scene.add(rig);
const moving = [];
const gears = [];
const hands = [];

function mesh(geometry, material, parent, position = [0, 0, 0], name = '') {
  const object = new THREE.Mesh(geometry, material);
  object.position.set(...position);
  object.name = name;
  parent.add(object);
  return object;
}

function cylinder(radiusTop, radiusBottom, height, material, y, radial = 96, name = '') {
  const object = mesh(new THREE.CylinderGeometry(radiusTop, radiusBottom, height, radial), material, rig, [0, y, 0], name);
  return object;
}

// Main stack: base, retaining rings, inner plate and crystal are separate authored parts.
cylinder(2.35, 2.45, 0.24, M.iron, -1.48, 128, 'machined foundation');
cylinder(2.18, 2.20, 0.18, M.brass, -1.27, 128, 'brass retaining ring');
const lowerRing = mesh(new THREE.TorusGeometry(2.08, 0.085, 18, 128), M.steel, rig, [0, -1.12, 0], 'lower rolled rim');
lowerRing.rotation.x = Math.PI / 2;
const plate = cylinder(1.94, 1.94, 0.18, M.paper, -0.99, 128, 'engraved instrument plate');
const innerRim = mesh(new THREE.TorusGeometry(1.83, 0.045, 16, 128), M.brass, rig, [0, -0.84, 0], 'inner brass rim');
innerRim.rotation.x = Math.PI / 2;
const glass = mesh(new THREE.CylinderGeometry(2.13, 2.13, 0.055, 128), M.glass, rig, [0, -0.66, 0], 'liftable crystal');
moving.push({ object: glass, closedY: -0.66, explodedY: 1.15, delay: 4.05, duration: 0.8 });

// Dial markings: instancing keeps the repeated geometry efficient while each detail is deterministic.
const tickGeometry = new THREE.BoxGeometry(0.045, 0.025, 0.20);
const tickMesh = new THREE.InstancedMesh(tickGeometry, M.iron, 60);
const dummy = new THREE.Object3D();
for (let i = 0; i < 60; i += 1) {
  const angle = (i / 60) * Math.PI * 2;
  const radius = i % 5 === 0 ? 1.61 : 1.68;
  dummy.position.set(Math.sin(angle) * radius, -0.865, Math.cos(angle) * radius);
  dummy.rotation.set(0, angle, 0);
  dummy.scale.set(i % 5 === 0 ? 1.5 : 0.68, 1, 1);
  dummy.updateMatrix();
  tickMesh.setMatrixAt(i, dummy.matrix);
}
tickMesh.instanceMatrix.needsUpdate = true;
rig.add(tickMesh);

const numeralPucks = [];
for (let i = 0; i < 12; i += 1) {
  const angle = (i / 12) * Math.PI * 2;
  const puck = mesh(new THREE.CylinderGeometry(0.095, 0.095, 0.045, 24), i === 0 ? M.red : M.brass, rig,
    [Math.sin(angle) * 1.43, -0.82, Math.cos(angle) * 1.43], `index marker ${i + 1}`);
  numeralPucks.push(puck);
}

// A layered gear train with independent centers, tooth blocks, shafts and collars.
function makeGear({ x, z, radius, teeth, material, y, speed, label }) {
  const group = new THREE.Group();
  group.position.set(x, y, z);
  group.name = label;
  rig.add(group);
  const ring = mesh(new THREE.TorusGeometry(radius * 0.78, radius * 0.12, 14, 64), material, group, [0, 0, 0], `${label} rim`);
  ring.rotation.x = Math.PI / 2;
  mesh(new THREE.CylinderGeometry(radius * 0.54, radius * 0.54, 0.08, 48), M.dark, group, [0, 0, 0], `${label} web`);
  mesh(new THREE.TorusGeometry(radius * 0.26, radius * 0.045, 10, 40), M.steel, group, [0, 0.04, 0], `${label} hub collar`).rotation.x = Math.PI / 2;
  const tooth = new THREE.BoxGeometry(radius * 0.24, 0.13, radius * 0.42);
  for (let i = 0; i < teeth; i += 1) {
    const a = (i / teeth) * Math.PI * 2;
    const block = mesh(tooth, material, group,
      [Math.sin(a) * radius, 0, Math.cos(a) * radius], `${label} tooth ${i + 1}`);
    block.rotation.y = a;
  }
  for (let i = 0; i < 3; i += 1) {
    const a = (i / 3) * Math.PI * 2;
    const spoke = mesh(new THREE.BoxGeometry(radius * 0.78, 0.055, radius * 0.075), M.brass, group,
      [Math.sin(a) * radius * 0.37, 0.055, Math.cos(a) * radius * 0.37], `${label} spoke ${i + 1}`);
    spoke.rotation.y = a;
  }
  gears.push({ group, speed, base: 0 });
  return group;
}

makeGear({ x: -0.72, z: -0.15, radius: 0.58, teeth: 18, material: M.brass, y: -0.63, speed: 0.72, label: 'primary escapement gear' });
makeGear({ x: 0.64, z: 0.22, radius: 0.43, teeth: 14, material: M.steel, y: -0.55, speed: -0.96, label: 'secondary transfer gear' });
makeGear({ x: 0.1, z: -0.96, radius: 0.29, teeth: 12, material: M.red, y: -0.49, speed: 1.24, label: 'small timing wheel' });
makeGear({ x: 0.98, z: -0.84, radius: 0.21, teeth: 10, material: M.brass, y: -0.45, speed: -1.55, label: 'auxiliary idler' });

// Bridges and fasteners establish how the assemblies are mounted rather than floating independently.
const bridgeA = mesh(new THREE.BoxGeometry(2.5, 0.09, 0.22), M.steel, rig, [0, -0.36, 0.02], 'cross bridge A');
bridgeA.rotation.y = 0.30;
const bridgeB = mesh(new THREE.BoxGeometry(1.9, 0.075, 0.18), M.brass, rig, [0.13, -0.25, 0.12], 'cross bridge B');
bridgeB.rotation.y = -0.62;
const screwPositions = [
  [-1.87, -0.70, -0.82], [1.87, -0.70, -0.82], [-1.87, -0.70, 0.82], [1.87, -0.70, 0.82],
  [-1.02, -0.69, -1.77], [1.02, -0.69, -1.77], [-1.02, -0.69, 1.77], [1.02, -0.69, 1.77],
];
for (let i = 0; i < screwPositions.length; i += 1) {
  const screw = mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.08, 24), M.brass, rig, screwPositions[i], `retainer screw ${i + 1}`);
  mesh(new THREE.BoxGeometry(0.13, 0.02, 0.024), M.dark, screw, [0, 0.052, 0], `screw slot ${i + 1}`);
}

// Three raised posts, stepped collars and pins give the assembly a second spatial plane.
for (let i = 0; i < 3; i += 1) {
  const angle = 0.35 + (i / 3) * Math.PI * 2;
  const x = Math.sin(angle) * 1.23;
  const z = Math.cos(angle) * 1.23;
  const post = mesh(new THREE.CylinderGeometry(0.055, 0.075, 0.38, 18), M.steel, rig, [x, -0.46, z], `support post ${i + 1}`);
  mesh(new THREE.TorusGeometry(0.09, 0.025, 10, 32), M.red, rig, [x, -0.25, z], `support collar ${i + 1}`).rotation.x = Math.PI / 2;
  moving.push({ object: post, closedY: -0.46, explodedY: 0.72, delay: 4.15 + i * 0.12, duration: 0.68 });
}

// A shaft and three hands form the hero silhouette; each hand has its own pivot and event.
const shaft = mesh(new THREE.CylinderGeometry(0.105, 0.105, 0.25, 32), M.brass, rig, [0, -0.46, 0], 'central spindle');
for (const [index, length, width, material] of [[0, 0.88, 0.055, M.iron], [1, 1.18, 0.033, M.steel], [2, 1.40, 0.018, M.red]]) {
  const pivot = new THREE.Group();
  pivot.position.set(0, -0.30 + index * 0.025, 0);
  rig.add(pivot);
  const hand = mesh(new THREE.BoxGeometry(width, 0.035, length), material, pivot, [0, 0, length * 0.43], `hand ${index + 1}`);
  mesh(new THREE.SphereGeometry(width * 1.7, 16, 12), material, pivot, [0, 0.02, length * 0.86], `hand counterweight ${index + 1}`);
  hands.push({ pivot, speed: [0.35, -0.11, 1.8][index], phase: index * 0.46 });
}

// A pair of peripheral measuring arcs and a calibration pointer add graphic context.
for (const [radius, arc, color, y] of [[2.70, Math.PI * 1.24, M.iron, -1.68], [2.90, Math.PI * 0.72, M.brass, -1.63]]) {
  const curve = new THREE.TorusGeometry(radius, 0.018, 8, 100, arc);
  const arcMesh = mesh(curve, color, rig, [0, y, 0], 'calibration arc');
  arcMesh.rotation.x = Math.PI / 2;
}
const pointer = mesh(new THREE.ConeGeometry(0.11, 0.38, 4), M.red, rig, [0, -1.58, 2.56], 'calibration pointer');
pointer.rotation.x = Math.PI / 2;

// A few nonfunctional-but-story-specific set objects: measuring rule, loupe, and folded note.
const note = mesh(new THREE.BoxGeometry(1.2, 0.035, 0.72), M.paper, scene, [-3.6, -2.2, 0.5], 'field note card');
note.rotation.y = -0.22;
for (let i = 0; i < 5; i += 1) {
  const mark = mesh(new THREE.BoxGeometry(0.42 - (i % 2) * 0.12, 0.012, 0.018), M.iron, note, [-0.24 + i * 0.045, 0.028, -0.18 + i * 0.085], `ink line ${i + 1}`);
  mark.rotation.y = 0.1;
}
const loupeRing = mesh(new THREE.TorusGeometry(0.36, 0.045, 16, 48), M.brass, scene, [3.0, -1.66, -0.18], 'inspection loupe ring');
loupeRing.rotation.x = Math.PI / 2;
mesh(new THREE.CylinderGeometry(0.055, 0.08, 0.82, 20), M.dark, scene, [3.25, -1.74, 0.42], 'loupe handle').rotation.x = 0.82;
const ruler = mesh(new THREE.BoxGeometry(2.1, 0.07, 0.25), M.iron, scene, [-2.8, -2.43, -1.9], 'steel measuring rule');
ruler.rotation.y = -0.3;

const cameraShots = [
  { start: 0, end: 2.6, from: [5.5, 3.2, 8.8], to: [4.0, 2.1, 6.4], lookFrom: [0, -0.4, 0], lookTo: [0, -0.4, 0], fovFrom: 48, fovTo: 46 },
  { start: 2.6, end: 5.8, from: [3.2, 1.8, 6.0], to: [1.5, 0.3, 3.0], lookFrom: [0, -0.4, 0], lookTo: [-0.35, -0.5, -0.28], fovFrom: 46, fovTo: 34 },
  { start: 5.8, end: 8.1, from: [0.2, 8.5, 0.1], to: [-0.7, 7.3, 0.4], lookFrom: [0, -0.55, 0], lookTo: [0, -0.48, 0], fovFrom: 47, fovTo: 49 },
  { start: 8.1, end: 12, from: [-5.6, 1.8, 5.6], to: [-4.0, 1.4, 4.2], lookFrom: [0, -0.3, 0], lookTo: [0, -0.28, 0], fovFrom: 50, fovTo: 47 },
];

const clamp01 = (x) => Math.min(1, Math.max(0, x));
const ease = (x) => { const t = clamp01(x); return t * t * (3 - 2 * t); };
const mix = (a, b, t) => a + (b - a) * t;
function smoothSegment(t, a, b) { return ease((t - a) / (b - a)); }
function vector(values) { return new THREE.Vector3(values[0], values[1], values[2]); }

function poseAt(timeSeconds) {
  const t = Math.max(0, Math.min(DURATION - 1 / 30, Number(timeSeconds) || 0));
  const shot = cameraShots.find((candidate) => t >= candidate.start && t < candidate.end) || cameraShots[cameraShots.length - 1];
  const shotP = ease((t - shot.start) / (shot.end - shot.start));
  camera.position.copy(vector(shot.from)).lerp(vector(shot.to), shotP);
  const target = vector(shot.lookFrom).lerp(vector(shot.lookTo), shotP);
  camera.lookAt(target);
  camera.fov = mix(shot.fovFrom, shot.fovTo, shotP);
  camera.updateProjectionMatrix();

  // Easing a group from assembled into exploded state, then back into place.
  const explode = smoothSegment(t, 4.05, 5.05) * (1 - smoothSegment(t, 8.85, 9.75));
  rig.position.y = 0.05 * Math.sin(Math.min(t, 2.9) * 0.9);
  for (const part of moving) {
    const local = smoothSegment(t, part.delay, part.delay + part.duration) * (1 - smoothSegment(t, 8.82, 9.6));
    part.object.position.y = mix(part.closedY, part.explodedY, local);
  }
  glass.rotation.z = 0.025 * Math.sin(Math.min(t, 2.9) * 0.8);
  for (const gear of gears) gear.group.rotation.y = gear.base + t * gear.speed * (1 - explode * 0.55);
  for (const hand of hands) hand.pivot.rotation.y = hand.phase + t * hand.speed;
  shaft.rotation.y = t * 0.22;
  bridgeA.rotation.z = 0.02 * Math.sin(t * 1.2);
  bridgeB.rotation.z = -0.025 * Math.sin(t * 0.9);

  key.intensity = mix(4.0, 5.1, smoothSegment(t, 6.2, 7.3));
  warmRim.intensity = mix(26, 45, smoothSegment(t, 8.8, 10.4));
  scene.fog.near = mix(13, 15.5, shotP);
  scene.fog.far = mix(28, 24, shotP);

  renderer.render(scene, camera);
}

window.renderAt = poseAt;
window.addEventListener('hf-seek', (event) => {
  const time = event.detail?.time;
  if (Number.isFinite(time)) poseAt(time);
});
window.__SCENE_READY = true;
poseAt(0);
