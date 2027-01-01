// Edu Consultancy "New Year 2027" greeting (10 s): 3D HTML stage (Three.js), the night version of Reel 4's maze world.
// No AI footage: everything is modelled in code. render(t) draws the frame at time t (seconds); render.py drives it at 30 fps.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';

const W = 1080, H = 1920;

// ------------------------------------------------------------------ timing (seconds), on the music's 0.6 s grid: beats at 0.5 + 0.6 n
export const T = {
  lamp: [0.5, 1.1, 1.7],          // "3", "2", "1": the gold countdown lamps
  zero: 2.3,                      // the guide line shoots, the pawn hops, the college lights
  guide1: 3.2,
  bursts: [3.5, 4.1, 4.4, 5.0, 5.6, 5.9, 6.5, 7.1, 7.4],   // firework bursts on beats / off-beats (shells rise 0.55 s before)
  rise0: 2.3, rise1: 4.7,         // camera cranes up to the college + sky
  push1: 8.2,                     // slow push-in on the lit college
  end0: 8.2, end1: 8.8,           // darken + blur under the end card
};

// ------------------------------------------------------------------ maze
const C = 9, R = 13, EC = 4;          // columns, rows, entrance + exit column (centre)
const S = 1;                          // cell size
const TH = 0.13, WH = 0.42;           // wall thickness, wall height
const N = 1, E = 2, So = 4, Wb = 8;
const DIRS = [[N, -1, 0], [E, 0, 1], [So, 1, 0], [Wb, 0, -1]];
const OPP = { 1: 4, 2: 8, 4: 1, 8: 2 };

function mulberry(seed) {
  return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}

function genMaze(seed) {                // growing tree (70 % newest, 30 % random): long corridors with many side branches
  const rnd = mulberry(seed);
  const open = [...Array(R)].map(() => Array(C).fill(0));
  const vis = [...Array(R)].map(() => Array(C).fill(false));
  const act = [[R - 1, EC]]; vis[R - 1][EC] = true;
  while (act.length) {
    const k = rnd() < 0.7 ? act.length - 1 : Math.floor(rnd() * act.length);
    const [r, c] = act[k];
    const nb = DIRS.filter(([, dr, dc]) => { const rr = r + dr, cc = c + dc; return rr >= 0 && rr < R && cc >= 0 && cc < C && !vis[rr][cc]; });
    if (!nb.length) { act.splice(k, 1); continue; }
    const [b, dr, dc] = nb[Math.floor(rnd() * nb.length)];
    open[r][c] |= b; open[r + dr][c + dc] |= OPP[b]; vis[r + dr][c + dc] = true; act.push([r + dr, c + dc]);
  }
  return open;
}

const key = (r, c) => r * 100 + c;
function neighbours(open, r, c) { return DIRS.filter(([b]) => open[r][c] & b).map(([, dr, dc]) => [r + dr, c + dc]); }

function solve(open) {                  // BFS entrance (bottom centre) -> exit (top centre)
  const prev = new Map(); const q = [[R - 1, EC]]; prev.set(key(R - 1, EC), null);
  while (q.length) { const [r, c] = q.shift(); if (r === 0 && c === EC) break;
    for (const [rr, cc] of neighbours(open, r, c)) if (!prev.has(key(rr, cc))) { prev.set(key(rr, cc), [r, c]); q.push([rr, cc]); } }
  const path = []; let cur = [0, EC]; while (cur) { path.push(cur); cur = prev.get(key(cur[0], cur[1])); }
  return path.reverse();
}

function longestFrom(open, start, from) { // longest corridor from start that never goes back to `from` (the maze is a tree)
  let best = [start];
  for (const n of neighbours(open, start[0], start[1])) {
    if (from && n[0] === from[0] && n[1] === from[1]) continue;
    const p = longestFrom(open, n, start); if (p.length + 1 > best.length) best = [start, ...p];
  }
  return best;
}

function analyse(seed) {
  const open = genMaze(seed); const path = solve(open); const L = path.length;
  const onPath = new Set(path.map(([r, c]) => key(r, c)));
  const cands = [];
  path.forEach(([r, c], i) => {
    for (const n of neighbours(open, r, c)) {
      if (onPath.has(key(n[0], n[1]))) continue;
      const br = longestFrom(open, n, [r, c]); const leaf = br[br.length - 1];
      cands.push({ i, cells: [[r, c], ...br], d: br.length, leaf });
    }
  });
  const pick = (f) => cands.filter(f).sort((a, b) => a.score - b.score);
  cands.forEach(k => k.score = 0);
  const b1s = cands.filter(k => k.d >= 2 && k.d <= 4 && k.leaf[1] < EC && k.leaf[0] >= R * 0.55 && k.i + k.d >= 7 && k.i + k.d <= 11);
  let best = null;
  for (const b1 of b1s) for (const b2 of cands.filter(k => k.i >= b1.i + 3 && k.d >= 2 && k.d <= 4 && k.leaf[1] > EC && k.leaf[0] >= R * 0.3 && k.leaf[0] <= R * 0.62))
    for (const b3 of cands.filter(k => k.i >= b2.i + 3 && k.d >= 2 && k.d <= 4 && k.leaf[1] < EC && k.leaf[0] <= R * 0.4 && L - k.i >= 8)) {
      const l2 = b1.d + (b2.i - b1.i) + b2.d, l3 = b2.d + (b3.i - b2.i) + b3.d;
      const s = Math.abs(L - 36) * 0.5 + b1.leaf[1] + (C - 1 - b2.leaf[1]) + b3.leaf[1] + Math.abs(l2 - 11) + Math.abs(l3 - 11);
      if (!best || s < best.s) best = { s, b: [b1, b2, b3] };
    }
  if (!best || L < 30 || L > 46) return null;
  return { seed, open, path, L, branches: best.b, score: best.s };
}

