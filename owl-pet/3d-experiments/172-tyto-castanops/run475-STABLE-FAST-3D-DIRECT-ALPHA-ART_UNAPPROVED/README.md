# Run475 — Stable Fast 3D API endpoint mapping probe

Research-only. **API_DISCOVERY_ONLY / NO_RELEASE. No 3D generation was performed.**

The pinned #172 rightmost chick crop was submitted once to the public anonymous Stable Fast 3D Space, but the selected endpoint was misclassified. The Gradio API schema labels the `/lambda` input as **HDR Env Map**. The actual dependency graph binds it to the HDR environment-map file selector (component 20), not to the generation button. Its response was an `env_map` update object, not a GLB.

The real generation path is `/run_button`, triggered by the Run button (component 13). It depends on hidden state components 1 and 2, populated by the input-image change callback `/requires_bg_remove`. Run474's browser attempt reached the Run UI but produced an Error and no GLB. Run475 therefore did not solve the Space's generation failure; it only exposed the endpoint-mapping mistake.

- Provider: public Hugging Face Space stabilityai/stable-fast-3d; no token, paid endpoint or account.
- Input: pinned rightmost #172 v3 chick crop; SHA-256 is recorded and verified.
- No GLB was produced. Blender and WebGL audits were correctly skipped.
- SwiftShader phone-size testing remains a software smoke test, not physical-device certification.
- Stability AI Community License would require registration, attribution and entity eligibility review before any release.

See POSTMORTEM.md, corrected-status.json, gradio-api.json and direct-endpoint.log. Do not repeat the `/lambda` call. The next SF3D attempt must use the actual `/run_button` event with its hidden state chain, or move to another free model if the Space continues to error.

No paid credits, token, subscription or paid fallback. This archive is isolated from main, the live owl-pet prototype, source concept art and the 251-species production pipeline.
