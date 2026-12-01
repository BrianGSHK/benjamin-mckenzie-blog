"""
Pre-Publish QA Gate for hong-kong-economy-late-2026 article.

Validates:
1. Consistency checks (table-prose numeric match, real vs nominal qualifiers)
2. Style linter (repeated bold prefixes, consecutive tables)
3. GEO/AEO requirements (timestamps, risk section, FAQ count, JSON-LD schema)

Run: python qa_gate.py articles/hong-kong-economy-late-2026.html
"""

import json
import re
import sys
from pathlib import Path


def load_article(html_path: str) -> str:
    return Path(html_path).read_text(encoding="utf-8")


def load_fact_ledger(ledger_path: str) -> dict:
    return json.loads(Path(ledger_path).read_text(encoding="utf-8"))


# ─── Consistency Checks ─────────────────────────────────────────────

def check_nominal_real_qualifiers(article_text: str, ledger: dict) -> list[str]:
    """Check that real vs nominal qualifiers are preserved when figures repeat."""
    issues = []

    # Check: body should not say "3.1% real" when the figure is nominal
    # The article body says "wages up 3.1% real terms" in the Worked Examples table
    # but the fact ledger says 3.1% is nominal. The FAQ correctly says "1.4% real".
    work_examples_table = re.search(
        r"Unemployment at 3\.9%, wages up 3\.1% real terms", article_text
    )
    if work_examples_table:
        issues.append(
            "Table says '3.1% real terms' but fact ledger confirms 3.1% is NOMINAL. "
            "Should be '3.1% nominal' or 'up 3.1% (nominal), ~1.4% real'."
        )

    # Check: the body paragraph says "1.4% real" — this is correct
    body_1_4_real = re.search(r"1\.4% real.*inflation", article_text)
    if not body_1_4_real:
        issues.append("Body should reference '1.4% real' wage growth near inflation mention.")

    # Check: underlying inflation qualifier — look for 'underlying' near 2.0%
    # The article states: "At 2.0% underlying inflation, cost pressures are moderate"
    # Also: "food inflation has cooled to 0.3%" — separate figures, not conflated
    underlying_inflation_refs = re.findall(
        r'underlying inflation[^.]*?(\d+\.\d+)%', article_text
    )
    if underlying_inflation_refs:
        for ref_val in underlying_inflation_refs:
            if abs(float(ref_val) - 2.0) > 0.15:
                issues.append(
                    f"Underlying inflation cited as {ref_val}% but fact ledger says 2.0%. "
                    f"(0.3% is food inflation, not underlying.)"
                )

    return issues


