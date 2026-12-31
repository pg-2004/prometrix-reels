// "The Admission Maze": 3D HTML stage (Three.js). No AI footage: everything here is modelled in code.
// render(t) draws the frame at time t (seconds). render.py drives it frame by frame at 30 fps.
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

// ------------------------------------------------------------------ timing (seconds)
// Every beat sits on the music's 0.6 s grid (beats at 0.442 + 0.6 n), from the voice takes chosen in tl.py:
// red lamps on "lose" (l2), "Stop" (l3), "everyone" (l4); the guide line lights on "guide" (l5).
export const T = {
  craneEnd: 3.9,
  go1: 4.042, bump1: 7.042,
  go2: 8.842, bump2: 11.842,
  go3: 13.642, bump3: 16.642,
  go4: 17.842, stop4: 19.042,
  guide0: 21.442, guide1: 23.242,
  go5: 23.242, arrive: 28.642,
  push0: 28.9, push1: 34.0,
  end0: 34.0, end1: 34.7,          // darken + blur under the end card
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
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.92;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

const BG = new THREE.Color('#29292b');
const scene = new THREE.Scene(); scene.background = BG; scene.fog = new THREE.Fog(BG, 60, 120);
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.32;

const camera = new THREE.PerspectiveCamera(30, W / H, 0.1, 200);

const sun = new THREE.DirectionalLight('#ffeed6', 2.5);
sun.position.set(-13, 12, -6); sun.target.position.set(0, 0, 0);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
Object.assign(sun.shadow.camera, { left: -13, right: 13, top: 13, bottom: -13, near: 1, far: 50 });
sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.015;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#e9eef5', '#141416', 0.5); scene.add(hemi);

// ------------------------------------------------------------------ materials
const tex = (w, h, draw) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; draw(cv.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
const speckle = tex(512, 512, (g, w, h) => { const rnd = mulberry(11); g.fillStyle = '#7f7f7f'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 26000; i++) { const v = 112 + rnd() * 32 | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(rnd() * w, rnd() * h, 1.4, 1.4); } });
speckle.wrapS = speckle.wrapT = THREE.RepeatWrapping; speckle.repeat.set(14, 14); speckle.colorSpace = THREE.NoColorSpace;

const mTable = new THREE.MeshStandardMaterial({ color: '#2d2d30', roughness: 0.93, roughnessMap: speckle });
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
  scene.add(g);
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

// ------------------------------------------------------------------ routes
function legPoints(list) { return list.map(p => p.clone ? p.clone() : P(p)); }
const B = M.branches, path = M.path;
const START = new THREE.Vector3(cx(EC), 0, R / 2 + 0.62);
const bumpPt = (l) => P(l.leaf).add(l.dir.clone().multiplyScalar(0.5 - TH / 2 - 0.205));
const restPt = (l) => P(l.leaf).add(l.dir.clone().multiplyScalar(0.5 - TH / 2 - 0.205 - 0.1));
const branchCells = (b) => b.cells.slice(1);
const legs = [
  { pts: [START, ...path.slice(0, B[0].i + 1).map(P), ...branchCells(B[0]).map(P).slice(0, -1), bumpPt(lamps[0])], t0: T.go1, t1: T.bump1, bump: 0 },
  { pts: [restPt(lamps[0]), ...branchCells(B[0]).slice(0, -1).reverse().map(P), ...path.slice(B[0].i, B[1].i + 1).map(P), ...branchCells(B[1]).map(P).slice(0, -1), bumpPt(lamps[1])], t0: T.go2, t1: T.bump2, bump: 1 },
  { pts: [restPt(lamps[1]), ...branchCells(B[1]).slice(0, -1).reverse().map(P), ...path.slice(B[1].i, B[2].i + 1).map(P), ...branchCells(B[2]).map(P).slice(0, -1), bumpPt(lamps[2])], t0: T.go3, t1: T.bump3, bump: 2 },
  { pts: [restPt(lamps[2]), ...branchCells(B[2]).slice(0, -1).reverse().map(P), P(path[B[2].i])], t0: T.go4, t1: T.stop4 },
];
const ARRIVE = new THREE.Vector3(0, 0, ZW - 1.05);
const finalRoute = [P(path[B[2].i]), ...path.slice(B[2].i + 1).map(P), new THREE.Vector3(0, 0, ZW - 0.2), ARRIVE];
legs.push({ pts: finalRoute, t0: T.go5, t1: T.arrive });

function dedupe(pts) { return pts.filter((p, i) => i === 0 || p.distanceTo(pts[i - 1]) > 1e-4); }
function smoothPath(raw, rad = 0.3) {          // polyline with rounded corners, sampled densely, with arc length
  const pts = dedupe(raw); const out = [pts[0].clone()];
  for (let i = 1; i < pts.length - 1; i++) {
    const a = pts[i - 1], p = pts[i], b = pts[i + 1];
    const da = a.clone().sub(p), db = b.clone().sub(p); const la = da.length(), lb = db.length(); da.normalize(); db.normalize();
    if (Math.abs(da.dot(db) + 1) < 1e-3) { out.push(p.clone()); continue; }      // straight on
    if (da.dot(db) > 0.99) { out.push(p.clone()); continue; }                    // reversal (handled by the polyline)
    const r = Math.min(rad, la / 2, lb / 2); const p0 = p.clone().addScaledVector(da, r), p2 = p.clone().addScaledVector(db, r);
    for (let k = 0; k <= 8; k++) { const u = k / 8; out.push(p0.clone().multiplyScalar((1 - u) ** 2).addScaledVector(p, 2 * u * (1 - u)).addScaledVector(p2, u * u)); }
  }
  out.push(pts[pts.length - 1].clone());
  const pts2 = dedupe(out); const cum = [0];
  for (let i = 1; i < pts2.length; i++) cum.push(cum[i - 1] + pts2[i].distanceTo(pts2[i - 1]));
  return { pts: pts2, cum, len: cum[cum.length - 1] };
}
function at(sp, s) {
  s = Math.max(0, Math.min(sp.len, s)); let lo = 0, hi = sp.cum.length - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (sp.cum[m] <= s) lo = m; else hi = m; }
  const u = (s - sp.cum[lo]) / Math.max(1e-6, sp.cum[hi] - sp.cum[lo]); return sp.pts[lo].clone().lerp(sp.pts[hi], u);
}
legs.forEach(l => l.sp = smoothPath(l.pts));
const ACC = 0.16;
const fBump = (u) => (u < ACC ? u * u / (2 * ACC) : u - ACC / 2) / (1 - ACC / 2);                         // speeds up, hits the wall at speed
const fStop = (u) => (u < ACC ? u * u / (2 * ACC) : u < 1 - ACC ? u - ACC / 2 : 1 - ACC - (1 - u) ** 2 / (2 * ACC)) / (1 - ACC);

