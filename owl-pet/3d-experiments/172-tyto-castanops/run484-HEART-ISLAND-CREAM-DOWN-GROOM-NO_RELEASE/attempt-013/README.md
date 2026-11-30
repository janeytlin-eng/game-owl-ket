# Run484 attempt-013 — isolate the rigged owl body and correct framing

State: CLEAN_AUTHORED_RIG_SOURCE_PENDING_JUVENILE_RETARGET / NO RELEASE.

Attempt 012 exposed a camera-framing mistake: the Vinish GLB contains a large helper Icosphere (42 vertices, approximately 2 units across) alongside the actual bird body (approximately 0.18 × 0.21 × 0.356 units). The earlier probe used every mesh object to calculate camera bounds, so the real bird occupied only a small portion of the renders. The model also contains a 52-bone armature and six animation actions; the earlier summary underweighted this useful structure.

Attempt 013 removes only the named helper/collider, preserves the authored bird mesh, materials, armature, weights and actions, computes bounds from the body mesh only, and renders at a body-fitted orthographic scale. It exports a cleaned GLB and records bone hierarchy, vertex groups, animation ranges and source checksums.

Source: Barn Owl by vinish.dev, https://vinish.dev/free-3d-models/birds, CC BY 4.0.
Required credit: “Barn Owl” by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0. This derivative is modified by removing the helper collider and re-exporting with body-fitted framing. The source is an adult owl, not the target juvenile.

No paid generation, credits, subscriptions or purchases. All outputs are isolated under this attempt directory. No changes to the production prototype or 251-species production workflow.
