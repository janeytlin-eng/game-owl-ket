# Run465 — Blender apt-NumPy repair and rig-driven juvenile transfer

**Research-only / ART_REJECTED / NO_RELEASE.** This experiment successfully fixes the Run464 Blender Python dependency blocker and produces two genuine static GLB mesh variants, but both fail the juvenile visual gate.

## Inputs and provenance

- Donor: barn-owl.glb, SHA-256 1cda789a86924a707cd884bf1947aeb0f181ae4f339d48620c4226e750dc556c; “Barn Owl” by vinish.dev, CC BY 4.0.
- Owner reference: input/rightmost_baby_owl_512_rgba.png, SHA-256 e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8.
- Blender source script: ../tools/run463_vinish_juvenile_rig_transfer.py, unchanged from Run463.
- Blender 4.0.2 / Python 3.12.3; Ubuntu python3-numpy 1.26.4 imported successfully through /usr/lib/python3/dist-packages.

## Outputs

- juvenile-v1.glb — 2,766,180 bytes, 52,276 triangles.
- juvenile-v2.glb — 2,673,400 bytes, 52,276 triangles.
- Four Blender Cycles views per variant, six recoloured/softened source textures, transfer metrics and independent GLB audit.
- browser/ contains 16 Three.js WebGL2 captures across desktop and 390×844 phone-size emulation. viewer/ contains the local viewer and package lock; install dependencies with npm ci before serving it.
- VISUAL_REVIEW.md records the actual visual decision and limitations.

## Reproduction

From the repository root, run the Blender script with the pinned donor/reference and a writable output directory. On Ubuntu 24.04, install the free blender and python3-numpy packages; expose /usr/lib/python3/dist-packages to Blender's matching Python 3.12 via PYTHONPATH or sys.path before importing NumPy.

To open the browser viewer after installing its dependencies: from viewer/, run npm ci and python3 -m http.server 4173; then open http://localhost:4173/?model=juvenile-v1.glb or juvenile-v2.glb.

## Decision and limits

The GLBs load in WebGL2, but remain adult Barn Owls with narrow bodies, layered remiges, visible tail/feet and a round adult facial disc. Texture recolouring does not create mesoptile down. The rig is baked to static geometry; no animation remains. The first remote audit step failed because the Blender-only PYTHONPATH leaked Python 3.12 NumPy into the separate Python 3.11 audit interpreter; the archived independent audit was rerun locally with NumPy 2.3.5 and Trimesh 4.11.1. The next workflow revision scopes PYTHONPATH to the Blender build step only. Phone-size captures use Chromium SwiftShader, not a physical phone GPU. Do not release either model or copy it into the live prototype.

No paid model credits, subscriptions or external generation services were used. No main-branch production files, 251-species workflow, original concept plate or live prototype were modified.