def check_worked_examples_arithmetic(article_text: str, ledger: dict) -> list[str]:
    """Verify worked HK$ examples pass arithmetic within 1% tolerance."""
    issues = []
    worked = ledger["worked_examples"]

    # Hiring: HK$25K salary → ~HK$30K fully loaded (MPF 5%, insurance, other costs ~18-20%)
    base = worked["hiring"]["base_salary"]
    loaded = worked["hiring"]["fully_loaded_monthly"]
    load_pct = (loaded - base) / base * 100
    if not (17 <= load_pct <= 22):
        issues.append(
            f"Hiring load factor: {(loaded - base)/base*100:.1f}% — "
            f"expected 17-22% for MPF + insurance."
        )

    # Pricing: HK$10K/month, 2-3% increase = HK$200-300
    saas_base = worked["pricing_saas"]["base_revenue"]
    inc_low = worked["pricing_saas"]["price_increase_low"]
    inc_high = worked["pricing_saas"]["price_increase_high"]
    pct_low = inc_low / saas_base * 100
    pct_high = inc_high / saas_base * 100
    if abs(pct_low - 2.0) > 0.1 or abs(pct_high - 3.0) > 0.1:
        issues.append(
            f"SaaS pricing: {pct_low:.1f}%-{pct_high:.1f}% = "
            f"HK${inc_low}-{inc_high}/mo. Expected ~2-3%."
        )

    # Tourism hotel: 50 rooms × HK$2000/night × 365 = ~HK$36.5M
    rooms = worked["tourism_hotel"]["rooms"]
    rate = worked["tourism_hotel"]["rate_per_night"]
    calc_rev = rooms * rate * 365
    stated_rev = worked["tourism_hotel"]["annual_revenue"]
    calc_addition = stated_rev * 0.12  # 12% visitor increase
    if abs(calc_rev - stated_rev) / stated_rev > 0.01:
        issues.append(
            f"Hotel revenue: {calc_rev/1e6:.1f}M vs stated {stated_rev/1e6:.1f}M."
        )

    # Retail: HK$5M H1 → ~HK$10.4M full year (H2 projects to 5.2M with seasonal growth)
    h1 = worked["retail_brand"]["h1_sales"]
    fy_expected = worked["retail_brand"]["full_year_expected"]
    # Article uses: H1 × 2.08 (reflects seasonal lift + market growth)
    calc_fy = h1 * 2.08
    if abs(calc_fy - fy_expected) / fy_expected > 0.02:
        issues.append(
            f"Retail FY: calc {calc_fy/1e6:.2f}M vs stated {fy_expected/1e6:.2f}M."
        )

    return issues


# ─── Style Linter ───────────────────────────────────────────────────

BANNED_PREFIXES = [
    "What this means for founders:",
    "For founders specifically:",
    "Here's what these numbers mean for you:",
    "Here's what that tells you about your market:",
    "Why this matters:",
]


def check_banned_prefixes(article_text: str) -> list[str]:
    """Check that no banned prefix appears more than once."""
    issues = []
    counts = {}

    for prefix in BANNED_PREFIXES:
        count = article_text.count(prefix)
        counts[prefix] = count
        if count > 1:
            issues.append(
                f"'{prefix}' appears {count} times (max 1 recommended)."
            )

    # Check for very similar prefixes used close together
    prefix_positions = []
    for prefix in BANNED_PREFIXES:
        for match in re.finditer(re.escape(prefix), article_text):
            prefix_positions.append((match.start(), prefix))

    prefix_positions.sort()
    for i in range(len(prefix_positions) - 1):
        dist = prefix_positions[i + 1][0] - prefix_positions[i][0]
        if dist < 500:  # within ~500 chars (~2 paragraphs)
            if prefix_positions[i][1] != prefix_positions[i + 1][1]:
                issues.append(
                    f"Two DIFFERENT bold prefixes within {dist} chars: "
                    f"'{prefix_positions[i][1]}' and '{prefix_positions[i + 1][1]}'. "
                    f"Consider integrating one inline."
                )

    return issues


def check_consecutive_tables(article_text: str) -> list[str]:
    """Check no more than 2 Markdown tables appear consecutively without a break."""
    # Split by table markers
    table_pattern = r"<table>|</table>|\|.*\|.*\|"
    lines = article_text.split("\n")

    table_indices = []
    for i, line in enumerate(lines):
        if "<table>" in line or (line.strip().startswith("|") and "class=" not in line):
            table_indices.append(i)

    # Group consecutive tables (within 10 lines of each other)
    max_consecutive = 0
    current_run = 1

    for i in range(1, len(table_indices)):
        if table_indices[i] - table_indices[i - 1] <= 10:
            current_run += 1
        else:
            max_consecutive = max(max_consecutive, current_run)
            current_run = 1

    max_consecutive = max(max_consecutive, current_run)

    issues = []
    if max_consecutive > 2:
        issues.append(
            f"{max_consecutive} consecutive tables detected. "
            f"Max recommended is 2 without visual break."
        )

    return issues


# ─── GEO/AEO Requirements ──────────────────────────────────────────

