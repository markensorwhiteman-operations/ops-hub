// 3D warehouse view for The Ops Hub. Bundled with esbuild into site/js/ops3d.js.
import {
  Scene, PerspectiveCamera, WebGLRenderer, Color, HemisphereLight, DirectionalLight, AmbientLight,
  BoxGeometry, MeshStandardMaterial, MeshBasicMaterial, InstancedMesh, Object3D, Vector3, Group,
  CatmullRomCurve3, TubeGeometry, Mesh, SphereGeometry, CanvasTexture, SpriteMaterial, Sprite,
  PlaneGeometry, RepeatWrapping, SRGBColorSpace, PCFSoftShadowMap, ConeGeometry, Fog, MathUtils
} from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';

const TALL = { R: 1, A: 1, B: 1, C: 1 };
const BLOCK = { W: 3.2, O: 3, Q: 1.3 };
const LABELS = { I: 'Goods-in', D: 'Despatch', K: 'Cold store', O: 'Offices', Q: 'Charging', S: 'Staging' };

function rackTexture() {
  const c = document.createElement('canvas'); c.width = 64; c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, 64, 256);
  g.fillStyle = 'rgba(0,0,0,0.10)'; for (let i = 0; i < 4; i++) g.fillRect(0, i * 64, 64, 30); // pallets
  g.fillStyle = '#e8792b'; for (let i = 1; i <= 4; i++) g.fillRect(0, i * 64 - 6, 64, 6);      // orange beams
  g.fillStyle = '#2d5fa8'; g.fillRect(0, 0, 5, 256); g.fillRect(59, 0, 5, 256);              // blue uprights
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.wrapS = t.wrapT = RepeatWrapping; return t;
}
function labelSprite(text, dark) {
  const c = document.createElement('canvas'), g = c.getContext('2d'), f = 44;
  g.font = `600 ${f}px Inter, system-ui, sans-serif`;
  const w = Math.ceil(g.measureText(text).width) + 40; c.width = w; c.height = 76;
  g.font = `600 ${f}px Inter, system-ui, sans-serif`;
  g.fillStyle = dark ? 'rgba(12,30,60,.92)' : 'rgba(255,255,255,.94)';
  const r = 16; g.beginPath(); g.roundRect ? g.roundRect(0, 0, w, 76, r) : g.rect(0, 0, w, 76); g.fill();
  g.fillStyle = dark ? '#ffc72c' : '#0c1e3c'; g.textBaseline = 'middle'; g.fillText(text, 20, 40);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace;
  const s = new Sprite(new SpriteMaterial({ map: t, depthTest: false, transparent: true }));
  s.renderOrder = 10; s.userData.ar = w / 76; return s;
}