let M = null;
const SEED = 1552;                                  // 0 = search; else a fixed seed
if (SEED) M = analyse(SEED);
else for (let seed = 1; seed < 3000; seed++) {    // the seed (in order) whose maze tells the story best
  const a = analyse(seed); if (a && (!M || a.score < M.score)) M = a;
}
const cx = (c) => (c - (C - 1) / 2) * S, cz = (r) => (r - (R - 1) / 2) * S;
const P = (rc) => new THREE.Vector3(cx(rc[1]), 0, cz(rc[0]));

// ------------------------------------------------------------------ renderer + scene
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

const HORIZON = new THREE.Color('#0d1230');
const scene = new THREE.Scene(); scene.fog = new THREE.Fog(HORIZON, 24, 62);
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.1;

const camera = new THREE.PerspectiveCamera(30, W / H, 0.1, 200);

const sun = new THREE.DirectionalLight('#a9bcff', 0.95);         // moonlight
sun.position.set(-12, 14, -9); sun.target.position.set(0, 0, 0);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
Object.assign(sun.shadow.camera, { left: -13, right: 13, top: 13, bottom: -13, near: 1, far: 50 });
sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.015;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#4a5a8c', '#07070c', 0.42); scene.add(hemi);

// ------------------------------------------------------------------ materials
const tex = (w, h, draw) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; draw(cv.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
const speckle = tex(512, 512, (g, w, h) => { const rnd = mulberry(11); g.fillStyle = '#7f7f7f'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 26000; i++) { const v = 112 + rnd() * 32 | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(rnd() * w, rnd() * h, 1.4, 1.4); } });
speckle.wrapS = speckle.wrapT = THREE.RepeatWrapping; speckle.repeat.set(14, 14); speckle.colorSpace = THREE.NoColorSpace;

const mTable = new THREE.MeshStandardMaterial({ color: '#23252e', roughness: 0.93, roughnessMap: speckle });
const mBase = new THREE.MeshStandardMaterial({ color: '#3b3b3f', roughness: 0.86, roughnessMap: speckle });
const mWall = new THREE.MeshStandardMaterial({ color: '#e6dfd2', roughness: 0.74 });
const mCream = new THREE.MeshStandardMaterial({ color: '#eee4d3', roughness: 0.7 });
const mRoof = new THREE.MeshStandardMaterial({ color: '#d9ccb6', roughness: 0.66 });
const mStone = new THREE.MeshStandardMaterial({ color: '#cfc6b8', roughness: 0.8 });
const mWin = new THREE.MeshStandardMaterial({ color: '#34332f', roughness: 0.35, emissive: new THREE.Color('#ffbf5e'), emissiveIntensity: 0 });
const mTree = new THREE.MeshStandardMaterial({ color: '#f2ede4', roughness: 0.9, flatShading: true });
const mPawn = new THREE.MeshPhysicalMaterial({ color: '#ffb300', roughness: 0.3, metalness: 0.0, clearcoat: 1, clearcoatRoughness: 0.06,
  emissive: new THREE.Color('#ff9d00'), emissiveIntensity: 0.12, envMapIntensity: 0.6 });
const mLampOff = () => new THREE.MeshStandardMaterial({ color: '#6d6a66', roughness: 0.25, emissive: new THREE.Color('#ff2414'), emissiveIntensity: 0 });
const mGuide = new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd21f').multiplyScalar(2.4), toneMapped: false });

const shadowy = (m) => { m.castShadow = true; m.receiveShadow = true; return m; };

// table + model base
const table = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), mTable); table.rotation.x = -Math.PI / 2; table.receiveShadow = true; scene.add(table);
const baseZ0 = R / 2 + 0.9, baseZ1 = -R / 2 - 5.6;
const base = shadowy(new THREE.Mesh(new RoundedBoxGeometry(C + 1.6, 0.12, baseZ0 - baseZ1, 3, 0.05), mBase));
base.position.set(0, 0.06, (baseZ0 + baseZ1) / 2); scene.add(base);
const FL = 0.12;                                   // floor level of the model (top of the base)

