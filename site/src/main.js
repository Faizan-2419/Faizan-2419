import '@fontsource/unbounded/700.css';
import '@fontsource/unbounded/900.css';
import '@fontsource/space-grotesk/400.css';
import '@fontsource/space-grotesk/700.css';
import '@fontsource/jetbrains-mono/500.css';
import './style.css';
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import gh from '../../data/github.json';
import allProjects from '../../data/projects.json';
import { visibleProjects, projectPanel, formatDate, languageBars, esc } from './data.js';
import { buildNeural } from './scenes/neural.js';
import { buildCity } from './scenes/city.js';
import { buildConstellation } from './scenes/constellation.js';
import { SKILLS } from './skills.js';

const $ = (s) => document.querySelector(s);
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const projects = visibleProjects(allProjects);
const ST = gh.contributions.stats;

/** One renderer per canvas, drawn only while on screen. */
function makeStage(el, { fov = 45, pos = [0, 0, 8], target = [0, 0, 0] } = {}) {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch { el.classList.add('no-webgl'); return null; }
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  el.prepend(renderer.domElement);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(fov, 1, 0.1, 200);
  camera.position.set(...pos);
  const controls = new OrbitControls(camera, renderer.domElement);
  Object.assign(controls, { enableDamping: true, dampingFactor: 0.07, enableZoom: false, enablePan: false });
  controls.target.set(...target);
  const fns = []; let visible = !('IntersectionObserver' in window), t = reduced ? 20 : 0;
  const draw = (dt = 0) => { controls.update(); fns.forEach((f) => f(t, dt)); renderer.render(scene, camera); };
  const resize = () => { const w = el.clientWidth, h = el.clientHeight; if (!w || !h) return; renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix(); fns.forEach((f) => f.onResize?.(camera)); if (reduced) draw(); };
  new ResizeObserver(resize).observe(el);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.01 }).observe(el);
  const clock = new THREE.Clock();
  if (reduced) controls.addEventListener('change', () => draw());
  else renderer.setAnimationLoop(() => { const dt = Math.min(clock.getDelta(), 0.05); if (!visible) return; t += dt; draw(dt); });
  resize();
  return { scene, camera, controls, renderer, el, onFrame: (f) => fns.push(f), draw, get t() { return t; } };
}

/* ───────── hero ───────── */
const name3d = $('#name3d');
addEventListener('pointermove', (e) => {
  if (reduced) return;
  name3d.style.setProperty('--ry', `${(e.clientX / innerWidth - 0.5) * 14}deg`);
  name3d.style.setProperty('--rx', `${-(e.clientY / innerHeight - 0.5) * 10}deg`);
});
const hero = makeStage($('#stage-hero'), { fov: 42, pos: [0, 0, 9.5] });
if (hero) {
  const neural = buildNeural(THREE, { nodes: 190, radius: 2.5 });
  hero.scene.add(neural.group);
  hero.controls.autoRotate = !reduced; hero.controls.autoRotateSpeed = 0.9;
  hero.controls.enableRotate = true;
  const place = (cam) => { neural.group.position.x = cam.aspect > 1.2 ? cam.aspect * 1.55 : 0; neural.group.position.y = cam.aspect > 1.2 ? 0 : -2.2; };
  const f = (t, dt) => neural.update(t, dt); f.onResize = place; hero.onFrame(f); place(hero.camera);
  if (reduced) hero.draw();
}
const liveItems = [[gh.user.public_repos ?? gh.repos.length, 'public repositories', '--c:#2de2c4'], [ST.total, 'contributions, last year', '--c:#ffb347'],
  [ST.active_days, 'active days', '--c:#ff4d8d'], [projects.length, 'projects', '--c:#a78bfa']];
$('#live').innerHTML = liveItems.map(([n, l, c]) => `<div style="${c}"><b data-n="${n}">0</b>${esc(l)}</div>`).join('');
document.querySelectorAll('#live b').forEach((b) => {
  const n = +b.dataset.n; if (reduced) { b.textContent = n; return; }
  const t0 = performance.now(); const tick = (now) => { const k = Math.min(1, (now - t0) / 1400); b.textContent = Math.round(n * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick);
});

/* ───────── contribution city ───────── */
const cityEl = $('#stage-city');
const city = makeStage(cityEl, { fov: 40, pos: [0, 7.5, 13], target: [0, 0.8, 0] });
if (city) {
  const c = buildCity(THREE, gh.contributions.days);
  city.scene.add(c.group); city.onFrame((t) => c.update(t));
  city.controls.maxPolarAngle = Math.PI * 0.49; city.controls.minPolarAngle = 0.25;
  city.controls.autoRotate = !reduced; city.controls.autoRotateSpeed = 0.6;
  city.controls.addEventListener('start', () => { city.controls.autoRotate = false; });
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), tip = $('#tip');
  city.renderer.domElement.addEventListener('pointermove', (e) => {
    const r = cityEl.getBoundingClientRect(); ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, city.camera);
    const hit = ray.intersectObject(c.mesh)[0], i = hit ? hit.instanceId : -1;
    c.setHover(i);
    if (i >= 0) { const l = c.layout[i]; tip.hidden = false; tip.style.left = `${e.clientX - r.left}px`; tip.style.top = `${e.clientY - r.top}px`; tip.innerHTML = `<b>${l.count} contribution${l.count === 1 ? '' : 's'}</b>${formatDate(l.date)}`; }
    else tip.hidden = true;
    if (reduced) city.draw();
  });
  city.renderer.domElement.addEventListener('pointerleave', () => { c.setHover(-1); tip.hidden = true; });
}
$('#facts').innerHTML = [[ST.total, 'contributions in the last 12 months'], [ST.active_days, 'active days'], [ST.longest_streak, 'day longest streak'],
  [ST.best_day ? ST.best_day.count : 0, ST.best_day ? `best day · ${formatDate(ST.best_day.date)}` : 'best day']]
  .map(([n, l]) => `<div class="f"><b>${n}</b><span>${esc(l)}</span></div>`).join('') + `<p class="note">Built from my public calendar, refreshed automatically. Numbers are what they are: the account is young and growing.</p>`;

