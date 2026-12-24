// A stand-in for After Effects, to test the .jsx scripts before a person runs them.
//
//   node tools/ae-mock.mjs
//
// For every out/<name>/<name>.jsx it checks:
//   1. the script is old-style JavaScript (ES3) with no chained "a ? b : c"
//   2. it runs to the end against a mock of the After Effects scripting objects,
//      which is strict about the known traps: stale handles after a sibling is
//      added, unknown or missing properties, wrong value sizes, bad easing values
//   3. frame by frame, the values After Effects would show match the Lottie file
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const acorn = createRequire(import.meta.url)('acorn');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = path.join(root, 'out');
const TOLERANCE = 2; // percent of each value's range

// ---------- the mock ----------
const PVT = { OneD: 'OneD', TwoD: 'TwoD', TwoD_SPATIAL: 'TwoD_SPATIAL', ThreeD: 'ThreeD',
  ThreeD_SPATIAL: 'ThreeD_SPATIAL', COLOR: 'COLOR', SHAPE: 'SHAPE' };
const KIT = { LINEAR: 'LINEAR', BEZIER: 'BEZIER', HOLD: 'HOLD' };
const DIMS = { OneD: 1, TwoD: 2, TwoD_SPATIAL: 2, ThreeD: 3, ThreeD_SPATIAL: 3, COLOR: 4 };
const EASES = { TwoD: 2, ThreeD: 3 };
const leaf = (type, value) => ({ type, value });
const JUSTIFY = { LEFT_JUSTIFY: 'LEFT_JUSTIFY', CENTER_JUSTIFY: 'CENTER_JUSTIFY', RIGHT_JUSTIFY: 'RIGHT_JUSTIFY' };
// Fonts the mock pretends are installed. Anything else is swapped for Arial, as After Effects does.
const INSTALLED = /^(Figtree|ArialMT)/;
class TextDocument {
  constructor(text) { Object.assign(this, { text, font: 'ArialMT', fontSize: 36, applyFill: true, fillColor: [1, 1, 1], applyStroke: false, tracking: 0, justification: 'LEFT_JUSTIFY' }); }
  resetCharStyle() {}
}
// What exists inside each kind of property group, as in After Effects.
const SCHEMA = {
  'ADBE Vector Group': { 'ADBE Vectors Group': 'contents' },
  'ADBE Vector Shape - Ellipse': { 'ADBE Vector Ellipse Size': leaf('TwoD', [100, 100]), 'ADBE Vector Ellipse Position': leaf('TwoD_SPATIAL', [0, 0]) },
  'ADBE Vector Shape - Rect': { 'ADBE Vector Rect Size': leaf('TwoD', [100, 100]), 'ADBE Vector Rect Position': leaf('TwoD_SPATIAL', [0, 0]), 'ADBE Vector Rect Roundness': leaf('OneD', 0) },
  'ADBE Vector Shape - Group': { 'ADBE Vector Shape': leaf('SHAPE', null) },
  'ADBE Vector Graphic - Fill': { 'ADBE Vector Fill Color': leaf('COLOR', [1, 0, 0, 1]), 'ADBE Vector Fill Opacity': leaf('OneD', 100) },
  'ADBE Vector Graphic - Stroke': { 'ADBE Vector Stroke Color': leaf('COLOR', [1, 1, 1, 1]), 'ADBE Vector Stroke Opacity': leaf('OneD', 100),
    'ADBE Vector Stroke Width': leaf('OneD', 2), 'ADBE Vector Stroke Line Cap': leaf('OneD', 1), 'ADBE Vector Stroke Line Join': leaf('OneD', 1) },
  'ADBE Vector Filter - Trim': { 'ADBE Vector Trim Start': leaf('OneD', 0), 'ADBE Vector Trim End': leaf('OneD', 100), 'ADBE Vector Trim Offset': leaf('OneD', 0) },
  'ADBE Text Properties': { 'ADBE Text Document': leaf('TEXT', null) },
  'ADBE Transform Group': { 'ADBE Anchor Point': leaf('ThreeD_SPATIAL', [0, 0, 0]), 'ADBE Position': leaf('ThreeD_SPATIAL', [0, 0, 0]),
    'ADBE Scale': leaf('ThreeD', [100, 100, 100]), 'ADBE Rotate Z': leaf('OneD', 0), 'ADBE Opacity': leaf('OneD', 100) },
};

