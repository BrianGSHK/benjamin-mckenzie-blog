## /guides Page Polish — Category Realignment, Description Tightening & Punctuation Standardization

Refined version of the guides audit (PR #3) with further fixes for category mismatches and copy consistency.

---

### Moved Articles (2)

| Article Title | Old Category | New Category |
|---|---|---|
| HKSTP and ITF Funding Guide for Expats | Business Setup Guides | Tax, Compliance & Banking Research |
| UK Citizen in Thailand Planning a Hong Kong Business | Business Setup Guides | Tax, Compliance & Banking Research |

**Rationale:** Both articles focus on grants, subsidies, expat residence, and international tax treatment — all core to Tax/Compliance rather than pure business setup.

---

### CARF & CRS 2026

| Article Title | Category |
|---|---|
| CARF & CRS 2026: Crypto Tax Reporting for Founders | Tax, Compliance & Banking Research (confirmed) |

Already correctly placed. Description tightened from two sentences to one concise sentence.

---

### Tightened Descriptions

| Article | Before | After |
|---|---|---|
| CARF & CRS 2026 | Two sentences: "Hong Kong passed its landmark crypto tax bill in November 2026. If you operate an exchange, OTC desk or fund, here's what it means." | One sentence: "Hong Kong passed its landmark crypto tax bill in November 2026; here is what exchanges, OTC desks, and funds need to do." |
| IP Tax Deduction Bill | "IP expenditure deduction, real return deadlines and six new double taxation agreements." | "New IP expenditure deduction, real return deadlines, and six new double taxation agreements." |
| Business Registration & Tax Filing | "What the certificate proves, costs, the one-month deadline, and follow-up filings." | Unchanged (already concise) |

---

### Punctuation & Naming Standardization

**Oxford commas added (6 descriptions):**

| Description | Change |
|---|---|
| GetStarted.hk vs Osome | "tax, banking support and founder fit" -> "tax, banking support, and founder fit" |
| GetStarted.hk vs Statrys | "licensing context and founder fit" -> "licensing context, and founder fit" |
| GetStarted.hk vs Monx | "tax and founder fit" -> "tax, and founder fit" |
| 7 Providers Compared | "accounting scope and founder fit" -> "accounting scope, and founder fit" |
| HK Salaries Tax | "deductions and progressive vs two-tier" -> "deductions, and progressive vs two-tier" |
| Regulatory Reset | "CPD rules and phased IRD" -> "CPD rules, and phased IRD" |

**Naming:**
- `HK Limited Company` -> `Hong Kong Limited Company` (link text only; URL slug unchanged)

**Capitalization:**
- "tax bill" (lowercase mid-sentence in CARF description) - correct
- "Bill" (capitalized in article titles referring to the formal statutory instrument) - correct

---

### Final /guides Category Structure

| Category | Article Count |
|---|---|
| Company Formation Guides | 2 |
| Business Setup Guides | 3 |
| Tax, Compliance & Banking Research | 13 |
| Service Comparisons | 5 |
| Founder Tools (links to /resources) | — |

---

### Verification

- [x] All 23 article links resolve to valid `.html` files
- [x] Zero broken internal links
- [x] Consistent single-sentence format across all items
- [x] Visual rhythm: descriptions roughly 12-18 words each
- [x] Oxford commas standardized
- [x] No URL/slug changes

---

*Branch: chore/polish-guides-page → main | File: guides.html*
