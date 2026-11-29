# Run468 — Mint CC0 Barn Owl donor asset audit

**Reference only; not a juvenile and not an approved #172 pet.**

Source: https://mint.gg/free-3d-models/barn-owl  
Direct GLB: https://cdn.mint.gg/owned-artifacts/84b573359bed07b2dbee22e143ac9fd79a000e2ae4c10d7d88077a5f36902f53  
License: CC0 1.0 Universal, as stated by the source page.  
Published: 2026-11-24. Source reports 19,966 triangles, one mesh, one material, four textures and 1,857,216 bytes.

The exact downloaded GLB header reports one mesh, one material, three images and three textures. This differs from the source page's four-texture count; the downloaded file is authoritative for this audit. Blender 4.0.2 imported one mesh with 13,857 vertices and 19,966 triangles. Its glTF Y-up coordinates are converted to Blender Z-up on import.

This asset is an **adult Barn Owl** standing on a display stand. It is not *Tyto castanops* and not a chick. It is useful only as a CC0 donor/reference for broad Tyto facial-disc, dark-eye, pale-bill, wing and foot anatomy. Any derivative must be independently reshaped and reviewed against the #172 age-unknown mesoptile design boundary. The source license is CC0, but species substitution is not scientific evidence.

## Actual browser inspection

Eight Three.js browser captures were produced: front, quarter, side and back at desktop 1280×800 and phone-size 390×844. All eight created WebGL2 contexts and reported GL error 0. These are software-browser smoke tests only, not physical phone GPU, FPS, memory, thermal or battery certification. The browser captures are the authoritative orientation views.

Four Blender Cycles images were also generated, but the render script used a Y-up camera after Blender had converted the glTF Y-up model into Blender Z-up. Those four renders have an axis/camera mismatch and must not be treated as the authoritative view set. The model itself is upright in the Three.js browser captures.

## Failed audit step and correction

The separate trimesh audit did not complete. pip attempted to uninstall apt-managed NumPy 1.26.4 and failed because the Debian package has no RECORD file. The Blender import, native renders and browser smoke tests did run. The audit limitation is explicitly recorded in run468_independent_audit.json. The next workflow should use Blender's bundled Python/bmesh for topology and loose-component inspection, avoiding replacement of apt-managed NumPy.

## Art review

The model has a recognizable adult heart-shaped facial disc, dark eyes, pale bill and readable wing/foot structure. It is nevertheless an adult, elongated, relatively smooth bird with a visible perch/stand and long tail. It has no cream-white down coat and does not have juvenile proportions. **Do not release it as the requested character.** It is retained only as a potential CC0 anatomical donor for a new independently sculpted juvenile.

No paid generation was used. This branch does not modify the 251-species production pipeline, the original concept plate, the live owl-pet prototype or main.
