# Run484 attempt-006 execution checkpoint

Checked: 2026-11-30 07:44 Asia/Shanghai.

## First execution

- CPU preparation completed.
- The first build failed before Blender export. The log reports a negative floating-point value from `sin(pi*u)` being raised to fractional power 0.72, producing NaNs; the marching-cubes body then failed the watertight check (one connected component, not watertight).
- No GLB, Blender renders, GLB audit or WebGL2 results exist for that failed execution.
- Exact failure note: `attempt-006/FAILURE-001.md`.

## Correction and current blocker

- Builder correction committed: clamp `sin(pi*u)` to [0,1] before fractional power in `build_model_attempt006.py`.
- The isolated workflow was updated to attempt-006 and its branch path filter restored. Follow-up commits were made to retrigger it.
- As of this check, the branch still points to the last evidence/documentation commit and the archived `status.json` / `build.log` still contain the first failed execution. No newer build output or GLB has appeared, so the corrected script has **not yet been verified by a new execution**.
- The current GitHub connection can read/write repository files and inspect known workflow runs, but does not expose a direct workflow-dispatch/list-runs operation. Commit-triggered execution for the corrected revision has not been confirmed. If it remains idle, the dedicated `Owl #172 Run484 attempt-006b organic round-down` workflow needs a manual `workflow_dispatch` on `research/owl172-run484-heart-island-cream-down` or an authorized Actions-write trigger.

## Release

`ART_UNAPPROVED / NO_RELEASE`. No model is available to inspect for attempt-006. No paid generation service, credit or quota was used. The main prototype and 251-species production pipeline remain untouched.
