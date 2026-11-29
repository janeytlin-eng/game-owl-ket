# Run484 attempt-005 — visual review

Review date: 2026-11-30 (Asia/Shanghai)
Decision: **ART_REJECTED / NO_RELEASE**

## Actual four-view review

The archived Blender Cycles renders were opened individually: `front.png`, `quarter.png`, `side.png`, and `back.png`.

- **Front:** the torso still reads as a tall, almost cylindrical rectangular block. The crown ends in a pointed/flat transition and the lower silhouette is too planar. The facial disc is recognizable, but its edge is jagged and patch-like; a dark irregular seam remains around the upper-right rim. It does not yet read as naturally integrated into the down.
- **Quarter:** the face texture appears pasted onto the front surface, and the torso does not gain convincing head/shoulder/rump volume.
- **Side:** the body is a narrow vertical slab with a nearly straight profile; the facial disc collapses to a thin edge. The feet are still too exposed and long.
- **Back:** the cream color is consistent, but the silhouette is still too box-like and the down reads as fine speckled stubble rather than dense soft fluff.

The 9,000 short closed triangular tufts reduced long spikes but produced visible dots. This is not the requested soft, creamy juvenile owl.

## Technical results (passed, not sufficient for acceptance)

- GLB: 2,104,884 bytes; SHA-256 `c7beeab337d2e146103d885b620955f11091a8f0e58136d4c3dbb4b485fb1c6f`.
- 41,976 total vertices; 47,528 triangles; 20 mesh objects.
- Continuous body: watertight, one connected component; zero degenerate faces and zero non-finite vertices.
- UV, vertex-color and PBR base-colour texture payload present.
- Mobile budgets: under 50,000 triangles and 8 MiB.
- Chromium SwiftShader WebGL2 passed at 390×844 and 1280×800, four views plus drag-orbit, zero GL errors and zero console errors.
- SwiftShader is a software renderer; no physical phone GPU test has been performed.

The corrected attempt-005 workflow metadata now consistently reports attempt 5. All pipeline stages passed, but visual acceptance failed. Do not copy this GLB into the production prototype.

## Attempt-006 direction

1. Blend the source alpha contour with an analytic rounded juvenile ellipsoid profile to eliminate the cylindrical torso; reduce vertical stretch and increase front-to-back volume.
2. Inset the heart photo mask and reduce relief so the face edge integrates more naturally.
3. Replace dot-like tufts with fewer, longer, tapered, gently curved three-sided fibres, and use vertex colours plus a fine cream fibre atlas.
4. Shorten and partially hide the feet.
5. Re-run Blender four-view renders, GLB topology/PBR/mobile-budget audit, and SwiftShader WebGL2 tests. Review all four images before any release decision.

No paid service was used. Main prototype, original #172 concept, and 251-species production assets remain untouched.
