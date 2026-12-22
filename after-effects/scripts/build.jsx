// Builds "sales training vid_v2.aep" from the Figma export (build/data.jsx + build/assets).
// Run: AfterFX.exe -r "D:\AEC-Video\AfterFX\scripts\build.jsx"
(function () {
var ROOT = "D:/AEC-Video/AfterFX/";
var LOG = new File(ROOT + "build/build_log.txt");
LOG.open("w");
function log(s) { LOG.writeln(s); }
try {
$.evalFile(new File(ROOT + "build/data.jsx"));

// ---- settings ----
var FPS = 30, W = 1920, H = 1080;
var XFADE = 0.5;          // cross-fade between frames (s)
var IN_DUR = 0.6;         // unit entrance length (s)
var IN_START = 0.25;      // first unit starts this long into the frame
var STAGGER = 0.12;       // gap between unit entrances
var RISE = 36;            // px the units rise while fading in
var MIN_RATE = 0.6;       // slowest clip playback speed
var PUSH = 1.04;          // slow push-in on full-screen clips
var LOOP_RATE = 0.85;     // playback speed inside looping clips
var LOOP_XF = 0.8;        // cross-dissolve at each loop point (s)
var HL_LIFT = 8;          // card highlight: px lift
var HL_SCALE = 102;       // card highlight: scale %
var HL_GLOW = 30;         // card highlight: glow opacity %
var HL_T = 0.45;          // card highlight: ease time (s)
var OUTRO_XF = 0.5;       // main video fades to white over this (s)
var WHITE_HOLD = 0.15;    // pure white before the outro (s)
var OUTRO_IN = 0.5;       // outro fades up from white (s)

// ---- project ----
var p = app.project;
if (p && p.file && p.file.name !== "probe.aep" && p.file.name !== "sales%20training%20vid_v2.aep" && p.file.name !== "sales training vid_v2.aep" && p.dirty) { log("ABORT: open project has unsaved changes: " + p.file.fsName); LOG.close(); return; }
if (p) p.close(CloseOptions.DO_NOT_SAVE_CHANGES);
app.newProject();
p = app.project;
app.beginSuppressDialogs();
p.bitsPerChannel = 8;

function folder(name, parent) { var f = p.items.addFolder(name); if (parent) f.parentFolder = parent; return f; }
var fMain = folder("01 Main comps"), fFrames = folder("02 Frame comps"), fClips = folder("03 Clips"),
    fGfx = folder("04 Graphics"), fAudio = folder("05 Voiceover");

var cache = {};
function imp(path, fold) {
    if (cache[path]) return cache[path];
    var f = new File(path);
    if (!f.exists) throw new Error("missing file: " + path);
    var it = p.importFile(new ImportOptions(f));
    it.parentFolder = fold;
    cache[path] = it;
    return it;
}

// ---- easing helpers ----
function easeKeys(prop, outInfl, inInfl) {
    var n = prop.numKeys, dims = 1;
    if (prop.propertyValueType === PropertyValueType.TwoD) dims = 2;
    if (prop.propertyValueType === PropertyValueType.ThreeD) dims = 3;
    if (prop.isSpatial) dims = 1;
    for (var k = 1; k <= n; k++) {
        var ei = [], eo = [];
        for (var d = 0; d < dims; d++) { ei.push(new KeyframeEase(0, inInfl)); eo.push(new KeyframeEase(0, outInfl)); }
        prop.setTemporalEaseAtKey(k, ei, eo);
    }
}
function enter(layers, t0, posLayer) {
    // fade + rise; posLayer (optional) carries the movement for the group
    for (var i = 0; i < layers.length; i++) {
        var op = layers[i].property("ADBE Transform Group").property("ADBE Opacity");
        op.setValueAtTime(t0, 0); op.setValueAtTime(t0 + IN_DUR * 0.8, 100);
        easeKeys(op, 30, 80);
    }
    var mv = posLayer ? [posLayer] : layers;
    for (var j = 0; j < mv.length; j++) {
        var pos = mv[j].property("ADBE Transform Group").property("ADBE Position");
        var v = pos.value;
        pos.setValueAtTime(t0, [v[0], v[1] + RISE]); pos.setValueAtTime(t0 + IN_DUR, [v[0], v[1]]);
        easeKeys(pos, 25, 85);
    }
}

// ---- rounded-rect mask (in layer space) ----
function rrShape(x0, y0, x1, y1, r) {
    var k = 0.5523 * r, s = new Shape();
    s.vertices = [[x0 + r, y0], [x1 - r, y0], [x1, y0 + r], [x1, y1 - r], [x1 - r, y1], [x0 + r, y1], [x0, y1 - r], [x0, y0 + r]];
    s.inTangents = [[-k, 0], [0, 0], [0, -k], [0, 0], [k, 0], [0, 0], [0, k], [0, 0]];
    s.outTangents = [[0, 0], [k, 0], [0, 0], [0, k], [0, 0], [-k, 0], [0, 0], [0, -k]];
    s.closed = true;
    return s;
}
function hex(c) { return [parseInt(c.substr(1, 2), 16) / 255, parseInt(c.substr(3, 2), 16) / 255, parseInt(c.substr(5, 2), 16) / 255]; }
function rectLayer(comp, v, name, opts) {
    var sl = comp.layers.addShape(); sl.name = name;
    var g = sl.property("ADBE Root Vectors Group");
    var inset = opts.stroke ? v.sw / 2 : 0;
    var rc = g.addProperty("ADBE Vector Shape - Rect");
    rc.property("ADBE Vector Rect Size").setValue([v.w - inset * 2, v.h - inset * 2]);
    rc.property("ADBE Vector Rect Roundness").setValue(Math.max(0, v.r - inset));
    if (opts.stroke) {
        var st = g.addProperty("ADBE Vector Graphic - Stroke");
        st.property("ADBE Vector Stroke Color").setValue(hex(v.sc));
        st.property("ADBE Vector Stroke Width").setValue(v.sw);
    } else {
        var fl = g.addProperty("ADBE Vector Graphic - Fill");
        fl.property("ADBE Vector Fill Color").setValue([0, 0, 0]);
        var ds = sl.property("ADBE Effect Parade").addProperty("ADBE Drop Shadow");
        ds.property("ADBE Drop Shadow-0002").setValue(45 * 2.55);  // opacity
        ds.property("ADBE Drop Shadow-0003").setValue(180);        // direction
        ds.property("ADBE Drop Shadow-0004").setValue(14);         // distance
        ds.property("ADBE Drop Shadow-0005").setValue(40);         // softness
    }
    sl.property("ADBE Transform Group").property("ADBE Position").setValue([v.x + v.w / 2, v.y + v.h / 2]);
    return sl;
}

// ---- looping clip: a precomp that replays the window with soft cross-dissolves ----
var fLoops = null;
function loopComp(v, D) {
    var src = imp(v.file, fClips);
    if (!fLoops) fLoops = folder("Clip loops", fClips);
    var c = p.items.addComp("loop · " + v.key, src.width, src.height, 1, D, FPS);
    c.parentFolder = fLoops;
    var win = v.out - v["in"], seg = win / LOOP_RATE, k = 0;
    for (var st = 0; st < D; st += seg - LOOP_XF, k++) {
        var L = c.layers.add(src);
        if (L.hasAudio) L.audioEnabled = false;
        L.startTime = st;
        L.timeRemapEnabled = true;
        var trm = L.property("ADBE Time Remapping");
        trm.setValueAtKey(1, v["in"]);
        trm.setValueAtTime(st + seg, v.out);
        for (var kk = trm.numKeys; kk >= 1; kk--) if (trm.keyTime(kk) > st + seg + 0.001) trm.removeKey(kk);
        L.inPoint = st; L.outPoint = Math.min(D, st + seg);
        if (k > 0) {
            var op = L.property("ADBE Transform Group").property("ADBE Opacity");
            op.setValueAtTime(st, 0); op.setValueAtTime(st + LOOP_XF, 100); easeKeys(op, 50, 50);
        }
    }
    return c;
}

// ---- clip layer ----
function clipLayer(comp, v, D) {
    var item = v.loop ? loopComp(v, D) : imp(v.file, fClips);
    var L = comp.layers.add(item);
    L.name = v.key;
    if (L.hasAudio) L.audioEnabled = false;
    // v.crop = [x, y, w, h]: use only this part of the clip (cuts off black borders in the recording)
    var cx = v.crop ? v.crop[0] : 0, cy = v.crop ? v.crop[1] : 0;
    var sw = v.crop ? v.crop[2] : item.width, sh = v.crop ? v.crop[3] : item.height;
    var s = Math.max(v.w / sw, v.h / sh) * 100;
    var tr = L.property("ADBE Transform Group");
    tr.property("ADBE Anchor Point").setValue([cx + sw / 2, cy + sh / 2]);
    tr.property("ADBE Position").setValue([v.x + v.w / 2, v.y + v.h / 2]);
    var full = v.w >= 1900;
    if (full) {
        var sc = tr.property("ADBE Scale");
        sc.setValueAtTime(0, [s, s]); sc.setValueAtTime(D, [s * PUSH, s * PUSH]);
        easeKeys(sc, 33, 33);
    } else {
        tr.property("ADBE Scale").setValue([s, s]);
        var f = s / 100, vw = v.w / f, vh = v.h / f, x0 = cx + (sw - vw) / 2, y0 = cy + (sh - vh) / 2;
        var m = L.property("ADBE Mask Parade").addProperty("ADBE Mask Atom");
        m.property("ADBE Mask Shape").setValue(rrShape(x0, y0, x0 + vw, y0 + vh, v.r / f));
    }
    if (v.loop) { L.outPoint = D; return L; }
    // time remap: play the picked window, never slower than MIN_RATE
    L.timeRemapEnabled = true;
    var trm = L.property("ADBE Time Remapping");
    var win = v.out - v.in, rate = Math.max(MIN_RATE, Math.min(1, win / D));
    var playT = Math.min(D, win / rate);
    var endSrc = Math.min(item.duration - 1 / FPS, v.in + playT * rate);
    trm.setValueAtKey(1, v["in"]);
    trm.setValueAtTime(playT, endSrc);
    for (var kk = trm.numKeys; kk >= 1; kk--) if (trm.keyTime(kk) > playT + 0.001) trm.removeKey(kk);
    L.outPoint = D;
    return L;
}
function imgLayer(comp, e) {
    var it = imp(e.file, e._fold);
    var L = comp.layers.add(it);
    L.name = e.n;
    L.property("ADBE Transform Group").property("ADBE Position").setValue([e.p[5] + e.p[3] / 2, e.p[6] + e.p[4] / 2]);
    return L;
}

// ---- card highlight: lift + slight scale + soft glow while the VO talks about it ----
function highlight(cards, cues, frameT, D, readyT, greys) {
    var prev = -1, times = [];
    for (var i = 0; i < cards.length && i < cues.length; i++) {
        var c = Math.max(cues[i] - frameT, readyT[i] + 0.15, prev + HL_T + 0.15);
        times.push(c); prev = c;
    }
    for (var j = 0; j < times.length; j++) {
        var L = cards[j], up = times[j], down = (j + 1 < times.length) ? times[j + 1] : null;
        if (up + HL_T > D - 0.1) continue;
        var tr = L.property("ADBE Transform Group");
        var pos = tr.property("ADBE Position"), sc = tr.property("ADBE Scale");
        var p0 = pos.valueAtTime(up, false);
        var g = L.property("ADBE Effect Parade").addProperty("ADBE Drop Shadow");
        var grey = greys && greys[j];
        var gMax = grey ? 22 : HL_GLOW;
        if (grey) {   // grey tiles: neutral lift shadow only, no purple
            g.name = "highlight shadow (grey)";
            g.property("ADBE Drop Shadow-0001").setValue([0.10, 0.12, 0.16]);
            g.property("ADBE Drop Shadow-0003").setValue(180);
            g.property("ADBE Drop Shadow-0004").setValue(6);
            g.property("ADBE Drop Shadow-0005").setValue(24);
        } else {
            g.name = "highlight glow";
            g.property("ADBE Drop Shadow-0001").setValue([0.482, 0.361, 0.980]);
            g.property("ADBE Drop Shadow-0004").setValue(0);
            g.property("ADBE Drop Shadow-0005").setValue(36);
        }
        var go = g.property("ADBE Drop Shadow-0002");
        var keys = [[up, 0], [up + HL_T, 1]];
        if (down !== null) keys.push([down, 1], [down + HL_T, 0]);
        for (var k = 0; k < keys.length; k++) {
            var a = keys[k][1];
            pos.setValueAtTime(keys[k][0], [p0[0], p0[1] - HL_LIFT * a]);
            sc.setValueAtTime(keys[k][0], [100 + (HL_SCALE - 100) * a, 100 + (HL_SCALE - 100) * a]);
            go.setValueAtTime(keys[k][0], gMax * 2.55 * a);
        }
        for (var n = 1; n <= pos.numKeys; n++) if (pos.keyTime(n) >= up - 0.001) {
            var e1 = [new KeyframeEase(0, 70)]; pos.setTemporalEaseAtKey(n, e1, e1);
        }
        for (var n2 = 1; n2 <= sc.numKeys; n2++) { var e3 = [new KeyframeEase(0, 70), new KeyframeEase(0, 70), new KeyframeEase(0, 70)]; sc.setTemporalEaseAtKey(n2, e3, e3); }
        easeKeys(go, 70, 70);
    }
}

// ---- build one frame comp ----
function buildFrame(fr, D, gfxFold, bgItem) {
    var comp = p.items.addComp(fr.name.replace(/ · S · [0-9:.]+ · /, " · "), W, H, 1, D, FPS);
    comp.parentFolder = fFrames;
    if (!fr.full) { var bg = comp.layers.add(bgItem); bg.name = "background"; bg.moveToEnd(); }
    var units = [], groups = [], cur = null, cards = [];
    for (var i = 0; i < fr.L.length; i++) {
        var e = fr.L[i]; e._fold = gfxFold;
        if (e.k === "video") {
            var members = [];
            if (e.sh) members.push(rectLayer(comp, e, "shadow", {}));
            var vl = clipLayer(comp, e, D); members.push(vl);
            // cover burned-in text in the clip with a patch in the clip's own background colour
            if (fr.covers) for (var cv = 0; cv < fr.covers.length; cv++) {
                var C = fr.covers[cv]; if (C.key !== e.key) continue;
                var so = comp.layers.addSolid([C.c[0] / 255, C.c[1] / 255, C.c[2] / 255], "clip text cover", W, H, 1, D);
                var mk = so.property("ADBE Mask Parade").addProperty("ADBE Mask Atom");
                var ms = new Shape(); ms.vertices = [[C.x - 50, C.y - 50], [C.x + C.w, C.y - 50], [C.x + C.w, C.y + C.h + 50], [C.x - 50, C.y + C.h + 50]]; ms.closed = true;
                mk.property("ADBE Mask Shape").setValue(ms);
                mk.property("ADBE Mask Feather").setValue([C.feather, C.feather]);
            }
            if (e.sw > 0 && e.sc) members.push(rectLayer(comp, e, "frame stroke", { stroke: true }));
            var isFull = e.w >= 1900;
            cur = isFull ? null : { members: members };
            if (cur) groups.push(cur);
            continue;
        }
        var L = imgLayer(comp, e);
        // stretch the left gradient's fade to the right where a one-line text runs longer
        if (e.k === "scrim" && /left/.test(e.n) && fr.scrimX > 1) {
            var st = L.property("ADBE Transform Group"), sp = st.property("ADBE Position").value;
            st.property("ADBE Scale").setValue([100 * fr.scrimX, 100]);
            st.property("ADBE Position").setValue([sp[0] + (L.source.width / 2) * (fr.scrimX - 1), sp[1]]);
        }
        if ((e.k === "sscrim" || e.k === "source") && cur) { cur.members.push(L); continue; }
        cur = null;
        if (e.k === "unit") { units.push(L); groups.push({ unit: L }); if (/^(card|step) · /.test(e.n)) cards.push(L); }
        // scrim / source / logo on full frames stay still
    }
    // layers were added bottom-up order reversed: fix stacking so L order = bottom -> top
    // (comp.layers.add puts each new layer on top, so order is already correct)
    var t = IN_START;
    for (var g = 0; g < groups.length; g++) {
        var G = groups[g];
        if (G.unit) { enter([G.unit], t); }
        else {
            var nl = comp.layers.addNull(D); nl.name = "pip group"; nl.enabled = false;
            nl.property("ADBE Transform Group").property("ADBE Position").setValue([W / 2, H / 2]);
            for (var m = 0; m < G.members.length; m++) G.members[m].parent = nl;
            enter(G.members, t, nl);
        }
        if (G.unit) G.ready = t + IN_DUR;
        t += STAGGER;
    }
    if (fr.cues && cards.length) {
        var ready = [];
        for (var c2 = 0; c2 < cards.length; c2++) for (var g2 = 0; g2 < groups.length; g2++) if (groups[g2].unit === cards[c2]) ready.push(groups[g2].ready);
        highlight(cards, fr.cues, fr.t, D, ready, fr.greys);
    }
    return comp;
}

// ---- videos ----
var bgItem = imp(ROOT + "build/atlas/bg.png", fGfx);
var names = { V1: "Video 1", V2: "Video 2" };
var outroItem = imp(DATA.outro, fClips);
for (var V in DATA) {
    if (V === "outro") continue;
    var d = DATA[V];
    var gf = folder(names[V], fGfx), ff = folder(names[V], fFrames);
    var oldFrames = fFrames; fFrames = ff;
    // VO
    var vo = [], total = 0;
    for (var a = 0; a < d.vo.length; a++) { var it = imp(d.vo[a], fAudio); vo.push(it); total += d.voDur[a]; }
    var outroAt = total + OUTRO_XF + WHITE_HOLD;
    var main = p.items.addComp(names[V] + " · Main", W, H, 1, outroAt + outroItem.duration, FPS);
    main.parentFolder = fMain;
    var frs = d.frames;
    for (var i = 0; i < frs.length; i++) {
        var t0 = frs[i].t, t1 = (i + 1 < frs.length) ? frs[i + 1].t : total;
        var last = (i + 1 === frs.length);
        var D = (t1 - t0) + (last ? OUTRO_XF : XFADE);
        var fc = buildFrame(frs[i], D, gf, bgItem);
        var lay = main.layers.add(fc);
        lay.startTime = t0;
        if (i > 0) {
            var op = lay.property("ADBE Transform Group").property("ADBE Opacity");
            op.setValueAtTime(t0, 0); op.setValueAtTime(t0 + XFADE, 100);
            easeKeys(op, 60, 60);
        }
        log(V + " " + frs[i].id + " t=" + t0.toFixed(2) + " D=" + D.toFixed(2) + " layers=" + fc.numLayers);
    }
    var at = 0;
    for (var b = 0; b < vo.length; b++) {
        var al = main.layers.add(vo[b]); al.startTime = at; al.outPoint = at + d.voDur[b]; al.name = "VO part " + (b + 1); at += d.voDur[b];
        al.moveToEnd();
    }
    // end: main video fades to white, short white hold, outro fades up from white
    var wh = main.layers.addSolid([1, 1, 1], "Fade to white", W, H, 1, main.duration - total);
    wh.startTime = total;
    var wo = wh.property("ADBE Transform Group").property("ADBE Opacity");
    wo.setValueAtTime(total, 0); wo.setValueAtTime(total + OUTRO_XF, 100); easeKeys(wo, 40, 70);
    var ol = main.layers.add(outroItem); ol.name = "Outro"; ol.startTime = outroAt;
    var oo = ol.property("ADBE Transform Group").property("ADBE Opacity");
    oo.setValueAtTime(outroAt, 0); oo.setValueAtTime(outroAt + OUTRO_IN, 100); easeKeys(oo, 40, 70);
    var sw2 = outroItem.width, sc2 = Math.max(W / sw2, H / outroItem.height) * 100; ol.property("ADBE Transform Group").property("ADBE Scale").setValue([sc2, sc2]);
    fFrames = oldFrames;
    log(V + " total " + total.toFixed(2) + "s");
}
app.endSuppressDialogs(false);
var out = new File(ROOT + "sales training vid_v2.aep");
p.save(out);
log("SAVED " + out.fsName);
} catch (err) {
    log("ERROR line " + err.line + ": " + err.toString());
    try { app.endSuppressDialogs(false); } catch (e2) {}
}
LOG.close();
})();
