// Novatr Motion Kit: After Effects script. Made by a generator; do not edit by hand.
// Run in After Effects: File > Scripts > Run Script File...
// It makes ONE new composition. Every element is its own layer (shapes, and editable text).
//
// Written in old-style JavaScript on purpose (ExtendScript):
// no chained "a ? b : c", handles are looked up again after anything is added.
(function () {
    var DATA = {
        "name": "video-scene-demo",
        "width": 960,
        "height": 540,
        "fps": 25,
        "duration": 10.0,
        "background": [
            1.0,
            1.0,
            1.0
        ],
        "elements": [
            {
                "name": "Title / Line 1",
                "shape": {
                    "type": "text",
                    "text": "Clash detection",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 40,
                    "align": "center",
                    "tracking": -20,
                    "color": [
                        0.1137,
                        0.1608,
                        0.2235
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -14.0
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 0.76,
                                "v": [
                                    480.0,
                                    90.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 2.52,
                                "v": [
                                    480.0,
                                    72.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.32,
                                "v": [
                                    480.0,
                                    72.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.36,
                                "v": [
                                    480.0,
                                    90.0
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
                                "t": 0.76,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 2.12,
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
                                "t": 8.28,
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
                                "t": 9.32,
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
                    }
                ],
                "window": [
                    0.2,
                    9.8
                ]
            },
            {
                "name": "Title / Line 2",
                "shape": {
                    "type": "text",
                    "text": "in three steps",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 40,
                    "align": "center",
                    "tracking": -20,
                    "color": [
                        0.098,
                        0.5451,
                        0.9333
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -14.0
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 1.72,
                                "v": [
                                    480.0,
                                    144.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.48,
                                "v": [
                                    480.0,
                                    126.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.32,
                                "v": [
                                    480.0,
                                    126.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.36,
                                "v": [
                                    480.0,
                                    144.0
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
                                "t": 1.72,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.08,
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
                                "t": 8.28,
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
                                "t": 9.32,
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
                    }
                ],
                "window": [
                    0.2,
                    9.8
                ]
            },
            {
                "name": "Title / Accent",
                "shape": {
                    "type": "path",
                    "closed": false,
                    "points": [
                        [
                            -59.85,
                            0
                        ],
                        [
                            59.85,
                            0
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
                            480.0,
                            158.0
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
                            0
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
                                "t": 2.68,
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
                                "t": 4.44,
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
                                "t": 9.28,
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
                                "t": 9.32,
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
                                "t": 0.2,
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
                                "t": 8.28,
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
                                "t": 9.28,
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
                                "t": 9.32,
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
                ],
                "window": [
                    0.2,
                    9.8
                ]
            },
            {
                "name": "Step 1 / Badge",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        44,
                        44
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            165.45999999999998,
                            270.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.098,
                            0.5451,
                            0.9333
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 2.08,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.52,
                                "v": [
                                    100,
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
                                "t": 8.32,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.2,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    1.6,
                    9.6
                ]
            },
            {
                "name": "Step 1 / Number",
                "shape": {
                    "type": "text",
                    "text": "1",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 22.0,
                    "align": "center",
                    "tracking": -20,
                    "color": [
                        1.0,
                        1.0,
                        1.0
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            165.45999999999998,
                            270.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -7.7
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 2.08,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.52,
                                "v": [
                                    100,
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
                                "t": 8.32,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.2,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    1.6,
                    9.6
                ]
            },
            {
                "name": "Step 1 / Text",
                "shape": {
                    "type": "text",
                    "text": "Open the model",
                    "font": "Figtree-SemiBold",
                    "family": "Figtree",
                    "size": 22,
                    "align": "left",
                    "tracking": -20,
                    "color": [
                        0.1137,
                        0.1608,
                        0.2235
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -7.7
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 3.04,
                                "v": [
                                    187.45999999999998,
                                    270.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.32,
                                "v": [
                                    201.45999999999998,
                                    270.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.2,
                                "v": [
                                    201.45999999999998,
                                    270.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.24,
                                "v": [
                                    187.45999999999998,
                                    270.0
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
                                "t": 3.04,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.16,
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
                                "t": 8.32,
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
                                "t": 9.2,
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
                    }
                ],
                "window": [
                    1.6,
                    9.6
                ]
            },
            {
                "name": "Step 2 / Badge",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        44,
                        44
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            157.32,
                            340.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.098,
                            0.5451,
                            0.9333
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 3.4,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.6,
                                "v": [
                                    100,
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
                                "t": 8.56,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.28,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    3.0,
                    9.6
                ]
            },
            {
                "name": "Step 2 / Number",
                "shape": {
                    "type": "text",
                    "text": "2",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 22.0,
                    "align": "center",
                    "tracking": -20,
                    "color": [
                        1.0,
                        1.0,
                        1.0
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            157.32,
                            340.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -7.7
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 3.4,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.6,
                                "v": [
                                    100,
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
                                "t": 8.56,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.28,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    3.0,
                    9.6
                ]
            },
            {
                "name": "Step 2 / Text",
                "shape": {
                    "type": "text",
                    "text": "Run the clash test",
                    "font": "Figtree-SemiBold",
                    "family": "Figtree",
                    "size": 22,
                    "align": "left",
                    "tracking": -20,
                    "color": [
                        0.1137,
                        0.1608,
                        0.2235
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -7.7
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.2,
                                "v": [
                                    179.32,
                                    340.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 5.24,
                                "v": [
                                    193.32,
                                    340.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.28,
                                "v": [
                                    193.32,
                                    340.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.32,
                                "v": [
                                    179.32,
                                    340.0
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
                                "t": 4.2,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 5.12,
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
                                "t": 8.56,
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
                                "t": 9.28,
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
                    }
                ],
                "window": [
                    3.0,
                    9.6
                ]
            },
            {
                "name": "Step 3 / Badge",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        44,
                        44
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            164.32999999999998,
                            410.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.3294,
                            0.8941,
                            0.6784
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.72,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 5.64,
                                "v": [
                                    100,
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
                                "t": 8.76,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.36,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    4.4,
                    9.6
                ]
            },
            {
                "name": "Step 3 / Number",
                "shape": {
                    "type": "text",
                    "text": "3",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 22.0,
                    "align": "center",
                    "tracking": -20,
                    "color": [
                        1.0,
                        1.0,
                        1.0
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            164.32999999999998,
                            410.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -7.7
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.72,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 5.64,
                                "v": [
                                    100,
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
                                "t": 8.76,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.36,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    4.4,
                    9.6
                ]
            },
            {
                "name": "Step 3 / Text",
                "shape": {
                    "type": "text",
                    "text": "Share the report",
                    "font": "Figtree-SemiBold",
                    "family": "Figtree",
                    "size": 22,
                    "align": "left",
                    "tracking": -20,
                    "color": [
                        0.1137,
                        0.1608,
                        0.2235
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -7.7
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 5.32,
                                "v": [
                                    186.32999999999998,
                                    410.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 6.16,
                                "v": [
                                    200.32999999999998,
                                    410.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.36,
                                "v": [
                                    200.32999999999998,
                                    410.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 9.4,
                                "v": [
                                    186.32999999999998,
                                    410.0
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
                                "t": 5.32,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 6.08,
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
                                "t": 8.76,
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
                                "t": 9.36,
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
                    }
                ],
                "window": [
                    4.4,
                    9.6
                ]
            },
            {
                "name": "Box / Tint",
                "shape": {
                    "type": "rect",
                    "size": [
                        260,
                        150
                    ],
                    "radius": 12
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            700.0,
                            340.0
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
                            0
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.098,
                            0.5451,
                            0.9333
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.08,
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
                                "t": 4.8,
                                "v": [
                                    10
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 6.48,
                                "v": [
                                    10
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 7.0,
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
                    }
                ],
                "window": [
                    3.2,
                    7.2
                ]
            },
            {
                "name": "Box / Box",
                "shape": {
                    "type": "rect",
                    "size": [
                        260,
                        150
                    ],
                    "radius": 12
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
                            700.0,
                            340.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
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
                                "t": 3.44,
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
                                "t": 4.56,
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
                                "t": 6.96,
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
                                "t": 7.0,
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
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.56,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.33,
                                    1.0,
                                    0.68,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.8,
                                "v": [
                                    103,
                                    103
                                ],
                                "e": [
                                    0.32,
                                    0.0,
                                    0.67,
                                    0.0
                                ]
                            },
                            {
                                "t": 5.08,
                                "v": [
                                    100,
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
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 3.2,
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
                                "t": 6.48,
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
                                "t": 6.96,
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
                                "t": 7.0,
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
                ],
                "window": [
                    3.2,
                    7.2
                ]
            },
            {
                "name": "Tip / Pointer",
                "shape": {
                    "type": "path",
                    "closed": true,
                    "points": [
                        [
                            -8,
                            -1
                        ],
                        [
                            8,
                            -1
                        ],
                        [
                            0,
                            8
                        ]
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.1137,
                            0.1608,
                            0.2235
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.32,
                                "v": [
                                    700.0,
                                    269.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.76,
                                "v": [
                                    700.0,
                                    261.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 6.56,
                                "v": [
                                    700.0,
                                    261.0
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 6.96,
                                "v": [
                                    700.0,
                                    269.0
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
                                "t": 4.32,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.76,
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
                                "t": 6.56,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 6.96,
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
                    }
                ],
                "window": [
                    4.0,
                    7.2
                ]
            },
            {
                "name": "Tip / Bubble",
                "shape": {
                    "type": "rect",
                    "size": [
                        135.31,
                        38
                    ],
                    "radius": 10
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.1137,
                            0.1608,
                            0.2235
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.32,
                                "v": [
                                    700.0,
                                    250.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.76,
                                "v": [
                                    700.0,
                                    242.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 6.56,
                                "v": [
                                    700.0,
                                    242.0
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 6.96,
                                "v": [
                                    700.0,
                                    250.0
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
                                "t": 4.32,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.76,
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
                                "t": 6.56,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 6.96,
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
                    }
                ],
                "window": [
                    4.0,
                    7.2
                ]
            },
            {
                "name": "Tip / Text",
                "shape": {
                    "type": "text",
                    "text": "12 clashes found",
                    "font": "Figtree-Medium",
                    "family": "Figtree",
                    "size": 15,
                    "align": "center",
                    "tracking": -20,
                    "color": [
                        1.0,
                        1.0,
                        1.0
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": false,
                "statics": [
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
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -5.25
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 4.32,
                                "v": [
                                    700.0,
                                    250.0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.76,
                                "v": [
                                    700.0,
                                    242.0
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 6.56,
                                "v": [
                                    700.0,
                                    242.0
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 6.96,
                                "v": [
                                    700.0,
                                    250.0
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
                                "t": 4.32,
                                "v": [
                                    0
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 4.76,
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
                                "t": 6.56,
                                "v": [
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 6.96,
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
                    }
                ],
                "window": [
                    4.0,
                    7.2
                ]
            },
            {
                "name": "Done / Halo",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        72,
                        72
                    ]
                },
                "trim": false,
                "stroke": true,
                "fill": false,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            700.0,
                            340.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Color",
                        "pad": 1,
                        "v": [
                            0.3294,
                            0.8941,
                            0.6784
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Width",
                        "pad": 0,
                        "v": [
                            3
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
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 7.92,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 8.64,
                                "v": [
                                    170,
                                    170
                                ],
                                "e": [
                                    0.3333333333333333,
                                    0.3333333333333333,
                                    0.6666666666666666,
                                    0.6666666666666666
                                ]
                            },
                            {
                                "t": 8.68,
                                "v": [
                                    100,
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
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "linear": false,
                        "keys": [
                            {
                                "t": 7.88,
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
                                "t": 7.92,
                                "v": [
                                    60
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 8.64,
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
                    }
                ],
                "window": [
                    7.2,
                    9.8
                ]
            },
            {
                "name": "Done / Disc",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        72,
                        72
                    ]
                },
                "trim": false,
                "stroke": false,
                "fill": true,
                "statics": [
                    {
                        "where": "transform",
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            700.0,
                            340.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            100
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "v": [
                            0.3294,
                            0.8941,
                            0.6784
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "transform",
                        "name": "ADBE Scale",
                        "pad": 100,
                        "linear": false,
                        "keys": [
                            {
                                "t": 7.4,
                                "v": [
                                    0,
                                    0
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 8.0,
                                "v": [
                                    100,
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
                                "t": 9.32,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.7,
                                    0.0,
                                    0.84,
                                    0.0
                                ]
                            },
                            {
                                "t": 9.68,
                                "v": [
                                    0,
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
                    }
                ],
                "window": [
                    7.2,
                    9.8
                ]
            },
            {
                "name": "Done / Check",
                "shape": {
                    "type": "path",
                    "closed": false,
                    "points": [
                        [
                            -15.0,
                            1.0
                        ],
                        [
                            -5.0,
                            11.0
                        ],
                        [
                            15.0,
                            -10.0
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
                            700.0,
                            340.0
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
                            0
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Color",
                        "pad": 1,
                        "v": [
                            1.0,
                            1.0,
                            1.0
                        ]
                    },
                    {
                        "where": "ADBE Vector Graphic - Stroke",
                        "name": "ADBE Vector Stroke Width",
                        "pad": 0,
                        "v": [
                            6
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
                                "t": 7.76,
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
                                "t": 8.28,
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
                                "t": 9.48,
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
                                "t": 9.52,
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
                                "t": 7.2,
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
                                "t": 9.32,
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
                                "t": 9.48,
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
                                "t": 9.52,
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
                ],
                "window": [
                    7.2,
                    9.8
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
