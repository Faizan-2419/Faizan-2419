// Contribution city: one instanced tower per real calendar day.
import { cityLayout, HEAT } from '../data.js';

export function buildCity(THREE, days) {
  const layout = cityLayout(days), group = new THREE.Group();
  const geo = new THREE.BoxGeometry(0.46, 1, 0.46); geo.translate(0, 0.5, 0);
  const mesh = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ roughness: 0.38, metalness: 0.3 }), layout.length);
  mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  const base = layout.map((l) => new THREE.Color(HEAT[l.level]));
  base.forEach((c, i) => mesh.setColorAt(i, c));
  const dummy = new THREE.Object3D();
  const place = (i, k, wob = 1) => { const l = layout[i]; dummy.position.set(l.x, 0, l.z); dummy.scale.set(1, Math.max(0.001, l.h * k * wob), 1); dummy.updateMatrix(); mesh.setMatrixAt(i, dummy.matrix); };
  const ease = (x) => { const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  layout.forEach((_, i) => place(i, 0));
  group.add(mesh);

  const w = (Math.max(...days.map((d) => d.week)) + 2) * 0.56;
  const slab = new THREE.Mesh(new THREE.BoxGeometry(w, 0.12, 7 * 0.56 + 0.8), new THREE.MeshStandardMaterial({ color: '#15113a', roughness: 0.7, metalness: 0.2 }));
  slab.position.y = -0.07; group.add(slab);
  const grid = new THREE.GridHelper(w, Math.round(w / 0.56), '#3a2f7a', '#241d5a'); grid.position.y = -0.005; grid.scale.z = (7 * 0.56 + 0.8) / w; group.add(grid);
  group.add(new THREE.AmbientLight('#8f86d8', 0.9));
  const sun = new THREE.DirectionalLight('#fff1d6', 1.5); sun.position.set(5, 9, 6); group.add(sun);
  const p1 = new THREE.PointLight('#ff4d8d', 40, 24); p1.position.set(-8, 4, 3); group.add(p1);
  const p2 = new THREE.PointLight('#2de2c4', 36, 24); p2.position.set(8, 3, -4); group.add(p2);

  let hover = -1;
  const lastDelay = Math.max(...layout.map((l) => 0.25 + l.week * 0.035));
  function update(t) {
    const done = t > lastDelay + 1.6;
    layout.forEach((l, i) => {
      if (l.count === 0) { if (t < 0.05 || done === false) place(i, 1); return; }
      const k = ease(Math.min(1, Math.max(0, (t - (0.25 + l.week * 0.035)) / 1.1)));
      place(i, k, done ? 1 + 0.035 * Math.sin(t * 1.5 + l.week * 0.4) : 1);
    });
    mesh.instanceMatrix.needsUpdate = true;
  }
  function setHover(i) {
    if (i === hover) return;
    if (hover >= 0) mesh.setColorAt(hover, base[hover]);
    hover = i;
    if (i >= 0) mesh.setColorAt(i, base[i].clone().lerp(new THREE.Color('#ffffff'), 0.55));
    mesh.instanceColor.needsUpdate = true;
  }
  return { group, mesh, layout, update, setHover };
}
