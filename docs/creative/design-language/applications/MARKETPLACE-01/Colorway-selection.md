# Marketplace v2 — final creative color selection

December 17, 2026 · Creative Director · Color decision under delegated Founder authority

**Subsequent Founder approval, December 17:** v2 and all four colors are approved, with Berry as default. [Approval and locked master](Approval-and-Merchandising.md); Printful optimization and Shopify images are queued in [#184](https://github.com/kyleliaw-candoit/t-shirt/issues/184). The selection rationale below is preserved; approval changes the creative status, not production readiness.

**Offer Berry, Blue Jean, Pepper and Moss. Use Berry as the default for the primary product image and initial ad image.** This replaces the earlier Blue Jean default and adds Berry to the three previously accepted colors. Artwork, wording, scale and placement remain unchanged.

![Four selected colors, with Berry as default](review/Marketplace-v2-selected-colors.png)

## Why these four

| Color | Role | Judgment on this complete shirt |
|---|---|---|
| **Berry** | **Default** | Muted plum gives the warm-white handwriting a warm, personal, lightly playful feel. It supports the female-leaning direction without needing floral decoration or a louder pink. Clear lettering and a distinct color presence make it the strongest lead for this execution. |
| Blue Jean | Alternative | A relaxed, washed-blue option that preserves the conversational voice. Less overtly feminine styling; still fully compatible with the same design and female audience. |
| Pepper | Alternative | Strongest dark/light separation of the selected four. A restrained dark option for customers who prefer a quieter garment color; the handwriting keeps it friendly. |
| Moss | Alternative | An earthy olive option with good light-ink separation and a lived-in mood that suits the treasure-hunting brand. Retains an already accepted choice and contributes a distinct hue family. |

Four options earn their places through different styling roles: muted plum, washed blue, dark neutral and earthy green. This is not a requirement to fill four slots on future products. Berry wins on the whole shirt, not simply because it is the more female-leaning hue.

V2 retains its **female_leaning, low-confidence** style tag. The tag is an intended styling judgment, not a claim that women inherently prefer these colors or a demand prediction. Blue Jean, Pepper and Moss are useful choices for women as well as men. The 35/50/15 design-mix target applies to creative executions, not color variants; this remains one design. The 65/35 customer hypothesis is separate.

## Comparison and rejected alternatives

![Six-color controlled comparison](review/Marketplace-v2-expanded-color-study.png)

The shortlist was selected from the broader live Printful 1717 palette, not the old four-color cache. Six complete-shirt local simulations held the artwork, ink, footprint, anchor, lighting/shading layer and garment silhouette constant.

- **Wine:** readable and wearable, but its greyed plum feels quieter and less lively than Berry. It overlaps Berry's role too closely to use another slot.
- **Violet:** a credible female-leaning alternative, but its lighter, brighter fabric reduces separation from the warm-white lettering and changes the restrained mood. It is usable, not a failure; Berry is stronger for this master.
- **Blossom, Orchid and Ivory:** screened out before rendering this round because their pale swatches offer weak separation from the existing light ink. A dark-ink treatment would be a separate colorway design task.

The judgment is about visual fit and a useful assortment of choices. It does not establish a sales winner. Keep Berry as the initial lead and revisit using actual creative performance and colorway orders.

## Evidence and reproduction limits

[Printful's Comfort Colors 1717 catalog](https://www.printful.com/custom/mens/t-shirts/unisex-garment-dyed-heavyweight-shirt-comfort-colors-1717?technique=T-SHIRT&color=Berry&size=S) was inspected live on December 17. Its current color controls included all six shortlisted names. Berry was selected in a US-delivery, DTG, size-S catalog context. The unsaved Design Maker's Berry, Wine and Violet blank previews were also viewed; their background-color styles matched the catalog swatches. No artwork upload, saved template, order or product publication was performed.

These boards use **native SVG composition**, with each observed swatch behind the existing cached translucent grayscale garment layer and the exact v2 PNG above it. They are local simulations, not six newly downloaded provider photographs or provider-applied prints. The shared shading makes the creative comparison more consistent, but cannot validate fabric color, ink opacity, worn fit or all size/color combinations. The provider may also update its preview rendering and swatches; this study records the values used.

The original artwork and cached shading remain byte-for-byte unchanged. The inherited 9.5-inch footprint is approximate on this photographed garment; [Layouts-v2.json](Layouts-v2.json) retains the earlier geometry and Blue Jean choice as history. [Colorway-selection.json](Colorway-selection.json) is the current color decision for downstream work.

```sh
python docs/creative/design-language/applications/MARKETPLACE-01/build_color_reviews.py
```

Production preparation remains outstanding: clean master, exact-file provider verification, current size/market/method availability and price checks, and final merchandise images. The original selection did not itself confer artwork approval; the subsequent explicit Founder approval recorded above does. No product has been published by this decision.
