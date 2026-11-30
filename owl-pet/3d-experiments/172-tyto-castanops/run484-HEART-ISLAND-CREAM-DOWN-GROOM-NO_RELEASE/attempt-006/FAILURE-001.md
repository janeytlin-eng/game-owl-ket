# Run484 attempt-006 — failure 001

Observed 2026-11-30.

The first CPU build reached the SDF mesh audit but failed before Blender export:
- Prepare stage succeeded.
- Build stage failed with `RuntimeWarning: invalid value encountered in power` at the analytic ellipsoid profile, followed by `body topology failed: watertight=False, components=1`.
- Blender export, GLB audit and WebGL2 stages were skipped.
- No GLB or renders were produced by this failed execution.

Root cause: `sin(pi*u)` can be a tiny negative floating-point value at the upper endpoint; raising it to fractional power 0.72 produced NaNs in the SDF width profile, opening the marching-cubes surface.

Correction already committed in `build_model_attempt006.py`: clamp the sine profile to [0,1] before the fractional power:
`ellipse = np.clip(np.sin(np.pi * u), 0.0, 1.0)`.

This record preserves the failure evidence. The next run must use the corrected builder and still pass the watertight check before Blender export. No paid endpoint was used.
