# Run484 attempt-007 — full-front juvenile texture / broad cream down

State: ART_REJECTED / NO_RELEASE (visual review archived).

This attempt is independent of attempts 001–006 and uses the same immutable rightmost #172 v3 juvenile reference (SHA-256 `e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8`).

## Why attempt-006 was rejected

The real GLB and the complete technical pipeline passed, but the four-view visual review found a smooth pale egg-like body, a face that still read as a pasted patch, and down fibres that looked like dark pinprick stubble. See [attempt-006 visual review](../attempt-006/VISUAL_REVIEW.md).

## Changes in attempt-007

1. Project the complete alpha-cut-out juvenile photo onto the front hemisphere of a continuous 3D body; map side/rear to a restrained warm-cream fibre atlas. This restores the source's actual down texture instead of leaving a blank cream torso.
2. Blend the measured source silhouette more strongly and narrow the body slightly to recover the upright juvenile proportion.
3. Replace 3,600 needle-thin fibres with 2,400 broad, overlapping, gently curved three-sided down tufts.
4. Add a low-strength procedural micro-bump to the PBR body material, rather than relying on dark pinprick shadows.
5. Lighten feet/claws and warm the studio environment.

## Acceptance gates

- Genuine textured 3D GLB, not a flat image plane, SVG or geometric mock-up.
- Natural cream-white down, readable heart face, two eyes and bill.
- Compact upright juvenile proportions with coherent quarter/side/back silhouette.
- One watertight connected body, valid UV/PBR, no degenerate or non-finite geometry.
- <=50,000 triangles and <=8 MiB.
- Three.js WebGL2 at 390×844 and 1280×800, four views and drag-orbit.
- Open and review all four Cycles renders before release.
- SwiftShader is not a physical phone GPU test; no paid endpoint or credits.
