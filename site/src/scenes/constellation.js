// Project constellation: each project is a node; lines connect projects that share technology.
import { fibPoints, sharedLinks } from '../data.js';

export function buildConstellation(THREE, projects, makeLabel) {
  const group = new THREE.Group(), nodes = [], pickables = [];
  fibPoints(projects.length, 3.3).forEach((pos, i) => {
    const p = projects[i], c1 = new THREE.Color(p.accent[0]), c2 = new THREE.Color(p.accent[1]);
    const node = new THREE.Group();
    const solid = new THREE.Mesh(new THREE.IcosahedronGeometry(0.46, 1), new THREE.MeshStandardMaterial({ color: c1, emissive: c1, emissiveIntensity: 0.45, roughness: 0.3, metalness: 0.25, flatShading: true }));
    const wire = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.IcosahedronGeometry(0.7, 1)), new THREE.LineBasicMaterial({ color: c2, transparent: true, opacity: 0.55 }));
    const label = makeLabel(p.title); label.position.set(0, -1.05, 0);
    solid.userData.index = i; node.add(solid, wire, label); node.position.set(pos.x, pos.y, pos.z);
    node.userData = { base: node.position.clone(), solid, wire, scale: 1, phase: i * 1.7 };
    group.add(node); nodes.push(node); pickables.push(solid);
  });
  const links = sharedLinks(projects);
  const lp = new Float32Array(links.length * 6), lg = new THREE.BufferGeometry();
  lg.setAttribute('position', new THREE.BufferAttribute(lp, 3));
  group.add(new THREE.LineSegments(lg, new THREE.LineBasicMaterial({ color: '#a78bfa', transparent: true, opacity: 0.28, blending: THREE.AdditiveBlending, depthWrite: false })));
  group.add(new THREE.AmbientLight('#9a90e0', 1.0));
  const key = new THREE.PointLight('#ffffff', 60, 30); key.position.set(4, 6, 8); group.add(key);
  const rim = new THREE.PointLight('#ff4d8d', 40, 30); rim.position.set(-7, -3, -4); group.add(rim);

  let selected = -1;
  function update(t) {
    nodes.forEach((n, i) => {
      const u = n.userData;
      n.position.copy(u.base).y += Math.sin(t * 0.9 + u.phase) * 0.12;
      u.solid.rotation.y = t * 0.5 + u.phase; u.wire.rotation.y = -t * 0.3; u.wire.rotation.x = t * 0.2;
      u.scale += ((i === selected ? 1.45 : 1) - u.scale) * 0.12; n.scale.setScalar(u.scale);
      u.solid.material.emissiveIntensity = i === selected ? 1.0 : 0.45;
    });
    links.forEach((l, k) => { nodes[l.a].position.toArray(lp, k * 6); nodes[l.b].position.toArray(lp, k * 6 + 3); });
    lg.attributes.position.needsUpdate = true;
  }
  return { group, nodes, pickables, links, update, setSelected: (i) => { selected = i; } };
}
