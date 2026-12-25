// The scene's side of `render.mjs --qa`: which 3D text there is, where it is on screen and what covers it.
// Nothing to edit or read for a scene: lib/stage.js re-exports trackText() and calls the rest.
import * as THREE from 'three';

/**
 * Lets `render.mjs --qa` check 3D text (a text mesh, a plane with a canvas texture) like HTML text: against the frame
 * edges and the safe area, and for contrast with what is behind it. Call it once per text object. The object's
 * on-screen box is reported through window.__qaText() while it is visible, in front of the camera and at least 30%
 * opaque (for a Group, while any of its meshes is); for the contrast check, window.__qaHideText(true) makes the frames installTimeline draws leave it out.
 * It also reports how much of the text is covered by objects in front of it (see coverOf).
 * { panel: true } is for a surface with text on it (a UI panel, a screen, a sign): only what covers it is checked, as
 * it has its own background and may run out of the frame.
 */
const trackedText = [];
let textHidden = false;
export function trackText(object, label, camera, { panel = false } = {}) {
  trackedText.push({ object, label: String(label), camera, panel });
  window.__qaHideText = (hide) => { textHidden = Boolean(hide); };
  window.__qaText = () => trackedText.flatMap(({ object, label, camera, panel }, id) => {
    for (let o = object; o; o = o.parent) if (!o.visible) return [];
    // Faded out when every material drawn for it is: the object's own, or its meshes' for a Group of letters or lines.
    const mats = [];
    object.traverseVisible((o) => { if (o.material) mats.push(...[o.material].flat().filter(Boolean)); });
    if (mats.length && mats.every((m) => m.transparent && m.opacity < 0.3)) return [];
    // The corners of each mesh's own box (each instance's, for an InstancedMesh), in world space. One box around the
    // whole object would be too large when it is turned or spread in depth: its corners mix near and far.
    object.updateWorldMatrix(true, true);
    camera.updateMatrixWorld();
    const corners = [], local = new THREE.Matrix4(), world = new THREE.Matrix4();
    const addBox = (box, matrix) => {
      for (let i = 0; i < 8; i++) corners.push(new THREE.Vector3(i & 1 ? box.max.x : box.min.x, i & 2 ? box.max.y : box.min.y, i & 4 ? box.max.z : box.min.z).applyMatrix4(matrix));
    };
    object.traverseVisible((o) => {
      if (!o.isMesh || !o.geometry) return;
      if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
      // Instances scaled to (almost) nothing are hidden: a common way to keep them out of the picture until they appear.
      if (o.isInstancedMesh) {
        for (let i = 0; i < o.count; i++) {
          o.getMatrixAt(i, local);
          if (Math.abs(local.determinant()) > 1e-9) addBox(o.geometry.boundingBox, world.multiplyMatrices(o.matrixWorld, local));
        }
      }
      else addBox(o.geometry.boundingBox, o.matrixWorld);
    });
    let meshes = 0;
    object.traverseVisible((o) => { if (o.isMesh) meshes++; });
    if (meshes && !corners.length) return []; // every instance hidden
    if (!corners.length) { // not a mesh (points, sprites, lines): the box around the object
      const box = new THREE.Box3().setFromObject(object);
      if (box.isEmpty()) return [];
      addBox(box, new THREE.Matrix4());
    }
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const p of corners) {
      if (p.clone().applyMatrix4(camera.matrixWorldInverse).z >= -camera.near) return []; // behind or at the camera
      p.project(camera);
      const x = ((p.x + 1) / 2) * innerWidth, y = ((1 - p.y) / 2) * innerHeight;
      x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y);
    }
    return [{ text: label, id, x0, y0, x1, y1, panel, ...coverOf(object, camera, { x0, y0, x1, y1 }) }];
  });
}

/**
 * How much of a tracked text is covered by other meshes: its box on screen is drawn small, as a flat mask, once with
 * the text alone and once with the meshes in front of it. Returns { covered: 0..1, coveredBy: name of a mesh in front }.
 * Left out, because the text may still show through or around them: other tracked text, glass, faint materials,
 * transparent ones with a texture or a shader (glows, smoke), points, sprites and 1 px lines.
 */
let stageRenderer = null; // set by createStage()
export function setQaRenderer(renderer) { stageRenderer = renderer; }
let mask = null;
const SIDES = [THREE.FrontSide, THREE.BackSide, THREE.DoubleSide];
const solid = (m) => m && m.visible && m.colorWrite && !(m.transmission > 0.5)
  && !(m.transparent && (m.opacity < 0.3 || m.map || m.alphaMap || m.isShaderMaterial));
