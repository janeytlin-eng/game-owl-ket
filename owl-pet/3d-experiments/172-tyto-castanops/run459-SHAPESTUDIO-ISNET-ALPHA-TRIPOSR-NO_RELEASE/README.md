# Run459 — IS-Net 1024px cutout + TripoSR foreground-ratio ablation — NO_RELEASE

Run458 produced a genuine 189,536-triangle GLB and passed emulated WebGL2 loading, but visual review of all cardinal views and the contact sheet rejected it: a dark rectangular cuboid dominated the volume, with the chick's face/down visible on only one face. This is not a pet. The leading cause is that Run458 supplied an opaque black-background crop while explicitly disabling background removal; the next step audits the alpha channel rather than assuming the filename RGBA means a real cutout.

This run uses the same free Apache-2.0 Shape Studio 0.1.7 and MIT TripoSR CPU model. It records the input alpha statistics; when no real alpha cutout exists, it runs the Apache-2.0 IS-Net general-use 1024px segmentation model with a one-pixel feather, saves white/grey cutout previews and mask coverage/bounds, then feeds that verified RGBA cutout to TripoSR with background removal disabled. Two controlled foreground ratios (0.85 and 0.75) are generated from the same mask. No paid API or credits are used. The TripoSR and IS-Net model files are cached for future free runs.

Both native GLBs receive mesh/material/topology audits and eight real WebGL2 views on desktop and iPhone-size emulation, including orbit interaction and GL error checks. The emulated phone is not a physical device. A successful mesh export or browser load is not visual approval; rear geometry remains a single-view hypothesis.

Release decision: NO_RELEASE pending human visual gate. No main, production, 251-species pipeline, original concept or live deployment changes.

## Mesh audit

~~~json
{
  "085": {
    "bytes": 5687224,
    "sha256": "eadebf680daf26f6f7223a2611da64bb5c4dd3f2ffbb9bcf9a485c2d85eb31b9",
    "gltf_version": 2,
    "declared_length_matches": true,
    "vertices": 94766,
    "triangles": 189536,
    "bounds": [
      [
        -0.3161202073097229,
        -0.4463694989681244,
        -0.473713219165802
      ],
      [
        0.3649327754974365,
        0.4116784334182739,
        0.4672790765762329
      ]
    ],
    "extents": [
      0.6810529828071594,
      0.8580479323863983,
      0.9409922957420349
    ],
    "watertight": true,
    "winding_consistent": true,
    "is_volume": true,
    "components": 8,
    "degenerate_faces_lt_1e-12": 4,
    "materials": [
      {
        "name": "vertex-colours",
        "pbrMetallicRoughness": {
          "baseColorFactor": [
            1.0,
            1.0,
            1.0,
            1.0
          ],
          "metallicFactor": 0.0,
          "roughnessFactor": 0.9
        },
        "doubleSided": true
      }
    ],
    "has_vertex_colors": true
  },
  "075": {
    "bytes": 5527688,
    "sha256": "b36ece052821649d1e2e0473abd57c426fdf561bdc1f495920682bb85d2ecea0",
    "gltf_version": 2,
    "declared_length_matches": true,
    "vertices": 92111,
    "triangles": 184206,
    "bounds": [
      [
        -0.2777783274650574,
        -0.47085267305374146,
        -0.5010944604873657
      ],
      [
        0.31678855419158936,
        0.43772971630096436,
        0.4989433288574219
      ]
    ],
    "extents": [
      0.5945668816566467,
      0.9085823893547058,
      1.0000377893447876
    ],
    "watertight": true,
    "winding_consistent": true,
    "is_volume": true,
    "components": 8,
    "degenerate_faces_lt_1e-12": 5,
    "materials": [
      {
        "name": "vertex-colours",
        "pbrMetallicRoughness": {
          "baseColorFactor": [
            1.0,
            1.0,
            1.0,
            1.0
          ],
          "metallicFactor": 0.0,
          "roughnessFactor": 0.9
        },
        "doubleSided": true
      }
    ],
    "has_vertex_colors": true
  }
}
~~~

## Cutout mask audit

~~~json
{
  "source": "existing_alpha_cutout",
  "size": [
    512,
    512
  ],
  "alpha_min": 0,
  "alpha_max": 255,
  "coverage_alpha_gt_0": 0.5676383972167969,
  "coverage_alpha_gt_16": 0.562286376953125,
  "coverage_alpha_gt_128": 0.557891845703125,
  "bbox_alpha_gt_16": [
    62,
    38,
    450,
    473
  ]
}
~~~

