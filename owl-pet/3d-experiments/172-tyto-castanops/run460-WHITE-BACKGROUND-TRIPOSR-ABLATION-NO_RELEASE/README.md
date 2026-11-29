# Run460 — RGB background composite TripoSR ablation — NO_RELEASE

This isolated experiment tests a specific failure hypothesis from Runs458–459: the clean RGBA chick crop was passed to TripoSR with transparent pixels whose stored RGB was black, and both reconstructions produced a large dark cuboid. Run460 composites the *same pinned RGBA source* onto two opaque, uniform backgrounds (pure white and warm off-white) before reconstruction. Both variants use the same TripoSR CPU model, same foreground setting, same crop and same browser QA. This isolates background handling rather than changing geometry, crop, or model.

Source crop Git blob SHA-1: `d8a969a3fe0d9a7955196e4cd8f4327cd20f8534`.
Shape Studio 0.1.7 wheel SHA-256: `11222ee67e338bdcb08ded061562b266fdf41df247a78eb445f14233f0543b17`.
Model: TripoSR (MIT), CPU; Shape Studio (Apache-2.0). No paid API, no credits, no external purchases.

Both outputs are research candidates only. The run records native GLB topology, real eight-axis Three.js WebGL2 desktop and 390×844 phone-emulation screenshots, orbit interaction, GL errors, and contact sheets. Software WebGL/phone emulation is not physical-device GPU, FPS, thermal, or battery certification. A successful GLB export or WebGL load is not visual approval.

**Isolation:** this branch is based on Run459 and only writes under this Run460 evidence folder plus its dedicated workflow/trigger. It does not modify `main`, the 251-species production flow, production manifests, the original concept, or deployment.


## Independent visual review — ART_REJECTED

The two opaque RGB composites did **not** remove the cuboid. The eight-view desktop and 390×844 phone-emulation contact sheets show the same failure in both variants: a dark, rectangular, box-like volume dominates the model; the owl's cream face/down appears mainly on one face, while the opposite and lateral views remain block-like or reveal an artificial shell. The warm off-white background is marginally different in tone but does not change the topology or silhouette in a useful way.

The mesh audits and browser tests are technically clean (GLB v2, declared lengths match, watertight, WebGL2 loads, 0 GL errors, orbit changes), but these are runtime checks, not art approval. The pure-white variant has 97,304 vertices / 194,524 triangles / 45 connected components; warm off-white has 87,157 vertices / 174,258 triangles / 26 components. Both fail the visual gate.

**Decision: ART_REJECTED / NO_RELEASE.** Do not use either GLB as the pet, and do not promote them to production. The experiment isolates background RGB as insufficient; the next useful step is to change the reconstruction's foreground/background handling or inspect whether the background cuboid can be separated without destroying the chick geometry. No main or 251-species workflow changes.
