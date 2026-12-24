// Novatr Motion Kit: After Effects script. Made by a generator; do not edit by hand.
// Run in After Effects: File > Scripts > Run Script File...
// It makes ONE new composition. Every element is its own layer (shapes, and editable text).
//
// Written in old-style JavaScript on purpose (ExtendScript):
// no chained "a ? b : c", handles are looked up again after anything is added.
(function () {
    var DATA = {
        "name": "circle-scribble",
        "width": 300,
        "height": 180,
        "fps": 60,
        "duration": 3.0,
        "background": [
            1.0,
            1.0,
            1.0
        ],
        "elements": [
            {
                "name": "Loop",
                "shape": {
                    "type": "path",
                    "closed": false,
                    "points": [
                        [
                            -70.06,
                            -31.43
                        ],
                        [
                            -63.05,
                            -35.5
                        ],
                        [
                            -54.94,
                            -39.24
                        ],
                        [
                            -45.74,
                            -42.5
                        ],
                        [
                            -35.57,
                            -45.1
                        ],
                        [
                            -24.65,
                            -46.93
                        ],
                        [
                            -13.24,
                            -47.88
                        ],
                        [
                            -1.65,
                            -47.93
                        ],
                        [
                            9.8,
                            -47.14
                        ],
                        [
                            20.86,
                            -45.58
                        ],
                        [
                            31.32,
                            -43.4
                        ],
                        [
                            41.09,
                            -40.75
                        ],
                        [
                            50.15,
                            -37.78
                        ],
                        [
                            58.54,
                            -34.59
                        ],
                        [
                            66.34,
                            -31.26
                        ],
                        [
                            73.64,
                            -27.82
                        ],
                        [
                            80.49,
                            -24.22
                        ],
                        [
                            86.87,
                            -20.43
                        ],
                        [
                            92.67,
                            -16.37
                        ],
                        [
                            97.74,
                            -11.99
                        ],
                        [
                            101.82,
                            -7.27
                        ],
                        [
                            104.67,
                            -2.24
                        ],
                        [
                            106.03,
                            3.04
                        ],
                        [
                            105.72,
                            8.42
                        ],
                        [
                            103.62,
                            13.75
                        ],
                        [
                            99.74,
                            18.87
                        ],
                        [
                            94.19,
                            23.61
                        ],
                        [
                            87.17,
                            27.85
                        ],
                        [
                            78.95,
                            31.5
                        ],
                        [
                            69.84,
                            34.56
                        ],
                        [
                            60.11,
                            37.06
                        ],
                        [
                            50.0,
                            39.07
                        ],
                        [
                            39.66,
                            40.69
                        ],
                        [
                            29.19,
                            42.01
                        ],
                        [
                            18.58,
                            43.1
                        ],
                        [
                            7.82,
                            43.99
                        ],
                        [
                            -3.16,
                            44.66
                        ],
                        [
                            -14.36,
                            45.03
                        ],
                        [
                            -25.76,
                            44.99
                        ],
                        [
                            -37.24,
                            44.42
                        ],
                        [
                            -48.6,
                            43.21
                        ],
                        [
                            -59.58,
                            41.25
                        ],
                        [
                            -69.87,
                            38.52
                        ],
                        [
                            -79.15,
                            35.03
                        ],
                        [
                            -87.15,
                            30.87
                        ],
                        [
                            -93.66,
                            26.17
                        ],
                        [
                            -98.56,
                            21.08
                        ],
                        [
                            -101.85,
                            15.78
                        ],
                        [
                            -103.62,
                            10.43
                        ],
                        [
                            -104.04,
                            5.15
                        ],
                        [
                            -103.3,
                            -0.0
                        ],
                        [
                            -101.62,
                            -4.98
                        ],
                        [
                            -99.16,
                            -9.82
                        ],
                        [
                            -96.02,
                            -14.55
                        ],
                        [
                            -92.22,
                            -19.23
                        ],
                        [
                            -87.69,
                            -23.88
                        ],
                        [
                            -82.33,
                            -28.49
                        ],
                        [
                            -76.0,
                            -33.02
                        ],
                        [
                            -68.58,
                            -37.36
                        ],
                        [
                            -60.01,
                            -41.37
                        ],
                        [
                            -50.29,
                            -44.88
                        ],
                        [
                            -39.55,
                            -47.72
                        ],
                        [
                            -27.99,
                            -49.77
                        ],
                        [
                            -15.87,
                            -50.91
                        ],
                        [
                            -3.52,
                            -51.13
                        ]
                    ]
                },
                "trim": true,
                "stroke": true,
                "fill": false,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            150.0,
                            90.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "v": [
                            100,
                            100
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            -4
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Color",
                        "pad": 1,
                        "v": [
                            0.098,
                            0.5451,
                            0.9333
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Width",
                        "pad": 0,
                        "v": [
                            5
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Line Cap",
                        "pad": 0,
                        "v": [
                            2
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Line Join",
                        "pad": 0,
                        "v": [
                            2
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "ADBE Vector Filter - Trim",
                        "name": "ADBE Vector Trim End",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 0.183333,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.2,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 2.833333,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 2.85,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            }
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 0.0,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 2.466667,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 2.833333,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 2.85,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            }
                        ]
                    }
                ]
            }
        ]
    };

    var ROOT = "ADBE Root Vectors Group";
    var SHAPES = {
        ellipse: "ADBE Vector Shape - Ellipse",
        rect: "ADBE Vector Shape - Rect",
        path: "ADBE Vector Shape - Group"
    };

    // Always look a property up fresh from the layer. A handle kept from before
    // goes stale as soon as a sibling is added.
    function items(layer) {
        return layer.property(ROOT).property(1).property("ADBE Vectors Group");
    }
    function find(layer, where, name) {
        if (where === "transform") {
            return layer.property("ADBE Transform Group").property(name);
        }
        return items(layer).property(where).property(name);
    }

    function dims(prop) {
        var t = prop.propertyValueType;
        if (t === PropertyValueType.OneD) { return 1; }
        if (t === PropertyValueType.TwoD) { return 2; }
        if (t === PropertyValueType.TwoD_SPATIAL) { return 2; }
        if (t === PropertyValueType.ThreeD) { return 3; }
        if (t === PropertyValueType.ThreeD_SPATIAL) { return 3; }
        if (t === PropertyValueType.COLOR) { return 4; }
        throw new Error("Unexpected kind of property: " + prop.matchName);
    }
    function isSpatial(prop) {
        var t = prop.propertyValueType;
        if (t === PropertyValueType.TwoD_SPATIAL) { return true; }
        if (t === PropertyValueType.ThreeD_SPATIAL) { return true; }
        return false;
    }
    // How many separate easings After Effects wants for this property.
    function easeCount(prop) {
        var t = prop.propertyValueType;
        if (t === PropertyValueType.TwoD) { return 2; }
        if (t === PropertyValueType.ThreeD) { return 3; }
        return 1;
    }
    // Turn our list of numbers into the shape After Effects expects.
    function toValue(prop, v, pad) {
        var n = dims(prop);
        if (n === 1) { return v[0]; }
        var out = [];
        for (var i = 0; i < n; i++) {
            if (i < v.length) { out.push(v[i]); } else { out.push(pad); }
        }
        return out;
    }
    function clampInfluence(x) {
        var p = x * 100;
        if (p < 0.1) { p = 0.1; }
        if (p > 100) { p = 100; }
        return p;
    }
    // How far the value travels between two keyframes, per easing slot.
    function travel(prop, a, b) {
        var n = easeCount(prop);
        var out = [];
        var i;
        if (n > 1) {
            for (i = 0; i < n; i++) {
                if (i < a.length) { out.push(b[i] - a[i]); } else { out.push(0); }
            }
            return out;
        }
        if (isSpatial(prop)) {
            var sum = 0;
            for (i = 0; i < a.length; i++) { sum += (b[i] - a[i]) * (b[i] - a[i]); }
            return [Math.sqrt(sum)];
        }
        if (dims(prop) === 1) { return [b[0] - a[0]]; }
        return [0]; // colour: only used with easings that start and end at rest
    }

    function setKeys(prop, track, pad) {
        var keys = track.keys;
        var n = easeCount(prop);
        var i, d, k;
        for (i = 0; i < keys.length; i++) {
            prop.setValueAtTime(keys[i].t, toValue(prop, keys[i].v, pad));
        }
        if (track.linear) {
            for (k = 1; k <= keys.length; k++) {
                prop.setInterpolationTypeAtKey(k, KeyframeInterpolationType.LINEAR, KeyframeInterpolationType.LINEAR);
            }
        } else {
            // A cubic-bezier easing [x1, y1, x2, y2] becomes After Effects "speed" and "influence":
            // leaving a key: influence = x1, speed = (y1 / x1) * average speed
            // arriving:      influence = 1 - x2, speed = ((1 - y2) / (1 - x2)) * average speed
            for (k = 0; k < keys.length; k++) {
                var easeIn = [];
                var easeOut = [];
                for (d = 0; d < n; d++) {
                    easeIn.push(new KeyframeEase(0, 33.333));
                    easeOut.push(new KeyframeEase(0, 33.333));
                }
                if (k > 0) {
                    var e1 = keys[k - 1].e;
                    var dt1 = keys[k].t - keys[k - 1].t;
                    var tr1 = travel(prop, keys[k - 1].v, keys[k].v);
                    var x2 = Math.min(e1[2], 0.999);
                    for (d = 0; d < n; d++) {
                        easeIn[d] = new KeyframeEase(((1 - e1[3]) / (1 - x2)) * tr1[d] / dt1, clampInfluence(1 - x2));
                    }
                }
                if (k < keys.length - 1) {
                    var e2 = keys[k].e;
                    var dt2 = keys[k + 1].t - keys[k].t;
                    var tr2 = travel(prop, keys[k].v, keys[k + 1].v);
                    var x1 = Math.max(e2[0], 0.001);
                    for (d = 0; d < n; d++) {
                        easeOut[d] = new KeyframeEase((e2[1] / x1) * tr2[d] / dt2, clampInfluence(x1));
                    }
                }
                prop.setTemporalEaseAtKey(k + 1, easeIn, easeOut);
            }
        }
        if (isSpatial(prop)) {
            // Straight lines between keyframes, no automatic curves.
            var zero = toValue(prop, [0, 0], 0);
            for (k = 1; k <= keys.length; k++) {
                prop.setSpatialAutoBezierAtKey(k, false);
                prop.setSpatialContinuousAtKey(k, false);
                prop.setSpatialTangentsAtKey(k, zero, zero);
                prop.setRovingAtKey(k, false);
            }
        }
    }

    var NOTES = [];
    // Some layers are only shown for part of the time (used by "sequence").
    function setWindow(layer, el) {
        if (el.window) {
            layer.inPoint = el.window[0];
            layer.outPoint = el.window[1];
        }
    }
    // Text becomes a real, editable text layer. If the font is not installed,
    // After Effects quietly uses another one, so we check and say so at the end.
    function buildText(comp, el) {
        var layer = comp.layers.addText(el.shape.text);
        layer.name = el.name;
        var i;
        var holder = layer.property("ADBE Text Properties").property("ADBE Text Document");
        var doc = holder.value;
        if (doc.resetCharStyle) { doc.resetCharStyle(); }
        doc.fontSize = el.shape.size;
        doc.font = el.shape.font;
        doc.applyFill = true;
        doc.fillColor = el.shape.color;
        doc.applyStroke = false;
        doc.tracking = el.shape.tracking;
        if (el.shape.align === "left") { doc.justification = ParagraphJustification.LEFT_JUSTIFY; }
        if (el.shape.align === "center") { doc.justification = ParagraphJustification.CENTER_JUSTIFY; }
        if (el.shape.align === "right") { doc.justification = ParagraphJustification.RIGHT_JUSTIFY; }
        holder.setValue(doc);
        var used = layer.property("ADBE Text Properties").property("ADBE Text Document").value.font;
        if (used !== el.shape.font) {
            NOTES.push("Font \"" + el.shape.font + "\" is not installed, so \"" + el.name + "\" uses \"" + used + "\". Install " + el.shape.family + " and run again.");
        }
        for (i = 0; i < el.statics.length; i++) {
            var st = el.statics[i];
            var sp = find(layer, st.where, st.name);
            sp.setValue(toValue(sp, st.v, st.pad));
        }
        for (i = 0; i < el.tracks.length; i++) {
            var tr = el.tracks[i];
            setKeys(find(layer, tr.where, tr.name), tr, tr.pad);
        }
        setWindow(layer, el);
    }

    function buildLayer(comp, el) {
        if (el.shape.type === "text") {
            buildText(comp, el);
            return;
        }
        var layer = comp.layers.addShape();
        layer.name = el.name;
        var i;

        // 1. Add every part first...
        layer.property(ROOT).addProperty("ADBE Vector Group");
        layer.property(ROOT).property(1).name = el.name;
        items(layer).addProperty(SHAPES[el.shape.type]);
        if (el.trim) { items(layer).addProperty("ADBE Vector Filter - Trim"); }
        if (el.stroke) { items(layer).addProperty("ADBE Vector Graphic - Stroke"); }
        if (el.fill) { items(layer).addProperty("ADBE Vector Graphic - Fill"); }

        // 2. ...then set values, looking each property up fresh.
        if (el.shape.type === "ellipse") {
            find(layer, SHAPES.ellipse, "ADBE Vector Ellipse Size").setValue(el.shape.size);
        }
        if (el.shape.type === "rect") {
            find(layer, SHAPES.rect, "ADBE Vector Rect Size").setValue(el.shape.size);
            find(layer, SHAPES.rect, "ADBE Vector Rect Roundness").setValue(el.shape.radius);
        }
        if (el.shape.type === "path") {
            var s = new Shape();
            var zeros = [];
            for (i = 0; i < el.shape.points.length; i++) { zeros.push([0, 0]); }
            s.vertices = el.shape.points;
            s.inTangents = zeros;
            s.outTangents = zeros;
            s.closed = el.shape.closed;
            find(layer, SHAPES.path, "ADBE Vector Shape").setValue(s);
        }
        for (i = 0; i < el.statics.length; i++) {
            var st = el.statics[i];
            var sp = find(layer, st.where, st.name);
            sp.setValue(toValue(sp, st.v, st.pad));
        }
        // 3. Keyframes last.
        for (i = 0; i < el.tracks.length; i++) {
            var tr = el.tracks[i];
            setKeys(find(layer, tr.where, tr.name), tr, tr.pad);
        }
        setWindow(layer, el);
    }

    app.beginUndoGroup("Novatr Motion Kit: " + DATA.name);
    try {
        var comp = app.project.items.addComp(DATA.name, DATA.width, DATA.height, 1, DATA.duration, DATA.fps);
        comp.bgColor = DATA.background;
        for (var n = 0; n < DATA.elements.length; n++) {
            buildLayer(comp, DATA.elements[n]);
        }
        comp.openInViewer();
        var done = "Done: made the composition \"" + DATA.name + "\" with " + DATA.elements.length + " layers.";
        if (NOTES.length > 0) { done += "\n\nNote: " + NOTES.join("\n"); }
        alert(done);
    } catch (err) {
        alert("Error in Novatr Motion Kit script\n\n" + err.toString() + "\nLine: " + err.line);
    }
    app.endUndoGroup();
}());