// walls: merge collinear runs, then one merged mesh
const wallGeos = [], aoGeos = [];
function wallRun(x0, z0, x1, z1, lift) {
  const horiz = z0 === z1; const len = (horiz ? Math.abs(x1 - x0) : Math.abs(z1 - z0)) + TH;
  const g = new RoundedBoxGeometry(horiz ? len : TH, WH + lift, horiz ? TH : len, 2, 0.028);
  g.translate((x0 + x1) / 2, FL + (WH + lift) / 2, (z0 + z1) / 2); wallGeos.push(g);
  const a = new THREE.PlaneGeometry(horiz ? len + 0.34 : TH + 0.34, horiz ? TH + 0.34 : len + 0.34);
  a.rotateX(-Math.PI / 2); a.translate((x0 + x1) / 2, FL + 0.003, (z0 + z1) / 2); aoGeos.push(a);
}
const xL = (c) => (c - C / 2) * S, zL = (r) => (r - R / 2) * S;   // grid lines
for (let r = 0; r <= R; r++) {                     // horizontal lines (north edge of row r)
  let run = null;
  for (let c = 0; c <= C; c++) {
    const wall = c < C && (r === 0 || r === R ? c !== EC : !(M.open[r][c] & N));
    if (wall && run === null) run = c;
    if (!wall && run !== null) { wallRun(xL(run), zL(r), xL(c), zL(r), 0); run = null; }
  }
}
for (let c = 0; c <= C; c++) {                     // vertical lines (west edge of column c)
  let run = null;
  for (let r = 0; r <= R; r++) {
    const wall = r < R && (c === 0 || c === C ? true : !(M.open[r][c] & Wb));
    if (wall && run === null) run = r;
    if (!wall && run !== null) { wallRun(xL(c), zL(run), xL(c), zL(r), 0.004); run = null; }
  }
}
const walls = shadowy(new THREE.Mesh(mergeGeometries(wallGeos), mWall)); scene.add(walls);
// soft contact darkening where walls meet the floor (cheap ambient occlusion)
const aoTex = tex(64, 64, (g, w, h) => { const im = g.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const f = (u) => Math.min(1, Math.min(u, 1 - u) / 0.42);
    const a = Math.pow(f(x / (w - 1)) * f(y / (h - 1)), 1.4); const i = (y * w + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = 0; im.data[i + 3] = a * 255; }
  g.putImageData(im, 0, 0); });
const ao = new THREE.Mesh(mergeGeometries(aoGeos), new THREE.MeshBasicMaterial({ map: aoTex, transparent: true, opacity: 0.42, depthWrite: false, color: '#000' }));
scene.add(ao);

// ------------------------------------------------------------------ pawn
function makePawn() {
  const prof = [[0, 0], [0.2, 0], [0.205, 0.018], [0.2, 0.04], [0.17, 0.055], [0.13, 0.07], [0.105, 0.1], [0.085, 0.16], [0.072, 0.25],
    [0.07, 0.29], [0.1, 0.3], [0.112, 0.315], [0.1, 0.33], [0.07, 0.338], [0.06, 0.35]].map(([x, y]) => new THREE.Vector2(x, y));
  const g = new THREE.Group();
  const body = shadowy(new THREE.Mesh(new THREE.LatheGeometry(prof, 72), mPawn));
  const head = shadowy(new THREE.Mesh(new THREE.SphereGeometry(0.098, 48, 32), mPawn)); head.position.y = 0.43;
  g.add(body, head); g.scale.setScalar(1.18); return g;
}
const pawn = makePawn(); scene.add(pawn);

// ------------------------------------------------------------------ lamps at the three dead ends (on top of the end wall)
const lamps = M.branches.map((b) => {
  const leaf = b.cells[b.cells.length - 1], par = b.cells[b.cells.length - 2];
  const dir = P(leaf).sub(P(par)).normalize();
  const g = new THREE.Group(); const mat = mLampOff();
  const post = shadowy(new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.045, 0.2, 16), new THREE.MeshStandardMaterial({ color: '#4a4845', roughness: 0.45 })));
  post.position.y = 0.1;
  const headM = shadowy(new THREE.Mesh(new THREE.SphereGeometry(0.11, 32, 20), mat)); headM.position.y = 0.27;
  const light = new THREE.PointLight('#ff3020', 0, 3.2, 2); light.position.y = 0.3;
  g.add(post, headM, light);
  g.position.copy(P(leaf).add(dir.clone().multiplyScalar(0.5))).setY(FL + WH);
  g.visible = false; scene.add(g);   // dead-end lamps: not used in this reel
  return { b, dir, mat, light, leaf, par };
});

