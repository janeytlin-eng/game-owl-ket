# Run484 attempt-010 — clean cutout / rounded source contour

State: IN PROGRESS / ART_UNAPPROVED / NO_RELEASE.

This attempt follows the build failure of attempt-009. It uses the same immutable rightmost #172 v3 juvenile reference (SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`).

## Findings driving this attempt

Attempt-009 failed the SDF watertight check before Blender export. The atlas also still contained black opaque canvas fragments because the heart protection mask covered part of the background above the face and the foot protection region extended too far right. Exact source-contour alignment caused the mesh to become one connected but non-watertight component.

See [attempt-009 build review](../attempt-009/BUILD_REVIEW.md).

## Attempt-010 changes

- Remove near-black opaque pixels outside a compact face-interior and narrow foot/claw protection region.
- Use a more inclusive background threshold so black canvas fragments cannot contaminate the photo atlas or silhouette.
- Blend 82% of the cleaned source contour with 18% analytic rounding and use 85% of the measured centreline to retain closed SDF topology.
- Keep 1,500 fine four-sided curved cream fibres on the side/rear only.
- Preserve BMesh cleanup before GLB export and the strict independent audit; add boundary-edge/Euler diagnostics to topology errors.
- Correct all attempt metadata and archive the full run independently.

## Acceptance gates

- Genuine textured 3D GLB, not a plane, SVG or geometric mock-up.
- Cream-white down, integrated heart face, two eyes and bill.
- Compact juvenile proportions with coherent quarter/side/back.
- One watertight connected body; valid UV/PBR; zero degenerate/non-finite geometry.
- <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800; four views and drag-orbit.
- Review all four Cycles renders before release.
- SwiftShader is not a physical phone GPU test; no paid endpoint or credits.
