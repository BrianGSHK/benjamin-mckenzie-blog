## /guides Page — Layout Fix & Category Correction

Fixed broken layout and restored proper CSS styling on the /guides page.

---

### 🔧 Root Cause

The `.page-body` CSS wrapper was missing after the `</section>` closing tag. The CSS has scoped rules like `.page-body h2`, `.page-body a`, `.page-body li` — but without the wrapper, content fell back to browser defaults:
- **h2 headings** → reverted from serif (Newsreader) to sans-serif (Inter)
- **Links** → reverted from blue accent, no underline to browser blue/purple, underlined
- **List spacing** → collapsed (missing `.page-body li` line-height and margin)
- **Sections** → flush-left against viewport edge instead of centered in 720px container

---

### 📦 Layout Fix

**Before:**
```html
<section class="page-header">...</section>
<h2>Company Formation Guides</h2>      ← outside wrapper
<ul>...</ul>                           ← no .page-body styling
```

**After:**
```html
<section class="page-header">...</section>
<div class="page-body">                ← restored wrapper
    <h2>Company Formation Guides</h2>  ← gets .page-body h2 (serif)
    <ul>...</ul>                       ← gets .page-body li (spacing)
    ...
</div>
```

---

### 📂 Category Corrections

| Article | Old Position | New Position |
|---|---|---|
| Limited Company vs Sole Proprietorship | Business Setup | Company Formation Guides |
| Offshore Company vs Onshore Company Explained | Business Setup | Company Formation Guides |
| HKSTP and ITF Funding Guide for Expats | Business Setup | Tax, Compliance & Banking Research |

**Rationale:** LLC and Offshore are about entity/structure choice (core formation topics). HKSTP funding covers grants, tax treatment of subsidies — best placed with Tax/Compliance.

---

### ✍️ Copy & Punctuation Cleanup

- **HK → Hong Kong:** Link text standardized (`HK Limited Company` → `Hong Kong Limited Company`; URL slug unchanged)
- **Oxford commas added** to 6 remaining descriptions across Tax section and Service Comparisons
- **CARF & CRS:** Confirmed two-sentence description retained

---

### ✅ Verification

- [x] All 23 article links resolve to valid `.html` files
- [x] Zero duplicate slugs
- [x] `.page-body` wrapper properly balanced (1 open, 1 close)
- [x] Founder Tools now inside `.page-body` div
- [x] Category structure: CF=4, BS=2, Tax=12, SC=5, Founder Tools
- [x] No structural regressions to existing articles

---

*Branch: fix/guides-layout-wrapper → main | File: guides.html*
