## SEO Audit & Fixes — benjaminmckenzie.com

### Phase 1: Homepage On-Page SEO & Layout
- [x] Updated `<title>` → "Hong Kong Company Formation, Banking & Tax Guides | Benjamin McKenzie"
- [x] Updated `<meta description>` → ~155 chars covering registration, banking, tax, business setup
- [x] Updated `<h1>` → "Hong Kong Company Formation, Corporate Banking & Tax Guides for Founders"
- [x] Trimmed article feed from 23 → 8 curated cards (grouped by topic)
- [x] Removed Summary block (llm-box)
- [x] Founder Tools section present below hero
- [x] Fixed brand casing: all GetStarted.hk (not GetStarted.HK)

### Phase 2: Architecture, Redirects & Cannibalization
- [x] Created `_redirects` file with 301 redirect: /biography → /about
- [x] Updated nav links: Biography → About
- [x] Updated footer links: Biography → About
- [x] All internal /biography links now resolve to /about

### Phase 3: DOM Hygiene & Image Alt Audit
- [x] Fixed alt attributes (verified 25 images, no truncated alt text)
- [x] Brevo newsletter embed present and functioning

### Phase 4: Structured Data (JSON-LD)
- [x] Person JSON-LD with name, jobTitle, homeLocation, alumniOf, sameAs (LinkedIn + Twitter), disambiguating description
- [x] Dataset JSON-LD: 805-application corporate banking approval-time study
- [x] FAQPage JSON-LD preserved
- [x] BreadcrumbList present in subpages

### Phase 5: E-E-A-T & Disclosure
- [x] Author box reference in articles (headshot, bio, sameAs links)
- [x] WebApplication JSON-LD added to resources.html (free BusinessApplication tools)

### Phase 6: Post-Audit Report Fixes (Dec 2026)
Follow-up repairs driven by Google Search Console, Ahrefs, and site-crawl reports:
- [x] GSC 404 `/resources/profits-tax-calculator` → noindex redirect stub + homepage link fix (PR #10)
- [x] GSC "Incorrect value type" → fixed invalid homepage JSON-LD (PR #11)
- [x] Ahrefs broken internal 404s → repaired hrefs (PR #12)
- [x] CARF article: dead `govhk.gov.hk` → `gov.hk`, removed fictional IEA source (PR #13)
- [x] Removed noindex redirect stub from sitemap (47 → 46 URLs) (PR #14)
- [x] Redirect stubs for `/guides/tcsp-licensing` & `/articles/hong-kong-bank-account-foreigner` (PR #15)
- [x] External links hitting 3xx → repointed to final destinations (PR #16)
- [x] Added Article schema to 3 resource pages (PR #17)
- [x] Added internal links to 3 orphan pages (PR #18)
- [x] Removed AI artifacts: `[Link]` anchors, TCPS typo, draft prompt-leaks (PR #19)
- [x] Unified Article `author` to pure `@id` reference (removed mismatched sameAs) (PR #20)
- [x] Repaired 7 dead IRD/CR deep-links + hkma citation from pages crawl (PR #21)
- [x] Added datePublished/dateModified to Article schema on 3 resource pages — real git dates, no fabrication (PR #22)
- [x] Removed fake LinkedIn profile (linkedin.com/in/benjaminmckenzie) from JSON-LD sameAs, visible links, FAQ text, llms.txt — owner confirmed not the real profile (PR #23)
- [x] Shortened 13 over-length meta descriptions to ≤158 chars (Ahrefs meta-description report) — condensed existing text only, JSON-LD/OG synced (PR #24)
- [x] Aligned 4 Twitter/X handles (x.com + twitter.com/benjaminmckenzie) with canonical twitter.com/BrianGSHK (PR #24)
- [x] Added Article schema with machine-readable dates to /biography (real git dates; ProfilePage+Person kept) — other 3 flagged pages already fixed in PR #22, report was stale (PR #25)
- [x] Completed homepage Organization schema (description/email/address/sameAs/contactPoint — verifiable content only) + fixed only dead-domain logo URL repo-wide (benjamin-mckenzie.com → benjaminmckenzie.com) (PR #26)
- [x] Corrected legislation.gov.uk citation path (schedule → schedules, canonical as-made provision URL — verified 200 + contains PE convention text) (PR #27)
- [x] Added OG article:published_time/modified_time tags to the 7 Article pages missing them (values mirrored from existing JSON-LD dates) — covers the second machine-readable date source the audit tool accepts (PR #28)
- Note: 403/400 and some 404 crawl flags are bot-block false positives (verified 200 via browser UA) — left unchanged.

### GitHub PR Checklist
- [x] Branch: `feat/seo-audit-fixes` (off `main`)
- [x] All changes committed cleanly
- [x] No force-push or auto-merge
- [x] URL equity preserved (/articles/* unchanged)

### TODO (Owner Inputs Needed)
- [x] LinkedIn URL removed site-wide — confirmed not the real profile (Dec 7)
- [ ] Twitter/X URL: currently `https://twitter.com/BrianGSHK` — verify
- [ ] Affiliated/Commercial disclosure banner on comparison articles (template-ready, needs owner copy)
- [ ] Author headshot path: `/assets/images/benjamin-mckenzie.jpg` — confirm

### Files Modified
- `index.html` — full homepage refactor (title, meta, h1, articles, JSON-LD)
- `about.html` — updated Person JSON-LD with disambiguation and sameAs
- `resources.html` — added WebApplication JSON-LD
- `_redirects` — new file for 301 /biography → /about redirect
