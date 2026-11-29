# Run482 — source-silhouette-conditioned juvenile sculpt

Status: IN PROGRESS / ART_UNAPPROVED / NO_RELEASE.

This isolated #172 experiment does not modify main, owl-pet/prototype/index.html, or the 251-species concept-production workflow.

## Prior attempts
- Run479 TripoSR CPU produced a real GLB but failed visually: chunky ridges, poor face orientation and disconnected geometry.
- Run480/481 produced a continuous CPU implicit sculpt, tapered surface filaments and a 1.65 MB GLB. Four actual renders showed an egg-shaped silhouette, a heart plate protruding in side view, a featureless back and sparse dark fibre marks. Run481's EEVEE step exited non-zero with EGL_BAD_MATCH after producing its GLB/renders, so audit and browser QA were skipped.
- Run482 changes to CPU Cycles, disables denoising, and fixes the face to the same continuous surface as the body.

## New method
Use the alpha silhouette of the rightmost age-unknown mesoptile in design/concepts/172-tyto-castanops-v3.png to define the front profile, then create rounded elliptical depth cross-sections. The heart-shaped facial disc is a conformal colour/edge region on the body surface, not an extruded plate. Add small recessed eyes, a short hooked bill, short supported feet and curved four-sided mesoptile fibres.

## Acceptance
- True continuous 3D body, no SVG or image plane.
- Cream-white down, readable conformal heart face, juvenile proportions.
- Coherent quarter, side and rear views.
- GLB <= 50,000 triangles and <= 8 MiB; valid glTF vertex colour or base-colour texture.
- Three.js WebGL2 at 390x844 and 1280x800, four views plus drag orbit.
- SwiftShader is compatibility evidence, not a physical phone GPU test.
- Any visual miss remains ART_REJECTED / NO_RELEASE. No production promotion.

No paid generation service or quota is used.
