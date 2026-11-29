# Run478 - TripoSR CPU-only MIT reconstruction

Research-only. ART_UNAPPROVED / NO_RELEASE until visual, technical, mobile and rights gates pass.

- Model and source code: VAST-AI-Research/TripoSR, MIT license; upstream license included.
- Runtime: CPU-only GitHub-hosted runner. No ZeroGPU, paid endpoint, account token or credits.
- CPU marching cubes: scikit-image implementation, avoiding CUDA/C++ extension compilation.
- Input: pinned #172 rightmost chick crop; alpha foreground crop and neutral gray background.
- Output: true neural 3D mesh with vertex colors, not SVG or primitive assembly.
- Blender tests Y-up and Z-up, four views each, and produces a separate mobile mesh derivative.
- Trimesh checks topology, connected components, degenerates and vertex colors.
- Three.js tests WebGL2 at desktop and 390x844 phone dimensions using SwiftShader software rendering; not physical-device FPS/memory certification.
- Source is a single view; side/back are model inferences and must pass visual review.

This branch is isolated from main, the live owl-pet prototype, source concept art and the 251-species production pipeline.