class KeyframeEase {
  constructor(speed, influence) {
    if (typeof speed !== 'number' || !isFinite(speed)) throw new Error('KeyframeEase: speed must be a real number, got ' + speed);
    if (!(influence >= 0.1 && influence <= 100)) throw new Error('KeyframeEase: influence must be 0.1-100, got ' + influence);
    this.speed = speed; this.influence = influence;
  }
}
class Shape { constructor() { this.vertices = []; this.inTangents = []; this.outTangents = []; this.closed = true; } }

function makeNode(matchName, def) {
  const node = { matchName, name: matchName, children: [], handles: [], keys: [] };
  if (def === 'contents') node.kind = 'contents';
  else if (def && def.type) { node.kind = 'leaf'; node.type = def.type; node.value = def.value; }
  else { node.kind = 'group'; for (const [m, d] of Object.entries(SCHEMA[matchName])) node.children.push(makeNode(m, d)); }
  return node;
}
function invalidate(node) { for (const c of node.children) { c.handles.forEach((h) => { h.ok = false; }); c.handles = []; invalidate(c); } }

function handle(node) {
  const h = { ok: true };
  node.handles.push(h);
  const live = () => { if (!h.ok) throw new Error(`Object is invalid (stale handle to "${node.matchName}": a sibling was added after it was fetched)`); };
  const needLeaf = (what) => { live(); if (node.kind !== 'leaf') throw new Error(`${what}: "${node.matchName}" is a group, not a value`); };
  const check = (v0) => {
    const v = Array.isArray(v0) ? Array.from(v0) : v0; // arrays from the script lack the helpers we removed
    if (node.type === 'TEXT') {
      if (!(v instanceof TextDocument)) throw new Error('Text needs a TextDocument (get .value, change it, set it back)');
      if (typeof v.text !== 'string' || !v.text) throw new Error('TextDocument: empty text');
      if (!(v.fontSize > 0.1 && v.fontSize <= 1296)) throw new Error('TextDocument: font size must be 0.1-1296, got ' + v.fontSize);
      if (!JUSTIFY[v.justification]) throw new Error('TextDocument: bad justification');
      const colour = Array.from(v.fillColor || []);
      if (colour.length !== 3 || colour.some((x) => typeof x !== 'number' || x < 0 || x > 1)) throw new Error('TextDocument: fillColor needs 3 numbers, each 0-1');
      if (typeof v.tracking !== 'number' || !isFinite(v.tracking)) throw new Error('TextDocument: tracking must be a number');
      const copy = Object.assign(new TextDocument(v.text), v, { fillColor: colour });
      if (!INSTALLED.test(copy.font)) copy.font = 'ArialMT';
      return copy;
    }
    if (node.type === 'SHAPE') { if (!(v instanceof Shape)) throw new Error('Path needs a Shape object'); if (v.vertices.length !== v.inTangents.length || v.vertices.length !== v.outTangents.length) throw new Error('Shape: tangents and vertices differ in length'); return v; }
    const n = DIMS[node.type];
    if (n === 1) { if (typeof v !== 'number' || !isFinite(v)) throw new Error(`"${node.matchName}" needs one number, got ${JSON.stringify(v)}`); return v; }
    if (!Array.isArray(v) || v.length !== n || v.some((x) => typeof x !== 'number' || !isFinite(x))) throw new Error(`"${node.matchName}" needs ${n} numbers, got ${JSON.stringify(v)}`);
    return v.slice();
  };
  const key = (k) => { needLeaf('key'); if (!(Number.isInteger(k) && k >= 1 && k <= node.keys.length)) throw new Error(`"${node.matchName}" has no keyframe ${k}`); return node.keys[k - 1]; };
  return {
    get matchName() { live(); return node.matchName; },
    get name() { live(); return node.name; },
    set name(v) { live(); node.name = v; },
    get propertyValueType() { needLeaf('propertyValueType'); return node.type; },
    get numKeys() { needLeaf('numKeys'); return node.keys.length; },
    get value() { needLeaf('value'); return node.type === 'TEXT' ? Object.assign(new TextDocument(node.value.text), node.value) : node.value; },
    property(id) {
      live();
      if (node.kind === 'leaf') throw new Error(`"${node.matchName}" has no sub-properties`);
      const child = typeof id === 'number' ? node.children[id - 1] : node.children.find((c) => c.matchName === id);
      return child ? handle(child) : null; // After Effects also gives null for "not found"
    },
    addProperty(matchName) {
      live();
      if (node.kind !== 'contents') throw new Error(`Cannot add to "${node.matchName}"`);
      if (!SCHEMA[matchName] || matchName === 'ADBE Transform Group') throw new Error(`Cannot add "${matchName}" here`);
      invalidate(node);
      const child = makeNode(matchName);
      node.children.push(child);
      return handle(child);
    },
    valueAtTime(t) { needLeaf('valueAtTime'); const v = aeValue(node, t); return DIMS[node.type] === 1 ? v[0] : v; },
    setValue(v) { needLeaf('setValue'); if (node.keys.length) throw new Error('setValue on a property that has keyframes'); node.value = check(v); },
    setValueAtTime(t, v) {
      needLeaf('setValueAtTime');
      if (node.type === 'SHAPE') throw new Error('mock: path keyframes not supported');
      if (typeof t !== 'number' || t < 0) throw new Error('bad time ' + t);
      node.keys.push({ t, v: check(v), inType: 'LINEAR', outType: 'LINEAR', inEase: null, outEase: null });
      node.keys.sort((a, b) => a.t - b.t);
    },
    setTemporalEaseAtKey(k, inEase, outEase) {
      const kf = key(k);
      const n = EASES[node.type] || 1;
      inEase = Array.isArray(inEase) ? Array.from(inEase) : inEase;
      outEase = Array.isArray(outEase) ? Array.from(outEase) : outEase;
      for (const arr of [inEase, outEase]) {
        if (!Array.isArray(arr) || arr.length !== n || !arr.every((e) => e instanceof KeyframeEase)) throw new Error(`"${node.matchName}" needs ${n} KeyframeEase per side`);
        if (node.type.endsWith('SPATIAL') && arr[0].speed < 0) throw new Error('Speed along a path cannot be negative');
      }
      Object.assign(kf, { inEase, outEase, inType: 'BEZIER', outType: 'BEZIER' });
    },
    setInterpolationTypeAtKey(k, a, b) { const kf = key(k); if (!KIT[a] || !KIT[b]) throw new Error('bad interpolation type'); kf.inType = a; kf.outType = b; },
    setSpatialTangentsAtKey(k, a, b) { const kf = key(k); if (!node.type.endsWith('SPATIAL')) throw new Error(`"${node.matchName}" is not a path in space`); check(a); check(b); kf.tangents = [a, b]; },
    setSpatialAutoBezierAtKey(k, v) { key(k); if (!node.type.endsWith('SPATIAL')) throw new Error('not spatial'); },
    setSpatialContinuousAtKey(k, v) { key(k); if (!node.type.endsWith('SPATIAL')) throw new Error('not spatial'); },
    setRovingAtKey(k, v) { key(k); if (!node.type.endsWith('SPATIAL')) throw new Error('not spatial'); },
  };
}

