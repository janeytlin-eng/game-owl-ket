# Run465 visual and technical review — ART_REJECTED / NO_RELEASE

## Visual result

The exact owner reference crop shows a compact, rounded, cream-white mesoptile chick: thick short down, a broad heart-shaped facial disc with a tapered lower point, large dark eyes, a very short wing buried under down, a concealed tail, and both feet tucked under the body.

Both generated GLBs remain recognizably adult Barn Owls. The front views retain an elongated, narrow torso and a small, nearly round adult facial disc. The three-quarter and strict side views expose long layered flight-feather structures; the rear view exposes a full adult feather stack and tail. The legs and toes remain adult-like and visible. Recoloring the source feather textures to warm cream changes hue and roughness but does not create short, dense down or the soft silhouette of the reference. Variant v2 is somewhat wider and shorter than v1, but the difference is insufficient; neither variant approaches the target juvenile proportions.

Side and rear geometry is internally consistent with the donor, but that consistency is consistency of the wrong adult morphology. A successful 3D load is not a visual pass.

## WebGL evidence

- 16 actual Three.js captures: two GLBs × desktop (1280×800) and phone-size emulation (390×844) × front, three-quarter, side and rear.
- All 16 loaded through Chromium WebGL2; glError=0 in every capture.
- Both variants render 52,276 triangles. Browser emulation is software-rendered with SwiftShader; it is not a physical phone/GPU benchmark.
- Technical WebGL smoke test: PASS. Mobile-device performance: NOT TESTED.

## Mesh audit

- Both GLBs are valid glTF 2.0 containers with matching declared byte lengths.
- Each contains 33,889 vertices, 52,276 triangles, seven mesh objects, seven materials and seven embedded images.
- All vertex coordinates are finite; no degenerate faces were detected by the independent Trimesh audit.
- The armature was baked into static geometry: zero skins and zero animations remain in the exported GLBs. These are not animated electronic-pet assets.
- File sizes: v1 2,766,180 bytes; v2 2,673,400 bytes.

## Render and tooling caveats

The Blender Cycles four-view renders were framed incorrectly: the subject occupies only a small portion of each 600×600 image. They are retained as evidence but not used as the primary visual judgement. The browser captures frame the exported GLBs clearly and are the basis for the rejection above.

The first independent-audit workflow step could not produce its JSON on the runner because the global PYTHONPATH added for Blender exposed Ubuntu Python 3.12 NumPy binaries to the separate Python 3.11 audit interpreter; it failed with No module named numpy.core._multiarray_umath. The audit was independently rerun locally with NumPy 2.3.5 and Trimesh 4.11.1; the resulting independent-glb-audit.json is archived here. The next workflow revision scopes PYTHONPATH to the Blender build step only. This does not change the browser QA result.

## Decision

**ART_REJECTED / NO_RELEASE.** The NumPy dependency failure is solved, and the donor-to-GLB pipeline now runs. The donor itself is unsuitable as a near-final juvenile: texture recolouring and mild rig proportion transfer cannot remove its adult feather anatomy, produce the required heart-shaped face, or create the thick cream down silhouette. Do not promote either GLB into the live owl-pet prototype.

Next exploration should change the geometry source or perform a dedicated juvenile sculpt/remesh that preserves the face and eyes while replacing the adult flight-feather shell with a coherent downy volume. Do not repeat another texture-only recolour of this donor.
