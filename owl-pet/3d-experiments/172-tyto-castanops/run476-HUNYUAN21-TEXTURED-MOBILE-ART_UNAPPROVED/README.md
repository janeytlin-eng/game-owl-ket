# Run476 — Hunyuan3D-2.1 full shape + texture and mobile GLB export

Research-only. ART_UNAPPROVED / NO_RELEASE until independent visual, technical and license gates pass.

- Provider: public Hugging Face ZeroGPU Space tencent/Hunyuan3D-2.1; anonymous, no token, account or paid credits.
- New path: /generation_all for shape + texture, then /on_export_click for GLB export with texture enabled and mesh simplification targeting 20,000 faces.
- This differs from Run466, which used /shape_generation only and produced a 943,200-triangle untextured mesh.
- The pinned #172 rightmost chick crop is composited onto the same neutral warm gray matte used by Run466; its RGBA and matte SHA-256 values are recorded.
- Blender renders both Y-up and Z-up camera hypotheses, four views each, because importer axis conventions must be checked rather than assumed.
- Trimesh audits watertightness, connected components, degenerate faces, UVs and PBR texture slots.
- Three.js tests WebGL2 at desktop 1280×800 and phone-size 390×844. SwiftShader is software rendering, not physical phone GPU/FPS/memory/thermal certification.
- Tencent Hunyuan3D-2.1 Community License applies; territory and distribution conditions require review before any release.

A valid GLB or attractive front view is not an art pass. The reference is single-view; hidden anatomy and side/back consistency require visual review. This branch is isolated from main, the live owl-pet prototype, source concept art and the 251-species production pipeline.
