# VOICE-CONTROL-03 — six-design blind review

December 15, 2026 · Both application sets reviewed · Methods and frozen assessment disclosed

Six new designs test the same **PRICE: $2 / SENTIMENTAL VALUE: / PLEASE DON'T TELL THE SELLER.** concept through written directions only. None of the earlier four designs was reused: those received reference-image inputs. L1–L3 and O1–O3 are independently randomized labels, unrelated to earlier A–D labels.

Each set contains one previous-method interpretation, one new-method interpretation of that set's reference, and one new-method interpretation deliberately targeting the other reference's voice. All three in a set share the garment, allowed palette, broad layout and generation budget. These controls do not guarantee identical generated geometry or equal ink coverage.

[Founder feedback](Founder-Feedback.md) selects new-method L3 over previous-method L2 for LE BOOP. OVERTHINKER is approximately tied, with a super-thin edge to previous-method O2 over new-method O1 because O1 feels too rigid. New-method L1 is clearly different but only partly matches OVERTHINKER; new-method O3 recognizably evokes LE BOOP in the dark host. The [complete assignments and exact original assessment](Disclosure.md) are now disclosed. This is a useful but mixed result, not proof of general method superiority or reliability.

## References

![LE BOOP and THE OVERTHINKER, full shirts and details](assets/reference-board.png)

## LE BOOP set — L1, L2, L3

![Anonymous LE BOOP set artwork](assets/l-artwork-comparison.png)

![LE BOOP set whole shirts at common placement](assets/l-shirt-comparison.png)

## THE OVERTHINKER set — O1, O2, O3

![Anonymous OVERTHINKER set artwork](assets/o-artwork-comparison.png)

![OVERTHINKER set whole shirts at common placement](assets/o-shirt-comparison.png)

## Review questions

For each set:

1. Which design or designs best preserve the named reference's voice, and which visible relationships support that judgment? Ties, partial matches and none are valid.
2. Does another design convincingly carry the other reference's voice, or does it merely look different? Identify drawing, lettering, contrast, ornament or spacing cues. Both/mixed/neither are valid; color alone is insufficient.
3. Flag any design where the bowl, sale context or inexpensive-find / sentimental-value idea stops making sense.

Personal willingness to wear is outside this verdict. After the image judgments, [Capture-Review.md](Capture-Review.md) supports a separate evaluation of whether the four written capture directions describe the references accurately. Reviewing descriptions afterward avoids priming the image judgments.

## Evidence and presentation

The [protocol](Protocol.md), exact prompts and assignments were frozen in commit `3f500d0f335db74c90e5a5286ba2e560aa89133e` before generation. All six first outputs are retained; there were zero repairs and zero discarded candidates. The operator's pre-feedback assessment was sealed separately and is now disclosed byte-for-byte. No reference-image paths or recent-image inclusion were passed to the built-in image tool. Backend identity, hidden context handling and seed are not exposed.

Both nominal 8.25- and 9.5-inch widths were inspected. All final previews use 8.25 inches, common top placement and unchanged PNG artwork. See the [L footprint comparison](assets/l-footprint-comparison.png), [O footprint comparison](assets/o-footprint-comparison.png), [layout specifications](layout-specs.json) and [renderer](build_review.py). Physical garment geometry and production color/resolution remain unverified. Transparent exteriors do not certify transparent interior regions or clean ink separations.

Original artwork: [design-L1.png](assets/design-L1.png), [design-L2.png](assets/design-L2.png), [design-L3.png](assets/design-L3.png), [design-O1.png](assets/design-O1.png), [design-O2.png](assets/design-O2.png), [design-O3.png](assets/design-O3.png).

Audit: [sources.json](sources.json), [artwork-manifest.json](artwork-manifest.json), [run-summary.json](run-summary.json), [Validation.md](Validation.md), [sealed-inputs.json](sealed-inputs.json), [sealed-evaluation.json](sealed-evaluation.json), [disclosed-inputs.json](disclosed-inputs.json), [disclosed-evaluation.json](disclosed-evaluation.json). Original records remain intact. Direct written-capture review is incomplete; with identities now disclosed, a subsequent review is qualitative rather than blind. This is a diagnostic of fidelity and deliberate control, not a reliability study or approval of commercial artwork.