// ------------------------------------------------------------------ the college at the exit
const ZW = -R / 2;                                  // north wall line (exit)
const college = new THREE.Group(); scene.add(college);
function box(w, h, d, x, y, z, m = mCream, r = 0.015) { const o = shadowy(new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, r), m)); o.position.set(x, y + h / 2, z); college.add(o); return o; }
function cyl(rt, rb, h, x, y, z, m = mCream, seg = 24) { const o = shadowy(new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m)); o.position.set(x, y + h / 2, z); college.add(o); return o; }
const winMeshes = [];
function win(w, h, x, y, z, arched = false) {          // window recess on a south-facing wall at depth z
  const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.02), mWin); o.position.set(x, y + h / 2, z); college.add(o); winMeshes.push(o);
  if (arched) { const a = new THREE.Mesh(new THREE.CircleGeometry(w / 2, 20, 0, Math.PI), mWin); a.position.set(x, y + h, z + 0.011); college.add(a); }
  const sill = box(w + 0.05, 0.02, 0.04, x, y - 0.02, z + 0.02, mCream, 0.005);
}
(function buildCollege() {
  const zf = ZW - 1.25;                              // front line of the steps
  const y0 = FL;
  // forecourt + path from the maze exit to the steps
  box(1.0, 0.012, 1.3, 0, y0, ZW - 0.62, mStone, 0.004);
  box(5.6, 0.012, 0.5, 0, y0, zf - 0.05, mStone, 0.004);
  // gate posts at the exit with an arch
  for (const sx of [-1, 1]) { box(0.2, 0.62, 0.2, sx * 0.58, y0, ZW - 0.16); box(0.26, 0.05, 0.26, sx * 0.58, y0 + 0.62, ZW - 0.16, mRoof);
    const ball = shadowy(new THREE.Mesh(new THREE.SphereGeometry(0.06, 20, 14), mCream)); ball.position.set(sx * 0.58, y0 + 0.73, ZW - 0.16); college.add(ball); }
  const arch = shadowy(new THREE.Mesh(new THREE.TorusGeometry(0.58, 0.035, 12, 48, Math.PI), mCream)); arch.position.set(0, y0 + 0.62, ZW - 0.16); college.add(arch);
  // plinth + steps
  const zb = zf - 0.3;                               // front face of the plinth
  box(5.2, 0.14, 2.5, 0, y0, zb - 1.25, mStone, 0.02);
  for (let i = 0; i < 3; i++) box(2.1 - i * 0.12, 0.047 * (i + 1), 0.3 - i * 0.1, 0, y0, zf - 0.15 - i * 0.1, mStone, 0.008);
  const yb = y0 + 0.14;
  // main hall
  const zm = zb - 0.75;                              // front face of the main hall
  box(3.0, 1.05, 1.5, 0, yb, zm - 0.75);
  box(3.12, 0.07, 1.62, 0, yb + 1.05, zm - 0.75, mRoof, 0.01);            // cornice
  box(2.9, 0.14, 1.4, 0, yb + 1.12, zm - 0.75, mCream);                   // attic
  // wings
  for (const sx of [-1, 1]) {
    box(1.15, 0.78, 1.25, sx * 2.0, yb, zm - 0.68);
    box(1.25, 0.06, 1.35, sx * 2.0, yb + 0.78, zm - 0.68, mRoof, 0.01);
    const roof = shadowy(new THREE.Mesh(new THREE.CylinderGeometry(0.0001, 0.88, 0.32, 4, 1), mRoof));
    roof.rotation.y = Math.PI / 4; roof.scale.set(0.95, 1, 0.98); roof.position.set(sx * 2.0, yb + 0.84 + 0.16, zm - 0.68); college.add(roof);
    for (const fy of [0.14, 0.46]) for (const k of [-1, 0, 1]) win(0.15, 0.22, sx * 2.0 + k * 0.33, yb + fy, zm - 0.68 + 0.626, fy > 0.4);
  }
  // portico: stylobate, 6 columns, entablature, pediment
  const zp = zm + 0.5;                               // column line
  box(2.15, 0.06, 0.72, 0, yb, zm + 0.34, mStone, 0.01);
  const colH = 0.82, yc = yb + 0.06;
  for (let k = 0; k < 6; k++) { const x = -0.85 + k * 0.34;
    box(0.15, 0.04, 0.15, x, yc, zp, mCream, 0.006); cyl(0.05, 0.058, colH - 0.08, x, yc + 0.04, zp, mCream, 28); box(0.15, 0.04, 0.15, x, yc + colH - 0.04, zp, mCream, 0.006); }
  box(2.15, 0.13, 0.74, 0, yc + colH, zm + 0.34, mCream, 0.01);
  const tri = new THREE.Shape(); tri.moveTo(-1.12, 0); tri.lineTo(1.12, 0); tri.lineTo(0, 0.4); tri.lineTo(-1.12, 0);
  const ped = shadowy(new THREE.Mesh(new THREE.ExtrudeGeometry(tri, { depth: 0.76, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2 }), mRoof));
  ped.position.set(0, yc + colH + 0.13, zm - 0.03); college.add(ped);
  // door + windows behind the portico
  win(0.36, 0.56, 0, yb + 0.06, zm + 0.011, true);
  for (const x of [-0.62, 0.62]) win(0.17, 0.3, x, yb + 0.2, zm + 0.011, true);
  for (const x of [-1.2, 1.2]) for (const fy of [0.16, 0.6]) win(0.17, 0.27, x, yb + fy, zm + 0.011, fy > 0.5);
  // dome: drum, colonnettes, dome, lantern, finial
  const yd = yb + 1.26, zdm = zm - 0.8;
  cyl(0.56, 0.56, 0.08, 0, yd, zdm, mRoof, 48);
  cyl(0.5, 0.5, 0.34, 0, yd + 0.08, zdm, mCream, 48);
  for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; cyl(0.022, 0.022, 0.3, Math.sin(a) * 0.515, yd + 0.1, zdm + Math.cos(a) * 0.515, mCream, 10); }
  cyl(0.55, 0.55, 0.05, 0, yd + 0.42, zdm, mRoof, 48);
  const dome = shadowy(new THREE.Mesh(new THREE.SphereGeometry(0.5, 64, 32, 0, Math.PI * 2, 0, Math.PI / 2), mRoof));
  dome.scale.y = 1.05; dome.position.set(0, yd + 0.47, zdm); college.add(dome);
  for (let k = 0; k < 12; k++) {                     // dome ribs
    const rib = shadowy(new THREE.Mesh(new THREE.TorusGeometry(0.505, 0.012, 6, 32, Math.PI / 2), mCream));
    rib.rotation.set(0, k / 12 * Math.PI * 2, Math.PI / 2); rib.position.set(0, yd + 0.47, zdm); rib.scale.set(1.05, 1, 1); college.add(rib);
  }
  cyl(0.1, 0.11, 0.16, 0, yd + 0.98, zdm, mCream, 24); cyl(0.13, 0.13, 0.025, 0, yd + 1.14, zdm, mRoof, 24);
  const fin = shadowy(new THREE.Mesh(new THREE.ConeGeometry(0.06, 0.2, 20), mRoof)); fin.position.set(0, yd + 1.27, zdm); college.add(fin);
  // model trees (white foam, like an architect's model)
  const rndT = mulberry(5);
  for (const [x, z, s] of [[-2.95, zb - 0.1, 1], [2.95, zb - 0.1, 1], [-3.05, zb - 1.9, 0.9], [3.05, zb - 1.9, 0.9], [-1.55, zf + 0.15, 0.62], [1.55, zf + 0.15, 0.62]]) {
    cyl(0.025, 0.03, 0.22 * s, x, y0, z, new THREE.MeshStandardMaterial({ color: '#cbbfa9', roughness: 0.9 }), 8);
    const crown = shadowy(new THREE.Mesh(new THREE.IcosahedronGeometry(0.3 * s, 1), mTree));
    crown.position.set(x, y0 + 0.22 * s + 0.24 * s, z); crown.rotation.set(rndT() * 3, rndT() * 3, 0); crown.scale.y = 1.15; college.add(crown);
  }
})();
const collegeLight = new THREE.PointLight('#ffc874', 0, 5, 2); collegeLight.position.set(0, FL + 0.6, ZW - 2.2); scene.add(collegeLight);