def check_top_verification_timestamp(article_text: str) -> list[str]:
    """Check for top metadata block with timestamps."""
    issues = []

    # Check OpenGraph timestamps in <head>
    has_published = bool(re.search(r'article:published_time', article_text))
    has_modified = bool(re.search(r'article:modified_time', article_text))

    if not has_published or not has_modified:
        issues.append("Missing article published_time or modified_time in meta tags.")

    # Check for date stamp: look in header area (first 300 chars after <body>)
    # Split on <body> to get body content, then check first 1000 chars of body
    body_match = re.search(r'<body[^>]*>(.*?)</body>', article_text, re.DOTALL)
    if body_match:
        body_content = body_match.group(1)[:1500]  # First 1500 chars of body
        has_date_stamp = bool(
            re.search(r'\d{4}-\d{2}-\d{2}', body_content) or
            re.search(r'January|February|March|April|May|June|July|August|September|October|November|December', body_content)
        )
    else:
        # Fallback: check full document's <header> area
        header_content = article_text[:3000]
        has_date_stamp = bool(
            re.search(r'\d{4}-\d{2}-\d{2}', header_content) or
            re.search(r'January|February|March|April|May|June|July|August|September|October|November|December', header_content)
        )

    if not has_date_stamp:
        issues.append(
            "No date stamp found in article header or body."
        )

    return issues


def check_author_eeat_bio(article_text: str) -> list[str]:
    """Check for author E-E-A-T credential note."""
    # Look for author bio near the end — check last 1000 chars for HTML pages
    tail = article_text[-1000:]
    has_bio = any(
        kw in tail.lower()
        for kw in ["decade", "helping", "founders", "experience", "mentor"]
    )

    issues = []
    if not has_bio:
        issues.append(
            "Author E-E-A-T bio note not found near end of article."
        )

    return issues


def check_risk_section(article_text: str) -> list[str]:
    """Check that a dedicated risk/caution section exists."""
    has_risk_heading = bool(
        re.search(r'(?:Risks? to watch|Where the data warrants caution|Downside)', article_text, re.IGNORECASE)
    )
    has_currency_note = bool(
        re.search(r'Currency note|HKD.*USD|currency board|HK\$\s*7', article_text, re.IGNORECASE)
    )

    issues = []
    if not has_risk_heading:
        issues.append("No dedicated risk/caution section found.")

    if not has_currency_note:
        issues.append(
            "No HKD-USD currency note found. Consider adding for completeness."
        )

    return issues


def check_faq_count(article_text: str) -> list[str]:
    """Check FAQ section has minimum 4 questions."""
    faq_count = article_text.count('<details class="faq-item" open>')
    issues = []

    if faq_count < 4:
        issues.append(f"Only {faq_count} FAQ items (min 4 required).")

    return issues


def check_json_ld_schema(html_path: str) -> list[str]:
    """Validate that FAQPage JSON-LD schema is present and well-formed."""
    issues = []
    html_text = Path(html_path).read_text(encoding="utf-8")

    # Extract JSON-LD blocks — use re.DOTALL for multi-line scripts
    ld_blocks = re.findall(
        r'<script type="application/ld\+json">\s*(.*?)\s*</script>',
        html_text,
        re.DOTALL,
    )

    faq_found = False
    article_found = False

    for block in ld_blocks:
        try:
            data = json.loads(block)
            type_val = data.get("@type", "")
            if isinstance(type_val, list):
                types = type_val
            else:
                types = [type_val]

            if "FAQPage" in types:
                faq_found = True
                main_entities = data.get("mainEntity", [])
                if len(main_entities) < 4:
                    issues.append(
                        f"FAQPage JSON-LD has {len(main_entities)} entries (min 4)."
                    )

            if "Article" in types:
                article_found = True

        except json.JSONDecodeError:
            issues.append("Malformed JSON-LD script block detected.")

    if not faq_found:
        issues.append("FAQPage JSON-LD schema not found.")

    if not article_found:
        issues.append("Article JSON-LD schema not found.")

    return issues


