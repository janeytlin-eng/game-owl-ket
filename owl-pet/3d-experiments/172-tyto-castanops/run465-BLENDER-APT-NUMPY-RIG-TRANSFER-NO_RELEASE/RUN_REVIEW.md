# Run465 review

**ART_REJECTED / NO_RELEASE.**

- Repaired Run464's dependency issue using Ubuntu's free python3-numpy package and an explicit /usr/lib/python3/dist-packages path inside Blender 4.0.2's Python 3.12. The Blender import probe passed (NumPy 1.26.4).
- Blender successfully produced two static GLB variants from the pinned CC BY 4.0 adult Barn Owl donor. The two files are 2.77 MB and 2.67 MB, each with 52,276 triangles.
- Independent Trimesh audit: valid glTF 2.0, 33,889 vertices, seven mesh objects/materials, seven embedded images, finite coordinates and no degenerate faces. The rig was baked; exported GLBs contain no skin or animation.
- Three.js/Chromium WebGL2 loaded both models in 16 desktop and 390×844 phone-size captures; all reported glError=0. This is SwiftShader viewport emulation, not a physical-device performance test.
- Visual review rejected both variants: adult-like narrow torso, visible layered remiges and tail, adult feet, round rather than heart-shaped facial disc, and no convincing cream-white mesoptile down. v2 is only marginally shorter/wider than v1.
- Blender Cycles renders are incorrectly framed and are not used as primary evidence; browser captures are clear.
- The first remote mesh-audit script did not run because the Blender-only Python 3.12 PYTHONPATH contaminated the separate Python 3.11 audit interpreter. A local independent audit is archived; the next workflow revision scopes that path to the Blender step only.

The workflow is now technically unblocked, but this donor is not a suitable near-final juvenile asset. Next iteration must change the geometry source or build a dedicated juvenile sculpt/remesh rather than repeat texture recolouring. No paid service or credits were used. Main, the live prototype and the 251-species production workflow were not modified.
