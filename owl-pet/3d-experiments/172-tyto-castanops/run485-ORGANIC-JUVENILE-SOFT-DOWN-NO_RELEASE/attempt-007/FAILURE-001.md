# Run485 attempt-007 — failure 001

Observed 2026-11-30 (Asia/Shanghai).

- CPU prepare succeeded and the immutable source SHA-256 matched.
- The new body SDF and atlas build succeeded. Body topology: 69,634 vertices, 139,264 triangles, watertight, one connected component.
- Blender 4.0.2 crashed while importing `sculpt-body.ply`. The log repeatedly reports invalid PLY vertex indices near the last faces (e.g. face 139261), with values characteristic of a 32-bit face-index payload being misread by the importer.
- Blender export, four-view renders, GLB audit and WebGL2 checks were skipped. No GLB was produced by this attempt.

Likely root cause: the binary PLY body exceeds 65,535 vertices and the Blender 4.0.2 PLY importer is not correctly handling the resulting 32-bit face-index list in this file.

Correction for the retry: reduce the marching-cubes grid from 144×164×120 to 132×150×110 so the high-resolution source mesh remains below the 16-bit vertex-index boundary before Blender's mobile LOD decimation. The final exported body remains decimated to 6,500 faces, so the lower intermediate grid should still provide ample surface sampling.

The first failure log and generated stats remain preserved by this record. No paid service was used.
