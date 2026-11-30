# Run484 attempt-009 — exact source silhouette / soft cream mesoptile

State: BUILD_REJECTED / NO_RELEASE (non-watertight body; failure archived).

This attempt follows the actual four-view review and audit failure of attempt-008. It uses the same immutable rightmost #172 v3 juvenile reference (SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`).

## Findings driving this attempt

Attempt-008 produced a genuine 1.30 MB GLB with 29,328 triangles, one watertight body, UV/PBR payload and a complete four-view Cycles render set. The audit rejected one degenerate face, so browser QA did not run. Visual review also rejected the result: black opaque canvas fragments survived the overly broad protection zones, the body was wider than the source silhouette, the crown remained pointed, and 900 side/rear fibres were too sparse to read as soft down.

See [attempt-008 visual review](../attempt-008/VISUAL_REVIEW.md).

## Attempt-009 changes

- Protect only the true heart-shaped facial disc and the small foot/claw region when removing near-black background pixels.
- Align the body silhouette width and centreline almost exactly to the cleaned source alpha, eliminating the broad white halo around the photo projection.
- Increase side/rear fine four-sided curved fibres to 1,500, with restrained cream tones and no front-face geometry.
- Use Blender BMesh to remove zero-area mesh faces created by decimation/curve conversion before export; the independent GLB audit remains strict.
- Correct attempt metadata and preserve each attempt's files separately.

## Acceptance gates

- Genuine textured 3D GLB, not a plane, SVG or geometric mock-up.
- Cream-white down, integrated heart face, two eyes and bill.
- Compact juvenile proportions with coherent quarter/side/back.
- One watertight connected body; valid UV/PBR; zero degenerate/non-finite geometry.
- <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800; four views and drag-orbit.
- Review all four Cycles renders before release.
- SwiftShader is not a physical phone GPU test; no paid endpoint or credits.