class CompItem {}
function makeApp() {
  const state = { comps: [], alerts: [], undo: 0, items: [] };
  const app = {
    version: 'mock',
    beginUndoGroup() { state.undo++; }, endUndoGroup() { state.undo--; },
    project: { get numItems() { return state.items.length; }, item(i) { return state.items[i - 1]; },
      items: { addComp(name, w, h, par, duration, fps) {
      if (!(duration > 0 && fps > 0 && w > 0 && h > 0)) throw new Error('addComp: bad size, length or frame rate');
      const comp = { name, w, h, duration, fps, layers: [], bgColor: [0, 0, 0] };
      state.comps.push(comp);
      const layerApi = (layer) => ({ get name() { return layer.name; }, set name(v) { layer.name = v; },
        get inPoint() { return layer.inPoint === undefined ? 0 : layer.inPoint; },
        get outPoint() { return layer.outPoint === undefined ? duration : layer.outPoint; },
        set inPoint(v) { if (typeof v !== 'number' || v < 0 || v >= duration) throw new Error('inPoint outside the composition: ' + v); layer.inPoint = v; },
        set outPoint(v) { if (typeof v !== 'number' || v <= (layer.inPoint || 0) || v > duration + 1e-6) throw new Error('outPoint must be after inPoint and inside the composition: ' + v); layer.outPoint = v; },
        property(id) { const c = layer.children.find((x) => x.matchName === id); return c ? handle(c) : null; } });
      const item = Object.assign(new CompItem(), { name, width: w, height: h, duration, frameRate: fps,
        layer(i) { return layerApi(comp.layers[i - 1]); },
        openInViewer() {} });
      Object.defineProperty(item, 'numLayers', { get() { return comp.layers.length; } });
      Object.defineProperty(item, 'bgColor', { set(v) { if (!Array.isArray(v) || v.length !== 3) throw new Error('bgColor needs 3 numbers'); comp.bgColor = Array.from(v); } });
      item.layers = { addShape() {
        const layer = { name: 'Shape Layer', children: [makeNode('ADBE Root Vectors Group', 'contents'), makeNode('ADBE Transform Group')] };
        comp.layers.unshift(layer); // new layers go on top
        return layerApi(layer);
      }, addText(text) {
        if (typeof text !== 'string' || !text) throw new Error('addText needs the text');
        const layer = { name: text, children: [makeNode('ADBE Text Properties'), makeNode('ADBE Transform Group')] };
        layer.children[0].children[0].value = new TextDocument(text);
        comp.layers.unshift(layer);
        return layerApi(layer);
      } };
      state.items.push(item);
      return item;
    } } },
  };
  return { app, state };
}

