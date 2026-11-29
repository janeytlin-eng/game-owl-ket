# Run472 — Stable Fast 3D UV-textured single-image reconstruction

Research-only sample. **ART_UNAPPROVED / NO_RELEASE** pending independent visual and license review.

- Provider: public Hugging Face stabilityai/stable-fast-3d Space, currently advertised as running on free ZeroGPU.
- Model: Stable Fast 3D, producing a UV-unwrapped textured GLB from the rightmost #172 v3 chick crop.
- Input preserves the transparent alpha channel; no second background-removal pass is requested.
- Two actual variants are attempted: native topology and triangle remesh targeted at 20,000 vertices.
- Blender renders and Three.js WebGL2 desktop/phone-size screenshots are produced only if GLB files are retrieved.
- The browser's phone viewport is software-emulated Chromium/SwiftShader, not physical-device GPU, FPS, memory or thermal certification.
- Stability AI Community License: commercial use is available subject to its registration/attribution requirements and USD 1,000,000 annual-revenue threshold; above that threshold an Enterprise License is required. Verify the actual licensee/entity and attribution obligations before any release.
- No paid endpoint, credits, token, subscription, or account was used. Public ZeroGPU queue availability is not guaranteed.

This is a single-view reconstruction. Side/back anatomy is inferred and must not be represented as scientifically validated. This archive is isolated from the live owl-pet prototype, original concept assets, main branch, and the 251-species production pipeline.
