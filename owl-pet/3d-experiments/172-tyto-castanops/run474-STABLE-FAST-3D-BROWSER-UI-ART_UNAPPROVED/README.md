# Run474 — Stable Fast 3D through the public browser UI

Research-only sample. **ART_UNAPPROVED / NO_RELEASE** pending independent visual and license review.

- Provider: public Hugging Face stabilityai/stable-fast-3d Space, advertised as running on free ZeroGPU.
- Method: actual Playwright browser interaction with the Space's UI, not the Gradio Client API. This preserves the app's hidden button and State transitions that were omitted from its public API schema in Run472/473.
- Model: Stable Fast 3D, which produces a UV-unwrapped textured GLB.
- Input: the rightmost #172 v3 chick crop with its existing alpha channel.
- The browser attempts the native-topology default (no remesh, default 1024 texture); renders and WebGL checks run only if a GLB is actually captured.
- Browser phone viewport is software-emulated Chromium/SwiftShader, not physical mobile GPU/FPS/memory/thermal certification.
- Stability AI Community License: commercial use is available subject to registration/attribution requirements and the USD 1,000,000 annual-revenue threshold; above that threshold an Enterprise License is required. Verify actual licensee/entity eligibility and obligations before release.
- No paid endpoint, credits, token, subscription, or account used.

This is a single-view reconstruction. Side/back anatomy is inferred, not scientifically validated. This archive is isolated from main, the live owl-pet prototype, source concept images, and the 251-species production pipeline.
