# Run484 attempt-007 — visual review

Review date: 2026-11-30 (Asia/Shanghai)
Decision: **ART_REJECTED / NO_RELEASE**.

All four Blender Cycles renders were opened individually. The GLB is a genuine 3D textured mesh and all automated technical gates passed, but the appearance is not acceptable.

## Visual findings

- **Front:** the source photo is recognizable and the heart-shaped facial disc is readable, but opaque black background fragments remain around the projected cut-out. They create a hard, irregular black seam on both sides. The 2,400 broad three-sided tufts appear as bright triangular shards across the face and chest instead of soft down.
- **Quarter:** the photo-to-cream boundary is abrupt; the face/body texture reads as a cut-out attached to a cream shell. The shoulder and rump remain too boxy.
- **Side:** the photo projection collapses to a narrow strip, exposing a smooth, almost rectangular cream volume. The tufts read as isolated V-shaped flecks rather than a continuous soft coat.
- **Back:** the body is cream and continuous, but the repeated V-shaped tufts create a coarse patterned surface, not fine down. The crown still has a pointed transition and the feet remain too exposed.

The result is **not** a release candidate, despite the successful build and browser checks.

## Technical results (passed; not sufficient for acceptance)

- GLB: 1,530,420 bytes; SHA-256 `8cfb6ab00a256d7bec425ac84199eae7696b2817b07ed713891df5b579e0d906`.
- 21,776 vertices; 33,528 triangles; 20 mesh objects.
- Continuous body: watertight, one connected component; zero degenerate faces and zero non-finite vertices.
- UV, vertex colours and PBR base-colour texture present.
- Mobile budgets: under 50,000 triangles and 8 MiB.
- Chromium SwiftShader WebGL2 passed at 390×844 and 1280×800, four views plus drag-orbit, zero GL errors and zero console errors.
- SwiftShader is software rendering; no physical phone GPU test was performed.

## Attempt-008 changes

1. Remove disconnected opaque near-black background pixels outside the heart-face and foot protection zones before silhouette extraction and atlas creation. The previous edge-only flood fill removed zero pixels, so the isolated black rectangle contaminated both the atlas and body silhouette.
2. Shorten the top/bottom silhouette caps and preserve the source contour after background cleanup.
3. Generate only on side/rear surfaces; the front already has authentic down texture in the source photo.
4. Replace broad three-sided shards with 900 fine four-sided, curved, tapered fibres, lower contrast and shorter length.
5. Blend UV coordinates smoothly across the front-to-cream transition rather than switching atlas tiles at a hard threshold.
6. Reduce procedural bump strength and frequency to avoid coarse speckling.

No paid endpoint or credits were used. The main prototype, original #172 v3 reference, and 251-species production pipeline remain untouched.
