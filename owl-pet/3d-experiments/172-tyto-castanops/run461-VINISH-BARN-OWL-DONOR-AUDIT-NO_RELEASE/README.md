# Run461 — Vinish.dev Barn Owl donor asset audit — NO_RELEASE

Run460 proved that opaque RGB background compositing does not fix TripoSR's cuboid reconstruction. Run461 explores a different, free, licensed route: a complete Barn Owl GLB published by Vinish.dev.

Source page: https://vinish.dev/free-3d-models/birds
Direct GLB: https://vinish-models.pages.dev/birds/barn-owl.glb
Published facts: 52,276 triangles; 2.5 MB; rigged/animated; CC BY 4.0; no login; commercial use allowed with credit. Required credit: "Barn Owl" by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0. The source describes a heart-shaped facial disc, dark eyes, spotted white breast and barred golden wings. It is an **adult/game-style donor**, not a juvenile and not a release candidate. The source preview shows adult body proportions and long legs; we will not pretend it is the requested downy chick.

The purpose is to obtain the actual GLB, independently verify its license metadata, geometry, materials, skeleton/animations, and inspect all eight views in a real WebGL2 browser. If the asset is useful, a later isolated experiment may adapt its facial structure and feather meshes into a juvenile form. No payment, no credits, no account sign-up.

**Isolation:** based on Run460 research branch only. No changes to `main`, the 251-species production flow, production manifests, original concept art, or deployment.


## Independent visual review — DONOR ONLY / NO_RELEASE

The GLB download succeeded (2,601,496 bytes; SHA-256 `1cda789a86924a707cd884bf1947aeb0f181ae4f339d48620c4226e750dc556c`). The actual browser viewer loaded 52,276 triangles across 7 mesh objects, with six clips (`Idle`, `Walk`, `Peck`, `Call`, `Fly`, `Glide`). Desktop and 390×844 phone-size emulation both rendered all eight views with WebGL2, zero GL errors, no page errors, and successful orbit interaction. This is software-renderer/browser compatibility evidence, not physical-phone performance certification.

The visual contact sheets show an adult bird in the spread-wing rest pose: narrow upright torso, long exposed legs, broad adult wings, and golden/grey feather patterning. It has a useful heart-shaped face and actual feather meshes, but it does **not** satisfy the cream-white downy juvenile proportions. It is retained only as a licensed donor for possible face/feather anatomy, not as a pet sample.

The mesh-audit step initially failed because `trimesh.split()` requires a graph backend and `networkx` was not installed. Browser QA and archival still succeeded. Run462 adds the missing backend and checks whether the rig's `Idle` pose folds the wings into a more compact donor silhouette.

**Decision: DONOR_ONLY / ART_REJECTED / NO_RELEASE.** Do not promote this adult model to production.
