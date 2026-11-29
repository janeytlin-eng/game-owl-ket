# Run480 — original SDF sculpt + native soft-down groom

Status: **IN PROGRESS / ART_UNAPPROVED / NO_RELEASE**.

Latest continuation: Run480 attempt-004 is preserved as a failed visual/technical baseline; Run481 is the next isolated iteration. No model is approved or released.

This experiment is isolated from the 251-species concept-production workflow and from `owl-pet/prototype/index.html`. It does not replace the existing pet prototype.

## Reference and prior-attempt review

- Target: the rightmost age-unknown mesoptile in `design/concepts/172-tyto-castanops-v3.png`: cream-white down, heart-shaped facial disc, compact juvenile body, short supported feet and concealed tail.
- Input cutout reused without alteration: Run479 attempt-006 `input-original-rgba.png`, SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`.
- Run479 TripoSR CPU output was a genuine GLB but failed art review: the face was not legible from the expected front orientation, the surface collapsed into repeated chunky ridges, and the rear did not read as a coherent soft juvenile body. Its mobile derivative was 951,952 bytes / 43,186 triangles, but its audit found 48 connected components, no UVs, no vertex colours detected by Trimesh and non-watertight geometry. WebGL2 loaded, but technical loading did not make it an acceptable character.
- Main `owl-pet/prototype/index.html` remains the old cat/raymarching interaction prototype, not a production owl model. It is intentionally untouched.

## New route

A deterministic, original CPU sculpt replaces single-view neural reconstruction for this attempt:

1. Build one continuous implicit body volume with a broad crown, rounded chest and tucked flank volumes.
2. Blend an extruded heart-shaped facial volume into the crown instead of placing a flat heart card on the front.
3. Add low-amplitude anisotropic surface relief and individually curved, tapered down filaments sampled from the sculpt surface.
4. Add restrained anatomical details (recessed dark eyes, short ivory bill, small tarsi/toes and dark horn claws).
5. Export a real GLB, render front / quarter / side / back, audit topology and mobile budgets, then load it in Three.js WebGL2 at 390×844 and 1280×800.

No SVG, image-plane character, paid generation endpoint, paid quota or external model download is used. The route is a sculpting experiment, not a claim of biological validation.

## Acceptance gates

- Cream-white juvenile down and a readable integrated heart facial disc.
- Short, rounded chick silhouette; no adult-length wing or exposed tail.
- Side and rear must remain a continuous coherent 3D body, not a front-facing relief shell.
- GLB target <= 50,000 triangles and <= 8 MiB.
- PBR base-colour data must survive GLB export as vertex colours or as valid UV-mapped texture images.
- Four browser views must load without WebGL errors at phone and desktop viewports.
- SwiftShader verifies WebGL2 compatibility only; it is not a physical phone GPU performance test.
- Any visual miss remains **ART_REJECTED / NO_RELEASE**. No production or deployment promotion is automatic.

## Files

- `build_model.py`: CPU implicit sculpt and surface-sampled down groom.
- `blender_export.py`: Blender import, anatomical details, PBR material, GLB and four renders.
- `audit_glb.py`: GLB structure, vertex colour and mobile-budget checks.
- `viewer.html` / `browser_qa.mjs`: real Three.js GLB load and eight-view WebGL2 checks.
- `attempt-004/`: immutable Run480 baseline, including renders and the failed vertex-colour-only audit.
- `attempt-005/`: Run481 iteration outputs, logs, four renders, GLB, PBR/topology audit and browser evidence (created by Actions).



## Run480 attempt-004 visual review (2026-11-30)

The four Blender renders were opened and checked, not inferred from the build log.

- Front: the integrated heart is readable, but the dark continuous rim and oversized circular eye sockets look like decorative eyewear; the body is too tall/smooth and the groom reads as sparse white wire fragments.
- Quarter: the body has volume, but the face/body balance is still too stylized.
- Side: the camera is rolled by approximately 90 degrees; the feet appear to the right instead of below the body. This is a camera-basis defect, not evidence of a sideways mesh.
- Back: the body is continuous but too featureless; the crown is over-darkened by the lighting.

Run480's GLB is 1,367,112 bytes and 47,744 triangles. Its body mesh is watertight. The audit stopped because Blender's PLY vertex colours were exported as UV-mapped textures: 0 meshes were detected as vertex-coloured, while 28 meshes had UV texture visuals. The browser step was skipped. The audit rule was too narrow; it is changed in Run481 to validate either vertex colours or actual base-colour texture payloads.

Run481 changes: wider/shorter juvenile proportions, smaller face and eyes, 2,200 downward-biased tapered down filaments, softer lighting, a shorter visible tarsus, explicit camera up/right basis, and a PBR texture-aware audit. SwiftShader remains a compatibility check, not a physical phone GPU benchmark.