// ---------- how After Effects and Lottie each work out a value ----------
function cubic(p0, p1, p2, p3, u) { const m = 1 - u; return m * m * m * p0 + 3 * m * m * u * p1 + 3 * m * u * u * p2 + u * u * u * p3; }
function solve(x0, x1, x2, x3, x) { let lo = 0, hi = 1; for (let i = 0; i < 60; i++) { const mid = (lo + hi) / 2; if (cubic(x0, x1, x2, x3, mid) < x) lo = mid; else hi = mid; } return (lo + hi) / 2; }

function aeValue(node, time) {
  const ks = node.keys;
  if (!ks.length) return [].concat(node.value);
  if (time <= ks[0].t) return [].concat(ks[0].v);
  if (time >= ks[ks.length - 1].t) return [].concat(ks[ks.length - 1].v);
  let i = 0; while (ks[i + 1].t <= time) i++;
  const a = ks[i], b = ks[i + 1], dt = b.t - a.t;
  const av = [].concat(a.v), bv = [].concat(b.v);
  if (a.outType === 'LINEAR' && b.inType === 'LINEAR') return av.map((x, d) => x + (bv[d] - x) * (time - a.t) / dt);
  // Bezier in (time, value): handle length = influence, handle slope = speed.
  const along = (start, end, eo, ei) => {
    const t1 = a.t + (eo.influence / 100) * dt, t2 = b.t - (ei.influence / 100) * dt;
    const v1 = start + eo.speed * (eo.influence / 100) * dt, v2 = end - ei.speed * (ei.influence / 100) * dt;
    return cubic(start, v1, v2, end, solve(a.t, t1, t2, b.t, time));
  };
  if (node.type.endsWith('SPATIAL')) {
    const dist = Math.hypot(...av.map((x, d) => bv[d] - x));
    if (dist === 0) return av;
    const s = along(0, dist, a.outEase[0], b.inEase[0]);
    return av.map((x, d) => x + (bv[d] - x) * s / dist);
  }
  if (node.type === 'COLOR') { // one easing for the whole colour; the kit only uses rest-to-rest here
    if (a.outEase[0].speed !== 0 || b.inEase[0].speed !== 0) throw new Error('colour easing with speed: units unknown, script must not do this');
    const p = along(0, 1, a.outEase[0], b.inEase[0]);
    return av.map((x, d) => x + (bv[d] - x) * p);
  }
  return av.map((x, d) => along(x, bv[d], a.outEase[Math.min(d, a.outEase.length - 1)], b.inEase[Math.min(d, b.inEase.length - 1)]));
}

