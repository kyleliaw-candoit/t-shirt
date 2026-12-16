# Deduplication and source admission

The comparison baseline is the **244 retained source records** at commit [bf566a4](https://github.com/kyleliaw-candoit/t-shirt/commit/bf566a4fe74d8f5493e1a43dc6b6be6613434adc): the original 220 plus the previous 24 case-shop additions. The [new plan](Plan.md) was committed in [32a0b52](https://github.com/kyleliaw-candoit/t-shirt/commit/32a0b5211ea62ad2d5e92924353ba49caf73b8c5) before this batch’s screening.

## Method and results

1. Recovered all 220 historical source records and the prior 24-source roster. Checked the 220 recovered record files against their Git blob SHAs in the baseline tree. Extracted 244 product URLs, image paths and recorded image SHA-256 values into the [baseline index](baseline-244-index.json).
2. Compared canonical product URLs after removing query parameters, normalizing `www` and decoding paths. Forty of the 141 collection entries already existed and were not recounted. This is URL-based recognition of retained sources, not a claim that their current images were unchanged.
3. Downloaded and visually screened the other 101 product images. Compared them with all eleven 20-image historical archive sheets and both 12-image prior-batch sheets. Full-image follow-ups resolved plausible matches and relevant boundaries.
4. Compared the 24 proposed retained images with all 244 recorded baseline hashes and with one another. No matching URL or image hash remained, and no complete-art duplicate was identified visually among the retained additions. Hash inequality alone was not used to declare novelty.

The [machine-readable comparison](archive-comparison.json) includes sheet paths/hashes, follow-ups, counts and limits. The [screening ledger](Screening-Ledger.md) records every candidate and the reason for its disposition.

| Disposition | Count | Meaning |
|---|---:|---|
| Already retained by product URL | 40 | Part of the 244 baseline; not added again |
| Newly retained | 24 | New source records after image comparison |
| Artwork variants | 5 | Repeated or closely reused art across face/garment/color variants; not extra retained sources |
| Other designs not selected | 66 | Less incremental learning, related cohorts or narrower scope; not a quality verdict |
| Prominent podcast/host anniversary merchandise | 5 | Outside this batch’s unbranded concept-sourcing scope |
| Unresolved potentially brand-dependent motif | 1 | Held without an infringement or ownership finding |
| **Total** | **141** | **40 existing + 101 new-URL images screened** |

## Distinctions preserved

| Candidate / comparison | Observed relationship | Decision |
|---|---|---|
| feral-11 / DLS-ETSY-032 | Same Fun Aunt premise and cat-rider subject; different cat anatomy, rider pose, sword, rendering and enclosure | Not an identical-art duplicate. Omitted as a semantic/template neighbor |
| B02-007 / DLS-ETSY-047 | Same verbal statement, but rudimentary possum/dragon line drawing versus detailed cowgirl/winged-tiger art | Retained as different artwork; no new TRACE mechanism count implied |
| rice-12 / B02-009 | Closely reused seated tiger, cup, steam and body arrangement, with changed face and smaller details | One retained reference, not two independent art directions |
| garden-03 / DLS-CS-017 | Related tomato cross-section assets and title; a different grid and footer | Shared-component recomposition, not an identical complete image; omitted |
| birder-09 / B02-023 | Same bird/type artwork with garment/ink-color changes | Long-sleeve variant excluded |
| birder-12 / B02-024 | Same rainbow hummingbird art on long sleeves | Short-sleeve reference retained once |
| birder-14 / birder-05 | Same sunset/bird caption art across garment/color variants | Neither retained; no double count |
| birder-15 / DLS-CS-023 | Same bird and floral ensemble on long sleeves | Already represented artwork; excluded |

Template relationships are also recorded for the Rice Fed Humans definitions, quiet Garden statements, floral Claw & Paw silhouettes and regional Nerdy Birder arrangements. Such designs may be distinct executions without providing independent confirmation of a recipe. Do not turn this ledger into a sales-frequency tally.

## Provenance and inspection limits

The 24 retained source images are unchanged public CDN bytes at the captured resolution. Every roster entry records the source URL, collection position, capture time, image dimensions/hash and product-metadata hash. Source images preserve visible front treatment; they do not verify blank backs, physical dimensions or print results. Mockup props, badges and neck labels are excluded from the artwork analysis.

The source evidence is an extracted snapshot of each collection’s selected Best selling control and observed product order, with the original HTML hash. It is not a preserved full interactive website or an audited sales report. Nonretained image URLs/hashes are kept in the ledger; their raw image files are not all committed. No automated perceptual similarity search or exhaustive reverse-image authorship search was performed. Creator independence and possible stock/AI/shared-asset origins remain unresolved.

Three retained entries—B02-018, B02-019 and B02-023—were screened in the previous 58-candidate batch but were never among its 24 retained records. They therefore count as new additions to the 244-reference archive, with that prior history explicitly retained. “New” means new to this archive, not newly released by the seller.