function pawnState(t) {         // position, lean axis + angle
  let li = -1; for (let i = 0; i < legs.length; i++) if (t >= legs[i].t0) li = i;
  if (li < 0) return { pos: legs[0].sp.pts[0].clone(), lean: 0, axis: new THREE.Vector3(1, 0, 0) };
  const l = legs[li]; const u = Math.min(1, (t - l.t0) / (l.t1 - l.t0));
  const f = l.bump !== undefined ? fBump : fStop;
  const pos = at(l.sp, l.sp.len * f(u));
  const e = 1 / 120; const pa = at(l.sp, l.sp.len * f(Math.max(0, u - e / (l.t1 - l.t0)))), pb = at(l.sp, l.sp.len * f(Math.min(1, u + e / (l.t1 - l.t0))));
  const vel = pb.sub(pa).divideScalar(2 * e); const sp = vel.length();
  let lean = u < 1 ? Math.min(1, sp / 4.5) * 0.11 : 0; let axis = new THREE.Vector3(0, 1, 0).cross(vel.lengthSq() > 1e-8 ? vel.clone().normalize() : new THREE.Vector3(1, 0, 0));
  if (u >= 1 && l.bump !== undefined) {           // bounce off the dead-end wall, then settle 0.1 back
    const tau = t - l.t1; const d = lamps[l.bump].dir;
    pos.addScaledVector(d, -0.1 * (1 - Math.exp(-tau * 13) * Math.cos(tau * 21)));
    axis = new THREE.Vector3(0, 1, 0).cross(d); lean = -0.2 * Math.exp(-tau * 6.5) * Math.sin(tau * 23);
  }
  return { pos, lean, axis: axis.normalize() };
}

