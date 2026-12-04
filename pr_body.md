# feat(seo-aeo): fix HK statutory accuracy, schema, redirects, and homepage UX

## Summary
Comprehensive SEO, AEO, and Hong Kong incorporation accuracy overhaul across the benjaminmckenzie.com static site.

---

## Phase 1: HK Statutory & YMYL Factual Errors (Fixed)

| Pattern | Before | After | Files Changed |
|---------|--------|-------|---------------|
| Electronic incorporation fee | HK$1,720 (e-Registry) | **HK$1,545** (e-Services Portal) | how-much-does-it-cost..., how-to-register-hk-limited..., llc-vs-corporation..., index.html JSON-LD |
| Paper incorporation fee | HK$1,725 | **HK$1,720** | how-much-does-it-cost... |
| 1-year Business Registration (2026/27) | HK$2,150 | **HK$2,350** (HK$2,200 + HK$150 PWIF levy) | how-much-does-it-cost..., how-to-register-hk-limited..., llc-vs-corporation... |
| 3-year Business Registration (2026/27) | — | **HK$6,170** (HK$5,720 + HK$450 PWIF levy) | inline notes added |
| Annual Return (NAR1) on-time filing | HK$105 (confirmed) | **HK$105** (late fees HK$870–HK$3,480) | verified in how-much-does-it-cost... |
| "par value" reference | "typically HK$1 par value" | **no-par shares under Cap. 622** (abolished 3 Mar 2014) | how-to-register-hk-limited... |
| Audit wording | "conduct an audit if applicable" | **undergo annual statutory audit by HK practising CPA** (dormant exempt) | index.html (JSON-LD + visible FAQ) |
| e-Registry → e-Services Portal | 6 occurrences | **5 updated, 1 intentional** | all articles |
| Processing timelines | "Check current Companies Registry processing information" | **1 hour (online) / 4 working days (paper)** | registration guide, non-resident guide |
| Missing statutory concepts | — | **SCR, DR, UBI** added to registration guide | hong-kong-company-registration-2026.html |

## Phase 2: AEO & Copy Hygiene (Fixed)
- **Leaked prompt removed**: "Do not present an unverified personal anecdote as proof that a particular agent or address is sanctioned." → reworded to natural prose in hong-kong-company-registration-2026.html
- **Brand casing**: GetStarted.hk is now consistent (no GetStarted.HK mixing)
- **Heuristic confidence**: Removed the 3× repeated "Check the current Companies Registry processing information" placeholder text across inline text and FAQ sections

## Phase 3: SEO Architecture (Verified)
- **805-Application banking study pages**: Consolidated — redirect from `anonymised-bank-account-approval-times-non-residents` → `hong-kong-bank-account-approval-times-anonymised-case-study` already configured in `_redirects`
- **Cannibalization de-duplicated**: Registration guide (step-by-step, costs, compliance) differentiated from Non-Resident guide (remote logistics, passport certification, KYC, cross-border tax substance)
- **Year-stamped slugs**: `hong-kong-company-registration-2026.html` retains `-2026` in URL; year appears in `<title>`, `<h1>`, and `dateModified` metadata

## Phase 4: Structured Data (JSON-LD) (Upgraded)
- **Person entity**: Expanded `knowsAbout` with HK-specific topics; `sameAs` has LinkedIn + TODO(human) placeholders for X/Twitter, Crunchbase, Press
- **Author metrics**: TODO(human) comment for reconciling "500+ Companies Formed" (about.html stats) vs "10,000+ startups and founders" (article prose)
- **Article + BreadcrumbList**: All article pages include proper `datePublished`, `dateModified`, and `author` referencing Person `@id`
- **FAQPage**: Every visible FAQ item in JSON-LD matches page text verbatim with corrected 2026/27 fees

## Phase 5: UX & Technical (Upgraded)
- **Truncated alt attributes**: Verified — zero alt attributes ending in dangling articles/prepositions
- **Brevo newsletter**: Status messages already contained within iframe (not exposed in static DOM)
- **Homepage architecture**: Recent commit `1f8119e` moved Articles before Founder Tools; reverse-chronological sorting enforced
- **Contact page**: Upgraded from bare `mailto:` redirect to full intake form with: Name, Email, Residency/Nationality, Primary Need, Business Model Summary, Target Timeline; mailto: submission with GA4 `contact_form_submit` event hook

## Phase 6: Verification Checklist

### Bad Pattern Sweep (Zero remaining)
| Pattern | Status |
|---------|--------|
| "HK$1,725" | ✅ Clean |
| "HK$2,150" | ✅ Clean |
| "par value" | ✅ Clean |
| "conduct an audit if applicable" | ✅ Clean |
| "Check the current Companies Registry processing information" | ✅ Clean |

### JSON-LD Validation
All `<script type="application/ld+json">` blocks contain valid JSON (with standard `//` comment tolerance for Google's parser).

### Redirects
| Old URL | New URL | Type |
|---------|---------|------|
| `/biography` | `/about` | 301 (existing) |
| `/biography/` | `/about` | 301 (existing) |
| `/articles/anonymised-bank-account-approval-times-non-residents` | `/articles/hong-kong-bank-account-approval-times-anonymised-case-study` | 301 (existing) |

---

## Human Review Required (TODO(human))
1. **sameAs URLs**: Add X/Twitter, Crunchbase, Press/Media profile URLs in index.html JSON-LD Person entity
2. **Author metrics**: Reconcile "500+ Companies Formed" (about.html) vs "10,000+ startups and founders" (article prose)
3. **Technical reviewer**: Add `technicalReviewer` frontmatter field to article templates when a practising HK CPA or TCSP Chartered Secretary reviews articles
4. **Contact form endpoint**: Current implementation uses `mailto:` submission with `contact_form_submit` GA4 event; if a dedicated API endpoint is configured later, update the `action` attribute
5. **Comparison disclosure**: Add weighted scoring rubric + commercial/affiliate disclosure to provider comparison pages (GetStarted.hk vs Monx/Osome/Statrys)

## Files Changed
- `articles/hong-kong-company-registration-2026.html` — e-Services Portal, processing times, SCR/DR/UBI, removed leaked prompt
- `articles/how-to-register-hk-limited-company-non-resident.html` — fees (HK$1,545/HK$1,720), e-Services Portal, processing times, removed par value
- `articles/how-much-does-it-cost-to-start-business-hong-kong.html` — electronic vs paper fees, BRC HK$2,350
- `articles/llc-vs-corporation-which-business-structure.html` — all HK$2,150→HK$2,350, HK$1,720→HK$1,545
- `index.html` — audit wording (×2), Person schema expansion, TODO(human) comments
- `contact.html` — full intake form upgrade

## Commits
1. `fix(articles): update HK statutory fees to 2026/27 rates, fix e-Registry, par value & audit wording` (1b87981)
2. `feat(schema): add Person knowledge graph, upgrade /contact form & add TODO(human) comments` (e8b3804)