// ------------------------------------------------------------------ night sky (screen-space gradient with stars)
const skyTex = tex(1080, 1920, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#03041a'); gr.addColorStop(0.5, '#0a0f2b'); gr.addColorStop(0.72, '#0d1230'); gr.addColorStop(1, '#0d1230');
  g.fillStyle = gr; g.fillRect(0, 0, w, h); const rnd = mulberry(27);
  for (let i = 0; i < 420; i++) { const y = Math.pow(rnd(), 1.6) * h * 0.62, x = rnd() * w, r = rnd() < 0.08 ? 1.6 : 0.5 + rnd() * 0.7;
    g.fillStyle = `rgba(255,${235 + rnd() * 20 | 0},${210 + rnd() * 45 | 0},${0.35 + rnd() * 0.6})`; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
});
scene.background = skyTex;

// ------------------------------------------------------------------ route: entrance -> true path -> gate -> steps
const path = M.path;
const START = new THREE.Vector3(cx(EC), 0, R / 2 + 0.62);
const ARRIVE = new THREE.Vector3(0, 0, ZW - 1.05);
function dedupe(pts) { return pts.filter((p, i) => i === 0 || p.distanceTo(pts[i - 1]) > 1e-4); }
function smoothPath(raw, rad = 0.3) {          // polyline with rounded corners, sampled densely
  const pts = dedupe(raw); const out = [pts[0].clone()];
  for (let i = 1; i < pts.length - 1; i++) {
    const a = pts[i - 1], p = pts[i], b = pts[i + 1];
    const da = a.clone().sub(p), db = b.clone().sub(p); const la = da.length(), lb = db.length(); da.normalize(); db.normalize();
    if (Math.abs(da.dot(db) + 1) < 1e-3 || da.dot(db) > 0.99) { out.push(p.clone()); continue; }
    const r = Math.min(rad, la / 2, lb / 2); const p0 = p.clone().addScaledVector(da, r), p2 = p.clone().addScaledVector(db, r);
    for (let k = 0; k <= 8; k++) { const u = k / 8; out.push(p0.clone().multiplyScalar((1 - u) ** 2).addScaledVector(p, 2 * u * (1 - u)).addScaledVector(p2, u * u)); }
  }
  out.push(pts[pts.length - 1].clone()); return dedupe(out);
}
const route = smoothPath([START, ...path.map(P), new THREE.Vector3(0, 0, ZW - 0.2), ARRIVE]);
const guideCurve = new THREE.CatmullRomCurve3(route.map(p => p.clone().setY(FL + 0.018)), false, 'catmullrom', 0.1);
const GSEG = 900, RAD = 10;
const guideGeo = new THREE.TubeGeometry(guideCurve, GSEG, 0.034, RAD, false);
const guide = new THREE.Mesh(guideGeo, mGuide); guide.visible = false; scene.add(guide);
const guideHead = new THREE.PointLight('#ffd23a', 0, 3.0, 2); scene.add(guideHead);
const glowTex = tex(128, 128, (g, w, h) => { const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
  gr.addColorStop(0, 'rgba(255,225,110,1)'); gr.addColorStop(0.35, 'rgba(255,200,40,0.35)'); gr.addColorStop(1, 'rgba(255,190,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
const headSprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
headSprite.scale.setScalar(0.8); headSprite.visible = false; scene.add(headSprite);

// ------------------------------------------------------------------ the three gold countdown lamps, on walls beside the true route
const mPost = new THREE.MeshStandardMaterial({ color: '#4a4845', roughness: 0.45 });
// wall edges (cell-edge midpoints), to pick lamp spots that sit in the middle of the hook view, near -> far toward the college
const edges = [];
for (let r = 1; r < R; r++) for (let c = 0; c < C; c++) if (!(M.open[r][c] & N)) edges.push(new THREE.Vector3(cx(c), 0, zL(r)));
for (let r = 0; r < R; r++) for (let c = 1; c < C; c++) if (!(M.open[r][c] & Wb)) edges.push(new THREE.Vector3(xL(c), 0, cz(r)));
const used = [];
const cd = [[0.6, 3.6], [-0.9, 0.4], [0.9, -2.9]].map(([x, z]) => {
  const want = new THREE.Vector3(x, 0, z);
  const spot = edges.filter(e => !used.includes(e)).sort((p, q) => p.distanceTo(want) - q.distanceTo(want))[0]; used.push(spot);
  const g = new THREE.Group(); const mat = new THREE.MeshStandardMaterial({ color: '#6d6a66', roughness: 0.25, emissive: new THREE.Color('#ffb020'), emissiveIntensity: 0 });
  const post = shadowy(new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.05, 0.24, 16), mPost)); post.position.y = 0.12;
  const headM = shadowy(new THREE.Mesh(new THREE.SphereGeometry(0.14, 32, 20), mat)); headM.position.y = 0.33;
  const light = new THREE.PointLight('#ffb534', 0, 3.4, 2); light.position.y = 0.38;
  g.add(post, headM, light); g.position.copy(spot).setY(FL + WH); scene.add(g);
  return { mat, light };
});

// ------------------------------------------------------------------ fireworks (seeded, deterministic): shells rise, burst into streaking sparks
const PALETTE = [['#ffc93c', '#fff2c4'], ['#fff6e0', '#ffd45a'], ['#ffb21a', '#ffe9a8'], ['#fff2c4', '#ffc93c']];
const NB = 300, TRAIL = 4, RISE = 0.55, LIFE = 1.9;
const rndF = mulberry(2027);
const bursts = T.bursts.map((tb, k) => {
  const side = [0, -1, 1, 0.3, -1, 1, 0, -0.6, 0.8][k % 9];
  const pos = new THREE.Vector3(side * (1.6 + rndF() * 0.6) + (rndF() - 0.5) * 0.6, 4.0 + rndF() * 1.2, ZW - 2.8 - rndF() * 1.6);
  const [c1, c2] = PALETTE[k % PALETTE.length];
  const sparks = []; for (let i = 0; i < NB; i++) {
    const u = rndF() * 2 - 1, th = rndF() * Math.PI * 2, s = Math.sqrt(1 - u * u);
    sparks.push({ dir: new THREE.Vector3(s * Math.cos(th), u, s * Math.sin(th)), v: 5.2 + rndF() * 0.8, c: new THREE.Color(rndF() < 0.7 ? c1 : c2), tw: rndF() * 6.28, life: LIFE * (0.7 + rndF() * 0.3) });
  }
  const light = new THREE.PointLight(c1, 0, 11, 2); light.position.copy(pos); scene.add(light);
  return { tb, pos, base: new THREE.Vector3(pos.x * 0.6, FL, pos.z + 0.6), sparks, light };
});
const NP = bursts.length * (NB * TRAIL + 12);
const fwGeo = new THREE.BufferGeometry();
const fPos = new Float32Array(NP * 3), fCol = new Float32Array(NP * 3), fA = new Float32Array(NP), fS = new Float32Array(NP);
fwGeo.setAttribute('position', new THREE.BufferAttribute(fPos, 3)); fwGeo.setAttribute('col', new THREE.BufferAttribute(fCol, 3));
fwGeo.setAttribute('alpha', new THREE.BufferAttribute(fA, 1)); fwGeo.setAttribute('size', new THREE.BufferAttribute(fS, 1));
const fwMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: `attribute vec3 col; attribute float alpha; attribute float size; varying vec3 vC; varying float vA;
    void main(){ vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_PointSize = size * (1100.0 / -mv.z); gl_Position = projectionMatrix * mv; vC = col; vA = alpha; }`,
  fragmentShader: `varying vec3 vC; varying float vA; void main(){ float d = length(gl_PointCoord - 0.5); float a = smoothstep(0.5, 0.0, d); a *= a;
    gl_FragColor = vec4(vC * 5.0 * a * vA, a * vA); }` });
