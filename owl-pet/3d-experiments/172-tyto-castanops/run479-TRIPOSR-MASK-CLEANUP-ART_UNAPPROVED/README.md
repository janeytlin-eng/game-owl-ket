# Run479 — TripoSR with corrected alpha matte

Research-only. ART_UNAPPROVED / NO_RELEASE until multi-view visual, topology, mobile WebGL and rights gates pass.

- Model/source: VAST-AI-Research/TripoSR, MIT; upstream LICENSE archived.
- Runtime: CPU-only GitHub-hosted runner; no paid endpoint, token, GPU or credits.
- Corrects a discovered source-alpha defect: a large opaque black background rectangle was attached to the foreground matte. Only edge-connected near-black components are removed; isolated eyes and facial details are retained.
- Exports a real neural GLB with vertex colors; Blender creates a separate mobile derivative capped at 50k triangles.
- Ubuntu's python3-numpy package is installed into Blender 4.0.2's Python 3.12 runtime and import-tested before glTF operations.
- Eight Blender renders compare Y-up and Z-up interpretations, four views each.
- Trimesh audits connected components, winding, degenerates, vertex colors and triangle budget.
- Three.js / WebGL2 runs desktop and 390x844 phone viewports using SwiftShader; this is not a physical-device GPU/FPS certification.
- One reference view only: side/back remain inferred and require visual review.

This isolated branch does not modify main, the live owl-pet prototype, source concept art or the 251-species production pipeline.
