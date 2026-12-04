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

### GitHub PR Checklist
- [x] Branch: `feat/seo-audit-fixes` (off `main`)
- [x] All changes committed cleanly
- [x] No force-push or auto-merge
- [x] URL equity preserved (/articles/* unchanged)

### TODO (Owner Inputs Needed)
- [ ] LinkedIn URL in JSON-LD: currently `https://www.linkedin.com/in/benjaminmckenzie` — verify
- [ ] Twitter/X URL: currently `https://twitter.com/BrianGSHK` — verify
- [ ] Affiliated/Commercial disclosure banner on comparison articles (template-ready, needs owner copy)
- [ ] Author headshot path: `/assets/images/benjamin-mckenzie.jpg` — confirm

### Files Modified
- `index.html` — full homepage refactor (title, meta, h1, articles, JSON-LD)
- `about.html` — updated Person JSON-LD with disambiguation and sameAs
- `resources.html` — added WebApplication JSON-LD
- `_redirects` — new file for 301 /biography → /about redirect
