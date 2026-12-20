# Ordinary library application — receipt and childhood rediscovery

December 17, 2026 · Following merged PR #177 · No new source admissions or teaching quota

The completed library and calibrated whole-shirt standard were applied to two existing concepts. C01 received one typography/hierarchy repair. N-B received one initial rendering, then Founder feedback identified a wearer-perspective and age-cohort mismatch. **N-B production is paused.** Neither design replaces an approved master.

| Candidate | Current decision | Evidence |
|---|---|---|
| C01 — non-purchase receipt | Shelved by Founder, December 19, after the subsequent lingering-find trials. No further design or production work. | [Shelving decision](../COPY-IMAGE-01/Shelving-decision.md) · [Historical provider preview](review/C01-provider.png) · [retained assessment](Final-assessment.md) |
| N-B — childhood rediscovery | HOLD: revise shopper-facing copy and objects for ages 35–45. Current artwork is historical review evidence, not an approved merchandise direction. | [Founder feedback and proposed direction](Founder-feedback.md) · [historical provider placement](review/NB-provider.png) |

![C01 v2, actual provider placement preview; not production-prepared](review/C01-provider.png)

[Plan](Plan.md) and [selected direction](Direction-before-generation.md) preserve the pre-generation rationale. [Initial-assessment.md](Initial-assessment.md) is the unchanged first-render judgment recorded before Founder feedback. [Generation-record.json](Generation-record.json) retains both initial prompts and the one C01 repair. [Final-assessment.md](Final-assessment.md) appends final visual findings; [Founder-feedback.md](Founder-feedback.md) supersedes N-B's advancement status without rewriting the original judgment.

## Selection and garment evidence

C01 uses VD-17 document parody with VD-14 hierarchy: the contrast between zero purchased and one still remembered does the semantic work. Its dry ledger voice suits the joke; it has less visual personality than stronger illustrated applications. N-B used TC-023's market-label relationship and VD-08's shared support for an unequal object group. The warm rendering succeeded visually, but its vendor-like copy and much older objects did not adequately represent the intended shopper.

Both actual source images and approved integration examples were inspected before generation. Reference quality was not assumed from popularity: the Lincoln review source supplied a useful interface relationship, not a complete-shirt quality endorsement. Source selection and the closest rejected alternative are recorded in the direction document.

| Review presentation | Footprint comparison | Four-color comparison |
|---|---|---|
| C01 v2, Pepper, 8.5 × 10.9878 in | [8.5 / 9.5 in](review/C01-footprints.png) | [Ivory / Pepper / Blue Jean / Moss](review/C01-colors.png) |
| N-B v1, Ivory, 9.5 × 9.5305 in — historical, on hold | [8.5 / 9.5 in](review/NB-footprints.png) | [Four colors](review/NB-colors.png) |

Both shortlist files were placed in Printful for creative-scale review before the N-B production pause. The provider showed a full 12 × 16-inch canvas and complete artwork. They were not saved as product templates or merchandised. [Provider-review.json](Provider-review.json) and [Review-preflight.json](Review-preflight.json) distinguish exact uploaded bytes from their low native effective resolution: C01 91.65 PPI, N-B 131.16 PPI. Resampled canvas dimensions are not production cleanup or recovered detail.

[Layouts.json](Layouts.json) records width, origin, native bounds and nominal S/L/2XL proportions. Local blanks inherit approximate geometry; no photographed reference size or physical collar distance was established. The provider view does not resolve size-specific drape or print quality.

## Current next actions

The Founder subsequently authorized the revised **FOUND MY CHILDHOOD. / SECONDHAND.** copy and proposed 1990s-centered objects, with a visual/fashion-led design approach. [CHILDHOOD-02](../CHILDHOOD-02/README.md) now contains that creative revision. The old N-B artwork remains held and production remains paused; no new execution has merchandise approval. C01 and its subsequent lingering-find variations are [shelved by Founder decision](../COPY-IMAGE-01/Shelving-decision.md); no further work or automatic fallback to the receipt is planned. S/N-F remains shelved and is unrelated to this N-B revision.

For reproduction, run the sibling `MERCH-175-01/build_reviews.py --applications-only` for local boards. `prepare_review_layouts.py` can reconstruct the two historical placement files using their retained profile snapshots; it is not permission to resume N-B production. The large resampled review canvases and browser UI screenshots are omitted from the repository package; exact uploaded hashes, original art, pixel hashes, placement parameters and actual provider images are retained. A later profile-only regeneration was reconciled to the original uploaded files: pixel arrays matched; profile creation timestamps differed. The retained profiles remove that source of byte variation.
