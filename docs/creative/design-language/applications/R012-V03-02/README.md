# R012-V03-02 — two concepts through v0.3

Started December 15; updated December 16, 2026 (America/Chicago) · Creative Director · **H approved for merchandising; S SHELVED at concept level after Founder review; H production preparation outstanding**

**Latest decision:** the Founder approved H and explicitly confirmed preservation of the reference's visual voice. The exact H-spacing-v2.png is locked in the [design registry](../../../R012-Locked-Design-Registry.md#h--i-didnt-need-it-r-a-short). [Feedback](Founder-Feedback.md) · [Approval manifest](approved-designs.json). The Founder subsequently endorsed S's visual execution but questioned its object choice. The [two-concept audience identification pilot](../REACH-DEPTH-PILOT-01/README.md) compared three S variants and retained approved CAR: WRONG unchanged. The Founder then shelved S: even its strongest variant communicates the intended vintage/antiques/flea-market buyer identity too weakly. All S artwork below is historical, and no further S variants or merchandising work are queued. The updated procedure is now [officially adopted as Creative Director Methodology v0.8](../REACH-DEPTH-PILOT-01/Adoption.md).

The remaining PR stack is now integrated into main. This application uses the 268-reference bank and existing R012 audience material to make two original designs: one humorous, one sentimental. [Integration receipt](Integration.md).

![Two selected artwork drafts](assets/artwork-review.png)

| Design | Concept | Selected voice and recipe | Presented specification |
| --- | --- | --- | --- |
| **H — Missed find — APPROVED for merchandising** | Founder-proposed short R-A: “I DIDN'T NEED IT. / BEFORE SOMEONE ELSE BOUGHT IT.” An older lamp with SOLD tag supplies the shopping context. | Dry collector confession: strong old-style serif setup/payoff around an affectionate object engraving. Primary benchmark: approved T-E B. | Comfort Colors 1717 / Ivory; 8.25 × 11.077 visible inches. H-spacing-v2.png. |
| **S — Years attached — SHELVED** | N-F: “DATE ACQUIRED: TODAY / YEARS ATTACHED: 40.” All variants are archived after the Founder rejected the concept's weak buyer-identity communication. | Quiet object portrait with an etched bowl and restrained inventory caption. Primary benchmark: DLS-B02-022, First Cathedral. | Comfort Colors 1717 / Moss; Pepper alternate; 9.50 × 9.0068 nominal visible-frame inches. S-initial.png. |

![Selected shirt simulations](assets/shirt-review.png)

These are approximate local garment simulations using retained provider blank images, not newly verified Printful previews. Top is anchored 2 inches below the historical print-area origin, not 2 inches below the collar. The photographed shirt's size and physical calibration are unknown.

## Decisions made before and after generation

The [selection record](Selection-Record.md) and [exact initial prompts](generation-plan.json) were committed before generation at [7122f41](https://github.com/kyleliaw-candoit/t-shirt/commit/7122f41282b2e371b0a36fd35aee622a831cfdd3). Each concept had two credible voice/recipe candidates compared; one initial artwork was generated per concept. No new scanning or broad concept rewrite was needed.

The [initial assessment](Initial-Assessment.md) identified one repair: H's lamp crowded both text blocks. One image-generated spacing edit opened those gaps and removed a stray bottom mark. The first H output, both initial boards and all prompts are retained. The repaired lamp and type have minor regenerated details; this was not a pixel-identical transform. S is unchanged. The [generation log](generation-log.json) records two initial calls plus one repair, their timings and exact repair prompt. All used the built-in image tool; the backend model/version and monetary cost were not exposed.

The [final designer assessment](Assessment.md), recorded before Founder feedback, separates voice application, concept fit and shirt quality. That pre-feedback judgment is preserved. Subsequent [Founder feedback](Founder-Feedback.md) approves H for merchandising, endorses S's visual execution, then shelves the concept after its object-selection pilot because of weak buyer-identity communication. No S variant advances. Neither result establishes superiority over the previous methodology or reliable performance across concepts.

## References beside the applications — December 16

The Founder requested direct source/application comparisons. References are on the left and current H/S drafts on the right. The boards preserve the existing artwork and colors; they add no fidelity verdict. First Cathedral is shown as an enlarged detail from its original shirt photograph, retaining cloth texture and photographic contrast. Other panels use flat presentation backdrops. Artwork is fitted to the panels with its aspect ratio preserved, not normalized to equal physical print size.

![T-E B reference beside H](assets/H-reference-comparison.png)

![First Cathedral reference beside S](assets/S-reference-comparison.png)

[H-reference-comparison.png](assets/H-reference-comparison.png) · [S-reference-comparison.png](assets/S-reference-comparison.png) · [Reference provenance and presentation](reference-comparison-manifest.json). Reproduce with `python docs/creative/design-language/applications/R012-V03-02/build_reference_comparisons.py`. No new artwork was generated and the selected H/S files are unchanged.

## Founder review

H's review is complete and its approval is recorded. S's execution received positive visual feedback, but the Founder has now shelved the concept after the linked pilot. The original review questions below are historical. The current pilot asks about wearer identification and audience scope, separately from voice fidelity:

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
- [H-spacing-v2.png](assets/H-spacing-v2.png), [S-initial.png](assets/S-initial.png) — H's approved reference and S's historical single-bowl baseline; all S pilot variants are shelved and linked above as historical evidence.
- [H-initial.png](assets/H-initial.png) — retained first attempt.
- [layout-specs.json](layout-specs.json), [asset-manifest.json](asset-manifest.json), [generation-log.json](generation-log.json) — measurements, provenance, hashes and tool calls.
- [build_review.py](build_review.py) — reproducible SVG/Inkscape placements; Pillow reads metadata only.
- [Validation.md](Validation.md) — completed checks and unresolved production evidence.

## Next action and production limits

H is approved for merchandising: carry its locked creative reference into production preparation, preserving the chosen physical footprint and aesthetic. Prepare sufficient native detail and reliable ink/alpha edges, then apply the exact revised file in Printful and verify its size, position, blank/color variants and resulting preview. Do not shrink the design solely to raise the PPI number. S is shelved with no further design or merchandising work queued. Apply the [adopted identity gate and stopping rule](../REACH-DEPTH-PILOT-01/Adoption.md) to future authorized concepts.

Current native effective resolution is about **112.5 PPI for H** and **115.6 PPI for S**. These draft files were not uploaded as production masters. Provider verification and physical printing remain outstanding. H is now in the approved registry; S is not. No product was published and no order was placed.
