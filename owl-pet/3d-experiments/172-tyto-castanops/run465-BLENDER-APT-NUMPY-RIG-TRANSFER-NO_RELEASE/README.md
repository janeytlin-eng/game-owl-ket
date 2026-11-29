# Run465 — Blender bundled-Python NumPy repair and rig-driven juvenile transfer

**Research-only / NO_RELEASE.** This run reuses the exact pinned CC BY 4.0 adult Barn Owl donor and the exact rightmost #172 v3 owner crop from Run463. It does not claim the donor is a juvenile or that one frontal reference proves the hidden side/rear anatomy.

## Purpose

Run464 failed because ensurepip is disabled in Ubuntu's Debian-managed Python. Run465 replaces that route with Ubuntu's free python3-numpy package and explicitly exposes /usr/lib/python3/dist-packages to Blender's matching Python 3.12. A real Blender import probe must pass before the rig-transfer script runs.

## Reproduction

- Donor: barn-owl.glb, SHA-256 1cda789a86924a707cd884bf1947aeb0f181ae4f339d48620c4226e750dc556c; CC BY 4.0, Barn Owl by vinish.dev.
- Owner reference: input/rightmost_baby_owl_512_rgba.png, SHA-256 e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8.
- Script: tools/run463_vinish_juvenile_rig_transfer.py (unchanged from the separately archived Run463 source).
- Blender command and dependency probe: blender-numpy-probe.log, blender-build.log.
- Outputs, if produced: juvenile-v1.glb, juvenile-v2.glb, blender-transfer-metrics.json, eight Cycles views, independent GLB audit and Three.js browser captures.

## Validation limits

Browser captures use Chromium SwiftShader and phone-size viewport emulation, not a physical phone GPU. Geometry/material metrics do not prove visual quality. No release decision is made until all actual front, three-quarter, side and rear renders are opened and reviewed. If the build fails or any view is poor, retain the failure evidence and keep ART_REJECTED / NO_RELEASE.

No paid model credits, subscriptions or external generation services are used. No main-branch production files, 251-species pipeline, original concept plate, or live prototype are modified.