def check_source_tiers(article_text: str, ledger: dict) -> list[str]:
    """Check that Tier 2/3 citations are used appropriately."""
    # Tier 2/3 sources in the article
    tier_2_sources = [
        "Trading Economics",
        "Retail Asia",
        "Marketing Interactive",
        "RTHK",
    ]

    issues = []
    tier_2_in_article = []

    for src in tier_2_sources:
        if src in article_text:
            tier_2_in_article.append(src)

    # Trading Economics should ideally be traced to C&SD table
    if "Trading Economics" in article_text:
        # Check if it's used as a secondary corroborating source (acceptable)
        # or as a primary data source (should be flagged)
        te_refs = re.findall(
            r'Trading Economics.*?(?:\[|\n)',
            article_text,
        )
        if te_refs:
            # Check for C&SD table reference nearby
            has_csd_nearby = bool(
                re.search(r'C&SD.*Table|censtatd', article_text)
            )
            if has_csd_nearby:
                # Good — Trading Economics is corroborating, not primary
                pass
            else:
                issues.append(
                    "Trading Economics cited without nearby C&SD table reference. "
                    "Consider tracing to primary source."
                )

    return issues


# ─── QA Gate Runner ────────────────────────────────────────────────

def run_qa_gate(html_path: str, ledger_path: str) -> dict:
    """Run all QA checks and return structured results."""
    article_text = load_article(html_path)
    ledger = load_fact_ledger(ledger_path)

    results = {
        "consistency_checks": {
            "nominal_real_qualifiers": check_nominal_real_qualifiers(article_text, ledger),
            "worked_examples_arithmetic": check_worked_examples_arithmetic(
                article_text, ledger
            ),
        },
        "style_linter": {
            "banned_prefixes": check_banned_prefixes(article_text),
            "consecutive_tables": check_consecutive_tables(article_text),
        },
        "geo_aeo_requirements": {
            "top_verification_timestamp": check_top_verification_timestamp(article_text),
            "author_eeat_bio": check_author_eeat_bio(article_text),
            "risk_section": check_risk_section(article_text),
            "faq_count": check_faq_count(article_text),
            "json_ld_schema": check_json_ld_schema(html_path),
            "source_tiers": check_source_tiers(article_text, ledger),
        },
    }

    # Aggregate pass/fail
    all_issues = []
    for category in results.values():
        for checks in category.values():
            all_issues.extend(checks)

    results["summary"] = {
        "total_issues": len(all_issues),
        "passed": len(all_issues) == 0,
        "issues": all_issues,
    }

    return results


if __name__ == "__main__":
    html_file = sys.argv[1] if len(sys.argv) > 1 else "articles/hong-kong-economy-late-2026.html"
    ledger_file = sys.argv[2] if len(sys.argv) > 2 else "articles/hong-kong-economy-late-2026-fact-ledger.json"

    results = run_qa_gate(html_file, ledger_file)

    print("=" * 60)
    print("PRE-PUBLISH QA GATE — RESULTS")
    print("=" * 60)

    for section, checks in results.items():
        if section == "summary":
            continue
        print(f"\n### {section.upper().replace('_', ' ')} ###")
        for check_name, issues in checks.items():
            status = "✅ PASS" if not issues else f"⚠️  {len(issues)} issue(s)"
            print(f"  [{status}] {check_name}")
            for issue in issues:
                print(f"    • {issue}")

    summary = results["summary"]
    print(f"\n{'=' * 60}")
    if summary["passed"]:
        print("✅ ALL CHECKS PASSED — ready_to_publish")
    else:
        print(f"⚠️  {summary['total_issues']} issue(s) found — review before publish")
    print(f"{'=' * 60}")

    # Return exit code for CI/CD integration
    sys.exit(0 if summary["passed"] else 1)