function lottieValue(prop, frame) {
  if (!prop.a) return [].concat(prop.k);
  const ks = prop.k;
  if (frame <= ks[0].t) return ks[0].s.slice();
  if (frame >= ks[ks.length - 1].t) return ks[ks.length - 1].s.slice();
  let i = 0; while (ks[i + 1].t <= frame) i++;
  const a = ks[i], b = ks[i + 1];
  const u = solve(0, a.o.x[0], a.i.x[0], 1, (frame - a.t) / (b.t - a.t));
  const p = cubic(0, a.o.y[0], a.i.y[0], 1, u);
  return a.s.map((x, d) => x + (b.s[d] - x) * p);
}

// ---------- checks ----------
function lint(src) {
  const ast = acorn.parse(src, { ecmaVersion: 3 }); // throws on anything newer than ES3
  const problems = [];
  (function walk(n, inTernary) {
    if (!n || typeof n.type !== 'string') return;
    const tern = n.type === 'ConditionalExpression';
    if (tern && inTernary) problems.push('chained ternary at character ' + n.start);
    for (const k in n) { const v = n[k]; if (Array.isArray(v)) v.forEach((c) => walk(c, tern || inTernary)); else if (v && typeof v === 'object') walk(v, tern || inTernary); }
  })(ast, false);
  return problems;
}

// Minimal File / Folder, enough for the test runner. Only touches the given folder.
function makeFs(dir, scriptName) {
  class MFile {
    constructor(p) { this.fsName = p; this.name = encodeURI(path.basename(p)); }
    get parent() { const d = path.dirname(this.fsName); return { fsName: d, getFiles: (mask) => fs.readdirSync(d).filter((f) => f.endsWith(mask.replace('*', ''))).sort().map((f) => new MFile(path.join(d, f))) }; }
    open(mode) { this.mode = mode; this.buf = ''; return true; }
    read() { return fs.readFileSync(this.fsName, 'utf8'); }
    write(t) { this.buf += t; return true; }
    close() { if (this.mode === 'w') fs.writeFileSync(this.fsName, this.buf); }
  }
  return { File: MFile, $: { fileName: path.join(dir, scriptName) } };
}

function run(src, extra = {}) {
  const { app, state } = makeApp();
  const ctx = vm.createContext({ app, Shape, KeyframeEase, CompItem, PropertyValueType: PVT, KeyframeInterpolationType: KIT, ParagraphJustification: JUSTIFY,
    alert: (m) => state.alerts.push(String(m)), ...extra });
  // Take away modern helpers that ExtendScript does not have, so using one fails here too.
  vm.runInContext(`(function(){var a=['map','forEach','filter','indexOf','reduce','some','every','find','includes','fill'];
    for(var i=0;i<a.length;i++){delete Array.prototype[a[i]];} delete Array.isArray; delete Object.keys; delete Object.assign;
    delete String.prototype.trim; delete Function.prototype.bind;})(); JSON = undefined;`, ctx);
  vm.runInContext(src, ctx);
  return state;
}

