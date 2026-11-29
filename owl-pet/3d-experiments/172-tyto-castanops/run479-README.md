# Run479 — TripoSR CPU MIT reconstruction with alpha-matte correction

Research-only. ART_UNAPPROVED / NO_RELEASE until visual, topology, mobile and rights gates pass.

## Why this retry exists
Run478 generated a real 3D GLB, but its pinned RGBA input contained a large opaque near-black rectangular matte incorrectly included in the alpha foreground. That caused a box-like reconstruction. Run478's Blender importer also failed because Blender's separate Python runtime lacked NumPy; the workflow then incorrectly masked that failure and reported a successful job.

## Run479 changes
- Removes only the largest opaque near-black connected component after a 15–40% area sanity check; preserves small dark eyes, beak and talons.
- Keeps the largest remaining foreground component and preserves antialiased alpha.
- Re-runs CPU-only TripoSR from the exact same MIT checkpoint and records the corrected input/mask hashes.
- Installs Ubuntu's python3-numpy alongside Blender, then verifies Blender can import NumPy before rendering.
- Requires a mobile GLB, topology audit, eight Blender views and eight WebGL2 desktop/phone views; a final gate fails the workflow if any are missing.
- Uses CPU-only GitHub Actions; no paid endpoint, token or credits.

Single-view reconstruction still infers side/back surfaces. Those views must be inspected for plausibility; successful generation and technical checks do not constitute artistic approval.

This branch is isolated from main, the live owl-pet prototype, source concept art and the 251-species production pipeline.
