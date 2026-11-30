# Run485 — sculpted juvenile / feather-blended heart / soft ivory down

State: **IN PROGRESS / ART_UNAPPROVED / NO_RELEASE**.

This is an isolated continuation of #172 *Tyto castanops* v3. It does not replace the main owl-pet prototype, the original concept art, or the 251-species production pipeline.

## Baseline inspected

Run484 attempt-006 produced a genuine textured GLB and passed its automated topology and WebGL2 checks, but its four Blender renders were visually rejected. The body read as a near-spherical puffball with a pointed crown; the face remained a pasted-on photo island with a dark jagged upper-right seam; the down still read as sparse stubble. The side view exposed only a thin edge of the facial disc.

See [attempt-006 visual review](attempt-006-VISUAL_REVIEW.md) and the archived [front](https://github.com/janeytlin-eng/game-owl-ket/blob/research/owl172-run484-heart-island-cream-down/owl-pet/3d-experiments/172-tyto-castanops/run484-HEART-ISLAND-CREAM-DOWN-GROOM-NO_RELEASE/attempt-006/renders/front.png), [quarter](https://github.com/janeytlin-eng/game-owl-ket/blob/research/owl172-run484-heart-island-cream-down/owl-pet/3d-experiments/172-tyto-castanops/run484-HEART-ISLAND-CREAM-DOWN-GROOM-NO_RELEASE/attempt-006/renders/quarter.png), [side](https://github.com/janeytlin-eng/game-owl-ket/blob/research/owl172-run484-heart-island-cream-down/owl-pet/3d-experiments/172-tyto-castanops/run484-HEART-ISLAND-CREAM-DOWN-GROOM-NO_RELEASE/attempt-006/renders/side.png) and [back](https://github.com/janeytlin-eng/game-owl-ket/blob/research/owl172-run484-heart-island-cream-down/owl-pet/3d-experiments/172-tyto-castanops/run484-HEART-ISLAND-CREAM-DOWN-GROOM-NO_RELEASE/attempt-006/renders/back.png) renders.

## Attempt-007 changes

1. Replace the symmetric single-profile puffball with a broader rounded crown, subtly separated head/shoulder/belly volume lobes and a gentle neck taper, all in one continuous SDF body.
2. Sculpt the heart facial disc into the same SDF: shallow inner bowl, raised soft rim, recessed eyes and raised bill.
3. Replace the irregular photographic cutout boundary with a smooth signed-distance heart mask, a low-contrast procedural warm rim and tangent feather strokes. The original reference photo is retained as the immutable source for eyes, bill and facial interior.
4. Let ivory down fibres reach the outer facial rim instead of leaving a rectangular bare patch.
5. Increase down from 3,600 short fibres to 4,200 longer, wider, curved fibres, with a softer outward/downward lay and lighter ivory vertex colours.
6. Add restrained side wing/feather-tract relief directly to the continuous body, not as detached geometry.
7. Reduce the body LOD to 6,500 faces so the 4,200-fibre groom remains within the 50,000-triangle mobile budget.

## Reproducible free toolchain

GitHub Actions CPU runner, Blender 4.0.2, NumPy, SciPy, scikit-image, Pillow, Trimesh, Three.js and Playwright/Chromium SwiftShader. No paid model endpoint, GPU credit or quota is used.

## Acceptance gates

- Genuine continuous textured 3D GLB; no SVG or flat image plane.
- Cream-white fluffy coat; integrated readable heart facial disc, eyes and bill.
- Juvenile upright head/torso proportion, not a spherical ball.
- Coherent quarter/side/back silhouette and facial-disc depth.
- Single watertight body; valid UV/PBR; no degenerate or non-finite geometry.
- <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800, four views and drag-orbit.
- All four Blender renders opened and visually reviewed. Automated success is not visual acceptance.
- SwiftShader is not a physical phone GPU test.

Do not release or copy into the production prototype until the visual review passes.
