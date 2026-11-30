# Run484 attempt-008 — visual and technical review

Review date: 2026-11-30 (Asia/Shanghai)
Decision: **ART_REJECTED / TECHNICAL_GATE_FAILED / NO_RELEASE**.

All four Cycles renders were opened individually. The black-background cleanup improved the source mask, but the actual atlas and renders show that it was incomplete.

## Visual findings

- **Front:** the face and original fluffy texture are recognizable, but a pale halo still surrounds the projected photo. Opaque black fragments remain beside the left/right body edge and near the lower-right foot. The shell silhouette is still too pointed at the crown and too broad relative to the source cut-out.
- **Quarter:** the projected photo terminates in a hard black edge; the cream shell remains visibly larger than the source silhouette, so the character reads as a photo attached to a separate volume.
- **Side:** the face collapses to a narrow strip. The cream side is clean but too smooth; the 900 short fibres are too sparse and subtle to read as down.
- **Back:** the cream colour is consistent, but the back remains nearly smooth with only faint scattered fibres. It does not yet have a soft, dense mesoptile coat.

The atlas itself confirms the root cause: the broad elliptical face-protection region preserved opaque black patches outside the heart disc, and the wide foot-protection region preserved the lower-right black rectangle. The silhouette was also deliberately widened by mixing 28% analytic ellipse and shifting the centreline to 55% of the measured source offset.

## Technical results

- GLB: 1,300,524 bytes; SHA-256 `70cdb9c3d238abc9d6a2bcb9255277a080af14e36a4fae2b90661cd48ac89dee`.
- 16,676 vertices; 29,328 triangles; one watertight connected body.
- UV, vertex colour and PBR texture present; under 50,000 triangles and 8 MiB.
- Audit failed because one degenerate face remained; browser WebGL2 stage was skipped. No physical phone GPU test.

## Attempt-009 changes

1. Replace the broad elliptical face-protection zone with the actual heart-disc implicit mask; narrow the protected foot region so the opaque lower-right canvas is removed.
2. Match the body width and centreline directly to the cleaned source silhouette (98% measured contour; full measured centreline) instead of widening it with a large analytic ellipse.
3. Increase side/rear fibres from 900 to 1,500, retaining fine four-sided curved tubes rather than triangular shards.
4. Run a Blender BMesh degenerate-face cleanup across converted meshes before GLB export, while keeping the external GLB audit strict.
5. Correct the Blender export attempt number so status and logs agree.

No paid endpoint or credits were used. Main prototype, original #172 v3 image, and 251-species production workflow remain untouched.
