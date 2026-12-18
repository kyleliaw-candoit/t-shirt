"""Validate R012 assortment metadata and refresh its human-readable count report."""
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABELS = {"female_leaning": "Female-leaning", "gender_neutral": "Gender-neutral", "male_leaning": "Male-leaning"}
COHORTS = {"approved_pool": "Approved pool", "candidate": "Candidates — excluded from approved counts", "version_reconciliation": "Version reconciliation — excluded from approved counts"}


def render(data):
    rows = data["designs"]
    target = {k: data["design_mix_target"][k] for k in LABELS}
    assert abs(sum(target.values()) - 1) < 1e-9, "Design targets must sum to 100%"
    assert abs(sum(data["customer_hypothesis"][k] for k in ("female", "male")) - 1) < 1e-9
    assert len({r["design_id"] for r in rows}) == len(rows), "Duplicate design IDs"
    assert len({r["artwork_or_layout"] for r in rows}) == len(rows), "Duplicate executions"
    for row in rows:
        assert row["style_tag"] in LABELS
        assert row["assortment_cohort"] in COHORTS
        assert row["classification_confidence"] in ("low", "moderate", "high")
        assert all(row[k] for k in ("classification_basis", "artwork_or_layout", "review_image", "approval_or_status_record"))
        assert row["initial_store_selection"] in (None, True, False)
        assert row["initial_store_selection"] is not True or row["assortment_cohort"] == "approved_pool"
    approved = [r for r in rows if r["assortment_cohort"] == "approved_pool"]
    counts = Counter(r["style_tag"] for r in approved)
    selected = [r for r in approved if r["initial_store_selection"] is True]
    n = len(approved)
    lines = [
        "# R012 — Assortment style registry", "",
        f"Updated {data['updated']} · Still a Find · Creative Director", "",
        "**Design target: roughly 35% female-leaning / 50% gender-neutral / 15% male-leaning. Customer hypothesis: 65% female / 35% male.** These are separate planning inputs, not measured demand.", "",
        "[Machine-readable records](R012-Assortment-Registry.json) · [Canonical audience/design policy](../brands/R012-Antiques-Treasure-Hunters-Brand-Hypothesis-Brief.md#working-audience-mix--founder-direction-december-17-2026) · [Artwork approval locks](R012-Locked-Design-Registry.md)", "",
        data["classification_meaning"], "", data["count_unit"], "",
        "## Current counts", "", data["coverage"]["approved_pool"], "",
        "| Intended style | Rough target | Approved count | Approved share | Difference from target |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, label in LABELS.items():
        share = counts[key] / n if n else 0
        lines.append(f"| {label} | {target[key]:.0%} | {counts[key]} | {share:.1%} | {(share-target[key])*100:+.1f} pp |")
    lines += ["", f"Total: **{n} approved executions**. These counts report provisional tags; they do not imply precision in gender preference. The target applies to the initial selected assortment. That selection has not been finalized by this task; {len(selected)} entries are explicitly selected here, and null selection values mean unrecorded, not rejected.", "",
              "At 20 selected executions the target corresponds to 7 / 10 / 3. In smaller sets, use sensible rounding and judge the collection as a whole. This is not an instruction to produce more designs or change approved artwork merely to satisfy arithmetic.", "",
              "## Coverage and version boundaries", ""]
    for key in ("version_reconciliation", "excluded_history", "inspection_basis"):
        lines += [data["coverage"][key], ""]
    def link(path, label):
        assert path.startswith("docs/creative/")
        return f"[{label}]({path.removeprefix('docs/creative/')})"
    for cohort, title in COHORTS.items():
        lines += [f"## {title}", "", "| Execution | Style tag | Confidence | Visual basis | Evidence |", "|---|---|---|---|---|"]
        for row in rows:
            if row["assortment_cohort"] != cohort:
                continue
            evidence = " · ".join((link(row["review_image"], "View"), link(row["artwork_or_layout"], "Art/layout"), link(row["approval_or_status_record"], "Status")))
            lines.append(f"| {row['design_id']} — {row['name']} | {LABELS[row['style_tag']]} | {row['classification_confidence']} | {row['classification_basis']} | {evidence} |")
        lines.append("")
    lines += ["## Role handoff", ""]
    for key, label in (("creative_director", "Creative Director"), ("brand_manager", "Brand Manager"), ("strategy_advisor", "Strategy Advisor")):
        lines += [f"**{label}:** {data['maintenance'][key]}", ""]
    lines += ["Refresh after editing the JSON with `python docs/creative/report_r012_assortment.py`; use `--check` to verify the committed report and `--json` for counts. Existing approval records remain authoritative for art/production status.", ""]
    summary = {"approved_pool_total": n, "approved_counts": {k: counts[k] for k in LABELS}, "approved_percent": {k: round(100*counts[k]/n, 2) if n else 0 for k in LABELS}, "design_target": target, "candidate_count": sum(r["assortment_cohort"] == "candidate" for r in rows), "version_reconciliation_count": sum(r["assortment_cohort"] == "version_reconciliation" for r in rows), "explicitly_selected_count": len(selected), "selection_unrecorded_count": sum(r["initial_store_selection"] is None for r in approved)}
    return "\n".join(lines), summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    report, summary = render(json.loads((ROOT / "R012-Assortment-Registry.json").read_text()))
    destination = ROOT / "R012-Assortment-Registry.md"
    if args.check:
        assert destination.read_text() == report, "Report is stale; regenerate it"
    elif not args.json:
        destination.write_text(report)
    print(json.dumps(summary, indent=2))
