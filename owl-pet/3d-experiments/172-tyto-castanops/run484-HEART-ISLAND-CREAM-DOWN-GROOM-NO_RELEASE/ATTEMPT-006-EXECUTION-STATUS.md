# Run484 attempt-006 execution and visual checkpoint

Checked: 2026-11-30 09:38 Asia/Shanghai.

## Corrected execution is now verified

The earlier SDF NaN issue was fixed by clamping the sine profile. A subsequent dedicated workflow run completed all stages:

- GitHub Actions run: [46326818033](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46326818033)
- Prepare, CPU build, Blender export, GLB audit and browser WebGL2: all success.
- GLB: 1,833,852 bytes; SHA-256 `7ac0415b8eea2b134c36f0070703faf86e9d277f237d38dc2365637ba46792f7`.
- 30,176 vertices / 45,528 triangles; body one watertight component; UV, vertex colour and PBR texture present.
- Chromium SwiftShader WebGL2 passed 390×844 and 1280×800, four views and drag-orbit, no GL or console errors.

## Visual decision

**ART_REJECTED / NO_RELEASE.** The actual front, quarter, side and back renders were opened. The body still reads as a smooth pale egg, the heart disc looks pasted on, and the down fibres read as dark stubble. See `attempt-006/VISUAL_REVIEW.md`.

## Next

Attempt-007 is prepared as an independent iteration: full-front source photo projection on the continuous 3D body, a subtle cream side/rear atlas, broader overlapping down tufts, slight body narrowing and a restrained procedural PBR bump. No attempt-006 asset is overwritten.

The main owl-pet prototype, original concept and 251-species production pipeline remain unchanged. No paid generation service, credit or quota was used. SwiftShader is not a physical phone GPU test.
