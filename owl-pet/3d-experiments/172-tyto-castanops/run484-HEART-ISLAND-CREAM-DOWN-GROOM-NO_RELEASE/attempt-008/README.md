# Run484 attempt-008 — clean silhouette / soft side-rear down

State: ART_REJECTED / TECHNICAL_GATE_FAILED / NO_RELEASE (four-view review archived).

This attempt follows the actual four-view rejection of attempt-007. It reuses the immutable rightmost #172 v3 juvenile reference (SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`) and changes the cutout cleanup, body silhouette, UV transition and groom.

## Findings driving this attempt

Attempt-007 produced a genuine 1.53 MB GLB with 33,528 triangles, one watertight body, UV/PBR payload and passing SwiftShader WebGL2 checks at 390×844 and 1280×800. Visual review rejected it: disconnected opaque black background fragments survived edge flood-fill, the body silhouette inherited their width, the atlas showed black rectangles, and 2,400 broad three-sided tufts looked like white shards on the front and V-shaped flecks on the back.

See [attempt-007 visual review](../attempt-007/VISUAL_REVIEW.md).

## Attempt-008 changes

- Remove isolated near-black background pixels outside protected face and foot regions before both silhouette extraction and atlas generation.
- Shorten the silhouette caps so the cleaned crown and rump round sooner.
- Preserve the real source photo on the front, with a smooth UV blend into cream on the sides.
- Keep the front clear of added geometry; the source photo already contains natural down.
- Add 900 small four-sided curved tapered cream fibres to the side/rear only, with lower contrast and reduced protrusion.
- Reduce procedural bump strength/frequency to avoid coarse speckling.

## Acceptance gates

- Genuine textured 3D GLB, not a plane, SVG or geometric mock-up.
- Cream-white down, clear integrated heart face, two eyes and bill.
- Compact upright juvenile proportions; coherent quarter/side/back.
- One watertight connected body; valid UV/PBR; no degenerate/non-finite geometry.
- <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800; four views and drag-orbit.
- Review all four Cycles renders before release.
- SwiftShader is not a physical phone GPU test; no paid endpoint or credits.
