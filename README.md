# OHQS Bilingual Scope & Permit Readiness Wizard (`instabids/ohqs-bilingual-scope-wizard`)

Zero-dependency, zero-cookie, **100% client-side** English & Spanish (`EN` / `ES`) homeowner scope and municipal `.gov` permit readiness wizard powered by **Open Home Quote Standard (OHQS v1.15.0)** — bundling all **87 bilingual trade forms** and **77 published flagship `.gov` city overlays across 45 U.S. states + DC and 63 cities**.

Maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

- **Live Bilingual Wizard (GitHub Pages):** [instabids.github.io/ohqs-bilingual-scope-wizard](https://instabids.github.io/ohqs-bilingual-scope-wizard/)
- **Live Bid-Sheet Builder on `instabids.ai`:** [instabids.ai/us/scope-checklists/contractor-bid-sheet-builder](https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder)
- **Live Coverage Matrix on `instabids.ai`:** [instabids.ai/us/scope-checklists/coverage](https://instabids.ai/us/scope-checklists/coverage)
- **Upstream OHQS v1.15.0 Standard:** [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard)

## Features & Boundaries

- **Instant English / Español (`EN` / `ES`) Switch:** Every UI step, conditional OHQS v1.15.0 question, option, `"Not sure"` / `"No estoy seguro"` path, permit summary, and export updates live in memory.
- **87 Adaptive Bilingual Forms + 77 Flagship `.gov` Overlays (45 States + DC / 63 Cities):** Automatically hides heavy municipal permit clutter on routine light jobs (`complexity_tier: "light"` / `permit_relevance: "none"`) with a 1-tap override toggle, highlights municipal `.gov` permit overlays matching your selected trade, displays verbatim official public disclaimers and SHA-256 capture hashes, and provides a nationwide pre-permit checklist for any U.S. city.
- **1-Tap Send to Any Contractor (Print / PDF, Bilingual Markdown `.md`, and OHQS JSON `.json`):** Generate a clean contractor-ready scope and permit readiness brief in English or Spanish.
- **Zero Cookies, Zero Browser Storage, Zero Invented Prices:** Runs 100% locally in browser memory with zero tracking, zero PII storage, and zero price estimates.

## Validation

```bash
python3 tests/validate_wizard.py
```

## Licenses

- **Wizard HTML/CSS/JS Code & Validation Script:** [MIT License](LICENSE)
- **Bundled OHQS v1.15.0 Bilingual Forms & City Overlays:** [CC BY 4.0](DATA-LICENSE.md)
