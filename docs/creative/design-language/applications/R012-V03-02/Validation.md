# Validation and evidence limits

December 15, 2026 · R012-V03-02

## Completed review

- Existing PR stack merged with expected-head checks; intermediate Cloudflare checks passed. [Integration receipt](Integration.md) records commits and file-tree equality.
- Concept provenance, exact wording, audience material and existing approval registry inspected. Neither concept was promoted to approved status.
- Five actual reference images inspected before voice/recipe selection: approved T-E B, approved N-A, B02-003, B02-005 and B02-022.
- Selection record and initial prompts committed before image generation: 7122f41282b2e371b0a36fd35aee622a831cfdd3.
- Two initial generated outputs preserved; one targeted H repair preserved separately. No S regeneration or unreported candidate selection.
- Exact copy manually inspected in the actual images. H has SOLD, and S retains TODAY versus 40. No brand mark or extra semantic copy was added.
- Selected art inspected on solid garment-color backgrounds and on shirts. Four unchanged-art color comparisons and two measured footprint comparisons rendered and inspected.
- PNG dimensions, alpha bounds, native PPI and SHA-256 recorded. SVG layouts place existing PNG bytes without recoloring or raster retouching.
- S/L/2XL nominal width ratios calculated with the same physical artwork sizes; evidence limits stated.
- Frozen pre-feedback assessments distinguish voice, fit, finished aesthetics and production readiness.

## Production work still required

The selected PNGs have only about 112.5/115.6 native PPI at the intended widths. Alpha/antialiasing and fine strokes require a production pass. No provider upload was made for these known draft files; no new provider-preview verification is claimed. Preserve the aesthetic footprint during preparation, then verify the actual finalized asset in Printful, including current color/size availability and canvas placement. Generic photographed garment size and collar calibration remain unresolved. No order, physical print assessment, customer test or product publication took place.

## Repository checks

See validation-results.json for machine-checked JSON parsing, new-package local link targets, image integrity, visible bounds/canvas fit, build reproduction and file hashes. These checks verify package integrity, not artistic merit or printed fidelity.

The optional local preview uses retained source assets and relative SVG paths. From a complete checkout, run `python docs/creative/design-language/applications/R012-V03-02/build_review.py` with Pillow and Inkscape installed. It reproduces the selected boards. Initial boards and masters are retained as fixed historical evidence, not overwritten by that command.
