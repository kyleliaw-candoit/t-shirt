# Validation and limits

The batch has 24 distinct original-archive IDs, no overlap with the earlier 24-source pilot, and three sources from each of the eight original routes. Retained image and source-record hashes are checked against the frozen cohort; image hashes also match the original 220-reference log. Historical core/boundary assignments are preserved in that log and the cohort.

Run `python docs/creative/design-language/reanalysis/ARCHIVE-24-01/validate_batch.py` from a complete checkout. [Machine-readable result](validation-results.json) records the latest run. The script checks:

- All 24 complete captures, source/image identity, unique image hashes and comparison links.
- Every original reference's progress disposition and the 220 / 24 / 24 / 172 accounting.
- The unchanged 268-reference archive, 69 teaching cases and 96 explicit captures, including the separately identified early pilot.
- New local document/image links, the three approved replacement master hashes and the unchanged frozen targeted-study assessment.

Publication additionally verifies each changed file's expected Git blob hash against the created Git tree before updating the branch. The approved artwork and retained source bytes are reused rather than uploaded as duplicate images. The original source records and family map are not rewritten by this analysis.

All 24 source images were visually inspected at their available retained resolution after selection from the eleven original contact sheets. This review supports the documented qualitative observations; it is not independent expert agreement, a model-weight change, newly verified bestseller evidence, original-application success or physical print validation. Low-resolution sources, styled/mockup geometry, uncertain creator dependencies and unknown back views remain limitations. No additional image generation was used.
