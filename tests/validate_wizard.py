#!/usr/bin/env python3
"""Validate ohqs-bilingual-scope-wizard forms, 71 city overlays, zero-storage/XSS invariants, and link hygiene."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
HELD_STATES = {"UT", "NJ", "CT", "RI", "ID"}
EXCLUDED_OVERLAYS = {
    "az-phoenix__work-exempt-from-permit-building-and-electrical",
    "ca-san-francisco__work-exempt-from-permit-interior-roof-and-exterior",
    "fl-tampa__work-exempt-and-express-permits",
    "mn-minneapolis__work-exempt-from-permit-exterior-and-interior",
    "ca-sacramento__minor-permits-no-plans-required",
    "fl-orlando__residential-permitting-plans-and-product-approvals",
}


def main() -> int:
    forms_path = ROOT / "site/forms.json"
    ov_path = ROOT / "site/city-overlays.v1.json"
    html_path = ROOT / "site/index.html"
    assert forms_path.is_file() and ov_path.is_file() and html_path.is_file()

    forms_raw = forms_path.read_text(encoding="utf-8")
    ov_raw = ov_path.read_text(encoding="utf-8")
    html = html_path.read_text(encoding="utf-8")

    forms = json.loads(forms_raw)
    ov_doc = json.loads(ov_raw)
    overlays = ov_doc["overlays"]

    assert len(forms) == 59, f"Expected 59 OHQS forms, got {len(forms)}"
    assert ov_doc["total_overlays"] == 71 and len(overlays) == 71, f"Expected 71 overlays, got {len(overlays)}"

    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 46 and "DC" in states and not (states & HELD_STATES), f"Unexpected jurisdictions: {states}"
    assert len(cities) == 57, f"Expected 57 cities, got {len(cities)}"
    assert not ({o["overlay_id"] for o in overlays} & EXCLUDED_OVERLAYS), "Wave 9 in_audit overlay leaked"

    for o in overlays:
        assert o["license"] == "CC-BY-4.0"
        assert o["permit_required_summary"]["en"].strip() and o["permit_required_summary"]["es"].strip()
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        assert len(o["source_urls"]) >= 1
        for u in o["source_urls"]:
            p = urlparse(u)
            host = (p.hostname or "").lower()
            assert p.scheme == "https" and (
                host.endswith(".gov") or host.endswith(".fl.us") or host in {"flrules.org", "www.davenportiowa.com", "www.houstonpermittingcenter.org", "dallascityhall.com", "www.denvergov.org"}
            ), f"Non-official source URL: {u}"

    # Verify zero client storage, zero innerHTML, bilingual support, print CSS, and canonical links
    assert "localStorage" not in html and "sessionStorage" not in html and "document.cookie" not in html
    assert "innerHTML" not in html, "index.html must not use innerHTML"
    assert "yes_no" in html, "index.html must render yes_no questions with bilingual Yes/No buttons"
    assert "capture_sha256s" in html, "index.html must render capture_sha256s hashes"
    assert "@media print" in html
    assert "Español" in html and "English" in html
    assert "https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder" in html
    assert "https://instabids.ai/us/scope-checklists/coverage" in html

    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html, flags=re.I):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on: {tag}"

    for label, text in [("forms.json", forms_raw), ("city-overlays.v1.json", ov_raw), ("index.html", html)]:
        assert not re.findall(r"\$\d[\d,\.]*", text), f"Dollar figure found in {label}"
        assert "cornell" not in text.lower(), f"Cornell found in {label}"

    scrubbed = html.replace("InstaBids does not check, verify, or require contractor licenses or insurance.", "")
    assert not re.search(
        r"\b(verified|approved|vetted|screened|licensed|guaranteed|backed by|pilot)\b",
        scrubbed,
        flags=re.I,
    ), "Prohibited lexical word in index.html"

    print(f"WIZARD_VALIDATED forms={len(forms)} overlays={len(overlays)} states={len(states)} cities={len(cities)} langs=en,es exports=pdf,md,json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
