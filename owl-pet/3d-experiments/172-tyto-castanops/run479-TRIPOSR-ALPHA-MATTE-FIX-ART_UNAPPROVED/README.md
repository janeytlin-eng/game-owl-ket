# Run479 — TripoSR alpha-matte correction
Research-only. No release until visual and mobile quality review passes.
The source is a single frontal concept image; side/back are inferred by TripoSR.
The largest opaque near-black connected matte component is removed only after a bounded area sanity check. Dark facial and talon details are preserved as smaller components.
The run requires Blender's NumPy runtime, a decimated mobile GLB, topology audit, eight Blender views and eight Three.js WebGL2 views at desktop and 390x844 phone dimensions.
SwiftShader is software rendering, not physical-device GPU certification.
CPU-only MIT TripoSR; no paid endpoint, API token or credits.
Isolated from main, the live owl-pet prototype and the 251-species production workflow.
