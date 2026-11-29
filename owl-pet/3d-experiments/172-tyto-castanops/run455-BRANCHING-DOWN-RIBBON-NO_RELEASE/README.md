# Run455 — branching tapered down ribbon mesh — NO_RELEASE

2026-11-29 China date. Parent Run454 ada99fe5eb2897fbd97d38040b6c68943ebf47f0. Re-read main AGENTS, README and STATUS (207/251, 1584 numbered versions); decoded and visually viewed original #172 v3 three-bird PNG, blob 5126b4bbc2d637aad4848b6c8a3825e7ef9bd05b. The right-hand juvenile is cream/buff, softly rounded with heart disc, dark eyes, pale bill and supported feet. No new evidence of rear morphology. No change of concept reference.

## Executed experiment

Prior volumetric and line-filament experiments rejected. Test independent native triangle mesh coupon with shared feather stems, paired curved tapered barbs, rather than unrelated lines. VTK 9.6.2 offscreen render under Xvfb, trimesh GLB export and reload. Coupon intentionally has no body or head and is not an owl or a deliverable. Source [down.py](down.py), local SHA256 19c36499431492ac7e19fe7cf2cb497745f63348451b6403dc43eb467d76c54c, remote git blob e38a09a1d154e1910bba429b4091a3e5633a1be1 matches local. Reproduce with numpy, trimesh, vtk and `xvfb-run -a python down.py`. Second variant changes 1550 to 900 stems, .00105 to .0032 barb width and .00065 to .0012 stem width (local second source SHA256 8c97f58fe5615aefd7fa6742cd88549ac834966eac0b1e968a86576bf05f38d7).

| Variant | Vertices | Triangles | Reload triangles | Degenerate faces | GLB bytes |
|---|---:|---:|---:|---:|---:|
| Fine | 204600 | 164300 | 164300 | 0 | 5246216 |
| Wide | 118800 | 95400 | 95400 | 0 | 3046620 |

Local GLB SHA256 fine dec9553e71e8c8a7fc5aeb857fe5e4e694f55314e6bf5007be901e3c633153c4, wide 99ea3fdeedfbba23198fb489cf5b3230d5ee738f4804c2c6a32b45be2479ca2d. Full GLBs intentionally not uploaded; reproduce locally using source. Actual top/oblique/side renders at 560x560 for each variant. Render calls fine 446.0/59.5/68.8 ms; wide 255.2/41.4/40.5 ms; software/offscreen, not WebGL or phone frame rates.

Full local screenshot SHA256:
- fine top 3de33f27131ae6a163f4968d2954fffb292ba329cab2c096ad2a2436586ba57c
- fine oblique 6ca8b87c161c73f76a8ce2d183cec2e3ecf9dcf05289789964c8489a77f15f02
- fine side 5adcb019dd1206bb5ace4724de6ff0dec3f010a1f765917d55ea06ffe7f2e617
- wide top 1fab3accd6b00bdafd2eb5d8fc7536dc9aae3f815c7140ed887534c4e0ca7ed8
- wide oblique 69a9fec510bcf081dc8b694278e287a6225b7892cb38a41d8beae67e88bc2f29
- wide side 4fe6592f3ad776bc0e053d38c1649e0b13e29a72c1fcfac02c897c62d5683aac

[Actual reduced two-variant oblique proof](preview.png.b64) decode with base64 -d; 96x48, 4 colors, 881 bytes, SHA256 8918f2be6823c5b892b3d61465df9d85bf0b049af003b749051107031f26b099. Remote exact text equality and visual decode checked. Actual full fine oblique/side and wide oblique inspected. Fine coupon looks like loose fern fronds; wider barbs make the artificial repeated branching pattern worse, not softer down. Both are too sparse and costly as patches alone. Reject both, do not apply to already rejected model. More random strands or enlarging ribbons is not the answer.

## Free route probe

Local HF curl DNS error 6 persists; blender executable absent, bpy unavailable, VTK and trimesh available. Current web candidate https://vinish.dev/free-3d-models/birds advertises CC BY 4.0 animated adult barn owl, no login; no actual bytes obtained in this run, no verified topology or art. Mint https://mint.gg/free-3d-models/barn-owl is already known from prior run, not a new asset. Paid marketplace models excluded. No new base mesh, no paid calls. Future attempts should prioritize independent valid juvenile base mesh rather than repeating swatches; source access remains unresolved.

ART_REJECTED / NO_RELEASE. No qualified character, no mobile verification. Extra expenditure zero. Independent branch only; no main, reference, 251-species production or deployment changes.