const fw = new THREE.Points(fwGeo, fwMat); fw.frustumCulled = false; scene.add(fw);
const DRAG = 1.5, GRAV = -1.1;
const sparkPos = (b, sp, tau, out) => { const d = (1 - Math.exp(-DRAG * tau)) / DRAG * sp.v; return out.copy(b.pos).addScaledVector(sp.dir, d).setY(b.pos.y + sp.dir.y * d + 0.5 * GRAV * tau * tau); };
const tmp = new THREE.Vector3();
function updateFireworks(t) {
  let n = 0;
  const put = (p, c, a, s) => { fPos[n * 3] = p.x; fPos[n * 3 + 1] = p.y; fPos[n * 3 + 2] = p.z; fCol[n * 3] = c.r; fCol[n * 3 + 1] = c.g; fCol[n * 3 + 2] = c.b; fA[n] = a; fS[n] = s; n++; };
  const shellC = new THREE.Color('#ffe2a0');
  for (const b of bursts) {
    const tau = t - b.tb;
    if (tau < 0 && tau > -RISE) {                               // rising shell with a short spark trail
      const u = 1 + tau / RISE; const e = 1 - (1 - u) * (1 - u);
      for (let k = 0; k < 12; k++) { const uk = Math.max(0, e - k * 0.025); tmp.copy(b.base).lerp(b.pos, uk); put(tmp, shellC, (1 - k / 12) * 0.9, k ? 0.05 : 0.09); }
    }
    b.light.intensity = tau >= 0 ? 5 * Math.exp(-tau * 3) : 0;
    if (tau < 0 || tau > LIFE + 0.3) continue;
    for (const sp of b.sparks) {
      const life = clamp01(1 - tau / sp.life); if (life <= 0) continue;
      const flick = tau > 0.9 ? 0.55 + 0.45 * Math.sin(sp.tw + tau * 38) : 1;
      for (let k = 0; k < TRAIL; k++) { const tk = tau - k * 0.035; if (tk < 0) break;
        sparkPos(b, sp, tk, tmp); put(tmp, sp.c, life * life * flick * (1 - k / TRAIL) * (tau < 0.06 ? 1.6 : 1), (k ? 0.09 : 0.14) * (0.6 + 0.4 * life)); }
    }
  }
  for (let i = n; i < NP; i++) fA[i] = 0;
  for (const a of ['position', 'col', 'alpha', 'size']) fwGeo.attributes[a].needsUpdate = true;
  fwGeo.setDrawRange(0, n);
}

