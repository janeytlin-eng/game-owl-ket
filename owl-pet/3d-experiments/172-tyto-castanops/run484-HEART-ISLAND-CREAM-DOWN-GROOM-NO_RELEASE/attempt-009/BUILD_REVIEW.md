# Run484 attempt-009 — build failure review

Review date: 2026-11-30 (Asia/Shanghai)
Decision: **BUILD_REJECTED / NO_RELEASE**.

The CPU mesh build ran, but the single connected body failed the watertight gate before Blender export. No GLB, renders or browser QA were produced.

## Findings

- The attempt-009 source atlas still contains three opaque black canvas fragments: above the upper-right crown, beside the right cheek/body, and below the right foot. The implicit heart protection region was too generous at the upper lobes, and the foot protection rectangle was too wide.
- The cleaned source silhouette still does not fully match the source because the black fragments remain in its alpha mask.
- Changing to 98% measured contour and the full measured centreline produced one connected but non-watertight SDF mesh. The strict check stopped the pipeline before export.
- The failure log is archived in `build.log`; exact error: `body topology failed: watertight=False, components=1`. No model is presented as a result.

## Attempt-010 changes

1. Use a compact face-interior ellipse and narrow foot protection; remove all near-black opaque pixels outside these zones at a more inclusive luminance threshold.
2. Retain a controlled 82% source contour / 18% analytic round profile and 85% measured centreline to avoid the non-watertight exact-contour edge case.
3. Keep 1,500 fine curved four-sided side/rear fibres.
4. Preserve the BMesh degenerate-face cleanup and strict GLB audit.
5. Add boundary-edge and Euler diagnostics to any topology failure.

No paid endpoint or credits were used. Main prototype, original #172 v3 reference, and 251-species production flow remain untouched.
