# 56 · Great Horned Owl · *Bubo virginianus* · v11 recovery candidate

**Run:** 20261129T055537Z-cycle3-56-bubo-virginianus-v11 · **Batch:** 20261129T0128Z · **Cycle:** 3/6 (uncredited)  
**Status:** RESEARCH_READY / IMAGE_GENERATED / REVIEWED; ARCHIVED and VERIFIED blocked.  
**Current name:** *Bubo virginianus* (Gmelin, 1788). **Historical name:** *Strix virginiana* (ITIS TSN 177884).  
**Species accounting:** #56 is an existing-species revision/duplicate of #14, not a new unique species. Unique count remains 207/251.

## Repository reconciliation and recovery

- The latest prior cycle-3 run is `20261129T054225Z-cycle3-56-bubo-virginianus-v10`. Its run record and released lease were read. It reports the oldest PARTIAL batch `20261129T0128Z` at 2/6, `next_cycle=3`, no other PARTIAL batch, and no active lease.
- The v10 local image named in that run record was not present in this run's mounted workspace. The available #56 v9 candidate was reopened as a reference; no v8/v9/v10 image path was found in the current manifests in the prior reconciliation. The last remotely archived #56 version remains v7.
- `owl-pet/production/BATCH_STATE.json` was fetched from main and returned blob SHA `cbd434a23b76a3c2ab38fcd7f9f20eae079f269d`, but the connector returned an empty content payload even when a line window and base64 encoding were requested. The canonical ledger was not overwritten or reconstructed from incomplete data.

## Research read this run

### GHO-FRANK-LUTZ-1997 — original field study, freshly re-read

- Frank, R. A. & Lutz, R. S. (1997), USDA Forest Service GTR NC-190, pp. 185–189. Original full text: https://research.fs.usda.gov/download/treesearch/15478.pdf ; institutional record: https://research.fs.usda.gov/treesearch/15478
- Printed p. 185 states reversed sexual size dimorphism and gives refuge female mean mass 1,388 g versus male 1,194 g.
- Printed p. 186, Table 1: male mass 1,194.7 g (SE 27.7; n=10), female mass 1,388.3 g (SE 52.6; n=6 per footnote 2), p=0.003. Wing chord is 351.3 mm male versus 360.4 mm female, p=0.383. This corrects the p=0.057 value in the v10 record; see `research/SOURCE_CORRECTIONS.md`.
- Printed p. 187: nest structures included old raptor and Black-billed Magpie nests, an artificial raptor nest structure, buildings, and cottonwood crooks without nesting materials.
- Limits: local Rocky Mountain Arsenal population; small sample for female mass; do not translate these measurements into an exact illustration height ratio or universal nest type.

### GHO-BROOKS-ARNOLD-2005 — original specimen morphometrics, freshly re-read

- Brooks, D. M. & Arnold, K. A. (2005), “Unusual Tail Measurements of *Bubo virginianus* from Texas,” *The Southwestern Naturalist* 50(4):498–501. Full text: https://usgs-cru-individual-data.s3.amazonaws.com/jwcain/intellcont/Cain%20et%20al.%202005%20SWN50_506_513-1.pdf
- Printed p. 499, Table 1: among 47 adult known-sex Texas specimens (28 males, 19 females), female mean unflattened wing chord is larger in the nominate, *pallescens*, and intergrade categories. The tail direction is not uniform: male *pallescens* mean tail length (206.0 mm) exceeds female (202.5 mm).
- Limits: small Texas-only specimen sample and subspecies assignment based primarily on ventral coloration. Supports direction, not a fixed body-height multiplier.

### Reused Mikkola guide and prior evidence

- Reused source ID: `WHSO-MIKKOLA-2013`, printed pp. 262–264 (PDF pp. 264–266), from the prior v10 text extraction: adult sexes share plumage; females average heavier; the immature mesoptile is pale brownish/dull yellow and fluffy on mantle/back, with less distinct barring below and less conspicuous ear tufts; p. 264 caption describes a large immature still begging from a female in September.
- The guide was found in the Library again, but this run's attempt to read pages 264–266 with images failed internally. No fresh page-image inspection is claimed; prior text extraction is reused.
- Reused prior IDs for immature plumage/photo context: `GHO-HOFFMEISTER-SETZER-1947`, `GHO-IOC-AGECHART-2017`, `GHO-USFWS-FLEDGLING-2021-11-26`. These were not freshly re-read this run.

## Evidence → design boundaries

- Adults: same plumage; yellow irises, prominent ear tufts, dark hooked bill, pale throat patch, mottled brown upperparts, barred underparts, feathered tarsi and strong talons.
- Sex-size cue: female may be modestly fuller/larger; no exact standing-height ratio is asserted.
- Juvenile: an age-unknown older immature with buff residual down and partly formed barred wing feathers; ear tufts are less conspicuous. Do not claim exact age, sex, first-flight timing, or subspecies.
- Posture: each bird has both feet visibly gripping the same branch. No unsupported hovering or flight.
- Habitat: open woodland/woodland-edge is a presentation setting; branch is a perch, not a nest. Do not invent nest materials.
- Unknown: exact individual age, sex, first-flight status, subspecies, precise pair size ratio, and nest location.

