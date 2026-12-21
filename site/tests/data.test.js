import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import * as THREE from 'three';
import { cityLayout, sharedLinks, fibPoints, projectPanel, visibleProjects, esc, formatDate } from '../src/data.js';
import { buildCity } from '../src/scenes/city.js';
import { buildNeural } from '../src/scenes/neural.js';
import { buildConstellation } from '../src/scenes/constellation.js';

const gh = JSON.parse(readFileSync(new URL('../../data/github.json', import.meta.url)));
const projects = visibleProjects(JSON.parse(readFileSync(new URL('../../data/projects.json', import.meta.url))));

test('city layout covers every real day and scales heights by count', () => {
  const L = cityLayout(gh.contributions.days);
  assert.equal(L.length, gh.contributions.days.length);
  const best = L.reduce((a, b) => (b.count > a.count ? b : a));
  assert.equal(best.count, gh.contributions.stats.best_day.count);
  assert.ok(L.filter((d) => d.count === 0).every((d) => d.h < 0.1));
  assert.ok(best.h > 3);
});

test('hidden projects stay hidden, visible ones have required fields', () => {
  assert.ok(!projects.some((p) => p.id === 'nexaops'));
  for (const p of projects) for (const k of ['title', 'summary', 'metric', 'stack', 'pipeline', 'accent']) assert.ok(p[k], `${p.id} missing ${k}`);
});

test('shared technology links are symmetric-free and reference valid indices', () => {
  const links = sharedLinks(projects);
  assert.ok(links.length > 0);
  for (const l of links) assert.ok(l.a < l.b && l.b < projects.length && l.shared.length);
});

test('fibPoints returns n distinct points on the requested radius', () => {
  const p = fibPoints(6, 3);
  assert.equal(p.length, 6);
  assert.equal(new Set(p.map((q) => `${q.x.toFixed(3)},${q.y.toFixed(3)},${q.z.toFixed(3)}`)).size, 6);
});

test('panel html escapes content and renders links', () => {
  const html = projectPanel({ ...projects[1], title: '<b>x</b>' });
  assert.ok(!html.includes('<b>x</b>') && html.includes('&lt;b&gt;'));
  assert.ok(html.includes('Live demo'));
  assert.equal(esc('a&b'), 'a&amp;b');
  assert.equal(formatDate('2026-04-05'), 'Apr 5, 2026');
});

test('three scenes build without a renderer', () => {
  const city = buildCity(THREE, gh.contributions.days);
  assert.equal(city.mesh.count, gh.contributions.days.length);
  const neural = buildNeural(THREE, { nodes: 90 });
  assert.ok(neural.group.children.length >= 3);
  neural.update(0.5, 0.016);
  const cons = buildConstellation(THREE, projects, () => new THREE.Object3D());
  assert.equal(cons.nodes.length, projects.length);
  cons.update(1, 0.016);
});
