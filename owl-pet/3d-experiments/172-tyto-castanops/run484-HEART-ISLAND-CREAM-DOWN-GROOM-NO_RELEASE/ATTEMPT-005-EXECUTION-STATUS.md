# Run484 attempt-005 execution and review checkpoint

Checked: 2026-11-30 07:43 Asia/Shanghai.

- The dedicated workflow was triggered and completed on the isolated research branch.
- Build used `build_model.py --attempt 5`; Blender export used attempt 5 after correcting the workflow argument and status metadata.
- `status.json`: prepare/build/Blender export/GLB audit/browser WebGL2 all success; release remains `ART_UNAPPROVED_NO_RELEASE`.
- GLB and four Cycles renders were actually generated and archived. Technical audit: 2,104,884 bytes, 47,528 triangles, one watertight body component, valid UV/PBR payload, no degenerate/non-finite geometry. SwiftShader WebGL2 passed 390×844 and 1280×800, four views and drag-orbit.
- All four renders were opened and reviewed. The result is **ART_REJECTED / NO_RELEASE**: boxy/cylindrical torso, jagged face-patch edge, stubble-like down, side profile too flat, feet too exposed. Full review: `attempt-005/VISUAL_REVIEW.md`.
- The first run's status/export metadata said attempt 4 while the builder said attempt 5. The workflow argument and status metadata were corrected; the completed rerun now consistently reports attempt 5.
- Attempt-006 builder/export scripts are being added as separate files; attempt-005 evidence remains immutable.

No paid service was used. Main prototype and 251-species production pipeline remain untouched.
