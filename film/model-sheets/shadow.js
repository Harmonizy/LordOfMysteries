// Study only, no film uses it: what the settings of the shadow map do in our print styles.
import { THREE } from '../lib/anime/look.js';
/** Settings for the one sun of a studio. normal: offset in metres. */
export const set = (S, { size = 2048, normal = .06, bias = -.0006, type = THREE.PCFSoftShadowMap, radius = 1, sun = 1 } = {}) => { const w = S.sun.shadow; if (w.map) { w.map.dispose(); w.map = null; } if (w.mapPass) { w.mapPass.dispose(); w.mapPass = null; } w.mapSize.set(size, size); w.normalBias = normal; w.bias = bias; w.radius = radius; w.blurSamples = 16; S.r.shadowMap.type = type; S.sun.intensity = Math.PI * sun; };
/** Offset that fits: one and a half texels, whatever the reach. */
export const fit = (reach, size) => 1.5 * 2 * reach / size;
/** A lamp that throws shadows. */
export const lamp = (at, to, { power = 1, angle = 1.1, size = 2048, soft = .25 } = {}) => { const G = new THREE.Group(), l = new THREE.SpotLight(0xffffff, Math.PI * power, 40, angle, soft, 0); l.position.set(...at); l.target.position.set(...to); l.castShadow = true; l.shadow.mapSize.set(size, size); l.shadow.camera.near = .2; l.shadow.normalBias = .012; l.shadow.bias = -.0005; G.add(l, l.target); return G; };
