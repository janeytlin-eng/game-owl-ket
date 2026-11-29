# Actual review — #56 *Bubo virginianus* v8

## Review result

`PASS_WITH_LIMITATIONS` as a concept plate; `scientifically_verified=false`. This is a new full-plate candidate, not a pixel-level edit of v7. The original v7 PNG could not be retrieved through the current connector's binary read path, so the prior v7 review text was used as historical context and v7 itself was not visually re-compared this run.

## Actual inspection performed

Opened the complete 1536×1024 PNG and separate crops of the juvenile and adult birds. Verified file type, dimensions, byte count and SHA-256.

- **Species identity:** the two adults show conspicuous ear tufts, yellow eyes, dark hooked bills, pale throat crescents, mottled brown upperparts, strongly barred pale underparts and feathered tarsi. The group reads consistently as Great Horned Owls.
- **Adult sex presentation:** male and female share the same plumage. The female is moderately fuller/larger, not dramatically scaled; this is consistent with the direction of the Kansas adult mass sample but is not a measured height ratio.
- **Juvenile plumage:** the breast/belly down is now diffuse and short, without the prior review's regular dangling filaments, rope-like strands or small arc/ring pattern. The folded wing is formed and barred but smaller/softer than the adult wings; the body remains visibly downy. This is compatible with the known-age 38–48-day photographic examples, without assigning the illustrated bird that age.
- **Juvenile action and support:** both feet contact and grip the same broad branch; the body is upright and supported. No flight, leap or independent-feeding action is implied.
- **Nest/environment:** woodland branch/perch only; no active nest, eggs, nest box or unsupported nest-material claim.
- **Layout/text:** exactly three birds; title, scientific name, role labels and “CONCEPT PLATE · SCIENCE PENDING” are legible. All birds and visible feet remain inside the frame.

## Issues and boundaries

- The juvenile wing's fine barring is stylized and not a measured feather-by-feather reconstruction; retain as a visual concept only.
- The tail is partly hidden, so its developmental length is not independently judged.
- Exact juvenile age, sex, subspecies, flight ability and iris chronology remain unknown.
- The original v7 image was not available for a direct before/after pixel comparison. The prior review reported that v7 still had residual filaments; v8's inspected result removes that visual pattern, but a comparative edit claim is not made.

## Problem → evidence → change → recheck

- Problem from prior v7 review: residual regular dangling down filaments and small arc/ring shapes remained after the prior texture-only attempt.
- Evidence: Hoffmeister & Setzer 1947 pp.165–166 and International Owl Center age-chart PDF p.14 show developing/formed wing feathers coexisting with downy immature body plumage; the 48-day photograph shows diffuse body fluff, not a regular mane of long strands.
- Change: full-plate v8 rebuild with diffuse short down, a formed but folded wing, age-unknown label and two-foot branch support.
- Recheck: full image and juvenile/adult crops opened; the previously reported filament pattern is absent in the inspected v8. No further edit was judged necessary in this pass.

## Archive and ledger

- Local PNG: `/mnt/data/56-bubo-virginianus-v8.png`
- SHA-256: `5346550039d1022d8311e2560e4ac78af393a9ee40729285ea564244b0f9e61e`; 3,268,198 bytes; 1536×1024.
- GitHub image upload: blocked before binary write because the current GitHub connector exposes text/base64 blob operations but no local-path binary upload; the PNG blob fetch path rejects non-UTF-8 data and the Contents API base64 response was empty for this 3.27 MB file.
- Canonical `owl-pet/production/BATCH_STATE.json` remains unchanged after the 4.1 MB state update failed at connector transport. Therefore this cycle is not VERIFIED and must not be credited; current batch remains 2/6, next cycle 3.
