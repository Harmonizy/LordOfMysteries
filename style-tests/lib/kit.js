// Shared helpers for the 2D style tests. Every drawing is a pure function of t.
import { rng, lerp, clamp01, noise } from '/.claude/skills/cinematic-3d-video/templates/starter/lib/math.js';
export * from '/.claude/skills/cinematic-3d-video/templates/starter/lib/math.js';
export const W = 1920, H = 1080, DUR = 5, TAU = Math.PI * 2;

export const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
export async function fonts() { await Promise.all([...document.fonts].map((f) => f.load())); await document.fonts.ready; }

/** Full-window 2D canvas; draw(g, t) works in 1920x1080 units. onTwos: hold each drawing for 2 frames (12 fps). */
export async function run2d(draw, { hold = 0 } = {}) {
  await fonts();
  const dpr = devicePixelRatio || 1, c = mk(innerWidth * dpr, innerHeight * dpr);
  c.style.cssText = 'display:block;width:100vw;height:100vh'; document.body.prepend(c);
  const g = c.getContext('2d'), k = c.width / W;
  finish((t) => { const q = hold ? Math.floor(t * hold + 1e-4) / hold : t; g.setTransform(k, 0, 0, k, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; draw(g, q); });
}
export function finish(seek) { window.seek = seek; window.__duration = DUR; seek(0); window.__ready = true; }

export function text(g, s, x, y, size, font, fill, { align = 'left', ls = 0, weight = 400, stroke, sw = 0, base = 'alphabetic' } = {}) {
  g.font = `${weight} ${size}px "${font}"`; g.textAlign = align; g.textBaseline = base; g.letterSpacing = ls + 'px';
  if (stroke) { g.lineJoin = 'round'; g.lineWidth = sw; g.strokeStyle = stroke; g.strokeText(s, x, y); }
  if (fill) { g.fillStyle = fill; g.fillText(s, x, y); }
}

/** Neutral grain tile: draw it with 'multiply' or 'overlay'. */
export function grain(w, h, seed = 1, amp = 40, mid = 215, fibres = 0) {
  const c = mk(w, h), g = c.getContext('2d'), r = rng(seed), d = g.createImageData(w, h);
  for (let i = 0; i < d.data.length; i += 4) { const v = mid + (r() - 0.5) * amp; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  g.putImageData(d, 0, 0);
  for (let i = 0; i < fibres; i++) { const x = r() * w, y = r() * h, a = r() * TAU, l = 10 + r() * 40; g.strokeStyle = `rgba(${r() < 0.5 ? '60,40,20' : '255,250,235'},${0.05 + r() * 0.12})`; g.lineWidth = 0.5 + r(); g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * 0.5 + r() * 8, y + Math.sin(a) * l * 0.5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  return c;
}
/** Soft blotches for stains and mist. */
export function blotch(w, h, seed, n, color, rMin, rMax, a = 0.1) {
  const c = mk(w, h), g = c.getContext('2d'), r = rng(seed);
  for (let i = 0; i < n; i++) { const x = r() * w, y = r() * h, q = lerp(rMin, rMax, r()), G = g.createRadialGradient(x, y, 0, x, y, q); G.addColorStop(0, `rgba(${color},${a * r()})`); G.addColorStop(1, `rgba(${color},0)`); g.fillStyle = G; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
  return c;
}

/** The recurring character: a faceless gentleman in a top hat. Origin at the bottom centre, about 600 units tall. */
export const FOOL = (() => {
  const P = (d) => new Path2D(d);
  return {
    body: P('M-62 -272 C-120 -250 -196 -236 -214 -150 L-262 0 L262 0 L214 -150 C196 -236 120 -250 62 -272 Z'),
    shirt: P('M-34 -262 L0 -120 L34 -262 Z'),
    tie: P('M-13 -246 L13 -246 L8 -222 L17 -150 L0 -128 L-17 -150 L-8 -222 Z'),
    lapelL: P('M-42 -270 L-104 -226 L-70 -190 L-92 -176 L-6 -96 L-30 -246 Z'),
    lapelR: P('M42 -270 L104 -226 L70 -190 L92 -176 L6 -96 L30 -246 Z'),
    collar: P('M-52 -262 L-84 -344 C-92 -300 -104 -268 -128 -246 L-30 -214 Z M52 -262 L84 -344 C92 -300 104 -268 128 -246 L30 -214 Z'),
    head: P('M-58 -412 C-66 -346 -44 -278 0 -262 C44 -278 66 -346 58 -412 Z'),
    crown: P('M-80 -418 C-72 -500 -82 -545 -94 -582 C-40 -600 40 -600 94 -582 C82 -545 72 -500 80 -418 Z'),
    band: P('M-80 -422 C-78 -442 -77 -452 -77 -464 C-30 -452 30 -452 77 -464 C77 -452 78 -442 80 -422 C30 -408 -30 -408 -80 -422 Z'),
    brim: P('M-146 -432 C-100 -402 100 -402 146 -432 C120 -388 60 -380 0 -380 C-60 -380 -120 -388 -146 -432 Z'),
  };
})();
export const FOOL_ORDER = ['body', 'shirt', 'tie', 'lapelL', 'lapelR', 'collar', 'head', 'crown', 'band', 'brim'];
export function fool(g, colors, line) {
  for (const k of FOOL_ORDER) { const c = colors[k] ?? colors.all; if (c) { g.fillStyle = c; g.fill(FOOL[k]); } if (line) { g.strokeStyle = line.color; g.lineWidth = line.w; g.lineJoin = 'round'; g.stroke(FOOL[k]); } }
}

/** One tapered tentacle as a filled shape. */
export function tentacle(g, x, y, ang, len, w, ph, curl = 1.2, wave = 0.35) {
  const L = [], R = [], n = 26; let a = ang, px = x, py = y;
  for (let i = 0; i <= n; i++) { const p = i / n, q = w * Math.pow(1 - p, 0.8) / 2; L.push([px - Math.sin(a) * q, py + Math.cos(a) * q]); R.push([px + Math.sin(a) * q, py - Math.cos(a) * q]); a += (curl * p * 2 + Math.sin(ph + p * 5) * wave) / n * 2; px += Math.cos(a) * len / n; py += Math.sin(a) * len / n; }
  g.beginPath(); L.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); R.reverse().forEach((p) => g.lineTo(...p)); g.closePath(); g.fill();
}
/** What the gentleman turns into: same hat, tentacles from the shoulders. grow 0..1. */
export function monster(g, t, grow, fill, eyes) {
  g.fillStyle = fill;
  const r = rng(11);
  for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1, y = -40 - r() * 250, l = (230 + r() * 330) * grow, a = -Math.PI / 2 + s * (0.45 + r() * 1.25); tentacle(g, s * (40 + r() * 150), y, a, l, 46 + r() * 44, t * 2.2 + i * 1.7, s * (0.8 + r() * 1.6)); }
  for (const k of ['body', 'collar', 'head', 'crown', 'brim']) g.fill(FOOL[k]);
  if (eyes && grow > 0.3) { g.fillStyle = eyes; const q = rng(5); for (let i = 0; i < 9; i++) { const x = (q() - 0.5) * 300, y = -60 - q() * 270, o = clamp01((grow - 0.3) * 3 - i * 0.12); g.beginPath(); g.ellipse(x, y, 13, 9 * o * (0.7 + 0.3 * Math.abs(noise(t * 2 + i * 9, 3))), 0, 0, TAU); g.fill(); } }
}

/** Full-screen fragment shader fed by a canvas ("tone"). Returns draw(t). */
export function quad(frag, tone, extra = {}) {
  const dpr = devicePixelRatio || 1, c = mk(innerWidth * dpr, innerHeight * dpr); c.style.cssText = 'position:absolute;inset:0;width:100vw;height:100vh'; document.body.prepend(c);
  const gl = c.getContext('webgl', { preserveDrawingBuffer: true }), p = gl.createProgram();
  const sh = (ty, s) => { const o = gl.createShader(ty); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); };
  sh(gl.VERTEX_SHADER, 'attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;v.y=1.-v.y;gl_Position=vec4(a,0.,1.);}');
  sh(gl.FRAGMENT_SHADER, `precision highp float;varying vec2 v;uniform sampler2D T;uniform float t;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+17.;a*=.5;}return s;}
${frag}`);
  gl.linkProgram(p); gl.useProgram(p);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(p, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(p, 'a'), 2, gl.FLOAT, false, 0, 0);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
  for (const [k, q] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, q);
  gl.viewport(0, 0, c.width, c.height);
  return (t) => { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, tone); gl.uniform1f(gl.getUniformLocation(p, 't'), t); gl.drawArrays(gl.TRIANGLES, 0, 3); };
}
