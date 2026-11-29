# Run482 — source-silhouette-conditioned juvenile sculpt

Status: IN PROGRESS / ART_UNAPPROVED / NO_RELEASE.

Isolated #172 experiment. Main, owl-pet/prototype/index.html and the 251-species concept-production workflow remain untouched.

## Prior-attempt review
- Run479 TripoSR CPU generated a real GLB but failed visually: chunky ridges, poor face orientation and disconnected geometry.
- Run480/481 generated a continuous SDF sculpt and four-sided-down experiments. Run481's four renders showed an egg-shaped body, a protruding heart plate, a featureless rear and sparse dark fibre marks. The EEVEE render step exited non-zero with EGL_BAD_MATCH after writing the GLB/renders, so audit/browser QA did not run.
- Run482 attempt-001 successfully built the source-alpha silhouette loft and 2,200 four-sided fibres, but Blender stopped at the Decimate modifier because the imported mesh datablock had multiple users. The pre-Blender body audit also showed the implicit volume was not watertight at its end caps.
- Attempt-002 fixes both issues: taper the silhouette to a closed cap inside the grid, keep the cap outside the noise displacement, fail early if the body is not one watertight component, copy Blender mesh data before applying modifiers, and derive eye/bill depths from the actual front-surface profile.

## Run482 method
The rightmost age-unknown mesoptile alpha silhouette in design/concepts/172-tyto-castanops-v3.png drives the front profile. Elliptical X/Z cross-sections provide true depth. The heart facial disc is a conformal colour/feather-edge region on the same continuous surface; no separate extruded plate. Surface-sampled curved down fibres and small anatomical details are exported to GLB.

## Acceptance
- Cream-white juvenile down and readable heart face.
- Coherent front, quarter, side and rear.
- True continuous 3D, no SVG or image plane.
- GLB <= 50,000 triangles and <= 8 MiB, with valid glTF colour or PBR texture payload.
- Three.js WebGL2 at 390x844 and 1280x800, four views plus drag orbit.
- SwiftShader is compatibility evidence only; physical phone GPU remains untested.
- Any visual miss stays ART_REJECTED / NO_RELEASE; no production promotion.
No paid generation service or quota is used.
