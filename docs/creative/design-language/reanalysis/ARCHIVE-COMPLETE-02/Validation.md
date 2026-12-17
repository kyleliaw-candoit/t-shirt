# Validation

Run `python docs/creative/design-language/reanalysis/ARCHIVE-COMPLETE-02/validate_package.py` from a checkout containing the retained assets. [Machine-readable results](validation-results.json) give exact counts.

The checks cover the 268-source cohort, disjoint 172/24/72 work partitions, complete current fields, retained image/source-record SHA-256 hashes, original ledger membership/statuses, 24 direction links and teaching-case links, local Markdown/SVG assets, explicit DLS/VD anchors, selected-master hashes, the pre-generation plan/prompt Git hashes, three unchanged approved masters, and the unchanged historical review log and targeted-study assessment.

All 490 unique retained image/source-record files were also compared with the pinned main tree before analysis. The 268 image/source-record checks overlap where an expansion uses a shared source-analysis document. No duplicate source admission was added. The historical ARCHIVE-24-01 validator now uses `Progress-at-completion.json`, copied byte-for-byte from pinned main, so its original 24/172 accounting can still be reproduced while the cumulative ledger advances. That fixture change does not rewrite the earlier study's conclusions.

Mockup generation was rerun with an explicit master-only filename filter after detecting that a broad glob could re-ingest its own preview PNGs. Final layout metadata contains exactly L-CAR-v1, L-A1-v1 and L-A1-v2; only original artwork masters are placed on shirts. A repeated build checks idempotence. The erroneous intermediate preview was discarded; source artwork was never altered by the renderer.

These are integrity/reproducibility checks, not aesthetic or statistical validation. Source commercial signals remain historical and seller-dependent where originally labeled. Full source views are retained; artwork-focused crops do not establish a complete garment placement. Local generated-shirt previews do not verify current Printful fabric/color availability or physical print quality. No independent reviewer or customer test was used in this completion work.
