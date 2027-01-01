// Three.js stage: renderer + tone mapping + environment lighting + bloom, and the timeline hook.
// Resolved through the import map in index.html ("three" and "three/addons/").
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { drawFrame, setQaRenderer } from './qa.js';

export * from './math.js';
export { THREE };
// trackText(object, label, camera): call it once per 3D text, so `render.mjs --qa` checks it like HTML text (frame edges,
// safe area, contrast, objects in front). For a UI panel or screen add { panel: true }: only what covers it is checked.
export { trackText } from './qa.js';

let stageRenderer = null; // set by createStage()

/**
 * Creates renderer, scene, camera and post-processing.
 *  - preserveDrawingBuffer is required: the screenshot is taken after seek() returns.
 *  - The composer renders into a 4x multisampled HDR target (antialiasing + values above 1.0 for bloom).
 *  - A built-in studio environment (no files to download) gives metals and glass something to reflect.
 *  - The `renderer.setPixelRatio(devicePixelRatio)` call is what makes `render.mjs --scale 2` give sharper output.
 */
export function createStage({
  background = 0x05060a,
  alpha = new URLSearchParams(location.search).has('alpha'),
  fov = 40,
  exposure = 1.0,
  envIntensity = 0.6,
  bloom = { strength: 0.8, radius: 0.6, threshold: 0.85 }, // set to null to disable
  maxHDR = 16, // brightest value that reaches the bloom; set to null to disable
} = {}) {
  const transparent = Boolean(alpha || background === null);
  const w = window.innerWidth, h = window.innerHeight, dpr = window.devicePixelRatio || 1;

  const renderer = new THREE.WebGLRenderer({
    antialias: true,
    preserveDrawingBuffer: true,
    powerPreference: 'high-performance',
    alpha: transparent,
  });
  stageRenderer = renderer;
  setQaRenderer(renderer);
  renderer.setPixelRatio(dpr);
  renderer.setSize(w, h);
  if (transparent) {
    renderer.setClearColor(0x000000, 0);
    document.documentElement.style.background = 'transparent';
    document.body.style.background = 'transparent';
  }
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = exposure;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  if (!transparent) scene.background = new THREE.Color(background);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = envIntensity;

  const camera = new THREE.PerspectiveCamera(fov, w / h, 0.1, 200);

  const target = new THREE.WebGLRenderTarget(w * dpr, h * dpr, { type: THREE.HalfFloatType, samples: 4 });
  const composer = new EffectComposer(renderer, target);
  composer.setPixelRatio(dpr);
  composer.setSize(w, h);
  composer.addPass(new RenderPass(scene, camera));
  // UnrealBloomPass blends additively with alpha=1.0, turning empty background opaque; skip bloom in alpha mode.
  const useBloom = bloom && !transparent;
  let bloomPass = null;
  if (useBloom && maxHDR) {
    // A one-pixel specular highlight can be hundreds of times brighter than 1.0 (glancing angles on clearcoat);
    // the bloom blurs it into a visible square "firefly". Tone mapping makes 16 and 200 look the same white,
    // so clamping here only changes the glow.
    composer.addPass(new ShaderPass({
      uniforms: { tDiffuse: { value: null }, maxHDR: { value: maxHDR } },
      vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: 'uniform sampler2D tDiffuse; uniform float maxHDR; varying vec2 vUv;'
        + 'void main() { vec4 c = texture2D(tDiffuse, vUv); gl_FragColor = vec4(min(c.rgb, vec3(maxHDR)), c.a); }',
    }));
  }
  if (useBloom) {
    bloomPass = new UnrealBloomPass(new THREE.Vector2(w, h), bloom.strength, bloom.radius, bloom.threshold);
    composer.addPass(bloomPass);
  }
  composer.addPass(new OutputPass()); // applies tone mapping + sRGB conversion last

  const resize = () => {
    const nw = Math.max(1, window.innerWidth), nh = Math.max(1, window.innerHeight);
    const ndpr = window.devicePixelRatio || 1;
    camera.aspect = nw / nh;
    camera.updateProjectionMatrix();
    renderer.setPixelRatio(ndpr);
    renderer.setSize(nw, nh);
    composer.setPixelRatio(ndpr);
    composer.setSize(nw, nh);
  };
  window.addEventListener('resize', resize);

  return { THREE, renderer, scene, camera, composer, bloomPass, alpha: transparent, resize, render: () => composer.render() };
}

// What to put in so that ACES tone mapping (three's ACESFilmicToneMapping at exposure 1) gives the wanted colour back.
const UN_ACES = `
vec3 unAces(vec3 c) {
  c = inverse(mat3(1.60475, -0.10208, -0.00327, -0.53108, 1.10813, -0.07276, -0.07367, -0.00605, 1.07602)) * c;
  vec3 a = 1.0 - 0.983729 * c, b = 0.0245786 - 0.4329510 * c, k = -0.000090537 - 0.238081 * c;
  vec3 v = (-b + sqrt(max(b * b - 4.0 * a * k, 0.0))) / (2.0 * a);
  return inverse(mat3(0.59719, 0.07600, 0.02840, 0.35458, 0.90834, 0.13383, 0.04823, 0.01566, 0.83777)) * v * 0.6;
}
`;

