# Run462 — Vinish Barn Owl idle-pose and mesh-component audit — NO_RELEASE

Run461 successfully downloaded and rendered the free CC BY 4.0 donor, but its mesh audit stopped because `trimesh.split()` had no graph backend installed. Run462 fixes that dependency by installing `networkx`, then records object/component statistics and compares the original spread-wing rest pose with the rigged `Idle` animation at mid-clip.

Source GLB is reused from Run461 (SHA-256: `1cda789a86924a707cd884bf1947aeb0f181ae4f339d48620c4226e750dc556c`). The donor is still an adult, game-style barn owl; this run tests whether its rig/feather anatomy can provide a useful starting point for a juvenile conversion. It is not a candidate for release.

No paid APIs, credits or purchases. No changes to `main`, the 251-species production flow, production manifests, original concept art, or deployment.
