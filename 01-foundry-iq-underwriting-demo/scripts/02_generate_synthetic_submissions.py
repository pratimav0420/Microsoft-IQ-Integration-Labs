import json
import random
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "submissions"
OUT.mkdir(parents=True, exist_ok=True)

random.seed(7)

# Two synthetic SMB accounts for demo (safe, non-real)
ACCOUNTS = [
    {
        "account_id": "SMB-GLP-001",
        "named_insured": "Northside Plumbing LLC",
        "naics": "238220",
        "operations": "Residential + light commercial plumbing; occasional hot work (soldering).",
        "states": ["PA"],
        "gl_revenue_usd": 2_400_000,
        "wc_payroll_usd": 1_150_000,
        "property": {
            "address": "Allentown, PA",
            "building_type": "1-story masonry",
            "year_built": 1988,
            "sprinklers": "Partial",
            "roof": "Modified bitumen (2018)",
            "distance_to_fire_station_miles": 2.1,
            "flood_zone_hint": "Moderate (verify via FEMA map)",
        },
        "loss_runs": [
            {
                "year": 2023,
                "line": "WC",
                "count": 2,
                "paid_usd": 42000,
                "notes": "Strains/sprains; improved lifting training.",
            },
            {
                "year": 2022,
                "line": "GL",
                "count": 1,
                "paid_usd": 9500,
                "notes": "Property damage (water leak).",
            },
        ],
    },
    {
        "account_id": "SMB-WC-002",
        "named_insured": "GreenFork Foods Inc.",
        "naics": "722513",
        "operations": "Small restaurant with delivery; knives, slips/trips, burns exposure.",
        "states": ["CA"],
        "gl_revenue_usd": 1_800_000,
        "wc_payroll_usd": 900_000,
        "property": {
            "address": "Sacramento, CA",
            "building_type": "Tenant-occupied strip mall unit",
            "year_built": 2006,
            "sprinklers": "Yes",
            "roof": "N/A (tenant)",
            "distance_to_fire_station_miles": 1.4,
            "flood_zone_hint": "Unknown (verify via FEMA map)",
        },
        "loss_runs": [
            {
                "year": 2023,
                "line": "WC",
                "count": 5,
                "paid_usd": 68000,
                "notes": "Cuts + slip injuries; no formal slip program.",
            },
            {
                "year": 2022,
                "line": "WC",
                "count": 3,
                "paid_usd": 21000,
                "notes": "Minor burns; improved PPE needed.",
            },
        ],
    },
]


def write_submission_md(a: dict) -> str:
    p = a["property"]
    lines = [
        f"# New Business Submission: {a['named_insured']} ({a['account_id']})",
        "",
        f"**Date:** {date.today().isoformat()}",
        f"**States:** {', '.join(a['states'])}",
        f"**NAICS:** {a['naics']}",
        "",
        "## Operations",
        a["operations"],
        "",
        "## Exposures",
        f"- GL Revenue: ${a['gl_revenue_usd']:,}",
        f"- WC Payroll: ${a['wc_payroll_usd']:,}",
        "",
        "## Property (if applicable)",
        f"- Location: {p['address']}",
        f"- Building: {p['building_type']} (Year built: {p['year_built']})",
        f"- Sprinklers: {p['sprinklers']}",
        f"- Roof: {p['roof']}",
        f"- Fire station distance: {p['distance_to_fire_station_miles']} miles",
        f"- Flood zone hint: {p['flood_zone_hint']}",
        "",
        "## Loss Runs Summary",
    ]

    for item in a["loss_runs"]:
        lines.append(
            f"- {item['year']} {item['line']}: {item['count']} claims, paid ${item['paid_usd']:,}. Notes: {item['notes']}"
        )

    lines.append("")
    return "\n".join(lines)


def write_demo_guidelines_md() -> str:
    # This is ORIGINAL demo content (not proprietary). It exists to make the demo feel like underwriting.
    return """# Demo Underwriting Guidelines (SMB) — GL / Property / WC (NON-PRODUCTION)

> **Important:** This document is a *synthetic demo artifact* for showcasing retrieval and citations. It is NOT insurer guidance and must not be used for real underwriting decisions.

## General approach
- This demo assistant provides decision support: summarize the submission, highlight risk drivers, and identify missing info.
- For any rule-like statements, the assistant should cite this document or public references in `docs/`.

## Commercial GL — Common referral triggers (demo)
1. **Hot work** performed regularly or without documented controls (permit, fire watch, extinguishers).
2. **Subcontractor-heavy** operations without written transfer-of-risk requirements.
3. **Prior non-renewal** or multiple carriers in the last 3 years (needs explanation).
4. **Loss frequency**: 3+ GL claims in 3 years or any single paid loss > $50k (review).

## Property — Common information needed (demo)
- Construction class, roof type/age, sprinkler details, protection class / fire station proximity.
- Prior 5-year property losses.
- Flood exposure: confirm flood zone / elevation certificate where applicable.

## Workers Comp — Common red flags (demo)
- Loss trend deteriorating year-over-year.
- High frequency strains/sprains (suggest training / ergonomics program).
- Slip/trip/cut claims in food service (suggest slip-resistant flooring, cut training, PPE).

## What to request from broker to quote (demo)
- Completed application details + operations narrative
- 5-year loss runs (all lines requested)
- Payroll breakdown by job class / role (for WC)
- Locations schedule and property details (for Property)
- Risk controls: safety program, training, incident reporting process
"""


def write_demo_prompts_md() -> str:
    return """# Demo prompts (copy/paste)

## Prompt 1: Underwriting summary + missing info
Use the knowledge base.

For submission `SMB-GLP-001`:
1) Summarize GL / Property / WC risk drivers.
2) Identify the top 10 missing items needed to proceed to quote.
3) Provide a short provisional recommendation: accept / refer / decline and why.

## Prompt 2: Workers Comp loss red flags
Use the knowledge base.

For submission `SMB-WC-002`:
1) Summarize the loss runs and identify WC red flags.
2) Recommend practical risk controls that could reduce claim frequency.
3) Cite OSHA guidance where applicable.

## Prompt 3: Flood verification checklist
Use the knowledge base.

For `SMB-GLP-001`, provide a property flood exposure verification checklist. Explain what to verify and why, citing FEMA manual references.
"""


def main():
    (OUT / "accounts.json").write_text(json.dumps(ACCOUNTS, indent=2), encoding="utf-8")

    for a in ACCOUNTS:
        (OUT / f"{a['account_id']}.md").write_text(write_submission_md(a), encoding="utf-8")

    (OUT / "demo_uw_guidelines.md").write_text(write_demo_guidelines_md(), encoding="utf-8")
    (OUT / "demo_prompts.md").write_text(write_demo_prompts_md(), encoding="utf-8")

    print(f"Wrote {len(ACCOUNTS)} accounts + demo docs to {OUT}")


if __name__ == "__main__":
    main()
