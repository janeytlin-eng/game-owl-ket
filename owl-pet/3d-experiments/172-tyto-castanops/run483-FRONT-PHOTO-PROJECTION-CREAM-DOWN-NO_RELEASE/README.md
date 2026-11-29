# Run483 — source-photo projected face + cream-white mesoptile coat

Status: IN PROGRESS / ART_UNAPPROVED / NO_RELEASE.

Isolated research branch. Main, owl-pet/prototype/index.html, the 251-species production workflow and original concept image are untouched.

## Checked before this attempt
- Read owl-pet/AGENTS.md, README.md, STATUS.md, the #172 v3 research boundary and the current prototype.
- The production prototype is still the unrelated cat canvas pet; it is not being replaced.
- Run482 attempt-002 produced a valid 1.606 MB continuous-body GLB (47,464 triangles, one watertight body component, PBR vertex colour) and four Cycles renders. The actual images show a plump cream egg silhouette, barely readable face, no wing/shoulder definition and a blank rear with sparse prickly fibres. Browser QA timed out before the GLB request.
- Run483 attempt-001 completed the source silhouette build: 56,208 body vertices, 112,412 body triangles, one watertight component, plus 3,000 short fibres. Blender stopped before export because Blender 4.0.2 uses the enum `AgX - Medium High Contrast`, not `Medium High Contrast`. Visual inspection of the atlas also exposed a border-connected black background patch; attempt-002 removes border-connected near-black background pixels before both silhouette and atlas generation.
- The source is the rightmost age-unknown mesoptile from the existing v3 concept. It has a clearly developed heart mask and real eye/beak detail. No exact age or unseen rear plumage is inferred.

## New experiment
1. Retain a true continuous 3D silhouette loft with elliptical depth.
2. Project the actual source photograph onto the front hemisphere of the 3D surface using a packed GLB texture atlas; the rear hemisphere maps to warm cream. This is surface texture on a real mesh, not an image plane.
3. Preserve the source heart mask and eyes; remove the misaligned manually placed eyes from Run482.
4. Reduce the length and width of the curved down fibres, increase strand count within a strict mobile triangle budget, and keep the facial area clear.
5. Repair browser QA so the waitForFunction options are passed in the correct argument slot and JavaScript/WebGL startup errors are captured instead of hidden by a timeout.

## Acceptance
- Cream-white soft down; source-aligned, readable heart mask and eyes.
- Juvenile silhouette; coherent quarter, side and rear.
- Genuine GLB with UV texture, continuous watertight body and no image plane.
- <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390x844 and 1280x800, four views and drag orbit.
- SwiftShader is compatibility evidence, not a physical phone GPU test.
- Any visual miss remains ART_REJECTED / NO_RELEASE. No production promotion.
- No paid generation endpoint or quota.
