# Run467 — Run466 Hunyuan3D-2.1 mesh recovery, native renders and WebGL2 audit

**Research-only / ART_UNAPPROVED / NO_RELEASE.** This run does not submit a second Hunyuan generation request. It restores the exact Run466 ZeroGPU GLB from artifact 15303220107, verifies its SHA-256, repairs the Blender NumPy dependency, and attempts independent geometry/render/browser inspection.

- Original model: run466_hunyuan21_source_ART_UNAPPROVED.glb
- Expected SHA-256: 2efb88d4a77bd0ac55040f3c6c58b21c7041944776473ebdb32c25e4a4412856
- Provider: public anonymous Hugging Face ZeroGPU, Tencent Hunyuan3D-2.1.
- License: Tencent Hunyuan 3D 2.1 Community License; territory and distribution conditions require separate review. No commercial/public release is authorized by this experiment.
- Blender uses Ubuntu's free python3-numpy package exposed through /usr/lib/python3/dist-packages; Cycles denoising is disabled for distro compatibility.
- Both Z-up and Y-up camera hypotheses are rendered because the raw GLB has no explicit node rotation and the coordinate convention must be established empirically.
- Browser tests use Chromium SwiftShader with desktop and phone-size viewports. They are software-rendering smoke tests, not physical-device GPU/performance certification.

A valid GLB, high triangle count, successful browser load or attractive single view is not an art pass. The front concept cannot prove hidden anatomy. Do not promote this model to the owl-pet prototype or any of the 251-species production paths.


The Blender roundtrip GLBs were generated during inspection but removed from the permanent branch archive because each expanded to approximately 75.5 MB and duplicated the original source geometry. Their exact metrics and SHA-256 values remain recorded in the per-axis JSON; the original 16.97 MB source GLB, native renders, browser captures and original Run466 artifact ZIP remain archived.

## Independent geometry and visual verdict

The exact 16,967,144-byte source GLB (SHA-256 2efb88d4a77bd0ac55040f3c6c58b21c7041944776473ebdb32c25e4a4412856) contains 470,623 vertices and 943,200 triangles. Independent trimesh re-analysis found a non-watertight surface, 93 connected components (the largest contains 930,480 triangles), 47 degenerate faces, and inconsistent geometry fragments. The native mesh is Y-up: the unrotated Y-up Three.js browser captures show the bird upright; the Z-up camera/rotation was only a hypothesis and is not authoritative.

The 16 headless browser captures (desktop 1280×800 and phone-size 390×844) all created a WebGL2 context and reported GL error 0. This confirms load/draw smoke only. It does not measure FPS, memory, thermal load, battery, or a physical phone GPU. The source mesh remains 943,200 triangles, so it is not a mobile-ready asset.

Actual front/quarter/side/back Cycles views show a rough, adult-like feathered body with a distorted facial disc, weak eye definition, long exposed wing/tail structures, and no natural cream-white mesoptile down. The shape is not a suitable juvenile base without substantial independent sculpting. Verdict remains **ART_REJECTED / NO_RELEASE**.

The independent audit is in run467_glb_audit.json. The audit script in the original workflow lacked the optional graph backend required by trimesh.split(); this JSON was computed from the downloaded exact artifact in a separate local re-analysis. Do not claim the original CI audit step passed.