/* ───────── project constellation ───────── */
function makeLabel(text) {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 96;
  const g = cv.getContext('2d'); g.font = '700 38px "Space Grotesk", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = '#0c0a24cc'; g.fillRect(0, 0, 512, 96); g.clearRect(0, 0, 512, 96);
  g.shadowColor = '#000'; g.shadowBlur = 10; g.fillStyle = '#f4efff'; g.fillText(text, 256, 48, 500);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false })); s.scale.set(2.6, 0.49, 1); return s;
}
const panel = $('#panel'), tabs = $('#tabs');
let cons = null, consStage = null, current = -1;
function select(i) {
  current = i; panel.innerHTML = projectPanel(projects[i]);
  tabs.querySelectorAll('button').forEach((b, k) => b.setAttribute('aria-selected', String(k === i)));
  if (cons) { cons.setSelected(i); focus = cons.nodes[i].userData.base.clone().normalize(); }
}
tabs.innerHTML = projects.map((p, i) => `<button role="tab" aria-selected="false" data-i="${i}">${esc(p.title)}</button>`).join('');
tabs.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) select(+b.dataset.i); });
let focus = null;
(document.fonts?.ready ?? Promise.resolve()).then(() => {
  consStage = makeStage($('#stage-cons'), { fov: 45, pos: [0, 0.4, 10.5] });
  if (consStage) {
    cons = buildConstellation(THREE, projects, makeLabel);
    consStage.scene.add(cons.group);
    consStage.controls.autoRotate = !reduced; consStage.controls.autoRotateSpeed = 0.5;
    const q = new THREE.Quaternion(), z = new THREE.Vector3(0, 0, 1);
    consStage.onFrame((t, dt) => {
      cons.update(t, dt);
      if (focus) { q.setFromUnitVectors(focus, z); cons.group.quaternion.slerp(q, 0.06); if (cons.group.quaternion.angleTo(q) < 0.01) focus = null; }
    });
    const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(); let down = null;
    const el = consStage.renderer.domElement;
    el.addEventListener('pointerdown', (e) => { down = [e.clientX, e.clientY]; consStage.controls.autoRotate = false; });
    el.addEventListener('pointerup', (e) => {
      if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 5) return;
      const r = el.getBoundingClientRect(); ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      ray.setFromCamera(ndc, consStage.camera); const hit = ray.intersectObjects(cons.pickables)[0];
      if (hit) select(hit.object.userData.index);
    });
    el.addEventListener('pointermove', (e) => {
      const r = el.getBoundingClientRect(); ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      ray.setFromCamera(ndc, consStage.camera); el.style.cursor = ray.intersectObjects(cons.pickables).length ? 'pointer' : 'grab';
    });
    if (current >= 0) cons.setSelected(current);
  }
});
select(0);

/* ───────── skills ───────── */
$('#skills').innerHTML = SKILLS.map(([t, used, learn]) => `<section><h3>${esc(t)}</h3><div class="c">${used.map((s) => `<span class="u">${esc(s)}</span>`).join('')}${learn.map((s) => `<span class="l">${esc(s)}</span>`).join('')}</div></section>`).join('');

/* ───────── repositories + languages (real data) ───────── */
const langs = languageBars(gh.languages || []), colorOf = Object.fromEntries(langs.map((l) => [l.name, l.color]));
$('#langbar').innerHTML = langs.map((l) => `<i style="width:${l.pct}%;background:${l.color}" title="${esc(l.name)} ${l.pct.toFixed(1)}%"></i>`).join('');
$('#langbar').insertAdjacentHTML('afterend', `<p class="legend">${langs.map((l) => `<span><i style="background:${l.color}"></i>${esc(l.name)} ${l.pct.toFixed(0)}%</span>`).join('')}<span>${gh.languages_basis === 'bytes' ? 'by code size' : 'by repositories'} · not a skill rating</span></p>`);
const repos = gh.repos.filter((r) => r.name !== gh.user.login);
$('#repo-lead').textContent = `${gh.repos.length} public repositories, read live from GitHub.`;
$('#repos-grid').innerHTML = repos.map((r) => `<a class="repo" href="${esc(r.url)}" target="_blank" rel="noopener"><b>${esc(r.name)}</b><p>${esc(r.description || 'No description yet.')}</p><span><i style="background:${colorOf[r.language] || '#8b8bb0'}"></i>${esc(r.language || 'Mixed')}${r.updated ? ' · updated ' + formatDate(r.updated.slice(0, 10)) : ''}</span></a>`).join('');
$('#stamp').textContent = `data refreshed ${gh.generated_at.slice(0, 10)} · calendar ${gh.contributions.from} to ${gh.contributions.to}`;
