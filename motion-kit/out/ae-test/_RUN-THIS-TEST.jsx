// Novatr Motion Kit: self-checking test for After Effects.
// Put this file in a folder together with the generated .jsx scripts, then in
// After Effects: File > Scripts > Run Script File... and pick THIS file.
// It runs every other .jsx in the folder, then saves what After Effects actually
// made (layers and frame-by-frame values) to "ae-test-result.json" in that folder.
(function () {
    var me = new File($.fileName);
    var here = me.parent;
    var TRANSFORM = [["position", "ADBE Position"], ["scale", "ADBE Scale"], ["rotation", "ADBE Rotate Z"], ["opacity", "ADBE Opacity"]];
    var ITEMS = [["fill", "ADBE Vector Graphic - Fill", "ADBE Vector Fill Color"],
                 ["stroke", "ADBE Vector Graphic - Stroke", "ADBE Vector Stroke Color"],
                 ["trim_end", "ADBE Vector Filter - Trim", "ADBE Vector Trim End"]];

    function esc(s) {
        return "\"" + String(s).replace(/\\/g, "\\\\").replace(/"/g, "\\\"").replace(/\r/g, " ").replace(/\n/g, " ") + "\"";
    }
    function num(x) { return String(Math.round(x * 100000) / 100000); }
    function val(v) {
        if (typeof v === "number") { return "[" + num(v) + "]"; }
        var parts = [];
        for (var i = 0; i < v.length; i++) { parts.push(num(v[i])); }
        return "[" + parts.join(",") + "]";
    }
    // The generated script is run with our own "alert", so no box stops the test.
    function runOne(src, alert) { eval(src); }

    function sample(prop, comp) {
        var frames = Math.round(comp.duration * comp.frameRate);
        var parts = [];
        for (var f = 0; f <= frames; f++) { parts.push(val(prop.valueAtTime(f / comp.frameRate, false))); }
        return "{\"keys\":" + prop.numKeys + ",\"frames\":[" + parts.join(",") + "]}";
    }
    function dumpLayer(layer, comp) {
        var props = [];
        var i, p;
        for (i = 0; i < TRANSFORM.length; i++) {
            p = layer.property("ADBE Transform Group").property(TRANSFORM[i][1]);
            props.push(esc(TRANSFORM[i][0]) + ":" + sample(p, comp));
        }
        var textInfo = "";
        var textProps = layer.property("ADBE Text Properties");
        if (textProps) {
            var doc = textProps.property("ADBE Text Document").value;
            textInfo = ",\"text\":{\"text\":" + esc(doc.text) + ",\"font\":" + esc(doc.font) + ",\"size\":" + num(doc.fontSize) + "}";
        } else {
            var group = layer.property("ADBE Root Vectors Group").property(1).property("ADBE Vectors Group");
            for (i = 0; i < ITEMS.length; i++) {
                var item = group.property(ITEMS[i][1]);
                if (item) { props.push(esc(ITEMS[i][0]) + ":" + sample(item.property(ITEMS[i][2]), comp)); }
            }
        }
        return "{\"name\":" + esc(layer.name) + ",\"in\":" + num(layer.inPoint) + ",\"out\":" + num(layer.outPoint) +
            ",\"props\":{" + props.join(",") + "}" + textInfo + "}";
    }
    function dumpComp(comp) {
        var layers = [];
        for (var i = 1; i <= comp.numLayers; i++) { layers.push(dumpLayer(comp.layer(i), comp)); }
        return "{\"width\":" + comp.width + ",\"height\":" + comp.height + ",\"fps\":" + num(comp.frameRate) +
            ",\"duration\":" + num(comp.duration) + ",\"layers\":[" + layers.join(",") + "]}";
    }
    function findComp(name) {
        var found = null;
        for (var i = 1; i <= app.project.numItems; i++) {
            var it = app.project.item(i);
            if (it instanceof CompItem) { if (it.name === name) { found = it; } }
        }
        return found;
    }

    var files = here.getFiles("*.jsx");
    var results = [];
    var total = 0;
    var passed = 0;
    for (var n = 0; n < files.length; n++) {
        var fileName = decodeURI(files[n].name);
        if (fileName === decodeURI(me.name)) { continue; }
        total++;
        var name = fileName.replace(/\.jsx$/i, "");
        var alerts = [];
        var error = "";
        var compText = "null";
        try {
            files[n].encoding = "UTF-8";
            files[n].open("r");
            var src = files[n].read();
            files[n].close();
            runOne(src, function (m) { alerts.push(String(m)); });
            for (var a = 0; a < alerts.length; a++) {
                if (alerts[a].indexOf("Error") === 0) { error = alerts[a]; }
            }
            var comp = findComp(name);
            if (comp) { compText = dumpComp(comp); } else { if (error === "") { error = "No composition called " + name + " was made"; } }
        } catch (e) {
            error = "Test stopped: " + e.toString() + " (line " + e.line + ")";
        }
        if (error === "") { passed++; }
        var alertParts = [];
        for (var b = 0; b < alerts.length; b++) { alertParts.push(esc(alerts[b])); }
        results.push("{\"script\":" + esc(name) + ",\"error\":" + esc(error) + ",\"alerts\":[" + alertParts.join(",") +
            "],\"comp\":" + compText + "}");
    }

    var text = "{\"ae_version\":" + esc(app.version) + ",\"scripts\":" + total + ",\"ran_without_error\":" + passed +
        ",\"results\":[" + results.join(",\n") + "]}\n";
    var saved = false;
    var saveError = "";
    try {
        var outFile = new File(here.fsName + "/ae-test-result.json");
        outFile.encoding = "UTF-8";
        if (outFile.open("w")) { outFile.write(text); outFile.close(); saved = true; }
    } catch (e2) { saveError = e2.toString(); }

    var msg = "Novatr Motion Kit test\n\n" + passed + " of " + total + " scripts ran without errors.\n\n";
    if (saved) {
        msg += "Results saved as ae-test-result.json in the same folder.";
    } else {
        msg += "Could NOT save the results file. " + saveError + "\n\nTurn on: Edit > Preferences > Scripting & Expressions > " +
            "\"Allow Scripts to Write Files and Access Network\", then run this test again.";
    }
    alert(msg);
}());
