// ランキング解説型の共通部品。使い方は rank_kengaku.html を見る（DATA を書いて build(DATA) を呼ぶだけ）。
// 図は SVG（横1080×縦470）を自分で描く。他人の絵・文は使わない。
const C = {lot:'#ecd7ab', lotS:'#b9a274', road:'#5a5f68', hl:'#f28c38', red:'#d9352b', blue:'#3d86c6', green:'#4f9a63', ink:'#22262e', yel:'#ffcb2f', hs:'#a39c8f', roof:'#8a8377', grass:'#b9d68f'};
const D = d => (d == null ? '' : ` data-d="${d}"`);
// 丸い札（文字ラベル）
function lab(x, y, t, o = {}) {
  const fs = o.fs || 32, w = o.w || (t.length * fs + 40), h = fs + 24, bg = o.bg || C.ink, fg = o.fg || '#fff';
  return `<g${D(o.d)}><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="${h / 2}" fill="${bg}" stroke="#fff" stroke-width="3"/><text x="${x}" y="${y + fs * 0.36}" text-anchor="middle" font-size="${fs}" fill="${fg}">${t}</text></g>`;
}
function txt(x, y, t, o = {}) { return `<text${D(o.d)} x="${x}" y="${y}" text-anchor="${o.a || 'middle'}" font-size="${o.fs || 32}" fill="${o.fg || C.ink}">${t}</text>`; }
function lot(x, y, w, h, fill = C.lot, o = {}) { return `<rect${D(o.d)} x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${o.s || C.lotS}" stroke-width="${o.sw || 4}"/>`; }
function house(x, y, w, h, o = {}) { return `<g${D(o.d)}><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5" fill="${o.fill || C.hs}"/><rect x="${x}" y="${y}" width="${w}" height="${h / 2}" rx="5" fill="${o.roof || C.roof}"/></g>`; }
function roadH(x, y, w, h) { return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${C.road}"/><line x1="${x + 10}" y1="${y + h / 2}" x2="${x + w - 10}" y2="${y + h / 2}" stroke="#fff" stroke-width="4" stroke-dasharray="22 18"/>`; }
function roadV(x, y, w, h) { return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${C.road}"/><line x1="${x + w / 2}" y1="${y + 10}" x2="${x + w / 2}" y2="${y + h - 10}" stroke="#fff" stroke-width="4" stroke-dasharray="22 18"/>`; }
function car(x, y, o = {}) { const w = o.w || 84, h = o.h || 44; return `<g${D(o.d)}><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="12" fill="${o.fill || C.blue}"/><rect x="${x - w / 4}" y="${y - h / 2 + 6}" width="${w / 2}" height="${h - 12}" rx="6" fill="#dbe9f6"/></g>`; }
function sun(x, y, o = {}) { let r = ''; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; r += `<line x1="${x + Math.cos(a) * 40}" y1="${y + Math.sin(a) * 40}" x2="${x + Math.cos(a) * 56}" y2="${y + Math.sin(a) * 56}" stroke="#f5b400" stroke-width="7" stroke-linecap="round"/>`; } return `<g${D(o.d)}>${r}<circle cx="${x}" cy="${y}" r="30" fill="#ffc21a"/></g>`; }
function arrow(x1, y1, x2, y2, o = {}) { const a = Math.atan2(y2 - y1, x2 - x1), c = o.c || C.red, s = 20; return `<g${D(o.d)}><line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="8" stroke-linecap="round" ${o.dash ? 'stroke-dasharray="14 12"' : ''}/><polygon points="${x2},${y2} ${x2 - s * Math.cos(a - 0.5)},${y2 - s * Math.sin(a - 0.5)} ${x2 - s * Math.cos(a + 0.5)},${y2 - s * Math.sin(a + 0.5)}" fill="${c}"/></g>`; }
function north(x, y) { return `<g><circle cx="${x}" cy="${y}" r="34" fill="#fff" stroke="${C.ink}" stroke-width="4"/><polygon points="${x},${y - 24} ${x + 12},${y + 12} ${x},${y + 4} ${x - 12},${y + 12}" fill="${C.red}"/><text x="${x}" y="${y - 44}" text-anchor="middle" font-size="26" fill="${C.ink}">北</text></g>`; }
// 分譲地を上から見た図。hl={区画の名前:色}（t1〜t5＝上の列、b1〜b5＝下の列、e＝奥）
const LOTS = {}; for (let i = 0; i < 5; i++) { LOTS['t' + (i + 1)] = [150 + i * 146, 45, 140, 155]; LOTS['b' + (i + 1)] = [150 + i * 146, 270, 140, 155]; } LOTS.e = [885, 130, 150, 215];
const lc = id => [LOTS[id][0] + LOTS[id][2] / 2, LOTS[id][1] + LOTS[id][3] / 2];
function plan(o = {}) {
  let s = roadV(60, 0, 70, 470) + roadH(130, 205, 750, 60);
  for (const k in LOTS) { const [x, y, w, h] = LOTS[k]; s += lot(x, y, w, h, (o.hl || {})[k] || C.lot); if (o.houses && o.houses.includes(k)) s += house(x + 28, y + 30, w - 56, h - 60); }
  return s + north(1010, 70) + (o.extra || '');
}
// 道路の向きの図（side＝道路がある方角 S/E/W/N）。左半分に描く
function ori(side) {
  const X = 150, Y = 95, W = 290, H = 290; let s = '';
  const rd = {S: roadH(60, Y + H + 6, 400, 62), N: roadH(60, Y - 68, 400, 62), E: roadV(X + W + 6, 20, 62, 440), W: roadV(X - 68, 20, 62, 440)}[side];
  s += rd + lot(X, Y, W, H);
  s += `<rect x="${X + 14}" y="${Y + H - 96}" width="${W - 28}" height="82" rx="8" fill="${C.grass}"/>` + txt(X + W / 2, Y + H - 44, '庭', {fs: 30, fg: '#3f6b2c'});
  s += house(X + 40, Y + 22, W - 80, 150) + txt(X + W / 2, Y + 122, '家', {fs: 34, fg: '#fff'});
  const lp = {S: [X + W / 2, Y + H + 37], N: [X + W / 2, Y - 37], E: [X + W + 37, 240], W: [X - 37, 240]}[side];
  s += (side === 'S' || side === 'N') ? `<rect x="${lp[0] - 44}" y="${lp[1] - 22}" width="88" height="44" fill="${C.road}"/>` + txt(lp[0], lp[1] + 11, '道路', {fs: 28, fg: '#fff'}) : `<text x="${lp[0]}" y="80" text-anchor="middle" font-size="28" fill="#fff">道</text><text x="${lp[0]}" y="112" text-anchor="middle" font-size="28" fill="#fff">路</text>`;
  return s + north(520, 60);
}
// ○△の箇条書き（右半分）
function pts(arr, x = 590, y = 120, gap = 104) {
  return arr.map((p, i) => { const ok = p[0] === 'o', yy = y + i * gap, c = ok ? C.green : C.hl;
    return `<g data-d="${0.5 + i * 0.55}"><rect x="${x}" y="${yy - 40}" width="466" height="80" rx="12" fill="#fff" stroke="${c}" stroke-width="5"/>${ok ? `<circle cx="${x + 40}" cy="${yy}" r="17" fill="none" stroke="${c}" stroke-width="7"/>` : `<polygon points="${x + 40},${yy - 19} ${x + 60},${yy + 16} ${x + 20},${yy + 16}" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="round"/>`}<text x="${x + 74}" y="${yy + 11}" font-size="${p[1].length > 12 ? 28 : 31}" fill="${C.ink}">${p[1]}</text></g>`; }).join('');
}
let SC = [], DATA_ = null;
function build(DT) {
  DATA_ = DT; $('tg').textContent = DT.tag; $('ln').textContent = DT.line; $('bg').textContent = DT.big;
  $('chips').innerHTML = DT.chips.map(c => `<i>${c}</i>`).join('');
  let a = 0;
  DT.scenes.forEach((s, i) => {
    if (window.DUR && window.DUR[i]) s.d = window.DUR[i];   // ナレーションの長さに合わせた秒数（rank_◯◯.dur.js）
    const el = document.createElement('section'); if (s.dark) el.className = 'dk';
    let h = '';
    if (s.chip) h += `<div class="hd" data-d="0"><b>${s.chip}</b><span>${s.name}</span></div>`;
    if (s.sub) h += `<div class="sub">${s.sub}</div>`;
    if (s.big) h += `<div class="big" style="top:${s.bigY ?? 96}px" data-d="0">${s.big}</div>`;
    if (s.svg) h += `<svg class="dg" viewBox="0 0 1080 470" style="top:${s.svgY ?? 96}px">${s.svg}</svg>`;
    if (s.list) h += `<div class="list" style="top:${s.listY ?? 100}px">${s.list.map((r, k) => `<div data-d="${0.15 + k * 0.28}"${r[2] ? ' class="top"' : ''}><b${s.bw ? ` style="flex-basis:${s.bw}px"` : ''}>${r[0]}</b><span>${r[1]}</span></div>`).join('')}</div>`;
    if (s.cap) h += `<div class="cap" data-d="${s.capT ?? 1.2}"><span>${s.cap}</span></div>`;
    if (s.note) h += `<div class="note">${s.note}</div>`;
    el.innerHTML = h; $('panel').appendChild(el);
    SC.push({el, a, b: a + s.d, s, ds: [...el.querySelectorAll('[data-d]')]}); a += s.d;
  });
  window.TOTAL = a; render(0);
}
function render(t) {
  const DT = DATA_; let cur = SC[SC.length - 1];
  SC.forEach(sc => { const on = t >= sc.a && t < sc.b; sc.el.style.display = on ? 'block' : 'none'; if (on) cur = sc; });
  if (t >= window.TOTAL) cur.el.style.display = 'block';
  const u = t - cur.a;
  cur.el.style.opacity = cur.a === 0 ? 1 : prog(u, 0, 0.2);
  const sv = cur.el.querySelector('svg.dg'); if (sv) sv.style.transform = `scale(${1 + 0.035 * prog(u, 0, cur.s.d)})`;
  cur.ds.forEach(e => { const d = +e.dataset.d; const first = cur.a === 0 && d === 0;
    const p = first ? 1 : eOutBack(prog(u, d, d + 0.35)); e.style.opacity = first ? 1 : prog(u, d, d + 0.12); e.style.transform = `scale(${0.7 + 0.3 * p})`; });
  const ch = $('chips').children; const k = cur.s.k ?? -1, done = cur.s.done ?? -1;
  for (let i = 0; i < ch.length; i++) ch[i].className = i === k ? 'now' : (i <= done ? 'on' : '');
  $('bottom').innerHTML = cur.s.cta ? DT.cta : DT.bottom;
  $('bottom').style.opacity = cur.s.cta ? prog(u, 0.2, 0.5) : 1;
}
// 横から見た図：高さの差と、土を支える壁
function sideview(l1, l2) {
  return `<polygon points="60,250 520,250 520,400 1020,400 1020,462 60,462" fill="#c9b28a"/><rect x="505" y="250" width="22" height="150" fill="#8b8f96"/>
  <rect x="200" y="160" width="200" height="90" fill="${C.hs}"/><polygon points="185,160 300,95 415,160" fill="${C.roof}"/>
  <rect x="700" y="310" width="200" height="90" fill="${C.hs}"/><polygon points="685,310 800,245 915,310" fill="${C.roof}"/>
  ${arrow(600, 330, 600, 262, {d: 0.4})}${arrow(600, 330, 600, 394, {d: 0.4})}${lab(640, 200, l1, {bg: C.red, d: 0.5})}
  ${arrow(410, 340, 498, 340, {c: C.ink, d: 1.0})}${lab(270, 340, l2, {fs: 28, d: 1.0})}`;
}
// せまい道の図。kind='cars'＝車2台／'truck'＝工事の車
function narrow(kind, l1) {
  let s = lot(100, 30, 880, 130) + lot(100, 280, 880, 150) + house(180, 50, 180, 90) + house(700, 50, 180, 90) + house(430, 310, 220, 90) + roadH(100, 164, 880, 112);
  s += kind === 'cars' ? car(410, 220, {d: 0.2}) + car(670, 220, {fill: C.hl, d: 0.4}) : car(540, 220, {w: 190, h: 70, fill: '#e0a83a', d: 0.3}) + txt(540, 232, '工事の車', {fs: 26, fg: C.ink, d: 0.3});
  return s + lab(540, 110, l1, {bg: C.red, d: 0.8});
}
