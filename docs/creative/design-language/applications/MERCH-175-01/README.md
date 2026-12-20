# H, T-E and B2 — production derivatives and merchandising handoff

> **December 19 supersession:** T-E only has been replaced by the Founder-approved short-copy execution. Use [DELIVERY-PRODUCTION-02](../DELIVERY-PRODUCTION-02/README.md) and Printful template `112357994` for future delivery-design merchandising. The T-E files, images and template below are historical. H and B2 retain their existing status.

December 17, 2026 · [Issue #175](https://github.com/kyleliaw-candoit/t-shirt/issues/175) · Approved creative masters remain unchanged

**Digital preparation is complete for review and physical sampling.** Three separately versioned production derivatives have been compared with the approved artwork, applied in Printful and saved as product templates. Fifteen merchandise images are prepared. Physical print assessment and size-specific placement verification remain outstanding; no Shopify product was changed or published and no sample was purchased.

![Three actual Printful previews](review/Provider-three-designs.jpg)

## Selected configurations

All three use Comfort Colors 1717, front DTG, a transparent 12 × 16-inch canvas exported at 3600 × 4800 pixels with an assigned sRGB profile. Visible artwork is 9.5 inches wide, centered at left 1.25 inches, top 2 inches **from the print-area origin**, not from the collar. The inch specification and physical garment placement are different evidence levels.

| Design | Color / visible height | Production file | Saved Printful template |
|---|---|---|---|
| H — I didn't need it | Ivory / 8.004 in | [H-front-12x16-300ppi-v1.png](production/H-front-12x16-300ppi-v1.png) | [112224128](https://www.printful.com/dashboard/product-templates/112224128) |
| T-E — Do you deliver? | Pepper / 9.24432 in | [TE-front-12x16-300ppi-v1.png](production/TE-front-12x16-300ppi-v1.png) | [112224268](https://www.printful.com/dashboard/product-templates/112224268) |
| B2 — No, really. Five minutes. | Ivory / 8.24542 in | [B2-front-12x16-300ppi-v1.png](production/B2-front-12x16-300ppi-v1.png) | [112224418](https://www.printful.com/dashboard/product-templates/112224418) |

The current authoritative creative files and their approval are in [TASTE-TARGETED-02](../../studies/TASTE-TARGETED-02/Approval-and-Merchandising.md). These derivatives do not overwrite those masters or inherit physical approval from older samples.

## What changed and what was checked

The initial generative H cleanup failed to resolve native resolution and transparency. Its [output](assets/H-restore-v1.png) and [prompt](Generation-record.json) are retained, but it is not a production source. With explicit Founder authorization, the selected process returned to the exact approved masters, removed low-alpha background residue, restored opaque ink, traced sampled contours and exported measured canvases. It did not redraw the concepts or change the wording and composition.

Tracing interprets edges and small details. H's hatching becomes somewhat less delicate under enlargement; T-E loses a broad gray haze and retains a few thin-line irregularities; B2 preserves the sign and lettering most faithfully while flattening some tone. Those changes are acceptable for digital sample preparation, not proof of printed fidelity. A 300-PPI export does not recover native detail. Original effective resolution was approximately 131, 125 and 138 PPI respectively at the chosen width.

| Comparison | Enlarged artwork comparison |
|---|---|
| [H, equal-width shirts](review/H-comparison.png) | [H detail](review/H-detail.png) |
| [T-E, equal-width shirts](review/TE-comparison.png) | [T-E detail](review/TE-detail.png) |
| [B2, equal-width shirts](review/B2-comparison.png) | [B2 detail](review/B2-detail.png) |

See [Verification.md](Verification.md) for the Creative Director judgment, actual provider observations, limits and sample checklist. The [technical manifest](production-manifest.json) fingerprints source, intermediate and export files; [provider verification](Provider-verification.json) maps uploaded files to templates.

## Shopify image package

Each design has a front hero, an 800-pixel detail crop, a flat view and two provider model views. The four provider exports are 2000 × 2000 pixels; the detail is cropped without enlargement. All five images per design were inspected for complete artwork and readable copy. The models wear the same unisex blank; these views make no demographic-demand claim.

| Design | Front | Detail | Flat | Provider men's view | Provider women's view |
|---|---|---|---|---|---|
| H | [01](merchandise/H-01-front.jpg) | [02](merchandise/H-02-detail.jpg) | [03](merchandise/H-03-flat.jpg) | [04](merchandise/H-04-worn-men.jpg) | [05](merchandise/H-05-worn-women.jpg) |
| T-E | [01](merchandise/TE-01-front.jpg) | [02](merchandise/TE-02-detail.jpg) | [03](merchandise/TE-03-flat.jpg) | [04](merchandise/TE-04-worn-men.jpg) | [05](merchandise/TE-05-worn-women.jpg) |
| B2 | [01](merchandise/B2-01-front.jpg) | [02](merchandise/B2-02-detail.jpg) | [03](merchandise/B2-03-flat.jpg) | [04](merchandise/B2-04-worn-men.jpg) | [05](merchandise/B2-05-worn-women.jpg) |

[Merchandise-manifest.json](Merchandise-manifest.json) supplies image order, alt text, dimensions, hashes, original provider filenames and exact production-file mapping. These are digital mockups, not photographs of physical prints. Color and texture remain sample-dependent.

## Reproduction and preservation

`prepare.py` requires Pillow, numpy, VTracer 1.0.0 and Inkscape. It verifies approved-master hashes before creating derivatives. The retained `sRGB.icc` avoids timestamp changes from constructing a fresh profile; no original embedded profile was available to prove a color-managed conversion. The full-canvas SVGs and final PNGs are deliverables. Intermediate alpha-clean PNGs, native vector renders and duplicate unplaced SVGs can be rebuilt and are omitted from the repository package.

`build_reviews.py` creates measured local comparison boards; these remain labeled simulations even after separate provider verification. `package_merchandise.py <download-directory>` packages H/TE/B2 mockup ZIPs from the recorded templates. Source ZIP hashes identify the inspected export order; the image bytes and source filenames are preserved individually, so the ZIPs need not be duplicated. Browser UI screenshots and temporary upload copies are not published. No secrets or session files are needed to reproduce local layouts.

Current production status belongs in [Verification.md](Verification.md), not the build-time manifest. Re-running a build must not erase review history or silently certify a new file. Compare resulting hashes with the retained exports before replacing any provider file.
