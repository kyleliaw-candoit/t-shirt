# Do you deliver? — approved short-copy production handoff

December 19, 2026 · Still a Find · Creative Director · Tracking: [#175](https://github.com/kyleliaw-candoit/t-shirt/issues/175)

**The Founder approved the shorter execution as the replacement. Digital production preparation and twelve Printful merchandising images are complete; physical print assessment, size-specific placement and the Shopify product handoff remain open.** This package supersedes the wordy T-E assets in MERCH-175-01 for future use. It does not replace H or B2.

![Printful color comparison](review/TE-provider-colors.png)

| Color | Role | Design judgment |
|---|---|---|
| Blue Spruce | Default product/ad color | Muted green makes the salmon sofa warm and distinctive while the cream lettering stays clear; closest provider choice to the approved dark blue-green direction. |
| Berry | Softer alternative | Muted plum supports the warm cream and salmon without losing the drawing. A useful feminine styling option within this provisionally female-leaning execution. |
| True Navy | Dark neutral alternative | Strongest cool/dark contrast and broadly familiar styling. The warmer sofa remains the focal point. |

These are Creative Director color selections under the authorized production task, not three additional creative approvals or evidence of gender-specific demand. Garment colors alone do not establish a gender tag. The actual provider mockups have different lighting from the initial generated preview; neither establishes physical color.

## Exact source and selected file

- [Founder approval](../COPY-IMAGE-01/Founder-feedback.md) identifies [T1-v2.png](../COPY-IMAGE-01/artwork/T1-v2.png), SHA-256 `a158448c6e25a907fc886d9b2124031f91a7ab7539936ea01a79d82b93a5ecfb`. Source bytes are unchanged.
- Selected: [TE-short-9p5in-front-12x16-v1.png](production/TE-short-9p5in-front-12x16-v1.png), SHA-256 `fc851a15efe094264dc86d9886486d71ca1564099eacb24a9520a43f77e7fb00`. 3600 × 4800 RGBA, embedded sRGB, 300 PPI metadata; 12 × 16-inch canvas, visible artwork approximately 9.5 × 9.0246 inches, left 1.25 / top 2 inches **from the print-canvas origin**, not the collar.
- [Editable vector layout](production/TE-short-9p5in-front-12x16-v1.svg) and [unplaced vector](production/TE-short-vector-v1.svg) are retained. The 8.5-inch candidate is a comparison artifact, not a second product.
- [Saved Printful template 112357994](https://www.printful.com/dashboard/product-templates/112357994): Comfort Colors 1717, DTG front, Blue Spruce/Berry/True Navy, observed size selection S–4XL. Exact file ID `1151137596`; only the new artwork layer remains.
- Old template `112224268` was renamed `SUPERSEDED | TE wordy v2 | use TE SHORT 112357994`. Its historical artwork remains intact.

## Production judgment

The source had low-opacity background residue and about 132.53 effective source pixels per inch at the chosen width. [prepare.py](prepare.py) performs explicitly authorized deterministic alpha cleanup and eight-color vector reconstruction. This restores clean open areas and produces a scalable derivative; it does **not** recover unknown source detail. The approved wording, sofa silhouette, typographic rhythm, attached PAID tag and warm palette survive inspection. Sofa shading becomes flatter, with slightly different contour edges; these are preparation changes, not a claim of byte-identical art.

[Source versus derivative](review/TE-source-production.png) · [8.5 versus 9.5 inches](review/TE-footprints.png) · [Build measurements and hashes](Production-manifest.json).

**Select 9.5 inches:** the tag has more presence and the sofa/headline unit reads more confidently than at 8.5 inches. The two boards use the same approximate blank, color and anchor, so this judgment concerns footprint and source fidelity. The later Printful outputs verify the uploaded composition, not actual S/L/2XL drape.

Whole-shirt judgment: the lettering's soft curves echo the carved sofa, cream separates the illustration from all three grounds, and the attached tag contributes meaning without a second explanatory sentence. The tag remains a required reading step; this approval is not a blind comprehension test or evidence that customers notice the timing joke reliably.

## Merchandising handoff

[Merchandise-manifest.json](Merchandise-manifest.json) maps all twelve unchanged provider JPEGs to the exact file hash and template. Each color has a front ghost view, flat view, provider female-model view and print detail. The suggested gallery begins with **Blue Spruce front → Blue Spruce model → Blue Spruce detail → Berry front → True Navy front**. Use color-specific fronts for variant switching. Supporting views remain available without forcing every image into the gallery.

The female-model view supports the intended styling hypothesis; it does not imply a women-specific garment cut or a known model/shirt size. No AI-generated scene substitutes for the provider garment in this package. No Shopify product IDs exist yet, and no product was published or order placed.

## Verification and remaining work

[Provider-verification.json](Provider-verification.json) records the observed template, upload, colors and export; [Verification.md](Verification.md) separates digital checks from unfinished physical checks.

Before sale: inspect the printed sample, confirm cream/salmon contrast and thin carved lines, verify the actual print placement across S/L/2XL and current variant availability, and map the approved print/image manifest to the Shopify product. Prior T-E sample results do not certify this replacement.

Rebuild: install Pillow, numpy, VTracer 1.0.0 and Inkscape; run `python prepare.py`, then `python package_provider.py <original-provider-export.zip>`, then `python build_reviews.py`. The provider export is not reproducible from code alone; its SHA-256 and original entry names are recorded. The published JPEGs preserve those export bytes.
