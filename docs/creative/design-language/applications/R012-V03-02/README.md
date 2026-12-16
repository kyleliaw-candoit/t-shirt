# R012-V03-02 — two concepts through v0.3

December 15, 2026 (America/Chicago) · Creative Director · **Founder review pending; aesthetic drafts only**

The remaining PR stack is now integrated into main. This application uses the 268-reference bank and existing R012 audience material to make two original designs: one humorous, one sentimental. [Integration receipt](Integration.md).

![Two selected artwork drafts](assets/artwork-review.png)

| Design | Concept | Selected voice and recipe | Draft specification |
| --- | --- | --- | --- |
| **H — Missed find** | Founder-proposed short R-A: “I DIDN'T NEED IT. / BEFORE SOMEONE ELSE BOUGHT IT.” An older lamp with SOLD tag supplies the shopping context. | Dry collector confession: strong old-style serif setup/payoff around an affectionate object engraving. Primary benchmark: approved T-E B. | Comfort Colors 1717 / Ivory; 8.25 × 11.077 visible inches. H-spacing-v2.png. |
| **S — Years attached** | N-F: “DATE ACQUIRED: TODAY / YEARS ATTACHED: 40.” A used mixing bowl makes the attachment concrete. | Quiet object portrait with an etched bowl and restrained inventory caption. Primary benchmark: DLS-B02-022, First Cathedral. | Comfort Colors 1717 / Moss; Pepper alternate; 9.50 × 9.0068 visible inches. S-initial.png. |

![Selected shirt simulations](assets/shirt-review.png)

These are approximate local garment simulations using retained provider blank images, not newly verified Printful previews. Top is anchored 2 inches below the historical print-area origin, not 2 inches below the collar. The photographed shirt's size and physical calibration are unknown.

## Decisions made before and after generation

The [selection record](Selection-Record.md) and [exact initial prompts](generation-plan.json) were committed before generation at [7122f41](https://github.com/kyleliaw-candoit/t-shirt/commit/7122f41282b2e371b0a36fd35aee622a831cfdd3). Each concept had two credible voice/recipe candidates compared; one initial artwork was generated per concept. No new scanning or broad concept rewrite was needed.

The [initial assessment](Initial-Assessment.md) identified one repair: H's lamp crowded both text blocks. One image-generated spacing edit opened those gaps and removed a stray bottom mark. The first H output, both initial boards and all prompts are retained. The repaired lamp and type have minor regenerated details; this was not a pixel-identical transform. S is unchanged. The [generation log](generation-log.json) records two initial calls plus one repair, their timings and exact repair prompt. All used the built-in image tool; the backend model/version and monetary cost were not exposed.

The [final designer assessment](Assessment.md), recorded before Founder feedback, separates voice application, concept fit and shirt quality. Both are credible review drafts; neither result establishes superiority over the previous methodology or reliable performance across concepts.

## References beside the applications — December 16

The Founder requested direct source/application comparisons. References are on the left and current H/S drafts on the right. The boards preserve the existing artwork and colors; they add no fidelity verdict. First Cathedral is shown as an enlarged detail from its original shirt photograph, retaining cloth texture and photographic contrast. Other panels use flat presentation backdrops. Artwork is fitted to the panels with its aspect ratio preserved, not normalized to equal physical print size.

![T-E B reference beside H](assets/H-reference-comparison.png)

![First Cathedral reference beside S](assets/S-reference-comparison.png)

[H-reference-comparison.png](assets/H-reference-comparison.png) · [S-reference-comparison.png](assets/S-reference-comparison.png) · [Reference provenance and presentation](reference-comparison-manifest.json). Reproduce with `python docs/creative/design-language/applications/R012-V03-02/build_reference_comparisons.py`. No new artwork was generated and the selected H/S files are unchanged.

## Founder review

Please assess each design independently, with wearing preference optional:

1. **Concept and tone:** Does H feel like an affectionate, rueful collector confession? Does S convey a newly acquired object with much older emotional attachment, without turning it into a joke?
2. **Voice application:** Compared with the source below, are the important drawing/type relationships recognizable? Name any distracting drift rather than judging shared subject matter.
3. **Finished shirt:** Does the artwork feel composed and readable on the shirt? Flag any unclear wording, weak essential cue or awkward spacing.

Primary references: [H: approved T-E B](../NEXT-03-2026-10-21/cue-revisions-04/assets/TE-ornate-v4.png) and [S: First Cathedral](../../sourcing/bestsellers-24-02/images/DLS-B02-022.jpg). This review is openly labeled, not blind.

Record Founder feedback separately; preserve the frozen choices and assessments. A preferred garment color or composition is useful product feedback but does not itself demonstrate voice fidelity.

## Evidence and files

- [Assessment.md](Assessment.md) — separate findings, limits and next action.
- [Selection-Record.md](Selection-Record.md) — prospective alternatives and rationale.
- [H-colors.png](assets/H-colors.png), [S-colors.png](assets/S-colors.png) — four colors each, unchanged artwork.
- [footprints.png](assets/footprints.png) — compact/medium comparison of selected artwork.
- [initial-artwork-review.png](assets/initial-artwork-review.png), [initial-footprints.png](assets/initial-footprints.png) — retained pre-repair evidence.
- [H-spacing-v2.png](assets/H-spacing-v2.png), [S-initial.png](assets/S-initial.png) — selected transparent draft files.
- [H-initial.png](assets/H-initial.png) — retained first attempt.
- [layout-specs.json](layout-specs.json), [asset-manifest.json](asset-manifest.json), [generation-log.json](generation-log.json) — measurements, provenance, hashes and tool calls.
- [build_review.py](build_review.py) — reproducible SVG/Inkscape placements; Pillow reads metadata only.
- [Validation.md](Validation.md) — completed checks and unresolved production evidence.

## Next action and production limits

Founder review determines whether either direction merits production preparation or a specific creative revision. If advanced, preserve the chosen physical footprint, prepare sufficient native detail and reliable ink/alpha edges, then apply the exact revised file in Printful and verify its size, position, blank/color variants and resulting preview. Do not shrink a design solely to raise the PPI number.

Current native effective resolution is about **112.5 PPI for H** and **115.6 PPI for S**. These draft files were not uploaded as production masters. Provider verification and physical printing remain outstanding. No design was added to the approved registry, no product was published and no order was placed.