// ------------------------------------------------------------------ camera
const ease = (u) => u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
const clamp01 = (u) => Math.max(0, Math.min(1, u));
const easeS = (u) => 0.5 - 0.5 * Math.cos(Math.PI * u);
const HOOK = { target: new THREE.Vector3(0.0, 0.3, 3.5), yaw: 0.0, pitch: 0.30, dist: 10, fov: 38 };
const HOOK2 = { target: new THREE.Vector3(0.0, 0.3, 3.0), yaw: 0.0, pitch: 0.29, dist: 9.2, fov: 38 };
const SKY = { target: new THREE.Vector3(0, 2.2, -5.6), yaw: 0.0, pitch: 0.36, dist: 17.5, fov: 36 };     // college + fireworks + maze below
const NEAR = { target: new THREE.Vector3(0, 2.4, -8.2), yaw: 0.0, pitch: 0.24, dist: 12.5, fov: 36 };
function lerpView(a, b, u) { return { target: a.target.clone().lerp(b.target, u), yaw: a.yaw + (b.yaw - a.yaw) * u, pitch: a.pitch + (b.pitch - a.pitch) * u,
  dist: a.dist * Math.pow(b.dist / a.dist, u), fov: a.fov + (b.fov - a.fov) * u }; }
function viewAt(t) {
  if (t < T.rise0) return lerpView(HOOK, HOOK2, easeS(clamp01(t / T.rise0)));
  if (t < T.rise1) return lerpView(HOOK2, SKY, easeS(clamp01((t - T.rise0) / (T.rise1 - T.rise0))));
  return lerpView(SKY, NEAR, easeS(clamp01((t - T.rise1) / (T.push1 - T.rise1))));
}
function placeCamera(v) {
  camera.fov = v.fov; camera.updateProjectionMatrix();
  const off = new THREE.Vector3(Math.sin(v.yaw) * Math.cos(v.pitch), Math.sin(v.pitch), Math.cos(v.yaw) * Math.cos(v.pitch)).multiplyScalar(v.dist);
  camera.position.copy(v.target).add(off); camera.lookAt(v.target);
}

