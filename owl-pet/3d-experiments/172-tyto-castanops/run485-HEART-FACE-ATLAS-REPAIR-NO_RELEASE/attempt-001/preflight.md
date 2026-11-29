# Run485 attempt-001 preflight checkpoint

Created after reviewing the complete Run484 attempt-001 output.

## Run484 visual rejection

The archived Run484 GLB was technically valid (2,251,352 bytes, 42,028 triangles, one watertight body component, UV/PBR texture, browser WebGL2 compatibility at 390×844 and 1280×800). However, the actual front/quarter/side/back Cycles renders and atlas were opened. The atlas is visually uniform cream; no face, eyes or beak appear. The body is a pointed egg rather than a rounded juvenile. The short down appears as dark speckling/spikes. Do not release Run484.

## Run485 preflight

- Immutable source: #172 v3 right-side juvenile PNG, SHA-256 e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8.
- New isolated branch: research/owl172-run485-heart-face-atlas-repair.
- Pipeline: CPU-only Python + Blender Cycles + Trimesh + Three.js/Playwright; no paid endpoint.
- Fixes: face atlas uses analytic heart coverage without source-alpha multiplication; hard RGB/dark-pixel checks reject blank atlases; front UV projection uses negative-Z surface depth; rounder crown/full head; stronger facial relief; fewer broader curved down tufts.
- Required evidence: atlas with visible heart rim/eyes/beak, four actual Cycles views, valid GLB, <=50k triangles, <=8 MiB, Three.js WebGL2 at 390×844 and 1280×800 with orbit.
- Physical phone GPU remains a separate untested gate.

## Execution state at checkpoint

The workflow definition and all scripts are committed to the isolated branch. No Run485 attempt-001 status, build log, GLB or render files were visible at this checkpoint. This is a trigger/execution wait, not a successful generation claim.
