# Validation and review limits

December 16, 2026. Run `python validate_package.py` from this directory or pass its full path. The [machine-readable results](validation-results.json) distinguish package integrity from creative judgments and production readiness.

## Verified

- Nine distinct new case IDs and product URLs; no overlap with the first 60. Total teaching cases: 69.
- Fourteen referenced source-image hashes verified: ten fashion views here and four reused identity images in the archive.
- Five generated PNG masters decode correctly and match the layout manifest: three first outputs and two bounded repairs. No approved baseline was overwritten.
- Four approved comparison-master hashes match their prior records: H, T-E A, T-E B and B2.
- All three applications have same-width baseline comparisons, detail views, two footprint comparisons, four local color trials and a 9.5-inch review image. The two repairs have before/after boards.
- SVG layouts parse and their local image references exist. Local Markdown links resolve.
- Visual inspection covered the nine source designs, every final artwork, matched-width shirt/detail comparisons, repair results, footprint trials and four-color boards. Exact principal wording and the identity/purchase cues were checked visually.

The initial validation found only two links to this not-yet-written validation document. After writing it, validation was rerun. The checks do not use an automated aesthetic score or certify professional design quality.

## Actual limitations

The three review layouts use inherited local 1717 blank simulations. No fresh Printful provider, fabric-color, physical placement or size-specific fit verification occurred. Nominal garment-width ratios are arithmetic only.

The generated master files have alpha channels but are **not print-clean transparent assets**. Low-opacity residual pixels remain, particularly in TE-v2: about 67.7% of its pixels have alpha 1–15. Its shirt preview looks substantially cleaner than its raw transparency visualization. The renderer positions the visible-ink bounds using alpha ≥16 and clips to that rectangular boundary; it does not clean or repaint pixels inside it. Any production advancement needs deliberate alpha/detail preparation and a new exact-file review. Native effective resolution at the 9.5-inch review width is approximately 125–138 PPI, so a nominal DPI export tag would not establish production detail.

H's generated repair changed proportions and spacing beyond a simple column translation. T-E's repair improved spacing but only partly achieved the planned loose voice. These are recorded creative limitations. The package can pass integrity validation while an application remains rejected or production-blocked.

No new market evidence, independent expert assessment, current bestseller rank or model-weight learning is claimed. The larger extraction work remains paused.
