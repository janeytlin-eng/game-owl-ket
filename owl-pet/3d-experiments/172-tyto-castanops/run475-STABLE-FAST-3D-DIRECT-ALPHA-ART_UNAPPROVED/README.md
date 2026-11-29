# Run475 — Stable Fast 3D direct alpha-preserving endpoint

Research-only. ART_UNAPPROVED / NO_RELEASE until visual, technical and license gates pass.

- Provider: public Hugging Face Space stabilityai/stable-fast-3d, advertised as free ZeroGPU.
- New route: call the public /lambda File to LitModel3D endpoint directly, once.
- Why: Runs472–474 repeatedly entered the failing /requires_bg_remove and /run_button callback path even though the source already carries alpha. Run475 bypasses those callbacks rather than retrying them.
- Input: pinned rightmost #172 v3 chick crop; SHA-256 is recorded and checked before submission.
- If a GLB is returned, Blender renders front/quarter/side/back and records mesh/material/UV metrics; Three.js checks WebGL2 on desktop and 390×844 phone-size emulation.
- SwiftShader is software rendering, not physical mobile GPU/FPS/memory/thermal certification.
- Stability AI Community License applies. Registration, attribution and entity revenue eligibility must be verified before any release.
- No paid endpoint, credits, token, subscription or account is used.

Single-view reconstruction cannot prove hidden-side anatomy. This archive is isolated from main, the live owl-pet prototype, source concept art and the 251-species production pipeline.
