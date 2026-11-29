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
