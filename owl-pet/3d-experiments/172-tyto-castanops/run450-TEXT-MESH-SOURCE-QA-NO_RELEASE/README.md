# Run450 — text-native mesh source QA — NO_RELEASE

2026-11-29 China date. Read main AGENTS, README, STATUS (207/251, 1554 numbered images), #172 v3 review and actual mesoptile reference crop blob 2915b7c86316359ff2b8cbd26eb174bfa0280613 (base64 length 324728; displayed). Target: thick cream down, heart-shaped rim, dark eyes, concealed short wings/tail, developed feathered feet; rear anatomy not established by the single reference. Read Run449 at 7141565675dfeec4f413ab6c9aa5c753324b946c. No edits to main.

## Actual new experiment: acquire text-native mesh instead of binary GLB
GitHub code searches for OBJ/PLY yielded usable ASCII geometry even where binary source downloads failed. Parsed actual files and checked vertex indices, triangle degeneracy (cross-product magnitude <1e-12 for OBJ), and undirected edge incidence; boundary counts refer to indexed topology before welding.

| Source / blob | Vertices | Triangles | Invalid faces | Degenerate faces | Boundary edges | >2-face edges |
|---|---:|---:|---:|---:|---:|---:|
| daergoth/subdivision-surface owl.obj c788f23e2b8f02dbaeccbe61a2f9f5ab232e50d0 | 309 | 614 | 0 | 0 | 0 | 0 |
| MartyChouette/Marty_Site_React main/public/obj/owl.obj 8d519277666482b05c75e5e7e656b9910e7f317e | 2414 | 1876 | 0 | 0 | 2324 | 0 |
| cogcities/cognitive-architecture city-model-example/Golden Triangle/BlenderObjects/owl.obj 9f9141e0fb6c658b9549021ee8773d513a2f6c25 | 2273 | 4482 | 0 | 0 | 48 | 0 |
| mrbid/SeriousShooter assets/ply/ply_med/owl.ply 660c8b0fefbc05e27d1bbe62409d41a61fc41cb0 | 7494 | 14983 | 0 | 0* | 2 | 1 |

*PLY degeneracy here checked repeated vertex indices only; not a geometric-area test.

The first source names its material Owl_LowPoly.obj.mtl, repo MIT but asset provenance unclear. Second is explicitly MagicaVoxel, no repository license. Third is Blender 2.49 export, no repository license. None promoted. Source files not copied into project.

Fourth source is a genuinely acquired colored surface: ASCII PLY medium 848847 text bytes/characters, vertex XYZ, normals, RGBA, triangular faces. Low PLY 72827 bytes, 676 vertices/1347 faces, acquired as well. High PLY listed as 2929690 bytes, blob 8916c0d0bc7e7cb3a533ebe815c9189324057d0f, fetch returned empty content; not acquired. Repository MIT LICENSE Copyright 2024 James William Fletcher; README.MD explicitly attributes all assets to Luma Genie and Meshy AI. Asset-specific generation terms not independently established; no redistribution.

Source: https://github.com/mrbid/SeriousShooter/blob/main/assets/ply/ply_med/owl.ply (pin blob SHA above). Actual four-view 512x512 raster, each quadrant 256x256, rendered using orthographic Z-buffer triangle rasterization with barycentric RGB interpolation directly from original vertex colors, no AI image or SVG. Z-up, azimuths 0,90,180,270 degrees, uniform scale 220/max extent. Bounds min (-0.604636,-0.6038962,-0.012036985), max (0.60505235,0.60636353,1.710051). Actually viewed: upper-left rear, upper-right side, lower-left front, lower-right opposite side. Strong ear tufts, circular yellow-rimmed eyes, bright orange bill and bare long orange legs, brown adult flight feathers, narrow upright adult proportions. Incompatible with target Tyto juvenile; reject without attempting recolor or conversion. Render viewed in execution; no external image/mesh redistributed. No mobile browser test; no new character GLB.

## Runtime probe
Actual container socket.gethostbyname on github.com, raw.githubusercontent.com, huggingface.co, vinish.dev and api.github.com each returned Errno -3 temporary failure in name resolution. torch/trimesh present; bpy, moderngl, OpenGL, onnxruntime and Blender executable absent. GitHub connector successfully retrieved the text-native meshes above. No paid tools called.

## Decision
ART_REJECTED / NO_RELEASE. New text-mesh acquisition and native four-view QA route works but no candidate passes species/age/art gates. Avoid further edits to rejected previous base. Next look specifically for licensed detailed Tyto juvenile geometry in ASCII PLY/OBJ or self-contained textual glTF, or runnable no-fee neural weights. No change to main, original concept, numbered production or deployment. No extra spend.