export function mount(el, o) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const renderer = new WebGLRenderer({ antialias: true, alpha: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFSoftShadowMap;
  renderer.domElement.setAttribute('role', 'img');
  renderer.domElement.setAttribute('aria-label', o.alt || '3D view of the warehouse layout');
  renderer.domElement.tabIndex = 0;
  el.appendChild(renderer.domElement);

  const scene = new Scene();
  const camera = new PerspectiveCamera(45, 1, 0.5, 2000);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = !reduce; controls.dampingFactor = 0.08;
  controls.maxPolarAngle = Math.PI * 0.47; controls.minDistance = 10; controls.screenSpacePanning = false;
  controls.listenToKeyEvents(renderer.domElement);
  controls.keyPanSpeed = 20;

  const hemi = new HemisphereLight(0xffffff, 0x8899aa, 1.2); scene.add(hemi);
  scene.add(new AmbientLight(0xffffff, 0.25));
  const sun = new DirectionalLight(0xffffff, 1.6); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0005; scene.add(sun); scene.add(sun.target);

  const world = new Group(); scene.add(world);
  const tex = rackTexture();
  let raf = 0, needs = true, mover = null, path = null, t0 = 0, dims = { w: 1, d: 1 };

  const clear = () => {
    for (const ch of [...world.children]) {
      world.remove(ch);
      ch.traverse(x => { if (x.geometry) x.geometry.dispose(); if (x.material) { const m = Array.isArray(x.material) ? x.material : [x.material]; m.forEach(mm => { if (mm.map && mm.map !== tex) mm.map.dispose(); mm.dispose(); }); } });
    }
    mover = null; path = null;
  };

  function build(o) {
    clear();
    const { M, MW, MH, col, cell: cs0 } = o, cs = Math.max(0.5, cs0 || 2.5), rh = Math.max(2, o.rackH || 6), dark = !!o.dark;
    scene.background = new Color(dark ? 0x0d1626 : 0xeef2f7);
    scene.fog = new Fog(dark ? 0x0d1626 : 0xeef2f7, Math.max(MW, MH) * cs * 1.6, Math.max(MW, MH) * cs * 4);
    const W = MW * cs, D = MH * cs; dims = { w: W, d: D };
    const pos = i => new Vector3((i % MW + 0.5) * cs - W / 2, 0, (Math.floor(i / MW) + 0.5) * cs - D / 2);
    const dummy = new Object3D(), c = new Color();

    // base slab under everything
    const slab = new Mesh(new BoxGeometry(W + cs, 0.3, D + cs), new MeshStandardMaterial({ color: dark ? 0x1a2436 : 0xcfd6e0, roughness: 1 }));
    slab.position.y = -0.2; slab.receiveShadow = true; world.add(slab);

    // floor tiles
    const floorIdx = [], tallIdx = [], blockIdx = [], coldIdx = [];
    for (let i = 0; i < M.length; i++) {
      const z = M[i];
      if (TALL[z]) tallIdx.push(i); else if (BLOCK[z]) blockIdx.push(i); else floorIdx.push(i);
      if (z === 'K') coldIdx.push(i);
    }
    const fl = new InstancedMesh(new BoxGeometry(1, 1, 1), new MeshStandardMaterial({ roughness: 0.9 }), floorIdx.length || 1);
    fl.receiveShadow = true;
    const heat = o.heat, mx = heat ? Math.max(1, ...heat.filter(Number.isFinite)) : 1;
    floorIdx.forEach((i, k) => {
      const p = pos(i); dummy.position.set(p.x, 0, p.z); dummy.scale.set(cs * 0.98, 0.1, cs * 0.98); dummy.updateMatrix();
      fl.setMatrixAt(k, dummy.matrix);
      if (heat && Number.isFinite(heat[i]) && M[i] !== 'K') { const t = heat[i] / mx; c.setHSL((210 - 210 * t) / 360, 0.8, (55 + 15 * (1 - t)) / 100); }
      else c.set(col[M[i]] || '#ffffff');
      fl.setColorAt(k, c);
    });
    world.add(fl);

    // racking bays with beam texture
    if (tallIdx.length) {
      const g = new BoxGeometry(1, 1, 1); g.translate(0, 0.5, 0);
      const rk = new InstancedMesh(g, new MeshStandardMaterial({ map: tex, roughness: 0.75 }), tallIdx.length);
      rk.castShadow = true; rk.receiveShadow = true;
      tallIdx.forEach((i, k) => {
        const p = pos(i); dummy.position.set(p.x, 0.05, p.z); dummy.scale.set(cs * 0.92, rh, cs * 0.92); dummy.updateMatrix();
        rk.setMatrixAt(k, dummy.matrix); c.set(col[M[i]]); if (M[i] === 'R') c.set('#c3cad6'); rk.setColorAt(k, c);
      });
      world.add(rk);
    }
    // walls, offices, charging
    if (blockIdx.length) {
      const g = new BoxGeometry(1, 1, 1); g.translate(0, 0.5, 0);
      const bl = new InstancedMesh(g, new MeshStandardMaterial({ roughness: 0.85 }), blockIdx.length);
      bl.castShadow = true; bl.receiveShadow = true;
      blockIdx.forEach((i, k) => {
        const p = pos(i), z = M[i]; dummy.position.set(p.x, 0.05, p.z); dummy.scale.set(cs, BLOCK[z] * (z === 'W' ? Math.max(1, rh / 6) : 1), cs); dummy.updateMatrix();
        bl.setMatrixAt(k, dummy.matrix); c.set(z === 'W' ? (dark ? '#56627a' : '#3a4559') : col[z]); bl.setColorAt(k, c);
      });
      world.add(bl);
    }
    // cold store glass box
    if (coldIdx.length) {
      const g = new BoxGeometry(1, 1, 1); g.translate(0, 0.5, 0);
      const cb = new InstancedMesh(g, new MeshStandardMaterial({ color: 0x7dd3e8, transparent: true, opacity: 0.28, depthWrite: false, roughness: 0.2 }), coldIdx.length);
      coldIdx.forEach((i, k) => { const p = pos(i); dummy.position.set(p.x, 0.05, p.z); dummy.scale.set(cs, Math.min(rh, 4.5), cs); dummy.updateMatrix(); cb.setMatrixAt(k, dummy.matrix); });
      world.add(cb);
    }
    // zone labels at each zone's centre
    const groups = {};
    for (let i = 0; i < M.length; i++) if (LABELS[M[i]]) (groups[M[i]] = groups[M[i]] || []).push(i);
    for (const [z, list] of Object.entries(groups)) {
      const p = list.map(pos).reduce((a, b) => a.add(b), new Vector3()).multiplyScalar(1 / list.length);
      const s = labelSprite(LABELS[z], dark), h = cs * 0.85;
      s.scale.set(h * s.userData.ar, h, 1); s.position.set(p.x, (z === 'O' ? 3 : z === 'K' ? Math.min(rh, 4.5) : 1) + h, p.z); world.add(s);
    }
    // sample pick trip
    if (o.route && o.route.length > 1) {
      const pts = []; let last = -1;
      for (const i of o.route) { if (i === last) continue; last = i; const p = pos(i); pts.push(new Vector3(p.x, 0.45, p.z)); }
      const curve = new CatmullRomCurve3(pts, false, 'centripetal', 0.1);
      const tube = new Mesh(new TubeGeometry(curve, Math.min(1600, pts.length * 6), Math.max(0.12, cs * 0.07), 8, false),
        new MeshStandardMaterial({ color: 0xffc72c, emissive: 0xffa000, emissiveIntensity: 0.35, roughness: 0.4 }));
      world.add(tube);
      for (const i of (o.picks || [])) {
        const p = pos(i), m = new Mesh(new ConeGeometry(cs * 0.28, cs * 0.6, 16), new MeshStandardMaterial({ color: 0x0c1e3c, emissive: 0x0c1e3c }));
        m.rotation.x = Math.PI; m.position.set(p.x, rh + cs * 0.55, p.z); world.add(m);
      }
      mover = new Mesh(new SphereGeometry(Math.max(0.35, cs * 0.22), 20, 14), new MeshStandardMaterial({ color: 0x0c1e3c, emissive: 0xffc72c, emissiveIntensity: 0.25 }));
      mover.castShadow = true; mover.position.copy(pts[0]); mover.position.y = 0.9; world.add(mover); path = curve; t0 = performance.now();
      if (reduce) mover.visible = false;
    }
    // light and camera framing
    const R = Math.max(W, D);
    sun.position.set(-R * 0.4, R * 0.9, R * 0.55); sun.target.position.set(0, 0, 0);
    Object.assign(sun.shadow.camera, { left: -R * 0.7, right: R * 0.7, top: R * 0.7, bottom: -R * 0.7, near: 1, far: R * 3 });
    sun.shadow.camera.updateProjectionMatrix();
    controls.maxDistance = R * 3;
    needs = true;
  }

  function home() {
    const R = Math.max(dims.w, dims.d), k = Math.max(1, 1.35 / (camera.aspect || 1.5));
    camera.position.set(-R * 0.15 * k, R * 0.62 * k, R * 0.78 * k); controls.target.set(0, 0, 0); controls.update(); needs = true;
  }
  function size() {
    const w = el.clientWidth || 600, h = el.clientHeight || 420;
    renderer.setSize(w, h, false); renderer.domElement.style.width = '100%'; renderer.domElement.style.height = '100%';
    camera.aspect = w / h; camera.updateProjectionMatrix(); needs = true;
  }
  const ro = new ResizeObserver(size); ro.observe(el);
  controls.addEventListener('change', () => { needs = true; });

  function loop(now) {
    raf = requestAnimationFrame(loop);
    if (controls.enableDamping) controls.update();
    if (mover && path && !reduce && mover.visible) {
      const len = path.getLength(), speed = Math.max(6, len / 22);
      let u = ((Math.max(0, now - t0) / 1000) * speed / Math.max(1e-6, len)) % 1; if (!(u >= 0 && u <= 1)) u = 0;
      const p = path.getPointAt(u); if (p) { mover.position.set(p.x, 0.9, p.z); needs = true; }
    }
    if (needs) { renderer.render(scene, camera); needs = false; }
  }

  build(o); size(); home(); raf = requestAnimationFrame(loop);
  let framed = false; const ro2 = new ResizeObserver(() => { if (!framed && el.clientWidth) { framed = true; size(); home(); } }); ro2.observe(el);

  return {
    update(o2, keepView) { build(o2); if (!keepView) home(); },
    home,
    rotate(deg) { const off = camera.position.clone().sub(controls.target); off.applyAxisAngle(new Vector3(0, 1, 0), MathUtils.degToRad(deg)); camera.position.copy(controls.target).add(off); controls.update(); needs = true; },
    zoom(f) { const off = camera.position.clone().sub(controls.target).multiplyScalar(f); const d = MathUtils.clamp(off.length(), controls.minDistance, controls.maxDistance); off.setLength(d); camera.position.copy(controls.target).add(off); controls.update(); needs = true; },
    tilt(deg) { const off = camera.position.clone().sub(controls.target); const r = off.length(); let phi = Math.acos(off.y / r) + MathUtils.degToRad(deg); phi = MathUtils.clamp(phi, 0.15, controls.maxPolarAngle); const th = Math.atan2(off.x, off.z); off.set(r * Math.sin(phi) * Math.sin(th), r * Math.cos(phi), r * Math.sin(phi) * Math.cos(th)); camera.position.copy(controls.target).add(off); controls.update(); needs = true; },
    png() { renderer.render(scene, camera); return renderer.domElement.toDataURL('image/png'); },
    dispose() { cancelAnimationFrame(raf); ro.disconnect(); ro2.disconnect(); controls.dispose(); clear(); tex.dispose(); renderer.dispose(); renderer.domElement.remove(); }
  };
}
export function supported() {
  try { const c = document.createElement('canvas'); return !!(window.WebGL2RenderingContext && c.getContext('webgl2')) || !!c.getContext('webgl'); } catch (e) { return false; }
}