/**
 * The user's own picture (app screenshot, logo, photo) as a flat mesh in the scene, readable and in its own colours:
 *   const screen = await loadPicture('./screenshot.png', { height: 3.6, radius: 0.03 });  scene.add(screen);
 * A plain texture is not enough: tone mapping washes its colours out and a white page is over the bloom threshold, so a
 * screenshot turns into a glowing white card. Here both are undone; white comes out as `white` (light at 0..1), just
 * under the threshold. An SVG is drawn `pixels` wide or high (its long side), so it stays sharp close up.
 * Give `width` or `height` in world units; the other side follows. `radius` rounds the corners (share of the short side).
 */
export async function loadPicture(url, { width, height, radius = 0, pixels = 2048, white = 0.7 } = {}) {
  const img = new Image();
  img.crossOrigin = 'anonymous';
  img.src = url;
  try { await img.decode(); } catch { throw new Error(`loadPicture: could not load ${url} (is it next to index.html, and a PNG, JPEG, WebP or SVG?)`); }
  const svg = /^data:image\/svg|\.svg(?:[?#]|$)/i.test(url), long = Math.max(img.naturalWidth, img.naturalHeight);
  const k = (svg ? pixels : Math.min(long, 4096)) / long;
  const c = document.createElement('canvas');
  c.width = Math.max(1, Math.round(img.naturalWidth * k));
  c.height = Math.max(1, Math.round(img.naturalHeight * k));
  const g = c.getContext('2d');
  if (radius > 0) { g.beginPath(); g.roundRect(0, 0, c.width, c.height, radius * Math.min(c.width, c.height)); g.clip(); }
  g.drawImage(img, 0, 0, c.width, c.height);

  const map = new THREE.CanvasTexture(c);
  map.colorSpace = THREE.SRGBColorSpace;
  map.anisotropy = stageRenderer ? stageRenderer.capabilities.getMaxAnisotropy() : 8; // sharp when the picture is tilted
  const material = new THREE.MeshBasicMaterial({ map, transparent: true, fog: false, side: THREE.DoubleSide });
  const aces = !stageRenderer || stageRenderer.toneMapping === THREE.ACESFilmicToneMapping;
  material.onBeforeCompile = (shader) => {
    shader.uniforms.pictureWhite = { value: white };
    shader.fragmentShader = `uniform float pictureWhite;\n${UN_ACES}\n${shader.fragmentShader}`
      .replace('#include <map_fragment>', `#include <map_fragment>\n  diffuseColor.rgb *= pictureWhite;${aces ? ' diffuseColor.rgb = unAces(diffuseColor.rgb);' : ''}`);
  };
  const ratio = c.width / c.height, h = height ?? (width !== undefined ? width / ratio : 2);
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(h * ratio, h), material);
  mesh.name = url.startsWith('data:') ? 'picture' : url.split(/[?#]/)[0].split('/').pop();
  return mesh;
}

/**
 * Connects the scene to the renderer script.
 *   update(t)  - set every animated value for time t (seconds). Must be a pure function of t.
 *   render()   - draw the frame (stage.render)
 * Adding ?live to the page URL plays it as a real-time loop in a normal browser tab for previewing.
 */
export function installTimeline({ duration, update, render }) {
  let lastT = 0;
  const seek = (t) => { lastT = t; update(t); drawFrame(render); };
  window.__duration = duration;
  window.seek = seek;
  // Fonts first: a frame drawn while a web font is still loading shows the fallback font, and stays in the video.
  return fontsReady().then(() => {
    if (new URLSearchParams(location.search).has('live')) {
      const start = performance.now();
      const loop = () => { seek(((performance.now() - start) / 1000) % duration); requestAnimationFrame(loop); };
      requestAnimationFrame(loop);
    } else {
      seek(0); // never leave the first frame black
      window.addEventListener('resize', () => seek(lastT));
    }
    window.__ready = true;
  });
}

/**
 * Resolves once every font declared with @font-face on the page has loaded (fonts/fonts.css declares the bundled
 * Inter and JetBrains Mono). installTimeline() waits for it. A browser only fetches a font when visible text needs
 * it, so await this before drawing text on a canvas (a texture for a 3D title, a UI panel) once at start-up:
 *   await fontsReady();  ctx.font = '700 64px Inter';  ctx.fillText('TITLE', 0, 64);
 * A font that fails to load is left out (the renderer reports the failed request).
 */
export function fontsReady() {
  if (typeof document === 'undefined' || !document.fonts) return Promise.resolve();
  return Promise.all([...document.fonts].map((f) => f.load().catch(() => null))).then(() => document.fonts.ready).then(() => undefined);
}
