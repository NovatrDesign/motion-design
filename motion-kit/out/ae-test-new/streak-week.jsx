// Novatr Motion Kit: After Effects script. Made by a generator; do not edit by hand.
// Run in After Effects: File > Scripts > Run Script File...
// It makes ONE new composition. Every element is its own layer (shapes, and editable text).
//
// Written in old-style JavaScript on purpose (ExtendScript):
// no chained "a ? b : c", handles are looked up again after anything is added.
(function () {
    var DATA = {
        "name": "streak-week",
        "width": 360,
        "height": 100,
        "fps": 60,
        "duration": 3.4,
        "background": [
            1.0,
            1.0,
            1.0
        ],
        "elements": [
            {
                "name": "Day 1",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            48.0,
                            50.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "linear": false,
                        "keys": [
                            {
                                "t": 0.266667,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.466667,
                                "v": [
                                    0.098,
                                    0.5451,
                                    0.9333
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
                                    0.098,
                                    0.5451,
                                    0.9333
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.233333,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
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
                                "t": 0.266667,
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
                                "t": 0.466667,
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
                                "t": 3.233333,
                                "v": [
                                    10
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
                                "t": 0.266667,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.466667,
                                "v": [
                                    118,
                                    118
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.633333,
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
                    }
                ]
            },
            {
                "name": "Day 1 text",
                "shape": {
                    "type": "text",
                    "text": "M",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            48.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 0.266667,
                                "v": [
                                    55
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.466667,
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
                                "t": 3.233333,
                                "v": [
                                    55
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
            },
            {
                "name": "Day 1 text on",
                "shape": {
                    "type": "text",
                    "text": "M",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                            48.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 0.266667,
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
                                "t": 0.466667,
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
                                "t": 3.233333,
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
                ]
            },
            {
                "name": "Day 2",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            92.0,
                            50.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "linear": false,
                        "keys": [
                            {
                                "t": 0.616667,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.816667,
                                "v": [
                                    0.098,
                                    0.5451,
                                    0.9333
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
                                    0.098,
                                    0.5451,
                                    0.9333
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.233333,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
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
                                "t": 0.616667,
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
                                "t": 0.816667,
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
                                "t": 3.233333,
                                "v": [
                                    10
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
                                "t": 0.616667,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.816667,
                                "v": [
                                    118,
                                    118
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.983333,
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
                    }
                ]
            },
            {
                "name": "Day 2 text",
                "shape": {
                    "type": "text",
                    "text": "T",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            92.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 0.616667,
                                "v": [
                                    55
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 0.816667,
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
                                "t": 3.233333,
                                "v": [
                                    55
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
            },
            {
                "name": "Day 2 text on",
                "shape": {
                    "type": "text",
                    "text": "T",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                            92.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 0.616667,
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
                                "t": 0.816667,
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
                                "t": 3.233333,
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
                ]
            },
            {
                "name": "Day 3",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            136.0,
                            50.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "linear": false,
                        "keys": [
                            {
                                "t": 0.95,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.15,
                                "v": [
                                    0.098,
                                    0.5451,
                                    0.9333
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
                                    0.098,
                                    0.5451,
                                    0.9333
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.233333,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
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
                                "t": 0.95,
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
                                "t": 1.15,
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
                                "t": 3.233333,
                                "v": [
                                    10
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
                                "t": 0.95,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.15,
                                "v": [
                                    118,
                                    118
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.316667,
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
                    }
                ]
            },
            {
                "name": "Day 3 text",
                "shape": {
                    "type": "text",
                    "text": "W",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            136.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 0.95,
                                "v": [
                                    55
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.15,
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
                                "t": 3.233333,
                                "v": [
                                    55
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
            },
            {
                "name": "Day 3 text on",
                "shape": {
                    "type": "text",
                    "text": "W",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                            136.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 0.95,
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
                                "t": 1.15,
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
                                "t": 3.233333,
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
                ]
            },
            {
                "name": "Day 4",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            180.0,
                            50.0
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Rotate Z",
                        "pad": 0,
                        "v": [
                            0
                        ]
                    }
                ],
                "tracks": [
                    {
                        "where": "ADBE Vector Graphic - Fill",
                        "name": "ADBE Vector Fill Color",
                        "pad": 1,
                        "linear": false,
                        "keys": [
                            {
                                "t": 1.3,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.5,
                                "v": [
                                    0.3294,
                                    0.8941,
                                    0.6784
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
                                    0.3294,
                                    0.8941,
                                    0.6784
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 3.233333,
                                "v": [
                                    0.1137,
                                    0.1608,
                                    0.2235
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
                                "t": 1.3,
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
                                "t": 1.5,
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
                                "t": 3.233333,
                                "v": [
                                    10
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
                                "t": 1.3,
                                "v": [
                                    100,
                                    100
                                ],
                                "e": [
                                    0.34,
                                    1.56,
                                    0.64,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.5,
                                "v": [
                                    118,
                                    118
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.666667,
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
                    }
                ]
            },
            {
                "name": "Day 4 text",
                "shape": {
                    "type": "text",
                    "text": "T",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            180.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 1.3,
                                "v": [
                                    55
                                ],
                                "e": [
                                    0.65,
                                    0.0,
                                    0.35,
                                    1.0
                                ]
                            },
                            {
                                "t": 1.5,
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
                                "t": 3.233333,
                                "v": [
                                    55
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
            },
            {
                "name": "Day 4 text on",
                "shape": {
                    "type": "text",
                    "text": "T",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                            180.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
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
                                "t": 1.3,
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
                                "t": 1.5,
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
                                "t": 3.233333,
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
                ]
            },
            {
                "name": "Today ring",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            180.0,
                            50.0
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
                                "t": 1.633333,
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
                                "t": 2.383333,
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
                                "t": 2.4,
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
                                "t": 1.616667,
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
                                "t": 1.633333,
                                "v": [
                                    70
                                ],
                                "e": [
                                    0.16,
                                    1.0,
                                    0.3,
                                    1.0
                                ]
                            },
                            {
                                "t": 2.383333,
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
                ]
            },
            {
                "name": "Day 5",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            224.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            10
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
                "tracks": []
            },
            {
                "name": "Day 5 text",
                "shape": {
                    "type": "text",
                    "text": "F",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            224.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            55
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
                        ]
                    }
                ],
                "tracks": []
            },
            {
                "name": "Day 6",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            268.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            10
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
                "tracks": []
            },
            {
                "name": "Day 6 text",
                "shape": {
                    "type": "text",
                    "text": "S",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            268.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            55
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
                        ]
                    }
                ],
                "tracks": []
            },
            {
                "name": "Day 7",
                "shape": {
                    "type": "ellipse",
                    "size": [
                        34,
                        34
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
                            312.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            10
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
                "tracks": []
            },
            {
                "name": "Day 7 text",
                "shape": {
                    "type": "text",
                    "text": "S",
                    "font": "Figtree-Bold",
                    "family": "Figtree",
                    "size": 13.600000000000001,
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
                        "name": "ADBE Position",
                        "pad": 0,
                        "v": [
                            312.0,
                            50.0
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
                        "where": "transform",
                        "name": "ADBE Opacity",
                        "pad": 0,
                        "v": [
                            55
                        ]
                    },
                    {
                        "where": "transform",
                        "name": "ADBE Anchor Point",
                        "pad": 0,
                        "v": [
                            0,
                            -4.76
                        ]
                    }
                ],
                "tracks": []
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
