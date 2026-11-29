# Run484 — heart-island cream down juvenile

Status: IN PROGRESS / ART_UNAPPROVED / NO_RELEASE.

This is a new isolated experiment branch derived from the Run483 research branch. It does not modify `main`, `owl-pet/prototype`, the 251-species production workflow, or the original #172 v3 concept image.

## Baseline and reason for a new experiment

- Re-read the #172 v3 boundary and Run480/482/483 records before changing the method.
- Run483 attempt-005 produced a real GLB (1,837,280 bytes; 31,528 triangles; one watertight body component; UV + PBR texture) and passed scripted WebGL2 rendering at 390×844 and 1280×800. However, the actual screenshots show a broad egg-like body, dark/tan side contamination, prickly sparse down and oversized exposed feet. It is not a visual pass.
- Run483 attempts 7–8 failed the topology gate with two disconnected components. The extra ellipsoidal wing lobes and seed-dependent surface noise were the likely causes.
- The immutable reference is the rightmost age-unknown mesoptile in the existing #172 v3 concept, SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`.

## Run484 changes

1. Build the body from the source alpha silhouette only; remove the extra detached wing ellipsoids that widened Run483 and destabilised connectivity.
2. Make the body more upright and slightly shallower, with a fuller head and a restrained shoulder transition.
3. Project only the heart-shaped facial disc from the reference onto the front surface. All other front, side and rear surfaces use warm ivory; this prevents dark background/side pixels from wrapping around the coat.
4. Raise the body base colour toward cream ivory and increase soft sheen/subsurface response.
5. Replace sparse long spikes with 11,000 shorter, broader, lower-angle three-sided mesoptile tufts; shorten and soften the feet.
6. Remove seed-sensitive high-amplitude surface noise and reject any detached component larger than 0.1% of the mesh.

## Acceptance gates

- Genuine continuous 3D GLB; no image plane or SVG.
- Readable heart-shaped face, two eyes and beak; creamy ivory coat.
- Upright juvenile silhouette and consistent quarter/side/rear.
- Watertight single body; valid UV/PBR payload; no degenerate or non-finite geometry.
- Target <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800, four views and drag-orbit.
- SwiftShader compatibility is not a physical phone GPU test.
- Visual review remains mandatory even if every automated gate passes.
- No paid generation endpoint, credits or quota.


## 2026-11-30 — attempt-005 rejected; attempt-006 started

Attempt-005 produced a real 2.10 MB PBR GLB (47,528 triangles), passed watertight-body, UV/PBR and SwiftShader WebGL2 checks at 390×844/1280×800, but failed visual review: cylindrical/blocky body, jagged face edge, dot-like down and exposed feet. See `attempt-005/VISUAL_REVIEW.md`. Attempt-006 uses a rounded ellipsoid blend, smaller heart mask, curved tapered fibres, cream fibre atlas and shorter feet. All work remains on this isolated branch; no production prototype or 251-species assets changed.
