# Run477 - TRELLIS.2 MIT ZeroGPU image-to-3D and PBR GLB

Research-only. ART_UNAPPROVED / NO_RELEASE until independent visual, technical, mobile and rights gates pass.
Latest attempt: $ATTEMPT. Previous failed evidence is retained in attempt-003 and in its original Actions artifact.

- Provider: official public Hugging Face Space microsoft/TRELLIS.2, running on ZeroGPU; no paid endpoint, account token or credits.
- Model/Space license: MIT. This does not automatically relicense third-party dependencies or source concept art.
- API: /image_to_3d then /extract_glb in the same Gradio session, preserving latent state.
- Input: pinned #172 rightmost chick crop. Preprocessing mirrors official alpha threshold, square crop and alpha-premultiplied RGB.
- Generation resolution 1024; fixed seed 478; official default sampler settings; Space minimum GLB target 100,000 faces and 2048 texture. Blender creates a separate 45,000-triangle mobile derivative while preserving the raw GLB.
- Blender renders Y-up and Z-up hypotheses, each with front, quarter, side and back views.
- Trimesh audits connected components, degenerates, UV and PBR slots.
- Three.js tests WebGL2 at 1280x800 and 390x844. SwiftShader is software rendering, not physical phone GPU/FPS/memory/thermal certification.
- The source is single-view; unseen side/back anatomy still requires human visual review. A GLB or attractive front view is not an art pass.

This branch is isolated from main, the live owl-pet prototype, source concept art and the 251-species production pipeline.
