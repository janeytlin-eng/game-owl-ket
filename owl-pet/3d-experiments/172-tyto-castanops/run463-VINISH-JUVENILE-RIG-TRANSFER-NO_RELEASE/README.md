# Run463 — rig-driven juvenile transfer: dependency failure, no model produced

<badge>ART_REJECTED / NO_RELEASE</badge>

Run463 successfully recovered the licensed adult Barn Owl donor and the pinned owner reference crop, but **did not produce either juvenile GLB**. It is retained as a failed, independently archived experiment; it is not a visual sample.

## Verified inputs

- Donor: “Barn Owl” by vinish.dev, CC BY 4.0; 2,601,496 bytes; SHA-256 `1cda789a86924a707cd884bf1947aeb0f181ae4f339d48620c4226e750dc556c`.
- Donor mesh audit: 52,276 triangles, 52-joint skin, six animations, seven material slots.
- Owner crop: `rightmost_baby_owl_512_rgba.png`, 243,910 bytes; Git blob SHA-1 `d8a969a3fe0d9a7955196e4cd8f4327cd20f8534`; SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`.
- Both donor-artifact recovery and pinned-reference download returned exit code 0.

## Failure

Blender 4.0.2 started the script but raised:

`ModuleNotFoundError: No module named 'numpy'`

The workflow had installed NumPy into the GitHub runner's system Python 3.11, while Blender 4.0.2 uses its own bundled Python. The Blender process nevertheless returned exit code 0, so the first workflow's exit-code-only check falsely looked successful. The subsequent independent audit correctly marked both `juvenile-v1.glb` and `juvenile-v2.glb` unavailable; browser QA was skipped.

No juvenile mesh, Cycles render, or browser screenshot was generated. This run is not a release candidate.

## Corrective action

Run464 installs NumPy into a dedicated temporary site directory using Blender's own Python, exposes it through `PYTHONPATH`, and checks for both GLB files plus `blender-transfer-metrics.json` before continuing. Run464 writes to a separate archive folder, preserving this failed attempt.

No paid generation or credits were used. No main-branch species production workflow, 251-species assets, or live prototype was changed.
