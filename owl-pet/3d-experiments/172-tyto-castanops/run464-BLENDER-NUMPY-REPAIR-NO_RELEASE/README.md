# Run464 — Blender Python dependency repair and rig-driven juvenile transfer

**Research only. Visual verdict pending independent review; not a release.**

Run463 recovered the donor and owner reference successfully but Blender 4.0.2 exited after a missing NumPy module. The previous workflow installed NumPy only into the system Python, not Blender's bundled Python. Run464 installs NumPy into a dedicated temporary site directory using Blender's own Python and exports that directory through PYTHONPATH; it also checks for both GLBs and the metrics file rather than trusting Blender's process exit code alone.

The donor is the adult Barn Owl by vinish.dev, CC BY 4.0. This experiment uses its actual 52-joint skeleton, folded Idle pose, six original animations and 52,276-triangle mesh as a same-genus anatomical donor. It does not claim the donor is a juvenile or that hidden-side plumage is scientifically verified.

The target is the owner’s rightmost cream age-unknown mesoptile in the #172 v3 concept crop. The source image is one front view; no exact age or true side/back chick anatomy is asserted.

This run attempts two rig-driven juvenile proportion variants, soft cream recolouring and a low-contrast micro-down material. It also recovers selected Run462 output files because the previous archive job stopped at a grep/head SIGPIPE under pipefail; the prior Actions artifact itself had succeeded.

All original and derived models, Cycles renders, browser screenshots, machine audits, scripts/logs and checksums are retained here. WebGL screenshots use Ubuntu Chromium SwiftShader and phone-size emulation only, not a physical mobile GPU. No paid generation, credits or services were used.

**Do not release until front, three-quarter, strict side and rear visual review passes the user’s gates.**
