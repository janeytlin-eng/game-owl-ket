# Run463 source selection and method note

**Status:** isolated research experiment; no user-facing release or deployment.

## Preflight actually rechecked
- `owl-pet/AGENTS.md`, `owl-pet/STATUS.md`, the current `owl-pet/prototype/index.html`, #172 v3 species research and review.
- The current prototype is still the unrelated cat pet “团团”; it is not an owl model and must not be overwritten.
- The #172 target remains the rightmost **AGE-UNKNOWN MESOPTILE**: thick cream down, developed heart-shaped mask, compact juvenile body, down-buried short wing, concealed tail and supported feet. The exact age and hidden-side anatomy remain unverified.
- Rechecked Run92C and the Run78/79/87/89 rejection reports: repeated pear/SDF bodies, synthetic ribbon/needle groom and wrong-taxon adult retargets are not useful to repeat.
- Rechecked Run457/461/462. Run462 tested the adult Barn Owl donor's real Idle pose and browser views but did not perform a juvenile proportion transfer. Its archive job failed after artifact upload because a grep/head pipeline closed early under pipefail. This run recovers the useful Run462 model, mesh audit and multiview evidence from artifact 15295347321.

## New asset-source scout
- Inspected the official public preview for the free CC0 “Barn Owl” model on 3DAssets.dev (16,972 triangles, 12,503 vertices, six materials, two textures, no animation; https://3dassets.dev/assets/birds-and-reptiles-hd-barn-owl-b51d286f). The visible model is a low-detail cartoon adult with paddle-like wings and an elongated body; rejected as a high-quality juvenile base before download.
- Selected the existing Vinish.dev “Barn Owl” donor for a different test. Its embedded glTF copyright/credit identifies **CC BY 4.0** (https://vinish.dev/free-3d-models/; https://creativecommons.org/licenses/by/4.0/). The actual source is an adult, not a chick. It has a 52-joint rig with named Head/Neck/Chest/Hips, both wing chains, tail, legs and toes; six clips including Idle; 52,276 triangles and a cream facial disc. Use as an anatomical donor only, with attribution.

## Run463 method change
This is not another synthetic body or another hair-ribbon test. The experiment:
1. Uses the actual Idle pose to fold the adult wings.
2. Uses the donor's named skeleton to enlarge the head/chest, shorten the neck, legs, wing chains and tail, and then bakes the evaluated skin into genuine 3D mesh geometry.
3. Makes two proportion variants.
4. Reworks the existing Plumage/Feather/Leg base-colour and normal maps toward a softened cream palette, with low-amplitude microtexture instead of additional needle/ribbon geometry.
5. Renders front, three-quarter, strict side and rear with Blender Cycles; exports real GLBs; independently audits topology/materials; and loads them in Three.js WebGL2 at desktop and phone-sized viewports.

The owner reference is a single front-facing crop, SHA-1 Git blob `d8a969a3fe0d9a7955196e4cd8f4327cd20f8534`; it does not justify inventing a precise age or claiming that the donor's hidden side/back is taxon-verified.

## Boundaries
No paid model/API, no credit purchase, no changes to the 251-species production process, concept art, current cat prototype, manifest or deployment. WebGL checks are software-rendered Chromium/SwiftShader and phone-size emulation, not physical-phone GPU certification. A successful workflow or valid GLB is not an art pass. Do not release unless the actual front/side/back visuals meet the user's quality gates.
