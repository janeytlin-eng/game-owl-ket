# 2026-11-29 — #56 Bubo virginianus v11 archive recovery

**Result: PARTIAL / ARCHIVE_BLOCKED. No cycle credit.**  
**Run window:** 2026-11-29 14:30:45–14:49:10 +08 (18m25s).  
**Batch:** 20261129T0128Z remains 2/6; next_cycle=3. Other PARTIAL batches: 0.  
**Unique species:** 207/251 before and after. #56 is a revision/duplicate of #14, not a new species.

## Work actually completed

- Read the canonical BATCH_STATE first, verified the oldest PARTIAL batch and next cycle, and confirmed no valid active lease. The previous v11 candidate was recovered from the mounted workspace rather than regenerated; this reused the already-complete IMAGE_GENERATED stage.
- Re-opened the complete 1536×1024 image and independently created/opened male, juvenile and female crops. Recomputed the original PNG metadata: 3,448,523 bytes; SHA-256 `3dfd5dd5be79813a9ba59bdcedd2853b324af435c64e627e96e80aca11405aab`.
- Review remains **PASS_WITH_LIMITATIONS**: same adult plumage; female subtly fuller without a numeric height ratio; juvenile has residual buff down and formed barred juvenile feathers, less conspicuous tufts, and AGE UNKNOWN; all six feet are supported on one branch. The branch is a perch, not a nest. No visual edit was indicated. Scientific verification remains false.
- Re-found the uploaded Heimo Mikkola guide in the Library. Searchable extracted text for printed pp.262–264 was available and reused. A fresh PDF page-image read for PDF pp.264–266 failed internally again; no fresh page-image inspection is claimed.
- Newly read Cornell Lab of Ornithology’s “Bird Cams FAQ: Great Horned Owl Nest” (2022-01-24), sections at lines 117–119, 187–190, 230–232, 275–279 and 282–285. It supports female-heavier/similar adult appearance, an approximate down-to-mesoptile-to-juvenile feather sequence, branching around day 40, short flights around seven weeks and diverse nest-site use. It is a secondary institutional synthesis; its age estimates were not applied as an exact age for this individual.
- Added stable source ID `GHO-CORNELL-BIRDCAMS-FAQ-2022` and taxon/topic crosswalk to `research/SOURCE_INDEX.md`. Six existing source IDs were reused; Frank & Lutz’s p=0.003 correction remains in `research/SOURCE_CORRECTIONS.md`.

## Exact blockers

1. `fal.upload_attachment` returned `BLOCKED_FILE_REFERENCE` for the tool-uploaded image file. The GitHub connector's `create_blob` requires a complete base64 byte string and exposes no local-path binary upload action. The Files image pointer is not the original byte stream.
2. No GitHub image blob or manifest entry was created. Exact remote byte/hash/size readback is therefore impossible.
3. The canonical BATCH_STATE update initially hit an H2 body error. Retrying with minified JSON succeeded without dropping ledger history. The final ledger records ARCHIVE_BLOCKED, keeps the batch at 2/6 / next_cycle=3, and releases the lease.

## Durable evidence and commits

- Source index: `research/SOURCE_INDEX.md` — commit `e44763c168b4690a799f7968162729fd87117d80`, blob `f2784c592a5728128df441e384ad29d0c5a7321e`.
- Research addendum: `research/species/56-bubo-virginianus-v11.md` — commit `206851ab0c986946af3dfa1dba7f6621ad7fd758`.
- Independent review addendum: `research/reviews/56-bubo-virginianus-v11-review.md` — commit `4fa61d964ae89272e2e2571abb4523973282d5a8`.
- Canonical batch ledger / lease release: commit `2d05c91e510a6066a6a888f003808de2bf5ef39d`.
- Lease sidecar release: commit `2fb8d03b4fd0f0c87edb704039269daa08f99f18`.
- Run record: `production/runs/20261129T1430Z-cycle3-56-bubo-virginianus-v11-archive-resume.json` — commit `c152fc252c6130fd95f706940f1089b7719cb779`.

## Next step

Retry an exact-byte binary upload route for `56-bubo-virginianus-v11.png`. Do not start cycle 4 or credit cycle 3 until the original PNG is committed, read back with exact byte count and SHA-256, the concept/production manifests are updated, and the canonical batch ledger is credited.

The recovered original is local-only at `/mnt/data/56-bubo-virginianus-v11.png`; this is not a GitHub archive.