## ImageGen prompt record

The original tool-call prompt string is not exposed as a retrievable text artifact. The following is a faithful reconstruction, not a verbatim call capture:

> Create a warm, museum-quality natural-history field-guide plate in the project's approved parchment, fine double-border, watercolor/colored-pencil style. Show exactly three Great Horned Owls (*Bubo virginianus*) on one continuous natural branch: adult male on the left, age-unknown older juvenile in the center, adult female on the right. Preserve yellow irises, prominent ear tufts, dark hooked bill, pale throat, mottled brown upperparts, barred underparts, feathered tarsi and strong talons. Adult male and female have the same adult plumage; show the female subtly but visibly fuller/larger, without a numeric ratio or exaggerated dimorphism. The juvenile has buff residual down plus partly formed barred wing feathers and less conspicuous ear tufts; label the age exactly “AGE UNKNOWN” and do not assign months, sex, or first-flight status. All six feet visibly grip the branch with plausible balance. Use an open woodland edge; branch is a perch, not a nest. Keep exactly three birds, clean readable labels, and the footer “CONCEPT PLATE · SCIENCE PENDING.”

## Local image files — not archived in GitHub

| Role | Path | Bytes | SHA-256 |
|---|---|---:|---|
| Selected raw ImageGen output / v11 candidate | `/mnt/data/56-bubo-virginianus-v11.png` | 3,448,523 | `3dfd5dd5be79813a9ba59bdcedd2853b324af435c64e627e96e80aca11405aab` |
| Male review crop | `/mnt/data/56-bubo-virginianus-v11-male-review.png` | 764,743 | `df479edd855d44946e7c998055c958278384198bb6a6643b4481da3944f1ea1d` |
| Juvenile review crop | `/mnt/data/56-bubo-virginianus-v11-juvenile-review.png` | 633,137 | `c595a776c43e57d060e1162530dfabb33881d0db2712a272753651078e5b5cdd` |
| Female review crop | `/mnt/data/56-bubo-virginianus-v11-female-review.png` | 760,212 | `4bbcda3203dbf6eb752a6846829935d9865fef63be4151fcbc4a35f0be29e5d3` |

Selected ImageGen generation ID: `134530a6-952c-4124-9139-5e240d674a6e`. Four generation calls were made during recovery: the selected #56 candidate, two rejected #56 variants that introduced unsupported 6–9 / 6–8 month labels, and one rejected wrong-species #57 (*Asio flammeus*) output. Rejected variants are not production assets and are not in any manifest.

## Production result

Visual review: PASS_WITH_LIMITATIONS. Scientific verification: false. The selected candidate includes an AGE UNKNOWN label, matching adult plumage, a modest female-larger cue, a down-plus-formed-wing juvenile, and branch support. Exact original PNG archive/readback is blocked. `fal.upload_attachment` returned `BLOCKED_FILE_REFERENCE` for both the current ImageGen attachment and the selected file reference. GitHub's available binary path requires a complete base64 payload; no local-path binary upload action is exposed in the connected tool set. No image blob, manifest entry, or remote byte readback exists. Do not credit cycle 3 or advance to cycle 4.


## 2026-11-29 archive-resume research addendum

### Newly read institutional source: GHO-CORNELL-BIRDCAMS-FAQ-2022

The Cornell Lab of Ornithology Bird Cams FAQ was opened and read at https://www.allaboutbirds.org/news/bird-cams-faq-great-horned-owl-nest/ (published 2022-01-24; accessed 2026-11-29). Relevant sections: adult sex appearance, HTML lines 187–190; juvenile feather sequence, lines 230–232; nestling behaviour and branching, lines 256–279; fledging, lines 282–285. The FAQ reports adult females as heavier but otherwise similar in appearance; describes an age-progressive white-down → buff/grayish mesoptile → emerging juvenile feather sequence; and reports climbing/branching around day 40, short flights around seven weeks and flight-capable fully feathered young around days 45–49. It also stresses the species' diverse use of existing nests and other sites, with no nest-building.

**Design consequence (inference):** the age-unknown older immature on a branch is a defensible conservative stage; no exact age, flight status or nest site is assigned. The branch remains a perch, not a nest. The FAQ is secondary and its ages are not treated as a universal developmental clock. Full source metadata and crosswalk are in research/SOURCE_INDEX.md under GHO-CORNELL-BIRDCAMS-FAQ-2022.

The uploaded Mikkola guide was re-found in the Library; searchable extracted text for printed pp.262–264 remains available. A fresh PDF page-image read for PDF pp.264–266 again failed internally, so no new image inspection of those pages is claimed.
