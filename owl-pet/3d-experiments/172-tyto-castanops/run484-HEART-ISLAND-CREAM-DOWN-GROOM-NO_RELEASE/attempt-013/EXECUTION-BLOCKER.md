# Attempt 013 execution status — awaiting a real Actions run

Date: 2026-11-30.

## What is established

- Attempt 012 imported the Vinish Barn Owl GLB in Blender 4.0.2 and archived the exact source bytes (2,601,496 bytes; SHA-256 `1cda789a86924a707cd884bf1947aeb0f181ae4f339d48620c4226e750dc556c`).
- The source contains a real skinned bird mesh, 52-bone armature, six actions, seven materials and two UV layers. The body mesh is 33,855 vertices / 52,276 triangles.
- The same GLB also contains a helper `Icosphere` (42 vertices; roughly 1.9 × 2.0 × 2.0 units), while the actual bird body is only about 0.18 × 0.21 × 0.356 units. Attempt 012 used all mesh objects for camera bounds, so the bird rendered much too small. This is a framing defect, not proof that the bird mesh itself is unusable.
- Attempt 013 now removes only that named helper, keeps the authored mesh/rig/weights/actions, frames from the body mesh, and exports a cleaned GLB with four Cycles views plus rig metadata. The script and a dedicated research-only Actions workflow have been committed.

## What is not established

- There is no `status.json`, `rig-inspection.json`, cleaned GLB or attempt-013 render output yet.
- Commit-status queries for the trigger commit returned no status checks; the current GitHub connector does not expose a push-run listing or workflow-dispatch operation. The trigger commit was made, but the connector has not provided evidence that the new workflow actually started.
- Do not treat the script or workflow definition as a generated model. No attempt-013 render has been visually reviewed.

## Next action

Resume from the first real attempt-013 Actions execution. If it is still not triggered, a Git push/Actions dispatch from a runtime with workflow-trigger capability is required. Once the clean body is rendered at the correct scale, inspect the rig hierarchy and determine whether the head/torso/wing weights support a juvenile retarget. No paid generation or purchases. No production prototype or 251-species pipeline changes.
