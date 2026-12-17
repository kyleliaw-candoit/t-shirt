# Two concept applications — assessment before Founder feedback

December 16, 2026. The [protocol and baseline diagnosis](Plan-and-protocol.md) were committed before generation in `621801750323677d0a3f97af8f5e1ffefdb76a3b`. This assessment records the Creative Director's judgment before the Founder reviews these outputs. It is not independent evaluation.

**Decision: advance the new CAR: WRONG as a study candidate; reject the new H as a replacement and retain the approved H.** The applications show useful transfer of some lessons and a meaningful failure. They do not establish reliable expert taste.

## CAR: WRONG

![CAR same-width shirt comparison](applications/CAR-comparison.png)

![CAR artwork comparison](applications/CAR-detail.png)

The new cabinet becomes the dominant mass and the small car becomes the counterweight. The setup occupies the cabinet's upper-right negative space; the payoff anchors the shared ground. Broader shapes survive the whole-shirt view better than the old uniformly engraved pair. The antique pediment, door panels, curved feet and tied tag preserve the material identity.

| Dimension | New attempt | Visible evidence and tradeoff |
|---|---|---|
| Hierarchy | Strong | Cabinet first, setup beside it, small open car and rust payoff below. The size mismatch has become a visual event. |
| Typography | Adequate | Blunt, irregular display letters relate to the simplified contours. Less refined than the old serif lettering, but coherent with this more playful voice. |
| Drawing and restraint | Strong | Large navy planes and open channels establish the cabinet; the car has a clear hatch and cargo opening. Some unnecessary tonal texture remains in the generated ink. |
| Composition | Adequate | The unequal left/right masses are deliberate. The lower caption is close to the shared ground; it reads as a base, but is a point to watch in any production refinement. |
| Garment integration | Adequate, provisional | Both tested footprints leave generous cloth. 9.5 inches gives the setup and cabinet channels more presence without approaching the printable limit in this local model. |
| Voice coherence | Strong | Warm, wry, chunky hand-drawn forms are consistent across cabinet, car and lettering. The generated letters are more blunt than the requested slab-serif description. Judge the result, not prompt compliance alone. |
| Communication and identity | Adequate to strong | The old furniture cue and inadequate car are clear to this evaluator. First-time audience comprehension has not been independently tested. |

**Working preference:** Ivory, 9.5-inch visible width. The fair old/new comparison above holds both at 8.5 inches; the preference for the new drawing does not depend on enlarging it. At 9.5 inches, the new print is approximately 9.252 inches tall, with top 2 inches from the inherited print-area origin. This is not a neckline measurement.

[Footprint comparison](applications/CAR-footprints.png) · [Four-color comparison](applications/CAR-colors.png). Ivory is the strongest contrast. Blue Jean and Moss weaken navy and rust separation; Pepper is poor for this unchanged ink version. No alternate colorway earns a place in this bounded study.

**Lesson applications:** TC-004's unequal shape weights; TC-036's order within rudimentary drawing; TC-043's asymmetric hierarchy; TC-049's shared ground. TC-002 informed integration, but this output does not literally make type a physical object. Do not overstate that transfer.

**Status:** worth Founder review as a stronger direction, not approved merchandise. Native detail is only about 129 PPI at the 9.5-inch width; production reconstruction/cleanup and provider verification remain necessary if selected. The approved old master remains unchanged.

## H — I didn't need it

![H same-width shirt comparison](applications/H-comparison.png)

![H artwork comparison](applications/H-detail.png)

The new version demonstrates broad cut shapes and stronger small-scale silhouette, but its fitted lettering does not achieve the intentional relationships of the teaching examples. The lamp finial nearly touches the upper phrase, the rows are crowded, and the decorative foot crowds the lower sentence. At shirt scale the heavier type and lamp become one compressed block. The approved original gives the object more dignity and the phrases more distinct pauses.

| Dimension | New attempt | Visible evidence and tradeoff |
|---|---|---|
| Hierarchy | Adequate | Setup, lamp/tag and payoff remain identifiable; the footer's compact weight compresses the reading rhythm. |
| Typography | Weak | Heavy fitted rows lose the original's poise. The tiny gaps are not as resolved as TC-032's intentional interlock. |
| Drawing and restraint | Adequate | Shade and base read clearly with fewer marks. The lamp has less tactile character and a more cartoon-like base than the original. |
| Composition | Weak | Near-tangency at the finial and crowded lower gap make the shorter footprint feel squeezed. |
| Garment integration | Adequate, provisional | The design is shorter and clearly visible, but enlarging it does not repair the internal relationships. |
| Voice coherence | Adequate | Type and lamp share warmth and weight, but the resulting voice is coarser than the approved H. |
| Communication and identity | Adequate | Copy, SOLD tag and old-fashioned lamp remain. Simplification has not erased the shopping event, but it has weakened refinement. |

**Decision:** reject this attempt as a replacement. Retain `H-spacing-v2.png` and its existing approval. The new design is not a merchandising candidate. No automatic regeneration is queued: this exercise already reveals the relevant judgment gap, and the baseline is stronger.

[Footprint comparison](applications/H-footprints.png) · [Four-color comparison](applications/H-colors.png). Ivory is again the clearest unchanged-ink option. 9.5 inches increases presence without repairing the compressed gaps. The 8.25-inch attempt is 9.728 inches tall versus the baseline's 11.077 inches; compactness alone is not improvement.

**Lesson applications and failure:** TC-019's broad masses and channels transfer visibly; TC-031/032's typographic confidence does not. Asking for interlock produced near-collisions rather than considered fitting. This is a correction to the application practice: inspect the negative channels between rows and objects explicitly; do not infer successful fitting from matching letter and object shapes.

## Geometry, color and production limits

These are SVG/Inkscape document layouts of unchanged transparent PNGs over retained garment assets. They reuse the local Comfort Colors 1717 setup and approximate Ivory/Pepper/Blue Jean/Moss color fills. They are **not newly verified Printful mockups**, exact fabric colors or physical samples.

The image-space collar gap is approximately 52 pixels in the 602-pixel blank, from the lowest center collar rib to the highest visible ink. The photographed size and physical calibration remain unknown. The inherited 17.8 pixels per nominal inch supports consistent comparisons, not a claim of exact on-body inches.

At 9.5-inch width, CAR occupies roughly 52.1%, 43.2% and 36.5% of inherited nominal flat S/L/2XL widths respectively. Its 11.252-inch print-canvas bottom stays within the historical 16-inch canvas. These are arithmetic checks, not verified S/L/2XL fit tests. H's rejected attempt also fits the historical canvas. Drape and size-specific visual fit remain unresolved.

The new images contain generated texture, antialiasing and low native resolution for final printing. No provider upload, product creation, production approval or sample purchase occurred. Prompts and tool route are preserved in [Application-prompts.json](Application-prompts.json); exact files, alpha bounds, dimensions, hashes and inherited setup are in [Application-layouts.json](Application-layouts.json). The [renderer](build_applications.py) preserves the originals and can reproduce the comparisons.

## What this checkpoint can establish

- All 60 cases have been analyzed and linked to conditional lessons.
- One new application has a stronger visual relationship in this evaluator's judgment; one is inferior and has been rejected before Founder feedback.
- This is evidence of an inspectable process and particular decisions. It is not proof of improved latent model ability, independent expert agreement, causal effectiveness or market success.
- The next decision is whether the Founder agrees with the judgments and whether the remaining gap calls for additional targeted teaching cases. Neither more teaching cases nor the later 240–300-design extraction starts automatically.

Founder feedback: **pending**. Preserve this assessment unchanged when recording the response in a separate dated feedback file.