function compare(state, lottie) {
  const comp = state.comps[0];
  const get = (layer, ...pathNames) => pathNames.reduce((n, m) => n && n.children.find((c) => c.matchName === m), { children: layer.children });
  let worst = { pct: 0 }; const notes = [];
  if (comp.w !== lottie.w || comp.h !== lottie.h || comp.fps !== lottie.fr || Math.abs(comp.duration * comp.fps - lottie.op) > 1e-6) notes.push('composition size, length or frame rate differs from the Lottie');
  if (comp.layers.length !== lottie.layers.length) notes.push('number of layers differs');
  lottie.layers.forEach((ll, idx) => {
    const al = comp.layers[idx];
    if (!al || al.name !== ll.nm) { notes.push(`layer ${idx + 1}: expected "${ll.nm}", got "${al && al.name}"`); return; }
    const tin = al.inPoint === undefined ? 0 : al.inPoint, tout = al.outPoint === undefined ? comp.duration : al.outPoint;
    if (Math.abs(tin * lottie.fr - ll.ip) > 0.01 || Math.abs(tout * lottie.fr - ll.op) > 0.01) notes.push(`${ll.nm}: shown at a different time than in the Lottie`);
    const isText = ll.cl === 'text';
    const textNode = get(al, 'ADBE Text Properties', 'ADBE Text Document');
    if (isText !== !!textNode) { notes.push(`${ll.nm}: text in only one of the two`); return; }
    if (isText) { // the text itself: right colour, and the font was found
      const doc = textNode.value, want = ll.shapes[0].it.find((x) => x.ty === 'fl').c.k;
      if (doc.fillColor.some((x, d) => Math.abs(x - want[d]) > 0.001)) notes.push(`${ll.nm}: text colour differs`);
      if (doc.font === 'ArialMT') notes.push(`${ll.nm}: font was not found`);
    }
    const group = isText ? null : get(al, 'ADBE Root Vectors Group').children[0];
    const item = (m) => group.children[0].children.find((c) => c.matchName === m);
    const lit = (ty) => ll.shapes[0].it.find((x) => x.ty === ty);
    const pairs = [
      ['position', get(al, 'ADBE Transform Group', 'ADBE Position'), ll.ks.p, 2, Math.max(lottie.w, lottie.h)],
      ['scale', get(al, 'ADBE Transform Group', 'ADBE Scale'), ll.ks.s, 2, 100],
      ['rotation', get(al, 'ADBE Transform Group', 'ADBE Rotate Z'), ll.ks.r, 1, 360],
      ['opacity', get(al, 'ADBE Transform Group', 'ADBE Opacity'), ll.ks.o, 1, 100],
    ];
    for (const [label, ty, m, name, range] of isText ? [] : [['fill', 'fl', 'ADBE Vector Graphic - Fill', 'ADBE Vector Fill Color', 1],
      ['stroke', 'st', 'ADBE Vector Graphic - Stroke', 'ADBE Vector Stroke Color', 1], ['trim end', 'tm', 'ADBE Vector Filter - Trim', 'ADBE Vector Trim End', 100]]) {
      const l = lit(ty), a = item(m);
      if (!!l !== !!a) { notes.push(`${ll.nm}: ${label} exists in only one of the two`); continue; }
      if (l) pairs.push([label, a.children.find((c) => c.matchName === name), ty === 'tm' ? l.e : l.c, ty === 'tm' ? 1 : 3, range]);
    }
    const st = !isText && lit('st');
    if (st && item('ADBE Vector Graphic - Stroke').children.find((c) => c.matchName === 'ADBE Vector Stroke Width').value !== st.w.k) notes.push(`${ll.nm}: stroke width differs`);
    for (const [label, node, lprop, n, range] of pairs) {
      for (let f = 0; f <= lottie.op; f += 0.5) {
        const a = aeValue(node, f / lottie.fr), l = lottieValue(lprop, f);
        for (let d = 0; d < n; d++) {
          const pct = Math.abs(a[d] - l[d]) / range * 100;
          if (pct > worst.pct) worst = { pct, where: `${ll.nm} ${label}, frame ${f}` };
        }
      }
    }
  });
  return { worst, notes };
}