function coverOf(object, camera, box) {
  if (window.__qaSkipCover) return { covered: 0 }; // render.mjs asks for this on a few frames per second only
  const x0 = Math.max(0, box.x0), y0 = Math.max(0, box.y0), w = Math.min(innerWidth, box.x1) - x0, h = Math.min(innerHeight, box.y1) - y0;
  let scene = object, onTop = false;
  while (scene.parent) scene = scene.parent;
  const own = new Set(), others = [], texts = [];
  for (const t of trackedText) t.object.traverse((o) => own.add(o));
  object.traverseVisible((o) => {
    if (!o.isMesh || !o.layers.test(camera.layers)) return;
    texts.push(o);
    if ([o.material].flat().some((m) => m.depthTest === false)) onTop = true; // drawn over everything
  });
  // What the frame itself leaves out as outside the view is not in front of anything.
  const view = new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse));
  scene.traverseVisible((o) => {
    if (o.isMesh && o.frustumCulled && !view.intersectsObject(o)) return;
    if (!o.isMesh || own.has(o) || !o.layers.test(camera.layers)) return;
    const m = [o.material].flat().find(solid);
    if (m) others.push([o, SIDES.indexOf(m.side)]);
  });
  if (!stageRenderer || !scene.isScene || onTop || w < 1 || h < 1 || !others.length || !texts.length) return { covered: 0 };

  const W = 128, H = 32, r = stageRenderer;
  if (!mask) {
    const flat = (color, side, more) => new THREE.MeshBasicMaterial({ color, side, fog: false, toneMapped: false, ...more });
    mask = { target: new THREE.WebGLRenderTarget(W, H), others: SIDES.map((side) => flat(0x000000, side)),
      // pulled slightly towards the camera, so a frame or backing at the same depth does not count as in front
      text: flat(0xffffff, THREE.DoubleSide, { polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -150 }) };
  }
  const cam = camera.clone(false); // the same view, cut to the text's box
  cam.matrixWorldAutoUpdate = false;
  cam.matrixWorld.copy(camera.matrixWorld);
  cam.matrixWorldInverse.copy(camera.matrixWorldInverse);
  cam.setViewOffset(innerWidth, innerHeight, x0, y0, w, h);
  const before = { target: r.getRenderTarget(), alpha: r.getClearAlpha(), color: r.getClearColor(new THREE.Color()), autoClear: r.autoClear,
    shadows: r.shadowMap.autoUpdate, background: scene.background, override: scene.overrideMaterial };
  const layers = [...texts, ...others.map(([o]) => o)].map((o) => [o, o.layers.mask, o.frustumCulled]);
  const TEXT = 28; // layers 28-31 hold the text and the others by side while the mask is drawn
  const draw = (layer, material) => { cam.layers.set(layer); scene.overrideMaterial = material; r.render(scene, cam); };
  const read = () => { const px = new Uint8Array(W * H * 4); r.readRenderTargetPixels(mask.target, 0, 0, W, H, px); return px; };
  let alone, seen;
  try {
    // No culling against the cut view: an InstancedMesh keeps the bounds of its first frame, which may lie outside it.
    for (const [o] of layers) o.frustumCulled = false;
    for (const o of texts) o.layers.set(TEXT);
    for (const [o, side] of others) o.layers.set(TEXT + 1 + side);
    scene.background = null;
    r.shadowMap.autoUpdate = false;
    r.autoClear = false;
    r.setClearColor(0x000000, 1);
    r.setRenderTarget(mask.target);
    r.clear();
    draw(TEXT, mask.text);
    alone = read();
    r.clear();
    mask.others.forEach((m, side) => draw(TEXT + 1 + side, m));
    draw(TEXT, mask.text);
    seen = read();
  } finally {
    for (const [o, m, culled] of layers) { o.layers.mask = m; o.frustumCulled = culled; }
    scene.background = before.background;
    scene.overrideMaterial = before.override;
    r.shadowMap.autoUpdate = before.shadows;
    r.autoClear = before.autoClear;
    r.setClearColor(before.color, before.alpha);
    r.setRenderTarget(before.target);
  }
  let total = 0;
  const hidden = [];
  for (let i = 0; i < W * H; i++) if (alone[i * 4] > 127) { total++; if (seen[i * 4] <= 127) hidden.push(i); }
  if (!hidden.length) return { covered: 0 };
  const tracked = trackedText.find((t) => t.object === object);
  const covered = hidden.length / total;
  // A ray through a detailed mesh is slow, so the name is only looked up when more is hidden than in any frame before.
  // --qa reports the name from the worst frame, which is always one of these.
  if (covered > 0.05 && covered > (tracked.worst || 0)) {
    tracked.worst = covered;
    // Several things can be in front at once: ask at 7 of the hidden pixels and take the name found most often.
    const votes = new Map();
    for (let k = 0; k < 7; k++) {
      const name = nameInFront(hidden[Math.floor((k + 0.5) / 7 * hidden.length)]);
      if (name) votes.set(name, (votes.get(name) || 0) + 1);
    }
    tracked.coveredBy = [...votes].sort((a, b) => b[1] - a[1])[0]?.[0] || '';
  }
  return { covered, coveredBy: tracked.coveredBy };

  // The first mesh on the ray through mask pixel i.
  function nameInFront(i) {
    const x = x0 + ((i % W) + 0.5) / W * w, y = y0 + (1 - (Math.floor(i / W) + 0.5) / H) * h;
    const ray = new THREE.Raycaster();
    ray.setFromCamera(new THREE.Vector2(x / innerWidth * 2 - 1, 1 - y / innerHeight * 2), camera);
    ray.layers.mask = camera.layers.mask;
    const meshes = others.map(([o]) => o);
    // An InstancedMesh keeps the bounds of its first frame: take fresh ones for the ray, then put the old ones back.
    const bounds = meshes.filter((o) => o.isInstancedMesh).map((o) => [o, o.boundingSphere, o.boundingBox]);
    for (const [o] of bounds) { o.boundingSphere = null; o.boundingBox = null; }
    const hit = ray.intersectObjects(meshes, false)[0]?.object;
    for (const [o, sphere, bbox] of bounds) { o.boundingSphere = sphere; o.boundingBox = bbox; }
    return hit ? hit.name || hit.geometry.type : '';
  }
}

// Draws a frame, without the tracked text while --qa asks for that (see trackText).
export function drawFrame(render) {
  if (!textHidden) return render();
  const texts = trackedText.filter(({ panel }) => !panel); // a panel stays: it is part of the picture behind other text
  const shown = texts.map(({ object }) => object.visible);
  for (const { object } of texts) object.visible = false;
  try { render(); } finally { texts.forEach(({ object }, i) => { object.visible = shown[i]; }); }
}
