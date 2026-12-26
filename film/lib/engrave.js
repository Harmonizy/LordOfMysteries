// The film's main look: a lit 3D scene redrawn as a steel engraving on aged paper. engrave(options, build): build(ctx) returns update(t).
import { THREE, createStage, installTimeline, ease, seg, lerp, rng, noise, clamp01 } from '/.claude/skills/cinematic-3d-video/templates/starter/lib/stage.js';
import { std } from '/style-tests/lib/man3d.js';
export { THREE, ease, seg, lerp, rng, noise, clamp01 };
export const M = (c, o) => std(c, { roughness: .9, ...o });
export const BW = { skin: '#f6f6f6', blush: '#d8d8d8', shade: '#a0a0a0', line: '#050505', iris: ['#101010', '#444444', '#b0b0b0'], lip: '#909090', white: '#ffffff', brow: '#0a0a0a' };
export const SUIT = () => ({ face: { ...BW }, skin: M(0xffffff), hair: M(0x2c2c2c, { roughness: .4 }), hat: M(0x3a3a3a, { roughness: .45 }), band: M(0xd01020), coat: M(0x555555), lapel: M(0x303030), shirt: M(0xffffff), tie: M(0xd01020) });
export const add = (p, g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
export const box = (p, w, h, d, m, x, y, z) => add(p, new THREE.BoxGeometry(w, h, d), m, x, y, z);
export const cyl = (p, r0, r1, h, m, x, y, z, n = 28) => add(p, new THREE.CylinderGeometry(r0, r1, h, n), m, x, y, z);
export const lathe = (p, pts, m, n = 48) => add(p, new THREE.LatheGeometry(pts.map((q) => new THREE.Vector2(...q)), n), m);
export const caption = (html, css) => { const d = document.createElement('div'); d.className = 'cap'; d.style.cssText = 'color:#2a1c14;mix-blend-mode:multiply;' + css; d.innerHTML = html; document.body.append(d); return d; };
const FRAG = `precision highp float;varying vec2 v;uniform sampler2D C,N;uniform float t,reveal,cloud,dark,burn,rain;uniform vec2 px;uniform vec4 moon;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){return n(p)*.5+n(p*2.1)*.3+n(p*4.3)*.2;}
float ln(float c,float w){float d=abs(fract(c)-.5)*2.;return smoothstep(w+.16,w-.16,1.-d);}
void main(){vec2 p=v*vec2(1920.,1080.);vec3 c=texture2D(C,v).rgb;vec4 N4=texture2D(N,v);vec3 nn=N4.xyz*2.-1.;float on=N4.a;
 float L=pow(clamp(dot(c,vec3(.3,.6,.1)),0.,1.),.45);float red=smoothstep(.25,.6,(c.r-c.g)/(c.r+.02))*step(.02,c.r)*on;float blu=smoothstep(.25,.6,(c.b-c.r)/(c.b+.02))*step(.02,c.b)*on;if(max(red,blu)>.5)L=clamp(L*1.6,0.,.66);
 vec2 q=p+vec2(nn.y*26.,nn.x*26.)*on;float wob=(fb(p*.03)-.5)*.6,d=1.-L,k=0.;
 float a1=(q.y*.94+q.x*.34)/7.+wob+nn.x*1.6*on,a2=(q.y*.80-q.x*.60)/7.5+wob,a3=(q.x*.95+q.y*.2)/7.5+wob;
 k=max(k,ln(a1,clamp(d*1.15-.10,0.,.92))*step(.12,d));k=max(k,ln(a2,clamp(d*1.2-.52,0.,.85))*step(.45,d));k=max(k,ln(a3,clamp(d*1.4-.92,0.,.9))*step(.70,d));
 float sky=1.-on;vec2 m=p-moon.xy;float mr=length(m);float cl=smoothstep(.45,.75,fb(vec2(p.x*.0035-t*.05,p.y*.009)))*cloud;float halo=smoothstep(moon.z*3.2,moon.z,mr)*step(1.,moon.z);
 float sl=ln(p.y/8.+n(p*.0022)*2.2,clamp(.16+.34*cl+.18*v.y+dark*(1.-.75*halo),0.,.93));if(dark>.2)sl=max(sl,ln(a2,clamp(dark*.95*(1.-halo)-.1,0.,.8)));k=mix(k,sl,sky);
 vec2 e1=vec2(px.x*1.6,0.),e2=vec2(0.,px.y*1.6);float e=length(texture2D(N,v+e1).xyz-texture2D(N,v-e1).xyz)+length(texture2D(N,v+e2).xyz-texture2D(N,v-e2).xyz);k=max(k,smoothstep(.35,.75,e));
 float mo=smoothstep(moon.z+1.,moon.z-1.,mr)*sky*step(1.,moon.z);k=mix(k,ln((m.x+m.y)/7.,.34+.3*smoothstep(-moon.z*.7,moon.z*.8,m.x-m.y)+.12*fb(m*.03)),mo);k=max(k,smoothstep(3.,1.5,abs(mr-moon.z))*sky*step(1.,moon.z));
 if(rain>0.){for(int i=0;i<2;i++){float g=i==0?11.:23.,rx=p.x+p.y*.14+float(i)*5.,co=floor(rx/g),rs=h(vec2(co,3.+float(i))),yy=p.y/(300.+260.*rs+float(i)*240.)+t*(1.9+rs)+rs*7.,ry=fract(yy);k*=1.-.8*smoothstep(0.,.05,ry)*smoothstep(.22,.05,ry)*step(h(vec2(co,floor(yy))),rain)*smoothstep(.5,.2,abs(fract(rx/g)-.5)*g/3.2);}}
 vec3 paper=vec3(.875,.825,.715)*(1.-.12*fb(p*.004)-.05*n(p*.9));float f=smoothstep(.0,.10,min(min(v.x,1.-v.x)*1.78,min(v.y,1.-v.y))+(fb(p*.02)-.5)*.05);k*=f;
 float r0=fb(p*.0045)*.55+.45*length((v-.5)*vec2(1.3,1.))+.10*n(p*.05),rv=smoothstep(0.,.10,reveal*1.25-r0);k*=rv;k=max(k,smoothstep(.05,.0,abs(reveal*1.25-r0-.03))*.55*step(.001,reveal)*step(reveal,.999)*n(p*.12));
 vec3 ink=mix(mix(vec3(.115,.085,.070),vec3(.55,.075,.095),max(red,mo)),vec3(.055,.170,.430),blu);k*=.93+.07*n(p*.6);vec3 o=mix(paper,ink,k);
 float b=burn*1.35-r0;o=mix(o,vec3(.045,.03,.028),smoothstep(0.,.06,b)*step(.001,burn));o=mix(o,vec3(.36,.10,.05),smoothstep(.05,0.,abs(b))*step(.001,burn)*.8);gl_FragColor=vec4(o,1.);}`;
export async function engrave({ duration, fov = 24, moon = null, cloud = 1, dark = 0, rain = 0, key = [-6, 6, 8], keyI = 3.1, amb = .35, sh = 9, etch = 1.4, revealFrom = 0 }, build) {
  await Promise.all([...document.fonts].map((f) => f.load()));
  const S = createStage({ background: 0xffffff, envIntensity: .12, fov, bloom: null }), { scene, camera, renderer } = S; scene.fog = null; renderer.toneMapping = THREE.NoToneMapping;
  const sun = new THREE.DirectionalLight(0xffffff, keyI); sun.position.set(...key); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.normalBias = .03; sun.shadow.bias = -.0004; Object.assign(sun.shadow.camera, { left: -sh, right: sh, top: sh, bottom: -sh, far: 60 }); const ambient = new THREE.AmbientLight(0xffffff, amb); scene.add(sun, sun.target, ambient);
  const mk = () => new THREE.WebGLRenderTarget(innerWidth * devicePixelRatio, innerHeight * devicePixelRatio, { type: THREE.HalfFloatType, samples: 4 }), rtC = mk(), rtN = mk(), nm = new THREE.MeshNormalMaterial({ side: THREE.DoubleSide });
  const U = { C: { value: rtC.texture }, N: { value: rtN.texture }, t: { value: 0 }, reveal: { value: 1 }, burn: { value: 0 }, cloud: { value: cloud }, dark: { value: dark }, rain: { value: rain }, moon: { value: new THREE.Vector4(0, 0, 0, 0) }, px: { value: new THREE.Vector2(1 / 1920, 1 / 1080) } };
  const ps = new THREE.Scene(), pc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); ps.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ uniforms: U, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: FRAG })));
  const ctx = { scene, camera, U, sun, ambient, moon: moon && { p: new THREE.Vector3(...moon.p), r: moon.r } }, update = await build(ctx), a = new THREE.Vector3(), b = new THREE.Vector3(), white = new THREE.Color(0xffffff);
  installTimeline({ duration, render() {
    if (ctx.moon) { camera.updateMatrixWorld(); a.copy(ctx.moon.p).project(camera); b.set(0, ctx.moon.r, 0).applyQuaternion(camera.quaternion).add(ctx.moon.p).project(camera); U.moon.value.set((a.x * .5 + .5) * 1920, (a.y * .5 + .5) * 1080, a.z < 1 ? Math.abs(b.y - a.y) * 540 : 0, 0); }
    scene.background = white; renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.setRenderTarget(rtC); renderer.render(scene, camera); scene.background = null; scene.overrideMaterial = nm; renderer.setClearColor(0x808080, 0); renderer.setRenderTarget(rtN); renderer.clear(); renderer.render(scene, camera); scene.overrideMaterial = null; renderer.setRenderTarget(null); renderer.render(ps, pc);
  }, update(t) { U.t.value = t; U.reveal.value = etch ? lerp(revealFrom, 1, seg(t, 0, etch, ease.inOutSine)) : 1; update(t); } });
}