// ---------- self-test: the mock must catch the traps it claims to catch ----------
function selfTest() {
  const bad = {
    'stale handle|Object is invalid': `var c=app.project.items.addComp("x",10,10,1,1,30);var l=c.layers.addShape();var r=l.property("ADBE Root Vectors Group");
      var g=r.addProperty("ADBE Vector Group");var v=g.property("ADBE Vectors Group");var e=v.addProperty("ADBE Vector Shape - Ellipse");
      v.addProperty("ADBE Vector Graphic - Fill");e.property("ADBE Vector Ellipse Size").setValue([5,5]);`,
    'property not added|null': `var c=app.project.items.addComp("x",10,10,1,1,30);var l=c.layers.addShape();
      l.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group");
      l.property("ADBE Root Vectors Group").property(1).property("ADBE Vectors Group").property("ADBE Vector Filter - Trim").property("ADBE Vector Trim End").setValue(5);`,
    'wrong number of easings|needs 3 KeyframeEase': `var c=app.project.items.addComp("x",10,10,1,1,30);var l=c.layers.addShape();var s=l.property("ADBE Transform Group").property("ADBE Scale");
      s.setValueAtTime(0,[1,1,1]);s.setTemporalEaseAtKey(1,[new KeyframeEase(0,30)],[new KeyframeEase(0,30)]);`,
    'modern helper|map is not a function': `[1,2].map(function(x){return x;});`,
    'text set without a TextDocument|needs a TextDocument': `var c=app.project.items.addComp("x",10,10,1,1,30);var l=c.layers.addText("Hi");
      l.property("ADBE Text Properties").property("ADBE Text Document").setValue("Hello");`,
  };
  for (const [key, src] of Object.entries(bad)) {
    const [name, expected] = key.split('|');
    let caught = false;
    try { run(src); } catch (e) { caught = String(e.message).indexOf(expected) >= 0; }
    if (!caught) throw new Error('mock self-test failed: did not catch "' + name + '"');
  }
  if (!lint('var a = 1 ? 2 : 3 ? 4 : 5;').length) throw new Error('lint self-test failed: chained ternary');
  let es3 = false; try { lint('let a = 1;'); } catch (e) { es3 = true; }
  if (!es3) throw new Error('lint self-test failed: ES3');
  console.log(`mock self-test: catches ${Object.keys(bad).length + 2} of ${Object.keys(bad).length + 2} planted mistakes`);
}

// Compare what real After Effects reported (ae-test-result.json) with the Lottie files.
function compareReal(file) {
  const real = JSON.parse(fs.readFileSync(file, 'utf8'));
  console.log(`After Effects version ${real.ae_version}: ${real.ran_without_error} of ${real.scripts} scripts ran without errors`);
  let bad = real.ran_without_error !== real.scripts || real.scripts === 0;
  for (const r of real.results) {
    if (r.error) { console.log(`FAIL ${r.script}: ${r.error}`); continue; }
    const lottie = JSON.parse(fs.readFileSync(path.join(out, r.script, r.script + '.json'), 'utf8'));
    const notes = []; let worst = { pct: 0 }; const fonts = [];
    const c = r.comp;
    if (c.width !== lottie.w || c.height !== lottie.h || Math.abs(c.fps - lottie.fr) > 0.001 || Math.abs(c.duration * c.fps - lottie.op) > 0.01) notes.push('size, length or frame rate differs');
    if (c.layers.length !== lottie.layers.length) notes.push(`${c.layers.length} layers, expected ${lottie.layers.length}`);
    lottie.layers.forEach((ll, i) => {
      const al = c.layers[i];
      if (!al || al.name !== ll.nm) { notes.push(`layer ${i + 1}: expected "${ll.nm}", got "${al && al.name}"`); return; }
      const lit = (ty) => ll.shapes[0].it.find((x) => x.ty === ty);
      const pairs = [['position', ll.ks.p, 2, Math.max(lottie.w, lottie.h)], ['scale', ll.ks.s, 2, 100], ['rotation', ll.ks.r, 1, 360], ['opacity', ll.ks.o, 1, 100]];
      if (al.in !== undefined && (Math.abs(al.in * lottie.fr - ll.ip) > 0.6 || Math.abs(al.out * lottie.fr - ll.op) > 0.6)) notes.push(`${ll.nm}: shown at a different time than in the Lottie (${al.in}-${al.out} s)`);
      const isText = ll.cl === 'text';
      if (isText !== !!al.text) notes.push(`${ll.nm}: text in only one of the two`);
      if (isText && al.text) fonts.push(`${ll.nm} uses ${al.text.font}`);
      if (!isText && lit('fl')) pairs.push(['fill', lit('fl').c, 3, 1]);
      if (!isText && lit('st')) pairs.push(['stroke', lit('st').c, 3, 1]);
      if (!isText && lit('tm')) pairs.push(['trim_end', lit('tm').e, 1, 100]);
      for (const [label, lprop, n, range] of pairs) {
        const got = al.props[label];
        if (!got) { notes.push(`${ll.nm}: no ${label} in After Effects`); continue; }
        got.frames.forEach((a, f) => { const l = lottieValue(lprop, f); for (let d = 0; d < n; d++) {
          const pct = Math.abs(a[d] - l[d]) / range * 100;
          if (pct > worst.pct) worst = { pct, where: `${ll.nm} ${label}, frame ${f}` };
        } });
      }
    });
    const ok = !notes.length && worst.pct <= TOLERANCE;
    if (!ok) bad = true;
    console.log(`${ok ? 'PASS' : 'FAIL'} ${r.script}: ${c.layers.length} layers, biggest difference from Lottie ${worst.pct.toFixed(4)}%${worst.where ? ' (' + worst.where + ')' : ''}${notes.length ? '; ' + notes.join('; ') : ''}`);
    for (const a of r.alerts || []) if (a.indexOf('Note:') >= 0) console.log('     ' + a.slice(a.indexOf('Note:')).replace(/\s+/g, ' '));
    if (fonts.length) console.log('     fonts: ' + [...new Set(fonts.map((x) => x.split(' uses ')[1]))].join(', '));
  }
  return !bad;
}

