# Run479 attempt-003 — Cycles denoiser and vertex-color export

- Workflow: [run 46273063078](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46273063078)
- Artifact: [15314393451](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46273063078/artifacts/15314393451)
- Blender NumPy import succeeded with Python 3.12.3 / NumPy 1.26.4. A 43,186-triangle mobile GLB was exported (951,948 bytes), but its vertex colors were absent in the exported GLB.
- Render failed because the Ubuntu Blender build lacks OpenImageDenoiser while Cycles denoising was enabled. The GLB exporter also warned that the mesh was not valid.
- Corrections in attempt-004: disable Cycles denoising, explicitly set Blender 4.0's export_colors=True, then independently audit COLOR_0, topology and WebGL2.
