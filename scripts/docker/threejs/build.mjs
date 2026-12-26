// Runs one generated three.js program and writes its triangles as a GLB (positions + vertex colours).
import * as THREE from "three";
import { readFileSync, writeFileSync } from "node:fs";

function writeGlb(path, pos, col) {
  const P = new Float32Array(pos), C = new Float32Array(col);
  const min = [Infinity, Infinity, Infinity], max = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < P.length; i++) { min[i % 3] = Math.min(min[i % 3], P[i]); max[i % 3] = Math.max(max[i % 3], P[i]); }
  const bin = Buffer.concat([Buffer.from(P.buffer), Buffer.from(C.buffer)]);
  const n = P.length / 3;
  const json = { asset: { version: "2.0", generator: "sand3d-vs-threejs" }, scene: 0, scenes: [{ nodes: [0] }], nodes: [{ mesh: 0 }],
    meshes: [{ primitives: [{ attributes: { POSITION: 0, COLOR_0: 1 }, material: 0, mode: 4 }] }],
    materials: [{ pbrMetallicRoughness: { baseColorFactor: [1, 1, 1, 1], metallicFactor: 0, roughnessFactor: 0.8 }, doubleSided: true }],
    buffers: [{ byteLength: bin.length }],
    bufferViews: [{ buffer: 0, byteOffset: 0, byteLength: P.byteLength }, { buffer: 0, byteOffset: P.byteLength, byteLength: C.byteLength }],
    accessors: [{ bufferView: 0, componentType: 5126, count: n, type: "VEC3", min, max }, { bufferView: 1, componentType: 5126, count: n, type: "VEC3" }] };
  let j = Buffer.from(JSON.stringify(json)); j = Buffer.concat([j, Buffer.alloc((4 - j.length % 4) % 4, 0x20)]);
  const b = Buffer.concat([bin, Buffer.alloc((4 - bin.length % 4) % 4)]);
  const head = Buffer.alloc(12); head.writeUInt32LE(0x46546c67, 0); head.writeUInt32LE(2, 4); head.writeUInt32LE(12 + 8 + j.length + 8 + b.length, 8);
  const ch = (len, type) => { const h = Buffer.alloc(8); h.writeUInt32LE(len, 0); h.writeUInt32LE(type, 4); return h; };
  writeFileSync(path, Buffer.concat([head, ch(j.length, 0x4e4f534a), j, ch(b.length, 0x004e4942), b]));
}

const t0 = performance.now();
const row = {};
try {
  const src = readFileSync("program.js", "utf8").replace(/^\s*export\s+(default\s+)?/gm, "");
  const build = new Function("THREE", `${src}\n;return typeof build === "function" ? build : null;`)(THREE);
  if (!build) throw new Error("no build function");
  const root = build(THREE);
  if (!root || !root.isObject3D) throw new Error("build() did not return an Object3D");
  root.updateMatrixWorld(true);
  const pos = [], col = [], v = new THREE.Vector3();
  root.traverse(o => {
    if (!o.isMesh || !o.geometry?.attributes?.position) return;
    const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry;
    const p = g.attributes.position;
    const m = Array.isArray(o.material) ? o.material[0] : o.material;
    const c = m?.color ?? new THREE.Color(0xcccccc);
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld); pos.push(v.x, v.y, v.z); col.push(c.r, c.g, c.b); }
  });
  if (!pos.length) throw new Error("no triangles");
  writeGlb("mesh.glb", pos, col);
  Object.assign(row, { status: "OK", faces: pos.length / 9 });
} catch (e) { Object.assign(row, { status: "ERR_EXEC", error: `${e.name}: ${e.message}` }); }
row.latency_s = (performance.now() - t0) / 1000;
writeFileSync("execution.json", JSON.stringify(row));