selfTest();
const realArg = process.argv.indexOf('--real');
if (realArg > 0) process.exit(compareReal(process.argv[realArg + 1]) ? 0 : 1);

// The test runner that goes to the After Effects computer must itself work: run it on the mock.
{
  const dir = path.join(out, 'ae-test');
  const runner = fs.readFileSync(path.join(dir, '_RUN-THIS-TEST.jsx'), 'utf8');
  const problems = lint(runner);
  if (problems.length) { console.log('FAIL test runner: ' + problems.join('; ')); process.exit(1); }
  const state = run(runner, makeFs(dir, '_RUN-THIS-TEST.jsx'));
  console.log('test runner on the mock says: ' + state.alerts.join(' | ').replace(/\s+/g, ' '));
  const okReal = compareReal(path.join(dir, 'ae-test-result.json'));
  fs.rmSync(path.join(dir, 'ae-test-result.json'));
  if (!okReal) { console.log('FAIL test runner: its result did not match'); process.exit(1); }
}
let failed = false;
for (const d of fs.readdirSync(out, { withFileTypes: true })) {
  const jsx = path.join(out, d.name, d.name + '.jsx');
  if (!d.isDirectory() || !fs.existsSync(jsx)) continue;
  const src = fs.readFileSync(jsx, 'utf8');
  const lottie = JSON.parse(fs.readFileSync(path.join(out, d.name, d.name + '.json'), 'utf8'));
  try {
    const problems = lint(src);
    if (problems.length) throw new Error(problems.join('; '));
    const state = run(src);
    const errors = state.alerts.filter((a) => a.indexOf('Error') === 0);
    if (errors.length) throw new Error(errors[0].replace(/\s+/g, ' '));
    if (state.comps.length !== 1 || state.undo !== 0) throw new Error('expected one composition and a closed undo group');
    const { worst, notes } = compare(state, lottie);
    if (notes.length) throw new Error(notes.join('; '));
    if (worst.pct > TOLERANCE) throw new Error(`motion differs from Lottie by ${worst.pct.toFixed(2)}% at ${worst.where}`);
    console.log(`PASS ${d.name}: ES3 ok, ran clean, ${state.comps[0].layers.length} layers, biggest difference from Lottie ${worst.pct.toFixed(4)}%${worst.where ? ' (' + worst.where + ')' : ''}`);
  } catch (e) {
    failed = true;
    console.log(`FAIL ${d.name}: ${e.message}`);
  }
}
process.exit(failed ? 1 : 0);
