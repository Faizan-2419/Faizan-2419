// Draggable neural sphere: two shells of nodes, nearest-neighbour edges, travelling signal pulses, orbit rings.
function rng(seed) {
  return () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}

export function buildNeural(THREE, { nodes = 170, radius = 2.4, pulses = 46, seed = 7 } = {}) {
  const rand = rng(seed), group = new THREE.Group();
  const ramp = ['#ff4d8d', '#ffb347', '#2de2c4', '#a78bfa'].map((c) => new THREE.Color(c));
  const pts = [], ga = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < nodes; i++) {
    const y = 1 - (2 * (i + 0.5)) / nodes, r = Math.sqrt(1 - y * y), shell = i % 5 === 0 ? 0.62 : 0.9 + rand() * 0.12;
    pts.push(new THREE.Vector3(Math.cos(ga * i) * r, y, Math.sin(ga * i) * r).multiplyScalar(radius * shell));
  }
  const colorAt = (y) => { const t = ((y / radius + 1) / 2) * 3, i = Math.min(2, Math.floor(t)); return ramp[i].clone().lerp(ramp[i + 1], t - i); };

  const pPos = new Float32Array(nodes * 3), pCol = new Float32Array(nodes * 3);
  pts.forEach((p, i) => { p.toArray(pPos, i * 3); colorAt(p.y).toArray(pCol, i * 3); });
  const pg = new THREE.BufferGeometry();
  pg.setAttribute('position', new THREE.BufferAttribute(pPos, 3));
  pg.setAttribute('color', new THREE.BufferAttribute(pCol, 3));
  group.add(new THREE.Points(pg, new THREE.PointsMaterial({ size: 0.11, vertexColors: true, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false })));

  const seen = new Set(), edges = [];
  pts.forEach((p, i) => {
    pts.map((q, j) => [j, p.distanceToSquared(q)]).filter(([j]) => j !== i).sort((a, b) => a[1] - b[1]).slice(0, 3).forEach(([j]) => {
      const key = i < j ? `${i}-${j}` : `${j}-${i}`;
      if (!seen.has(key)) { seen.add(key); edges.push([i, j]); }
    });
  });
  const ePos = new Float32Array(edges.length * 6), eCol = new Float32Array(edges.length * 6);
  edges.forEach(([a, b], k) => { pts[a].toArray(ePos, k * 6); pts[b].toArray(ePos, k * 6 + 3); colorAt(pts[a].y).toArray(eCol, k * 6); colorAt(pts[b].y).toArray(eCol, k * 6 + 3); });
  const eg = new THREE.BufferGeometry();
  eg.setAttribute('position', new THREE.BufferAttribute(ePos, 3));
  eg.setAttribute('color', new THREE.BufferAttribute(eCol, 3));
  group.add(new THREE.LineSegments(eg, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.32, blending: THREE.AdditiveBlending, depthWrite: false })));

  const sig = Array.from({ length: pulses }, () => ({ e: Math.floor(rand() * edges.length), t: rand(), v: 0.25 + rand() * 0.5 }));
  const sPos = new Float32Array(pulses * 3), sg = new THREE.BufferGeometry();
  sg.setAttribute('position', new THREE.BufferAttribute(sPos, 3));
  group.add(new THREE.Points(sg, new THREE.PointsMaterial({ size: 0.2, color: '#fff4cf', transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false })));

  const rings = [[1.32, '#ffb347', 1.15], [1.52, '#2de2c4', -0.7]].map(([k, c, tilt]) => {
    const g = new THREE.BufferGeometry().setFromPoints(Array.from({ length: 160 }, (_, i) => new THREE.Vector3(Math.cos((i / 160) * 6.2832) * radius * k, 0, Math.sin((i / 160) * 6.2832) * radius * k)));
    const m = new THREE.LineLoop(g, new THREE.LineDashedMaterial({ color: c, dashSize: 0.08, gapSize: 0.14, transparent: true, opacity: 0.6 }));
    m.computeLineDistances(); m.rotation.x = tilt; group.add(m); return m;
  });
  const core = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.IcosahedronGeometry(radius * 0.32, 1)), new THREE.LineBasicMaterial({ color: '#a78bfa', transparent: true, opacity: 0.55 }));
  group.add(core);

  const a = new THREE.Vector3(), b = new THREE.Vector3();
  function update(t, dt) {
    sig.forEach((s, i) => {
      s.t += dt * s.v;
      if (s.t > 1) { s.t = 0; s.e = Math.floor(rand() * edges.length); }
      a.copy(pts[edges[s.e][0]]); b.copy(pts[edges[s.e][1]]);
      a.lerp(b, s.t).toArray(sPos, i * 3);
    });
    sg.attributes.position.needsUpdate = true;
    rings[0].rotation.y += dt * 0.35; rings[1].rotation.y -= dt * 0.22;
    core.rotation.y += dt * 0.5; core.rotation.x += dt * 0.2;
  }
  return { group, update, edges: edges.length, nodes };
}
