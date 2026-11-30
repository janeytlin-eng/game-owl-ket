# Run484 attempt-006 — visual review

Review date: 2026-11-30 (Asia/Shanghai)
Decision: **ART_REJECTED / NO_RELEASE**.

All four archived Blender Cycles images were opened individually.

## Visual findings

- **Front:** the body still reads as a nearly spherical puffball rather than an upright juvenile with a softly differentiated crown, shoulders and belly. The crown is too pointed. The heart face is recognizable, but it reads as a pasted photo island; a dark jagged seam remains at the upper-right rim.
- **Quarter:** the facial disc does not sit convincingly in the skull volume. The body has little head/shoulder/torso articulation.
- **Side:** the body is a narrow oval slab and the facial disc collapses to a thin edge. The profile does not communicate a soft, dimensional face disc.
- **Back:** cream colour is consistent, but the down is still sparse speckled stubble, not dense soft juvenile fluff.
- **Feet:** smaller than in the source reference, but acceptable as a secondary detail for this pass.

The 3,600 fibres are individually real geometry, but their 0.022–0.030-unit length and 0.0030–0.0040 width produce a dotted/stubbly visual texture at the 640px review size.

## Technical evidence (passed; not sufficient for visual acceptance)

- GLB: 1,833,852 bytes; SHA-256 `7ac0415b8eea2b134c36f0070703faf86e9d277f237d38dc2365637ba46792f7`.
- 30,176 vertices; 45,528 triangles; 20 mesh objects.
- Continuous body is watertight and one connected component; zero degenerate faces and zero non-finite vertices.
- UV, vertex colours and PBR base-colour texture are present.
- Three.js Chromium SwiftShader WebGL2 passed at 390×844 and 1280×800, four views and drag-orbit, zero GL errors and console errors.
- Physical phone GPU remains untested.

## Next iteration

Run485 attempt-007 changes the body to a rounded head/torso profile, integrates a raised heart rim and recessed face into the continuous SDF, replaces the photographic cutout boundary with a feather-blended procedural rim, lets down fibres reach the outer heart edge, and increases fibre length/width while keeping the mobile triangle budget.
