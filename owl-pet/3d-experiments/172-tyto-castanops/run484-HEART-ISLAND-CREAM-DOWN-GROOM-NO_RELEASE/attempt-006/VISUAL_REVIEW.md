# Run484 attempt-006 — visual review

Review date: 2026-11-30 (Asia/Shanghai).
Decision: **ART_REJECTED / NO_RELEASE**.

The corrected attempt-006 pipeline did run successfully (GitHub Actions run 46326818033). The GLB, topology/PBR audit and browser test are real and archived; this review rejects the visual result, not the execution.

## Actual four-view review

Opened the archived Cycles renders individually:

- **Front:** the continuous body is rounder than attempt-005, but reads as a pale egg/ball rather than a fluffy barn-owl chick. The facial disc is recognizable and broadly heart-shaped, but still looks like a separate photographic patch. Its dark irregular rim is too prominent.
- **Quarter:** the facial texture appears attached to the front of a nearly featureless cream volume. The source's natural body down texture is absent, so the character loses the soft, feathered look.
- **Side:** the face disc projects as a narrow raised edge; the body is a smooth oval with little shoulder or rump articulation. The silhouette is coherent but not convincingly bird-like.
- **Back:** cream colour is consistent, but the down reads as short dark pinpricks/stubble rather than a continuous soft coat. The body is still too spherical and the toes are visibly exposed.

## Technical results (passed; not sufficient for acceptance)

- GLB: 1,833,852 bytes; SHA-256 `7ac0415b8eea2b134c36f0070703faf86e9d277f237d38dc2365637ba46792f7`.
- 30,176 vertices; 45,528 triangles; 20 mesh objects.
- Main body: one watertight connected component; zero degenerate faces and zero non-finite vertices.
- UV, vertex colour, base-colour texture and PBR payload present.
- Under 50,000 triangles and 8 MiB.
- Chromium SwiftShader WebGL2 passed at 390×844 and 1280×800, four views plus drag-orbit, zero GL errors and zero console errors.
- SwiftShader is software rendering; no physical phone GPU test was performed.

## Attempt-007 direction

1. Use the complete transparent juvenile cut-out as the front texture on the actual continuous 3D body, while mapping side/rear surfaces to a subtle cream fibre atlas. This restores real body down texture and lets the heart disc read as part of the same image.
2. Preserve the measured source silhouette more strongly and narrow the body slightly to recover the chick's upright juvenile proportion.
3. Replace 3,600 needle-thin fibres with 2,400 broader, overlapping, pale down tufts; add a restrained procedural micro-bump instead of dark pinprick geometry.
4. Lighten the feet and claws and warm the render environment.
5. Repeat four-view Cycles review, GLB/PBR/topology/mobile budget audit and WebGL2 at phone/desktop viewports.

Attempt-006 is preserved unchanged. No production asset was modified and no paid service was used.
