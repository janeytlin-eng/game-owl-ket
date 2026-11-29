# Run479 attempt-002 — Blender NumPy ABI mismatch

- Workflow: [run 46272708457](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46272708457)
- Artifact: [15314494109](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46272708457/artifacts/15314494109)
- TripoSR generation succeeded with the corrected matte: 86,812 vertices, 173,600 triangles, watertight, winding-consistent, vertex colors present.
- Blender 4.0.2 uses Python 3.12.3; the cp311 NumPy wheel installed into a target directory could not load its C extensions (missing _multiarray_umath). No Blender mesh audit or WebGL QA ran.
- Correction: install Ubuntu's python3-numpy package, which matches Blender's Python 3.12 ABI. Verified in attempt-003.
