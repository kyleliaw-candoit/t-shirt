# Marketplace visual revision log

December 17, 2026. Founder feedback: increase meaningful visual variety; do not keep defaulting to Ivory and familiar lettering.

## Initial standalone-preview concern

The first standalone generation preview appeared to contain a broad cream glow. Creative Director initially treated that appearance as an execution failure and requested a targeted repair. The initial source is retained as `assets/Marketplace-v2-initial.png`; the repair output is `assets/Marketplace-v2.png`. These are two tool calls for one direction, not two independent creative alternatives.

One targeted image-generation repair: remove the glow and all non-letter background pixels; retain the exact words, handwritten forms, composition and solid warm-white ink. Inspect the corrected result on the intended host before assessing quality or assortment contribution. No additional creative directions are commissioned by this repair.

## Correction after alpha inspection and garment composition

The broad halo appearance in the standalone preview was an insufficient basis for declaring the shirt execution defective. Inspection found most surrounding pixels had alpha 0 or 1/255, while letter interiors were mostly 252–254/255. The unchanged RGBA repair output, composited normally on Blue Jean, Pepper and Moss through SVG, does not show a broad visible glow. The selected shirt and artwork-detail rendering were inspected directly.

No deterministic artwork alteration was used. Do not claim the repair created a fully opaque, production-clean master: partial alpha and slight ink-color variation remain. The final output is suitable for creative comparison, with print preparation still outstanding. The lesson is to inspect the actual alpha-composited garment result before diagnosing a standalone preview as the final printed appearance.

## Expanded color selection — December 17

Founder delegated selecting 2–4 garment colors and a default, considering v2's female-leaning tag. The Creative Director compared Berry, Wine, Violet, Blue Jean, Moss and Pepper through native SVG layouts, then selected **Berry (default), Blue Jean, Pepper and Moss**. [Decision and evidence](Colorway-selection.md); [current handoff](Colorway-selection.json).

This is a color/composition study with unchanged artwork bytes, not another image-generation or typography iteration. The current provider swatches were observed live; a shared cached grayscale garment layer provides consistent local simulations. Frozen v2 assessment and earlier boards remain unchanged. Production preparation and exact-file Printful verification remain outstanding.

## Founder approval and production queue — December 17

The Founder approved the handwritten Marketplace v2 and all four colors, with Berry as default, authorized merging PR #183 and requested Printful optimization and Shopify merchandise images in the production queue. [Approval record](Approval-and-Merchandising.md) and [exact-file manifest](approved-designs.json) lock the selected source without modifying its pixels. [#184](https://github.com/kyleliaw-candoit/t-shirt/issues/184) tracks production. The approved assortment pool increases by one female-leaning execution; four colorways remain one design. Frozen evaluations and previous alternatives are preserved.
