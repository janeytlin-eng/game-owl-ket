# Run480 attempt-004 — actual visual and technical review

Date: 2026-11-30
Branch: research/owl172-run480b-native-sculpt-clean
State: ART_REJECTED / NO_RELEASE

## Source and target
The exact Run479 cutout was reused unchanged. It is the rightmost age-unknown mesoptile in owl-pet/design/concepts/172-tyto-castanops-v3.png: cream-white thick down, developed heart-shaped facial disc, compact body, short visible feet, concealed tail.

## Actual image review
Four committed Blender renders were opened:
- renders/front.png: heart reads, but the continuous dark-buff rim and large circular sockets resemble decorative eyewear. Body is too tall and too smooth; 750 sparse filaments read as isolated white wire-like flecks.
- renders/quarter.png: 3D volume is present, but face/body proportions remain stylized and the groom is sparse.
- renders/side.png: camera is rolled by about 90 degrees; feet appear at the right edge. This is a camera basis/roll defect, not evidence that the body mesh is sideways.
- renders/back.png: one continuous body volume, but too featureless; top is too dark from lighting.

## Technical evidence
- GLB: 1,367,112 bytes; SHA-256 a77721ea934323fa1f25d7da24f2bb69f4b474087e931e50a4c7afdda6e2dea2.
- 47,744 triangles, 27,744 vertices, 30 geometry objects.
- Largest body object is watertight.
- Audit saw 0 vertex-colour meshes and 28 UV meshes; it failed because it incorrectly required vertex colours even though Blender had emitted UV texture visuals. Browser WebGL2 stage was skipped.
- Run480 workflow run 46285862075 failed at the audit step; later draft-PR run 46286178206 was action_required and did not execute the job.

## Run481 corrective experiment
Widen/shorten the chick, reduce the heart and eyes, use denser downward-biased tapered filaments, reduce lighting/exposure, shorten exposed feet, build side camera basis explicitly, and validate vertex-colour OR actual UV/PBR texture payload. Keep attempt-004 immutable.
