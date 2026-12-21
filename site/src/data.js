// Pure helpers: no DOM, no WebGL, so they can be unit-tested in Node.
export const HEAT = ['#1a1546', '#4c3fb8', '#8b5cf6', '#ff4d8d', '#ffb347'];
export const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export function formatDate(iso) {
  const [y, m, d] = iso.split('-').map(Number);
  return `${MONTHS[m - 1]} ${d}, ${y}`;
}

export function visibleProjects(list) {
  return list.filter((p) => p.visible !== false);
}

/** One tower per calendar day. Zero days become flat tiles so the grid stays readable. */
export function cityLayout(days, pitch = 0.56) {
  const max = Math.max(1, ...days.map((d) => d.count));
  const weeks = Math.max(...days.map((d) => d.week)) + 1;
  return days.map((d) => ({
    date: d.date, count: d.count, level: d.level, week: d.week, weekday: d.weekday,
    x: (d.week - (weeks - 1) / 2) * pitch, z: (d.weekday - 3) * pitch,
    h: d.count > 0 ? 0.2 + 3.4 * Math.pow(d.count / max, 0.6) : 0.05,
  }));
}

/** Link projects that share at least one technology (case-insensitive). */
export function sharedLinks(projects) {
  const out = [];
  for (let i = 0; i < projects.length; i++) {
    for (let j = i + 1; j < projects.length; j++) {
      const a = new Set(projects[i].stack.map((s) => s.toLowerCase()));
      const shared = projects[j].stack.filter((s) => a.has(s.toLowerCase()));
      if (shared.length) out.push({ a: i, b: j, shared });
    }
  }
  return out;
}

export function fibPoints(n, radius) {
  const ga = Math.PI * (3 - Math.sqrt(5));
  return Array.from({ length: n }, (_, i) => {
    const y = 1 - (2 * (i + 0.5)) / n, r = Math.sqrt(1 - y * y);
    return { x: Math.cos(ga * i) * r * radius, y: y * radius * 0.78, z: Math.sin(ga * i) * r * radius };
  });
}

export function projectPanel(p) {
  const links = [['code', 'Source code'], ['live', 'Live demo'], ['model', 'Model']]
    .filter(([k]) => p.links && p.links[k])
    .map(([k, t]) => `<a class="btn ${k === 'live' ? 'btn-hot' : ''}" href="${esc(p.links[k])}" target="_blank" rel="noopener">${t}</a>`)
    .join('');
  const steps = p.pipeline.map((s, i) => `<li style="--i:${i}"><span>${esc(s)}</span></li>`).join('');
  return `
    <p class="eyebrow">${esc(p.category)} · ${esc(p.status)}</p>
    <h3>${esc(p.title)}</h3>
    <p class="lead">${esc(p.summary)}</p>
    <div class="metric"><b>${esc(p.metric.value)}</b><span>${esc(p.metric.label)}</span></div>
    <ol class="pipe">${steps}</ol>
    <div class="chips">${p.stack.map((s) => `<span>${esc(s)}</span>`).join('')}</div>
    <p class="note">${esc(p.note)}</p>
    <div class="actions">${links || '<span class="muted">No public links yet</span>'}</div>`;
}

export function languageBars(langs) {
  const total = langs.reduce((s, l) => s + l.value, 0) || 1;
  return langs.map((l) => ({ ...l, pct: (100 * l.value) / total }));
}