// ------------------------------------------------------------------ post: bloom, output, tilt-shift blur, vignette, end darkening
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const composer = new EffectComposer(renderer, rt); composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.85, 0.5, 1.2); composer.addPass(bloom);
composer.addPass(new OutputPass());
const TILT = { uniforms: { tDiffuse: { value: null }, dir: { value: new THREE.Vector2(1, 0) }, res: { value: new THREE.Vector2(W, H) },
  center: { value: 0.5 }, band: { value: 0.3 }, maxR: { value: 7 }, vig: { value: 0 }, dark: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform vec2 dir, res; uniform float center, band, maxR, vig, dark; varying vec2 vUv;
    void main(){ float d = max(0.0, abs(vUv.y - center) - band) / max(0.001, 0.5 - band); float r = maxR * smoothstep(0.0, 1.0, d);
      vec4 s = vec4(0.0); float ws = 0.0;
      for (int i = -7; i <= 7; i++) { float w = exp(-float(i*i) / 24.0); s += texture2D(tDiffuse, vUv + dir * float(i) * r / 7.0 / res) * w; ws += w; }
      vec4 c = s / ws; vec2 q = vUv - 0.5; c.rgb *= 1.0 - vig * smoothstep(0.35, 0.85, length(q * vec2(1.25, 1.0))); c.rgb *= 1.0 - dark;
      gl_FragColor = c; }` };
const tiltH = new ShaderPass(TILT); const tiltV = new ShaderPass(TILT);
tiltV.uniforms.dir.value = new THREE.Vector2(0, 1); tiltV.uniforms.vig.value = 0.42;
composer.addPass(tiltH); composer.addPass(tiltV);

// ------------------------------------------------------------------ render(t)
function render(t) {
  placeCamera(viewAt(t));
  const riseU = easeS(clamp01((t - T.rise0) / (T.rise1 - T.rise0)));
  const endU = ease(clamp01((t - T.end0) / (T.end1 - T.end0)));
  for (const p of [tiltH, tiltV]) { p.uniforms.band.value = (0.17 + 0.17 * riseU) * (1 - endU); p.uniforms.center.value = 0.56 - 0.08 * riseU; p.uniforms.maxR.value = 9 - 3 * riseU + 9 * endU; }
  tiltV.uniforms.dark.value = 0.6 * endU;
  // countdown lamps: light on 3-2-1, flash on zero, then glow
  cd.forEach((l, i) => {
    let k = 0; const tl = T.lamp[i];
    if (t >= tl) { const tau = t - tl; k = clamp01(tau / 0.05) * (1 + 0.4 * Math.exp(-tau * 8) * Math.sin(tau * 60)); }
    if (t >= T.zero) k *= 1 + 1.2 * Math.exp(-(t - T.zero) * 4);
    l.mat.emissiveIntensity = 3.6 * k; l.mat.color.set(k > 0.02 ? '#ffd27a' : '#6d6a66'); l.light.intensity = 1.6 * k;
  });
  // pawn: waits at the entrance, hops for joy on zero
  const th = t - T.zero; const hop = th > 0 && th < 0.42 ? Math.sin(Math.PI * th / 0.42) * 0.32 : 0;
  pawn.position.copy(START).setY(FL + hop); pawn.quaternion.identity();
  // guide line: shoots from the pawn to the college
  const gu = clamp01((t - T.zero) / (T.guide1 - T.zero));
  guide.visible = gu > 0;
  if (gu > 0) {
    const g = 1 - Math.pow(1 - gu, 2.2); guideGeo.setDrawRange(0, Math.floor(GSEG * g) * RAD * 6);
    const hp = guideCurve.getPointAt(Math.min(0.999, g));
    headSprite.visible = gu < 1; headSprite.position.copy(hp).setY(FL + 0.06);
    guideHead.position.copy(hp).setY(FL + 0.3); guideHead.intensity = gu < 1 ? 2.6 : 0;
    const pulse = t > T.guide1 ? 0.8 + 0.2 * Math.sin((t - T.guide1) * 3) : 1; mGuide.color.set('#ffd21f').multiplyScalar(2.4 * pulse);
  } else { headSprite.visible = false; guideHead.intensity = 0; }
  // the college lights up as the line reaches it
  const lit = ease(clamp01((t - (T.guide1 - 0.2)) / 0.9));
  mWin.emissiveIntensity = 1.7 * lit; collegeLight.intensity = 2.4 * lit;
  updateFireworks(t);
  composer.render();
}

window.render = render;
window.INFO = { seed: M.seed, L: M.L, lamps: T.lamp, bursts: T.bursts.length, routeLen: +guideCurve.getLength().toFixed(1) };
render(0);
window.READY = true;
