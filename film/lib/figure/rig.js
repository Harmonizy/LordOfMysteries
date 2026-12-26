import * as THREE from 'three';
export async function rig(url, pick, matOf) {
  const b = await (await fetch(url)).arrayBuffer(), n = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), o = 4 + n, B = b.slice(o);
  const bones = h.bones.map((q) => { const x = new THREE.Bone(); x.name = q.n; x.rest = new THREE.Vector3(...q.h); x.tail = new THREE.Vector3(...q.t); return x; }), G = new THREE.Group();
  h.bones.forEach((q, i) => { const p = q.p; bones[i].position.copy(bones[i].rest); if (p >= 0 && p !== i) { bones[i].position.sub(bones[p].rest); bones[p].add(bones[i]); } else G.add(bones[i]); });
  G.updateMatrixWorld(true); const sk = new THREE.Skeleton(bones); G.bone = Object.fromEntries(bones.map((x) => [x.name, x])); G.parts = {};
  for (const q of h.parts) { if (!pick(q)) continue; const g = new THREE.BufferGeometry(), A = (T, off, c, norm) => new THREE.BufferAttribute(new T(B, off, q.nv * c), c, norm); g.setAttribute('position', A(Float32Array, q.p, 3)); g.setAttribute('normal', A(Int8Array, q.n, 3, true)); g.setAttribute('uv', A(Float32Array, q.u, 2)); g.setAttribute('skinIndex', A(Uint8Array, q.j, 4)); g.setAttribute('skinWeight', A(Uint8Array, q.w, 4, true)); g.setIndex(new THREE.BufferAttribute(q.nv > 65535 ? new Uint32Array(B, q.i, q.ni) : new Uint16Array(B, q.i, q.ni), 1)); const m = new THREE.SkinnedMesh(g, matOf(q)); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; G.add(m); m.bind(sk, new THREE.Matrix4()); G.parts[q.name] = m; }
  return G;
}
