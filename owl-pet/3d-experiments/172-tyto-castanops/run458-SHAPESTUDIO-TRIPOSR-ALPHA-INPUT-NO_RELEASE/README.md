# Run458 — free Shape Studio TripoSR with verified transparent juvenile crop — NO_RELEASE

This run qualifies Senacula Shape Studio 0.1.7 (Apache-2.0), using its permissively licensed TripoSR CPU tier and MIT checkpoint. This is a controlled re-test of the TripoSR family, not a claim that the neural architecture is new: Run92/92B previously rejected TripoSR after U²-Net masking damaged an eye and the single-view mesh hallucinated an implausible rear. This run instead uses the independently archived 512×512 RGBA crop of the rightmost #172 v3 chick, pinned by Git blob SHA-1 d8a969a3fe0d9a7955196e4cd8f4327cd20f8534, with background removal explicitly disabled. The Shape Studio wheel is pinned by SHA-256 11222ee67e338bdcb08ded061562b266fdf41df247a78eb445f14233f0543b17.

No credits are purchased, no paid API is called, main is not modified, and the 251-species production pipeline, original concept and live deployment are not touched. Evidence includes tool hardware/fit output, pinned model download and reconstruction logs, native GLB/OBJ/turntable if produced, mesh/material/topology audit, eight actual WebGL2 views on desktop and iPhone-size emulation, orbit interaction, GL errors, pixel-visibility fractions and a contact sheet. Browser phone emulation is not a physical phone GPU test. TripoSR is single-view; the rear is a generated hypothesis, not biological evidence.

Release decision remains NO_RELEASE pending actual visual review. A real triangle mesh, successful browser load or nonzero pixel coverage does not itself pass the art gate. If a stage stopped, STOP_REASON.txt, exit codes and logs identify the blocker.

## Actual mesh metrics

~~~json
{
  "glb_bytes": 5687224,
  "sha256": "8d8526a9833a6c3d5067378c20148cb73efbf9aa4fa61b541ad2d632b42889fe",
  "magic_hex": "0x46546c67",
  "gltf_version": 2,
  "declared_length": 5687224,
  "length_matches": true,
  "json_chunk_type": "0x4e4f534a",
  "generator": "Presidium Shape Studio",
  "mesh_objects": 1,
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
  "euler_number": -2,
  "connected_components": 8,
  "degenerate_triangles_lt_1e-12": 4,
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
  "textures": 0,
  "has_vertex_colors": true,
  "has_normals": true,
  "approval": false,
  "physical_mobile_test": false
}
~~~

## Browser QA

~~~json
{
  "runner": "GitHub Ubuntu Chromium SwiftShader; iPhone-size emulation, not a physical phone",
  "checkedAt": "2026-11-29T03:55:09.923Z",
  "cases": [
    {
      "name": "desktop",
      "views": [
        {
          "view": "+X",
          "file": "desktop-pX.png",
          "loaded": true,
          "frames": 48,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-mX.png",
          "loaded": true,
          "frames": 80,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-pY.png",
          "loaded": true,
          "frames": 113,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-mY.png",
          "loaded": true,
          "frames": 147,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-pZ.png",
          "loaded": true,
          "frames": 179,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-mZ.png",
          "loaded": true,
          "frames": 213,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-diagpXpZ.png",
          "loaded": true,
          "frames": 247,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "desktop-diagmXpZ.png",
          "loaded": true,
          "frames": 279,
          "meshCount": 1,
          "triangles": 189536,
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
      "name": "phone390x844",
      "views": [
        {
          "view": "+X",
          "file": "phone390x844-pX.png",
          "loaded": true,
          "frames": 46,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "phone390x844-mX.png",
          "loaded": true,
          "frames": 82,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "phone390x844-pY.png",
          "loaded": true,
          "frames": 114,
          "meshCount": 1,
          "triangles": 189536,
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
            3.5107328968216684,
            -0.003213543216354948
          ]
        },
        {
          "view": "-Y",
          "file": "phone390x844-mY.png",
          "loaded": true,
          "frames": 146,
          "meshCount": 1,
          "triangles": 189536,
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
            -3.54542396237152,
            -0.003213543216354023
          ]
        },
        {
          "view": "+Z",
          "file": "phone390x844-pZ.png",
          "loaded": true,
          "frames": 181,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "phone390x844-mZ.png",
          "loaded": true,
          "frames": 212,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "phone390x844-diagpXpZ.png",
          "loaded": true,
          "frames": 243,
          "meshCount": 1,
          "triangles": 189536,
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
          "file": "phone390x844-diagmXpZ.png",
          "loaded": true,
          "frames": 275,
          "meshCount": 1,
          "triangles": 189536,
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
    }
  ]
}
~~~