// ------------------------------------------------------------------ the yellow guide line (from the pawn's stop to the college)
const guideSp = smoothPath(finalRoute, 0.3);
const guideCurve = new THREE.CatmullRomCurve3(guideSp.pts.map(p => p.clone().setY(FL + 0.018)), false, 'catmullrom', 0.1);
const GSEG = 600;
const guideGeo = new THREE.TubeGeometry(guideCurve, GSEG, 0.032, 10, false);
const guide = new THREE.Mesh(guideGeo, mGuide); guide.visible = false; scene.add(guide);
const guideHead = new THREE.PointLight('#ffd23a', 0, 2.6, 2); scene.add(guideHead);
const glowTex = tex(128, 128, (g, w, h) => { const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
  gr.addColorStop(0, 'rgba(255,220,90,1)'); gr.addColorStop(0.35, 'rgba(255,200,40,0.35)'); gr.addColorStop(1, 'rgba(255,190,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
const headSprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
headSprite.scale.setScalar(0.7); headSprite.visible = false; scene.add(headSprite);

// ------------------------------------------------------------------ camera
const ease = (u) => u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
const clamp01 = (u) => Math.max(0, Math.min(1, u));
const easeS = (u) => 0.5 - 0.5 * Math.cos(Math.PI * u);              // gentle sine ease for the crane
const VIEW = { target: new THREE.Vector3(0, 0, -1.0), yaw: 0, pitch: 1.03, dist: 43, fov: 30 };   // the locked story view
const HOOK = { target: new THREE.Vector3(0.0, 0.3, 3.5), yaw: 0.0, pitch: 0.30, dist: 10, fov: 38 };
const PUSH = { target: new THREE.Vector3(0, 0.5, ZW - 2.0), yaw: 0.0, pitch: 0.78, dist: 17, fov: 30 };
function lerpView(a, b, u) { return { target: a.target.clone().lerp(b.target, u), yaw: a.yaw + (b.yaw - a.yaw) * u, pitch: a.pitch + (b.pitch - a.pitch) * u,
  dist: a.dist * Math.pow(b.dist / a.dist, u), fov: a.fov + (b.fov - a.fov) * u }; }
function viewAt(t) {
  if (t < T.craneEnd) return lerpView(HOOK, VIEW, easeS(clamp01(t / T.craneEnd)));
  if (t < T.push0) { const v = lerpView(VIEW, VIEW, 0); v.dist *= 1 - 0.0012 * (t - T.craneEnd); return v; }   // barely perceptible drift
  const v0 = lerpView(VIEW, VIEW, 0); v0.dist *= 1 - 0.0012 * (T.push0 - T.craneEnd);
  return lerpView(v0, PUSH, ease(clamp01((t - T.push0) / (T.push1 - T.push0))));
}
function placeCamera(v) {
  camera.fov = v.fov; camera.updateProjectionMatrix();
  const off = new THREE.Vector3(Math.sin(v.yaw) * Math.cos(v.pitch), Math.sin(v.pitch), Math.cos(v.yaw) * Math.cos(v.pitch)).multiplyScalar(v.dist);
  camera.position.copy(v.target).add(off); camera.lookAt(v.target);
}

// ------------------------------------------------------------------ post: bloom, output, tilt-shift blur (top + bottom), vignette
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const composer = new EffectComposer(renderer, rt); composer.setPixelRatio(1); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.7, 0.45, 1.6); composer.addPass(bloom);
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
tiltV.uniforms.dir.value = new THREE.Vector2(0, 1); tiltV.uniforms.vig.value = 0.38;
composer.addPass(tiltH); composer.addPass(tiltV);

// ------------------------------------------------------------------ render(t)
const v3 = new THREE.Vector3();
function render(t) {
  // camera
  placeCamera(viewAt(t));
  const hookU = clamp01(t / T.craneEnd);
  const endU = ease(clamp01((t - T.end0) / (T.end1 - T.end0)));
  for (const p of [tiltH, tiltV]) { p.uniforms.band.value = (0.17 + 0.11 * ease(hookU)) * (1 - endU); p.uniforms.center.value = 0.56 - 0.06 * ease(hookU); p.uniforms.maxR.value = 9 - 2 * ease(hookU) + 9 * endU; }
  tiltV.uniforms.dark.value = 0.62 * endU;
  // light breathing
  sun.intensity = 2.6 * (1 + 0.012 * Math.sin(t * 1.4));
  // pawn
  const ps = pawnState(t);
  pawn.position.copy(ps.pos).setY(FL);
  pawn.quaternion.setFromAxisAngle(ps.axis, ps.lean);
  // lamps
  const bumps = [T.bump1, T.bump2, T.bump3];
  lamps.forEach((l, i) => {
    const tb = bumps[i]; let k = 0;
    if (t >= tb) { const tau = t - tb; k = clamp01(tau / 0.05) * (1 + 0.35 * Math.exp(-tau * 7) * Math.sin(tau * 70)); }
    if (t >= T.guide0) k *= 1 - 0.65 * clamp01((t - T.guide0) / 0.8);   // the old mistakes dim once the guide appears
    l.mat.emissiveIntensity = 9 * k; l.mat.color.set(k > 0.02 ? '#ff6a5a' : '#6d6a66'); l.light.intensity = 3.2 * k;
  });
  // guide line
  const gu = clamp01((t - T.guide0) / (T.guide1 - T.guide0));
  guide.visible = gu > 0;
  if (gu > 0) {
    const g = ease(gu); guideGeo.setDrawRange(0, Math.floor(GSEG * g) * 10 * 6);
    const hp = guideCurve.getPointAt(Math.min(0.999, g));
    const pulse = t > T.guide1 ? 0.75 + 0.25 * Math.sin((t - T.guide1) * 3) : 1;
    headSprite.visible = gu < 1; headSprite.position.copy(hp).setY(FL + 0.06);
    guideHead.position.copy(hp).setY(FL + 0.25); guideHead.intensity = (gu < 1 ? 2.2 : 0.0);
    mGuide.color.set('#ffd21f').multiplyScalar(2.4 * pulse);
    if (t > T.go5) {                                // the line is "used up" behind the pawn as it walks
      const l = legs[4]; const u = clamp01((t - l.t0) / (l.t1 - l.t0)); const s = fStop(u);
      const start = Math.floor(GSEG * s) * 10 * 6; guideGeo.setDrawRange(start, GSEG * 10 * 6 - start);
    }
  } else { headSprite.visible = false; guideHead.intensity = 0; }
  // the college lights up when the pawn arrives
  const lit = clamp01((t - (T.arrive - 0.6)) / 1.2);
  mWin.emissiveIntensity = 2.2 * ease(lit); collegeLight.intensity = 3.5 * ease(lit);
  composer.render();
}

window.render = render;
window.INFO = { seed: M.seed, L: M.L, branches: M.branches.map(b => ({ at: b.i, depth: b.d, leaf: b.leaf })), legs: legs.map(l => ({ t0: l.t0, t1: l.t1, len: +l.sp.len.toFixed(2), speed: +(l.sp.len / (l.t1 - l.t0)).toFixed(2) })) };
render(0);
window.READY = true;
