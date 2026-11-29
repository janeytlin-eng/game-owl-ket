# Run484 attempt-005 execution checkpoint

Checked: 2026-11-30 07:03–07:06 Asia/Shanghai.

- Attempt-004 has been visually rejected; see `attempt-004/VISUAL_REVIEW.md`.
- Attempt-005 code changes are committed on this isolated research branch:
  - rounded crown/rump cap and lower silhouette crop;
  - tighter heart-disc atlas mask and reduced relief;
  - front-hemisphere projection separated from cream side/rear UVs;
  - 9,000 short closed triangular down tufts.
- The dedicated workflow file was added to `.github/workflows/owl172-run484.yml` on main, scoped only to `research/owl172-run484-heart-island-cream-down` and this #172 experiment directory. No 251-species workflow was edited.
- A branch trigger marker was committed after the workflow existed on main.
- At the final check, `attempt-005/status.json`, GLB, renders and audit were still absent (GitHub Contents API returned 404). Therefore no claim is made that attempt-005 has run or succeeded.
- Current connected GitHub tool surface exposes job/log retrieval by known run/job ID but no workflow-run listing or workflow-dispatch action. This prevents verifying/dispatching the run from this execution context; check Actions for workflow `Owl #172 Run484 heart-island cream down` before changing the pipeline again.

No paid service was used. Main prototype and 251-species production assets remain untouched.
