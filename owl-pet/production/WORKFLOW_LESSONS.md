

## 2026-11-08 — never stream >786 KiB binary through one shell-output result

**Problem:** #31's first archive commit preserved paths but truncated five large bodies near 786 KiB. Git path existence and blob equality to the upload response were insufficient because the upload input itself had been truncated.

**Fix applied:** split local files into 600000-byte chunks (divisible by 3), base64 each chunk, concatenate, then create the Git blob. Verify immutable tree blob *and exact size* before credit.

**Status:** applied to #31 repair; final verification is a separate required stage.


## 2026-11-08 — “fully feathered immature” still requires a wing/tail contour check

**Problem:** #31 v5 correctly used a dated fully feathered immature reference, yet the first render retained a long mature-looking folded wing and tail.

**Evidence/application:** the dated reference supports the stage, yellow eyes and branch support, while the morphology synthesis supports weaker lower barring and browner tail bars; neither licenses a fully mature wing/tail contour. A center-bird-only edit compacted and softened the wing and shortened/browned the tail.

**Verified visual result:** the edited full plate, transport master and three subject crops were opened; the immature correction held without material drift in adults, text, cavity context or support. Apply this as a review trigger for older immatures, not as an exact feather-age rule.


## 2026-11-08 — juvenile crown evidence does not license adult wing organization

**Problem:** #30 v5 initially rendered the evidence-supported spotted juvenile crown correctly but paired it with a long folded wing and neat adult-like white covert rows.

**Evidence/application:** the sources support a juvenile/fledgling stage and yellow iris, not adult-complete wing organization or a flight threshold. A targeted edit shortened and softened only the center bird's wing and removed neat adult-style rows while retaining full branch support.

**Verified result:** edited full plate, archival master and juvenile crop were opened; the correction held without material drift in adults, labels or habitat. Apply this as a review trigger, not a universal claim about exact feather timing.


## 2026-11-08 — stage-specific action can be added without inventing age

**Problem:** juvenile plates can become static, while forcing an exact day-age from a field narrative would overclaim.

**Evidence/application:** BirdLife South Africa's directly observed African Barred Owlet sequence reports newly fledged chicks staying near the nest, making short hops and stretching flight muscles. #29 v5 therefore uses a fully supported one-wing stretch and explicitly avoids airborne flight or exact age.

**Verified result:** the full plate and three crops passed review without mature juvenile wing/tail anatomy. This rule is validated for this evidence pattern, not generalized to species lacking comparable direct observation.


## 2026-11-06 — conflict rule applied to #135 v4

**Problem:** a prior revision translated a one-pair specimen direction into an explicit female-larger visual ratio. **Evidence:** Mees has only one adult per sex; Mikkola explicitly states there are no sexual-size data. **Change applied:** retain pose asymmetry but keep adults at comparable apparent scale. **Observed validation:** the new plate was opened in full and crop; poses remain distinct without a size claim. This is a verified prompt/review rule application, not population-level science verification.


## 2026-11-06 — #136 v4 verified application

For taxa diagnosed by absence of white, write the negative as a whole-body identity rule and inspect facial, scapular and belly crops; warm-buff highlights must not drift to white. #136 v4 applied and visually passed this rule, without upgrading science status.


## 2026-11-07 — #138 v4 wing–tail relation verified application

**Problem:** a first render inverted a primary juvenile field mark by extending the tail beyond the folded wing; a first edit then hid the tail too completely to review the relation. **Evidence:** the dated 2017 field account says formed wings projected beyond a short dark tail. **Change applied:** use a relation-specific edit—retain a small short dark tail fringe ending before the folded wing tip—then open both the full frame and juvenile crop. **Observed validation:** the long-tail inversion is removed and natural branch support remains. Because the boundary is partly occluded, record PASS_WITH_LIMITATIONS and keep scientific status false. This is a verified production/checking rule: relational morphology needs a dedicated crop, and “not visibly wrong” is not the same as “fully verified.”


## 2026-11-07 — #139 v4 single-specimen juvenile cue

**Problem:** an image model expanded “retained juvenile feathers on one specimen” into a generally mature, long-winged small adult. **Evidence:** the primary description supports only scattered pale juvenile crown/nape feathers; the guide explicitly says juvenile undescribed. **Change applied:** constrain the figure to an age-unknown older immature, close the eyes, shorten/soften the formed wing, conceal most of the tail, and inspect a dedicated crop. **Observed validation:** the long hard wing/tail impression was reduced while natural support and the one evidenced juvenile cue remained. Rule validated for production: a single specimen cue must remain local to its feather tract and must not be generalized into an invented whole-stage plumage.


## 2026-11-07 — #140 *Otus rufescens* v4
- **Problem observed across earlier versions:** juvenile descriptions often establish color/texture but not day age, flight capacity or full feather chronology.
- **Evidence rule:** when a source explicitly documents a downy chick and color zones but not chronology, select a fully supported resting pose, conceal mature remiges/tail, and label age unknown; do not infer a cavity or fixed sex-size direction.
- **Applied:** #140 v4 used near-equal adults and a moss/leaf-supported downy chick with no mature wing/tail claim.
- **Verified in this image:** full plate plus adult/support and chick crops were opened; all contacts and juvenile boundaries passed without edit. This validates the prompt/check rule for this case only, not all owl species.


## 2026-11-07 — #141 partial-tarsus and juvenile-wing correction

**Problem:** the initial model expanded “distal 6–9 mm bare” into a mostly bare adult tarsus and gave an age-unknown juvenile a long hard adult-like folded wing. **Evidence:** Mikkola restricts the bare adult portion to the distal tarsus and describes the juvenile only as fluffy/adult-like with narrow head/crown/neck bars. **Change applied:** extend adult leg feathering almost to the toes, leave only a narrow distal band bare, shorten/soften the juvenile wing and conceal most of its tail. **Observed validation:** the full plate and dedicated adult/support and juvenile crops were opened; both overclaims were removed while all feet remained supported. Production rule validated for this case: numeric partial-feathering limits must be stated as a visible anatomical boundary, and unknown flight stage requires soft short wing language plus crop review.


## 2026-11-07 — #142 down-remnant juvenile boundary

**Problem:** the model translated a down-remnant juvenile into a fluffy bird carrying a long, hard, adult-barred wing. **Evidence:** the guide documents down remnants and juvenile colour zones but not flight stage; the photographic comparator shows a compact mostly hidden wing/tail. **Change applied:** a juvenile-only edit shortened/softened and mostly concealed the wing, concealed the tail, and normalized dark-neutral eye alignment while retaining two-foot fork support. **Observed validation:** full plate plus juvenile and adult/support crops were opened; the unsupported maturity claim was removed. Rule validated for this case: “fluffy” alone does not prevent adult-wing leakage; explicitly combine compact/hidden wing, concealed tail and crop review.


## 2026-11-07 — #170 prepared-skin immature boundary: tail maturity needs its own check

- **Problem:** even when an age-unknown immature is prompted with a short soft wing, ImageGen may still give it a long, fully exposed, regularly barred adult tail.
- **Evidence:** Lowery & Newman 1949 pp.2–3 describe prepared immature material but do not supply exact age, flight ability or a continuous wing/tail growth series.
- **Applied:** edit the immature only; end the wing high above the feet, hide nearly all of the tail, retain bilateral branch support and keep the adult sex-palette comparison unchanged.
- **Verified in this asset:** the edited full-colour plate, 64-colour transport plate and immature crop were opened; the adult-style long tail was removed and support preserved.
- **Reuse boundary:** for sparse skin-based immature evidence, prompt and inspect wing maturity **and tail exposure separately**. This is one validated application, not a universal owl development schedule.

## 2026-11-07 — Calendar-age evidence is not a nest-stage clock (applied and visually verified)

- Problem: a banding study's HY/juvenal-plumage category was previously converted into a precise cavity-threshold stage.
- Evidence boundary: Pyle et al. 2004 gives calendar-age plumage characters, not exact day, nest position, first-flight ability or a universal iris timetable.
- Applied change: #26 *Glaucidium siju* v5 moved the juvenile to a broad living branch, kept it low and fully supported, and made wing/tail cues soft and subordinate; no nest-stage or flight claim.
- Validation: original, transport and juvenile crop reopened; the juvenile retained the documented unmarked-back/streaked-underpart direction without adult wing rows or a long adult tail. Rule is verified for this plate only, not universal across owl species.

## 2026-11-07T22:59:17.142+08:00 — Flight evidence does not require a flight pose

When primary sources say a recent fledgling can fly but lands poorly, that evidence does not justify depicting flight. If feather sequence and landing ability are not individually documented, use a fully supported low perch and keep wings compact. For adult sexual dimorphism reported as overlapping linear measurements, show only a modest directional difference rather than categorical female gigantism. Applied and visually rechecked on #27 *Glaucidium passerinum* v5; effectiveness is limited to this plate until later cross-species review.


## 2026-11-07 — Behavioural-age intervals are not visual day-age calibrations

- **Finding:** independent secondary sources may agree on a 27–32-day cavity-departure interval without providing a primary daily feather or iris sequence.
- **Applied:** #28 v5 replaced “approximately 31-day appearance” with an age-unknown recent fledgling; kept only supported behaviour (near nest, parent-dependent, low support) and conservative juvenile directions already indexed.
- **Verified:** the generated plate passed whole-image and crop review without an edit: short/soft wing, short/mostly hidden tail, dim indeterminate iris, six-foot support, no flight claim.
- **Rule:** never translate a behavioural fledging interval into exact visual age unless a readable age-linked growth/photographic series supports it. Record the applied life stage and unresolved chronology separately.

## 2026-11-11 — Archive transport must be verified as bytes, not inferred from a successful ref update

- **Problem:** the #102 archive commit moved `main`, but two large PNG objects were only about 786 KB and four JSON files contained unescaped/truncated content; a successful commit/ref update therefore did not prove a valid production archive.
- **Applied:** preserved the old commit for audit, restored the last valid ledger/manifests, regenerated the asset from the persisted full prompt, opened the full plate and three role crops, and uploaded binary content in 300,000-byte raw chunks with an exact expected base64-length check before blob creation.
- **Validation required:** compare remote Git blob SHA and byte size for every image alias, parse every canonical JSON manifest from the immutable commit, and only then write `VERIFIED` and ledger credit.
- **Reusable rule:** connector success is only a transport event. Production success requires immutable path, blob, byte and parse evidence; a scratch path or ref update alone is not archival proof.

## 2026-11-11 — Preserve source conflicts instead of averaging them into invented traits

- **Finding:** #106 *Strix albitarsis* has two accessible institutional accounts describing dark eyes, while a blocked prior guide snippet and a secondary account point toward orange/yellow eyes.
- **Applied:** v4 uses very dark brown adult irides with restrained warm reflections, documents the conflicting material, and remains scientifically unverified. No speculative second edit was made merely to blend contradictory color claims.
- **Validation:** full plate plus adult and juvenile crops were opened; the result preserves the selected evidence boundary without bright iris discs, clone adults, adult-hard juvenile wings or nest-like geometry.
- **Reusable rule:** when sources conflict, select the best actually read evidence for the concept, retain the conflict and confidence limit in the record, and never present an aesthetic compromise as a resolved scientific fact.

## 2026-11-12 — “Non-flying but moves among branches” requires a contact-specific pose

- **Problem:** a field report that a young owl moves among branches can be over-expanded into flight, wing-flapping, fledged remiges or an unstable one-foot pose.
- **Evidence boundary:** Brosset & Erard 1986 p.226 explicitly document about-50-day and other non-flying *Ketupa leucosticta* young moving among branches, and state that the nest was not found; no daily feather sequence is supplied.
- **Applied:** #168 v4 uses a low supported step with one foot on each connected branch surface, short rounded soft wing, hidden short tail, no airborne gap and no invented nest.
- **Verified in this asset:** full plate plus dedicated young crop were opened; bilateral support and conservative wing/tail maturity passed without edit.
- **Reuse rule:** translate locomotion evidence into the least capable evidenced action and specify visible contact geometry; do not infer flight, a nest or a complete age-linked plumage from locomotion alone.


## 2026-11-13 — local diagnostic marks need tract-specific placement checks

- **Problem:** #169 v3 omitted a museum-account posterior-crown white patch while its age-unknown mesoptile still carried a long adult-hard wing and exposed tail.
- **Evidence boundary:** Bouet 1961 p.619 places the white patch specifically on the posterior crown, not the scapulars; the mesoptile record supports formed remiges/rectrices but not adult-complete proportions or flight.
- **Applied:** #169 v4 adds only a small crown patch behind/between the tufts, explicitly forbids white shoulder migration, compacts/softens the mesoptile wing and hides most of the tail while preserving two-foot branch support.
- **Verified in this asset:** the full plate and three role crops were opened; crown location, absence of white shoulders, compact young wing/tail and support all passed without edit.
- **Reuse rule:** when evidence names a small feather tract, prompt its anatomical location and inspect both the target tract and common leakage sites; separately review wing and tail maturity even when a source says juvenile feathers are “adult-like”.


## 2026-11-13 — mass dimorphism and downy emergence need separate visual translations

- **Problem:** a large male–female mass difference can leak into an exaggerated height ratio, while a report that downy young leave a nest hole can leak into unsupported flight.
- **Evidence boundary:** Debus 1993 pp.171–172 reports Tasmanian mean masses of 525 g male and 850 g female and a 12.8 dimorphism index; p.187 says young may leave the hole while still downy. Neither passage supplies a body-height ratio, exact young age or first-flight threshold.
- **Applied:** #172 v4 expresses the adult difference mainly through female body fullness/darker tone with only moderate height difference, and shows the young taking one low two-foot supported step at the hollow lip.
- **Verified in this asset:** full plate plus three role crops were opened; no giant-height caricature, airborne gap, mature young wing or exposed mature tail was found. Reuse this as a prompt/review rule, not as a universal Tytonidae growth schedule.


## 2026-11-13 — recurring morphology defects belong in generation constraints and crop gates

- **Problem:** #173 v3 required an edit because short-tuft evidence leaked into tall theatrical ear tufts and an age-unknown older immature acquired adult-hard wing/tail layering.
- **Evidence boundary:** western-form sources support very short low tufts; the immature evidence supports only local uppertail-coverts/rectrix-tip cues, not adult-complete remiges, exact age or flight.
- **Applied:** #173 v4 states tuft height and compact diffuse immature wing/tail as whole-image prohibitions and requires three role crops before accepting the first render.
- **Verified in this asset:** the full plate and all three crops passed those gates without an edit. This validates the prompt/check combination for this asset, not a universal *Otus* development schedule.

## 2026-11-13 — #174 `Strix sartorii` v4 (applied, review-validated; archive pending)

- Problem: the first render converted “unringed pale face” into conspicuous target-like facial circles and rendered the directly flight-observed fledgling with crisp adult-style wing rows.
- Evidence boundary: the 2015 field record supports an age-unknown begging fledgling able to fly out of sight, not a downy nestling or exact first-flight age; it allows formed flight feathers but not adult-like crisp patterning.
- Applied change: targeted edit softened the adults' facial framing and shortened/softened the fledgling's wing pattern while preserving flight capability and bilateral branch support.
- Validation: edited full plate and three fresh crops were reopened; role count/labels, near-equal adults, support and evidence-bounded fledgling stage passed with limitations.
- Reusable check: for a flight-capable age-unknown fledgling, do not automatically remove all formed remiges; instead compare feather length, edge softness and pattern crispness against the adults. Treat “unringed face” as a specific anti-target review gate.
- Archive lesson: a persistent Git blob is recoverable evidence but is not an archived repository file. Do not advance ARCHIVED/VERIFIED until the blob is attached to a main-tree path and read back.


### 2026-11-13 — “juvenile resembles adult” is not a licence for adult wing geometry (applied and crop-verified)

- **Problem:** #175 initial generation followed adult resemblance too literally: the juvenile wing rows were too crisp, while adult ear-tufts were exaggerated.
- **Evidence:** Mikkola printed p.134/PDF p.136 gives small ear-tufts, no evidence of sexual size difference, and only the broad statement that juvenile resembles adult; it does not provide feather chronology or flight ability.
- **Applied change:** keep adults near-equal, reduce tufts, and render the age-unknown fledgling with a shorter rounded softer folded wing plus bilateral support; do not infer nest or flight.
- **Verified result:** edit1 full plate and all three crops passed these gates. This is an applied visual rule, not new biological evidence; science remains false.
## 2026-11-13 — “mesoptile described” does not license a visible mature wing

**Problem:** #176 v4's first render respected the broad pale mesoptile description but exposed a long, organized adult-like wing.

**Evidence/application:** the directly read guide supports whitish down with vague yellow-brown barring, a white-barred crown and somewhat banded tail, but gives no exact age, flight threshold or feather chronology. The edit therefore shortened and softened the wing, retained a short supported tail and labelled the stage age-unknown.

**Observed validation:** the edited full plate and three subject crops were opened; the wing correction held without adult identity, label, support or habitat drift. Apply this as a review trigger only when the source describes a mesoptile without flight/age evidence; it is not a universal claim about owl development.

# 2026-11-13 — juvenile evidence may hide in older primary monographs

- **Problem:** a modern guide summary for #177 only supported a generic paler mesoptile, encouraging an age-unknown juvenile and leaving wing maturity unresolved.
- **Evidence found:** de Naurois (1975) directly describes two juvenile colour phases, a non-flying late-November stage and one younger chick with remiges only half-grown; it also states the nest was not discovered.
- **Applied change:** #177 v4 replaces the generic mesoptile with a documented still-downy, non-flying grey-brown young and short half-grown remiges; no cavity is shown. The initial generated adult-like wing was edited and reopened at native size plus crop.
- **Validated scope:** visually validated for #177 v4 only. For rare species, search older species monographs in original-language terms for `juvenile`, `poussin`, `jeune`, `rémiges`, `nest` before accepting a modern-guide summary as the developmental evidence ceiling.


## 2026-11-13 — a documented juvenile eye option is not an age rule

- **Problem:** #178 v3 muted the juvenile iris as if eye colour tracked age, while the first v4 render also gave the recent fledgling an adult-hard wing.
- **Evidence boundary:** Currie et al. 2002 pp.16–18 report bright yellow in some fledglings and found no age relationship; Currie et al. 2004 pp.126–130 define a fluffy barred c.8–12-week recent-fledgling category but not a complete feather chronology.
- **Applied change:** v4 uses the directly observed bright-yellow option without calling it universal, and one edit shortened/softened the juvenile wing while retaining bilateral support.
- **Verified scope:** edited full plate plus three role crops passed. Reuse the rule only to separate a documented soft-part option from an unsupported age code; it does not establish universal iris or wing development.


## 2026-11-13 — #179 short distal tarsus boundary

- **Problem:** A generic handbook-style phrase can be over-expanded into “feathered to the toes,” even when a specimen source documents a short bare terminal segment.
- **Evidence:** Marshall 1978 printed p.19 states the distal c.5 mm of *O. r. mayottensis* is bare.
- **Applied:** Prompted feathered upper tarsi plus a short visible bare terminal segment, then reopened both adult crops.
- **Validated:** The v4 image shows the bounded segment without turning the species into a long bare-legged owl. Treat this as species-specific; do not generalize to other scops owls.


## 2026-11-23 — #202 older-young formed-wing / crown isolation
Observed initial image: older immature acquired long hard remige tiers and adult crowns acquired many white shafts from the style reference. Primary1878p359 permits formed juvenile unbarred wing/tail with residual grey down; guide2013p484 says adult crown plain dark with some white forehead. Applied one edit to compact/soften the wing and confine white bristles to forehead, while matching adult standing scale to guide's slight female-fuller direction. Edited full and three crops actually opened and passed with limitations; this is visual verification for #202 only, not universal feather removal or sex-ratio science. Retrospective comparison limited to initial202 and previously viewed #179 style reference; other species not revalidated. Complete251 roster absent is now explicitly recorded; avoid endless revisions and prioritize deduplicated unarchived species. Historical scratch prune prevented local #25/fd9d70d recovery; existing main assets preserved.


## 2026-11-27 1734Z actual evidence update
78v7 adult inner periocular field corrected separately from outer disc rim;84v10 crown contrasted with mantle, visually effective local corrections, not universal scientific certification.79v7 two targeted edits retained looplike barbs: NEEDS_REVISION, no claimed rule success.81/82 stage labels distinguish source chronology from unmeasured individual age.80 clinical rescue injury cannot calibrate normal flight. Neighbor81/82 looptexture warrants later audit, not yet fixed. Largebase64 output silently truncated at1048607 chars: bounded chunks+expectedlength+immutablebytes/hash/fullPNGdecode resolved78; length must be checked beforeblob, not only header. Source/phase API transient errors recovered without duplicate credit. [Full evidence](batches/20261126T1734Z-six-cycle-review.md).


## 2026-11-27 1830Z actual iteration
79v8: same-species institutional realjuvenile pixels + entirecenterrebuild followedby lowerbellylocaledit substantially improved loops comparedwith surface-preserving negatives, but residualstylization notscientificpass.85v7: ownprimaryphoto/downstage/irisunknown kept, samegeneralstrategy still leavescurltexture => NEEDS_REVISION, no universalruleclaim.83v7: oldpalmstand fieldrecord doesnotauthenticate drawnactivecavity/sawnfloor; naturalsupport replacesinference.88v7: adultdorsaltoeplumes distinct frombarepads/distaltips/juveniletoes; localfull/cropchecked.86/87: population/studytime notmeasuredindividualage, sourceoperationalevents notinterchangeable.86textureflag retainedunmodified. Intermediates persistedlate thisrun; futureIMAGE_GENERATED checkpoint shouldretain attemptedsource beforelongedits too. [Sixoriginals/source/phase/error evidence](batches/20261126T1830Z-six-cycle-review.md).


## 85-otus-semitorques-v8 2026-11-26T19:34:43.009Z
Actualv7, attempt1, attempt2 and final3 full plates viewed plus final adult toe crop. Attempts1/2 retained loopy filaments; no texture success. Final3 selected from v7, only adult dorsaltoe shortfinepaleplumes added, hornclaws/naturalbilateralbranchcontact visible; crop confirms narrowfeatherstrands instead of former nakedscaled dorsa. Adult orangeiris/greyhornbill/tufts/herringbone/near-equalheight remain; young down/incompletewings/shadowiris/quiettwofoot support retained without unsupported olderstage transfer. Young looptexture remains NEEDS_REVISION; exactage/iris/flight/sexratio and precisiontoeextent unknown. Adult dorsalplumage issue improved visually; do not claim wholeimage sciencepass or totaltexturefix. No newuserconfirmation. Pattern: same-image textureprompt even wholecentershapechange remainslocked in unwantedsubstrate; three actual imagegen calls, firsttwo explicitlyfailed. New targeted anatomicaledit is successful bylocalview, texturestrategy notvalidated.


## 86-otus-elegans-v7 2026-11-26T19:38:15.203Z
Actual fullv6 and finalv7 viewed. Bothadults now neutralgrey baretoes/blackishhornclaws, tarsalfeathers stopnearbase; exact toegrips andbranchsupport maintained. Rightyoung toes unchanged (not agecolours extrapolated), compactfoldedwings/shorttail/begging/dualfootcontact retained. Adult yellowiris/darkbill/tufts/herringbone/near-equalheight preserved, Casuarina/cane context and creamgouache style/labels unchanged. Palettecorrection visiblyeffective; spectralprecision, picturedage/youngcontinuousplumage/flight/sexratio and residualcurltexture remainunverified. PASS_WITH_LIMITATIONS/sciencefalse; no newconfirmation. Ruleappliedandchecked: #85 featheredtoe evidence cannottransfer to#86 baretoes; adultcolours only when youngunknown. Prior indexprintedpage/iris/toepalette correction saved; MOE503/newpaperfindtimeout notclaimedread.


## 89-bubo-bengalensis-v7 2026-11-26T19:41:39.628Z
Actualfullv6/finalv7 and enlargedleftadultfootcrop viewed. Smallslategrey baresegments immediatelybehindblackclaws now distinguishable whilefulvoustarsal/proximaltoefeathers kept; highwarmilluminationmeansgreenhue subdued ratherthanmeasured. No whollybaretoe/mitten, stableallfootgroundcontact. Rightadultsamequalitativedistalboundary, youngunchanged; orangeeyes/darkbills/tufts/near-equaladultheight, faintbellybars/upperbreaststreaks androckscrubpreserved. Actualeditvisiblylocalized, exactjointlength/scalecount/colorimetryunverified; c35label is studyreferenced approximation notdatedindividual. PASS_WITH_LIMITATIONS/sciencefalse, newapproval0. Ruleapply: separate adult distalbarejoint exception from proximalfeathering; broadphotocaption'fullyfeathered' noteraseexplicitbodyexception. No transferredadulttoeextenttoyoung.


## 90-tyto-furcata-v6 2026-11-26T19:44:07.162Z
Actualinputv5/outputv6full viewed: STUDY-REFERENCEDNESTLING and science/individualage-flight-sexratiofooter readable. Centralwhite-downyoungstands twofeet onwoodfloor, shortemergingdarksidefeathers/noadulttail retained; notclaimsP20certification or flight. Adultwhiteheartfaces/darkeyes/creambills, palermale/darkerandmorespottedfemale/near-equalskeletalheight, allgrips/loft/background/layoutretained. Annotation-onlyPASS_WITH_LIMITATIONS/sciencefalse, notnewmorphologyvalidation. Handraisedcontainer-supportedstudy generalstandingcontextnotwildphaseclock; no newFig1photopixelinspection. Rulecandidateappliedandviewed: studycalendar inresearchdoesnotdateeachillustratedindividual; explicitimageboundarynowexportswithart.


## 91-tyto-javanica-delicatula-v6 2026-11-26T19:46:15.678Z
Actualv5/finalv6full viewed. Study-referencednestlinglabel/footer readable; current91taxonomy preserved. Threeowls, darkeyes/palebills/heartface/spots, adultnear-equalheight, supportedleaningyoungwithresidualdown/freshformedfoldedwings/shorttail andtwoseparatehollowfootgrips intact. NaturalMalleehollow/farmland retained; notuniformshortwingrule. Annotation-onlyPASS_WITH_LIMITATIONS/sciencefalse, no newuserapproval. FreshprimaryAssumptions/Definitionspp117–118 explicitlyageestimated/asynchronousandfledgingoperationalroostdefinitionnotmeasuredfirstflight; c40behaviorp120 supportsconceptnotexactindividualday. Ruleappliedandactualchecked: exportindividualunknown withouterasinglegitimateolderyoungwingdevelopment.


## 92-ninox-japonica-v7 2026-11-26T19:50:11.763Z
Actualinputv6/outputv7full viewed: AGE-UNKNOWNDEPENDENTYOUNG/scientificpendingfooterreadable, title/currentname92 unchanged. Adultsleftcenterretaincorrecteddarkgrey-brownbillswithsmallpaletips, yellowiris/yellowbristledbaretoes/creamfeatheredlegs/broadbreaststreaks/barredtails/noear-tufts/whiteshoulderpatches/near-equalheight. Rightyoungpalerbuff/sparserstreaks/fluff/openbegginggape/compactfoldedwing/shortconcealedtail/bilateralbranchgrip maintained, naturalcavity/orchardcontextstable. Annotation-onlyPASS_WITH_LIMITATIONS/sciencefalse, no newuserapproval. Primary25–28dnestperiod notpicturedindividualage/firstflight; adultpaletteandTaiwanmeasurementoverlap notyoungcolourseries/globalRSD. Ruleapplied/rechecked: preservepreviousvalidadultbillfixduringstageannotation.


## 85-otus-semitorques-v10 2026-11-26T20:37:45.047Z
Actual v8record/styleadultcrop/primaryFig3photo, v9failedtextedit, v10fullandyoungcrop viewed. V10 shows materiallylesslongoutlinedringlets thanv8/v9: densefinegrey tonaldown with shortirregularfuzz, distincttufts/incompletefoldedremiges/concealedtail, shadowiris/greyhornbill, lowbilateralbranchforksupport. Somefinerstylizedfilaments remain, exactfeatheratlasnotverified. All3rolelabels/current85title/footer nowinfirstimage, no furthertexteditdrift. Adultorangeiris/herringbone/greyhornbill/featheredtarsiandtoedorsa/hornclaws/near-equalscale preservedinnewcomposition. PASS_WITH_LIMITATIONS/sciencefalse, no newuserconfirmation. Texturedownimprovedinthisoutputonly, notuniversalnewrulevalidation; v9archivedfailure notcredited. Adult-onlystyleinputs+ownspeciesphotogivenfreshjuvenile substrateandfirst-renderlabelplacementhelpedthiscase; possibleage/iris/flight/sexratio/continuousfeatherunknown.

## 86-otus-elegans-v8 2026-11-26T20:41:46.030Z
Actualv7/firstedit/secondeditfull viewed: first horizontalnetworktooheavy/repetitive; secondnow muchfiner/fainterirregulartransversewisps whileverticalshaftstreakspresent. Finepatternstillstylizednotquantifiednaturalspacing; no scientificpass. Adultbaregreytoes/blackhornclaws/featheredlegbases/yelloweyes/darkbill/tufts/near-equalheight preserved. Rightyoung unchangedcurltexture/unknownphase notsolved, compactfoldedwing/shorttail/twofootgrips andshelterbelt/cane/creamgouache/textstable. PASS_WITH_LIMITATIONS/sciencefalse/no newconfirmation. Prompt'addfinecrossmarks' overshot todecorativemesh; explicitamplitudereduction workedvisuallyonthisimage, notuniversalpatternrule.

## 93-aegolius-harrisii-v6 2026-11-26T20:43:45.069Z
Actualv5/v6full viewed: centralSTUDYREFERENCEDNESTLING/footerreadable, current93taxon/locality/adultlabels retained. Youngdevelopingdisc/softshortfoldedwing/residualgreydown/shortconcealedtail/lowtwofootbellywoodchipsupport unchanged; noearlydownhatchlingorflightclaim. Adultplainorangebuffventrum/darkroundface/yelloweyes/palebill/wingpalespots/twotailbars/near-equalheight retained, schematicdeadgarapacutawaynotliteraldoorsize. Annotation-onlyPASS_WITH_LIMITATIONS/sciencefalse/no newconfirmation. Primaryp153–15424dspotdevelopmentstrongerthanoldguidep447unknown/unspottedbackgeneric; no unsupportedpatternerasure. Exactage/sex/firstflight/tracts/toegeometrystillunknown.

## 94-pulsatrix-koeniswaldiana-v7 2026-11-26T20:46:27.229Z
Actualv6/v7fullview: sciencepending/age-flight-sexratiofooter readable, ageunknownpostcavitylabelunchanged. Threeowls/stablefootcontacts, adultchestnutiris/tawnybrows/ivoryyellowbill/brokenbrownchestband/cinnamonventrum/narrowtailbars/near-equalheight/greybaretoes/yellowishgreyclaws remain. Centralcreamdown/darkbrownmask/darkeyes/compactwing/hiddentail retainedwithoutadultclawpalettetransfer. Branchhabitatnotliteralnest. Annotation-onlyPASS_WITH_LIMITATIONS/sciencefalse/no newconfirmation. Primarycalendarfiveweeksis inferredincubationnotyoungage; explicitunknownnotfullfeathercalibration.

## 95-pulsatrix-melanota-v7 2026-11-26T20:48:59.858Z
Actualv6/v7full viewed: AGEUNKNOWNDEPENDENTYOUNG/footerreadable, 95title/currentname/adultlabels preserved. Oldercentralwhitepatchycrown/cinnamondown/blackmask/darkiris/yellowbill/tinychestfeathers/shortsoftwing/concealedtail/belly+feetforksupport remain. Adultdarkeyes/paleyellowbills/whiteface/broadbrownchestband/rustybellybars/nearequalheight/feetstable, exposedorganicfork/shadecoffeeplantain unchanged. Annotation-onlyPASS_WITH_LIMITATIONS/sciencefalse, notcalibratedindividualfirstflight/nestoccupancy; no newconfirmation. Repeatedcurlyfeatheredges stillcandidateforphoto-boundedtextureaudit as#85family, notfixedhere; no scientificpass. Newprimaryfactonefemaleidentifiednotsexratioproof.

## 96-aegolius-ridgwayi-v7 2026-11-26T20:52:13.264Z
Actualv6full/sourcefirstpartyjuvenile878x700/v7full/nativeheadcrop viewed. Centralcrownlongbrightwhiteshaftsremoved, nowdensefinewarmgrey-brownshorttexturelikephoto; whiteeyebrows/lores preservedratherthanblankface. Adultfinecrownshaftstreaksunchanged, yelloweyes/darkbills/near-equalscale/fleshtoessparsebristles retained. Lastv6youngfaintbuffbreastwisps notrestoredtobolddarkshafts, bodyfluffy/compactwing/concealedtail/bilateralbranchgrip maintained. AGEUNKNOWNDEPENDENTYOUNG/footerreadable, 96taxon/title/adultlabels/cloudforest/cavitystable. Contentcrown+annotationPASS_WITH_LIMITATIONS/sciencefalse/no newconfirmation. Photoheadonlynoexactage/sex/flight/wingfootdata, notspecimen-general/universaljuvenilepattern. Ruleactualappliedandlocalviewverified: specificyoungcrownreference maydifferfrom legitimateadultshaftstreaks; preservevalidadultpattern andpriorbreastfix. CAYAYAoldinaccessible, alternatefirstpartydocument/newpixelsreadnotclaimedtwoindependentphotos.

## 95-pulsatrix-melanota-v8 2026-11-26T21:40:16.701Z
Actualv7record/adultstylecrop/uploadedguidep314wholephoto+upperbodycrop, newfirstdraft/finalfull/nativeyoungcrop viewed. Finalcinnamondown has directionalsofterfineflecks/irregularclumps and markedlylessrepeatedclosedringlets thanv7; creamcrown/darkmask/darkiris/yellowbill/tinychestfeathers/compactdevelopingfoldedwing/concealedtail/twofoot+bellyforksupport retained. Somefinefilamentstylization remainsnotliteralatlas. Primaryoldergroundyoungphase notnatalhatchlingandnotexactguideolderformedwingtail transfer. Adultsdarkeyes/whiteface/paleyellowbill/broadchestband/rustybellybars/featheredlegs/baretoes/nearequalheightcorrectinnewcomposition. Firstgoldboxes/rulesremovedinsecondcall; plainwhitelegibletitle95/roles/footer nowconsistent. PASS_WITH_LIMITATIONS/sciencefalse/no newconfirmation. Freshadult-onlystyling+photodownreferencehelpedinthisimageonly; graphicsre-edit didnotobviouslyrestorev7loops. No newFig3pixelsclaim/flight/sexratio.

## 86-otus-elegans-v9 2026-11-26T21:42:18.228Z
Actual institutional2011PDF printed4 Photo1 fullpage/head crop, v8 and v9 full images viewed. Right young crown/cheeks now shorter directional soft down, repeated closed loop filaments markedly reduced on head; some long fine wisps and body curls remain. Scope is head only; actual photo lowresolution and nest-cavity head cannot support body/age/flight. Adult fine faint crossmarks/shaftstreaks, yelloweyes/darkbills/greybaretoes/blackclaws/near-equalheight, Casuarina/cane, allsupport/labels/footer retained. Young existing folded wing/body/branch pose remains age/phase/firstflight unverified. PASS_WITH_LIMITATIONS, scientifically_verified=false, no new userconfirmation. Photo reference plus tightly scoped head correction visually worked here; not a validated universal down rule and not body correction.

## 97-lophostrix-cristata-v7 2026-11-26T21:45:51.849Z
Actualv6/firstedit/final fullimages and guide p358 text viewed; external Boliviabody read. Final adult lowerbreast/belly now palebrown with finer fainter irregularvermiculations, notoldboldblackzigzags. Firstedit incorrectly paledupperbreast; second restoreddarkchocolateneck/upperbreast and smalldullyellowthroat, mergingto palelowerbelly. Width/contrast qualitative, notmeasuredbiologicalthreshold. v6narrowtailbars/wingbars/whiteplumes/darkorangebrown eyes/yellowhornbills/baregrey-browntoes/darkclaws, near-equaladultheight retained; youngwhite/darkrufousface/shorttufts/foldedbrownwings/twofootlowforksupport unchanged andage/flightunknown. Labelsnowageunknownandsciencepending, legible. Some decorativefinefeathertexture remains. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. Lesson: restrict faintpattern edit to LOWER underparts and explicitlypreservedark upperbreast; applied2ndprompt andviewvalidatedinthisplate only. Prior#86shaftstreakcrossmarks aredifferenttaxon, no transfer.

## 98-strix-chacoensis-v7 2026-11-26T21:47:35.707Z
Actualv6/v7 fullplates read against original NBO2013body+guidep336. Bothadultbills now muted horn-grey/brown nearbase gradingto yellowtip ratherthan solidyellow; samebeakshape/malefroggrip preserved. BroaderNBOyellowishbill and guidespecificbase/tip compatible qualitative descriptions, not calibratedcolourproven. Adultdarkiris/paleconcentricface/barredventrum/sparsecream-tarsalmarks/proximaltoefeathers/reddishhornclaws-darktips/twofootgrips/nearequalscale retained. Centralyoung unchangedveryfluffygreybuff/palegreyface/darkeyes/compactwing/shorttail/fullfootgrip, age/flight/barepartcolour/stage unresolved; curls not newclaim. Textnowageunknown/pendinglegible; no extraanimal/nest. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. Lesson: narrowadultbase/tip colour edit can retain tip/shape in thisplate; do not import to young or#97bill.

## 99-bubo-magellanicus-v6 2026-11-26T21:50:09.345Z
Actual v5 and v6 fullplates viewed vs freshNovoaBlanco2020p32 body. Newbare continuous tiled/concrete balcony floor completelyreplaces fabricateddrygrass/leaves/twigrim, youngbellyandtuckedfeet supportedatfloor, nofloat; adultstableledges/footgrips retained. Younggreywhitedown/eyesopen/compactshortwingbud/no mature remiges/no tail unchanged, approx20daycasecaption retained butnotexacthatchorflightclaim. Threebirds remainillustrativecomposition not literalFig1two-young count. Adultnarrowtufts/yelloweyes/bluegreybill/whitethroat/finebars/dirtywhitetoefeathering/darkclaws/nearequalheight pass. Labelsrecordedcase/pending legible, no eggs/additional animals. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. Historicalv5nestmaterialsourceassertioncorrectedandindexed, notsilentlyerased. Lesson: case-specific floor/lining sentence overrides genericowl-nest assumption or anothercasephoto; applied andviewedhere. Backcheckotherbalconycaseart should requirecaseID, not blanketremovealllining.

## 100-strix-huhula-v7 2026-11-26T21:52:22.573Z
Actualv6/v7 fullplates viewed plus freshHUH-BC2013p175body andguide340. Annotation-onlytargetcomplete: age-unknown nestyoung, S.h.albomarginata recordedstage and exactage/firstflight/sexratio-unverifiedscientificpendingfooterlegible. Threebirds/currentname/adultrolelabels maintained; rounduntuftedadultheads/darkbrowniris/yellowbill/finewhitishwavebars/featheredtarsi/bareochretoes/palehornclawbases-darktips retained. Centralpalegreyblackbarredyoung/heartmask-whiteborder/yellowbill/compactfoldedwing/concealedtail/active-supportedstanding unchanged; allfeet supportedonbroadangicoepiphyticfork, no cavityinvented. Primarywalkingobservationdoesnotproveflight orprecisehatchage; illustrationcompresses nestarchitecture and isnotmeasuredreconstruction. PASS_WITH_LIMITATIONS/sciencefalse/noapproval; notcountedasnewmorphologicaldiscovery. Lesson: afteractualcheckfindsnojustifiedmorphologyedit, preservevalidcontentandmakecase/unknownstatusvisible; annotationonlydistinctfromsciencecalibration. URLrecoveryupdatemustnotclaimredirectcollectionaspaper.

## 103-tyto-longimembris-v7 2026-11-26T22:30:46.370Z
Full v6/v7 plates actually viewed. Annotation-onlylabels captiveCASE and face/wing/firstflight scientificpending legible, exact3birds/title/adultroles retained. Adultwhitefacemale/richerbufffemale/modestfullness/darkiris/ivorybill/verylongfleshbaretarsi/toes anddarkblackbrownclaws unchangedatconceptlevel; juvenilegoldmesoptile/pinkpartialface/emergingfacialfeathers/compactconcealedwing/no longtail/allfeetgroundsupported/unlinedsand+tallgrass stable. Noactual55dayphotopixels recovered: pinkskinextent/featherage/flight remainunknown, notscientificpass. Primary alternateURLalso502 afterready; no biologicalpaintdonefromfailedphoto. PASS_WITH_LIMITATIONS/sciencefalse/no newconfirmation. Lesson: specificunverifiedfacialstage mustbevisible evenwhenapproximatecaptiveagehascaptionevidence; explicitmissingdetail notfalsepicturevalidation. #99barefloorcase not transferredtoothernests; thisgrasssandindependentlysource-supported.

## 101-otus-spilocephalus-v9 2026-11-26T22:32:41.076Z
Actualv8/v9 fullplates andfreshmuseumrecordbody/guidep148read. AnnotationonlyTaiwanrace/youngirisagefirstflightunverifiedclear; all3birds/title/adultroles consistent. Adultshortlowtufts/yellowiris/creambills/tea-brownvermiculation/featheredtarsi/barepink-browntoes/nearequalheight, youngyellowbrownvaguemarks/darkunverifiediris/compactsoftwing/concealedtail/bothfootlipgrip stable. Noeyecolourfactcreated, nofirstflight oractivebroodclaim. Hollow remainsillustrative. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. Lesson: 'conservative darkiris' is designchoice, not measuredyoungstate; explicitannotationapplied/reviewedhere only. Museumonefemaleandoneunsexedskinsnotsexratio; bookcross-racephotoreferenceNOTimported.

## 104-asio-madagascariensis-v6 2026-11-26T22:35:57.849Z
Actualv5/v6 fullplates + uploadedp509twoadultphotos viewed. Bothadultperiocularfeathers nowdarkbrownsoftzones beyondthineyelidrims, blendedtotawnycheeks whilepalebrows/lores/outerrim/orangeiris/blackbills preserved. No allblackface andno youngmasktransfer. Qualitativeshade notcalibratedcolourmeasurement. Longnarrowflexibletufts/crown/upperpartpattern/sparsefinelowerbellyshafts/tarsitoebasefeathers/darkclaws/nearequaladultheight retained. Youngwhitecreamfluff/darkmask/shorttufts/formedsoftcompactbrownwing/concealedtail/bothfeetsteppingonbranch supported; exactage/iris/flightunknown. Labelsfooterpendingcorrect,3birds/env stable. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. Lesson: adultperiocularfeathers aredistinctfromiris/eyelidring; boundedshadeeditvisuallyworkedhere, no universalmaskrule. Chapterfreshaccessfailed400/403, nofalseprimaryread or exactbroodage.

## 105-ptilopsis-granti-v9 2026-11-26T22:38:33.880Z
Actualv8/v9fullplates andnativev9adultventralcrop viewed againstfreshADWbody+guidep256. New sparse faintthinbrowntransversewisps visiblebetweenstrongshaftstreaks, mostobviousrightadultlowerbelly, notdarkclosedloopmesh; shaftsremainpredominant. Patternstillstylizedandcontrastqualitative; sourcehasnomeasuredspacing. Adultwhitepalegreyfaces/blackruff/orangeredeyes/creambill/longtufts/wingtail/toebasehalf-feathers/duskytoes-darkclaws/nearequalheight stable. Centralyoungcompletelyretainsyellowgreyeyes/shorttufts/softlessmarkedfluff/compactformeddown-fringedwing/concealedtail/twofootgrip; exactage/firstflightunknown. Threebirds/title/labels/newpendingfooter/savannasupportpass. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. Prior86overshootrule(onefifthcontrast/thinbrokenirregularwisps) applied; thisfirstoutputdoesnotshowthickmesh, onecasevisualsupportnotuniversalvalidation. Do nottransferadultvermiculationintoyoung.

## 102-strix-nigrolineata-v6 2026-11-26T22:41:28.599Z
Actualv5/v6 fullplates andnativeadultfootcrop viewed. Adultclawshafts nowmutedtan/yellowishhornwithnaturaldarkertip/shadow vsoldcharcoal, samecurvature/toenumber/grip andorangebaretoes/barredfeatheredtarsi. Colourqualitative notcolourimetric. Youngclawsstaydark, noadultpaletteapplied. Adultdarkreddishiris/orangeyellowbill/blackbib/sootyupperparts/whiteblackventrum/fullerfemale-nearequalheight stable; youngpale-barredmesoptile/darkeyes/compactrounddown-softwing/concealedtail/lowtwofoot+bellyepiphytesupport retained. Threebirds/title/currentname/roles/Tikalregionalpendingfooterlegible. Image resynthesizedsomefeatheredges butno count/support/stagedriftobserved. PASS_WITH_LIMITATIONS/sciencefalse/noapproval. One measuredpairmassnotheightformula; noflightthreshold. Lesson: clawshaft colourtreatseparatelyfromtoe skin/tipshadow, specificyellowishhornhere differentfrom103darkhorn/106palehorn; applied/recheckedhereonly.

## 106-strix-albitarsis-v6 2026-11-26T22:44:36.949Z
Actualv5/v6 fullplates viewed againstfreshGreeney2003p67original/guidep338/PeruAvesIdentificationbody. AnnotationonlynewAGEUNKNOWNROOSTINGYOUNG/dayroostcontextandscientificpendingadultEYE/BILLconflict/firstflightunverifiedlegible. Noiris/billrepainting: adultdarkiris/greybillretainedpendingbookorange/yellowhorncontradiction; adultfeatheredtarsi/barecreamtoes/palehornclawsvalidv5fixpreserved. Adultsroundheads/rufousbandedplumage/nearequalheight, youngyellowcreamdown/darkeyes/compactwing/concealedtail/lowtwofoot+bellygrip stable. Fernleafbasesattachedtreefern/Chusquea-dayroost retained, no fabricatednestmaterial/eggs/flight. Exactly3birds/title/adultrolespass. PASS_WITH_LIMITATIONS/sciencefalse/noapproval, unresolvedcolourandpreciseyoungstage remain. Lesson: opposingtextsourcesdonotjustifyarbitrarycolourchoice; annotateconflict, retain priorvalideditandseparateroostfromnest. Actualfreshcross-sourcecheckdidnotsettleconflict; no claimofvalidatedcolour.

## 2026-11-27 2334Z 107-strix-fulvescens-v6
Problem: v5 adult toe skin had pink cast. Guide p345 and expert Description64–66 agree exposed toes are yellowish/yellow-grey; targeted edit corrected adult skin only and actual full-image review verified basal feathers and dark claws retained. Rule applied and visually checked once: toe-colour edits must specify feather-boundary and age scope, preventing adult-to-young transfer. No general biological validation claimed.
[Actual review](../research/reviews/107-strix-fulvescens-v6-review.md)


## 2026-11-27 2334Z 108-otus-rutilus-v6
Annotation gap→metadata provides photographed date but no hatch age/flighttest, and guidejuvenileunknown→caption AGE UNKNOWN / PERCH ONLY · FLIGHT UNVERIFIED added and actually read in final. Fresh sourcephoto403 prevents new morphology claims. Guide allows natural herringbone-like markings, so prompts should distinguish biological branching from rigid synthetic repetition; clarification discovered, not globally applied or verified. Prior #108v5 and #107v6 reviewed for scope; no blanket pattern removal.
[Actual review](../research/reviews/108-otus-rutilus-v6-review.md)


## 2026-11-27 2334Z 109-ptilopsis-leucotis-v10
Problem: juvenile iris imported adult orange. New Morita/Mikkola2025 p92 and guidep254 support juvenileyellow; local iris-only edit applied and actualoutput checked yellowyoung/orangeadults/titlev10 plus all support/text invariants. New primary captiveadult case must not normalize dark eyes in wild or supply juveniletiming. Prior#105/#109 age-role palette scope compared; no crossspecies iris inference. Residual regular feather texture/toe extent remains queue, no fullscience claim.
[Actual review](../research/reviews/109-ptilopsis-leucotis-v10-review.md)


## 2026-11-27 2334Z 110-megascops-barbarus-v7
Broadbright juvenile brows→guidep214 mesoptile narrow/indistinct→brows reduced only, ageunknownlabel added, actualfullresult verified. Adultpinktoecorrection fromv6 retained. CAYAYA researcher warns adult tuft lengths variable, so no false global tuft-shortening rule. Applied stage-specific brow distinction to110 only;107/108/109 priors rechecked visually and no transfer. Curl-like juvenile texture remains unresolved and prioritized, no claim fix from label.
[Actual review](../research/reviews/110-megascops-barbarus-v7-review.md)


## 2026-11-27 2334Z 111-otus-cyprius-v5
Bare fledged label→fieldsequence gives dependentfledgedyoung but no individualage/flighttest, publisherMethods intervalmidpoint→ageunknown/flightunverified added and actualread. SameDOI titlewrong inoldindex correctedwithhistoryretained, no newsourcecount. Prompt distinction applied to111 only,108 alreadyannotationchecked; no claim bothspecies share developmentalclock. No unchanged morphology declared newlycalibrated.
[Actual review](../research/reviews/111-otus-cyprius-v5-review.md)


## 2026-11-27 2334Z 112-asio-abyssinicus-v6
V5 juvenile closed loops recur despite prior anti-curlprompt. ActualMaton1989pixels showfineirregulardown and formedwing/tail, not yarn. Threepasses: firstfailed, second/third reduced longlightlooplines but residualfineclosedloops persist in actual690x960crop→NEEDS_REVISION and priority112v7, notscientificpass. Negativeprompts plus localidentitypreservation can lock unwantedtexture; material-rebuild wording tested but NOT proven effective. Recheck107/108/109/110/111 actualbaselines:109plasticregularity/110curls remain calibrationqueue, no retroactivefixclaim. Adulttoeaddition rejected aftercrop; preserve alreadyfeathereddorsa. Do not replaceolderjuvenileformedwing withgenericnewbornbuds.
[Actual review](../research/reviews/112-asio-abyssinicus-v6-review.md)


## 2026-11-27 0030Z 112-asio-abyssinicus-v7
Actualwholeplate rebuild changed olderjuvenilestagevisibility (formedwing/barredtail) but retained fineclosedcurltexture; hypothesisthatwhole-rebuildsolvesmaterial NOTverified. StatusNEEDS_REVISION retained. Prior109/110plastictexture also reviewed asaffectedcandidates; no scientificapproval. Renders should judge material independently from stage/softness. All sixfeet/text/adultnet checked; #25local/remoteidentical, fd9d70d422notvalidrecovery.


## 2026-11-27 0030Z 109-ptilopsis-leucotis-v11
Adultpatterntargetfinevermiculations successfullyvisible aftersubtleonefifthcontrastprompt, dominantshaftsnotheavygrid. This is oneplatevisualvalidation notquantitativebiologicalratio. Juvenileyellowiris/sixsupports checked; plasticfeathertexture remainsnotfixed. Earlier105finepattern/86overshoot rules reused with species-specific sources, nottransferred blindly.


## 2026-11-27 0030Z 113-ninox-natalis-v8
Adultwhiteplainshanks→guide494rufousochrebarredfeatheredtarsi→adultonlywarmbarredrepaint actualfullviewpassed. Institution2016generalyellowlegs notusedtoerasefeathers; baretoesremainyellow. GuidecaptionKiritimatiwrongregion flagged/excluded, nottaxonomychange. Youngunchanged/noadulttransfer; oneplatepromptapplication notuniversalrule.


## 2026-11-27 0030Z 115-otus-lempiji-v5
Image-onlyscopegap in115v4→primarySingaporecase printed38notuniversalJavajuvenileage/colour→scope+agecaption added andread. Allanatomyunchangedvisually; no newlycalibratedphenotype. Taxon/region/behaviour must be separated, nottransfergenericwhite Malaydown toJavayoung. Applied115only, notnewrulevalidatedacrossspecies.


## 2026-11-27 0030Z 116-margarobyas-lawrencii-v6
116genericjuvenile/cavityscene lackedimage-visiblelimits→oldguideunderGymnoglauxname correctlymappedITIS→olderunknownage/cavitynotactiveproof captionadded andread. Allbarelegfeaturesretained. PrimaryoldURLnowgenericredirectandhugeguide400arenotfreshread; nofalsepaperaccessclaim. No scientificapproval.


## 2026-11-27 0030Z 110-megascops-barbarus-v8
Actual brown-morph juvenile photo access upgraded the existing CAYAYA index entry. Replacing adult-like scales with diffuse mesoptile bars worked visibly in #110 v8, but two targeted attempts to remove fine curly fibers did not demonstrate a sufficient repair. Keep NEEDS_REVISION and science=false; preserve first attempt, both prompts, final original and immutable-byte verification. Do not count textual negative constraints as a validated loop-removal rule. #112 has the related unresolved texture problem; its current v7 was also actually reviewed this invocation, so both are priority candidates. Photo/print guide supports age-unknown mesoptile, not precise age, flight or nest occupancy. No morphology transferred from rufous photo to brown juvenile.


## 2026-11-27 0125Z 112-asio-abyssinicus-v8
Low microcontrast whole-down surface prompt tested in112v8; loops remain, NEEDS_REVISION. Targeted negative/curl prompts and this material rewrite not proven effective; do not reuse as successful rule. Actual Maton reference supports older formed-wing stage, no newborn assumptions. Cross-check110 next as related material defect. Bootstrap parser error occurred before main mutation; fixed by honoring structuredContent.sha.


## 2026-11-27 0125Z 110-megascops-barbarus-v9
Photo-first central rebuild improved110 head/pose/compactformedwing but inherited closedcurls persist; NEEDS_REVISION. Whole-subject reference swap not validated for material. 112 relatedfailed strategy already actuallyreviewed thisrun. Network reference downloads117/118 failed403 while110 archive fullreadback succeeded; connector fetch_blob PNG decoding failsUTF8, don't equate with GitHubconnection failure.


## 2026-11-27 0125Z 117-otus-manadensis-v10
117adulttoe pink→yellowgray corrected and visually checked, not juveniletraittransfer. Guide fresh194/PDF196. Marshall freshPDFopen redirects tohomepage, corrected READY beforeimagegen; newsecondary PoBsource indexed with dependencies/0data warning. Initialraw403 recovered bysameURLretry, not permanentblock.


## 2026-11-27 0125Z 118-megascops-cooperi-v6
118adultfinevermiculations actually added while shafts/openpaleground and supporteddefensivejuvenileremiges retained. Faintbrokenwaveletcontrol reused from109 pattern approach but visually validated hereonly; not universal plumagefrequency. Guide210/actualAvesCRbodyread; site'sAIillustrationexcluded. No flightgeneralization fromhistoricalonecase.


## 2026-11-27 0125Z 119-megascops-centralis-v6
119adulttoe paleyellow repair initiallyspilledonto tarsus; actualsecondedit restored originaltarsalskin while retaining yellowtoes, juvenilefeetunchanged. Both fulloutputs reviewed. Split toe vs tarsal scope should be checked separately; validated scopesrestore onlythisplate, source doesnotvalidate restoredtarsalcolour. AOS currentname freshbodyread; Reyes2017 historicalnotfreshfulltext.


## 2026-11-27 0125Z 120-megascops-ingens-v6
120adultclaws dark→palehorn corrected andactuallyviewed, no juveniletraittransfer. Existingyoungcurlydown remains separatecalibrationqueue similar110/112; current120 and earlier119/108 were actuallyviewed thisrun for potentialaffectedmaterial, do not call wholeplatesciencepassed. Primary2022fulltext download403/RGDisabled, metadataread only plus historicalprimaryreuse, no newnestmaterialclaim. #25 localv6 Gitblob equals currentmaintree10508841 size2864437; oldfd9d70d GitHub422unrecoverable, checkedlate thisrun rather than claiming pre-generationcheck.


## 2026-11-27 0231Z 112-asio-abyssinicus-v9
112 independent photo-only juvenile materialstudy→integration visually reduced repeatedoutlinedloops while keeping formedwing/tail and sourceolderstage. First successful one-plate materialexperiment, not universalscienceapproval. Studies saved beforeintegration, exact fulloutputsviewed. Crosscheck110 next to testtransfer, retainingunknownage/sex/flight and existingadultnet/feet.


## 2026-11-27 0231Z 110-megascops-barbarus-v10
Independentstudy→integration onlyvalidated112, NOT110: final110belly retainsclosedloops despite sourcefaithfulhead/pose/wing. MarkNEEDS_REVISION, avoiduniversalfixclaim. All originals/studies/prompts preserved. Crossaffected108checknext with itsownphoto, not brownmorph oradulttraitsborrowed.


## 2026-11-27 0231Z 108-otus-rutilus-v7
Recovered the actual Vassen Flickr photograph after Commons/thumbnail403 errors and re-viewed it before generation. A bounded edit reduced long bright wool-like locks to shorter denser brown down; fine curls remain uncertain. This supports the narrow long-lock correction only, not a transferable universal down-material rule or scientific approval. Keep #110 failed two-stage transfer and #119/#120 juvenile material in unresolved queue.


## 2026-11-27 0231Z 119-megascops-centralis-v7
Adult brow correction is distinct from juvenile down-material problem. Mikkola p242 explicitly distinguishes faint eyebrows/poorly defined outer disc from blackish orbital rings. Applied and visually verified in #119v7 while preserving previously repaired pale adult toes and pink lower tarsi. Juvenile curly material remains unresolved; do not claim wholeplate scientific pass.


## 2026-11-27 0231Z 120-megascops-ingens-v7
Pink eyelid descriptor alone produced oversaturated broad rings in first #120v7 attempt. Actual re-edit reduced prominence, evidence recorded, both attempts archived (initial undefined blob_sha corrected to git_blob before VERIFIED). Follow-up prompts should distinguish thin anatomical lid edge from decorative facial ring and avoid transferring prominent Colombian-species lids. This correction is locally observed; juvenile curl remains unresolved.


## 2026-11-27 0329Z 121-ninox-leucopsis-v6
Applied/reviewed smallwhiteadultthroat perguidep463. ABSA2019primaryinstitution lists pinkgreyadultfeet, so discarded gray-only correction despite guidepalette. Keep fact/individualvariation separate; patchrendering remainsdesign, youngage/flight unknown. No scienceapproval.


## 2026-11-27 0329Z 122-otus-megalotis-v6
Adulttoe-onlyneutralgreyedit observed; juvenilefeet/wingaction preserved. Hornpinkclawbase precise calibration remainsopen rather than claiming wholefoot scientificpass. Confounded rescue chronology used onlyforsupportedlaterstageaction. Keep sixcontacts and featheredboundary invariant.


## 2026-11-27 0329Z 123-otus-gurneyi-v6
Adultpalehornclawbase descriptor did not translate sufficiently: proximalareaslighter butmostclawstilldark; NEEDS_REVISION afteractualimagegenedit/review. Futurepromptneeds strongerlocalmaterialcontrast, notvalidatedyet. Historicguidep229misattribution correctedto174 viaactualuploadread, preservingoldrecord. No scientificsuccessclaimed.


## 2026-11-27 0329Z 124-ketupa-philippensis-v6
Adultlowerbellypattern taperedwhilebreaststreaksretained; visiblyeffectivein124v6only, notglobalpreventionrule. Firstpersonobservedflightsequence notusedtoassigncompositeexactage/sexorindependence. Adultclawbluecast remainsunknownandyoungirisprovisional; sciencefalse.


## 2026-11-27 0329Z 125-ninox-philippensis-v6
Undertailcoverts must be distinguished from rectrices. Targetedsmallwhitecoverts behindadultlegs retainedbrownbarredlongtail andventralstreaks, visuallyeffective125v6. No genericwhiteventruleforotherNinoxtaxa; paperexplicitlyseparatesspecies. Youngmuseumlocality/age/irisstillunknown.


## 2026-11-27 0329Z 126-strix-hadorami-v5
Oldbroadbutleri guide must be checked against2015split; primarydiagnosis37/description39 preserveswesternhadoramipalerufouscrossbars. Graphicregularitymodestlyreduced, exactwidthnotmeasuredscience. Primarytextread successful/localPDFpageattemptfailed explicitly, no freshphotopixelclaim. Keep126youngcurlmaterial and123clawpalette plus110priorcurl inunresolvedqueue.


## 2026-11-27 0426Z 123-otus-gurneyi-v7
Stronger explicit proximal palehorn/distal dark claw-sheath replacement finally visible in123v7, toe/clawboundaries preserved. Youngdown rerendering changedsurface slightly; avoidclaimingpixelinvariance. Locallyverifiedpalettefixonly, exacthornextentdesignnotratio. Priorweakeditfailurepreserved.


## 2026-11-27 0426Z 110-megascops-barbarus-v11
Directone-stagephotoreference/erasecoilpromptalsofailed110closedloopdown, aftertwostagefailure. Preservefailuresandstopassertingprompt-alonegeneralfix. Needgenuinelydifferentmaterialgenerationstrategy, notanothernearlyidenticalrephrasing. Anatomystage/supportpass doesnotimplymaterialpass.


## 2026-11-27 0426Z 127-megascops-albogularis-v7
Adultpalehornproximalclaw/darktip transferfrom123promptlocallyeffective127v7, notassumedforallspecies. InstitutionalBIOWEBbodyfound/readafterPDFsize/403andITIStimeout, supportsadultidentityonly; savefreshsourcewithoutclaimingnewjuvenilefacts. Comparewhitepairedthroat vswhitewingrow separately. Exactyoungiris/downmaterialstillunknown.


## 2026-11-27 0426Z 128-megascops-marshalli-v10
First128adultclawedit insufficient, secondeditpaleentiresheath succeededaftercheckingguidep234whichdoesNOTrequireblacktips. Do notgeneralize123darktipruleacrossspecies. Primary1981livebareparts listsiris/toes/bill butnotclaws; supportlevelremainsecondaryguideonly. Bothattempts preserved, youngformedwingsandpriorouterflightbarcorrectionretained.


## 2026-11-27 0426Z 129-megascops-hoyi-v6
129adulttoe skintone reducedochre to yellowishgray whiledarkhornclawsretained; no universalpaleclawrule. Youngyellowfeetandiris/billunverifiedlabels preserved. Primary1989fresh403doesnoterasehistoricalevidencebutcannotclaimfreshreading; SIBfreshsupportsnameonly. Checkstagecolourbeforecopyingadultpalette.


## 2026-11-27 0426Z 130-megascops-koepckeae-v7
130adultlegfeatherstargetbuffandbrownfleck locallyvisible, baretoe/clawandyoungwhitebrowstagespreserved. OriginalFjeldsa2012pages184/189downloadrecoveredafterwebfindredirect500, actualread supportsbuffmarkedlegs whilewarningregionalvariation; notautomaticLoja hockingiassignment. Youngclosedloopmaterialstillqueue. Keep legfeathers/toes/claws threeindependenttract/colorchecks.


## 20261127T0532Z 110v12
Actualinput/study/finaloutputfullimagesviewed. Mattepaintvolumeplate substantially suppresses highcontrastlongUclosedloops: paleventralsurface stillhasfinefaintwisps butnowappearsbroadblurredtone ratherthanoutlinedcoils. Tradeoff: youngmaterialover-soft/airbrushed andhead/barringlesscrispthanactualphoto; NOT photoaccuracy/fullscientificpass. Retainyellowiris/green-graybill/narrowbrows/notufts/compactwing/tailhidden/2feetnaturalbranch; adultpinkbaretoes/tufts/marks/yellowirises/greenbills/title/rolelabels/6feet/forestpreserved. PASS_WITH_LIMITATIONS localcoilvisibilityreductiononly, materialfidelitystillneedsrefinement. Exactage/flight/sex/nestunknown. Failedphoto-onlystudyretained. Rule: loweringmaterialdetailcanreducecoilcontrastinthiscase, notuniversalvalidatedfix; do notapplytoothersuntilcompared.


## 20261127T0532Z 132-strix-davidi-v7
Actualfullinput/outputviewed: bothadultclaws nowclearlypaleochre-grayproximally/darkergraytips; meetsprimary2014p62range qualitatively. Denselyfurredtoetopsandallgripsretained, centralyounggrayblackclaws unchanged. Adultdarkbrowniris/yellowbill/radialface, validtailbars/near-equalscale, fourweekgraybarredyoung/pinkishlids/concealedwing-tail/bareboxsill unchanged. Sixsupportedfeet/titlelabels/forestretained. LocalpalettePWL, exactshade/sexsize/individualageandmaterialfidelityunverified. Primaryadultandjuvenileclawparagraphsmustnotbeinterchanged. No newfullscientificpass.


## 20261127T0532Z 133-megascops-atricapilla-v7
Actualfullinput/outputviewed: adultinter-shaftareasnowhavefineirregularworm-likevermiculationswhileboldbranchingshafts/dirtybuffgroundretained. Fineoutlinesaregraphicallystrongerthanideal/naturalphotometricamountunverified; localpatternadditionPWLnotwholeplumageaccuracy. Centerphoto-boundedyoungyelloweyes/lowtufts/mixedbrokenbars/formedwings-tail/shortresidualwisps/feet retained, noadultwormpatterntransferred. Adultsblackcap/browneye/greenbill/scapulars/gray-fleshbaretoes/darkclaws andsixgrips/titlelabels/forest preserved. Exactyoungage/flight/sexratio unknown. Secondaryadultfinepatterncannotvalidateyoungdevelopment; primaryDantas warnsphenotype-aloneidentification.


## 20261127T0532Z 134-megascops-sanctaecatarinae-v7
Actualinput/outputfullviewed: allfouradultfeetnowclearbarering-scaledgray-browntoesfromdigitbase, featheredanklesendatbase; black/darkhornclawsandcurvature/branchcontactretained. No extrafoot/digitlossnoticed. Centralyoungupperbodybehindlip/darkeye/openhornbill/shortgraybrownfeathers andhiddenfeet-wing-tailretained; cannotverifyconcealedanatomy. Adultvariableiris/green-graybill/tufts/bodymarkings/near-equaldisplay/forest/cavity/alllabelsretained. PWL adultfeatherboundaryonly, exactskinshadeuncalibrated, speciesvoice/geographicIDandyoungage/flightunknown. Existingyoungloopwispsstillstylelimit, notcorrectedthiscycle. PaganoPDF403historicalonly. Lesson: distinguish tarsalanklefeathercoveragefromdigits, #132furredtoerulecannottransfer.

## 20261127T0633Z 135-otus-silvicola-v9
Recovery2026-11-27 0633Z: actual135v9fullPNGviewedagain andcomparedv8actualprior. ADULT IRIS RANGE: SOURCE CONFLICT andpendingfooter/v9readable. Physicaleyesnotforciblyorange; 3birds/6supportedfeet/formedtransitionalwing-tail/tuft/toefeathers/forest/ageunknownlabelretained. NewfreshwebMees2006p113 confirms sulphuryellownote; guide183actualreopened darkorangeyellow, disagreementretainednotresolved. Annotationonlynotnewmorphologycalibration. Exactirisrange/individualyoungage/flight/nestunknown. Reusepersistedactualimagegen/prompt33.788s from0532Z, no repeatedgeneration. PriorreportinterruptedbeforeREVIEWED, expiredleasecheckedmainnoadvance0967d44. Newsciencepass0.


## 20261127T0633Z 110-megascops-barbarus-v13
Actualinput/reference/outputfullviewed. Shortfeatheraccentrestorationaddsdetailtopreviousblur butreintroducesrepeatedscalloped/closedUunitsonhead-upperbodyandfaintlowerbelly. ThisdoesNOTmatchactualphotodenseshortirregularbarbtexture; no validatedbalancedmaterialsolution. Lowerbellystilldiffuse/airbrushed. NEEDS_REVISION material; geometry/yellowiris/graygreenbill/narrowbrows/notufts/compactwing/hidden tail/2feet-supportretained. Bothadultmarkings/pinkfeet/yelloweyes/greenbills/3birds6feet/titlelabels/forestpreserved. Age/flight/sexunknown. Preservev12matteandv13faileddetailattempt, comparebeforecallingimprovement. Repeatedsparse-fiberpromptbringsloopbiasback; cannotclaimuniversalfix orapplyunverifiedsuccesstoothers.


## 20261127T0633Z 133-megascops-atricapilla-v8
Actualinput/outputfullviewed. Adultfinevermiculationsnowlighter/moregraybrown, boldblackshaftbranchesretained. Reductionvisibleespeciallyinter-shaftareas, somefinepencillikeoutlinesstillpresent/qualitativeonly, notexactphotometriccalibration. Centralyoungyellowiris/smalltufts/mixedbars/formedwing-tail/feetunchangedoverall; adultsdarkcaps/browneyes/greenbills/graybaretoes/darkclaws/near-equaldisplay retained. Threebirds/sixgrips/titlelabels/forestpreserved. PASS_WITH_LIMITATIONS localcontrastonly, exactmarkgeometry/youngchronology/flight/sexratio unresolved. Do noteraseallfinepattern in future; source says finevermiculated, notplainbelly.


## 20261127T0633Z 134-megascops-sanctaecatarinae-v8
Actualtarget/reference/outputfullviewed: centralfeatherfieldsremainrepeatedshortcurved/closedU-wisps, stillmoregoldenandoutlinedthanactualphoto'sdensegrayirregularsurface. No convincingmaterialcorrection; NEEDS_REVISION. Somecontoursshorterbutnotprimaryreferencefidelitypass. Preserveactualphotoaccessandfailedattemptwithoutclaimingfix. Darkeye/openmutedgreenbill/roundedhead/upperbodybehindlip/noinventedhiddenfeetwingtail andadultnewbaregraytoes/darkclaws/variableiris/alllabels/forestcavityretained. Exactage/flightunknown, genericcavitynotphotocopiedimprovisednest. Sourcephotoheadandupperbodyonly, nofaithfulfullbodyclaim. Lesson: lowcontrastwordsalonefailedthiscase; nofurthernearlyidenticalpromptloopwithoutnewmaterialstrategy.


## 20261127T0633Z 119-megascops-centralis-v8
Actualinput/outputfullviewed: younglongoutlinedcurlcontours reducedsubstantially; gray-buffbarredmesoptile nowsofter/sparserwhisps, formedsideflightfeatherpanelsretainednotcoveredbynewdown. Materialstillstylizedsoftandunmeasured, notprimaryphotoreplica. PWL localcurlcontrastonly. Youngyellowiris/greenhornbill/no projectingtail/currentheadpose/twopinkfeetonsill retained. Adults faintbrows/orbitalrings/lemoniris/greenbill/pinklowerTARSIvsverypaleyellowTOES/hornclaws/near-equaldisplayunchanged. Exact3birds6supportedfeet/titlelabels/cavity/rainforest retained. Hatchage/flight/parasitegrowthgeneralizationunknown; DOInewaccessfailed/historicalprimaryonly. Loweringdownfibercontrastpreservedformedremigeboundaryinthisplateonly, notalljuvenilesrule.


## 20261127T0633Z 130-megascops-koepckeae-v8
Actualinput/outputfullplusfreshprimaryprinted95Fig1cpixelsviewed. Largestwhitewoolringletsreducedandbrown/grayfeathermassesmorecoherent, but repeatedcurvedfiberunitsstillpresentandmuchfluffier/outlinedthanprimaryphoto'scompactgraybarredsurface. NEEDS_REVISION materialfidelity, no fullscientificpass. JuvenileWHITEbrows/yellowiris/bluegraybill/brownchest/graywhitebars/formedcompactwing/twosupportedfeet/unknownagelabelretained; adultbuffyellowbrownflecktarsalFEATHERS/graybrownbareTOES/darkhornCLAWS/subduedbrows/blackruff/near-equaldisplay andtitleforestlabelsretained. Threebirds6feet/supports no newprey/nest/subspecies. FreshoriginalAlarcon2023actualbodyp104/PDF13 andFig1cp95/PDF4 confirmed afterpublisher403/webPDF400 recoveredlocalinstitutionPDF. Exactyoungage/flightandLoja subspeciesunknown. ExistingKOEP-ALARCON-2023 locator/pixelaccessupgrade1 notnewsource. Shorterfiberwordingnotvalidatedgeneralfix; retainthisboundedfailurefornextmaterialstrategy.


## 20261127T0730Z 138-otus-mentawi-v7
Actualinput/outputfullviewed: bothadultbreast/flankpaleocellispotsmorevisibleandlooselypairedwithherringboneunits; groundremainschestnutnotwhitened. Noexactringgeometry/numbervalidation, somepatchesstilllinear; PWL qualitativebook-supportedmarkingonly. Youngpalergreybrownthinstreaks/redbrownfaceeyes/grayhornbilltoes/formedwingfaintnarrowbars/wingpastshorttail/currentgrips retained. Adultbrowniris/yellowhornbill/shorttufts/scapularrow/fleshtoes/darkhornclaws/near-equaldisplay/3birds6feet/titlelabels/forestunchangedoverall. Noage/flight/sexsizeformula. Sourcefaintwingbarcueappliesyoungremigesnotallcoverts; adultocellinevertransferredtoyoung. No sciencepass.


## 20261127T0730Z 139-otus-jolandae-v8
Actual full PNG viewed 2026-11-27 after recovering generated file: initial imagegen display output was truncated by available context, generation itself completed in 38.31s. v8 adult feathered lower legs now show fine gray-brown crossbars/flecks over cream-buff ground; not a measured rendering of specimen colour intensity. Bare ochre toes/dark claws, supported grips, 3 birds, older immature female/formed wings/age-unknown label, adult sizes and forest retained. Primary Sangster2013 Underparts/Variation supports indistinct wavy adult tarsal markings; adult rule not transferred to immature. Local visual improvement only; sex-size ratio, juvenile exact age/iris chronology, nest and flight remain unverified. PASS_WITH_LIMITATIONS; scientifically_verified=false. Problem→evidence→edit→recheck: plain adult tarsi lacked described indistinct marks; adult-only edit applied; actual view shows marks. No global Otus rule inferred.


## 20261127T0730Z 140-otus-rufescens-v8
Actual full generated v8 viewed: narrow muted reddish-brown/pinkish lower eyelid edges on outer adults, rather than bright rings; improvement is subtle, quantitative hue not calibrated. Chestnut/amber irises/black pupils, horn-white bills, plain ochre sparse-dot bellies, near-toe pale feather boundaries, yellowish toes and supported feet retained. Central rich-rufescent mesoptile unchanged, no adult rim rule transferred; its exact age/iris/flight remain unknown. Titlev8/pending footer visible,3birds6feet and forestbranch preserved. Guide178 supportsadult rim only; Sangster2013 supports preserving corrected plain belly; original Warakagoda2004p102 was actually read later this cycle and supports mesoptile colours but not flight. Problem→evidence→edit→recheck: dark adult rim targeted, muted reddish rim visible at normal full view, all other characters retained qualitatively; no whole-species sciencepass. PASS_WITH_LIMITATIONS/scientifically_verified=false.


## 20261127T0730Z 142-asio-grammicus-v6
Full generated v6 actually viewed. Adult four feathered leg cuffs reddish-brown, greyish-brown bare toes and darker claws/grips retained; no new naked shanks. Young coolgreyback/cinnamonbuffbreast/down/feet unaltered qualitatively. Adult hazel eyes/bluegraybills/tufts/near equalbody size/no white shoulder spots maintained.3birds6supportedfeet, version and pendingfooter legible. Local colour correction supported by Mikkola printed500 (PDF502) identification text freshly read; sourceID covers500–501 but no claim freshly viewing501 photograph. Bouglouan104 agrees, secondary synthesis not independent growthresearch. Problem→evidence→edit→recheck: ivory adultleg feathers→speciesreddishbrown→adult-only recolour visibly applied. Exactcolourcalibration/juvenileageirisflight/sexratiostillunknown; scientifically_verified=false.


## 20261127T0730Z 143-asio-solomonensis-v6
Actual full v6 viewed: young distal hooked bill now black/darkcharcoal while nasal/cere basal patch remains bluegrey; boundaries clearly separated, minimal specular highlight. Orange-yellow eyes/darkmask/unbarredheadventraldown/emergingbarredwing retained, walkingyoungtwofeetcontactearth/root, adults unchanged qualitatively;3birds6feet/titlev6/pendingfooter visible. Actual primary LoynDebus2000p288 supports this individual age-unknown barepart combination; no matureflight/nestmaterial inference. Problem→evidence→edit→recheck: blue-grey spread overbill→primarydistinguishesblackbillfromcere→distalonlydarkening→visible distinction. Whole-sciencefalse; downcolour/precisefeatherlength/age/sexratio unresolved. Previousguide'juvenileundescribed' recorded as omission relative to2000paper, not supportforinventedyoung.


## Resume20261127T0830Z
Actual edited full PNG viewed2026-11-27: outeradult cheek filaments substantiallyshorter/softer, no long straight wires; featherlikeirregularfrayedendsremain. Exactlivefilamentlengthnotcalibrated; localdesignimprovementonly. Adultyelloweyes/oliveyellowbill/plaincrown/whitewingpatches/streakedbelly/yellowfeet/darkclaws/earlessoutline retainedqualitatively. Centerolderyoungdarkbrowniris/compactformedwing/shorttail/ageunknownlabel retained; smallrenderingdrift in featherdetails noted, notpixel-identical. Threebirdssixfeetnaturalbranchsupport, noflight/nestclaim; titlev5/pendingfooter readable. Sourceprimaryprinted12/PDF13actualreread anduploadedguide473/PDF475agreeauricularfilamenttrait; no transferadulttraittoyoung. Researchnew0/reused3IDs; exactage/juvenilemodernsplitlocality/iris chronology/sexquantitativeratio remainunknown. Problem→evidence→edit→recheck: promptlongfilamentproducedmammalianwires, reducedlengthandregularity, actualfullviewshowswireeffectremoved. Lesson actualappliedvisuallyeffectivehere, notvalidatedallNinox; #144candidate notchanged withoutfullcurrentreview. PASS_WITH_LIMITATIONS/scientifically_verified=false.
Complete actual edit prompt:
Use case precise-object-edit. Edit this recovered #145 Ninox philippensis v5 plate. ONLY correct the two ADULTS' exaggerated straight wire-like cheek whiskers: replace long naked strands extending far sideways with SHORTER, soft irregular tapering filamentous EAR-COVERT FEATHER tips lying mostly along the dark cheek plumage, a few delicate ends projecting slightly beyond cheek silhouette. They must look like feather extensions, gently curved/frayed, not mammalian vibrissae, fishing line, horns or ear tufts. Do not remove all auricular feather texture. Preserve rounded earless adult heads, yellow eyes, buffwhite brows, oliveyellow bills, plainbrown back/limitedwhitewingmarks/streakedventrum/yellowfeet/blackclaws, exactbodyproportions and allfootgrips. Central age-unknown YOUNG entirely unchanged, no adult trait transfer. Exact3 birds6supportedfeet, continuous mossy branch/Luzonforest/titlev5/labels/not-to-scale/sciencependingfooter unchanged. No new age/flight/nest/sex-ratio claim.


146-ninox-mindorensis-v5
Full generated v5 actually viewed: centerlabel explicitly JUVENILERECONSTRUCTION/AGEPLUMAGEUNVERIFIED; pendingfooterlegible. Threebirds/sixsupportedfeet, adultsfinebarring/eyes/bills/claws and unknownyoungclosedeyes/concealedwing-tail retainedqualitatively. No newscientificphenotype claim. Problem→evidence→change→recheck: AGEUNKNOWNnotadequateforunsupportedplumage; speciesprimarynojuvenilediagnosis+guideundescribed; explicitunverifiedlabelapplied; visuallyeffectiveevidencecommunicationonly. Stillunknownyoungage/iris/feathersequence/locomotion/nest/sexratio; notscientificallypassed. Ruleappliedonlythisplate; neighboring147alreadyhasunverifiedlabel, don'tduplicateeditthere. Sourceoriginalreadandpriorindexbibliographyreused; new0.

147-ninox-leventisi-v6
Actualfullv6viewed: adultscaledyellowtarsi nowwithsparsefinepalebristleedges, scalesshowthrough; notdenseboots. Mostlypaleclawsdarktips/yellowtoecontacts/paleadultirises/barredbody/whitethroatretained. Centerunknownyoungunchangedqualitatively and explicitPLUMAGEUNVERIFIEDlabelretained; 3birds6supportedfeet. Exactbristledensity/lengthnotmeasured, localtexturedesignrefinementonly. Primaryprinted15/PDF16supportsmostlythinbristles; no transfertojuvenile; juvenileage/iris/flight/nestunknown. Problem→smoothshanks→primarybristlecovered→sparseadult-onlyedit→finebristlesvisible; promptappliedeffectiveinthisplateonly. No new sciencepass.

148-ninox-rumseyi-v6
Actualfullv6view: adultsupperchestlongshaftsreplacedwithsmallweakshortdarkflecks/brokenbarfragments, lowerabdomenlargelyplainwarmfulvous. Whitethroat/eye/bill/crownwingpatterns/yellowlegs/mostlyblackclawsunchangedqualitatively; centerunverifiedyoung/shortdown-obscuredwing/step/uncertaintylabels preserved;3birds6contacts. Somefragmentrowsstillregular, exactpatternfrequencyunmeasured; PASS_WITH_LIMITATIONS notsciencepass. PrimaryCebudiagnosis supportsweakspeckles/shortbrokenbars, notLuzonlongshafts. Ruleappliedlocalonly; no newjuveniledevelopmentvalidation. Unknownyoungage/iris/flight/nestandsexratio. Source reusedpublicationnotnewresearchpaper.

149-ninox-odiosa-v7
Fullv7actuallyviewed: adultbaretoesnowochreyellowishbrown, clawsduskyhorn/darktipsunchangedqualitatively, featheredtarsiboundary/grips preserved. Younggrayishbaretoesunchanged/unverified, noadulttransfer. Diagnosticbrownband/whitethroat/palestreakedbelly/eyes/bill/sizecomposition/titlev7/alllabels/3birds6feet preserved. Colourqualitativeguide487only; no photometriccalibration. BirdForum403notnewread; Frenchleadbodynotyetfullyreviewed, notindependentscientificevidence. Source new0/bookreuse1, juvenilephenotypeunknown. Problem→grayadulttoes→guideyellowbrown→adultonlyrecolour→visiblewarmtone; no universalfeetcolourrule. PASS_WITH_LIMITATIONS/sciencefalse.

150-ninox-variegata-v7
Actualfullv7viewed: fewfinepaleadulttoebristlesvisibleespeciallylefttoeoutline, yellow-scaledskin remainsopen; changeverysubtle/rightfootpartlyobscured, notassertquantifiedbristledensityorcompleteanatomicalcalibration. Duskyhornclaws/legfeatherboundary/yelloweyes/hornbill/plainadultcrown/barredwing/scalyventrum preservedqualitatively. Centerunverifiedyoungunchanged anduncertaintyfooterretained,3birds6supportedfeet/titlev7legible. Guide497supportsadultbristledtoes, photometadatadoesnotsupportprecisebristlesorjuvenile. Problem→smoothadulttoeappearance→speciesbristledtoes→sparseadultonlyaddition→smallvisualchange; ruleappliedbutonlylimitedvisualeffectverified. PASS_WITH_LIMITATIONS/sciencefalse. Exactyoungage/iris/flight/nest/sexratio remainunknown. No crossspeciestransferfromwronginitialManuspage.

## 151-athene-jacquinoti-v6
Actualfullv6viewed: formerdarkholeinupperrighttrunkreplacedsolidbark/lichen, noreplacednest/eggs/cavity. Entirebirds/oliveadultbills/yellowishfeet/darkclaws/eye/plumage/support/juvenileunverifiedlabelsretainedqualitatively; exact3birds6footcontacts. Environmentaldesignrevisiononly, notnewnestknowledgeorbiologicalerrorclaim. Problem→unverifiednestlikecue→sourceshabitat/museumprovenancenotnest→neutralbarkbackground→actualviewconfirmsremoved. Juvenileage/plumage/iris/flight/sexmetricunknown, sciencefalse. No repeatoldbillfix. Ruleappliedvisuallyeffectiveforcompositiononly, notglobalecologicalvalidation.

## 152-uroglaux-dimorpha-v6
ActualinitialandsecondfullPNGsviewed: initialdenseblackcomb rejected/preserved, secondadultbristlefansfewer/lesssolidbutremainingleftshaftsarepartlyparallel. Localimprovementlimited, exactdensity/lengthunknown, notphotorealcalibrated. Greyblueadultbills/darktips/yelloweyesfeet/longtails/bodybars/3birds6branchcontacts preservedqualitatively. Evidence-supportedwhiteyoungface/ventrum/frostygreyupperparts/yellowiridesfeetunchanged, noage/flightclaim. Problem→missingblackrictalcontrast→guide498caption→initialoverdense→targetedthinning→visiblepartialimprovement. SourceShanyPDFunavailablecurrenttool/landingabstractonlyfresh, historicalscanreadretainednotinvented; bookactualread. No universalblackbristlesforotherowls. PASS_WITH_LIMITATIONS/sciencefalse, residualstylizationqueued.

## 153-jubula-lettii-v6
Actualfullv6view: subtle greyupperproximaladulttoe/anklepatchesnowvisible, mostbaretoesyellow; exacttoeversuscuffboundarypartlyobscured, no claimallpatchgeometrycalibrated. Hornclawsdarktips/grips unchangedqualitatively; centerimmatureyellowfeet/reducedmane/whiteface/formedwingstail preserved.3birds6feet/titlev6/footerreadable. Adultgreyuppersidepatchesfromguide357only, nottransferredyoung. MLcurrentbotwallrecorded, nofreshphoto/narrativeclaim. Problem→plainyellowadultdigits→speciespatches→smalllocalizedshade→limitedvisualeffectseen. PASS_WITH_LIMITATIONS/sciencefalse; age/sexratio/flightthreshold/nestunknown. No repeatedmaneedit.

## 155-scotopelia-ussheri-v6
Actualfullv6view: fouradultfeetvisibleclawcurvesnowmostlylightbeige-horn, softgreyshadingat tipsnotuniformblackhooks; yelloworangetoe skinunchanged, youngclawsremainuntoucheddark. Adultbluegreybill/yellowcere/darkeyes/plainrufousmantle/wingbars/6footcontacts andolderyoungformedbarredwing/stubbierpose retainedqualitatively. Conditional4–5monthlabelandunknownhatchdisclaimerretained. Paletteguide307only, original2015barepartsdoesnotstateclawcolour, limitationexplicit; notindependentprimaryvalidation. Problem→darkadultclaws→guidepalehorn→adultonlylightening→actualviewconfirmsmajoritycurvepale. No genericallfishowllightclawrule; nextspeciesmustownsource. Sciencefalse/exactage/sexheight/nestunknown. New0/reuse3.

## 157-scotopelia-bouvieri-v6
# 157 Scotopelia bouvieri v6 actual review
Actually viewed v5 full and built-in edited full1536x1024. Both adult exposed bills now read pale warm horn over their greater surface, with shaded lower edges, instead of former largely slate-grey; central immature unchanged. Improvement verified visually, not calibrated spectral colour measurement. Scapulars retained because historical fulvous vs book white descriptions conflict and no new fresh comparative photo establishes a correction. Dark eyes, bare yellow legs/blackish claws, plain off-white thighs, heavily streaked ventra, formed central wings/tail retained. Exactly3 owls and6 supported feet on branches, stable anatomy; labels/pendingfooter retained. Near-equal adult sizes are a conservative design choice, sex ratio unknown. Juvenile precise age/flight/nest and iris development remain unknown. PASS_WITH_LIMITATIONS; scientifically_verified false/user unconfirmed.
Iteration problem—evidence—change—recheck: yellow cere alone had obscured slate distal bill; Mikkola printed308 and cautiously read historical specimen support warm horn/yellow; target actual bill beyond cere; observed lighter horn now. Rule actually applied to157;155 intentionally remains bluegrey as independently supported, no genus-wide palette transfer. No extra species count.

## 158-phodilus-badius-v6
# 158 Phodilus badius v6 actual review
Fresh v5 full and edited full1536x1024 actually viewed. Both outer adults now have dark brown-horn hooked claws over most of their visible curves, with small reflected highlights; toe skin remains pale yellowish-brown and tarsi feathered. Centre older juvenile claws unchanged lighter, not an adult-trait transfer. Exactly3 owls/6 supported feet; juvenile seated body supported at cavityrim, formed short folded wing and residual loose down retained. Original vivid salmon/russet/buff developmental boundary, pale bills/dark eyes, near-equal adult sizes, forest/cavity composition/title/labels/pending footer retained. No extra edit needed for this narrow target. PASS_WITH_LIMITATIONS; scientifically_verified false, userunconfirmed. Adult facial-lid detail/precise iris chronology, juvenile exactage/flight/sex/Nias nest unknown. Primary Finsch1905 does not describe claw colour; book-only calibration for the claw decision, not independent scientific confirmation.
Iteration: pale claws were not equivalent to lighter toe skin. Adults-only mask instruction produced visually darker horn while leaving skin and young unaffected, verified here. Do not globalize:155 paleadultclaws/157blackishadultclaws have separate species evidence. Previously corrected Chasen misattribution remains withdrawn, older juvenile stage not redrawn to invented early down.

## 152v7 rictal comb repeat check
#152v7 actual review2026-11-27
Actualv6full andv7generatedfull viewed. Leftadult parallel comb-like strokes now lessconspicuous; rictalblackshafts also reduced so exactblacktraitvisibility/photographiccalibration still limited. Rightadult fineblackstreaks lessuniform; no claim exactshaftcount. Threebirds/sixsupportedfeet/titlev7/greybluebillsyelloweyesfeetblackclawslongadulttails/centerwhitefaceventrumgreyupperparts/forest preserved. Centerstage follows actualfreshreadShanyp74singleolderdownyfledgling, nothatchday/firstflight. Noeditneededforthe narrowly reduced comb rhythm, remainingdensity/contrast queued. PASS_WITH_LIMITATIONS/sciencefalse/userunconfirmed.
Problem→priorv6explicitparallelism→guide498trait/photo+newlyreachableprimaryyoungscan→targetirregular isolated fineadultshafts→actualrechecklessrhythm butreducedblackcontrast. Ruleapplied andpartialresult verified only152; no genuswidewhiskerrule. Uploadedguide andprimaryeachreused1; accessupgrades2, new0. Unknownage/sexratio/irisprogression/nest retained.

## 110-megascops-barbarus-v14
#110v14 actualreview NEEDS_REVISION/sciencefalse
Actualv13/reference/initialv14/secondv14full allviewed. Newphotographicmicrograinprioritythenstipplepatchworkedits BOTH stillproduceoutlinedclosedU/Vloops. Secondlowerbellyparticularlyclearcoils; nomaterialsuccess, notclaimbalancedshortavianfeathercalibration. Actual3birds6feet/youngyelloweyesgreengreybill/narrowbrownotufts/wingtailconcealed/branchsupportandadultpatterns maintained. Addedv14/pendingfooterlegible. Noage/flight/sex/nestclaim. Initialattemptpersisted separately, finalfailedmaterial preservedforreview, oldv13retained.
Problem→repeatededgepromptbias→freshguide214 andactualbrownjuvenilephoto→change semantic materialmethod/photopriority then tonalpatchwork→bothfailed. NewruleproposedbutNOT validated: erasingtexture mayneed a differentgenerationstrategy; do not apply asprovensolution to130/134. Those taxa require ownphoto/stageevidence, notuniversalshortwings. Twoactualimagegen calls, initial43.7s/second38.7s; statusNEEDS_REVISION, archivereadbackisnotart/sciencepass.

## 130-megascops-koepckeae-v9
#130v9 review NEEDS_REVISION/sciencefalse
Actuallyviewedv8/fullprimaryFig1c/initialv9/editedv9full. Entirejuvenile reconstructionproducedcompactgrayratherthanbrownwoolcoat andmorecoherentfinecrossbars/whitebrows/yellowiris/blackfaceedge, closeroriginal2019Loja case. Initialv9introducedbrightwhiteadultlikefoldedwingspots notestablishedinphoto; secondtargetededitremovedbrightspots andblendedcompactformedwingintograybody, actualrecheckconfirmsreduction. Keptformedwing appropriate documentedfledgling, didnotimposehatchlingwingbud.
ResidualoutlinedclosedU/scallopedunitsstillvisiblehead/belly, exactfeatherfidelityunresolved. ThereforeNEEDS_REVISION, partialshape/colour/wingcontrastimprovementonly; nofullmaterial/sciencepass. Bothadultstarsi/toes/claws/near-equaldisplay/3birds6supports/titlev9/footer retained; centralage/sex/flight/subspeciesunknown, nofrog/nestcopied. Sourceprinted104text/95Fig1c, adjacentgnateatermaterialnotowlnest. Newstrategyactualwholejuvenilerebuildimprovedcasepalette/compactness, notvalidatedgeneraltexturefix; backcheck134againstitsownphoto, don'ttransferLojaoutfit.

## 134-megascops-sanctaecatarinae-v9
#134v9 actualreview NEEDS_REVISION/sciencefalse
Actualv8/realWAphoto/initialv9/secondv9fullviewed. Wholevisibleyoungrebuildshiftedcoatgrayer andintroducedtoowhiteforeheadflecks. Secondeditedthese conspicuousflecksaway, actualrecheckconfirmsmoreevencrown, butmajorrepeatedclosedU/curvedwispsremainonheadandchest. Notconvincingmaterialfidelity, NEEDS_REVISION. Noentiregrayjuvenilephenotypepass, colourimprovementonlyrelativev8gold.
Bothadultindividualiriscolours/tarsalfeather-toebase/baregraybrowntoes/darkclaws/supports retained; centraldarkeye/openmutedgreenhornbill/upperbodyhiddenlip/wingtailfeetnotinvented. Titlev9andpendingfooterlegible. Referenceonlyupperbody; cavitygenericnotreconstructimprovisednest. Age/flight/juvenileirisdevelopmentunknown. Photorebuildstrategyfailedmaterialdespiteonefollowup; do notcall130partialpaletteimprovementgeneraltextureproof. Paganooriginalabstract/taxonomynowread supportsvoiceimportance/irisnotdiagnostic, notexactyoungage.
Twoactualimagegen calls ~38.6/38.7s, initialarchivedseparately; preserveoldv8andalluserconfirmation. New0/reuse4IDs, primarybodyaccessupgrade1. Actualscopeincludesunresolvedmaterial, so archiveverificationnotart/sciencepass.

## 165-ninox-punctulata-v7
#165v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse
Actualv6/newv7fullviewed: bothadultbaretoe shaftswarmedfrompinkishcreamgray tosubduedyellowgray/ochregray, scales/darkhornclaws/featheredlegboundary/gripsretained. Notbrightyellow. Juveniletoes/eyes/bill/darkfluff/wing/currentposeunchanged, noclaimyoungbarepartssequence. Sixfootcontacts/3birds/forestroot/exactlabelsandpendingfooter intact, v7visible. Adulttoe decisionbook485only, noindependentprimaryadultcolourvalidation. Unknownsexratio/youngage/flight/nest/iris-billchronologyretained.
Youngsurfacelongcurltexturevisuallypresent, notsolvedbyadulttoeedit; queuephoto-basedmaterialreview withsourceFig3A beforeclaimingexactscientificproblem. Thisrunonlyverifiednarrowadultpalettechange, notoverallscientificfidelity. Ruleappliedadultskinmaskseparatefromfeatheredshank, visuallylimitedsuccess; nostepsshorteningformedyoungwings. PrimaryO'Connell2022p291actualmirrorbodyread notgenericNinoxyoungassumption.

## 166-bubo-cinerascens-v7
#166v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse
Actuallyviewedv6/fullv7 andguide282page. Adultmid/lowerbreast-abdomen coarsetransverseherringbonebars replacedwithfinerdenserbroken darkbrownvermiculations, visuallylessladderlike. Patternstillstylized/precisegeometryunmeasured, notphotographiccolourcalibration. Adulthead/darkeyes/reddisheyerims/paletippedleadgreybill/wingstail/sizes/feet/grips unchangedqualitatively. Rightolderyoungnotedited, retainsformedfoldedwings/grayingplumage/root-supportedstance/estimated35–43days+unknownindividualage/firstflightnotestablished. Threebirds6feet/forest-savanna/labels/titlev7/footer preserved. Noextraeditneededforthisnarrowadultpatternscalechange.
Iteration: coarseventralbars→guidefinevermiculations→adultonlyfinerbrokenlinework→actualviewconfirmsqualitativechange. Do notuseTobiasp78followingB.lacteusunderpartsparagraphasGreyishfact; actualcontextreadingpreventedcross-taxonmisattribution. SameexistingpaperIDreused/expanded166mapping, correctedbibliographypages73–80, originaloldrecordretained. Barlow2022Table2/Fig6supportsolderrootstage/estimatedage, notfirstflightdate. New0/reuse3IDs, correction1, sciencefalse.

## 165-ninox-punctulata-v8
#165v8 actual review PASS_WITH_LIMITATIONS/scientifically_verified=false. Actual v7, original primary Fig3A and generated full1536x1024 viewed. Juvenile head/face now compact dark matte, long conspicuous looping highlights reduced; belly still carries some wispy curved filaments, not exact photograph texture match, queued residual material fidelity. Dark mask and tiny pale cheek traces follow primary photo direction, pupil/iris chronology unverified. Adults retain brown-white speckles/narrow breastband/dark irides/greenyellow bills/yellowgray adult toe skin/darkhornclaws/near-equal display; center two feet/root support, three owls/six contacts, background/labels/pendingfooter remain. Root is generic support not observed nest; photo handling pose not copied. No early-age/flight claim, no adult wing pattern added. Problem→actual primary pixels expose longhair mismatch→texture-only edit using same-species photo→partial compaction/darkening observed; residual belly wisps mean no full material or scientific pass. Apply only this species stage, compare 110/130/134 own reference rather than infer universal cure. Source new0/reuse2, existing primary Fig3A pixel access upgraded1; generationwait recorded. No extra edit necessary for narrow partial improvement; preserve residual as next-priority.

## 110-megascops-barbarus-v15
#110v15 actual review NEEDS_REVISION/sciencefalse. Actual oldv14/photo/initialv15/followupv15 full all viewed. Both texture-only and entire surface repaint prompts failed to erase closedU/V scallops, especially pale lowerbelly and crown. No demonstrated material improvement; v15 is an archived failed iteration, not scientific pass or new species. Adultspecies/eyes/bill/pinktoes/palehornclaws/near-equaldisplay, centralyelloweyes/greengraybill/narrowbrows/no tufts/concealedwingtail,3birds6grips/forest/title/footer retained qualitatively. Preciseage/flight/sex/nest stillunknown. Initialattempt separatelypersisted. Problem→samebrightedgebias→fresh same-speciesphoto+guide214→matte/stochasticgrain then complete surface repaint→failure verified. This strategy not validated; don't propagate as fix to130/134. Those require their own evidence. #165 partialheadcompaction didnot generalize. Twoactualimagegencalls/initial and edit prompts/waits persisted; archive validation means recoverability only.

## 130-megascops-koepckeae-v10
#130v10 actual review NEEDS_REVISION/sciencefalse. Actual v9/ownprimaryFig1c/initialv10/followupfull viewed. Two edits still retain repeated outlined curved/closedU featherunits on chest/belly, crown; no full texture cure. Followup subtle lowercontrast only, not scientific improvement. Supported graywhitefinebarreddirection/whitebrows/yelloweyes/blackdiscedge/bluegraybill/compactformedwing with reducedwhitecontrast retained, no frog/nest copied. Adults tarsalFEATHERSbuffyellowflecked/baregraybrowntoes/darkhornclaws/near-equaldisplay retained;3birds6footcontacts/branch/environment/titlev10/pendingfooter correct. Exactage/flight/subspecies/sex unknown. Initialattemptarchived. Problem→v9closedunitcoat→primaryshortfeatherphoto+text/guide222→diffusebar/grain then photographicshortfeatherrepaint→stillmaterialfailure, no universalfix claim. Photoreference alone didnot override image's existing edge bias; further strategy needs ownstageactualphoto and freshreview. Archive verification not visualpass.

## 134-megascops-sanctaecatarinae-v10
#134v10 actual review NEEDS_REVISION/sciencefalse. Actual v9/ownWAphoto/initialv10/followupfull viewed. Narrow pale orbitalfeatheraccent remains weak after specificfollowup, not demonstrably matched tophoto; long curved/scallopedunits still dominate crown/upperbody. No claim material or orbitalrim fixed. Dark juvenileeye/openmutedgreenhornbill/roundedhead/hiddenfeetwingtail/cavityrim/bodyextent retained. Two adults individualiriscolours/near-equaldisplay/featheredtarsitoebase/baregraybrowntoes/darkclaws/fourvisiblebranchgrips/environment/labels/v10/footer preserved. Onlyvisibleupperbody reference; age/flight/developmentunknown and improvisednest not copied. Initialattemptpersisted. Problem→actualgrayfinegrain/softpaleorbitreference versuscurlytarget→texture+rimedit then rim-only→insufficientchangeverified. More words didnot overcome existingrenderedges; this method not validated and cannottransferasfix. New0/reuse4IDs. Scientificfalse, archive recoverability only; nextcycle choose other source-backeddefect rather than third near-identicalattempt.

## 167-ketupa-poensis-v7
#167v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actualv6full andeditedfull viewed. Bothadultbaretoes nowcoolbluegray ratherthanwarmfleshygray, skin scales/shapes/grips/darkhornclaws and featheredtarsitoebase preserved. Rightyoung unchangedlightertoes/formedbarredwings/tail/weak tufts/blackbrow/darkeyes/slatebill/age-unknownlabel retained; no adultpalette transfer. Adultdarkeyes/paleblueedgelids/slatebills/rufousfeathers/whitescapulars/near-equaldisplay/3birds6branchcontacts/background/footer/v7title preserved. Noextraeditneededfornarrowtoe target. Exacttoe spectralcolour/sexheight/youngsoftpartchronology/flight/nestunknown, guide-onlycolourdecision notindependentprimaryvalidation. Problem→warmtoe bias→guide284bluegray→adultskin-onlycoolgrayedit→qualitativechangeactuallyviewed. Appliedandvisuallyeffectivehere, no automaticbluegrayfor168whoseadulttoesyellow. #165youngtexturepartialdidnotfix110/130/134; unresolved failuresretained inqueue. New0/reuse2ID. Archivereadbacknot scientificpass.

## 168-ketupa-leucosticta-v7
#168v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actualv6/editedfull1536x1024viewed. Bothadultlowestcentralwhiteabdomen nowlessconnectedbars/moresmallseparatedduskyflecks, retainssomebarsandregionalvariation, visuallymeets narrow documentedphenotypedirection. Upperbreast/flankstrongpattern/wingtailbars/headwhitebrow/tufttips/greenyelloweyesbills/barredtarsifeathers/paleyellowtoesblackclaws/near-equaldisplay unchangedqualitatively. ENTIRE rightyoungnearwhite/rufousbars/graybill/darkeyes/lowstep/formedwingboundary andtwofeet on connectedbranches retained; noadultsoftparttransfer. 3birds6footcontacts/forest/nonnest/labels/v7/footer intact. Noextraeditneededfornarrowadultzone. Exactpatternmap/scientificcalibrationpending, adultventraldecisionguide278only, Tobiascomparisonnotventralcorroboration. Age/iris/bill/wing/flightchronologyunknown; Perseeoriginalbodyfailed remains historicalonly, nofresh50dayclaim. Youngcurlmaterial remainspending ownphoto comparison, notsolvedbyadultedit. Problem→coarseconnectedlowbellybars→booksmallspotwhiteabdomen→adultlowestzoneflecks→qualitativechangeverified. Localruleappliedandviewed, notallAkunbarsinvalid andnotuniversalunmarkedowlbelly. #167toe bluegray contrast retainedonly167, hereyellowappropriate. New0/reuse2freshworks+1blockedhistoricalID.

## 169-ketupa-shelleyi-v7
#169v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actuallyviewedv6/initialv7/followupfull. Adultclawsproximalcurves nowlightgrayhorn withdarkhooktips, comparedv6allslate. Initialclawedit erased/diminishedadultposteriorcrownwhitepatch, detectedinwholeimagecomparison; followuprestoredsmallwhitepatchbehind/betweentuftbasesonbothadults, notscapular/foreheadV. Narrowclawfixretained. Youngwholemesoptile/darkbluegrayiris/guideonlynote/uncalibratedbill/formedwingtail/crouch retained,3birds6footcontacts/forestbranch/labels/v7/pendingfooter preserved. Exactgrayreflectance/clawlength/age/youngsoftparts/flight/sexratio/nestunknown. Adultclawdecisionguide288onlypluspriorhistoricalBouet record, nofreshindependentlivingphotocalibration. Problem→whole-darkclaws→lightbase/darktipedit→crownregression→targetedrestore→bothfixandpatchvisuallyverified. Thiscasevalidatesregressiongate, notgeneralmodelimprovement. Adultclawpalettecannottransfer170withoutownsource. Twoactualimagegencalls/initialarchived; new0/sourcefresh2+historical1.

## 170-glaucidium-sanchezi-v7
#170v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actualv6/fullv7viewed: adultbaretoe shafts nowmutedyellowishgray/warmgrayochre ratherthanbrightyellow; skin scales/grips/clawshapes/darktips/featherboundary retained. Sparsebristles requestedbut notclearlyresolvedinwholeplate, NOTvalidatedbristledensity; keeppendingfinefootcheck, do notaddlonghairjusttoforcevisibility. Rightimmaturetoesremainyellow, greyunspottedcrown/graycere/darkiris/shortformedwing/hidden tail retained. Adultmaleolivebrown/femalerufousplumage/yelloweyes/hornbills/near-equaldisplay and3birds6supportedfeet/forest/labels/footer/v7 preserved. Noextraeditneededfornarrowlargepaletteimprovement; completefootmicroanatomynotpassed. Book384toepaletteonly, primary2024cloudforestnottoecorroboration. Exactsexheight/youngage/flight/irisandfeathersequenceunknown. Problem→oversaturatedadulttoes→ownspeciesyellowgraybristleddescription→skin-onlysubdue→palettechangeobserved/bristlenotproven. Localpaletteapplicationvalid, cannotuniversalizeortransferadulttoyoung. New0/reuse2.

## 171-glaucidium-palmarum-v7
#171v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actualv6/fullv7viewed: adultclawproximalcurves nowwarmbeigehorn versusoldslate, darktipsretained; shape/grips/paleyellowskin/featheredtarsalboundaries preserved. Rightyoungbareparts unchanged, oldergrayplaincrown/fewforeheadflecks/shortformedwing/hidden tail. Adultmutedhornbillsv6fix/yelloweyes/whitecrowndots/cinnamonstreaks/tailbars/near-equaldisplay preserved.3birds6branchcontacts/drypalmcontext/labels/footer/v7retained. Exacthornreflectance stillartinterpretation, no independentlivingclawphotocalibration; bristledtoesnotfreshlyvalidated. Noextraeditneededfornarrowclawchange, youngage/iris/flight/sexheight/tailcountvariationunknown. Problem→darkclaws→speciesguide385horn-darktips→adultclawsheathonly→palettechangevisuallyverified. Sameoperation169neutralgraydifferent171warmhorn showsneedownspeciescolour, notglobalpaleclawsrule. OriginalNelson supportsadulttypepattern/palmforestnotclawcolourorjuvenilechronology; pendingretrievalstatuscorrectedinresearchifactualread. New0/reuse2sourceIDs.

## 172-tyto-castanops-v7
#172v7 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actualv6/fullv7viewed. Bothadultclaw maincurves nowdarkblackishbrownhorn insteadlightgray, highlightbounded; graybrownskin/scales/tarsalfeathers/grips/curvaturepreserved. Entiredownyyoungclaws/feet/face/darkiris/ivorybill/creamdown/compactwinghidden tail/lowtwofootstep unchanged. Female fuller/larger/darker andpalermale retained, quantitativeheightratiounknownnotmassdoubling. 3birds6footcontacts/eucalyptushollow/log/labels/Clementstaxonplaque/pendingunknownnotes/version7 retained. Only2D newversion; #172v3 and3Dtask untouched. Sourceguide110clawcolour, ABSAsexbiometrics notcolourproof; Debus185Tasmaniandownyemergence notQueenslandflightstage. Exactyoungday/iris/wingsequence/flight/nestmaterialunknown. Problem→paleadultclaws→speciesblackishbrown→adultclaws-onlydarken→actualview confirmsnarrowpalettechange, no youngtransfer. Contrast171warmhorn/169lightgray retainedasownsourceboundary, noglobalclawpalette. ABSArowmisreadtentativenumbercorrectedbeforegenerationtoactualmiddleclaw19.3–23.8m/21.7–33.5f; no numericalgeometryused. New0/reuse3.

## 110-megascops-barbarus-v16
#110v16 actualreview PASS_WITH_LIMITATIONS/sciencefalse. Actualadult-onlystylecrop/ownjuvenilephoto/freshwholeplate/youngclosecrop viewed. Clearmaterialimprovement comparedv15: juvenilefinegranularshortaviantexture/diffusegraybrownbands/palebelly, conspicuousclosedUloops notdominant; somewispyouterdown remains, exactfeathermapnotcalibrated. Noearpoints/yelloweyes/greengraybill/compactconcealedwinghidden tail/twofootgrips. Newwholeplateadultswerealsoaudited: brownrufousocellatedpattern/whitepatches/branchedshafts/yelloweyes/greenbills/pinkbaretoes/hornclaws/shorttail-longwings retaineddirections; ear tuftsvariableallowedbyfieldphotographs. Leftmaleperchslightlyhigher, crown-to-toebodyscalesnear-equal/femalefuller, notquantifiedsexratio.3birds6securefeet/Guatemalanpineoak/labels/v16/pendingunknownfootercorrect; nooccupiednest/flightclaim. Wholeboardnewlayoutnotpixelpreserveclaim. Noextraeditneededafterfull+cropreview. Problem→v9–15targetimageedge-lock→actualphoto+ADULTONLYstylecrop/newtriofromscratch→visibletextureimprovementverifiedhere. Rule discovered/applied/onecaseeffective, NOT universalcure; next130mustownphoto/stageandactualcheck. Exactage/sex/flight/irisandfeatherchronology/colourcalibrationunknown; scientificfalse/userunconfirmed. New0/reuse2, singleactualnewimagegen.

## 130-megascops-koepckeae-v11
# #130 Megascops koepckeae v11 — actual review, NEEDS_REVISION
Sources reused: KOEP-ALARCON-2023 (original printed104 text / printed95 Fig1c photo actually read/viewed), KOEP-MIK2013-222 (same MIKKOLA-2013 guide, printed222). New bibliography0. Full source limits and generation prompt in species record; edit prompt and both waits in run record.
Whole initial and edited 1536x1024 plates + separate juvenile close crops actually viewed. Adults independently checked after complete regeneration: yellow eyes, bluish/greenish horn bills, dark flecked crown/tufts, white scapular breaks, streaked/barred underparts, pale flecked tarsal feathers, graybrown bare toes and dark claws. Warm sunset orange is rendering, not measured taxon colour calibration. Adult near-equal crown-to-toe display is not a sex size finding. Three birds, two feet each, six branch contacts; no unsupported flight, nest, prey or frog. Title/roles/pending footer retained.
Problem→evidence→change→recheck: initial juvenile had conspicuous white oval wing spots, unlike Alarcon Fig1c; edit removed those spots while keeping a short formed folded wing. HOWEVER edited flank/belly developed conspicuous curled U/V filament loops, less consistent with actual fine transverse barred photo. Mark NEEDS_REVISION; do not declare texture solved or scientific pass. Both initial and edited retained; prior v1–v10 preserved. Juvenile white brows/black facial edge/yellow eyes/barred compact body broadly retained; exact age/sex/flight/feather chronology unverified.
Iteration lesson: adult-only style + actual juvenile photo improved #110 texture once but did not transfer successfully to #130 after this edit. 'Short fine down/filament' wording can still provoke curls. Actual application two imagegen calls, no universal validation. Next oldest batch cycle prioritizes this unresolved texture; use same actual Fig1c, preserve legal formed wing, avoid white adult wing marks and hair loops. Archive VERIFIED will mean exact recoverable PNG/research, not science approval.


## 130-megascops-koepckeae-v12
#130 v12 actual whole image viewed against original Alarcon Fig1c and v11. Horizontal lower bands more coherent but obvious curled filaments persist through chest/flank; NEEDS_REVISION, not solved. Adults yelloweyes/bluehornbills/graybrown toes/darkclaws/pale flecked tarsi, three birds/six branch contacts, labels/version/pending footer retained directions. Young legal formed wing/whitebrows/blackfaceedge/yelloweyes retained; exact age/flight/feather chronology/sex unknown. Problem curled Uloops→own-photo flat crossbands edit→some horizontal alignment, curl texture not eliminated. Negative loops wording alone ineffective here; do not claim model improvement. Source new0 reuse2, actual research/prompt in species record; prior versions untouched.

## 176-otus-pembaensis-v7
#176v7 wholeplate actually viewed: adulttoe skin now neutralgray instead beige, darkbrownblacktip claws retained, tarsalbase/grips intact. Young beige feet/unverifieddarkiris/bill/whitishcrossbarredmesoptile unchanged; existing young material still stylized and not calibrated. Adults yelloweyes/darkgreenbill/plaincrowns/narrowscapularline/near-equalscale preserved; all6 branchcontacts/titlev7/footer readable. Palette fix supported guide135 only, institution primarynestunknown remains. Problem warmadulttoe→speciesgraydescription→skinonlyedit→grayseen; local goal works here, no youngtransfer/universal rule. Scientificfalse/exactage/iris/flight/sexheightunknown; no newsource. PASS_WITH_LIMITATIONS.

## 177-otus-hartlaubi-v8
#177v8 actualwholeview: adultclawsnowdarkbrown/chocolatehorn versuscoolgray, darktipsremain. Yellowochretoes/featherboundary/6branchcontacts retained, young entirely retainedincludingunverifieddarkeyes/bill/claws/formeddevelopingwing/nonflyingstance. Adultyelloweyes/yellowgraytippedbills/localbristles/whitescapulars/near-equaldisplay unchanged directions. v8placedonfooter nottitlenextasasked butlegiblecorrectversion. Noextraeditneedednarrowpalette; brownreflectanceguide-only notphotometric. Exactyoungage/bareparts/tarsalfeathermapunknown. Problemcoolgrayclaws→ownbookbrown→adultonlyedit→brownseen, notuniversalpalette. Nauroisfresh403andhistoricalfactsdistinguished; no freshPDFread claim. PASS_WITH_LIMITATIONS sciencefalse.

## 178-otus-insularis-v7
#178v7 bothinitialandtextcorrectedwholeplates viewed: leftmale baretarsi/toes now subduedpalegrayyellow, femalevariation andyoungfeetunchanged; no feathersadded, darkclaws/grips retained. Initialimage added 'Precise-Object-Edit' undertitle; actualdetected and imagegenedited again, finalonlyv7, allotherlabels intact. Bothadultbilldarktips/yelloweyes/bodypatterns, youngbarredfluff/formedwings/twofeet/fieldagecategory preserved; exactyoungage/iris/flightthreshold notvalidated. 3birds6contacts/forestcorrect. Paletteownbook138only, Currie2004 actualprimary supportsbarelegs andfieldfledglingcategory, nottoephotometry. Problemoversaturatedmaleleg→palegrayyellowedit→correctcolourplusunwantedtext→textonlyedit→bothvisuallyconfirmed. New0/reuse2; sciencefalse, PASS_WITH_LIMITATIONS. Lesson alwayscheckalltext afterlocaledit; don't leak implementationwords.

## 175-otus-ireneae-v8
#175v8 wholeplate actualview: bothadultclawsmuchdarkerbrownwithblackishhooks, palegraypinkbrown baretoe shafts broadly retained; exactskin/clawjunction darktransition uncalibrated/pendingmicrocheck, not pixelunchangedclaim. Youngpaleclaws/eyes/bill/body retained. Adults paleeyes/greenhornbill/pinkgraycere/morph/tarsalocclusion preserved. Threebirds6branchcontacts/threeunknownfooterlines/titlev8legible. Ownsourcebook134+OwlPagessecondaryagreepalette butnotindependentmeasurement. Problempaleclaws→darkbrownblacktipadults-only→qualitativedarkeningconfirmed; no youngtransfer. Exactage/iris/flight/tarsalboundary unknown, PASS_WITH_LIMITATIONS sciencefalse. 178textpollutionbackcheckednonehere.

## 134-megascops-sanctaecatarinae-v11
#134v11 initial/finalwholeplates andactualWikiAves RIGHTyoung photo viewed. Replacingvisibleyoungfromownphoto did NOT suppress long outlinedU/Vloops, now evenmorecrisp; orbitalpaleedgevisiblebutnotfaithfullycalibrated. NEEDS_REVISION, notmaterialsuccess. Initialretainedv10title incorrectly, secondimagegen fixedv11actualview; initialalsoarchived. Youngdarkeye/greenhornopenbill/roundedhead/bodyextentbehindcavitylip/hiddenwingtailfeet retained, no inventedhiddenanatomy. Adultindividualirides/greenishgraybills/lightgraybrowntoes/darkclaws/fouradultbranchgrips/near-equalbody/Araucaria/cavity/roles/pendingfooter preserved directions. Cavitydesigninference notreconstructionofimprovisedphoto nest. Exactyoungage/flight/wingfeetunknown; book239 explicitlyyoungunknown. Problemcurledtexture/weakrim→photo-referencedvisibleyoungreplacement→loopsstilldominant→textversionfix→failurehonestlyretained. Repeatingwording/localeditsnotvalidated; queue134and130 for a genuinelydifferent reconstruction approach nexttime. New0/reuse3; sciencefalse.

## 179-otus-mayottensis-v6
#179v6 actualv5/fieldadultphoto/generatedwholeviewed. Smalladultthroatwhitishgroundnowvisiblebeneathbothbills withdarklines/barring retained; becomes narrowVcollar, preciseextentnotcalibrated. Bauerphoto headtilted/shadedthroat doesnotindependentlymeasurewhiteextent; colourgoalguide139only, notpopulationproof. Brownventrum/reducedshoulderflecks/yelloweyes/grayhornbills/near-equaladultbody/shortbaretarsus/graybrowntoes/darkclaws retained, threebirds6footcontacts/evergreenbranch/labels/v6/footer intact. Youngunchangedclosedeyes/unknownplumage, museumimmatureidentityNOTphenotypeevidence; no youngscientificpass. Problemuncontrastedbrownthroat→bookwhitethroatwithdarkmarks→localedit→whitishbasevisuallyseen, actualfeatherextentstillpending. New0/reuse2/sciencefalse/PASS_WITH_LIMITATIONS. Needindependentproperlylitadultthroatphoto beforecalibration.

## 195-otus-brookii-v6
#195v6 actualwholeplatevs v5: bothadultclawsmaincurves nowdarkhornbrown/gray ratherthanverylightgray; paleallowedtoes/featheredtarsalboundary/clawshapes/sixgrips retained. Youngpaleclaws/whitishrufousbelly/rufoushead/mesoptilebars/formedwing/shorttail unchanged, uncalibratedcurlmaterialnotclaimedfixed. Adultlongwhiteinnertufts/brows/paleyellowbills/eyevariations/near-equaldisplay, emptycavityforest/rolelabels/pendingfooter/v6 intact. Problemlightclaws→ownbookdarkish→adultonlydarken→qualitativelyseen; hue/tractmicroboundary notmeasured. Gooddie74actualread supportsadult/nestcontext notclawpaletteorjuvenilechronology. Commonsmisidentifiedyoungstillnotborrowed. New0/reuse2/sciencefalse/PASS_WITH_LIMITATIONS.

## 202-ninox-theomacha-v6
#202v6 actualwholeview adultclawsnowblackcharcoal/limitedhighlights, dullyellowbrowntoes/reddishtarsalfeathers/gripsunchanged; youngclawsremainoldpalehorn notadulttransfer. Adultsplainbrowndorsum/chestnutbelly/goldeneyes/yellowbill/greencere preserved. Younggraychocolateupperchest/rufousabdomen/residualgrey/unbarredformedwing/unknowniris-bill/stance retained. 3birds6branchcontacts/titlev6/nominateplaque/unknownfooterintact. Problemgrayclaws→ownbookblack→adultonlyedit→blackvisuallyseen. Sourceowlpagesfreshbodyonlyidentity/distributionnotcolourproof, wrongs580excluded. Exactcolourreflectance/youngage/flight/sexheightunknown; historicalskinnotnewlyread. New0/reuse2/PASS_WITH_LIMITATIONS/sciencefalse.

## 204-glaucidium-sjostedti-v4
#204v4 actualwholeview: adultscalytoe skin now paleyellow ratherthandeeporangegold, cinnamontarsalfeathers retained; hornclawsdarktips/gripsunchanged. Sparsebristlesnotclearlyresolved thusnotvalidated, don'taddhairtoforce. Youngownbareparts/underbarpatternunchanged, Efulenhistoricalvsbookyoungbarconflictstillunknown. Adultwhiteplainthroat/yelloweyesbills/chestnutmantle/whiteheadbars/palelowerbelly retained; 3birds6contacts/titlev4/footerreadable. Problemoversaturatedtoe→guide410paleyellow→adultskinonlyedit→palettequalitativelyconfirmed. Ownbookonlypalette, OwlPagesidentityrange notindependentcolour. New0/reuse2/PASS_WITH_LIMITATIONS/sciencefalse; preciseage/flight/youngiris/billunknown.

## 203-megascops-guatemalae-v4
#203v4 actualwholeandprioradultthroatcropviewed. Smallgraywhite throatground belowadultbills nowclearer, fine darkruf/facialpatternretained; no giantblankwhitebib/lowerbellybarringregression. Adults yelloweyes/greenbills/duskyfleshtoes/hornclaws/featherboundaries/near-equalsizes andsix naturalfootcontacts maintained. Youngunchangedunverifieddarkeyes/greenbill/ageunknownmesoptile/curltexture notclaimedcorrected. Titlev4/nominateplaque/rolelabels/footer/forestintact. Problembrownthroat→freshOwlPagesexplicitwhitish→localonlyedit→palerthroatactuallyseen. Exactpatchshape/hueguide-secondarynotindependentfieldcalibration. MGUAbook supportsotheridentity/stagefacts, notnewmeasuredwhitepatch. New0/reuse2/PASS_WITH_LIMITATIONS/sciencefalse. Neither source validatesyoungday/flight/iris; sourcefactvsdesignwhiteboundary distinguished.

## 201-otus-mantananensis-v10
#201v10 actualv9/primarypublicpreview/finalwholeviewed. Adultclawsmaincurvesnowdarkhornratherthanpalegray, tipsremainblack, palegraybrowntoes/narrowbarezone/tarsalfeathers/gripsretained. Youngpaleclaws/restingclosedeyes/buffhead/mottledupperchest/formedwings/tailconcealment/twofootgrips unchanged, notvalidatednominateyoung. Adultpatterns/yelloweyes/graybills/near-equaldisplay/title#201v10/forest/mixedpopulationplaque/unknownfooter intact. Problempaleadultclaws→ownbook199darkhorn→adultsheathonly→qualitativedarkeningseen, reflectance/skinclawboundaryunmeasured. CurrentoEmbedactuallyreturned exactjuvenileromblonisSemirara title andPhotoArkauthor, 7282byte480x360previewactuallyviewed; notfullvideo/time/preciseyoungiris orfirstflight. Sourcecaptionidentityandcoarsemottlingonly. New0/reuse2/PASS_WITH_LIMITATIONS/sciencefalse, no thirdpartyimagearchived.

## 20261127T1429Z 216-otus-thilohoffmanni-v4
Actual complete output viewed. All three hard bill surfaces are paler low-saturation ivory-yellow; pink ceres and role eye colours remain distinct. Adult heights/plumage/feet/contact and juvenile incomplete disc/pseudo-crown corners/formed wings remain qualitatively stable. Local palette adjustment realized; source conflict primary whitish vs book yellowish retained, no asserted biological error resolved. Whole plate scientific false, exact colour calibration and young age/flight/nest unknown. No immediate further edit indicated for chosen bounded palette. Rule: read actual source wording before declaring colour defect; initial research misstatement corrected before generation. PASS_WITH_LIMITATIONS.
Research boundary and full actual prompt: ../research/species/216-otus-thilohoffmanni-v4.md . Applied in this image only, not a universal biological validation.


## 20261127T1429Z 217-otus-longicornis-v4
Actual complete final image viewed: juvenile repeated bold pale U/crescent rims substantially removed, grey soft down field and irregular brown transverse chest bands visible, head/back darker. Adult colour/size/eyes/bills/long tufts, three-role labels/footer and branch contact retained. Juvenile closed eyes, small compact wing/no long adult remiges/hidden tail and both grips retain stage-conservative supported resting pose. Fine head loops/individual band geometry still artistic, no measured stage chronology. PASS_WITH_LIMITATIONS/scientific false; texture reconstruction effective locally, not retroactive validation of unresolved #130/#134. Next check compare crop before applying elsewhere.
Research boundary and full actual prompt: ../research/species/217-otus-longicornis-v4.md . Applied in this image only, not a universal biological validation.


## 20261127T1429Z 219-otus-podarginus-v4
Actual final complete plate viewed: juvenile pale repeated loops substantially reduced; loose fine reddishbrown filaments, darker crown and subdued transverse brown colour stripes now read as soft plumage. Older compact formed folded wing retained, not replaced with hatchling appendage; existing headtilt/iris/provisional bill, both supported feet stable. Adults/creamy bare lower tarsi/blackishclaws, rainforest and all labels remain. Fine filament scale/stage and wing sequence still unverified. PASS_WITH_LIMITATIONS/sciencefalse. Problem model outlines every feather; actual material-specific rebuild reduced loops here, cannot declare success on #130/#134 or all oldgroups.
Research boundary and full actual prompt: ../research/species/219-otus-podarginus-v4.md . Applied in this image only, not a universal biological validation.


## 20261127T1429Z 218-otus-nigrorum-v4
Actual final complete image viewed. Young flank/compact wing sharp bright scales greatly reduced, feather edges diffuse; buffwhite ventrum retains dusky transverse pigment bands. Young rufousbuff crown/fine bars and closed eyes persist. Wing separation is now less distinct under soft feathers, not pixel-identical; no extended remiges or new flight claim. Adults' individual patterns/iris/pinklids/sex bellycontrast/tarsus and all three paired grips/text retained. Material correction effective locally but precise immature feather edge, chronology, iris/bill remain uncalibrated. PASS_WITH_LIMITATIONS/sciencefalse. Avoid describing mere lowered wing contrast as proof of delayed wing development.
Research boundary and full actual prompt: ../research/species/218-otus-nigrorum-v4.md . Applied in this image only, not a universal biological validation.


## 20261127T1429Z 215-otus-angelinae-v4
Both actual initial and second full originals viewed. Initial body wire loops lower but crown retained connected wirelike crossgrid; second targeted crown edit broke some raised filaments and loosened top contour, yet connected artificial ridges remain. Crown material target NOT fully achieved; NEEDS_REVISION/scientificfalse, not claimed solved. Body material improvement and existing faint transverse pigment/broadbackbands retained, oldercompactwing/pairedgrips/eyeunverifiedlabel remain; adults and text qualitativelystable with slight rerender drift. No age/iris/flight facts added. Record initial and edit prompt/waits, preserve both assets. Repeated prompt-only local edits are not proven to solve crown lattice; next round should use actual juvenile reference/full-region reconstruction, while unresolved #130/#134 also remain unpassed.
Research boundary and full actual prompt: ../research/species/215-otus-angelinae-v4.md . Applied in this image only, not a universal biological validation.


## 20261127T1429Z 220-tyto-rosenbergii-v4
Actual final complete output viewed. Right chick white/cream down noticeably finer, less long coiled-loop texture, greyfacialarea/incompletedisc/provisional bill remain; short downveiled wings/no mature flightblades/tail, both feet on flatwoodfloor supported. Adults' spotting/eyes/creamy bills/feathered tarsi and bare toes stable; sizeunknown label retained, not claiming equal height. Clementsplaque now reads Tyto javanica rosenbergii doublei, corrected against actual Cornell list. All labels/footer intact. Local material+orthography change effective; sourcephoto pixels unavailable fresh, exact downmicrostructure/age/iris/bill/flight stillunverified. PWL/sciencefalse, no assertion originalphoto independently rechecked. Historical primary photograph used by preserved earlier actualrecord, not a freshview substitute.
Research boundary and full actual prompt: ../research/species/220-tyto-rosenbergii-v4.md . Applied in this image only, not a universal biological validation.


## 20261127T1429Z cross-check and failure boundary
217/219/218/220 actual output soften overly repeated feather-edge patterns while retaining evidenced colour bands. 215 second crown edit still artificial lattice: NOT validated; avoid claiming universal prompt success.130v12/134v11 prior records reviewed only, no fresh image inspection or correction credited.216 original colour wording conflict explicitly read before generation;220 publisher screenshot text placeholder is not actual photo viewing. Full fact/prompt/review links in batches/20261127T1429Z-six-cycle-review.md .


## 20261127T1529Z 215-otus-angelinae-v5
Initial and follow-up full originals actually viewed. New specific observed fledgling stage: whitishbrow/russetface, paler largely plain cream lowerabdomen/sparse rufous chest bands, no visible longtufts, formed compact folded wing/short concealedtail and two supportedfeet. Second material edit removes prominent crown coil lattice into fine short wisps; pale belly filament loops reduced. Fine strand scale still artistic/coarsemonochrome reference cannot validate it. Both adults/labels and environment retained qualitatively with small rerender drift, not pixelidentity. PWL/scientificfalse; improved material locally and source-specific stagechange is explicit, not alljuvenile claim. General book darkjuvenile description retained in record; exact stage variation/age/iris/flight remains unresolved. Firstflight age estimated from other species in Becking not adopted.
Research/fullactualprompt: ../research/species/215-otus-angelinae-v5.md . Applied in this image only, not universal biological validation.


## 20261127T1529Z 130-megascops-koepckeae-v13
Bothactual full initial and followup viewed. Wholejuvenile reconstruction straightened head and changed bodyorientation/support, retains primarywhitebrows/yelloweye/blackdisc/bluegreybill and moreevidentcompactformedwing, adults/tarsi/feet/text remain. Initial retained finecrossbars but strongbrightUloops persist and smallwing paleoutlinedscale rows. Followup lowerededgecontrast but weakened primarybarpattern and stilllooped. Select initialv13 clearerbarphenotype, rejectededit preserved separately. NEEDS_REVISION/scientificfalse; do not assert newmethod validated. Exactage/flight/feathermicrogeometry unknown, no prey/nest inferred. Further work requires material strategy distinct from repeatedconditionalnegativeprompts; 215successfullocalmaterialchange not universal.
Research/fullactualprompt: ../research/species/130-megascops-koepckeae-v13.md . Applied in this image only, not universal biological validation.


## 20261127T1529Z 134-megascops-sanctaecatarinae-v12
Actual complete newtrio original viewed. Wholetrio fromadult-onlystyle+realjuvenile reference yields substantially finer granular shortfeather young surface, no continuous raisedwirelattice or adulttufts; darkeye/featheryorbit/smallpalebrows/greenhornopenbill/faintbrowncrossbands realized. Young whitefeatherface distribution remains stylized and moreconspicuous than photo, microgeometry notcalibrated. Juvenile wings/feet/tail concealed behindlip, body support plausible; cavity is design, notphoto-specificnest. Fouradultfeet stronggrips, toebasesfeathered/lightgrey-browntoes/darkclaws, individualyellowvsbrowneyes explicitnotsexmarker, no fixedsexheight assertion. Adultbushyshorttips improved relativev11 needlepoints; adultpattern coarsegenreference lacksregion-specificcalibration. PWL/sciencefalse; newwholeplate+adult-onlystyle strategy visually effective once, notuniversalvalidatedrule; oldoriginals retained.
Research/fullactualprompt: ../research/species/134-megascops-sanctaecatarinae-v12.md . Applied in this image only, not universal biological validation.


## 20261127T1529Z 221-ninox-meeki-v4
Actual final full image viewed: juvenile crown/brownupperbreast now finer short edged feathers, raised curledloops reduced, white throat and heavycreamwhite wingcovertbars preserved. Narrow rusty lowerstreaks, compactformedwing/hidden tail/sleepingneck and bothfootgrips stable. Adults and originalsexdisplay/eyes/bills/crownpatterns unchanged qualitatively, allrolelabels/footer visible. Localmaterial improvement PWL/sciencefalse; noprimaryfinefeathergeometry, age/iris/flight/nest stillunknown; not a developmental finding. Sourceprimary1914 accessfailure retained, noadultcrowncorrection inferred.
Research/fullactualprompt: ../research/species/221-ninox-meeki-v4.md . Applied in this image only, not universal biological validation.


## 20261127T1529Z 222-ninox-sumbaensis-v3
Actual final fulloriginal viewed. Youngbrownrufous crown and body repeatedbright curls reduced, softer finewisps; plain reddishunmarkedventrum preserved, noVbars/whitepatches. Supported headwinding-inspired tiltedhead/insectwatching eyeline remains, not depictionofhunting; compactformedwing/hidden tail/pairedtoegrips intact. Adultbarredcaps/finechevrons/whitebrows/eyes/near-equaldisplay and originaltitle/roles/footer stable. Somefinecurved strands persist, texture stillartistic/unmeasured; localPWL/scientificfalse, exactage/billiris/toe/growth/flight/nestunknown. Must not transfer rudolfi size statements tosumbaensis.
Research/fullactualprompt: ../research/species/222-ninox-sumbaensis-v3.md . Applied in this image only, not universal biological validation.


## 20261127T1529Z 223-strix-butleri-v4
Actual complete output viewed. Bothadult upperdisc aboveeyes now greybrown with softtransition to palegrey lowerface, centraldarkcrownstripe/pairedwhiteclusters preserved; nofullblackmask/tufts. Orange-yelloweyes/green-greybills/thinventralshafts/whitefeatheredtoes/horn-greyclaws/sixrockcontacts intact. Juvenile olderformedwing/graycrownpatches and alltext/sourcefooter preserved, no age/flightassertion. Adultfacialtone localPWL/scientificfalse; exactdiscfield/photometriccolour/sexratio unvalidated. Young finecurlrender remains historicaldisplay, no new juvenilematerial/sciencepass transferred; futurephoto-specificrecheck needed before any new texture claim. Existing2013broadbutleri book excludedfromcurrentyoungtaxonomy.
Research/fullactualprompt: ../research/species/223-strix-butleri-v4.md . Applied in this image only, not universal biological validation.


## 20261127T1529Z cross-image evidence/strategy limits
Actual primary215 fieldstage differs from generalizedguideyoung; explicitstagechoice/citation resolved designscope but cause of difference notproven. Materialfollowup improved215/221/222 locally; notuniversal.134 wholetrio from adult-onlystyle+realjuvenile reference removes previousmesh largely, oneinstance only.130 newbodypose plus followup stillfailedUoutline, and secondedit weakened actualbarfact: keepinitialnewv13/NEEDS_REVISION and bothattempts.223adultfacialdisc only; youngcolour/material notnewlycalibrated. These are applied+visuallychecked findings, no scientificpass. Each fullprompt/review linked in batches/20261127T1529Z-six-cycle-review.md .


## 20261127T1629Z 130-megascops-koepckeae-v14
Actual initial and edited full plates viewed against primary Fig1c. Problem—evidence—change—recheck: initial juvenile too warm brown and pronounced pale U/scallop rims; edit cooled chest to smoky grey, reduced rim contrast and retained yellow eyes/white brows/black ruff, supported perching, real formed wing. Recheck: repeated curved pale feather margins still visible, bars less distinct than field image; unresolved material issue NEEDS_REVISION. New whole-trio conditioning improved upright stance relative v13 but did not eliminate looped texture; do not claim method validated. Adults near-equal display, broad shaft streaks/short tufts/bare toes rendered; adult warm light strong, not a calibrated subspecies colour claim. No nest invented/no prey/no flight action. Sex-size data, juvenile precise age/subspecies and match between reference adults and Ecuador young remain unknown. Scientific verification false; old originals/user decisions unchanged. Next material revision should test simplified continuous grey down with separate narrow bars, not repeatedly re-edit same texture at this invocation.
Fullresearch/prompt: ../research/species/130-megascops-koepckeae-v14.md . Applied/visuallychecked here only, not universal biological validation.


## 20261127T1629Z 108-otus-rutilus-v8
Actual full first edit and whole-trio reconstruction viewed against FrankVassen2013 photo. Direct old-plate edit failed (archived initial). New adult-only+own-photo generation visibly replaces long coil network with shorter dense brown granular down, source-like side head angle/darkmask/yellowbrown eye/pinklowerlid/darkbill/concealedwingtail and supported twofeet. Fine curl granules remain stylized; no exact feather geometry or age calibration. Whole-trio adults rechecked: yellowirises/graybrownbill/smalltufts/herringbone shaft marks/white scapular stripe/graybrown toes-darkclaws/featheredtarsi; near-equaldisplay rather than ratio. Threebirds/sixfeet, branch support, humidforest and ageunknown/flightunverified/sciencepending labels correct. Source-like juvenile smaller than oldplate is design choice not measured age scaling. PASS_WITH_LIMITATIONS for long-lock reduction, sciencefalse, exactyoungage/sex/flightunknown. Strategy effective in this one case, #130 earlier failure retained and prevents universal-rule claim.
Fullresearch/prompt: ../research/species/108-otus-rutilus-v8.md . Applied/visuallychecked here only, not universal biological validation.


## 20261127T1629Z 120-megascops-ingens-v8
Actual v7, first edit, final second edit full originals viewed. Initial retained long pale curls; final material edit substantially lowered individual strand contrast and changed belly/throat to continuous soft beige masses with fine pale residual down. Subtle fine fiber traces remain; PASS_WITH_LIMITATIONS for visible longcoil reduction only, not literal feather density/map. Real developed folded barred remiges intact, no wingbud regression. Browniris/darkface/graybill/smallpaleeggtooth/openbill supportedpose retained; movement interpretation billclap not flight. Adults honeybrown iris/subduedpinkbrownlid/oliveyellowbill/palehornclaw/yellowgraytoe/near-equaldisplay retained; exactly3birds/sixfeet/natural deadstump. Title v8/new variation preserved. Primary author fulltext actually read; originalfigureattachment403/RGimage404, no photographpixel claim. Body110cm vs abstract2.5m and estimated age20–30/discussion25–30 recorded as conflict, notresolvedbyrender. Scientificfalse. Lesson lowcontrasttonalfields effective inthisonecase afterfirststrandeditfailed, formedwings separatelyprotected; no universal all-downrule.
Fullresearch/prompt: ../research/species/120-megascops-ingens-v8.md . Applied/visuallychecked here only, not universal biological validation.


## 20261127T1629Z 119-megascops-centralis-v9
Actual full input/output viewed: adult pale white V-brows now subdued brownish and integrated with crown; facialdisc edges softly blended, black orbitalring/yellowiris/greenyellowbill retained. Direction matches directguide hardlyvisiblebrows, exact shade is designjudgement. Adultpattern/shorttufts/whitewingpatches/pinklowertarsi-vs-paleyellowtoes/hornclaws and near-equaldisplay retained. Juvenile graybuffcrossbars/formedwing/hidden-tail/ageunknown/yelloweyes/twopinkfeetonsill retained; no newyoungmaterialclaim. Exactly3birds/sixsupportcontacts/lowlandrainforest/cavity/text with119v9sciencepending retained. No extraedit needed for selectedadultbrowtarget. PASS_WITH_LIMITATIONS, scientificfalse; exact juvenile age/flight/parasite growth unknown. FreshAOSmappingbodyread, DOI/publisherbodyfailed; historicalpaper evidence not labelledfresh. Lesson: separately specify orbital skin ring and feathered outerdisc edge, successfully applied visibly here, not generalblackrimremoval acrossowls.
Fullresearch/prompt: ../research/species/119-megascops-centralis-v9.md . Applied/visuallychecked here only, not universal biological validation.


## 20261127T1629Z 123-otus-gurneyi-v8
Actual originalshankar2013pixels/cropadultstyle/v7/newfulltrio viewed. Newjuvenile markedly shorter dense granular graybrown feather/down replacesoldlongcurlmesh; source-like darkcrossmottling/softuprighttufts/darkiris-pinkpurplelids/darkbill/narrowformedsidewings/concealedtail retained. Some finefuzz atlowerbelly remains asphoto, not novelhatchage. Wholeplateadultsaudited: rufousunmarkedfaces/brownirises/graywhitebills/longspottedtufts/darkshaftstreaks/palescapularspots/featheredtarsi/graybrowntoes/palehornclawsdarktips recentfixretained. Maleupperperchbody tallerdisplay, no adultsexheightratio validated, femalefullerbody notinventedsexmark. All3birds/sixcontacts/grippingbranch/Philippinegenericforest/titlev8/ageunknown/flightunverified/sciencepending correct. PASS_WITH_LIMITATIONS for materialimprovement and preserveddiagnostics, no whole-sciencepass. Exactage/sex/morphstage/flight and wildnestunknown; captivephotocontext notwildbiology. No furthereditrequired selectedtarget. Strategyadult-only+same-speciesphoto/newwholetrio successfulvisuallyhere+#108, not #130universalrule. Access initial403 correctedthroughFlickrogimage, fullbodyphoto actuallyviewed beforegeneration.
Fullresearch/prompt: ../research/species/123-otus-gurneyi-v8.md . Applied/visuallychecked here only, not universal biological validation.


## 20261127T1730Z 138-otus-mentawi-v8
Actual input and full v8 output viewed: juvenile underparts now noticeably paler cooler graybrown with finer thin dark longitudinal streaks, compared v7 broad warm shaft marks. Young darker reddishbrown face/brown iris/palegrayhornbilltoes/formedfoldedwing beyond shortdarktail/faintnarrowflightbars retained. No all-downregression/noflightclaim. Adultocelli/chestnutground/browniris/yellowhornbill/shorttufts/featheredtarsi/fleshtoes/darkhornclaws/near-equaldisplay maintained. Exactly3birds/sixfootgrips/branchsupport/forest/ageunknown andv8sciencependinglabels. No furthereditneeded for selectedcolour/streaktarget. PASS_WITH_LIMITATIONS qualitative primarytext match only; feathergeometry/stageexactage/sexsize/flight unknown. Priorbookpages reused historically; notfreshavailable. Problem–evidence–change–recheck: v7heavywarmstreaks versus2018p31–32 thin/pale→narrow juvenile-onlyedit→visiblefinegraystreak improvement. No newnest/growthclaim, no blanketjuvenilerule. Recovery: oldleaseexpired, reusedpersistentRESEARCH_READY notnewcycle; oldscratchunavailable/currentv7downloaded. Sciencefalse.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1730Z 130-megascops-koepckeae-v15
Actualphoto/isolatedstudy/integratedfullplate viewed. Study had diffusegraydown/faintbars; integration reintroduced prominentlyoutlinedpaleU/scallopedmargins onyoungthroat/breast and morestructuredlongfoldedwing. Materialgoal NOT achieved, NEEDS_REVISION/sciencefalse. Face yellowiris/whitebrows/blackdiscedges/bluegraybill supported; bodychangedfrontstance stilltwofeetsecureperch, no age/flight proof. Wingboundaryneedscomparison tofieldphoto nextrevision; do notcallscientificallycalibrated. Adults near-equaldisplay/shorttufts/shaftstreaks/featheredtarsi/baregraybrowntoes and3birds/sixsupportfeet/titlev15/pendingfooter retained. Methodphoto-onlystudy→integration visuallyfailed onthisplate, despite successelsewhere; do notextendpipelineclaim. Preservestudy/fullprompt/failedintegration/oldv14. Nextpriority: avoidoldyoungconditioningentirely or simplifywholejuveniletonalvolume; don'trepeatsameintegration. Sourceactualoriginalread p104/Fig1c, Mikkolahistoricalonly. No newpublication/sexsize/earlystageclaim.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1730Z 79-otus-lettia-v9
Actualv8/institutionalphoto/v9fullviewed: juvenile breastbelly finegraybuff surface morecontinuous and lesslarge paleoutlinedflakes thanv8; faint narrow diffusebars retained. Some smallcurvedmargins remain, exactfeathergeometry notvalidated; PASS_WITH_LIMITATIONS for reducedoutlinecontrast only. Headsmalltufts/darkbrowniris/warmrim/palehornbill/compactformedwing/hidden-tail/twofeetbranch kept; sourcefeetpartlyhidden so contactgeometry designednotinferred. Bothadultfeaturepalette/near-equaldisplay/3birds6grips/forestcavity/titleandunknownage-flight-sexratiofooter retained, notliteralnestreconstruction. No additionaleditneededselectedtarget; scientificfalse. Photoactualpixelread andregionalaccountbodyfresh, bookhistorical only. Lesson reduceoutlinecontrastindowninterior withshortfinebarbends andseparatepigmentbars fromedgegeometry, visiblyeffectivehereonly; #130failedintegrationnotuniversalrule.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1730Z 86-otus-elegans-v10
Actualinput/sourcePhoto1head/outputfullviewed. Unsupportedfullydepictedjuvenilewingstretch andbodyreplacedbyone nestyounghead/upperchestatnaturalcavitylip, wings/tail/feetoccludedinside; nofloatingshowntoes ornewremexsequence. PWL for reducingunsupportedanatomy, NOT verificationofhiddenfeet/bodystage/exactage. Headsoftgrey-buffdown/roundface/greyhornbill/yellowisheyes qualitativesourcephoto only; exactiris/tuftlengthunverified. Twoadults sameyellowiris/darkbill/graybaretoes/darkclaws/finebellycrossmarks/near-equaldisplay preserved. Threebirds exactly, source-speciesinterpositus explicittitle/v10/correctNESTYOUNGageunknown/footer. Casuarinacavityandshelterbelt-cane supported regionalrecord, openinggeometry/sill artisticnotliteralnestreconstruction; noegg/prey/liningadded. Noextraeditneededselectedsupport/wing-evidenceboundarytarget. Oldv9kept; bookhistorical-only. Lesson useobservablebodyregioninstead ofinventedcompletewing/footphase whenprimaryphotoonlyshowshead, appliedandviewedhere, notalljuvenilesshouldbehidden. Sciencefalse.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1730Z 85-otus-semitorques-v11
Actualfullinput/sourceFig3/outputviewed. Young visibleamberirisring substantiallydarkenedundernaturalbrowshadow; tinyreflectiveeyeopen/stillthere, notblackirisphenotypeclaim/closedeye. PASS_WITH_LIMITATIONS for reducedunverifiedcolourspecificity. Lowcrouch/down/tufts/shortincompletewing/concealedtail/bilateralfeetbellysupport retained. Adults orangeirises/grayhornbills/grey-brownpattern/featheredtarsi andtoebacks/hornclaws/near-equaldisplay retained;3birds/sixcontacts/Cryptomeria/titlev11/rolelabels/age-iris-firstflight-sexratioUNVERIFIED footer. No wingredrawbecauseexistingwingcompatiblequalitativeFig3, no unnecessarychange. Exacthatchage/sex/firstflight/sourceirisunknown, nestnotfound. Evidenceoriginalsaysirisundiscernible→shadeeyesratherthanassigncolour→actualviewvisibilityreduced, notbiologicalcorrectiontonewknowncolour. Scientificfalse and fulloriginalpaperreadthiscycle, bookhistoricalnotfresh.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1730Z 95-pulsatrix-melanota-v9
Actualv8/initialmaterialedit/textcorrectedfulloutput viewed. Longhangingcinnamonlocks visuallyshortened/lowercontrast and bodymorecontinuoussoftdown; finerstrandtracesstillstylized/unmeasured. PWL localmaterialtarget only, notwholefeatherchronologycalibration. Initialwrongliteralv9by95 preserved; texteditremovedit and addedcorrecttopv9, rolelabels/footer/plainwhite typography retained. Youngcinnamonbody/creamwhitecrown/blackface/darkbrowniris/yellowbill/smalldevelopingwing/concealedtail/lowforktwofeetbellysupport retained. Adultdarkiris/paleyellowbill/greycere/whitespectacles/brownchestband/rustybellybars/featheredtarsi/baregraybrowntoes/hornclawsblacktips/near-equaldisplay/3birds6grips maintained. No newnestreconstruction; originalpaperphase distinctearlywhiteperiocularchickvsolderblackface, noexactday/flight/sexratioproof. Actualprimaryfullbodyread, freshphotoaccessnotclaimed andbookunavailablehere historicalonly. Lesson exactlabelplacementavoidliteralinstructiontext, actualedit+recheckcorrectedhere; strongestremainingmaterialproblem130stayspriority. Sciencefalse.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1826Z 130-megascops-koepckeae-v16
Actualv15/photo/newfirst/finalfullplatesviewed. Photo-only biologicalconditioning (nooldgeneratedyoung/adultstyleimage) substantiallyreduceslargebrightUoutlines comparedv15, graywhitebars nowfiner/darker/dense andnearersource. Finecurvedbarbmarginsstillremain; PWL forreducedcontrast/scale only, notperfectfeathergeometry/scientificapproval. Firstfreshyoungwingbrightadult-likewhitecovertrow identified; actualwing-onlyeditmutedrowtograybrown/faintbars whilekeepingformedcompactwing, noall-downregression. Adultsfullrebuildaudited: shorttufts/darkfleckedcrown/blackruff/yellowiris/bluegreenbill/broadbranchedshaftmarks/paleochrebreast/brokenwhitescapularline/featheredlightyellow-brownspeckledtarsi/baregraybrowntoes-darkclaws; near-equalbodydisplay notvalidatedsexheightrelation. Threebirds/sixsecuregrips/Andeanshrub/titlev16/age-sex-flightunknownfooter. AdultsregionalcolourandEcuadoryoungnotsubspeciesmatchedfamily, nooccupiednest/prey. Sourcebookactuallyrecovered/rereadp222thisrun; cachedprimaryfullbody/Fig1cactuallyreopened. Methodvisuallyimprovedhereafterv15failedintegration, notuniversalvalidation. Wingcolourcorrectionappliedandverified, oldversionsandfailedinitialretained. Scientificfalse.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1826Z 206-glaucidium-castanopterum-v5
Actual full generated PNG viewed after generation. Adult brown/ochre barred upperchests and muted lateralchestnut feathers now distinct from mostlywhite centralbelly; overlongbrightorangestreaks reduced bothadults. Notexactphotocolortransfer; someillustrative feathergeometry remains. Yellowadultiris,green-yellowbills/olivecere,white scapularmarks, near-equaladultsizes(no sexdata),seven visible male tailbars,featheredtarsi/sparse toe bristles/darkclaws/branchcontacts rechecked. Rightyoung retains dulladultlike fullyfeathered age-unknown stage rather than invented neonate; youngiris/bill/flightunknown label retained; no nest reconstructed, denseJavaBali forestplausible. PASS_WITH_LIMITATIONS, scientifically_verified=false. Problem-evidence-change-review: v4 allfrontorange longitudinalpattern obscured lateralchestfield; Mikkola407actualtext/photocaption plus independently viewed Veronesi2016photo support regionalpatterndifference; targeted adultchestedit applied and checked. Young unresolved not upgraded; rule use feather-tract region rather than uniform wholefront streak substitution. New1 photo/reuse2 IDs; no userconfirmation.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1826Z 170-glaucidium-sanchezi-v8
Initial and corrected fullPNGs actuallyviewed. Rightyoung crown nowgrey-brown withoutdiscrete pale adultlike crownspots, feather shaft/highlights retainednotcountedspots; smallfacebrowflecks outsidecrown retained. Firstoutputwrongversionv7 fixedsecondimagegen nowv8; bothprompts/initialsaved. Adults olivebrownmale/rufousfemale spottedcrowns, nearequalsize(youthsizeillustrative), adultyellowiris/hornyellowbill/graycere,bristledyellowgraytoes/hornclawsdarktips rechecked; rightyounggreycere/closedformedwing/shortpalecinnamontail and supportedfeet retained. Densehumidforestplausible, nooccupiednest. Mesoptile sourcebook-only; exactage/iris/flight unknown, scientifically_verifiedfalse. PASS_WITH_LIMITATIONS. Lesson: juvenilecrown mask separate fromface and adultspotting; prompts do not guaranteeversiontext, actualsecondreviewrequired. External PDF download502 logged; actualwebpaperbodyread supportsenvironmentonly. New0/reuse2stableIDs.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1826Z 171-glaucidium-palmarum-v8
Actualfullv8viewed. Greyjuveniletop/backcap now unspotted; fewpale foreheadflecks remain bounded abovebrow, contrastingbrownupperparts. Adultwhitecrowndots/yellowiris/yellowhornbillcere/cinnamonstreaks/visible3–4tailbars/bristledyellowtoes/hornclawsdarktips retained; adultstandingheights nearequal no5gtoheightclaim. Youngcompactformedfoldedwings/shorttail/eachfoot supported, noairbornepose/nest added. Rightyoungiris/bill/age/flight unknown, existingpendingfooterretained; sciencefalse. PASS_WITH_LIMITATIONS. Rulefoundandapplied: palmarum foreheaddescription permitsfewflecks whiletop/backunspotted, distinctfromsanchezi noforeheadspotrule; actualeditcheckedhereonly. Primaryfulltext403/oldSORAredirectlogged, notcountedasverifiednewsource. New0/reuse2actualIDs.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1826Z 195-otus-brookii-v7
Actualfulloutput plus enlargedcenterbirdcrop viewed. RepeatedbrightU loops reduced to finer tapering wisps; darkfinefreckles and shortstreaksnow read on warmwhitishrufousunderbody, finebrowncrossbarredupperparts retained. Residual longpaleshaftlikefineedges stylized, notmicroscopicplumagevalidation. Bothadults' longwhiteinnertufts/darkcrown/rufousface/orangeyelloweyes/palebills/darkclaws/featheredtarsi/near-equalbodydirection and allbranchcontacts preserved. Youngshortformedfoldedwing unchangednoadultwhitecovertstripe, shorttail/naturalgrips; noage/iris/flightupgrade. Emptycavitynotdocumentedoccupiednest. PASS_WITH_LIMITATIONS/sciencefalse. Lesson130 texturehypothesis applied195 and reducedcoarseUmesh visually, twoexamples notuniversal; biologicalexactbarbmap remainsunverified. Targetedexternaldiscovery repeatedexcludedJavalead, actualmetadata recheckedwithoutadoptingyoungtraits; primaryGooddie printed74 actualbodyread supportsadultnest/environmentonly. New0/reuse2IDs.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1826Z 201-otus-mantananensis-v11
Actualfulloutput and adultbreast/bellycrop viewed. Bothadultslongthickteardropstreaks replaced by finerblackpeppering/broken crosslines, darkerupperbreast retains thinshaftstreaks and palerbellycontrast. Crosslinearrangement remains somewhatregularized/illustrative; notscientificplatepass. Crown/tufts/greyhornbill/yellowiris/darkruff/white scapulars/wingtailbars/near-equalsize/featheredtarsinarrowbarezone/lightgraybrowntoes/darkhornclaws and allfootcontacts preserved. Centralyoungunchanged: buffrestingclosedeyes/formedfoldedwings supported, mixedpopulationadultnominate/youngromblonis plaque and exactunknownfooter retained. Nojuveniletraitsfromadultphototransfer/noinventednest. PASS_WITH_LIMITATIONS, sciencefalse. Evidence book199–200actualpairphoto/text plus independent2023adultphoto actualpixels; latter sex/subspeciesunknown, localitynotautonominateproof. New1/reuse1ID. Lesson feathertract/morph/populationboundariesexplicit; improveadultpepperingonly, youngcurlsnotdeclaredverified. 174 investigatedthenDEFERRED noimage/noextra cyclecredit, no fabricatedtoefeatherdefect.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1931Z 134-megascops-sanctaecatarinae-v13
Fullv12/refphoto/finalv13 actualviewed. Youngbroadwhiteface reduced; brows mutedgray, narrowpaleorbitalfeatherededge arounddarkeye and graybrowncheeksnowcloserprimaryphoto. Finewhitefeatherstips onneckremainillustrative, no microscopiccalibrationclaim. Greenhornopenbill/compacttuftlesshead/faintcrossbars/cavitybody support/concealedwingsfeet maintained. Adultbushyshorttiptufts/coarsebranchedstreaks/whitescapularspots/yellowvsbrowneyes declaredindividualvariation/greenishgraybills/tarsalfeatherstotoebase/lightgraybrowntoes/darkclaws/4securegrips/nearequalscale preserved. ForestAraucaria/cavitydesign notexactnest. PASS_WITH_LIMITATIONS/sciencefalse. Problem overbroadyoungpalemask→actualWA1527488rightyoung narrowfeatherorbit→limitedfacepaletteedit→fullrechecksuccessfulhere. Don'tmerge paleorbit/bareeyelid oryoung/sexattributes; no exactage/flight/nestdetailinvention. New0/reuse3IDs. FreshWikiAvespage403butoriginalphotoaccessible; uploadedguideactual239read.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1931Z 108-otus-rutilus-v9
Actualv8/sourcephoto/newwholetrio/editedfinal allviewed. Initialwholetrio retainedlongtangledcurls despite excludingoldgeneratedyoung. Secondedit reduces strandlength/contrast BUTintroducesexcessivelybroadregular darkhorizontalbellybands compared source'sfine diffusemottle; remainingthinclosedcurl outlines also visible. NEEDS_REVISION, no successfulmaterialorpatterncalibrationclaim. Existingyoungdarkmask/yellowbrowniris/pinklowerlid/darkbill/tuftlesscrown/compactconcealedwinghidden tail/2supportedfeet retained. Adultsnewwholetrio audited ownbrownmorphherringbones/whiteblackedgedscapularline/yelloweyes/graybrownbills/featheredtarsi/graybrowntoes/blackbrownclaws/shorttufts/nearequaldisplay, sixgrips/humidAndasibe forest/nooccupiednest. Unknownage/sex/flightremain. Problem longloops→adult-onlystyle+realphoto/newtriofailed→secondedit shortenedfibers butpatternregressed→recordunresolved notsciencepass. Lesson materialedit can strengthen unsupportedbandcontrast; subsequentprompts must lock lowcontrast/mottledsourcebands; notyetvalidated. New0/reuse2, originalfirstattemptandallpromptsretained.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1931Z 112-asio-abyssinicus-v10
Actualv9/bookpageincludingNoakesphoto/2018Lannelucphoto/outputv10 fullviewed. Adulttoe feathering nowextendsalongtoe tops toclawbases ratherthanlongbarescalysegments, darkhornclawsexposedandallgripsretained. Finefeatherdensitystylized notfieldmeasured. Prominentwhiteadultscapularbuttons muted to irregularbuffflecks; flightbarsremain. Bookwithoutdistinctwhite vsOwlPagesindistinctwhiterow resolvedlowcontrastnotabsence; sourcephotoangle/shadecannotexactcolorcalibrate. Orangeyellowiris/blackbill/longtufts/bodycheckering/barredlongwings/tails/near-equalscale preserved. Centralolderyoungunchangedformedwing/barredtail/2grips/exactageflightunknown. Forestnaturalperch/nooccupiednest. Footerpendingandv10present. PASS_WITH_LIMITATIONS/sciencefalse. Lesson: distinguishscapularpatchcontrastfrombarredflightfeathers, and toeFEATHERSfromclawSHEATH; onlyadultscope appliedverified. No juvenilematerialsuccessclaim thiscycle. New0/reuse3directIDs, additionalMatoncaptionrefreshcontextonly.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1931Z 120-megascops-ingens-v9
Actualv8/book229textphoto/finalv9 fullviewed. Adultbelly coarseblackbranches substantiallythinned, fewer narrowshafts andfinecrossvermiculations read onwarmlighterground; paleedgecrossmarks still stylized notexactphotomapping. Upperbreaststrongermottle/wingtailbars/scapularsmallmarks/shorttufts/honeybrowneyes/subtlepinkrim/oliveyellowbill/featheredtarsi-yellowgraytoes-palehornclaws/nearequalscale/grips preserved. Youngunchanged residualwhitedown/formedbarredremiges/darkface/graybill/eggtooth/supportedfeet; finecurlyyoungmaterialremainsunresolvednotvalidatedthiscycle. Footernowstatesestimatedyoungage/flightunverified/sciencepending, v9correct. PASS_WITH_LIMITATIONS foradultpatternonly/sciencefalse. Lesson: reducecoarseadultshaftwidth withouterasingcontrastrelativecolombianus; no youngmaterialclaimfromadultedit. New2actualreadsourceIDs and2reused; IkiamFig1403 preservedasfailure, nofreshyoungphotopixels.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1931Z 119-megascops-centralis-v10
Actualv9/book242–243text/PiaObergadultphotopage/Jordan2012photopixels/finalv10fullviewed. Bothadultmidlowerfront nowgreyishoffwhitewithfinerirregulardarkvermiculations andsomeunevenshaftmarks; sourcegraybrownmorphdirectionclearer thanoldwarmcoarsestreaks. Warmforestlightstillstylistic/notRGBcalibration; finefeatheredges remainillustrative. Adultweakbrows/plainouterface/blackorbitalring/lemoneyes/greenyellowbill/shorttufts/whitewingcovertpatches/shorttail/pinklowerlegs-paleyellowtoes-hornclaws/nearequalscale/allfeet unchanged. Youngfullformedfoldedwing/graybuffbarreddown/novisibletail/pinkfeet/cavitysillsupport retained, no age/flightupgrade. PASS_WITH_LIMITATIONS adulttractcolorpatternonly/sciencefalse. Lesson applyspeciesmorph-specificgreywhiteground ratherthangenus-wideorangeherringbone, distinguishfinevermiculationsfromheadbrow/eyering; externalAOSoldnamecurrenttaxonomyactualread. New0/reuse3IDs.
Applied and visually checked here only; not universal scientific validation.


## 20261127T1931Z 109-ptilopsis-leucotis-v12
Actualv11/book254textphoto/Helsens2005adultphotopixels/finalv12wholeviewed. Strong clippedorange rimlight/glitterdots removed, barkmatte and featherareas finewispy/subduedgrey-buff, whitishfaceblackruffmorelegible; visuallysubstantialmaterial/readabilityimprovement, notphysicalreflectancescience. Threebirds/ear-tuftshape/faceoutlines/longwingtailpatterns/mainshafts/orangeadultvs yellowyoungirises/hornbills/nearequalscale/sixfeet/perchpositions retained. Fine adultvermiculations nowlowcontrast/unmeasured; exactproximaltoe-featherextent stillnotnewlyvalidated, footernote retained. Youngformedwing/ageunknownstage unchanged, no firstflightchronology. Dryopenwoodlandnotdensewetforest/nooccupiednest. PASS_WITH_LIMITATIONS forlighting/materialONLY, entirebiology sciencefalse. Lesson: lightingandmattefeatherrequest canreduceglossycarvedtilelook for109, independentcase notuniversal featherplumagefix; don'tclaimv12finepattern/agepassed. New1same-speciesadultphotorecord/reuse2; originalphoto notrepublished, titlev12correct.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 108-otus-rutilus-v10
Actual full image viewed against v9 and Vassen field photo. Broad repetitive dark belly rings visibly removed; surface now fine irregular brown shading. Adult IDs/yellow eyes/scapular white-black marks/gray-brown bare toes/dark claws retained, male/female near equal height. Juvenile dark mask/pink lower lid/closed concealed wings/no tufts, both feet grip continuous branch; no nest/mature flight pose. However numerous small looping hairlike filaments persist and exceed photo's short granular feather texture; this defect remains NEEDS_REVISION. The bounded tonal edit worked but did not solve material identity, so no scientific pass or completed-species increment. Header v10 correct. Lesson: target color-pattern separately from fiber geometry, don't claim successful biological calibration when only stripe contrast fixed.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 47-strix-leptogrammica-v9
Actually viewed initial enlarged corrected detail, final wholeplate and enlarged final left adult toe crop. Both adult distal shafts now bluishgrey rather than pink; dull lead-grey curved claws remain bare, feet retain branch contact. Basal feather fringes visible but final wholeplate softens microbarbs; no quantitative phalanx proportion verified. Original diagnosis refined: v8 already had basal barbs, so this is chiefly shaft-colour correction, not first addition of feathering. Two-stage imagegen workflow applied and colour improvement visually confirmed for this plate only. Dark adult eyes/greenhorn bills/bluegrey cere/white throat/rufous pectorals/barred belly retained; young source-stage34-day cavity support remains, not claimed exact reconstruction or measured age. Female display on different perch remains uncalibrated despite guide female larger; no science pass. No novel nest construction assertion. v9 title correct, prior versions/confirmations retained. PWL for bounded colour fix; fine anatomical boundary/sex-size/juvenile exact stage still pending.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 130-megascops-koepckeae-v17
Actually viewed v16 whole/croppedyoung/primaryFig1c/corrected enlarged detail and final fullv17. Large bright U/scallop edges reduced substantially at wholeplate scale, but fine filaments still curl and dark pigment stripes regularized; NOT full biological material repair. Reclassify latest as NEEDS_REVISION rather than imply PWL means material calibrated. Young compact formed dark foldedwing/no white adultshoulderline/whitebrow/darkruff/yelloweyes/bluegraybill/twofirmbranchgrips retained. Adults shorttufts/shaftstreaks/scapularline/graybrowntoes/darkclaws/near-equalscale preserved; exact regionalfamily/subspecies notasserted, no nest/prey/new age. v17correct. Crop→imagegenintegration does carry coarse texture change into wholeplate here, but does not solve fine feathergeometry; method notuniversallyvalidated. This is a documented negative/partial production experiment, not new species nor scientificpass.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 112-asio-abyssinicus-v11
Actual first/finalfullimages compared with v10 and actualMatonfieldphoto. Firstedit increased woolcurls; secondedit reduced obvious heavyfibercontrast but thin closedcurl/loop patterns persist and source has finer irregular diffuse down. NEEDS_REVISION; no verified successfulmaterialrepair or sciencepass. Developed long foldedwing and barredtail belowbranch retained, pale crownpatch/darkmask/orangeiris/blackbill/olderstage kept. Adults fullyfeatheredtoes/darkhornclaws/tufts/barredlongwingtail/mutedscapulars/yelloworangeeyes and sixbranchcontacts unchanged in scope. No newbornregression, no occupiednest or exactage/flightinference. Titlev11/footerunverified retained. Lesson direct wholeplate 'shorter no curls' instruction stillfailsfinegeometry after2calls; stop calling thisvalidatedtexturestrategy. Preserve negativefirstattempt and bothfullprompts. This is reviewed experiment archival only, notnew completedspecies.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 206-glaucidium-castanopterum-v6
Actually viewed v5wholeplate/Veronesirealphoto/newv6wholeplate. Bothadult crowns now fine horizontal slightlywavy ochre/darkbrown lines; tall pointed chevron-shingle units reduced. Lines stillregularillustrative and browedges remain raised; not exactcolor/densitycalibration. White scapularlines/chestnutupperparts+sidechest/whitecentralbelly/finebarredthroat/yellowiris/greenyellowbill/olivecere/olivebristledtoes/darkclaws and visiblemale tailbars retained. Adultnear-equalheight retained since nosexsize data, no genericfemaleenlargement. Threebirds/allfeetstableonbranch, roundno-tuftheads; rightdullfledgling unchanged nojuvenilepatterntransfer/newbornregression. Age/iris/bill/sexsizeunknown notices and scientificpendingfooter/v6clear. PASS_WITH_LIMITATIONS for bounded adultcrown correction only; younggeometry and allbiology stillpending. Lesson distinguish pigmentbars fromraised featheredge geometry; actualappliedvisuallyusefulhere notspecieswide rule.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 201-otus-mantananensis-v12
Actually viewed v11 full/enlargedyoung/actualPhotoArk7282bytepreview and generatedv12full. Thickbright V/U ribbonedges visibly reduced to softer finerdown/brownmottle, but numerous fineclosedcurlthreads persist onhead/body. NEEDS_REVISION for material identity; no full repair or scientificpass claimed. Lowrespreview cannot validate fineplumage geometry, exactbill/iris/flightstage; sourcestillcoarseonly. Sleepingclosedeyes retained as illustrative restingpose, notobservedbehaviour. Bothadults finepepperedbelly/darkerupperbreast/whitescapulars/yelloweyes/greyhornbill/narrowbaretarsalzone/lightgraybrowntoes/darkclaws andnear-equalscale retained. Centralformedfoldedwings andsupportedtwofeet unchanged, allsixcontactscontinueonbranch, no nest. Mixednominateadult/romblonisyoungwarning andpendingfooter/titlev12clear. Lesson grossedgecontrastcanreducewhilefinecurlgeometryremains; do not repeat same prompts calling itvalidatedaviansanddown. Priorv9/v11 andallconfirmationrecords remain. New0/reuse2/no independentsecondyoung evidence.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z 108-otus-rutilus-v11
Actualv10/photo/isolatedstudy/finalv11 viewed. Juvenile-only photo-conditioning followed by integration gives muchfiner lessoutlinedbrownfuzzyvolume thanv10; repeatedlargeclosedcurlunits diminished and no broadregularbellyrings. Finefilaments remain somewhatcurled/longerthanfieldphoto, no exactmicrostructurecalibration. PASS_WITH_LIMITATIONS for reducedcoarseloopscale only, not scientificallyverified. Compactovalyoung/darkmask/pinklowerlid/yellowbrowniris/darkbill/noeartufts/concealedfoldedwings/hiddentail/twofootbranchgrip kept; originalphoto age/sex/flightunknown. Bothadults retain brownmorphherringbone/scapularline/yellowiris/graybrownbills/tarsifeathers/baregraybrowntoes/darkclaws/near-equalscale; sixfootcontacts onsolidbranch, humidAndasibeforest/nooccupiednest. v11/unknownfooter present. Lesson only-sourcejuvenilestudy+integration visually reducescoarseunitartifacts here, finegeometrystillunresolved; not universalvalidatedmethod. Preflight enumeratedALL108versions numerically, v11new. Replaces invalidated47cycle, notextra duplicate credit.
Applied and visually checked here only; not universal scientific validation.


## 20261127T2003Z final versioncollision audit
Actual failure: selected47v8 without enumeratingv9–v13; restoredoldv9exactbaselineandrevokedcredit. Implementedcorrectivecheck: ALLnumericversionsenumeratedfor108replacement; fullbaselineimageblobdiff finaloldchanged0. MustapplyALLversionpreflightbefore EVERY target; do not claim preventativefutureefficacy fromthissinglecheck. Invalid47experiment isnot newmorphologicalcorrection. Do notinterpret materialnegativearchive as sciencepass.


## 20261127T2127Z 130-megascops-koepckeae-v18
Actualv17/photo/initialv18/finalv18wholeplates viewed. Bothfirst andsecondedit retain manyfineclosedcurl/U-shaped threads; secondeditsoftenssomecontrast but no defensible microgeometryrepair, NEEDS_REVISION. Adults slightdetailsoftening occurred; keyshorttufts/yelloweyes/bluegreenbill/broadbranchedshaftstreaks/scapularline/baregraybrowntoes/darkclaws remain. Younggraywhitebars/brownchest/whitebrows/blackfaceedge/compactformedfoldedwing/hidden shorttail/twofeetbranchsupport retained. No newbornregression, nest/prey/newage/subspeciesmatch inferred. v18/footer pendinglegible. Primaryphoto/downpattern supportsstillpending; no sciencepass/newspeciescredit. Repeatedfailurecause model converts downinstruction tocurledhair evenwhennegativeprompt explicitlyforbidsit; shortening/softeningwording notvalidatedsolution. Keep bothattempts andcompleteprompts, nextrepair should require differentvisuallydemonstratedmaterialstrategy ratherthanrelabelling. Comparison limited to morphology visible, exactsexheight/age/flightunknown.
Method applied and checked here only, no universal scientific validation.


## 20261127T2127Z 136-megascops-petersoni-v8
Actualv7/newv8wholeplate viewed. Newscientificpending/firstyearreference/exactage-flight-sexratiounverifiedfooterlegible withinparchment, v8visible; no overlapwithfeet. Threebirds/roles FIRST-YEARpreserved, formedfirstyearwings/tail/palehornclaws/pinktoes/darkeyes/warmbuffbrows/cinnamonbody/nearequaladults/6supportedgrips/cloudforest remainqualitatively. No claimpixelidentity or morphologyimprovement. AnnotationonlyPWL/sciencefalse. Sourceprimaryfirstyearnearlyadultplumage notnataldown; new2022nest/eggfactsindexed but NOT depicted orusedtovalidateyoung. Unknownpreciseage/irisdevelopment/flight/sexratio andfinecolourcontrastremain. Lesson exportedimage mustcarrysciencependingstatus; actuallyapplied/readablehere, notnewscientificvalidation.
Method applied and checked here only, no universal scientific validation.


## 20261127T2127Z 133-megascops-atricapilla-v9
Actualv8/newv9fullviewed. Version9 and twofooterlines legible, no foot/rolelabel overlap. Existingdarkcaps/brownadulteyes/greenbills/finevermiculatedlowerparts+boldshaftmarks/graybrownbarertoestoedarkclaws andyoungyellowiris/formedwings-tail/smalltufts/asymmetricuprightsupportedpose preservedqualitatively. Threebirds/sixfeetbranchcontacts remain; no anatomicalcorrectionorquantitativesexscale claim. NewstatusdisclosureonlyPWL/sciencefalse, age/flight/sexratioandyoungsoftparts stillnotcalibrated. SourceDantas427irisvariation cannotdateyoung orbeasexmarker. Don't reinterpret imagegenpreservation as pixelidentical; no newnest or datamadeup. Rule exportscientificpending mustbevisible, actualreadableherenotnewmorphologicalvalidation.
Method applied and checked here only, no universal scientific validation.


## 20261127T2127Z 129-megascops-hoyi-v7
Actualv6/newv7wholeplateviewed. NewIRIS/BILL/TOECOLOURSUNVERIFIEDlineclear, v7visible; pendingfooter andfledgedageunknown retained. Youngtoes remainwarmyellowasprovisionaldesign, notassumedvalidatedadultlikecolour. Adultyellowgraytoes/darkclaws/paleiris/graygreenbill/tufts/neckruff/shafts/white scapularband/near-equaldisplay andsixbranchgrips/epiphyteforest preservedqualitatively. No morphology/redraworbiologicalcorrectionclaim, labelclarificationPWL/sciencefalse. Exactyoungstage/footcolour/eye-billchronology/flight independentunknown. Primaryoldtypepair historicalnotfresh, SIBcurrentnamingonly; no fabricatednewyoungdata. Lesson previouslynotedprovisionalbareparts shouldbeexplicitimageexportscope; appliedreadablehere, notproofpalette.
Method applied and checked here only, no universal scientific validation.


## 20261127T2127Z 140-otus-rufescens-v9
#140v9 full actual image opened after imagegen display-output truncation. File recovered locally without regenerating; actual tool error: output exceeded available context, generation itself succeeded. New MESOPTILE REFERENCE · IRIS / AGE / FLIGHT UNVERIFIED line and v9 title legible. Three birds and male/mesoptile/female labels, chestnut adultheads/ambereyes/hornwhite bills/sparse-dotochrebreasts/bufftarsi/yellowishtoes, richrufescentyoung with concealedwingtail, sixsupportedgrips retained visually. This is evidence-disclosure only, not a scientifically demonstrated phenotype correction. Youngiris/age/flight and adultsexratio remain unknown. No adjacent thilohoffmanni facts transferred. PASS_WITH_LIMITATIONS; sciencefalse. Learned: museum mesoptile description supports plumage stage but doesnot establish live softparts or mobility; explicit stage-specific uncertainty applied here and visually verified, no claimed universal efficacy.
Method applied and checked here only, no universal scientific validation.


## 20261127T2127Z 137-otus-alfredi-v8
#137v8 actual returned full image inspected and local file reopened. New juvenile IRIS/AGE/FLIGHT UNVERIFIED and ADULT SEX SIZE UNKNOWN line clearly legible; title v8. Adult male/juvenile male ageunknown/adult female retained. Three birds preserve roundedtufts/rufousface/yellowadultiris/pinkrims/orangeyellowbills/whitelowerbelly withoutdarkshaftstreaks, palevermiculation and supportedfeet; allthreeclaws orange-yellow palehorn to tips, no genericdarkcap introduced. Juvenile keeps formed folded remiges/tail and rufousdown, no fictional newborn. No additional anatomy error requiring edit found at wholeplate resolution. Near-equal adults are display choice not measured sexratio; iris ontogeny/exactage/flight unresolved. Disclosure-only revision PASS_WITH_LIMITATIONS/sciencefalse, no newphenotype claim. Lesson applied: a down-retaining museum juvenile is not evidence for natal-only wingless stage; declare behaviour and softpart limits rather than copy adult phenotype. This single visual verification doesnot validate all historical groups.
Method applied and checked here only, no universal scientific validation.


## 20261127T2226Z 130-megascops-koepckeae-v19
Fullv18/initialv19/finalv19 and fieldphoto actually viewed. Initialmattevolume edit retained fine loops. Secondphoto-driven repaint strengthened graywhite pigmentbars but made regular U-shaped scallop units more visible, not demonstrated feathergrain repair. NEEDS_REVISION, no scientificpass. Adults keyshorttufts/yelloweyes/bluegreenbills/branchedstreaks/scapularline/graybrowntoes/darkclaws remain though detail slightly softer. Olderjuvenile yelloweyes/whitebrows/blackdisc-edge/brownchest/compactformedwing/hiddentail/sixfootcontacts retained, no natalregression/prey/flight/nest/age inference. Bothattempts archived. Lesson observed: direct material replacement plus photo reference increased barred-unit contrast and didnot solve loopgeometry; do not call prompts effective. Future actualrepair needs differentstrategy, not more identical softening or annotation.
Scope: observed application only, not universal validation.


## 20261127T2226Z 108-otus-rutilus-v12
Actualv11/v12/sourcephoto viewed. Source very fine straight featherfuzz; v12 slightlysmoothed edge but retains looping/tangled bellytexture. No confident materialrepair; NEEDS_REVISION/sciencefalse, do notcallshorteningeffective. Preservedcompactovalyoung/darkface/pinklowerlid/yellowbrowniris/darkbill/concealedwingtail/noear-tufts/supportedfeet. Adults herringboneshafts/whiteblackscapularline/yelloweyes/graybrownbills/toes/darkclaws andhumidforest display remain, no sexheight inference from18gmass. No sourceexactage/sex/flight/nest. Learned one-pass strand-shortening leftgeometry, source-onlyreference previouslyimprovedcoarseunits but not solvedmicrotexture; do notrepeat identicaledit indefinitely. Exact feathergrain pending, all3birds/roletext/v12/footer readable.
Scope: observed application only, not universal validation.


## 20261127T2226Z 112-asio-abyssinicus-v12
Actualv11/v12fullimages andadulttoesvisuallycompared. Bothadulttoeuppers now densely tawnyfeathered continuously to darkclawbases, no exposedscaleduppersegments; fouradultfeet keep separateclaws/branchgrips notfusedmammalpaws. PASS_WITH_LIMITATIONS foradulttoecover only; exactindividualfeatherdensity notcalibrated. Juvenilefeet unchanged, charcoaldown loopsstillpending inherited; sourceolderformedwing/barredtail/palecrownpatch/orangeiris/blackbill preserved, no inferredage/flight. Adulttufts/yelloworangeeyes/blackbills/goldenbrownplumage/barredflightfeathers/slight graphicsexdifference andsixnaturalcontacts/forest/text preserved. Appliedspeciesstagegate: adultfullyfeatheredtoes rule mustnot paintunknownyoung. This instance shows localvisualeffect, notuniversalvalidation/sciencepass.
Scope: observed application only, not universal validation.


## 20261127T2226Z 206-glaucidium-castanopterum-v7
Actualv6/v7wholeplate/sourcephoto viewed. Rightadult high pale browridge clearly flatter/lessprojecting, leftadultmoremodestreduction; thinpaleorbitaledge retained noterased. Local PASS_WITH_LIMITATIONS only; leftbrowstillangularandcrownregularityremain, noexactphoto/species-widecalibration. No ear tufts/newhorns. Adultyellowiris/olivecere/green-yellowbills/chestnutupperparts/whitescapularstripe/throatbars/whitebelly/olivebristledtoes/darkclaws andnear-equaldisplay retained. Entire dullfledglingunchanged: no adulteye/bill transferred, no alteredformedwingage/flight. Allsixfeet supported, forestbranch/roles/unknownfooter/v7clear. Lesson distinguish thinpigment/paleeyeedge from projectedsculptedbrow; locallyreducingridgeworkedpartially, notuniversalvalidatedrule. Sciencefalse.
Scope: observed application only, not universal validation.


## 20261127T2226Z 201-otus-mantananensis-v13
Actualv12/v13fullimages/uploadedguide199adultpair andPhotoArkpreview viewed. Bothadultlowerbellies now smoothly lying finefeathergrainwithirregularpeppering; largeoutlinedscallopedrims visiblyreduced. PWLlocalfeatheredge correctiononly, exactfeatherdensity/geometryunknown. Darkerstreakedupperbreast/palerbellycontrast, nominateadult heads/yelloweyes/grayhornbills/scapulars/tarsi/narrowbarezone/graybrowntoes/darkclaws near-equaldisplay retained. Juvenilesleepingclosedeyes/buffdowncurlgeometry/formedwing/twofeetunchanged; its materialremainsawaitingbetterevidence, nofinecalibrationfrom480pxthumbnail. Allsixcontactsforestbranch andmixedpopulation/scopeunverifiedfooter/v13 readable. Lessonpigmentpepperingcanbepreservedwhileremovingillustrativefeatherrimtiling, visuallyeffectiveforadultlowertracthereonly. Not newscienceapproval oryoungfix.
Scope: observed application only, not universal validation.


## 20261127T2226Z 119-megascops-centralis-v11
Actualv10/v11wholeplateandJordanadultphotograph viewed. Adulttopcrowns have slightlyflatterlessliftedfeathergrain, but sidehead/scallopededges persist. PWL onlyfor modestlocaltopcrownflattening, notcompleteexactpatternrepair. Do notforceallheaduniformlydarkfromlowlightphoto. Retainedweakbrows/plainouterdisc/blackorbitalring/lemoneyes/greenyellowbill/shorttufts, priorgraywhitebellyfinevermiculations/whitewingcoverts/yellowbuffprimarybars/shorttail/paletoes/hornclaws andadultnearequaldisplay. Entire olderjuvenile/cavitysillsupport/formedwing/graybarreddown/pinkfeetunchanged, no arbitrarynewbornorflight/ageinference. Allthreebirds/sixnaturalcontacts/forest/cavity/pendingfooter/v11clear. Lessonlocaltopcrowntexturecanchangewithoutredoingearlierbellymorphfix, but sideheadqualitynotvalidatedandfinefeathermappending. Scientificfalse, no newcompletedspecies.
Scope: observed application only, not universal validation.


## 20261127T2326Z 109-ptilopsis-leucotis-v13
Actualv12/v13fullimages andbook254text inspected. Adultdistaltoeuppers nowbarebrownscaledskinbetweengrayproximalplumes andblackclaws, versus fullv12toeplumes. Basalfeathercoverretained; exacthalf/eachdigitprojectionnotbiometricvalidated. PWLlocaladulttoeextent only. Centralyoungfeet unchangeddevelopmentunknown, formedwing/ageunknownyellowiris retained. Adultwhiteblackrimface/orangeiris/hornbill/longtufts/palegraybrownshafts/finevermiculations/near-equaldisplay,dryopenwoodland/sixgrips andallroles/footer/v13 preserved. No nest or flight/newageclaims. Lesson adulttoeextentrequires proximal-versusdistalexplicitzones not genericfurcuff; visiblecorrectionhereonly, not universalvalidation. Sciencefalse.
Scope: observed application only, not universal validation.


## 20261127T2326Z 131-megascops-watsonii-v8
Actualv7/v8fullimage viewed. Centerlongprojectingoutlinewisps visiblyshorter/morecompact; brown-buff head/mantle/belly crossbars andsoftbody-coveredwing remain, no insertedmaturewingrows/newborn/knownage/flight. Finewithinbodycurvedstrandunits stillpresent, exactmicrogeometryunvalidated; PWLforstylisticfringeshorteningONLY, notscientificphenotypecorrection. Sleepclosedeyes/tuckedbill/bellyandtwofootlowforksupport retained. Adults brownirises/mediumtufts/greenwashedhornbill/indistinctscapularspots/shaftvermiculations/baretoes/darkclaws/near-equaldisplay andrainforest/usta/regionaltaxon/unknownfooter/v8 retained. Original2013paper503meansstillno primaryagedyoungrecord; no secondary2day/4weekclaimconvertedtoimage. Lesson outlinegraincanbechangedwithoutpretendingunreaddevelopmentdataresolved; oneinstancepartialdesignresult notgeneralstrategyproof. Allsciencefalse.
Scope: observed application only, not universal validation.


## 20261127T2326Z 120-megascops-ingens-v10
Actualv9/v10fullimages compared, primaryprinted302irisdescription read. Youngiris visibly darkcoffee-brown ratherthangolden/honeyring; blackpupil/glint andeyesopen/darkface/graybill/paleyelloweggtooth/whiteresidualdownoverbeigebody/formedbrownbarredremiges preserved. Adult honeybrowneyes/oliveyellowbills/fineadultunderparts/palehornclaws/yellowgraytoes unchanged, no forcedsexheightratio. Allstumpfootcontacts/olderdefensiveopenbill/forest/estimatedage-flightunverified/v10labels retained. PWLlocalindividual-stageiriscolourcorrectiononly; nofigurepixelverificationthiscycle, exacthatchage/flight/continuouschronology/microplumageunknown. Sourceprimarynowactuallyreadsupersedespriorinaccessible-body limitationforcurrentrun, notnewindependentpublication. Firsttoolreferencereadtransportclosedfailedwithoutoutput; inputls+viewvalid andbuiltinretryproducedoneimage, record2attempts/1success, nofailedoutputcredit. Lesson don'tborrowadult honeyiris onto documentedyoungdarkcoffee; colourfactscopedtoone observedyoung, notallspeciesages. Sciencefalse.
Scope: observed application only, not universal validation.


## 20261127T2326Z 113-ninox-natalis-v9
Actualv8, initialv9 and all3 removal outputs viewed. In-image ageunknown and science/flightpending disclosure readable, no intentionalanatomychanges; yellowiris/bluegraybill/ochrerufousbarredadulttarsi/strawtoesdarkclaws/youngformedwings/support retained. Three localized removaledits substantially reduced initialgoldscribble but faintgoldresidue stillvisible aroundx910y880: NEEDS_REVISION artifact queue, notcleanpass. This complete production/review/archive cycle does NOT resolve thatvisualdefect nor sciencecalibration. No newborn/dayage/flightclaim. Lesson tiny-coordinate requests repeatedly attenuated ratherthan fullyremoved artifact; observedfailure inthisimage, notvalidatedmethod. Preserveinitialandfinal; nextcycleprioritize cleanbackground removal bybroadsceneinstruction or resumeunresolvedafterotherstage. Sourceyoungage/flightunknown remains. imagegen4successfulcalls(initial+3edits), actualwaitsrecorded. Scientificfalse.
Scope: observed application only, not universal validation.


## 20261127T2326Z 113-ninox-natalis-v10
Actualv9/v10wholeimageviewed: broadunderperchbackdropreplacement removes previouslyvisiblegoldclusters/residue; no handwritingvisible in nowcontinuousdeepgreenlowerbackdrop. Rolelabels/pendingfooter/AGEUNKNOWN/v10title legible. Birds retainedadultyellowirises/bluegraybills/whitebrows/ochrerufousbarredtarsi/strawyellowtoesdarkclaws/near-equaldisplay; juvenilepalefluff/formedwings-tail/twofootbranchgrip/no ageflightclaims. Broadbackgroundchanged ratherthan birdanatomy. PWLgraphiccleanup only, actual113v9artifactqueue resolvedbyv10; historicalv9remains NEEDS_REVISION andnotdeleted. Lesson 3tightcoordinateeditsfailed/attenuated; broademptybackgroundreconstruction succeededvisuallyonce, no universalmethodclaim. Sciencefalse.
Scope: observed application only, not universal validation.


## 20261127T2326Z 121-ninox-leucopsis-v7
Actualv6/v7fullimagesviewed: sciencepending/youngage-flightunverifiedfooter nowreadable andallrolesretained, titlev7. Adultsmallwhitethroats/goldeneyes/graybills/rufouswhiteocelli/crownsmallwhitedots/cinnamonlegfeathers/pinkgraytoes/darkclaws retained; centraldarkdown/yelloweyes/coveredshortfoldedwing/hidden tail/twofeet onnaturallysupportedhollowlip unchanged. No newhatchage/firstflight/nestliningclaim; naturalhollowcontextnotdatabasedspeciesnestinteriorreconstruction. PWLannotationonly,no freshmorphologycorrection/sciencepass. ABSApinkgrayfeet permitted, doNOTforcerecolorfromguidegrayonly. Bookfirstdownpalevsolderdarkdown aredifferentstages; unsupportedcontinuouschronologykeptunknown. Finecurlsmicroplumageunvalidated. Lesson exportuncertaintycan beaddedwithoutborrowingmainlandNboobookyoungpalette, oneobservedlabelresultnotgeneralmethodvalidation. Sciencefalse.
Scope: observed application only, not universal validation.


## 20261128T0000Z 108-otus-rutilus-v13
Actualv12/v13andlocalfieldphoto viewed. Newbodyrepaint removes most bellyloopgeometry but replacesit with too-long pointed strawlikefilaments versus finecompactsourcegrain. NEEDS_REVISION, not materialrepairpass. Face/iris/lowerlid/darkbill/bodyovality/headfluff/concealedwingtail/support retained, adults/scene/titlev13/footer retained. No knownage/flight/nest/sexratio. SourcefreshFlickrimage403, localcachedphotoactuallyviewed andCommonscaption/date/license corroborated, samephoto notindependent. Lesson changingcurvature alone canlengthen straightfilaments; nextstep mustbound filamentscale anddiffusebase, not claimloopremoval sufficient. Sciencefalse.


## 20261128T0000Z 108-otus-rutilus-v14
Actualv13/v14 viewed: longsharpstrawfilamentsreduced but roundedloop/woollikegeometryreturns onbelly, so NEEDS_REVISION notverifiedgrainrepair. Adultfaces/herringbone/scapularstripe/graybrownbills-feet/darkclaws andunknownstageyoungface/wingtailconcealment/sixfootcontacts/forest/labels retained. Two opposite materialinstructions oscillate longstraightvslooped; stopidenticalmaterialtrial and leaveexplicitqueue, sourceexactmicrogeometry/youngageflightunknown. Thisarchivecyclecomplete doesnotmean speciesbiologypass. Sciencefalse.


## 20261128T0000Z 130-megascops-koepckeae-v20
Actualv19/v20andFig1c viewed: juvenilebodychangedUscallopsinto leaf-shapedoutlinedunits withfinecurvedstrands; still regularunits andnotsource-likefinebarrednessoptiles. NEEDS_REVISION; no materialrepairclaim. Evidencegraywhitebars/brownchest/whitebrows/yelloweyes/blackdisc/compactformedwing/no prey/ageunknown/support retained, adultsunchanged. Lesson flatstrokerepaint still retainedunitrepeatgrammar; repeatingsoftening notproven. Sciencefalse.


## 20261128T0000Z 206-glaucidium-castanopterum-v8
Actualv7/v8andVeronesioriginalphoto viewed. Leftinnerbrowedge slightlylower/flatter, but someangularsculptedridge remains; onlymodestlocalPWL, nofullphotoequivalence/scientificpass. Thinpalepigment/orbitaledgeretained, noerasedeyering; roundcrown/noear-tufts/yellowiris/olivecere/greenyellowbill/chestnut-whitebody/olivetoesdarkclaws andsixbranchgrips unchanged. Entireageunknownfledglingandrightadultscopepreserved. Lesson localizedleft-onlyshapeeditavoidsundoingrightadultpriorfix, effectmodest/notuniversalproof. Sciencefalse.


## 20261128T0000Z 119-megascops-centralis-v12
Actualv11/v12fullandJordanadultphoto viewed: sidehead/cheekssmoothflatfinefeatherstrokes nowreplace prominentpointedoverlaprims, visuallyclearlocalPWL. Weakbrows/plainouterdisc/blackorbitalring/lemoniris/greenyellowbill/shorttufts unchanged, topcrown andgraywhitevermiculatedbellypriorfix retained. Allthreebirds/sixsupports/cavitysill/titlev12/footer intact; centralolderyoungunchanged. No allmorphdarkening fromISO3200photo, no preciseRGB/sex/youngage/flight/nestvalidation. Lesson changingrestrictedcontourgeometry canretainpigmentandseparateearlierfixes; oneactualcaseonly, notfuturemethodproof. Sciencefalse.


## 20261128T0000Z 112-asio-abyssinicus-v13
Actualv12/v13fullandMatonscannedyoung viewed. Juveniletorso stillprominentcurlyloops; no confident materialimprovement, NEEDS_REVISION. Headpalecrownpatch/darkmask/orangeiris/blackbill/formedbarredwing/barredtail/youngfeet andsixsupports retained; adultfullyfeatheredtoes/darkclaws andadultplumage/tufts/roles/v13/footer preserved. Do notremoveformedyoungwingbecausecharcoaldown remains. Sourcecaption1989 takesprecedenceoverFlickr2011digitaltimestamp, scan cannotproveindividualbarbgeometry. Lesson material-onlygrainrequestfailedhereand108/130; no methodimprovementclaimed, prioritize differentrenderstrategy nexttime ratherthan identicaledits. Sciencefalse.


## 20261128T0030Z 225-otus-socotranus-v3
Actualv2/v3wholeimages compared: adultlowerabdomenlongdarkshaftsfadedwhileupperbreaststreaksretained, nownearlyplainpalefieldwithfinefeathergrain. LocalPWLpigmenttractcontrastonly, lightingstillwarm/nocolorimetriccalibration. Broadblackishhornbills/yelloweyes/shorttufts/graybrowntoes-grayhornclaws andnear-equaldisplay/youngformedwing/sixcontacts/palms/labels/v3 retained. Youngpreciseage/flight/sexunverified; paperPlate16screenshotreturnedtextimageplaceholderonly,nofreshpixelviewclaimed. Originalbody/captionread supportsstagebutnotexactdays. Lesson don'tremovevalidupperbreaststreakswhenclearinglowerbelly, oneactualtracteditnotuniversalrule. Sciencefalse.


## 20261128T0030Z 236-ninox-reyi-v3
Actualv2/v3fullimages andprimaryp17diagnosis compared. Adultcrownsnowdistincttransversebrownbarsonpalergroundratherthanmostlycrescentpatches; localPWLpatternplacementonly, barspacing/widthnotquantitativelycalibrated. Tinybrows/whitethroat/yelloweyes/greenyellowbills/blackclawspalerbases/mustardtoes retained. Breastbands/lowerpartsunchanged, entireyoungincludingunverifieddarkiris/softparts/formedwing/ageunknown andall6grips/forest/footer/v3 retained. Primaryconcentric earcovertsbarringmustnotbeconvertedintoplaindisc; face retained. Lesson specify pigmentbarsseparatelyfromfeatherrelief toavoidrepeatingfailedgenericdownmaterialrequests. Sciencefalse.


## 20261128T0030Z 233-bubo-milesi-v3
Actualv2/v3wholeimagesviewed: olderjuvenileonefootliftedlowtowardcontinuousrock, plantedfootunderbodyandsufficientcontact, slightforwardlean/headtowardadults, closedformedwings/barredtailretained. LocalPWLpose/supportdesignonly; steppingnotdirectlyobservedintheprimaryfieldaccount(whichdidobserveolderyoungflight). Sourceage/sex/chronologyunknown, nodayorfirstflightthresholdclaim. Crownsubduedbarred/lowtufts/yellowiris/darkbill retained, bothadultsunchangedandv3/footer/roles legible. Lesson capabilitygate permitsadvancedolderstageposes withoutregressingformedremiges; actualsupportcheckedvisuallynotkinematicmeasurement. Adulttoefeatherextentunresolveduntouched. Sciencefalse.


## 20261128T0030Z 235-otus-pamelae-v3
Actualv2/v3fullimages viewed. Centralfemale¾back/headleft naturalneckconnection andonegoldeneye/palediscsides, fouradultfeet secureonbranch; mantle/scapularareasfineindistinctmottles/notboldwhitestripe, pale flightbars/grey-darkbill/smalltufts retained. Leftadultventralstreakfix andentiresleepingolderjuvenile/age-colours-flightunverified untouched. PWLadultpose/diagnosticbackview only, not freshbiologicaldefectrepair/sexcolourinference orvalidatedindividualfeathermap. Viewpoint changes perceivedsize, no quantifiedsexratio. Lesson adultfront-backrolevariationcanrevealdiagnosticlackofscapularstripewithoutinventingrareyoungdata; oneactualvisualresult notscientificsignoff. Sciencefalse.


## 20261128T0030Z 230-taenioptynx-sylvaticus-v3
Actualv2/v3wholeimages viewed: male¾back/sideheadnaturallyconnected, diagnosticwhitehindneckcollarandpairedsmallnapeeyespotsvisible, femaleexistingwhitecollarretained. Notsexlinkedcolour/quantsexsizeratio. Adultfeetbothgripbranch/headsroundnotufts/yellowiris/greenyellowbill/bodypatterns retained; wholephoto-supportedlaterjuvenileformedspottedwings/barredtail/opengape andunknownfooterunchanged. PWLdiagnosticdisplayposeonly notnewspeciescorrectionorwholepatterncalibration. SourceGwee2019fullResults139–148actuallyreadthiscycle upgradesaccessbeyondoldabstract-onlyrecord, samepaper/notnewsource. Lesson avoidfront-onlydisplayhidingdiagnosticnape, sourcewhitecollar is taxon distinction not female-only cue. Sciencefalse.


## 20261128T0030Z 237-otus-everetti-v3
Actualv2/v3fullimages viewed. Newadulttoe/underpartconflictlineclearbelowexistingimmatureunknownfooter, nofeet/labelscovered; birdsbody/oldsubduedscapulars/darkeyes/pinkorbitalrings/longtufts/palebrows/darkbills/graytoes/hornclaws andrightsleeper/supports preserved. PWLANNOTATIONONLY,no morphologyrepair/scientificapproval. SourceMiranda450adultdarkbrownunderpartsversusbook171graywhite notresolvedbywarmart; greytoesvsbookyellowishmarkedunresolvedratherthanrecolored. Young2022stage/sourcehistorynotfreshreverified, no newborn/flightclaim. Lesson scientificpendingfooteralonehideswhichadulttraitsconflict; explicittraitscopeaidsreviewbutdoesnotresolvebiology. Sciencefalse.


## 20261128T0130Z 108-otus-rutilus-v15
Both actualgeneratedimages opened againstv14andcachedVassenphoto. Firstphoto-guidedrebuildandsecondtargetedrepaint bothretainconspicuouscurledfilaments, particularlycrown/belly; photographshowsfinerdenserirregularmottling. NEEDS_REVISION, notclaimmaterialsolved. Somehorizontalbrownmottlingemergedbutloopgeometrystilldominates. Adulthead/eyes/bills/scapulars/near-equaldisplay andjuvenilemask/iris/bill/concealedwing-tail/feet andsixsupports/forest/labels retained. Age/flight unknown. Newmethodphoto-guidedtexturetransfertriedtwiceandNOTvalidated; stopclaiminggenericfinegrainpromptswork. Keep108pendingandreviewaffected130/112 ratherthanapplyfailurebroadly. Sciencefalse.


## 20261128T0130Z 130-megascops-koepckeae-v21
v20/firstv21/secondv21 actualviewed againstFig1cphoto. Twoeditsfocusingtransversepigmentratherthanfilaments didnotremoveorderedpalescallopedleafrims; torsostilldominatedbyoverlappingoutlinedunits, notsourcefineirregulargraywhitebars. NEEDS_REVISION. Brownchest/whitebrows/blackdisc/yelloweyes/formedshortwing/feetbranchsupports/adults/labelsretained. No prey/day/flight/nestadded. Lesson pigmentinstructionalonefailedtopreventedgegeometrybias evenwithsourceimage; notvalidatedgeneralrule. Juvenileolderstage retained, no newbornregression. Sciencefalse.


## 20261128T0130Z 112-asio-abyssinicus-v14
Actualv13/v14wholeimagescompared: bothadulttuftbasesmovedinwardnearerforeheadcentre, especiallyleftadult, stilltwodarkfeathertuftswithnaturalattachment. LocalplacementPWL only, notquantifiedtuftangle/wholebiologicalapproval. Adultfaces/yelloworangeeyes/blackbill/fullyfeatheredtoes/claws andallthreefeetgrips retained; entirejuvenilemask/crownpatch/formedwingbarredtail/unknownstage retained. JuvenilecoiltexturestillNEEDS_REVISION andnotclaimedfixed. SourceMatonolderstage doesnotproveexactage/flight. Lesson separateadultplacementfromjuvenilematerialfailure, oneactuallocalresultnotuniversalrule. Sciencefalse.


## 20261128T0130Z 119-megascops-centralis-v13
Actualv12/v13wholeplatescompared: adultlowerbellynowfinerirregularmeanderingbrownvermiculations,reducedcoarsechevrons, graywhitegroundanddensityretained. LocalqualitativepigmentPWL, notquantitativeindividualfeathermap. Head/crown/weakbrows/noouterblackdisc/blackorbitalrings/lemonyelloweyes/greenyellowbill/yellowtoes/supports andentireolderjuvenile/formedwing/cavityunchanged. Juvenileexactstage/cavitydimensionsnotnewlyvalidated; new2017paperonlybibliographiclead, notreadbody. Lesson localpigmentstrokeeditworkshereseparatelyfromfailedgeometry108/130, no generalrule. Sciencefalse.


## 20261128T0130Z 206-glaucidium-castanopterum-v9
Actualv8/v9wholeplates and enlargedadultfeetinspectionviewed. Fewfinepaleshortbristlesvisibleacrossupperadulttoes, mostscaledsurfaceexposed; subtlelocalizedPWL only, density/lengthnotquantitativelyvalidated andsomebristleshardtodistinguishfromfinefeatheredges. Notdensefeatheredtoes/fursocks. Toegeometry/clawblacktips/branchgrips unchanged, allheads/roundedno-tuftsilhouette/crownbars/yelloweyes/greenyellowbills/youngentirelyunchanged. Guidequalitativefewbristles notsourcephoto-measuredmicrometry. Lesson cropinspectionneededfortinytoeaddition, wholeplatethumbnailinsufficient; doesnotvalidateuniversaltoe-featherextent. Sciencefalse.


## 20261128T0130Z 201-otus-mantananensis-v14
Actualv13/v14wholeimagescompared. Rightadult¾backbody/headturnedleftnaturallyconnected, blackfreckledgraybrownmantleandwhiteouterwebscapularrowvisible, yelloweye/grayhornbill/tufts/darkruffretained. Twoadultfeetremainonbranchwithfeatheredtarsinarrowbarezone, leftfrontadultandcentralsleepingjuvenileunchangedincludingunresolvedcoilmaterial/formedwings/mixedpopulationwarning. PWLdisplayposeonly, notnewmorphologicalerrorrepair/sexcolourorparenthoodproof. Note roleperspectivechangesapparentsizecannotcalibratesexratio. Lesson complementfrontviewwithbacksideforreviewbutnotcountsasnewspecies/sciencepass. Sourcejuvenilevideoonlymetadatarefreshed notfullplayback. Sciencefalse.


## 20261128T0232Z 134-megascops-sanctaecatarinae-v14
Actualv13/v14wholeplatesviewed: bothadultventralmarksmovedfrommostlylongshafts tocoarsedarkcrosseswithupcurvedhorizontalbranches, warmochrebrown/palegroundretained. PrimaryPagano2021p55qualitativepatternlocalPWL, exactdensity/curvatureuncalibrated. Heads/tufts/irisindividualvariation/bills/toes/claws/supports andentireyoungnarrowgrayorbitalring/darkercheeks/gape/barredplumage/cavitysupport unchanged. No newyoungstage/flight/sex-height claim. Lesson darkupcurvedpigmentbranches inTHISADULTspeciesrequired; cannotapplygeneric'de-scale' toallbirdsorborrowthemforjuvenile. Prior133finevermiculationsdifferent, checkseparately. Canonical LTSC-PAGANO-2021 reused, p55aliasnotnewID/publication. Sciencefalse.


## 20261128T0232Z 136-megascops-petersoni-v9
Actualv8/v9fullplatesviewed: lowestcentraladultbelly/crissumpatchesmoreuniformcinnamon, darkshaftsreducedthere; substantialupperbreast/flankshaftsretainedratherthanwronglyerasevalidprimarypattern. SmalllocaltractPWL only, notwholestreakmapcalibrated. Palegray-greenbillpreservedoverconflictingguideblue; darkbrowniris/pinktoes/palehornclaws andsupportsexact, entirefirstyearformedwing-tail/unknownageunchanged. No newsexheight/nest/flightclaim. Lesson primarybodytractseparation andvariationparagraphmustreadbeforegeneric'uniformbelly' prompt; don'tremoveeveryshaft becauseguideabbreviatesit. Sciencefalse.


## 20261128T0232Z 137-otus-alfredi-v9
Actualv8/firstv9/finalv9wholeimagesviewed: adultforeheadwhitepigmentnowthininterruptedmeanderinglines ratherthanthickbeadlikeUedges; someorganizedrow/geometryremains, localfinessePWLnotliteralfeathermap or fullsciencepass. No blackshaftsbarsadded, orangebills/pinkeyelids/yellowadulteyes/roundedtufts/paleclaws/youngformedwingtail/unknowniris andsixsupports unchanged. Firstdrafttitlev8persisted; text-onlyimagegeneditcorrectedv9, re-viewactualverified. Lesson explicitversionpromptnotguaranteevalidtext, inspecttitleaftereverycall; fineforeheadpatternmustnoterasevalidwhitebrow or borrowitsadultcolourforunknownyoung. Sciencefalse.


## 20261128T0232Z 132-strix-davidi-v8
Actual full-image inspection: v8 title and4–5weekslabelcorrect; young facialdisc nowmuteddarkearthybrown, pinkpartlyloweredlids/darkiris/yellowbillretained; sourceFig5supportsfluffyWOOLYmesoptile, do notclassifyallwoolytexturewrong. Woolybodyretainsstylizedcurlmicrotexturewhich isnotmeasured. Bothadultnear-equalscale/radialfaces/claws/branchandyoung2feetsillonboxsupportpreserved. Noexposedadultremiges/tail onyoung; firstflightnotclaimed. Localfacecolourcorrection PASS_WITH_LIMITATIONS; wholeimagescientifically_verified=false, sexproportions/preciseage/individualsourcevariancepending. New2021publication1 butshared2014fieldprogramme NOTindependentreplication. Evidence→change→actualreview recorded; generictexturelessonsqualifiedforspecies/stage.


## 20261128T0232Z 95-pulsatrix-melanota-v10
Actual displayed full-image inspection: v10correct. Young crown/upperhindhead nowoffwhite, darkmask/darkiris/yellowbill/cinnamonbody/tinychestfeathertips preserved. Headwhiteningqualitativephaseconsistentwithprimaryfouryoungobservations; borders/exactageunmeasured. Bothadults/baretoes/claws/rustyventralbars/scalesunchanged, youngshortwing/concealedtail/twofeet+bellysupportunchanged. Localpalettecalibration PASS_WITH_LIMITATIONS, notnewstageproof; longloosebodydownstillstylized/notvalidatedmicrostructure. Noimprovedfeathertextureclaim. Wholeimagescientificallyfalse; sexratio/firstflightunknown. Lesson distinguishcolourtransitionfromfeatherdensityorage; sourcebookyoungunknownbodybutphoto captionnotoverride2022fielddata.


## 20261128T0232Z 85-otus-semitorques-v12
Actualfullimageinspectionv12correct: bothadultfacialdiscsnowlightgraybrownwithminutedarkflecks/narrowruff rathergoldshingles; adultorangeiriskeptconsistentprimary despiteguidefire-redgeneraldescription. Youngentirelyunchangedshadoweyes/graydown/tufts/shortdevelopingremiges/concealedtail/support. Adultsbodypatterns/wingtail/toefeather/claws/relativeheight/forestpreserved. Localfacecorrection PASS_WITH_LIMITATIONS, wholeimagescientificfalse. Adultventralpatternstillstylizedangularscaledherringboneapproximationandnotnewlyvalidated; no claimwholeplumagesolved. ActualprimaryreadandFig1viewplusuploaded158/PDF160read. Lesson mapdescriptiontospecificfeathertract; neverchangeunobservableyoungiris basedgenericguides. Lookedbacksameissue85v11; adjacent86v10youngheadconcealmentnotchangedwithoutnewissue.


## 20261128T0304Z 108-otus-rutilus-v16
Actualv15/firstv16/retryv16andfieldphotoseen. Inner-body-versus-edgeexperiment did NOT eliminate repeatedleafloopunits. Retryreducedsomecontrast/formedtransverserows butstilltooregularcurlymaterialvsfinephoto. NEEDS_REVISION/sciencefalse, notscientificpass. Eyes/bill/feet/support/wingtailconcealment/adults/forest/versionretained. Evidence→attempt→negativefindingssaved. Don'trepeatthisexactmatteplaneinstructionasvalidatedrule; requireothermethodorbetterphotometricreference. Sameissuemayaffect130/112; checkseparately, no blanketallwoolwrongrule. Guide143/PDF145actuallyreadthisrunafterready; female18gnotheight.


## 20261128T0304Z 130-megascops-koepckeae-v22
Actualv21/firstv22/retryv22andprimaryFig1cviewed. Brightoutlinedleafunits remainevenafterlowerbreast/bellylocalretry, slightcontrastchangeNOTsuccessfulpatternrebuild. NEEDS_REVISION/sciencefalse. Graywhitebarsstilltooregular, bodymicrogeometryunresolved. Formedwingtail/head/eyes/bill/feet/branch/adultsmaintained, nofrog/age/flightclaim. Evidence→change→negativefinding. Sameboundary-versuspigmentseparationidea failedin108and130, doNOTmarkasvalidatedworkflow; avoidrepeatingnexttimewithoutdifferentmethod. Uploadedguide222/PDF224andoriginalpaperp104actuallyread; sourcewebsite400, cachedoriginalreadnotfreshnetworkbody.


## 20261128T0304Z 112-asio-abyssinicus-v15
Actualv14/v15fullimagesviewed. Bothadultfaces nowrichfine tawnybrown ratherbrightgoldplates/broadwhitepatches, darkruff/orangeyellowiris/blackbills/graycere/tuftplacementpreserved. Localfacecolour/texturePWL; sourcequalitativecolournotRGBcalibration. Bothbodies/supports/toefeathers/sexdisplay/entireolderjuvenileformedwingtailunchanged. YounglooptextureSTILLunresolved, wholeimage sciencefalse. Currentadultfacefineplumageeditworkedwherejuvenilematerialrebuild108/130failed: doNOTgeneralize toallyoungsurface. Nextpriorityrequiresgenuinelydifferentjuvenilemethod, notsamefailedprompt. Printed508/PDF510andfreshOWLpages58–62read; exactsize/day/flightunknown.


## 20261128T0304Z 85-otus-semitorques-v13
Actualv12/v13wholeimagesviewed. Bothadultcentralventralpigmentnowlongdarkshaftswithshortobliquebranches, ratherblackrimoneachscale. LocalherringbonepatternPWL, precisebranchdensitynotmeasured. Facecorrectionv12preserved; orangeiris/graybill/tufts/wings/toefeathers/claws/near-equaladultdisplay/scene/supports preserved. Entireyoungshadoweye/graydown/shortdevelopingwingtailunchanged. Somefeathergeometryisstylized, wholeimagesciencefalse. Lesson pigmentconnectivitycanbecorrectedforadultventraltractwithoutclaimingjuvenilematerialsuccess. Fonteguide158/PDF160andNoharaHonda2025pp75–76actualread; noRSDquantificationorflightguess.


## 20261128T0304Z 95-pulsatrix-melanota-v11
Actualv10/v11wholeimagesviewed. Exposedleftadulttailnowdarkground/narrowoffwhitetransversebars/lightterminaledge; rightadulttailremainsmostlyhidden/notlengthened. AboutsixTOTALguidebarscannotallbecountedbecauseocclusion; localvisiblepigmentPWL notexactcountcalibration. Alladultfaces/bills/eyes/rustybellybars/toes/claws/branch/relativeheightpreserved. Youngentirelyunchangedoffwhitehead/blackface/darkiris/cinnamonbody/shortwing/concealedtail/support; longloosedownstillstylizednotvalidated. Sciencefalse. Lessonadulttailpatternmustnotbeprojectedontoyoung, occludedbandsnotinventextension. Sourceguide314/PDF316+actual2022primarybodypp85–86read.


## 20261128T0304Z 137-otus-alfredi-v10
Actualv9/firstv10/retryv10fullimagesviewed. Firstv10stillrim-tracing; secondactualimagegenedit producesmuchfinerbrokenrufousbrownstipple/shortwavybars onwhiteadultlowerbelly, lessconnectedrepetitivescallopoutline. LocalpatternfinessePWLnotexactfeathermap; somegeometrycontinues. Upperbreastwhitefeatures/side-necksource-validscales/foreheadv9/eyes/bills/tufts/orangetoes/paleclaws/formedyoungwingtail/unknownjuvenileage/iris/branchsupports unchanged. Sciencefalse. SourceTable2p19qualitativelysupportsfinevermic/no blackshafts; precisionnotmeasured. Lesson source-validSIDE-NECKscalesnotremovedbecausebellydifferenttract; adultpigmentfinesseworkedlocally, notvalidationof108/130juvenilemethod.


## 20261128T0329Z 108-otus-rutilus-v17
Actualv16/firstv17/retryv17/photoallviewed. Photo-firstwholejuvenilereconstruction changespose/headprofileandfootgripsnaturally, butbodyremainsloopedraisedwiresratherfinephotoplumes. Secondmaterialeditstillfails. NEEDS_REVISION/sciencefalse; poseisnewdesignnotproofage/flight/materialsuccess. Adults/labels/footerinvariantsretained; youngnovisibletuft/longadultremiges/nestinvented. FullreconstructionexperimentNOTvalidated; do not repeat its wording as new methodnexttime. Sourcebook143/PDF145actuallyread; fieldpagefreshbodyandcachedphotoactualviewed. Noextraagesexclaim.


## 20261128T0329Z 130-megascops-koepckeae-v23
Actualv22/firstv23/retryv23viewed: crownpigmentfinerpalespeckling, largebrightwhitehelmetunitoutlinesreduced. Firstv23lookedflatpaintedpanel; necessarysurfaceeditrestoredroundedtinyoverlaprelief. LocalcrownfinessePWLonly; exactRGB/featherunitsnotcalibrated. Earstufts/forehead/iris/bill/adultbody/toes/supportsandentirerightyoungunchanged. YoungbodymaterialSTILLunresolved; wholeimage sciencefalse and speciesstillnotfullycorrected. Book222/PDF224supportsadulttract, originalp104supportsunchangedolderyoungscope. Do notcountadultcrownfixasjuvenileproblemresolved.


## 20261128T0329Z 129-megascops-hoyi-v8
Actualv7/v8fullimagesviewed: bothadultcheeksnowfinebrokendarkvermiculationsongraybrownratherlargelyplaincream. Blackruff/brows/eyes/bills/tufts/wingtail/toes/claws/sexdisplayscale/forestpreserved. Entireyoungandiris-bill-toeuncertaintylabelunchanged. LocalpigmentPWLonly, stylizedlinear marksnotexactnaturalmicrostructure. Female20gmassnotheight/no newratio. No firstflight/nest/dayclaim. SourceSIBfreshnamebodyreadnotfacemorphologyproof; actualguide228/PDF230supportsadultfacepattern. Don'ttransferadultvermicstojuvenilewithoutstageevidence.


## 20261128T0329Z 131-megascops-watsonii-v9
Actualv8/v9wholeimagesviewed. Bothadulttuftsurfacesnowpredominantlyblackishbrownwithmutedrussetflecks, ratherorange; mediumtuftgeometry/positionretained. Adultfaces/irises/bills/bodyshafts/wingtail/toes/claws/scaleforestunchanged. Centreageunknownmesoptile/restingclosedeyes/bodybars/hiddenwingtail/bellyandfeetnaturalsupportunchanged. LocaltuftpigmentPWLnotmicrostructure/RGB/sexratio validation. Sourceguide236/PDF238explicitblackishtufts; Menq2018andDantas2021p401actualbodyfreshread, no youngtimelinededuced. Sciencefalse/taxonregionalboundaryretainedwithoutrecount.


## 20261128T0329Z 133-megascops-atricapilla-v10
Actualv9/v10wholeimagesviewed. Bothadultdirtybrownfacesnowfinerdarkvermiculations/softfeathergrainratherbrightcoarseplaincheekplates. Blackcap/blackruff/palebrow/browniris/greenishbill/bodyshaftpatterns/feet/claws/scale/forestretained. Wholejuvenileyellowiris/formedwingtail/pose/supportunchanged; no youngphotoorontogenyfreshvalidation. LocaladultfacePWL, somegraphiclineorganizationstillstylizednotexactmap. Dantas2021p427explicitbrown-eyedatricapillaredmorphexceptionssupportsnotusingirisassexmarker, adjacentalagoensisholotypenotused. Guide238/PDF240andOWLpagesbodyactualfreshread. Sciencefalse.


## 20261128T0329Z 112-asio-abyssinicus-v16
Actualv15/v16wholeimagesviewed. Bothadulttuftpigmentnowdarkbrown/blackbrownwithmutedtawnyedges, geometricposition/lengthpreserved. Recentfineadultfaces/orangeeyes/blackbills/graycere/bodyshafts/wingtail/fullyfeatheredtoes/claws/near-equaldisplay/forest/branchpreserved. Olderjuvenileentirelyunchangedinclformedwingtail/ageunknownandunresolvedlooptexture. LocaladulttuftpigmentPWLnotfullspeciesorjuvenilerepair, qualitativecolourunderartlightingnotRGBmeasurement. Actualguide508/PDF510andfreshOWLpages58–62read; bookAsiootusjuvenilespeculationnotused, sciencefalse.


## 20261128T0329Z orchestration recovery evidence
Observed once: a second exec attempted an intermediate-image commit before the earlier long exec's RESEARCH_READY commit had settled in the shared store; expected-head guard rejected HEAD_CHANGED. Actual remote advanced commit was our own112RESEARCH_READY. Recovery applied: wait for original exec completion, freshly read remote/store equality and commit message, then serially archive/credit/retry using latestbase and expected_sha nonforce. Verified successfulreadback; no overwrite. Rule: don't perform a second Git mutation while an earlier mutatingexec is stillrunning; independentread-only work is fine. This is one observedrecovery, notconcurrencystresstest or guarantee.


## 20261128T0430Z 108-otus-rutilus-v18
Actual first and second generated images visually inspected. Second head filaments straighter/shorter, but repetitive bright edged leaf surfaces persist on body. NEEDS_REVISION, scientifically false. Adults/scale/eyes/bill/toes/forest/support remain visually consistent. Juvenile stage unchanged unknown age, flightunverified, no mature spreadwings or invented nest. Proposed unoutlined shortvane construction not validated effective; no third nearly identical attempt this cycle. Sourcephoto actually seen is finer flatter mottling; keep unresolved queue108/130/112 and do not transfer adult fixes to juvenile success.


## 20261128T0430Z 130-megascops-koepckeae-v24
Actual output viewed: upper breast now diffuse brown, lower graywhitebars retained, blackdisc/whitebrows/yelloweyes/formedfoldedwingtail/perch grip/adults/crown unchanged visually. Bounded chestpigment PASS_WITH_LIMITATIONS only; bright outlined feather units remain unresolved, notwholejuvenilesciencepass. Age/sex/flightunknown retained. Problem→evidence→chestpigment→localvisualpass; notmaterialrepair. Existing108/112 similarly unresolved, no untestedgeneralization.


## 20261128T0430Z 129-megascops-hoyi-v9
Actual output viewed: adult pale brows have dark interruptions above eyes, subtler on rightadult; facevermic/blackruff preserved. Localpigment PWL, exactnotchshape notscientificplate. Young barepartunknownfooter and unchangedjuvenile/wingtail/feet supported, adultscale/forest preserved. Rule observed/applied only this target: correct pigment interruption without carving anatomy; notgeneralallMegascopsbrowrule. Wholegroup scientificallyfalse; historical approvals notinherited.


## 20261128T0430Z 131-megascops-watsonii-v10
Actual visualreview: adults now distinctdark lateralruff/softedges, browninnerdisc/irises/bills/darktufts/bodypattern preserved; juvenileclosedeyes/bars/bellyrest/feetgrip unchanged. LocalruffpigmentPWL only, no preciseplumage/scienceapproval. Retain usta regionalboundary; externalMenqname splitdoesnotautomaticallyrecount251 orreassignspecies. Existingjuveniledevelopmentunknown, no agedrawing. Applied boundedpigmentruffrule to131 only, do not apply tootherowlssanssource.


## 20261128T0430Z 133-megascops-atricapilla-v11
First actualoutput heavy diagonal strokes, secondedit actuallyviewed finer short lateral curvedbranches; localpigmentPWL but some branches still tree-like/diagrammatic, notexactfeather map. Shafttipspades modest; lowerwhitishground/face/browniris/darkcap/young/yellowiris/wingtail/grip preserved visually. No sexmorphrule. Evidence supports branchedshafts not arbitraryuniformstripe; applied5thcycle and secondedit locally improved thickness, no allspeciesvalidation. Retain youthunknown and whole scientificfalse.


## 20261128T0430Z 112-asio-abyssinicus-v17
Actualoutputviewed: adultcreamybrowarcsreduced to shortsubduedbuffmarks, tawnyface/darkruff/darktufts/irises/bill/feetfeathers retained. LocalbrowpigmentPWL, notwholeplumagevalidated. Juvenileentiregeometry/formedwingtail/ageunknown and unresolvedloopmaterialunchanged, notborrowAotus. Forestsupport/naturalgrip/scale preserved. Scapularsourceconflict explicitlyretained unchanged. Revisitv16confirmationonlylocalbrowissue; do notconvertadultsuccessintoyoungrepair.


## 20261128T0533Z 108-otus-rutilus-v19
First and secondactualoutputsviewed: finerbodyfilaments aftersecondedit, but repeatedoutlinedloops stillremain onneck/belly. NEEDS_REVISION, notvalidatedvolumetricbarbmethod. Photoactualsource muchfiner mottledfeatherplane. Adults/eye/bill/stage/silhouette/threequarterpose/feetgrip/forest/labels preserved visually; no matureflightfeathers or newnest. Unknownage/flight retained. Negative rule: changing surfaceprimitive words did not remove learned leafunits; do not repeat as proven improvement;108/130/112 unresolved.


## 20261128T0533Z 130-megascops-koepckeae-v25
Firstactualfacepolygonoutlinesfailed. Secondactualview finegray-white radiatingfacialfeathers withdarkflecks, cracked-whiteunitsremoved, blackruff/eyes/bill/crown/body/youngbrownchest/barrednessoptiles unchanged. LocaladultfacePWL only; featherfilaments stillstylized notexactfacialpattern. Juvenileleafgeometryunresolved, agesexflightunknown. ExactreuseIDcorrection KOEP-FJELDSA-2012-P180-191, same2012source notnewentry; holotypeadult/hockingi lowerbellynottransferred. Finefaceprimitivechange locallyhelpedadult, didNOTvalidate108juvenilemethod.


## 20261128T0533Z 137-otus-alfredi-v11
Actualoutputviewed: longprofuserufousadultbristleswithdarkertips replacewhite; lengthschematic/exaggeratedandnotmeasurementaccurate, localpigmentPWLonly. Adultdarkrimnotadded, recentbelly/whitediamonds/crown/side-neckscales/yellowbareparts preserved; entirejuvenile/formedwingtail/historicalmale/ageunknown/grip unchanged. Reviewcomparisonv10supportscolourchange notnewanatomy. Negative juveniletexturequeue108/130/112unchanged; rulepigmentcorrectiononlysourceapplicablespecies.


## 20261128T0533Z 85-otus-semitorques-v14
Actualoutputviewed: adults scapularwhite row muted/intERRUPTEDwithbrown-gaps; smallpalepatchesremain rather continuousstripe. LocalpigmentPWL; some lightwingpatches stillstylized but continuouswhitebandnotpresent. Existingface/tufts/orangeiris/grayhornbill/featheredtoes/abdominalherringbone preserved; entireyoungunchanged includingknowncurltexturelimitation/shadowedunverifiedeyes/developingwingtail/lowmovementstage/notnewborn. Nestunknown, forestCryptomeriasupport unchanged. Guide/paperirisdifference notsilentlyresolved; original2025orangeadult evidence retained. Notfullspeciespass.


## 20261128T0533Z 95-pulsatrix-melanota-v12
Actualoutputviewed: brownupperbreastbandnow has subduedpale mottles/indistinctcentralbreak, remainsbroadbrown no whitebib. LocalpigmentPWL, distributionstylizednotmeasured. Throatcollar/spectacles/irises/bill/cere/recenttailbands/youngwhiteheadblackmaskcinnamonbody/support/scale preserved. Youngbodyoverlongfluffytexture remainslimitation; no natalstageorAlbiziaforkassignments. Differentstagefacts stayseparate. Wholegroup scientificfalse/userapprovalnotinherited.


## 20261128T0533Z 112-asio-abyssinicus-v18
First and secondactualoutputsviewed. Smallgraybrownbasepatch suggested, but atplateview cannot confidentlydistinguish truecerepigmentfromlight/shadow; twoeditattempts notverifiedeffective. NEEDS_REVISION rather falsePWL. Blackhookedbill/eyes/shortbrows/darktufts/fullyfeatheredtoes/relativeadultscale/forest/grip preserved. Entirejuvenileage/flightunknown/formedwingtail/knownlooptexture remains. Sourcefactgraybrowncere valid, implementationinspectioninsufficient. Future closeupreviewandregionalmaskdesignbeforemorefullplateedits; discoveredrule notyettested. Do notcallwholeadult/youngsciencepass.


## 20261128T0628Z 112-asio-abyssinicus-v19
Actual comparison v18, first v19 and edited v19: adult cere already gray-brown on enlarged v18, no further cere paint needed. First edit removes coarse closed knit loops but substitutes long hairlike filaments. Second edit shortens/softens some strands, yet curlicue/leaf-like motifs remain visible over breast; NEEDS_REVISION, no proven successful feather-texture rule. Adults tawny face/dark rim/yellow-orange iris/black bill/dark tufts/full toe feathers preserved at plate inspection; existing cross-barred adult body remains stylized. Three birds, one supported branch, no airborne or neonate pose. Juvenile formed wing/tail retained; stage/age/color/flight not verified by species evidence. Female near male size but no numerical source ratio claim. Scapular conflict unresolved. Source gap prevents scientific approval. Lesson actually applied: enlarged pre-edit inspection avoided unnecessary cere repaint; texture prompt substitution did not fully solve artifact, do not propagate as validated method. Previous potentially affected 108/85/95/130 young remain review candidates, not claimed rechecked or fixed. All historical assets preserved.


## 20261128T0628Z 119-megascops-centralis-v14
Actual v13/v14 comparison: both adult bare ankle patches and toe skin now very pale straw-yellow/ivory instead of conspicuous pink. Horn claws, scaled joints and grips retained; juvenile feet remain pink and explicitly not recolored from adult-only evidence. Adult lemon eyes/green-yellow bills/weak brows and fine gray-white belly vermiculations retained. Three birds supported on branches/cavity lip; no new flight action. PASS_WITH_LIMITATIONS for localized adult skin color only, not calibrated RGB or whole species science. Juvenile stage, exact age/flight, cavity dimensions and stylized plumage remain unresolved; full 2017 nest paper still not read. Sex size unknown, no newly inferred ratio. Lesson applied and visually effective locally: constrain adult bare-skin color independently from juvenile; do not generalize pale feet across owl species. Prior candidate #206 not automatically recolored because evidence differs.


## 20261128T0628Z 206-glaucidium-castanopterum-v10
Actually compared v9, first v10 and second v10 with Veronesi field photograph. First image retains raised segmented crown tracks; second clearly flattens them and narrows pale strokes, but still creates connected polygonal/net-like lines too regular versus fine natural bars. NEEDS_REVISION, not a validated natural crown pattern. Three supported birds, adult no-ear-tuft silhouette/yellow eyes/green-yellow bills, white cheeks/chestnut shoulders and existing sparsely bristled olive-yellow toes retained. Entire right age-unknown fledgling unchanged, no claimed hatchling or flight/iris/bill validation. Photo has flash and no sex/age proof. Lesson applied: explicit replacement changes relief more than subtle refinement, but connectivity remains an artifact; do not advertise a proven generalized fix. #201 crown and other species can have genuinely different markings, so no automatic transfer or global flattening. Science remains false.


## 20261128T0628Z 201-otus-mantananensis-v15
Actual v14/v15 full views and enlarged left adult foot crop: rose blush reduced, skin now warm pale gray-brown/taupe with some residual mauve lighting; PASS_WITH_LIMITATIONS for muted adult hue direction, not calibrated absolute color. Dark claws/scaled geometry, narrow bare ankle zone/feathered tarsi and exact branch grips preserved. Right adult back pose, white scapular row, yellow eyes and gray-horn bills retained. Entire sleeping juvenile not altered; curly feather material/unknown stage and mixed nominate-adults/romblonis-young warning remain. New photo source only metadata read; download403, no pixel or independent foot corroboration claimed. Marshall fresh URL generic-redirect not article read. No sexual-size or parenthood assertion. Lesson actually applied with visible limited result: adult skin-only recolor differs by species (#119yellow vs #201graybrown); young not extrapolated. General color calibration not proved, sciencefalse.


## 20261128T0628Z 53-strix-nebulosa-v4
Actual fullv3/fullv4 read: center caption now SUPPORTED CLIMBING CONCEPT and AGE UNKNOWN, footer clearly CONCEPT / SCIENTIFIC CALIBRATION PENDING / YOUNG AGE IRIS FLIGHT UNVERIFIED, titlev4. PASS_WITH_LIMITATIONS for disclosure revision only. No biological repaint claimed. Three birds retained, young belly/body resting on rising bark and claw contact maintained; adult fully feathered gray/dusky feet/blackclaws, yellow eyes and concentric discs/white moustache retained. Body curled/plush-like material remains stylized and not approved as exact feathers. FEIS supports climbing before flight at species level but cannot diagnose the rendered individual's age/capability; guide mesoptile eye color not numerical calibration. #53 duplicate #08 no unique gain. Lesson actually effective: uncertainty must travel inside the original image, not only research sidecar. #56 prior original has same missing-footer issue, queued next; this disclosure does not solve scientific gaps.


## 20261128T0628Z 56-bubo-virginianus-v4
Actually viewed v3 andv4 and institutional known-age PDF14 photo page. New v4 title/OLDER JUVENILE SUPPORTED BALANCE and concept/sciencepending/young age-flight unverified footer readable without covering bird feet; local disclosure PASS_WITH_LIMITATIONS, no biological repaint counted. Young still substantial formed balance wing with down-overlap/shorttail/small tufts/dark facial margin, both feet grasping rising branch, not floating/newborn/adult flightproof. Adults white throat/yellow eyes/gray bills/dense foot feathers and fuller female direction preserved; no exact source-mass-to-height translation asserted. Three captive broods with ideal food supply support developmental plausibility, not exact age/flight/nominate-to-other-population universal rule. #56 duplicates #14, no new species or inherited user confirmation. Lesson applied from #53, visibly effective on second original: uncertainty now travels with image. Whole plumage/material/sex ratio remain sciencepending. Do not call labeling change anatomy correction.


## 20261128T0725Z 206-glaucidium-castanopterum-v11
Actual v10/firstv11/editedv11 plus live Veronesi photograph viewed: first auxiliary-reference edit did not remove connected mesh. Stronger second edit dims lines substantially but crowns now overly dark/uniform, fine connected polygon outlines remain rather than natural fine crossbarring. NEEDS_REVISION, experiment not successful or generalizable. Keep failure history and next repair should address crown field not merely dim contrast. Adult head shape/eyes/green-yellow bill/olivecere/white cheeks, chestnut shoulders/white central belly, sparse toe bristles and claw grips retained. Whole right age-unknown fledgling unchanged; exact youngiris/bill/flight not inferred, no nest. Same three-bird composition/roles/sciencepending labels, sex-size unknown near-equal display not measurements. No scientific/user approval. Did not transfer failed crown method to other species; followup queue stays open.


## 20261128T0725Z 211-megascops-roboratus-v4
Actually viewed v3 andv4 whole images. Juvenile top cap highlights reduced to muted pale grey-brown rather than bright pale shaft/leaf motifs; small forehead crest-like wisps remain part of stylized material. Local qualitative pigment PWL only, not resolved feather microstructure or biological tuft chronology. Dense fine lower-body bars/paleoliveyellowiris/shortsoftwing and belly+feet root support preserved, no adultlongprimary replacement/neonatal conversion. Adults white crown fringe/golden eyes/grayolivebill, feathered tarsi to barebrown toe bases/darkhornclaws and original branch grips retained. Three roles and age/flight-unverified footer/titlev4 readable. Guide supports lessmarked crown, external species page no juvenile facts. Exactdayage/flight/current subspecies phenotype beyondnominate unknown. Lesson actual application effective for cap contrast but not validating general texture cleanup; do not transfer to heavily barred young of Otus balli.


## 20261128T0725Z 222-ninox-sumbaensis-v4
Actual wholev3/v4 comparison: adult exposed scaled skin now muted ochre/gray-yellow, conspicuous rose blush removed; yellowhornclaws/darktips and branchgrip retained. Local skin hue PWL, not absolute calibration; scale outlines became more conspicuous and somewhat decorative, bristle density not quantified. Not fullfeathered toes. Young feet/body/compactformedwing/plainrufousventrum/headwinding-inspired supported pose unchanged, no newborn/flight/hunting claim. Adultwhitebrows/yellowiris/finechevronunderparts/near-equal display retained; sex-sizedata absent. Primary adultlike type and guide agree yellowrange versuspink, descriptive grayyellow/yellow nuance retained; bill/tail conflicts not adjudicated thiscycle. Lesson actually effective locally: mask bare-skin hue without recoloring claws/young; do not infer sexsize from N.rudolfi adjacent paragraph. Sciencefalse; youngiris/bill/age/flight/nest unknown.


## 20261128T0725Z 212-megascops-seductus-v4
Actual v3/v4 whole comparisons: adult bare toes less rose-tinted/more muted taupe-graybrown, with warm lighting still visible; local color-direction PWL, not absolute foot RGB calibration. Exact skin folds/toe counts/hornclaws and grips retained, tarsal feathers to toe bases maintained. Wine-pink adult body plumage intentionally NOT desaturated because species description supports that overlay. Entire juvenile/pale shortbarredwing/browniris/greybase-yellowtipbill/PVCfloorcontact unchanged; no addednestlining/flight pose/neonate substitution. Two whitishwing bands still readable. New source-access statement corrected and committed beforegeneration: SciELO timeout, actualpublisherPDFpp111–112 read; online2017-12-15 vsissue2018 clarified, stableIDretained. Sexmass15g notheight ratio. Lesson effective locally: separate skin from naturally pink body feathering, retain unknown colorcalibration. Whole sciencefalse; approximateageandlocalcavity cannotgeneralize.


## 20261128T0725Z 214-otus-balli-v4
Actual v3/v4 compared: middle adult now3/4back with head naturally turnedleft, yellow eye/yellowhornbill/shorttufts retained; mottled brown mantle/darkedgedpale shoulder patches and barred folded flightfeathers more inspectable. Tail mostly occluded, not claimed newly validated. Both feet firmly on samebranch, individual dirtyyellowtoes/darktippedhornclaws visible; scale preserved qualitatively but perspective cannot measure sexheight or distalbaretarsal fraction. Left male/whole right mesoptile remains, no neonate/age/flight validation or youngplain-cap rule transferred from #211. Small white/buff pattern geometry artistic; PWL design-display only, not discovered anatomy repair. Museum catalog metadata supports old-name search, NOT imagepixels/young biology. JoTT retries403 nofreshpaperbodyclaim. Lesson displayvariation can expose hidden diagnostic areas but does not prove exact feather map or female-specific appearance. Sciencefalse/sexsizeunknown and youngunverifiedfooter retained.


## 20261128T0725Z 210-athene-superciliaris-v4
Actually compared v3/v4 whole: titlev4 and top SEX SIZE UNKNOWN / ADULT BILL COLOUR UNCALIBRATED readable, no crown obscured; lower existing sciencepending/secondary-only youngdescription/youngageiris billflightunverifiedfooter preserved. No anatomical recolor claimed. Three birds/allwhitebrows/darkbrown eyes/creamcentralbelly/brownupperbodybars/near-equaladultdisplay and alltoegrips/olderyoungshortformedwing/tailwhitetips retained qualitatively. Descriptive whitishhorn versusgreenishyellow not resolved by sourcevote; preserved original color with limitation. Museum holotype age/sex indeterminate cannot adjudicate juvenile or sexratio, no liveRGBfromdriedskin. Label-only PWL, sciencefalse; not a new morphology repair. Lesson verified on actualimage: uncertainty disclosure can be added without repainting within documented range; sourceconflict remains for future realphotocalibration.


## 20261128T0833Z 108-otus-rutilus-v20
Actual first and edited output viewed against Vassen field photo. Second edit replaces many ring units with straighter filaments, preserves three birds, supported perch, labels/unknown age and flight. Remaining juvenile surface too uniform and mammal-fur-like, with residual hook/loop units especially upper breast; photo shows fine mottled down, so whole-surface biological calibration unresolved. Header v20 readable; adult orange glossy scaled styling retained from target, not scientifically approved. Female size relationship unchanged, no new height inference. No nest/hatchling/flight invention. Result NEEDS_REVISION, scientifically_verified=false. Problem/evidence/modification/recheck recorded; whole-body repaint improved rendering locally but not validated as general rule. Future: avoid repeated smoothing; use photo-derived irregular mottled patches and spot-check adults as well. Known affected108 previousversions remain historical, no retroactive pass.


## 20261128T0833Z 208-ninox-affinis-v5
Actual generated v5 viewed against v4 and actual guide/account text: both adult cheek/eye-surround ground now ash-gray, white eyebrows/throat retained, crown brown, yellow irises, bill/rufous chest streaks/supports and labels intact. Bounded facial-disc colour correction PASS WITH LIMITS, no further edit needed for this scope. Juvenile still highly stylized with some loop-like feather units, exact iris/age/flight unsupported; no scientific pass. Bill colour conflict retained. Adult sexes stay display pair without inferred size dimorphism. Lowland forest plausibility only; no nest depicted. Lesson: separately specify gray disc ground versus white brow/throat, preventing mistaken removal of species white brow. Applied and visibly effective here only; other Ninox gray-disc concepts require separate evidence and image review, no automatic retroactive correction.


## 20261128T0833Z 232-ninox-ochracea-v4
Actualv4 viewed: both adults' toe skin now muted yellow-gray; tarsi feather boundary/toe grip retained. Claws retained and not declared corrected because sources conflict light vs dark horn. Juvenile resting with closed eyes/supportedbranch unchanged; noflightorhatchlingclaim. Callingadultwhitethroat/ochrebody/narrowbrows/labels v4 visible. Local toe-colour correction PASS_WITH_LIMITS; overall science pending, bill/claw conflicts and young exactage/iris/flight unresolved. Lesson: cross-reading prevented a false claw correction based on one guide. Record conflict separately from agreed toe colour; applied here, not generalized across other species. This does not make previous claw versions wrong by default.


## 20261128T0833Z 202-ninox-theomacha-v7
Actual v7 compared to v6: adults' disc now blackish chocolate-brown, visibly darker than crown while golden eyes/small white forehead/cere/bill remain. This is a local pigment-zone correction PASS_WITH_LIMITS, not absolute photo colour measurement. Retained chestnutunderparts/mainlandscope/blackclaws/foot supports. Juvenile unchanged, iris/bill/age/flight not verified, residual toy-like feather texture not calibrated. No nest shown. Lesson: gray facial-disc rule for208 must not be propagated to202; source requires blackish-brown. Applied and effective visually here; not a cross-genus colour rule. Reviewed208v5 comparison: remains gray as its own evidence says, no rollback needed. Scientifically_verifiedfalse.


## 20261128T0833Z 75-ninox-scutulata-v8
Actually viewed both first and edited v8. First had smooth isolated graphic droplets/blankwhitebelly, rejected and persisted. Followup creates overlapping feather-integrated irregular elongated brown drop/shaft centres and broken ivory ground; obvious sticker effect removed. Local rendering-integration improvement PASS_WITH_LIMITS; lower markings still highly stylized/oversized, exact density/subspecies morphology needs photographic calibration, no whole-image science pass. Supporteddependent juvenileformedwing/barredtail retained per preexisting Singaporephotostage, not hatchling; exactage/firstflight/ratio remainexplicitlyunverified, looplikejuveniledown unresolved. Adults' yelloweyes/blueblackbill/feet stable, labels v8 readable. Lesson: 'teardrop' alone prompts graphicstickers; specify pigmentwithinbarbedoverlappingfeathers at firstgeneration. This followup worked locally for integration, not proven correct natural species pattern. Graydisc208 rule not transferred to75. Alloldversionspreserved.


## 20261128T0833Z 92-ninox-japonica-v8
Actualv8 viewed: both adult white forehead areas now confined to small central irregularpatch abovebill, broad lateralwhitebrows removed. Yelloweyes/darkbill/headtone/feet/adultscale remain; juvenile beggingpose/whitebrow left unchanged without adult-to-youngtransfer; bothfeet supported, noflightclaim. Titlev8/unknownageandfirstflight/sexratiofooter retained. Local adultwhitepatchextent correction PASS_WITH_LIMITS, fullsciencepending; juvenile chronology/bareparts and adultfullplumage density need separatecalibration. Treecavity/woodland display plausible forTaiwanstudy but illustrationnotmeasurednestgeometry. Lesson: specifyextentandtaxonscope, notgenerichawkowlwhitebrows. Appliedhere; actualcross-review75v8 reopened because comparative markingdiagnosis conflicts with elongateddrops, failurequeue persisted. Renderingskill improvement75doesnotestablishspeciesaccuracy. All6productioncycles are archiveverified, not6scientificpasses.


## 20261128T0929Z 75-ninox-scutulata-v9
Actualv9 viewed against targetv8 and actual BSSVenusDrive photo: adultlowerbody broad rounded chocolate centres/offwhite irregular gaps closer to fieldpattern, thin daggerdropdiagnostic riskreduced. Still stylized feather-edge repetition and warmhead/broadwhiteforehead differentfromfieldphoto; no wholesciencepass. Localadultblotchscope PASS_WITH_LIMITS, juvenileloopdown unchanged/ageflightunverified. Adultdisplayratio unchanged notphotographedsexinference. Allfeet supported. Textv9 and pendingfooter readable. Lesson: fieldphoto plus pigmentarea description (notliteralheartglyph) improvedthislocalpattern; notvalidatedspecieswide. Crossreview92 priorv8 elongated/broadstreakedpattern notautomaticallychanged: oppositecomparator, separateevidence. Prior75v8 remainsNEEDS_REVISION history; newv9 doesnotretroactivelyapproveit.


## 20261128T0929Z 108-otus-rutilus-v21
Actualfirst+edit viewed against Vassenphoto: edit softened overly strong chestband and shortenedlowerbodyhair somewhat, but repetitive tiny loop/ringpattern remains overuniformbody. NEEDS_REVISION, not scientificpass. Supportedfeet/headprofile/unknownageflightlabels preserved, adults unchangedconceptstyling. Do notcallmethodvalidated orresolved. Lesson: shorterdown/stipple instructions plus oldtarget still inheritloops; repeatedminor rewording haslowbenefit. Futuretest shouldchange representation/material strategy withsource, notkeepclaimingsmoothingworks. Fieldphotooneindividual retainsage/sex/flightuncertainty; guideadultmassnotheight. Prior108versionskeptandremainunapproved; no automaticretroactivepass.


## 20261128T0929Z 144-ninox-spilocephala-v6
Actualv6 viewed: adult cheek/ear-covert extensions now longfinefilaments, roundhead remains without horn/ear tufts; youngcrownplain/sleeping/support unchanged. Footer sciencepending/ageflightsexratio addedreadable. Featurepresence/annotation localPASS_WITH_LIMITS; filament exactlength/splaynotquantifiedby source, possiblyexaggerated render, notclaimedanatomicalcalibration. Bareparts/pattern preserved; adultbellynotchangedbasedonoversimplifiedguide because primarydocumentsvaryingstreaks. Juvenileageflightunknown; no newnest. Lesson: primaryDiagnosis/tableversusguideconflict preventsblindmorphologyedit; qualitativeverylongisnotameasuredratio. Crosscheck75 patterncontextlikewisekeptregional/variable. Sciencefalse; fullfacecolour, feathertexture andquantifiedfilamentlength awaitactualfieldphotoassessment.


## 20261128T0929Z 165-ninox-punctulata-v9
Actualv9 viewed versusv8: adultirises nowdarkchocolatebrownwithretainedpupil/catchlights, brightamberringremoved. Young eyes/palette preservednotadulttransfer. LocaladultiriscolourPASS_WITH_LIMITS only; no absoluteRGB or agedjuvenileinference. Whitepatterns/bill/feet/tarsalboundary/forestrootcontact/textv9/uncertaintyfooter intact. Juvenilefuzzylooptexture and chronologicalbareparts remainunresolved, no nest/flightclaim. Lesson: constrain pigmentareaandageclass, ratherwholeeyedarkeningor specieswidejuvenilefill. Appliedandvisiblethispair; other Ninoxyelloweyedtaxa notchanged. Originalsource guide's sparse sexsizemeasurement notbasisfornewratio. Priorv8 retained.


## 20261128T0929Z 236-ninox-reyi-v4
Actualv4 viewed: adultwhitethroatnowcontinuousbrightandclearlyvisiblebelowbill, barredbreaststaysintact; no oversizedbib added. Smallbrows/crownbarspattern/feet/youngposition retained, titlev4uncertaintyfooterreadable. LocalfeaturevisibilityPASS_WITH_LIMITS; exactpatchdimensionsnotmeasured/photocalibrated, notscientificpass. No adultthroatcolourtransferredtoyoung, ageiris/billflightremainunknown. Existingformedolderjuvenilewingretainedwithout claimingknownage. Lesson: distinguishthroatpatchvisibilityfromgenericwhitebreast; hypothesisimplementedandvisuallyeffectiveforthisdisplay, notdiagnosticmeasurement. Compare144 narrowwhite/streakedthroat: notenlargedbecauseitsprimarysaysnarrow, preventsuniformspeciesrecipe.


## 20261128T0929Z 221-ninox-meeki-v5
Actualv5 viewed: adults have darker distal horn/nearlyblackclawtips with lighterproximalhorn bodies retained, notwholeclawblack. Toe skin/shape/grips unchanged; juvenileclaws/palette untouched. LocaladultdistalpigmentPASS_WITH_LIMITS, sourcequalitativecolournotmeasuredRGB/tipfraction. Youngplainbreast/whitecovertbars/closedeye support retained, notflight ordayageclaimed. Textv5/pendingfooter intact. Lesson: specifyproximal/distalclawregions and taxon/age; universalblackclawswouldincorrectlyoverrulethisguide. Appliedvisiblyhere, compare165 darkhornclaws unchangednoautomatictransfer. Billreflectivity/fullplumagegeometry and exactjuvenilechrono remainuncalibrated; sciencefalse.


## 20261128T1028Z 144-ninox-spilocephala-v7
实际查看v7完整1536×1024图：两成鸟横向长硬刺扇已收束为沿面颊向下的柔软细羽，保留丰满耳羽；与p12 Fig6b定性轮廓比照，仅硬刺问题局部通过，不证明羽长精确。冠斑、黄眼、橄榄喙、胸部混合纹与腹纵纹仍在，脚趾落枝接触可见，幼鸟未增成熟张翼/初生绒羽，保留older immature标签。成鸟色调仍高度艺术化，腹纹与真实变异范围、幼鸟羽片/精确阶段、成年性别比例未全面校准。问题→诊断的very long被模型放大成硬刺；证据→原论文p14及p12 Fig6b；修改→约束柔软轮廓并引用正确panel；复查→此局部有效。后续规则：长羽特征同时说明羽质与轮廓，不能仅用length夸张词。已回查v6并保留原版；不对其他物种套同样羽长。scientifically_verified=false。


## 20261128T1028Z 147-ninox-leventisi-v7
实际查看v7：左右成鸟相向前倾张喙，白喉膨起、翼贴体下垂，六脚均接触枝面，未飞行/巢内姿态。冠横斑、灰浅绿虹膜、芥黄喙脚、粗横腹斑、浅爪深尖保留。对唱方向/前倾/喉膨/张喙局部通过；单静图无法验证喉部脉动或歌声，翼下垂幅度非测量，标注行为概念。中央幼鸟仍毛绒重建，无物种专属发育支持，不能科学通过；其闭眼/抓枝不证明日龄或飞行能力。性别为设计槽位inferred，近等大不称实测。经验：把夸张喉膨与真实行为语境绑定，保留静图不能验证的动态项；回查147v6正面静止白喉，已保留旧版。实际应用本轮对唱场景，局部复查有效，但科学整图仍false。


## 20261128T1028Z 148-ninox-rumseyi-v7
实际查看v7：成人白喉收为中央不规则斑，两侧及下缘明显深棕羽界，不再只有窄白横项圈；黄眼/橄榄喙/冠斑/弱短胸斑/淡赭腹/半羽长跗及黑爪保留，三鸟六脚落枝无悬空。依据p16及Fig6f局部喉斑通过，暗边宽度未测、不得整图校准。幼鸟卷绒、虹膜、比例及腿部阶段仍缺物种专属证据，保留UNVERIFIED；成鸟性别inferred非照片判性。无新巢位或首飞主张。问题→通用白项圈误替诊断喉斑；证据→原始诊断同时要求白喉与深侧/下界；修改→中央白斑加边；复查→局部有效。新规则在文字特征之外指定区域拓扑边界，回查148v6已保留；不能外推147/236的白喉边界。sciencefalse。


## 20261128T1028Z 145-ninox-philippensis-v6
实际查看v6：成鸟冠背和大部上翼为连续深棕，原v5许多浅短羽缘装饰去除；保留两侧大白肩斑及外翼大白点，弱窄尾横条仍可见，符合p13限定。黄眼、小白眉、细柔耳羽、橄榄黄喙、纵纹腹与落脚保留；中央young未套成鸟羽纹，标签虹膜序列/年龄未核实。整体实际羽片仍艺术化，局部通过非整种科学通过。Mikkola明确雄略大，未给高度比；当前雄较高不称实测。问题→通用羽缘装饰引入不应有斑纹；证据→原文无横斑点斑但有局限大白翼斑；修改→分区域保留/移除；复查→大白斑与纯棕面并存有效。回查145v5并保留，不能把无斑规则套144/147/148。young阶段、巢位、飞行仍未验证，sciencefalse。


## 20261128T1028Z 146-ninox-mindorensis-v6
实际完整查看v6：两成鸟原胸部白/黑长矛状纵纹被浅buff柔边喉及细窄横斑替代，下腹细横斑保留，未变成Camiguin粗横条，黄眼/绿喙/小白眉/白肩斑及抓枝仍在。局部成鸟喉上胸通过，横斑间距不作测量；原文允许下部白纵纹变异，本轮不宣称唯一羽型。中央绒羽重建未知仍明显标注，未增成熟翼羽/飞行动作，无巢。性别槽位inferred、不用雌大雄小。问题→通用Ninox把Luzon纵胸纹带入Mindoro；证据→p14小浅buff喉/最细横斑与Mikkola474一致；修改→局部替纹；复查→局部有效。历史页码定位13纠正为14，旧ID保留映射；回看146v5并保留。后续规则：同复合群至少并排对照胸纹方向与喉边界，不把全群同羽型。sciencefalse，幼鸟资料仍阻塞整组科学校准。


## 20261128T1028Z 75-ninox-scutulata-v10
实际查看v10：两成鸟白额火焰缩为小喙上白斑，多数额冠深棕，黄眼周暗圈、蓝黑喙/绿蜡膜保留；局部白斑通过，局限实物照与文字不支持精确面积。腹部前轮心形棕斑保留，六脚支撑不变，成人性别明确inferred。中央幼鸟卷绒/展开翼阶段相容性仍未解决，现有成熟状翼羽不能靠标签变为科学通过；本轮没有新的发育证据，禁止凭空改成更早日龄；75进入后续优先科学修正队列，整体NEEDS_REVISION，即使成人面部局部有效也不是整组通过。问题→小喙上斑被扩成白焰；证据→机构物种正文/同页实物照片+图鉴；修改→局限白斑；复查→有效。已回查75v9，保留；经验为面斑同时约束位置与面积类别，不能将small理解成全额装饰。后续75需带可靠幼鸟阶段影像重新界定羽被/翼姿，而非继续无证据微调卷绒。年龄/首飞/性比/巢位未知，sciencefalse。


## 20261128T1100Z 75-ninox-scutulata-v11
实际完整查看v11并对照Khoo2025p11文字/p12Plate5左幼：中央已替换灰头、弱棕纵纹灰腹、深棕闭翼、浅橙脚、浅黄眼、小喙上白斑的离巢幼鸟；旧奶油卷绒及展开翼完全移除，双脚落枝，羽色/闭翼阶段局部通过。仍艺术化、腹羽灰棕混合非精确色值；尺寸3/4是构图非测量；转头方向与提示略异不影响生物检查。成人大心形腹斑/黄眼/黑蓝喙/旧风格保持。不能据此验证性别比例、确切日龄/首飞/全部亚种；整组sciencefalse/PWL。问题→以泛化绒羽套离巢阶段；证据→原始野外图文；修改→更换有照片的整只幼鸟而非微调卷圈；复查→该问题有效。回查75v10并保留；108等物种不可借此灰头羽型，后续必须其本种影像。新增来源实际落盘索引，非口头研究。


## 20261128T1133Z 108-otus-rutilus-v22
首稿及二编均实际查看：成人碎塑料/橙亮片明显替为连续哑光羽片，此局部改善。幼鸟二编虽增加断横纹、收紧部分轮廓，仍有大量卷圈纤维，且横带比Vassen实物照过强，不能说短绒策略验证成功。整体NEEDS_REVISION/sciencefalse，失败首稿原图及完整二编提示独立保存。足爪落枝、暗脸黄眼、翼掩藏保留；不推日龄/飞行，雌重18g非高度。问题—证据—修改—复查：改变整张材质表征对成人有效，对幼鸟仍继承旧图卷绒，继续负结果。下轮不得再相同目标微调，应尝试排除旧幼鸟图像依赖或有足够源证据的其他项目。回查v21已保留；不把75灰头幼型套此种。


## 20261128T1133Z 112-asio-abyssinicus-v20
实际完整看图v20：两成鸟趾背原裸橙鳞片已覆盖短buff羽至爪基、黑爪仍露并抓枝；此解剖覆盖问题局部通过，不评羽长精确。中央旧幼鸟未改，长翼尾/灰头/阶段未知，整体仍NEEDS_REVISION；成人身体纹理塑料感和中央毛皮感未解决，不能称全图校准。生成未按提示显示SEX INFERRED而用了性符号，身份仅设计槽位，审查明确不据此实证性别；此遗漏与比例待下轮整体图注处理，未当科学通过。问题→裸趾与二来源冲突；证据→成人toe feathered；修改→趾背覆盖；复查→有效。回查v19并保留；后续规则将跗羽与趾羽分开检查，不以跗有羽代替趾有羽，不向幼鸟外推。


## 20261128T1133Z 206-glaucidium-castanopterum-v12
实际完整看v12：全图碎塑料片明显消除，连贯哑光羽片、栗背白肩/中央白腹栗侧纹保留；右离巢幼鸟为暗淡adultlike闭翼而非白初绒，与图鉴阶段原则相容但非精确羽序证明。冠部虽呈细横线，侧冠仍有相连网状边缘，未达到实物照全部精度，继续待校对，不把材质改善称冠纹完全通过。跗/趾支撑可见，成人趾仍偏黄而非证实oliveRGB，摄影闪光不可精确标色；幼鸟虹膜/喙、年龄/飞行/性比仍未知。PASS_WITH_LIMITATIONS仅材质/成年羽纹分区局部，sciencefalse。问题→旧图碎片材料；证据→Veronesi成人照片和图鉴；修改→重建连续羽片/降低幼体饱和；复查→材料有效，冠纹残余入后续队列。回查v11原版本保留，未反向科学通过。


## 20261128T1133Z 119-megascops-centralis-v15
实际完整查看v15：中央树洞黑孔、圆洞壁和巢底材料均移除，连续实体树皮在后、厚枝在前承托三鸟六脚，未悬空。减少未核实巢室暗示局部通过；不是证明幼鸟会枝栖，中央仍明确UNVERIFIED RECONSTRUCTION，羽被/年龄/喙虹膜/动作能力资料不足。成人旧灰白腹蠕纹、弱眉、无强脸界、浅黄趾保留，性别inferred明确；无新比例实测。问题→未知幼鸟加具体巢室形成事实错觉；证据→已有来源不支持此巢室；修改→移除巢穴场景且明确舞台支撑；复查→洞/巢材确实无残影。经验适用于资料不足场景证据表述，不意味着生物校准通过，sciencefalse/PWL仅环境暗示与图注。v14保留，未修改其他组。


## 20261128T1133Z 130-megascops-koepckeae-v26
首稿与二编完整看图：成人与枝条碎塑料片基本消除，羽片自然哑光、灰白脸/黑ruff/黄眼/蓝绿角喙、纵纹腹保存；标签首稿丢male/female后二编补回sex inferred。幼鸟比实物照仍过规则U层状羽缘，虽然色灰褐、白眉黑面缘、闭翼与足支撑相容，微羽面仍NEEDS_REVISION/sciencefalse，不以adult材料改善宣称幼体完全校准。图注未给年龄/性别/首飞；Loja照片不用于亚种或身高测量。问题→全图塑料材料及幼体U纹；证据→图鉴与原始幼鸟观察；修改→整张羽片重建+文字二编；复查→成人材料有效、幼体部分未解。失败首稿保留，完整提示/run保存；下轮优先换源约束或独立幼体重建，不再对旧U层只换形容词。v25原图保留。


## 20261128T1133Z 201-otus-mantananensis-v16
实际查看v16：两成人碎胶片面基本替换连续哑光羽片，耳簇是羽束、上胸暗斑比下腹浓、黄眼灰角喙黑ruff和支撑保留；此成人材质/胸腹区域局部改善。中央旧绒羽不改，羽被年龄虹膜/飞行仍UNVERIFIED，保留nominate成人/romblonis幼体混地域对照NOT A FAMILY，不称同家庭实物。枝条仍有旧材料颗粒未解决；成人羽长、性别线性比例非测量，近等大不称事实。新图uncertainty标签准确。问题→成人塑料耳簇羽片；证据→图鉴文字及nominate实物对；修改→仅成人重建；复查→局部有效，中央/环境材质未验证。PWL仅成人，不是整组科学通过，sciencefalse。原v15保留。后续需本种/亚种幼鸟原始证据，不能以成人重建代替发育研究；本轮Commons仅元数据非像素已排除形态证据。


## 20261128T1232Z 108-otus-rutilus-v23
实际查看v23并对照Vassen：未传入旧图后，成人/枝条无塑料碎片，幼鸟大部分规则圈纤维消失，改为细短不规则棕buff绒与弱断斑，暗脸黄眼、脚趾落枝、翼掩藏保持；较v22粗强胸横带已显著减弱。局部材料/斑纹改善，本轮方法应用并目视有效，不声称普适或完全羽序校准；下腹仍可见少量较长丝/毛皮感，细羽密度及精确阶段未量化。成人小簇/白肩/灰棕喙蜡膜与羽跗/灰褐趾合理，性别槽位明确inferred，近等大非实测；女+18g不当高度。全组sciencefalse，PWL仅该表征试验。旧v22失败版保留，不追溯通过；下一轮不同物种要用本种照片而非复制108毛型。缺种分类/幼鸟预查记录已存索引，无新增物种凑数。


## 20261128T1232Z 53-strix-nebulosa-v5
完整实图v5：成人爪较v4长急弯黑钩明显收短收直，黑小爪尖在趾羽边缘仍可见、支撑接触保留；局部相对弱曲通过，部分尖被羽/枝遮挡不能毫米计量或全部趾数完全判断。幼鸟脚与低伏嘴/爪支撑攀爬姿未改，仍年龄虹膜首飞未验证，未因成人短爪推幼鸟发育。成人灰脸同心环/黄眼/白髭黑须/象牙喙保留，图注sexinferred/notmeasured明确。整体羽毛仍有卷曲艺术化，不称科学全图通过。问题→通用猛禽强钩爪；证据→图鉴成人弱爪略弯；修改→两成人爪；复查→局部有效、遮挡限制保留。经验：不能将所有鸮爪都画鹰式强弯，不用质量差推高度；回查v4保留，未应用别种。


## 20261128T1232Z 56-bubo-virginianus-v5
实际完整查看v5：右young改闭翼侧向静栖、双足抓原斜枝，去掉展开翼平衡展示；头体残buff绒与较长闭合翼羽并存，符合已知龄系列阶段原则而非初生样式，尾短。旧奶油碎棉大片明显减轻，但腹部仍有丝状/卷毛感，材质不能称完全科学还原。成人两只及大致场景不变，图注捕圈养参考限制/年龄未知/飞行未知/性别推断准确；羽龄未赋具体日龄。来源p14照片有人工持鸟/翼部显示，本图没有复制手持行为或把照片当枝栖观测；枝支撑是保守概念构图。PWL仅姿态/阶段一致性改善，幼鸟发育细节与成鸟性比sciencefalse。问题→阶段支持但旧图材质/展翼暗示过强；证据→已知龄原始照片+图鉴；修改→整只young细羽/闭翼；复查→闭翼支撑有效、微材质部分未知。回查v4保留；不能见残绒就一律删成熟翼羽。


## 20261128T1232Z 09-athene-cunicularia-v5
Actual full image viewed after first generation and edit. Labels now EARLY EMERGING CHICK / AGE NOT CALIBRATED; adult tarsi long/slender with sparse short covering, feet soil contact; near equal adult scale retained, not sex measurement. Chick wing buds compact, no long adult flight vanes; quiet soil support retained; exact iris/day/wing lengths still uncalibrated. Edit reduced some large loop artifacts but fine curled loops and repetitive chest layers remain on adults/chick. NEEDS_REVISION for material realism, not scientific pass. Next fix should exclude old target texture and use known-aged field/aging imagery as independent reference, as108v23; never erase valid mature wing feathers from older juveniles. Rule discovery versus success: removal of unsupported exact numerical age succeeded; loop-removal via inherited target failed twice. No new hatchling or flight fact.


## 20261128T1330Z 130-megascops-koepckeae-v27
v27完整实际查看并对照独立Fig1c：幼鸟灰白细暗横斑/棕胸/黄眼/黑面缘白眉保留，大块雕刻U羽层消失为较短不规则细绒，仍有局部细曲丝，不称完全真实羽序。成人短簇黄眼蓝绿角喙灰白纵纹、肩白斑，近等大且性别推断标明；灰褐趾/爪落枝。无巢或飞行动作/日龄猜测。新图比旧图偏实物质感、仍立体宠物概念，科学未通过。问题—旧图纹理继承；证据—Alarcon原照；修改—排除旧target仅独立参考整图；复查—宏观U纹明显消失，局部微纤维和精确羽序/比例未校准。此方法本物种本次局部有效，不宣称跨物种普适；旧v26保留失败状态。PASS_WITH_LIMITATIONS.


## 20261128T1330Z 09-athene-cunicularia-v6
完整实际查看v6：幼鸟不再均匀白绒球，深棕斑驳冠/背肩发育羽管和稀灰buff绒并存，短折翼无长成鸟斑点飞羽阵列，开放眼但无虹膜年龄定论，双脚踩土、自然低站支撑。粗毛线环纹比v5显著减少，腹背仍局部细曲纤维，未校准羽管数/长度、确切日龄/性别/首飞。成人黄眼灰橄榄喙白眉白喉斑点上体横斑下体/长稀羽跗趾，近等显示非测量。地洞草原无巢内材料编造。PWL仅阶段轮廓及宏观材质改善，sciencefalse。问题—旧提示把earlyjuvenile统一白绒；证据—Johnsonp13knownage有丰富斑驳羽区/营养差异；修改—独立照片参考重建；复查—上述差异实际可见，不追溯v4/v5通过。今后年龄目标必须读照片本身而非仅旧摘要，已本次应用但无跨种普适验证。


## 20261128T1330Z 112-asio-abyssinicus-v21
v21整图实际查看：成年及枝条大片塑料碎片已转连续哑光羽片/树皮，仍有层叠规则和少数曲丝；成年黄橙眼黑喙灰褐蜡膜/耳簇/羽趾黑爪支撑保留；不推体比。中央幼鸟原状未改，环纹/发育证据不足仍未解决，图注JUVENILEUNVERIFIED，故整组NEEDS_REVISION，不以成人材质局部改善标科学通过。问题—成人材质腐坏；证据—本种实拍与图鉴；修改—仅成人连贯羽片；复查—宏观碎片改善，幼鸟未知保留。独立照片与局部target结合在成人上可用，此结果不证明稀有幼鸟可重建，既有v20保留。


## 20261128T1330Z 01-tyto-alba-v6
初图和编辑后整图均实际查看。二编幼鸟头中心较胸中心稍左、仍朝前而非歪头；幅度小且单帧不能证实peering运动轨迹，不标动作能力科学验收。低坐腹跟跗段/双脚木板接触保留，开放暗眼粉眼睑白绒/短羽管无成熟翼，数值日龄已撤，成人同羽色方向及近等大未改。局部姿态/注释PWL，全科学false；羽管长度/个体羽龄仍未测。问题—转头与横移概念混淆；证据—EilamMethods2.3定义；修改—生成前改prompt加二编；复查—小幅横移可见但不能声称动态行为已验证。旧v5不是错误图，不虚报修复；本轮是姿态设计与证据边界修订。


## 20261128T1330Z 02-bubo-scandiacus-v7
实际初图/二编整图查看：低伏支撑及非数值年龄标签落实，成人白雄斑雌/白羽趾/黑喙爪不变，幼鸟灰mesoptile/短sheath无成熟翼/无飞行仍在。但二编后长丝变短部分，闭环/曲纤维仍遍布冠与胸，材质目标未完成，NEEDS_REVISION/sciencefalse；图像不能证实羽管长度/精确阶段/虹膜时序。问题—继承target的卷毛；证据—ORI阶段正文不能证明此卷毛；修改—两次限定短直绒；复查—失败保留，不宣称有效。下一轮应先看本种阶段实物像素再排除旧target重建，不能把108/130成功当02已成功。


## 20261128T1330Z 03-bubo-bubo-v13
完整实图查看：两成人可见爪基暗棕角质色向黑尖过渡，强弯和落岩接触保留，无额外趾；局部颜色相符但光照/毫米比例未标定。成人橙眼黑喙簇羽/羽跗/同羽色近等高未改，未把质量差当高度。中央白绒低伏腹跟双脚有支撑，粉裸趾浅灰爪保留未套成人黑棕色；年龄改为非标定白绒阶段。幼鸟细卷丝仍存在，本轮不称材质修复，羽管长/精确日龄/虹膜时序未校准。PWL仅成人爪色和证据边界，全sciencefalse。经验—角质色修订限定年龄角色，不让成人事实扩散幼鸟；实际本图应用复查有效、不能视跨种规则。


## 20261128T1435Z 02-bubo-scandiacus-v8
初版/编辑后完整图均实际查看并与ORI实物照比。幼鸟灰角cere/喙及较淡面绒更接近对应参考，不用成人黑bill羽基套young；初版偏长白斑翼片二编已缩短为小翼芽短鞘，未去光所有发育羽。两足/跟有地面支撑无手/环志复制，adult白雄斑雌/羽足黑爪、近等显示非测量。幼鸟宏观闭合大圈较旧v7减少，但编辑后胸腹细长曲丝/部分闭环仍明显且参考本身也有细分枝弯曲，不可凭'全直'负提示声称真实。未校准细羽密度、羽管长/精确日龄/虹膜/比例。NEEDS_REVISION整体保留，局部barepart与翼阶段改善非科学验收。问题→旧target纹理继承；修改→独立实拍整组重建+翼局部返修；复查→头喙与翼局部有效，微材质未解。下一轮需独立阶段影像比较并量化可见差异，不能无限同类柔化凑修复。


## 20261128T1435Z 05-strix-aluco-v7
完整实际查看v7：三鸟趾背由长裸灰鳞指变连续短淡brown/buff羽被，趾端角质爪仍裸露、握枝与原趾数/接触保留；adult mosttoe覆盖及youngwellfeathered局部相符。脚底遮挡无法完全判断、不毫米量化羽密度。年龄unknown/粉眼睑暗眼/年轻闭翼/成人羽色近等高/木洞环境保留，未新增日龄飞行断言。整体幼鸟曲丝与羽序未知仍在，科学false，PWL仅趾羽修正。问题—旧review文字wellfeathered但图实际裸趾；证据—BOT对比表及图鉴adultmosttoes；修改—限定趾背，不套Barn裸趾；复查—可见短羽落实。回查v6保留历史错误不追溯通过，后续05系足部需看像素不能只复用摘要。


## 20261128T1435Z 04-athene-noctua-v7
初版二编完整实际查看：28day数值撤为ageunknown、male/female sexinferred标签二编恢复；未改变两成人不同脚位的身高/低腹少纹、中央较大young折翼/六脚枝支撑。中央冠顶淡点弱化有限，闭合毛线圈在冠顶/body仍明显，不符合原研究plaincrown的自然微材质期待；NEEDS_REVISION/sciencefalse。不把图鉴mesoptile/环志juvenile混为精确28day，已有formedwing未删。问题—原图年级/数值龄超证据且loop；证据—Blascop1–2及图鉴；修改—crown两次/label；复查—标签修复有效、纹理未解。仅文字边界成功非形态校准成功；下轮需排除旧target/独立本种幼鸟全身参考，不能重复相同词声称迭代有效。


## 20261128T1435Z 06-asio-otus-v6
完整实际查看v6：右young轮廓由松蓬圆躯变明显收窄直立，眼开放、白眉/嘴周羽稍竖、短未成熟耳绒较竖；双足原枝抓握不悬空，形成折翼/尾仍保留，不以有飞羽就声称可飞。adult橙眼黑喙羽趾黑爪/尺寸保留，不套北美yelloweye。PWL仅与研究文字姿态方向一致的设计，单帧不证明真实诱发/效果或25日断龄；young裸趾/细微羽序/iris时序未校准，sciencefalse。问题—genericjuvenile标签且姿态单一；证据—Seidensticker2006详细描述thin upright而非crouch；修改—限定young压羽细长pose/证据标注；复查—轮廓和落脚实际可见。新规则应用仅本图，与别种不可类推；原v5不是羽毛发育已通过，不追溯批准。


## 20261128T1435Z 07-asio-flammeus-v6
v6整图实际查看：成年可见爪基有灰角/灰褐中间调、尖仍暗黑，原奶油趾羽及草地支撑/趾数保留；部分爪被草羽遮挡不能完整量化。成人黄眼黑面眼周/短簇黑喙灰褐蜡膜、羽色近等尺度未变；年轻只改证据标签，groundedolderyoung翼和iris/foot时序仍unknown未批准。PWL仅adult角质色/annotation局部，全sciencefalse。问题—全黑爪与grayhorn方向偏差；证据—图鉴adult+Lewis互证；修改—成年爪色限定；复查—局部可见不声称整组科学通过。规则应用限定role，不能adultgrayhorn去校准早期youngclaw。


## 20261128T1530Z 10-surnia-ulula-v6
Recovered candidate full actually viewed this invocation. Adult proximal claw keratin now dark brown with black tips locally visible, feathers/gripping preserved; partly-open young formedwing, graycrown/darkface/goldeneye/twofoot support kept, no unsupported wing removal. Exactday/subspecies/remex measurements and toe timing unknown. Small painterly claws not colorimetric validation. Footer scientificpending added. PASS_WITH_LIMITATIONS adultclaw/annotation only, sciencefalse. Problem→v5 charcoal claw; evidence→Mikkolaprinted360; modification→previous imagegen localizededit; recheck→visiblebrownbase, no broad scientificapproval. Recovery reuses prior generated PNG, not a second production credit; prior c.stage RESEARCH_READY no archive existed. Prompt-rule role-specific adultbareparts applies here only.


## 20261128T1530Z 11-aegolius-funereus-v7
Full output actually viewed against Plate1/2. Young crown/chest now dark chocolate finebarbs instead of conspicuous closed wool loops; yelloweyes/palehornbill/lightbrows, formedspottedwing and twofloorfeet preserved. Lower belly somewhat pale and microfeather details uncalibrated; no exactage, photo authors4–6wk estimated notknownage. Adultsex/body/featheredfeet unchanged; cavityscene illustrative not Bamyan reconstruction, subspeciesunknown. PASS_WITH_LIMITATIONS youngplumage direction only/sciencefalse. Problem→v6 loopedpaleyoung; evidence→actual2019primaryphotos; modification→rightyoungonly; recheck→macroloops visiblyreduced withformedremiges retained. Adult-toe rules not automaticyounginference. Other loop-affected02/04 remain unresolved; this11 success not proof universalprompt.


## 20261128T1530Z 13-micrathene-whitneyi-v9
Firstfull/secondfull actuallyviewed. Crownbigclosedloops visiblyreduced; secondedit small effect, neck/chestlongcurvedfibers remain, no independent same-stageprimaryimage obtained; NEEDS_REVISION/sciencefalse for texture. Formedshortwing/sheaths/ageunknownlabels/youngpinkbarefeet on cavitylip, adultyelloweyes/bill/featherpattern/support preserved, proportionsnotquantified. Do not claim universalstraightdown or biologicalpass. Problem→curledtextureinheritance; evidence→guideyounggraymottles/ADWactivityboundary; edits→2localizedrequests; recheck→headbetter/bodyincomplete. Primarydevelopmentreopen403/localmissingfile andCornell403 accuratelyrecorded; ADWoriginalactualread. Rule: earlierloopstargetinheritance canpersist despiteedit, requireindependentphoto beforefurtherrepeatedwording. #11photo-guided success not automaticallytransferred to#13. Oneaccesswordingprematureclaim corrected beforegeneration; historicalbook/paperrecordsretained.


## 20261128T1530Z 14-bubo-virginianus-v7
Initial/edited1/edited2fullactuallyviewed. Edit1 looptexture retained→secondeditwholecoatrequest: clear closedwoolloopsremovedfromyoungchest/belly, nowshortcontourtufts/faintbars, tinywing/ageunknownlabels/feetnest support preserved. Somefeatheredgetufts repeatedleaflike, naturalmicrotexture/feathersequence notvalidated, no freshsourcephotopixels due403. PASS_WITH_LIMITATIONS grossloopremoval only/sciencefalse; nextscientificreviewneedsrealstagephotocompare. Adultyellowiris/darkbill/tufts/bars/featherfeet/proportions unchanged. Problem→targetloopinheritance; evidence→actualHarvardbodyandguide; edits→1ineffective+1effectivegrosscontour; recheck→macrochangevisiblebutnotknownage/anatomycalibration. Primary503/photo403/localrequestsModuleNotFoundError saved, nottoolwideblock. Lesson: specifycoatstructure replacementratherthanmerelysoftening, appliedhere visuallyeffectiveonce, notuniversalproof.


## 20261128T1530Z 15-strix-varia-v8
Fulloutputactuallyviewed. Young cere is pale gray-green with slightcoolcast, difference fromv7 subtle and not color-calibrated, notclaim demonstratedscientificrepair; adultcere/yellowbilltips/darkeyes/bodybars/featheredfeet/support andyoungcavitypose retained. PWL only exploratoryhuevariant/sciencefalse; younghead/bodycurltexture remains unresolved, exactday/featheratlas/geometry/ratio unknown. Evidence→Mikkola explicityounglightbluishgreencere, primarysupp confirmsentrancecontextbutnotcolorpixels. Modification→juvenile-onlyimagegenhueedit; recheck→smallvisiblechange notobjectivecalibration. Avoid overclaimingminutehuevariants as successfulmorphologyrepair; nextneeds independent calibratedreference. PrimaryPDFtext actualread butlocal502; sourcepixelnotclaimed,samepaperdeduplicated. Existingbadtexture entersfuturequeue.


## 20261128T1530Z 12-aegolius-acadicus-v7
Fulloutputactuallyviewed. Rightyoungbothclosedeyelids/headgentlytiltedwithconnectedneck, uprightbody/twofeetstablebranchgrip unchanged; chocolatefulvousbody/creamX/blackbill/formedfreshdarkwing/shorttailretained. Bothadultsorange-yelloweyes/blackbill/featheredfeet/sexsizeandhabitat unchanged. PASS_WITH_LIMITATIONS restingdesignvariantonly/sciencefalse, notfix ofprovenpriorerror/noknownage or species-specificrestbehaviorstudy. Sourcefact→youngformedwingallowed; design→restposekeepssupport; recheck→closedeyes/footcontactsvisible. Preciseday/wingmeasurement/ratio unknown. Lesson: vary youthactiononlywithinconservativecapabilities, avoidautomaticflightfeatherstripping; actualapplicationthisoneimage notuniversalbiologicalvalidation.


## 20261128T1632Z 13-micrathene-whitneyi-v10
ActualfulloutputviewedagainstBowersphoto: youngnowcompactgrayhead/upperbreast atcavity, finepalespeckling/darkerface/lightbrows/graybill/oliveyelloweyes; obvious longneck/chestclosedwoolloops absentinvisibleareas. Youngneckbodycontinuousintohollow, lowerbody/wings/feetconcealedbehindlip notdeletedclaim; no visibleunsupportedappendage. Adultsix? twoadultsfourfeet/cactusgrips retained, exactthreebirds/labels/style. PWL onlyphoto-bounded visibleplumage/posture, notwholefeathersequence/sciencepass; exactage, eye/cerephase, nestform/relativeheight uncalibrated. Patterncouldstilltoo-speckled vsunspottedcrown word: no adult-sizedwhitespots, fineactualphotoflecksnotwhitepolkadots. Problem→v9targetcurlinheritance; evidence→independentdatedspeciesphoto; change→replacewholevisibleyoungstagewithpeekinghead ratherthanrepeatsoften; recheck→macroclosedloopsremoved, unknownappendagesnotinvented. This approachappliedandvisuallyeffectivehereonly, no universalrule thatallnaturaldownmustbestraight. #02/#04 needindependentstagephotos beforefurthermaterialclaim; preserveexistingnegativehistory.


## 20261128T1632Z 16-strix-occidentalis-v8
Fullactualview: rightyoungface morecompact/darkbrown-blackaroundeyes, rim surroundbuffmesoptile, pinkcere/greenbluebill/darkeyes retained; wingformed/tail/twofeetdifferentheightbranchgrips remain, noflightclaim. Adultbody/eyes/bills/feet/scale/oldgrowthscene/ageunknownfooter preserved. PASS_WITH_LIMITATIONS face-directiononly/sciencefalse. Bodylongcurleddown stillunresolved, adultbillgrey-vs-yellowaccountconflict notcorrected, exactage/ratio/naturaltextureunknown. Problem→adultlikebroadpaledisc; evidence→ForsmanTable15+Fig8actualscanview; edit→youngfaceonly; recheck→darkermaskvisible, unable tomeasureareaorcomparecolorfromthresholdedscan. Evidenceaccessupgrade notnewpaper. Lesson: primarytimingtable andphoto supportlimitedface/phasechanges, cannotconvertB&Wscanintocolormicrotexturevalidation orportraitknownage.


## 20261128T1632Z 17-megascops-asio-v9
Fullactuallyviewed: younglowercenterofgravity/slightforwardlean, formerlyraisedwingnowfoldedandformedfeathersretained, bothfeetsecurelywrapsamebranch/tailrestshort, no airborneorlimppose. Adultgray-morphplumage/yelloweyes/olivebill/clawhornbasesblacktips/fouradultgrips/forest/title/ageunknownfooter preserved. PWL supportedposeiterationonly/sciencefalse, notnewproof oldposewrong or exactobservedmovement. Primarytext sayspoorlandingsclinging/climbing thenuprightperch; designedbrace is conservativeinference. Exactday/sexratio/featherdensity/clawcolourunknown. Lesson: choose posturewithsupportedcontacts andrealstagecapabilities, not universal fluffyball/wingstripping; applicationvisuallycoherenthere, no biologicalvalidation claimed.


## 20261128T1632Z 18-megascops-kennicottii-v7
First/secondfullactuallyviewed. Firstgraybodybandsstillknitlooprows→secondedit changedchest/belly toshortoverlapfeathertufts, clearclosedlooprowsmostlyreduced but repetitiveleaflikearrangementandgraybarcontrastnotcalibrated; neck/headraisedwingcurledfibersremain. NEEDS_REVISION/sciencefalse, not claimwholeyoungnaturaltexturepassed. Bothadultdarkbillpaletip/blackhornclaws/yelloweyes/grayfeatherpatterns/size retained; youngformedwing/raisedwing/feetoncavitylip/labels preserved. Evidence→USFSjuvenilebreastbars+Mikkoladensemesoptilebars; edits→2texture/graybarattempts; recheck→colorpatterndirectionpartial, microtextureunresolved withnoindependentyoungphoto. Lesson: textualpatternspecificationcanproduceknit/scaledrows, #13photoreferenceandobservedstage didbetter; requireindependentspeciesstagephoto beforefurtherrepeatingwording. Nevercallloopreductionnewdevelopmentstudy.


## 20261128T1632Z 19-megascops-trichopsis-v8
Fullactuallyviewed: centralyoungbodythreequarterturned/headbacktowardviewer, feetstaggeredsecurebranchgrips, foldedwing/shorttailretained, noflight/float/longnewbarelegs. Adultmaleleft/femalerightbody/eye/bill/feet/colors/sexheight/title/ageunknownpendingfooter/forest preserved. PWL posture-designonly/sciencefalse; bodycurls/strongwingwhitepattern/softpartcolorconflict remainunvalidated/notnewlyapproved. SourcefactCornellwalk/hop/climb supports generalcapability; exactposeisdesigninference, notactualmotionsequence orfledged-daydiagnosis. Problem→genericfrontfacingyoungposemonotony; modification→supportedturn; recheck→contactsandconnectedneckvisible. Lesson: use documentedcapabilitywithoutinventingspecifickinematics; resting/staggeredstillframeisnotproofrunning/hopping/flight. Photoaccessfailedactualerrorsrecorded.


## 20261128T1632Z 20-megascops-clarkii-v8
FulloutputactuallyviewedagainstprimaryPhoto1. Youngnowlowseatedmostlywhitedownroundhead withfewdevelopingwingtips, bellyrestsonmossplatform/feetconcealednotfloating, no adultlengthwing/tail/largehorns. Primarysupportsdownstage/posture/substrate broadly, notexactage/eyephase/remexlength ormillimetriccolor; finecurveddownfibers onbellystillpresent, notcalibratednorclaimallnaturaldownmuststraight. PWL grossposture/downcoverageonly/sciencefalse; nextreviewneedhigherresolutionstageimage forbodymicrotexture. Adultlegs/feet/bills/eyes/sexscale and existingcavityplatform/forest/labels retained; unresolvedbooktarsalextentconflictunchanged. Problem→unboundedplushuprightyoung withvisibleassumedappendages; evidence→actual2017nestphoto+2018fieldtext; edit→source-supportedlowdownnestling/obscuredfeet; recheck→supportedpose/mostlywhitebodyvisible, no flight inferredfromlateremptynest. Lesson: documentedstagepicture canboundwhatisshown andhideunknownappendages, notlicenseinventingdevelopmentdetails. Actualphotoaccessupgrade notnewpaper.


## 20261128T1725Z 21-megascops-choliba-v9
Actual full output viewed against original Fig1D: young crown/neck/chest now shorter separated tufts, large closed cream yarnloops reduced; dark/light mesoptile bars and formed folded wing retained, no adultshaft-streak addition. Fine curly edges and warmer-brown source mismatch remain uncalibrated, PWL local texture-direction only/sciencefalse. Both adults/eye/bill/size/fourgrips and youngtwofloorcontacts/sparsebark/generalizedhollow/text unchanged. Exactstage/youngiris/featherdensity/sexratio/cavityshape unknown. Problem: generic looped mesoptile; evidence: actualprimaryphoto with developedremiges; edit: shorten visible tufts preserving formedwing; recheck: macroloop reduction observed, no claim fine biological match. Lesson applied/visually effective for macrotexture only; compare uncertain material at #02/#04/#18 before generalizing, those not newly fixed.


## 20261128T1725Z 22-gymnasio-nudipes-v7
Full actual output viewed: both adult naked tarsi and toes visibly dullgrayyellow/olivegray instead of pink, scale lines/darkhornclaws/fourbranchgrips retained. Adultplumage/iris/bills/lowalertcorners/size and whole young including uncertainiris/curledplumage/foldedwing/twocontacts unchanged. PASS_WITH_LIMITATIONS adult skin-tone direction only, not exactcolorimetry or allstage match; youngcurl/iris/cavitygeometry unresolved. Evidence guide printed246 vs sourceinstitution barelegs only; no institutionalirisclaim. Problem pinkadultbareparts→localized hue edit→visually effective here. Lesson adultbarepart palette scope cannot validate juvenileeyes; no claim universalgrayyellow acrossowl species, old#20tarsalconflict remains untouched.


## 20261128T1725Z 23-psiloscops-flammeolus-v8
First and second full images actually viewed. First longcreamtufts became dense wavy yarnlines, failed. Second softened/lesscontrast fine lines but curledlinear texture remains on head/chest, not a scientifically supported down match. NEEDS_REVISION/sciencefalse, noclaimmaterialfixed; lowresolutionB&Wsource cannot establish finebarbs/colour. Adults/youngeyes/bill/tinyquilltips/noadultwing/no tail and supportedfloor/twofeet preserved; no flight inferred from sixweekphoto. Problem→inherited wooltemplate; evidence→primaryFig2 estimated/captive; edits→shorten then diffuse; recheck→partialcontrast reduction, unresolvedlinear texture. Lesson text-only negative prompts canretain inherited curl; seek higherresolution species stage photo before repeating. #18/#02/#04 similarly unresolved, not counted repaired. Both actual prompts and attempt1 preserved in run.


## 20261128T1725Z 24-glaucidium-californicum-v7
First/secondfulloutputs viewed. First nearlyblack claws insufficient; second adultproximalclaws modest gray-brownhorn visible against darktips, especiallyleftadultforeclaws; tiny rearclaws remain hardtojudge. PASS_WITH_LIMITATIONS proximalhue-directiononly, notallclaws calibrated; two-thirds prompt was graphic emphasis, NOT measured biologicalratio. Young/itsclaws/formedwings/plaincrown/pose, adultplumage/falseeyes/incomplete-tailbars/toes/branchgrips/text/scene retained. Exactcolorimetry/stage/sexratio/geometryunknown. Problem uniformlyblack→evidence guide grayishhorn darktip→secondlocaledit→modestvisiblebasecontrast, no scientificpass. Lesson explicitmaterialzones can help compared vaguegrayhighlight but effectlimited; do not extrapolate to #25cactorum blackhorn description or othertaxa.


## 20261128T1725Z 26-glaucidium-siju-v8
Both fulloutputs viewed. First adultcentralwhitecheststrip added but extends overly far towardlegs; second restores a few lowerbellybrownstreaks yet centralstrip still visuallylong, especiallyfemale. NEEDS_REVISION extentboundary, notclaimcompletepatternmatch; localunmarkedupperchestdirection improved. Sidebreastbars/sidebellystreaks and juvenileentirestreakedbody/unknowniris/plainmantle/formedwings/twofeet retained; adultsothertraits/branchsupport/titlev8 preserved. Source unmarkedthroat-throughlowerbreast doesnotjustifyunmarkedwholebelly. Problem→centralupperbreastmarking; edit→removeonlystrip, secondrestorelowerbelly; recheck→boundarynotfullyresolved, needs reliable adultfrontalphoto/betterspatialmask evidence. Lesson localizedwhiteareas easilyexpand beyond citedanatomicregion; secondtexteditnotverifiedeffective, cannotgeneralize. Nochange #24or25taxonomy and no juvenilecolorkey claim.


## 20261128T1725Z 27-glaucidium-passerinum-v8
Bothfulloutputs viewed. First youngheadturnleftnaturallyconnectedtoneck, plaincrown/whitebrows/chinretained, formedwings/tail/twogrips unchanged, butprintedtitlev7notv8. Secondtexteditcorrectedv8, poseandadultsretained. PWL pose-design/versionlabelonly/sciencefalse, notproof previouslywrong or exactwildmotion. Actual EGE youngsomeflightability cannot date or verify individualflight; noairbornepose. Unknownyoungiris/featherdensity/sexratio/nestgeometry remain. Problem repetitiverightlookingpose→conservativeheadturn→supportedcontacts visible; accidentalstaleversion→secondedit→v8actuallyvisible. Lesson titleversionmustreadactualpixelsnotonlyfilepath; prior#21/22/23/24noexplicitversiontoken, notinconsistent. No new biologicalrulesvalidated.


## 20261128T1829Z 26-glaucidium-siju-v9
Full actual image viewed against p383 adultphoto. Adultupperbreast sides nowcrossbarred, plaincentralstrip retained, lowerflankstreaks remain; barrows maytoo regular/colorwarm, PWL directiononly not exactfeathermap. Youngwhole/unknowniris/streakedunderparts/formedwings/twogrips, adultsotherparts/fourgrips/near-equalheights/forest unchanged. Titlev9 and correcteduncertaintyfooter legible. CORRECTION: v8NEEDS claim centralwhiteextendsbellynecessarilywrong overrestrictive, bookp383caption/photo supportextension; p382textstopslowerbreast, conflictretained. Priorreviewnotdeleted, no retrospectivewholeapproval. Problem→unilateraltextreading; evidence→actualsamebookphotoandcaption plus secondarynotindependent; edit→lateralupperbars+scopelabel; recheck→localgraphicpattern effective, finepatternunknown. Lesson compare prose/caption/photoplates beforeanatomicboundaryrules; apply to current26, inspectrelatedwhitepatch edits beforegeneralization, noothers newlyclaimedfixed.


## 20261128T1829Z 28-glaucidium-perlatum-v9
Fullactualoutputviewed: adultcerebases subduedbrown/graybrown contrast with yellowhorn distalbill, left clearer/rightsidepartiallyobscured; PWL smallpalette-directiononlynotexactcolorimetry. Entireyounguncertainiris/plainmantle/formedwings/twogrips and adultpearlspots/napeeyes/tails/fourgrips/size/scene retained. Titlev9/footeractualreadable. Problem beakbaseblendedyellow→guidebrowncere→localadultedit→visiblebasecontrast, no scientificwholepass. Juvenileeyesequence/preciseday/subspecies/unresolvedbodymicrotextureunknown; cannotapplyadultcerehue toyoung. SANBIhabitatmatchedbutnotdevelopmentvalidation; noactiveflightpose. Lesson near-neighbourbareparts requireexplicitcere-vs-billmask semantics, visuallylimitedeffectthiscaseonly; #26yellowishgraycere notchangedby #28brownrule.


## 20261128T1829Z 29-glaucidium-capense-v8
Fullactualview: formerlyraisedwingfoldedagainstyoungflank with formedremigesretained/shoulderconnected, body/feet twoforkgrips/shorttailmaintained. PWL supportedrestingpose-designonly, notknownage/mechanism or claimpreviousposturewrong. Adultbarring/whitewingpatches/hornclaws/darktips/eyes/bills/scale/branch/riverineforest unchanged. Titlev8/ageunknown and limitsreadable. Youngcurledsurface/iris/precisefeathermap remainunknown, no materialrepairclaimed. FishpoolFig5 adultmuseumvariation cannotvalidate juvenileflight. Lesson useadulttaxonomicvariation aslimitationonuniversalpatternrule, not redrawallnominatefrom scheffleri ormergecontractualroster; scopeappliedhere, nocompletespecies-sciencevalidation.


## 20261128T1829Z 30-glaucidium-cuculoides-v8
Fullactualimageview: bothadultbaretoessubduedgrayoliveyellowratherthanpinkcream, smallbristles/tarsalborder/clawsandfourgripsretained. Youngwhole/itsfeet/finepalebuffcrownspots/weakmantle/formedwing/eyes/shorttail/twogrips unchanged. Adultplumage/bills/eyes/near-equalheight/forest/cavity retained; v8,ageunknownlabel/uncertaintyfooterreadable. PWL adulttoehuetargetonly, exactcolourstillunmeasured/softpartboundariespartlysmall. HKBWSundatedyoungirisstage summary notactualnewphoto or individualageproof. Problemcreamadulttoes→guidegrayoliveyellow→localedit→visiblehuedirection effective, no juvenilechronologyapproval. Lesson do notuniversalizeplaincrownsfromotherGlaucidium; #30headspots kept, #28plaincrown kept; these preservationchecksactuallyapplied, no new finefeather validation.


## 20261128T1829Z 31-glaucidium-radiatum-v8
Bothactualoutputsviewed: youngthreequarterback/body and headback naturallyconnected, closedformedwings/bartail retained; onegrippingfootclear, otheroccludedbybody/branch notassertbothvisible; belly/foot weight supported nofloat. Palettewarmer and tail/feathermapnotexactphotocalibration, PWL restingorientationonly/sciencefalse. Bothadultbluecere/greenbill/whitecentralbelly/barredflanks/scale/grips/forest unchanged. Firstmissedv8 and scientificpendingfooter, secondtexteditactualv8/bothpendinglinesreadable. Newphotoisexistingindexedsource refreshed, notnew hatchage/sex/flightproof. Lesson two-referenceeditingmaydropversion/footer, requiresseparatepixelcheck; secondeditfixedtextnotbiologicalvalidation. #27priorversionfailure relevant, thisisactualreapplication/verificationoftextcheck.


## 20261128T1829Z 32-glaucidium-castanotum-v8
Bothfulloutputsactuallyviewed: adulttoesnowmutedoliveyellow/graygreen vspriorgold, darkhornclaws/featheredtarsi/fourgripsretained, younggoldtoes/wholeplumage/eyes/bill/formedfoldedwing/twogrips unchanged. PWL adultbaretoehuetargetonly, exactcolornotmeasured, juvenilepalette/age/iristimingunknown. Adultchestnutbacks/blackventralshafts/greenishcere/size/humidforestretained. Firstversionv7stale, secondtexteditv8actualreadable, footerpendingpreserved. Problemadultbrightorange→speciesownolivecitation→localedit→visibledirectioneffective, no generalGlaucidiumrule; #31bluecere nottransferred. Lessonversioncheckrequired even simplelocalizededits, #31/#27samefailurepattern actualreappliedcheck fixedhere. No new stageorwhole-scienceapproval.


## 20261128T1929Z 33-taenioptynx-brodiei-v8
First/secondfulloutputsactuallyviewed. Firstadultcereoverexpandedroundedmask; secondreducessize/swelling, smallgraygreenpatchatbillbase/featheredge, distalgreenishyellowbill/nostrils retained. PWL localsmallhue/shape-recoveryonly, hueareaunmeasurednotfullscientificmatch. Adultsotherplumage/collar/falseeyes/feet/scale and wholeformedjuvenile/lessmarkedheadback/fullygrownwings/tail/twogrips/studyreference56dayslabel retained. Titlev8 and Taiwanindividualunknownfooterreadable. Primaryauthorlab503/webtimeout no Fig3pixelclaim, RGoriginaltextread preservesageaxis/conflict. Lesson paletteeditcanexpandbarepartshape; anatomyextentmustbecheckedbeforePWL. Secondedit visuallyreducedartifacthere, notproofscientificceregeometryorchronologyvalidated; previous31/28barepartareasnotnewlyrepairedthiscycle.


## 20261128T1929Z 34-glaucidium-hardyi-v8
Actual output visually inspected against v7, Mikkola printed390 and Deville printed24 Figs1/4/5. Adults' mantles now less orange, warm earth-brown/grey-head contrast improved; some warm stylized hue remains and no calibrated color match is claimed. Yellow iris, yellowish-horn bills, golden toes/darker horn claws, broken tail spots, nape eyes and two branch grips retained. Juvenile plain crown remains inside cavity with feet/wings concealed; age/sex/flight unknown explicitly footered. No female-larger or sex-plumage rule. Issue→evidence→local desaturation→actual viewed improvement; no need for second edit, no claim all earlier versions corrected. Lesson applied here: compare morph-specific head/back contrast while avoiding recoloring entire bird; outcome limited to concept palette. PWL, scientifically_verified=false; independent expert review still needed. Reused2/new0/corrected0 source records.


## 20261128T1929Z 35-glaucidium-jardinii-v8
Actual image visually viewed. Left exposed flank's black parallel streaks softened into brown irregular mottling/interrupted marks; white underlying abdomen retained. Right female's prior plain central belly/mild flank preserved. Both yellow adult irises, horn-yellow bills, bristled toes/dark claws, nape eyes and separated pale tail webspots retained. Juvenile plain crown/muted iris/formed folded wings/two-foot rim support remain; exact age/iris/flight and depicted nest geometry not verified, footer now explicit. No sex-linked pattern inference. Local pattern edit PASS_WITH_LIMITATIONS, scientific false. Problem→primary printed24 plus guide395→left-only edit→actual comparison improved. Lesson: previous unilateral female fix left corresponding male issue; check both adults independently rather than assume role differences. Applied #35 only; #36 primary diagnosis explicitly stronger flank streaking, so do not propagate blanket flank-softening. Fresh externalPDF web403 recovered with direct download. Reused3,new0,corrected0.


## 20261128T1929Z 36-glaucidium-bolivianum-v8
Actual first and second imagegen outputs viewed. Candidate1 incorrectly kept v7 and rendered exposed female bill overly dark olive, so persisted as attempt1 and edited again. Final title v8; bill/cere lighter yellow-green and confined more closely to slim bill base, no broad green facial mask. Residual stylized green saturation is not calibrated to a living individual; PWL rather than scientific pass. Left adult bill largely occluded by pose, no verification of hidden surface. All three golden/muted current irises and juvenile orange-yellow bill preserved; no unverified age-color extrapolation. Juvenile plain grey crown/formed wings/two-foot fork grip, adult stronger flank streaks and morph-specific tail patches retained visually, no new exact spot-count/flight certification. Morph choices not sex-linked footer intact. Primary36–37 and guide396 agree greenish-yellow adult bill/cere. Reused3/new0/corrected0. Lesson: color-only edit can alter perceived cere footprint and miss version text; inspect geometry and title separately. #33 earlier cere failure reviewed this invocation and repaired, #36 now applies same narrow-boundary rule; not demonstrated universal prevention because first attempt still failed. Scientific false; expert calibration remains.


## 20261128T1929Z 37-glaucidium-peruanum-v9
Actual output viewed alongside v8, guide printed398 actual adult photograph and Perrocheau juvenile800x533 pixels. Adult upperparts darker earth-brown with reduced orange-tan; white spots/nape eyes/strong streaked underparts retained, selected brown morph more consistent with its tail rule. Hue/style not quantitatively calibrated. Grey juvenile's formed marked wing/tail, sparse flecks/yellow visible iris and branch support retained; no hatchling replacement, flight/sex/age unknown and not a documented family. Adult branch grips/yellow toes/dark claws retained, no nest/eggs added. Title v9 correct. Local palette change PWL, scientific false. Issue→guide brown morph photo + primary57–59→adult-only edit→visual improvement. Lesson applied: select morph and its tail rules together, avoid adult palette corrections bleeding into different-stage/color juvenile. Only #37 verified in this application; no claim all previous versions fixed. New0/reuse3/corrected0; direct webimage failure recovered by download/view.


## 20261128T1929Z 38-glaucidium-nana-v8
Actual output visually compared with v7 and guide printed400 photographed adult. Adult visible eye apertures smaller with more surrounding feathering; golden irises/round pupils retained. Middle adult alert expression slightly stronger; no exact natural head-eye ratio measured, so local proportion improvement PWL not scientific approval. Juvenile yellow eyes/plain crown/soft weakly marked plumage/short folded wings and crouched branch support retained. Adult thin longitudinal crown streaks/nape eyes/slender greenish-yellow bills/yellow toes/dark claws and thin rufous shaft-reaching tailbars retained, including longer female outline. No photo proves this trio a family or gives individual juvenile age/flight; footer still explicit. Issue→guide relative small-eye adult/photo→adult-only moderate edit→actual view improved, rule is species/stage-specific. Do not shrink all pygmy-owl eyes or juvenile eyes. Other prior versions not claimed corrected. Fresh external primary Table1/field nestbody read; reused3/new0/corrected0; sourcefacts vs eye-size design inference separate.


## 20261128T2028Z 39-glaucidium-griseiceps-v8
Actually viewed final full output vs v7: adult crown large white pearls reduced to much smaller subdued flecks, head slightly greyer than warm plain back; some hindcrown speckling allowed by guide. Yellow adult eyes/slim hornbill/nape eyes/tailbars/feathered tarsi/bare toes and branch grips retained. Wet-ground juvenile mottled head/plain back/waterdroplets/clumped wings/hidden tail/dark uncertain iris/ground feet-body support retained, no fall or flight certainty. Titlev8/footer accurate. Local crown-pattern PWL; colour uncalibrated, scientific false. Issue→guide387+primary ElPaujil body93/Fig1caption→adult-only fineflecks→actual viewed improvement. Lesson tiny spot scale is species-specific and cannot erase juvenile photographed mottling; no all-pygmy plain crown rule. Reused2,new0.


## 20261128T2028Z 40-glaucidium-nubicola-v8
Actual output viewed: middle adult small darkbrown central lowerthroat patch now separates whitechin/white centralchest without full collar. White sides, dark valid abdominal streaks/plainback/boldwingmarks/napeeyes/largeyelloweyes/greenyellowbill/featheredtarsi/baretoegrips retained; left hidden throat not certified. Juvenile unchanged explicitly provisional, age/iris/flight/plumage not verified. Adult local correction PWL but full trio NEEDS_REVISION pending young evidence, scientific false. Primary307/variation309 differentiated PALE flankspot absence from dark abdominal streaks; avoided false blanket erasure. BHL2006 retry403; feeding2022 secondary does not prove perch. Lesson: negative pattern statements must preserve color/region qualifier. No scientific approval or new species. Reused3/new0.


## 20261128T2028Z 41-glaucidium-cobanense-v8
Actual first and second outputs viewed against BSG juvenile originalpixels and guide380. First corrected iris but retained brightcrownflecks; attempt1 persisted, second removed discrete uppercrown spots while retaining forehead mottling, yellow irises/blackpupils/formed foldedwing/softbody/twofoot cavityfloor support. Age/flight unknown/notdocumentedfamily. Actualphoto yellowiris is individual stage support, not universal chronology; former unverified browniris not treated as fact. Adult rufous wing brightspots unchanged and separately NEEDS_REVISION; local youngfix PWL/fulltrio pending. Morphsnotsexlinked/near-equal adults/featheredtarsi/baretoes and generalizedcavity labels retained. Lesson sourcespixels can resolve a selected iris option; do not copy adult eyes into all young. No back-propagation to42/39 lacking same-photo evidence. New0/reuse2,evidence boundary update1; direct BSG recovered afterwebfailure, no sourcephoto archived.
Archive recovery: REVIEWED commit succeeded but first ref read returned old head (readback mismatch). Fresh ref and commit parent/message recovered own commit 8b8431a39528dece8601f14b3eddb2ad085e80a4; no external concurrent write detected, no image regeneration.


## 20261128T2028Z 42-athene-brama-v8
Actual full output viewed: both adult white tailbars distinctly narrowed, darkbars wider, conspicuouswhitetip retained; no spot-row substitution or taillength change. Crownwhite spots/scalybarredunderparts/goldenadultirises/greenhornbill/duskycere/featheredtarsi/bristledtoes/darkclaws and branchgrips retained. Mesoptile plaincrown/duskysoftbody/brownunverifiediris/compactformedwings/twofoot+belly cavityfloor support remain; exactage/iris/flight unknown. Titlev8 accurate, no fixed sexratio. Guide436 narrowbar diagnosis applied onlyadulttail, photo/measurement chronology not inferred. Fresh original Pande2011 body77–78 recovered via samearticlemirror afterPMCchallenge; samepublicationnotnewsource. Lesson maintain narrow subterminal bars separately from broader terminal tip, and do not merge mature flight growth with exact mesoptileplumage. New0/reuse3/access record correction1. Local PWL/scientificfalse.


## 20261128T2028Z 43-athene-blewitti-v8
Actual full image viewed: bothadult lower bodies sit closer to branch, formerly long slim white exposed legshafts now shorter/heavier appearance and partly bellyfeathercovered, connected to originalfeet. Long distinct toes remain white upperfeathered with dirtyyellow terminalskin/soles and heavy darkclaws; no fusedboots. Adultbodyfullness/feathercontour changed slightly, not pixel-exact preservation; no calibrated leglength or sexsize ratio. Yelloweyes/slimyellowbill/plaincrown/solidbrownupperbreast/whitecentre/broadflankbars retained. Youngdependent yellowishiris/darksoftblotches/compactwing/shorttail/cavitysupport retained, no hatchling orfirstflightclaim. Primary43 shortlegs vslongtoes applied region-specifically, local PWL/scientificfalse. Originalavibirds410 recovered samepaper atpublisherbirdconservationmirror; Jathar54–55 originalbody reread. New0/reuse3/accesscorrection1. Lesson toe-feather repair alone can leave a different proximal-leg proportional error, check these separately; cannot generalize correction to naturally long-legged owls.


## 20261128T2028Z 44-strix-uralensis-v8
Actual v7,firstedit,secondedit full outputs viewed against NEW primary Bekmansurov2014 p55 Fig3B/E actual pixels. Firstedit retained long loop/hairlike feather texture; attempt1 persisted. Secondedit reduced a few protruding strands but repeated shoulder/body curled clusters still clearly remain, unlike more diffuse/flat mottled soft down in source E. TEXTURE GATE FAILED; NEEDS_REVISION, not scientific pass or completed anatomical repair. Adultsmoothdiscs/darkeyes/pinkrims/yellowbills/longbarredtails/featheredlegs/yellowbrownclawbases unchanged visually; juvenile darkeyes/face/bill/formedfoldedwing/shorttail/body+feet branchsupport retained, noexactage/flight inference. Lesson: same-image negative curl instructions twice failed to replace underlying curled clusters; mark failure, nextpriority consider rebuilding only juvenile from newly read source-stage reference rather than repeating generic softening. Not claimed effective. #18/#23 historical similar material issues are still open, not back-fixed by this trial. Commonsfile metadata read/original403 means noadoptedpixels; primary20.8MB webrejected then directPDF succeeded and photos actuallyviewed. New1verifiedprimary/reuse2, no thirdpartyfullPDF/photos archived.


## 20261128T2127Z 44-strix-uralensis-v9
Actual v9 final view after second imagegen edit: decorative curly ringlets strongly reduced; broad grey/taupe painted horizontal masses now dominate head/breast/wing. This is NOT a demonstrated scientific match: the broad regular body banding is stronger than low-resolution Fig3E can substantiate and surface is stylistically flatter. Status NEEDS_REVISION, not science approved. Adult eyes/bills/discs/long barred tails and feathered feet visually retained; illustrative female height is not a proven sex ratio. Juvenile dark eyes/yellow bill, compact folded wing, two supported feet and body placement retained; young age/subspecies/flight unknown. Nest cavity/birch forest illustrative, primary box photo not copied into scene; box-provided sawdust not generalized. Problem–evidence–change–recheck: prior generic prompts failed; first reference-guided edit also left loops; second low-detail regional repaint removed loops but introduced over-regular banding. Rule candidate: explicitly constrain spatial frequency and irregular low-contrast mottling together, not texture removal alone; tested negative for full fidelity. Carry #44v9 irregular mottling correction forward; no automatic back-approval of earlier versions. Source reuse3/new0; all original variants preserved. Full prompts and attempt1 original saved in run.


## 20261128T2127Z 41-glaucidium-cobanense-v9
Actual v9 inspection: centre rufous adult crown/upperwing now near-plain chestnut; large bright white wing ovals removed, narrow subdued pale-rufous/dark-edged flight-feather bars visible. Local adult morph correction PASS_WITH_LIMITATIONS, no further visible targeted error requiring second edit. Left brown morph and right older young retain their separate markings, yellow irises, compact formed wing/tail; juvenile grey mostly plain crown/forehead mottling preserved. Adults yellow eyes/yellowish-horn bills, feathered tarsi to bare yellow toes/dark claws and branch grips retained; centre pale central underparts retained. Cavity-floor support stays natural; environment highland pine/oak/bromeliad design, precise nest undocumented. Adult morphs not sex-linked; size no measurements; young age/sex/flight unknown. Problem–evidence–change–recheck: blanket bright-spot plumage on rufous morph contradicted printed380 and frontal source photo; targeted adult-only recoloring removed it while retaining brown morph/young boundaries. Rule applied and locally effective once: scope pale-mark edits to adult morph and feather tract, never apply to every age or morph. Backcheck v8 remains superseded on this issue, no automatic historical scientific approval. Source new0/reuse2, one evidence-boundary application, scientific_verified false.


## 20261128T2127Z 45-strix-seloputo-v8
Actual v8 whole-image review: both adult ventral narrow bars visibly changed from cinnamon to sooty black/black-brown, cream bands broader; orangebuff faces, coffee-brown white-spotted upperparts retained. Local diagnostic-colour correction PASS_WITH_LIMITATIONS; not spectrally calibrated or full scientific approval. Darkbrown eyes/dark bills, feathered legs/toe backs and exposed olive-grey toes/claws/branch grips retained. Right juvenile unchanged: downy body, emerging feathers, compact supported balance-wing pose, both feet contact broad branch, no floating flight. Source23Feb observed stage is reference date not measured drawing hatchage;25Feb shortflight caption not erased, flight onset exactunknown. Adult near-equal scale remains design without sex ratio. Park habitat and branch illustration not exactnest. Problem–evidence–change–recheck: warm palette washed blackbars into orange; adult-ventral-tract-only neutraldark recoloring restored contrast without recolouring young. Candidate rule applied once and locally effective, not a cross-species validated law. Backcheck priorv7 colourissue now superseded; #44 broad juvenile banding not blessed by this adult rule. New0/reused3 stable sources. Scientific_verified false.


## 20261128T2127Z 46-strix-ocellata-v8
Actual v8 view: adult pale reddishbuff toe-back feathers extend farther over proximal/middle digits; distal brownish-flesh sections and blackish claws remain separate, branch grips intact, no fusedboot. Exact feather extent not quantitatively calibrated, local PASS_WITH_LIMITATIONS only. Darkbrown irises/coral lids/hornblack bill and mottled body remain; near-equal design no sexsize measured. Young unchanged: fine-barred whiter crown/mesoptile, short formed foldedwing/tail, foot on cavitylip and foot onbranch naturally support step, ageunmeasured/sample34–36days separate, flightageunknown. Openfarmland/mango-tamarind topcavity/no addedstickbed retained. Primary Ela factfile supplies adult toe-cover statement; skin-colour specialist passage not misread as nakedtoes. New0/reuse4; PDF locator corrected singlepage→2PDFpages of six citationpanels. FirstnativePDFGET406 recovered withUA; actualpixels viewed thereafter. Rule skincolour versus toe-feather-cover checked independently applied once locally effective; no transfertoyoung or#41bare-toe species. Historical #46v7 now superseded for adult dorsalcover, no automatic scientific approval.


## 20261128T2127Z 47-strix-leptogrammica-v14
Actual v14 view: adult visible iris rings now deep darkbrown/nearblack in shadow rather than ambergold, black pupils and smallcatchlights remain; local adult iris-tone correction PASS_WITH_LIMITATIONS, not spectral proof. Juvenile face/iris left untouched because age/region unverified; no transferHK whitechick/nestfern into existing SriLankan cavity scene. Greenishhornbills/bluegreycere, upperbarredwings/throatband, toe-base feathers/distalbarejoint/claws and naturalperches/cavityfloor support retained. Male/female sizes on differingperches not measured ratio; all age/regionaltransfer/toeextent warnings remain. New institutional fieldsource BROW-KFBG-BREED-2026 actualbody/photos provides specific ticehursti estimatedage/fern-nest evidence; published29May2026, not guessed2025. Existingv13 iris tonewasoverwarm vs guide darkbrown; scopediris edit effectiveonce without editing face feather mask. General lesson warm scene can leave diagnostic irisneutral; do not extendcolourruleto#41yellowiris or youngunknown. Priorv13 issue supersededlocally only. Source new1/reused2, rawphotoscopyright retained atoriginalURLs, nofullarticlecopied. Scientificfalse, juvenile/hatch/flight/populations not fullycalibrated.


## 20261128T2127Z 48-strix-nivicolum-v8
Actual v8 view: narrow muted pink adult upper/lower eyelid rims now distinct immediately beside darkbrown iris; no broad coral spectacles, no pinkfeathers. Juvenile lids/iris/bill retained; pinkrule not extended to young. Adult muted yellowgreenhornbills, face/ventralcrossmarks/featheredtoes/darkclaws and all3 natural supports maintained. Local adult eyelid correction PASS_WITH_LIMITATIONS; width/hue stylized not measured. Adult sexsize notcalibrated; juvenile curly down/stage/age and flight remain unverified, museum palejuvenile vs broadguideheavybar conflicts stillopen. Taiwan concept label and pendingfooter legible; no fullscientificapproval. Problem–evidence–change–recheck: v7 brown indistinctlid vs TaiwanBirds/TaiEOL2013 finepink account +guide329; adult-only thinpink edit effectiveonce. NationalParkpage derives fromTaiEOL—not independentnew source. New0/reuse3 stable records; existingbillcorrection not re-counted. Backcheckv7 supersededforlid only, earlierclaims not automaticallyvalidated. Scientific_verified false.


## 20261128T2231Z 44-strix-uralensis-v10
Actual v10 view: body horizontal rows slightly interrupted but broad alternating pattern remains; fine looping outlines have reappeared. NOT a validated mesoptile match. Adults darkeyes/yellowhornbill/longbarredtails and feathered feet preserved; rightyoung foldedwing, darkeyes, yellowbill, twofeet branch support retained, age/flight/region unknown. Reference-guided lowcontrast interruption failed to remove both pattern regularity and loops simultaneously. NEEDS_REVISION, sciencefalse. v9 preserved; rule hypothesis tested ineffective, do not claim local improvement scientifically. Carry forward and avoid another identical softening recipe. New0/reuse3; primary lowresolution limitation retained.


## 20261128T2231Z 49-strix-woodfordii-v8
Actual v8: concentric fine darkgray-brown arcs now visible on adult discs; more graphic than source prose, density/colour not quantitative. Pink barelid/dark iris/yellowbill/dark feather eyezones preserved; no juvenile edit. Adultfeet barehorn toes/grey-brownclaws/branchgrips, supportedolderyoung formedwing/down and unknownageflight preserved. Local PASS_WITH_LIMITATIONS, sciencefalse; no sexheight rule. Source discbar hypothesis applied locally, visibility confirmed but not independently measured fidelity. v7 retained; do not propagate facebars to all Strix oryoung. Rule distinguishes discfeatherbars from eyelid/pupil, backcheck v7 plainface superseded only.


## 20261128T2231Z 50-strix-virgata-v7
Actualv7 adultunderpartground noticeably cream/paledullyellow rather thangold, darkbrownverticalstreaks remain, no ventralbars introduced. Eye/brow/whiskers/cere/bill/white scapularrow preserved; baretoes/palehornclaws and grip preserved. Youngpinkbill/whiteface/down/shortformedwing/cavityfloorfeetbelly supportunchanged. Selectedlightmorph colourground correction PWL, not calibratedcolour or allmorphrule. Guatemala-to-Colombia sexsize boundary remains, unknownyoungageflight/scientificfalse. New0/reuse3; problemwarmgold→sourcepaleground→adultonlydesaturate→actualeffective. Backcheckv6 supersededonlythisscope; not transfer#45blackbars or#49facearcs tothisspecies.


## 20261128T2231Z 51-strix-rufipes-v9
Actualv9 labelAGEUNMEASURED andsourceinferencefooter legible; <=oneweek withdrawnfromdrawnindividual. Threebirds anatomy/plumage, rufousfeatheredfeet/darkeyes/yellowbill/adultmorphs, white-downyoung/peckwallpose/noadultflightfeathers/twofeetbellysupport/cupwooddebris visuallyretained. This is evidenceannotation PWL only, not biologicaltexturefix; exactyoungage/actions/featherfaithfulness/flight stillunknown. Primary173explicitcrossStrixinference preservedas sourcefact, not universalage. New0/reuse2, sourceboundarycorrection1. Rule sourceagevsillustrationage separate appliedandreadable, notfullscienceapproval orcolour-sexdiagnosis. v8 preserved.


## 20261128T2231Z 52-strix-hylophila-v9
Actualv9 juvenile innerfacialring stripes reduced to broken speckles/mottling, paleouteredge/darkeyes/bill/crown retained. Bodyfinebars and formedfoldedwing, foot/bellyshelterfloor contact retained; bothadultdiscpatterns/narrowtailbars/whitebelly/baretoes-grips unchanged. Local PWL, exactstage/facialdensity/ageflight andnestarchitecture unverified; noall-faceedge removal. Guide337lackconcentriclines interpretedwithrealVeríssimo2015youngphoto softinterior pluspaleouteredge. Same sourcephotopixels reread notnewpublication. Rule anatomicaltract-specific negativepattern appliedlocally effective, #49adultconcentriclines do nottransfer here. v8 historical preserved, sciencefalse.


## 20261128T2231Z 53-strix-nebulosa-v6
Actualv6 bothadultchinpatches nowblackishclear betweenwhitejowls, remain small notlargeblackbib. Yelloweyes/ivorybill/faceconcentricrings/whitecommas, grayfeatheredfeet/shortweakclaws/support retained. Youngbill/claw/wing leaningbranchsupport unchanged, unknownageirisflight/sexsizewarning and inferredsexroles readable; overallcurlyarttexture NOTsciencepassed. Localchincontrast PWL, no quantitativepatcharea/colour. NewGGO-BECK-WINTER-2000-SURVEY actualPDFprinted6 identification corroborates narrowblackpatch; source regionalnotglobalagekey. New1/reuse2, same#08 speciesnotnewcount. Hypothesisboundedcontrastpatch visuallyeffectiveonce; do not blackenallowlchins or transferadultpatchtoyoung. Oldv5 preserved.


## 20261128T2326Z 44-strix-uralensis-v11
Actualv11 wholejuvenile reconstruction changed posture to upright, broad bodyzebrabands removed; fine outlinedwool/ringlets persist throughout torso, silhouette renderedveryelongated vsreference, so NEEDS_REVISION notscientificallyfaithful. Bothfeet broadbranchgrips andcompactformedfoldedwing/darkeyes/yellowbill supported, noflight; adults unchanged categoricaleyes/disc/bill/tail/footfeatures. Exactage/sex/subspecies/poseproportionsunknown; do nottreatheight asdevelopmentmeasure. New0/reuse3. Problempriorpixeltexturecopy→referenceguidednewuprighttorso→actualposechanged butloopprior persists. Hypothesis failed forfullfidelity; no claim full-region regeneration solvedtexture. Preservev10; postponeidenticalrecipe, seekreference/representation evidence beforefurtherattempt. Sciencefalse.


## 20261128T2326Z 54-bubo-africanus-v7
Actualv7 adultdisc finebrokenbrown marksvisible, blacklid/yellowiris/blackbill/darkruff intact, no pinklid. Whitechin/plainlowerbelly/upperchestflankbars/scapularpatches/tufts preserved; bothadultfeatheredtoes/darkclawrockgrips and youngformedwing/body-rocktwofeet support retained. Youngageflight/wingprecision stillunknown, no stageclaimorsexheightcalibration. LocalPWL only finefacemark visibility not measuredspeciesfidelity. New0/reuse2. Separate facialfeatherbars/barelid/iris constraints appliedonce visuallyeffective; do notpropagate toallage/species. Historicalv6retained/sciencefalse.


## 20261128T2326Z 55-bubo-lacteus-v8
Actualv8 adultdistaljoints visiblebare/scalygray-brown horn, proximalfeathersremain, blacktippeddarkclaws/separateddigits/branchgrips intact. Exposedskinwarmlylit notquantitativelygraycalibrated, coverextentunmeasured; localPWL only. Adultcreambill/bluecere/pinkupperlid/darkiris andbodyretained; youngbluegraybill/whitelegs/softfinebarredmesoptile/shortformedwing/bellyfeetsupportednest unchanged. AgeunmeasuredvsBrownstudyreference legible, nojuvenilefootruletransfer. New0/reuse2, originalBrownnotfreshread; partialadultcoveragefact vsrenderedextentdesign separate. v7 preserved; #54nearlyfulltoeplumage notgeneralizedto#55. Sciencefalse.


## 20261128T2326Z 56-bubo-virginianus-v6
实际查看v6：胸腹小环状毛线纹减少，改为长羽丝/波浪状羽簇，但依然过度条理、像蕨叶/长毛，未达到原始照片弥散柔绒；仍需修正，不标科学通过。两成人黄眼/灰喙/耳簇/喉白与足羽、双足抓枝保留；幼鸟形成的闭合横斑翼、短尾、黄眼、两足支撑与静止姿态保留，未凭空画新生翼/飞行。低对比腹横斑未明显实现，头及肩仍有环绒。问题—证据—修改—复查：IOC第14页显示羽丝弥散，限制胸腹局部编辑改善环纹但产生过长规律羽簇，提示纯负面去卷不保证真实结构；以后需比较短散羽片与明确局部遮罩，当前未验证。#44同类问题本轮已实际回查并失败归档，不重复计成功。性别/精确年龄/飞行/亚种及绝对体型仍未知；已归档概念修订，科学待修正。


## 20261128T2326Z 57-bubo-nipalensis-v9
实际查看v9与v8：左右成年爪近端由冷深灰转为暗褐角质色，末端保持深黑灰，足趾仍暗黄灰、足羽止趾基、双足树叉支撑可见；改色幅度局部而非整足变黄。成年淡盘无粗黑ruff/黄喙/暗眼/长水平耳簇、V形胸斑与幼鸟全部原有特征保留。局部PASS_WITH_LIMITATIONS，科学false。幼鸟暖棕眼与书中蓝黑描述、实际年龄/性别/首次飞行仍未知，未标已解决。问题—证据—修改—复查：书中成人角质爪深尖与v8全灰爪有差距，局部近端改色后可见暗尖分区；定量色标和野外光照未验证。不能迁移成所有猫头鹰爪均褐；本轮回查#54已按本种黑爪保留，不受该规则影响。新0复用2。


## 20261128T2326Z 58-ketupa-coromanda-v9
实际查看v9：幼鸟头/颈从暖橙变成较冷的脏灰褐，与红褐身体有区别，黄眼/蓝灰喙/小耳羽、已形成的闭合翼、两足迈枝支撑与年龄未测页脚保留。成年蓝灰喙浅角色尖/黄眼/条横纹、脚和旧枝巢、水体林田背景保留。头色局部PASS_WITH_LIMITATIONS；整张仍有幼鸟夸张卷绒/毛线圈，不称全图科学通过并列待修正。图73实际照片只能定性支持该阶段，光照没有色标，精确灰度/亚种/日龄/性别/首飞未知。经验：颜色局部修订可被实际看见，不证明结构正确；#44和#56本轮同类卷绒修订未解决，下一轮优先研究局部短散羽/更明确结构参考，不能无限重复去卷负面提示。本次头色改动不迁移给#57浅黄幼鸟。新0复用2。


## 20261129T0027Z 44-strix-uralensis-v12
本轮两次实际生成并查看。初编躯干较v11明显短/圆紧凑，但仍大量亮卷圈；attempt1原图先持久归档后二编。二编减少胸腹卷线高光对比、上胸更朦胧，但腹侧仍见细闭环/毛线，参考Fig3E羽面未达到，不标科学通过；NEEDS_REVISION。成年面盘/深眼黄喙/长尾/羽足不变，右幼鸟无耳簇/深眼黄喙、闭合形成翼/短尾/双足抓枝支撑及未定年龄飞行标签保留。问题—证据—修改—复查：原照片紧凑轮廓→缩短拉长躯干成功于设计；降低体内线描二编仅对比减弱，结构无独立验证，不能说去卷方法有效。以更低细节画法也可能保留旧纹先验，暂不继续同提示。实际回看上轮#56/#58记录同类卷绒未解，此次未改它们不计修订。日龄/比例/亚种/性别/飞行仍未知。新0复用3，图鉴实际350、原论文摘要与照片实查，来源与设计推断分开。


## 20261129T0027Z 59-ketupa-zeylonensis-v8
实看v8：两成年爪近端有角质棕褐、末端暗褐，保持钩形/趾数/抓枝；裸黄灰腿趾仍裸无羽。成年绿灰喙黄眼/横耳羽/纵轴纹与细波交叉斑保持；中幼鸟全貌/形成翼/较短耳羽/张嘴和双足步态支撑不变。局部PWL，非物种精确光谱色标/全图科学通过。证据horn-brown→限定成年爪改色→可见近端暖褐，形态与色度仍定性。已有巢位是情景推断而非唯一野巢，幼鸟精确羽龄/飞行、成年尺度分性别未测。新0复用2。回查#60 guide灰角色爪不同，不能把#59棕爪迁移全渔鸮；#54黑爪同样保留。


## 20261129T0027Z 60-ketupa-flavipes-v8
实际v8两成年眼先/小额区显露暖白，头顶橙褐未漂白，喉白/蓝暗喙黄眼/横耳羽和纵轴纹保留，未新增交叉腹纹。幼鸟形态/闭合形成翼/两足与巢缘支撑未变；AGE UNMEASURED/NEST SUPPORTED及来源约40天与画中飞行未核实页脚可读。局部PWL，白区宽度未测不称完全科学通过。证据—图鉴302及台博眼先白→限定小羽区编辑→可见增白；机构40日龄估计→图中归因文字而非定龄→检查文字落实。source访问范围恢复1（SPNP真实正文），新增0复用3；未看实时直播，不称连续羽序观测。仍未知精确羽序/飞行/分性别比例及洞巢与所引活树Y巢情景差异。规则回查#59不白额特征不能迁移，已按#59保留橙额；本种局部白色不作为全部鱼鸮通用。


## 20261129T0027Z 61-ketupa-ketupu-v7
实看v7两成人喙基上方小白新月/眉基相接更可见，宽度仍较小、受光线影响，不是白面盘；暖棕无纹脸/黄眼黑睑/黑喙/侧向耳簇与下腹淡纹保持。小白绒幼鸟腹部低伏蕨丛天然支撑、无成熟展开翼/尾，与成人裸腿足抓枝均保留；科学待定页脚落实。局部PWL（辨识羽区显露，精确宽度未校准），非全图科学通过。来源—小白新月描述→限定成鸟编辑→实际微小白色区域可见，但不能自称准确重现印度原个体/新加坡性差；成年性别比例、幼鸟准确年龄/虹膜时序/首飞、巢材料细节仍未知。BESG直接open等待验证墙已记录，原文历史复用；新0复用3。#60眼先白与#61喙上新月不是同一解剖范围，未向#59额部泛化。


## 20261129T0027Z 62-ketupa-sumatrana-v8
实际查看v8：两成年足踝近端增加薄短浅羽缘，盖到趾基附近，多数趾仍裸鳞黄灰、暗角色爪/抓枝不变；没有做成全羽毛靴。羽缘覆盖长度/真实羽区未定量，仅局部PWL。灰白面盘无加粗ruff/暗眼黄喙/水平长耳羽/上胸横带下腹箭斑维持。中央幼鸟理羽姿态/足与盆土支撑/闭合短翼不变；AGE UNMEASURED及来源估27天/飞行未知页脚可读。科学false，幼鸟规则卷绒/精确羽龄仍待校准，不因成人足改正确就认为幼鸟通过。新0复用3，Foley直接open超时只历史证据复用。问题成年裸踝→按图鉴羽到趾基局部编辑→实际薄羽增加，覆盖程度仍需实照；回查本轮#59/#61裸跗不受此规则影响。


## 20261129T0027Z 63-scotopelia-peli-v7
实看v7：左右成年肩羽出现少量不连续淡乳白/浅黄白小斑，未连成大白肩带，其余姜褐上体/下腹离散轴端斑、翼尾横斑保留。圆头无耳簇/暗眼黑喙灰蜡膜/裸草黄腿足/灰角色暗尖爪和抓枝保留。中幼鸟全部原浅绒/闭合翼/两足腹在树叉支撑保留；幼鸟绒纹仍需精确羽序校准，不用成年局部改色推出全图通过。局部PWL，仅少量浅肩羽显露/对比方向；白斑数量/面积/个体变异没有定量标尺，精确日龄/首飞/分性别比例未知。问题v6成人肩羽不显淡斑→图鉴304说somebuffwhite，限定局部→实际散斑出现；这是该种可选表型，不说全种每鸟必同样斑位。新0复用2，原机构正文Identification/Ecology实际读取；回查#59不把浅斑扩为所有渔鸮连续肩带。


## 20261129T0128Z 56-bubo-virginianus-v7
实际查看v7与v6：幼鸟胸腹长蕨叶状轮廓减少，绒羽变细且对比低，但腹部仍有规则下垂细丝/小弧环，并未达到p14真实照片的弥散羽面；NEEDS_REVISION。形成的闭合横斑翼/短尾、黄眼灰喙小耳羽和两足抓斜枝保持，成年眼/喙/条纹/白喉/足羽及尺寸保留，科学待定标签不变。问题—证据—改动—复查：原照弥散绒→整体短散羽片表征→细丝减弱而旧轮廓先验残留，策略未证明解决，停止同配方重复。#44/#58最近负例记录回查，未实际改它们不计成果；本轮不是原照片精确48日龄重现。年龄/性别/亚种/首飞/比例/羽序未知。新0复用2，原图鉴页262和IOC页1/14/像素实际读看。


## 20261129T0128Z 64-tyto-glaucops-v7
实际查看v7：成人眼下缘极淡棕洗色可见但幅度微小，灰心脸和橙褐边未变暖面罩，暗眼/原喙/细纹上体/箭斑下体/灰褐趾抓枝保留。幼鸟残绒/形成闭翼/较短尾与双足松枝支撑完整；Older juvenile age unknown与科学待定页脚清楚。局部PWL，仅小羽区色调+证据标签；色度/喙色冲突/年龄/飞行/比例未解。Curti2018原文恢复说明具体巢位已知，OwlPages未知繁殖为过宽旧概括，适用范围澄清1/访问恢复1，无新出版物。不能把2017棕榈叶乞食事件当本图松林鸟年龄/巢位证据，未画掌巢也不称首次飞行。新0复用3；#56绒纹规则不迁移成年脸，未对比不声称幼鸟科学改善。


## 20261129T0128Z 65-tyto-soumagnei-v7
实际v7成人眼下至浅灰喙基棕洗可见，脸盘大部仍淡黄白、外缘棕色未成黑面罩，黑眼/灰喙/赭红细斑身羽/烟灰裸趾和抓枝保持。幼鸟全形/绒羽覆盖/腹足洞底支撑/无成熟翼尾及原provisional色彩说明不变。局部PWL；成年色区的方向有二手来源与图鉴支持，色度未测；幼鸟色/裸部/实际龄日/羽序/首飞/比例仍科学待定。新1 MRO-OWLPAGES-2020为二手非独立发育实测，复用2；初URL?s70不可访问后发现正确100并实读，未引用错误种资料。原论文仅历史复用且无新照片。问题—来源—修改—复查：adult浅脸缺细棕洗→限定眼下喙基加淡洗→可见局部色差，但不因此宣称幼鸟科学改善；#64相似色区不等于两个物种同一脸色/性别模式。


## 20261129T0128Z 65-tyto-soumagnei-v7
实际v7成人眼下至浅灰喙基棕洗可见，脸盘大部仍淡黄白、外缘棕色未成黑面罩，黑眼/灰喙/赭红细斑身羽/烟灰裸趾和抓枝保持。幼鸟全形/绒羽覆盖/腹足洞底支撑/无成熟翼尾及原provisional色彩说明不变。局部PWL；成年色区的方向有二手来源与图鉴支持，色度未测；幼鸟色/裸部/实际龄日/羽序/首飞/比例仍科学待定。新1 MRO-OWLPAGES-2020为二手非独立发育实测，复用2；初URL?s70不可访问后发现正确100并实读，未引用错误种资料。原论文仅历史复用且无新照片。问题—来源—修改—复查：adult浅脸缺细棕洗→限定眼下喙基加淡洗→可见局部色差，但不因此宣称幼鸟科学改善；#64相似色区不等于两个物种同一脸色/性别模式。


## 20261129T0128Z 66-tyto-capensis-v7
实际查看v7：两成年下跗跖/裸趾粉紫减少转低饱和灰黄，暗爪/趾骨走向/草地接触保持；上腿羽边界稍显硬，稀疏刚毛在缩图不宜量化。成年细白点深背、浅色横斑飞羽、不同暖脸、暗眼浅喙保留，幼鸟暗无白点背/长腿地面支撑保持，未加成熟幼背斑。PWL局部颜色，不称科学全通过。新增0复用3；图鉴与专家共享源不算独立三份实测，BLSA灰足与淡黄灰相容但无校准色值。色区证据应用可见，尚未证明定量还原；不迁移#65未知幼裸部或统一雌雄尺寸。精确年龄/羽序/飞行/比例未知，页脚和ageunknown可读。


## 20261129T0128Z 67-pulsatrix-perspicillata-v8
实际看v8，两成年喙下中央小黑颏可见，下面白喉半领未涂黑，白眉颊须/黄眼角色喙/暗胸素腹/暗素覆羽及横斑飞尾/乳黄足羽和暗爪抓枝均保留。幼鸟白绒暗脸、抬起的有横斑形成翼/对侧覆羽及足底洞床支撑不变；精确龄/飞行仍未知，既有幼绒笔触未科学校准。PWL仅成年颏喉分区；问题原颏混入白喉→书与专家blackchin/whitethroat→小中央黑区→实际分界可见。没有新的独立实测或幼体改良，新增0复用4（其中Gomes仅历史，页定位冲突未解决）。经验规则限定物种和羽区，不把别种白喉黑颏当通用模板、不将幼体伸翼视为会飞。


## 20261129T0128Z 68-tyto-tenebricosa-v8
实际看v8：成年下腹/股部/腿羽奶黄色减少呈低饱和灰棕，较暗白点胸仍渐浅，细暗横斑杂纹和羽边保留，非涂成黑腹；原深飞羽/较显尾横斑/暗脸眼浅喙/灰裸趾暗爪抓枝未动。幼鸟灰绒/萌羽/洞底足支撑和unknownage标签完整，未套成年灰腹细纹。局部PWL，仅色向不定量科学校准。新0复用4（Hyem仅历史）；未读取新发育影像，仍未知幼龄/羽序/飞行/比例/色度。问题偏奶褐→NSW灰腹腿条纹+书dusky→中和保留条纹→实际可见，经验只应用此Australian nominate成人；不把2008合并分类用来改251，也不抹掉naturallybarredvariation。


## 20261129T0128Z 归档恢复幂等纠错
本次#65相同id/path/hash的manifest行在恢复归档时重复登记一次，终查发现后只去掉完全相同的重复行，不删图片/旧提交/旧研究或确认；物种数和完成轮数从未以行数增加。后续恢复先读远端run/ref/manifest，写行按id+path幂等，不仅凭会话阶段判断上一步没执行。此规则已在本次去重应用，尚未做崩溃注入测试，不声称通用恢复已验证。
