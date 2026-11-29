# Run463 failure review

- Timestamp: 2026-11-29 (Asia/Shanghai)
- Branch: `research/owl172-run463-vinish-juvenile-rig-transfer-no-release`
- Trigger commit: `6a1299bd27a3703110f9ad9bf8bb272328c669a4`
- Blender version observed in build log: 4.0.2
- `blender-build.log`: Python traceback at script line 8; `ModuleNotFoundError: No module named 'numpy'`; final line `Blender quit`.
- `blender-build.exit`: `0` despite the traceback. This exposed a false-success condition in the workflow.
- `browser-skipped.txt`: `Skipped: juvenile GLBs unavailable`.
- `independent-glb-audit.json`: both juvenile GLBs reported `available: false`.
- Donor artifact and pinned owner crop were recovered successfully; their exact byte counts and hashes are recorded in README.md and SHA256SUMS.json.
- Verdict: no derived model, no visual review, no WebGL QA, no release.
- Root cause: NumPy was installed for system Python 3.11, not Blender 4.0.2's bundled Python.
- Corrective route: install NumPy using Blender's own Python into a temporary target directory, add it to PYTHONPATH, and require output-file existence instead of trusting Blender's exit code.
- Run464 has been triggered on the same isolated research branch and writes to a separate `run464-BLENDER-NUMPY-REPAIR-NO_RELEASE` folder.
- No paid services, no main branch changes, and no changes to the 251-species production flow.
