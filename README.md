# OHQS Bilingual Scope & Permit Readiness Wizard (`instabids/ohqs-bilingual-scope-wizard`)

Zero-dependency, zero-cookie, **100% client-side** English & Spanish (`EN` / `ES`) homeowner scope and municipal `.gov` permit readiness wizard powered by **Open Home Quote Standard (OHQS v1.7.0)** — bundling all **47 bilingual trade forms** and **57 published flagship `.gov` city overlays across 35 U.S. states + DC and 43 cities**.

Maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

- **Live Bilingual Wizard (GitHub Pages):** [instabids.github.io/ohqs-bilingual-scope-wizard](https://instabids.github.io/ohqs-bilingual-scope-wizard/)
- **Live Bid-Sheet Builder on `instabids.ai`:** [instabids.ai/us/scope-checklists/contractor-bid-sheet-builder](https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder)
- **Live Coverage Matrix on `instabids.ai`:** [instabids.ai/us/scope-checklists/coverage](https://instabids.ai/us/scope-checklists/coverage)
- **Upstream OHQS v1.7.0 Standard:** [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard)

## Features & Boundaries

- **Instant English / Español (`EN` / `ES`) Switch:** Every UI step, conditional OHQS v1.7.0 question, option, `"Not sure"` / `"No estoy seguro"` path, permit summary, and export updates live in memory.
- **47 Bilingual Forms + 57 Flagship `.gov` Overlays (35 States + DC / 43 Cities):** Automatically highlights municipal `.gov` permit overlays matching your selected trade, displays verbatim official public disclaimers and SHA-256 capture hashes, and provides a nationwide pre-permit checklist for any U.S. city.
- **Print / PDF, Bilingual Markdown (`.md`), and OHQS JSON (`.json`) Exports:** Generate a clean contractor-ready scope and permit readiness brief in English or Spanish.
- **Zero Cookies, Zero Browser Storage, Zero Invented Prices:** Runs 100% locally in browser memory with zero tracking, zero PII storage, and zero price estimates.

## Validation

```bash
python3 tests/validate_wizard.py
```

## Licenses

- **Wizard HTML/CSS/JS Code & Validation Script:** [MIT License](LICENSE)
- **Bundled OHQS v1.7.0 Bilingual Forms & City Overlays:** [CC BY 4.0](DATA-LICENSE.md)
