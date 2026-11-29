# Run485 — heart-face atlas repair and soft mesoptile groom

Status: IN PROGRESS / ART_UNAPPROVED / NO_RELEASE.

This experiment is isolated on `research/owl172-run485-heart-face-atlas-repair`, branched from the archived Run484 research result. Run484's original files and commit remain unchanged.

## What visual review found in Run484 attempt-001

- A real GLB was exported (2,251,352 bytes; 42,028 triangles; one watertight body component) and loaded by Three.js WebGL2 at 390×844 and 1280×800.
- The four actual Cycles renders were opened. The face is completely absent: the 1024×512 atlas is visually uniform cream despite a non-empty heart mask. The body reads as a tall pointed egg, not a round-headed juvenile. The down reads as dark speckling/short spikes.
- This is a visual rejection, not a release candidate. Automated GLB/WebGL success did not catch the missing facial image.

## Run485 changes

1. Remove source-alpha multiplication from the facial-disc atlas composite. The face is inside the bird silhouette; the heart mask is the intended coverage. Add hard QC gates for heart-core RGB variance and dark eye/rim pixels, plus a post-composite atlas test. A blank atlas must fail before Blender.
2. Determine front-facing UV projection from the actual negative-Z surface depth rather than relying on imported vertex-normal orientation.
3. Round the crown by reducing endpoint taper and increase integrated head fullness; soften the neck transition.
4. Strengthen the heart rim, eye recesses and bill relief in the continuous SDF body.
5. Replace the single-triangle needle tufts with 2,600 broader, short, curved four-sided tufts using two rings and a tapered tip. This trades excessive speckle for softer down clumps while retaining the 50k mobile triangle ceiling.

## Acceptance

- Face atlas QC must prove the eyes and heart rim are present before export.
- Open and inspect front, quarter, side and back Cycles renders; face must read as a heart-shaped barn-owl disc, not a flat card.
- One watertight body, no detached geometry, valid UV/PBR GLB, <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800 with four views and drag orbit.
- SwiftShader is only a browser compatibility test, not a physical phone GPU test.
- No paid generation endpoints, credits or quotas.
- Do not alter main, the existing owl-pet prototype, the original #172 v3 image, or the 251-species production process.
