# Run456 — rigged source and embedded texture qualification — NO_RELEASE

2026-11-29 Shanghai. Parent a80db2b90fbeaf0332925063170f59c70326c455 (Run455). Re-read main AGENTS, README, STATUS (207/251, 1596 numbered versions), #172 v3 review and prior run. Fetched and actually viewed original 1536×1024 concept PNG, unchanged blob 5126b4bbc2d637aad4848b6c8a3825e7ef9bd05b. Target is the right-hand cream mesoptile chick, dark eyes, short wings buried in down, supported feet and heart-shaped disc. Review is science=false; rear anatomy and exact age remain unverified. Attempt to read knowledge/species/172-tyto-castanops.md returned 404; no new biological claims inferred.

## Executed asset acquisition and audit

Used GitHub code search (owl.glb, owl.obj, owl.gltf, owl.stl, barn_owl.obj, owl_chick, owl.ply) and fetched actual GLB contents via GitHub connector, decoded base64 and inspected header, JSON, mesh/accessor records and embedded image buffer. No further modifications to rejected geometry or swatches.

| Candidate at immutable ref | Actual bytes | Triangles | Outcome |
|---|---:|---:|---|
| [Parry owl](https://github.com/Mahmood-Azam/Parry/blob/8f19a3e53429029ab48560e04cbd6fa0316f7083/assets/npc/owl/owl.glb) | 996240 | 3394 | New inspectable source; reject morphology |
| [Godot fishing owl](https://github.com/Patobeurre/godot-fishing-game/blob/d61a963dd7e4ef775098243901c5f43fffade2d9/models/Catchables/owl.glb) | 160056 | 1732 | Previously observed size in Run448; not a new breakthrough, no clear asset license |
| [Lantern hallow owl](https://github.com/ItsJazii/lantern-hallow/blob/76fc240b4c8eb04112ea153785b40254ff185c45/game/assets/models/owl.glb) | 0 returned | — | No asset bytes |
| [Masks owl](https://github.com/rcoppy/ggj2026-masks/blob/76f498fbcc3f71e0b721c4b8d8bc7dc1f6421df0/productionassets/3DProps_backgrounds/owl.glb) | 0 returned | — | No asset bytes |

Parry blob 4655008e560f5d0c5ed2b8770279da52aea62ee7, glTF 2.0, GLB declared length 996240 equals actual. One mesh Object_0, one material Owl_MI, 2594 position vertices, 10182 indices, one skin with 58 joints and one animation. Embedded asset.extras names smart1llc as author, CC-BY-4.0, source https://sketchfab.com/3d-models/owl-ff30f2fdb2644f19ab6de5a3a3989e48 (source page access 403, independent license confirmation not completed). Embedded base-color texture is a 192908-byte JPEG; extracted directly from GLB BIN and visually viewed at 512×512. It shows conspicuous bright yellow iris, barred adult flight feathers and a non-Tyto face pattern, despite the pale plumage. This is an unsuitable adult owl source; no need to modify it into a different species. No rendering or phone performance claim: actual image examined was the embedded texture atlas, not the rendered model. No asset redistributed.

Reproduce inspection with standard Python after obtaining the exact GLB: read the first 12 bytes as little-endian uint32 magic/version/length, JSON chunk length at byte 12, JSON at byte 20, BIN start at byte 28+JSON chunk length. Parse images[0].bufferView, then extract the range BIN start + bufferViews[index].byteOffset (default 0) through byteLength; open JPEG. Triangle count is accessors[primitive.indices].count / 3 for mode 4. No topology or animation quality pass inferred.

## Other free-route probe

New lead [Innerscene owl](https://www.innerscene.com/tools/library/3d-parts/owl-d696472a), listing states original CC0 model, 19.7 MB, added 2026-10-21. Actual public download link https://www.innerscene.com/api/library/owl-d696472a/download was attempted through web retrieval; returned 400 timeout. No model bytes, no art judgment. Known Mint and museum sources reappeared in search, not new assets. Local environment tested: Blender executable absent, bpy, diffusers, transformers, Open3D and PyMeshLab absent; torch, trimesh, VTK, scikit-image and OpenCV present. getent hosts returned no addresses for github.com, raw.githubusercontent.com, api.github.com, huggingface.co, vinish.dev; no local model-cache directory found under ~/.cache beyond fontconfig. No paid generation or purchase.

ART_REJECTED / NO_RELEASE. No qualified sample, no mobile WebGL test this round, no new owl mesh authored. Continue prioritizing an independently usable juvenile base mesh; texture inspection is an efficient early rejection gate, not a replacement for multi-view art QA. Zero extra expenditure. Only independent branch archive; no change to main, concepts, 251-species production or deployment.