## Browser QA

~~~json
{
  "runner": "GitHub Ubuntu Chromium SwiftShader; iPhone-size emulation, not physical phone",
  "checkedAt": "2026-11-29T04:05:03.703Z",
  "cases": [
    {
      "variant": "variant_085.glb",
      "device": "desktop",
      "views": [
        {
          "view": "+X",
          "file": "variant_085-desktop-pX.png",
          "loaded": true,
          "frames": 48,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            2.2769102263714194,
            -0.017345532774925093,
            -0.003217071294784408
          ]
        },
        {
          "view": "-X",
          "file": "variant_085-desktop-mX.png",
          "loaded": true,
          "frames": 84,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            -2.2280976581837058,
            -0.017345532774925093,
            -0.003217071294784408
          ]
        },
        {
          "view": "+Y",
          "file": "variant_085-desktop-pY.png",
          "loaded": true,
          "frames": 114,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385681,
            2.235158409501511,
            -0.0032148187908422688
          ]
        },
        {
          "view": "-Y",
          "file": "variant_085-desktop-mY.png",
          "loaded": true,
          "frames": 143,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385681,
            -2.2698494750513616,
            -0.003214818790841678
          ]
        },
        {
          "view": "+Z",
          "file": "variant_085-desktop-pZ.png",
          "loaded": true,
          "frames": 174,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385681,
            -0.017345532774925093,
            2.249286870982778
          ]
        },
        {
          "view": "-Z",
          "file": "variant_085-desktop-mZ.png",
          "loaded": true,
          "frames": 203,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385709,
            -0.017345532774925093,
            -2.255721013572347
          ]
        },
        {
          "view": "diag+X+Z",
          "file": "variant_085-desktop-diagpXpZ.png",
          "loaded": true,
          "frames": 232,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            1.6171670963277525,
            -0.017345532774925093,
            1.5895437409391113
          ]
        },
        {
          "view": "diag-X+Z",
          "file": "variant_085-desktop-diagmXpZ.png",
          "loaded": true,
          "frames": 264,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            -1.5683545281400388,
            -0.017345532774925093,
            1.5895437409391113
          ]
        }
      ],
      "orbitCameraChanged": true,
      "pageErrors": []
    },
    {
      "variant": "variant_085.glb",
      "device": "phone390x844",
      "views": [
        {
          "view": "+X",
          "file": "variant_085-phone390x844-pX.png",
          "loaded": true,
          "frames": 47,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            3.552484713692217,
            -0.017345532774925017,
            -0.00321707129478433
          ]
        },
        {
          "view": "-X",
          "file": "variant_085-phone390x844-mX.png",
          "loaded": true,
          "frames": 82,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            -3.5036721455045035,
            -0.017345532774925017,
            -0.00321707129478433
          ]
        },
        {
          "view": "+Y",
          "file": "variant_085-phone390x844-pY.png",
          "loaded": true,
          "frames": 116,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385681,
            3.51073289682167,
            -0.003213543216354948
          ]
        },
        {
          "view": "-Y",
          "file": "variant_085-phone390x844-mY.png",
          "loaded": true,
          "frames": 150,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385681,
            -3.5454239623715202,
            -0.003213543216354023
          ]
        },
        {
          "view": "+Z",
          "file": "variant_085-phone390x844-pZ.png",
          "loaded": true,
          "frames": 181,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.02440628409385681,
            -0.017345532774925017,
            3.5248613583035757
          ]
        },
        {
          "view": "-Z",
          "file": "variant_085-phone390x844-mZ.png",
          "loaded": true,
          "frames": 215,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            0.024406284093857245,
            -0.017345532774925017,
            -3.531295500893145
          ]
        },
        {
          "view": "diag+X+Z",
          "file": "variant_085-phone390x844-diagpXpZ.png",
          "loaded": true,
          "frames": 248,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            2.519134466220842,
            -0.017345532774925017,
            2.4915111108322012
          ]
        },
        {
          "view": "diag-X+Z",
          "file": "variant_085-phone390x844-diagmXpZ.png",
          "loaded": true,
          "frames": 274,
          "triangles": 189536,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.6810529828071594,
            0.8580479323863983,
            0.9409922957420349
          ],
          "camera": [
            -2.4703218980331285,
            -0.017345532774925017,
            2.4915111108322012
          ]
        }
      ],
      "orbitCameraChanged": true,
      "pageErrors": []
    },
    {
      "variant": "variant_075.glb",
      "device": "desktop",
      "views": [
        {
          "view": "+X",
          "file": "variant_075-desktop-pX.png",
          "loaded": true,
          "frames": 49,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            2.413349434000723,
            -0.016561478376388404,
            -0.0010755658149717775
          ]
        },
        {
          "view": "-X",
          "file": "variant_075-desktop-mX.png",
          "loaded": true,
          "frames": 81,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            -2.374339207274191,
            -0.016561478376388404,
            -0.0010755658149717775
          ]
        },
        {
          "view": "+Y",
          "file": "variant_075-desktop-pY.png",
          "loaded": true,
          "frames": 112,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326599,
            2.3772828422598717,
            -0.001073171970651287
          ]
        },
        {
          "view": "-Y",
          "file": "variant_075-desktop-mY.png",
          "loaded": true,
          "frames": 142,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326599,
            -2.410405799012649,
            -0.0010731719706506592
          ]
        },
        {
          "view": "+Z",
          "file": "variant_075-desktop-pZ.png",
          "loaded": true,
          "frames": 172,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326599,
            -0.016561478376388404,
            2.392768754822485
          ]
        },
        {
          "view": "-Z",
          "file": "variant_075-desktop-mZ.png",
          "loaded": true,
          "frames": 205,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.019505113363266283,
            -0.016561478376388404,
            -2.394919886452429
          ]
        },
        {
          "view": "diag+X+Z",
          "file": "variant_075-desktop-diagpXpZ.png",
          "loaded": true,
          "frames": 237,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            1.7122086655909154,
            -0.016561478376388404,
            1.6916279864126778
          ]
        },
        {
          "view": "diag-X+Z",
          "file": "variant_075-desktop-diagmXpZ.png",
          "loaded": true,
          "frames": 267,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            -1.6731984388643835,
            -0.016561478376388404,
            1.6916279864126778
          ]
        }
      ],
      "orbitCameraChanged": true,
      "pageErrors": []
    },
    {
      "variant": "variant_075.glb",
      "device": "phone390x844",
      "views": [
        {
          "view": "+X",
          "file": "variant_075-phone390x844-pX.png",
          "loaded": true,
          "frames": 45,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            3.0995570962210155,
            -0.016561478376388362,
            -0.0010755658149717354
          ]
        },
        {
          "view": "-X",
          "file": "variant_075-phone390x844-mX.png",
          "loaded": true,
          "frames": 79,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            -3.0605468694944835,
            -0.016561478376388362,
            -0.0010755658149717354
          ]
        },
        {
          "view": "+Y",
          "file": "variant_075-phone390x844-pY.png",
          "loaded": true,
          "frames": 114,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326599,
            3.063490504479821,
            -0.0010724856260829019
          ]
        },
        {
          "view": "-Y",
          "file": "variant_075-phone390x844-mY.png",
          "loaded": true,
          "frames": 145,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326599,
            -3.096613461232598,
            -0.0010724856260833705
          ]
        },
        {
          "view": "+Z",
          "file": "variant_075-phone390x844-pZ.png",
          "loaded": true,
          "frames": 177,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326599,
            -0.016561478376388362,
            3.0789764170427776
          ]
        },
        {
          "view": "-Z",
          "file": "variant_075-phone390x844-mZ.png",
          "loaded": true,
          "frames": 206,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            0.01950511336326637,
            -0.016561478376388362,
            -3.0811275486727214
          ]
        },
        {
          "view": "diag+X+Z",
          "file": "variant_075-phone390x844-diagpXpZ.png",
          "loaded": true,
          "frames": 240,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            2.197430756849052,
            -0.016561478376388362,
            2.1768500776708146
          ]
        },
        {
          "view": "diag-X+Z",
          "file": "variant_075-phone390x844-diagmXpZ.png",
          "loaded": true,
          "frames": 276,
          "triangles": 184206,
          "meshCount": 1,
          "glError": 0,
          "webglVersion": "WebGL 2.0 (OpenGL ES 3.0 Chromium)",
          "renderer": "WebKit WebGL",
          "bounds": [
            0.5945668816566467,
            0.9085823893547058,
            1.0000377893447876
          ],
          "camera": [
            -2.15842053012252,
            -0.016561478376388362,
            2.1768500776708146
          ]
        }
      ],
      "orbitCameraChanged": true,
      "pageErrors": []
    }
  ]
}
~~~
