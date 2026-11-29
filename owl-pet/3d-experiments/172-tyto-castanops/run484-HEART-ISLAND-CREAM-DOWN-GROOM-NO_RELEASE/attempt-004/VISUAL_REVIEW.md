# Run484 attempt-004 — visual review (REJECTED)

Review date: 2026-11-30 (Asia/Shanghai)
State: `ART_REJECTED / NO_RELEASE`
Source: immutable #172 juvenile reference, SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`

## What actually passed

- Blender 4.0.2 CPU Cycles exported a real textured GLB, 1,161,312 bytes.
- GLB SHA-256: `8ad1b69fe25143964138135229b43dce93f015b787865bb5d53a8de1c01d29c8`.
- 20 mesh objects; 20,976 vertices; 29,528 triangles.
- Continuous body: watertight, one connected component; zero degenerate faces and zero non-finite vertices.
- COLOR_0, UV, base-colour texture and PBR payload present.
- Mobile budgets passed: <50,000 triangles and <8 MiB.
- Chromium SwiftShader WebGL2 passed at 390×844 and 1280×800, four views and drag-orbit, zero GL errors and no console errors.

## Visual rejection

The four actual Cycles renders were opened and reviewed.

1. The body still reads as a tall, nearly rectangular cream block with flat crown/rump transitions, not a compact, softly rounded juvenile owl.
2. The facial disc is recognizable but its photographic edge is dirty and patch-like; dark feather remnants and uneven borders make it look pasted onto the body rather than integrated.
3. The side view exposes an overly protruding facial patch. Front/side transition is not sufficiently natural.
4. Down tufts read as sparse raised dots/stubble, not dense soft cream-white mesoptile fluff.
5. Feet and claws remain too exposed and visually heavy for the intended fluffy juvenile stage.
6. Back view is consistently cream, but the silhouette remains too blocky.

Technical success is not visual acceptance. This GLB must not be used as the electronic-pet deliverable or copied into the production prototype.

## Next experiment (attempt-005, not yet validated)

- Tighten the source heart mask and reduce face relief.
- Project the already heart-masked left atlas tile over the whole front hemisphere; route side/rear UVs to the uniform cream tile. This removes per-vertex UV cross-fading that distorted the facial disc.
- Crop the lower silhouette above the toes and increase crown/rump caps for a rounder body.
- Replace 3,000 longer four-sided tufts with 9,000 shorter, broader, closed three-sided tufts while preserving the 50k triangle budget.
- Re-run Blender four-view renders, GLB audit and SwiftShader phone/desktop WebGL2 checks; inspect all outputs before any acceptance.

## Limitations

SwiftShader is a software renderer, not a physical phone GPU. No real-device test has been performed. No paid endpoint or quota was used. The main branch, existing owl-pet prototype and 251-species production workflow were not modified.
