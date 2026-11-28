# Run453 — 3D filament material swatch / source acquisition — NO_RELEASE

2026-11-29 China date. Parent Run452 04e0bee668a8c1c173df5c67e4199fab3e3e20f5. Re-read main AGENTS, README production records, STATUS (207/251, 1578 numbered concept versions), #172 v3 review; fetched and actually viewed original three-bird PNG, blob 5126b4bbc2d637aad4848b6c8a3825e7ef9bd05b. Target: right-hand age-unknown thick cream mesoptile, heart disc, dark eyes, pale bill, very short concealed wings/tail, supported feet. Concept science=false, not side/rear ground truth. Species knowledge path guess returned 404; relied on actual review and prior run reference, not a claim of re-reading unavailable file.

## Actual new source check

Mint free model library (https://mint.gg/free-3d-models/barn-owl), page states published November 24, 2026, CC0, 19,966 triangles, 1,857,216-byte static GLB with four textures. Adult barn owl with display stand, not the target juvenile; at best a potential topology source. Download link https://cdn.mint.gg/owned-artifacts/84b573359bed07b2dbee22e143ac9fd79a000e2ae4c10d7d88077a5f36902f53 returned unsupported model/gltf-binary content type via web, container download failed, curl actual error 6 Could not resolve host. No bytes acquired; no claim to have inspected mesh. Mint generation uses credits; no generation or charge. Other search results horned owl and skeletal assets excluded anatomically.

## Executed new swatch, not a character

To avoid more edits to the rejected base, test an independent cream down component on a neutral ellipsoid, using depth-tested true 3D branching line filaments (three curved segments per barb, three barbs per tuft), deterministic seed 453. No SVG, no billboard portrait, no animal likeness claim. Not a GLB or production asset. Source [probe.html](probe.html), test [test.py](test.py), executed locally with Chromium/Playwright at mobile-emulated 390x844, DPR2, 780x780 drawing buffer. Initial file:// navigation blocked by browser policy; set_content worked. Headless swiftshader-webgl returned null WebGL2 this run (both antialias settings); Xvfb headed ANGLE swiftshader succeeded, so Run452's headless success is not guaranteed across environments.

Reproduce: `xvfb-run -a python test.py`. Generates six PNG screenshots (4500 and 18000 tufts, three angles each). Base 7680 submitted triangles; at highest density 162000 actual GL_LINES segments, preallocated total buffer 8,328,960 bytes (same allocation for all densities). All four density tests returned error 0 and read pixel [158,144,120,255]. Renderer ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver).

Second successful run's actual timing output, ms:
| Tufts | Segments | Median | p90 |
|---:|---:|---:|---:|
|0|0|0.30|16.90|
|4500|40500|0.30|1.00|
|9000|81000|0.50|2.00|
|18000|162000|0.20|0.40|

These nonmonotonic CPU-side timings are NOT reliable GPU throughput, nor phone FPS. g.finish is not sufficient to establish full GPU timing here; do not interpret as a mobile budget. Need a per-frame readback or GPU timer and physical phone. The visual evidence is the actual screenshots, not the one central pixel.

Actual local screenshot SHA256:
- 18000-0.png f97bf5f651fde9317b327ba4c8fefd1403b50a2bae28200671299425a6225a31
- 18000-1.57.png 48bbc275ee1f412f0a569250af4ee67774f0531d9652f458c05232d3bacd41b9
- 18000-3.14.png 0262b2d95c534fb870a302328bf9059a168be9b10b27d0863a8a1992a4e87573
- 4500-0.png e32b634332cfaae06559b8cb46312a53c98101bd70958cf404b1b5cd960e1a09
- 4500-1.57.png f6355d60cd6641db9e91985e06eaf4efc668333b17d9e5aec08c20f2789ab571
- 4500-3.14.png 0a79638f22cf6afd7489bc45acf61c036feaa8f48e9042672218fff749d94c21

Screenshots generated locally; not uploaded as binary in this archive. Source and test independently committed and exact text readback verified. The script regenerates the swatch; screenshot hashes are historical evidence, not a guarantee of matching different graphics environments.

Visual check: actually viewed 4500 front, 18000 front and side. Low density resembles sparse wiry lint over exposed smooth surface; high density produces a fuzzy edge but visibly angular, tangled bright filaments and flat beige interior, not soft volumetric down. No subsurface lighting, variable taper or coherent feather flow. Reject this technique as implemented; do not graft onto the rejected owl mesh. Future improvement would require tapered curved ribbons or groom with density/lighting and actual valid base anatomy, not simply more line segments.

ART_REJECTED / NO_RELEASE. No actual new owl model, no qualified sample. No paid calls, no main/concept/251-species production or deployment changes. Archive independent branch only.