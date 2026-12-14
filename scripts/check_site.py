#!/usr/bin/env python3
"""Sanity checks for the structured HiveMind public static site:
- Control characters & README formatting hygiene
- JSON / XML validity (root + assets/data)
- Required SEO/OpenGraph meta & accessibility guards across ALL public portal pages
- Zero broken local relative links / asset paths across ALL public portal pages
- 5-language i18n key parity in both assets/js/site.js and hivemind_at_home_state.json
- Dashboard embedded STATE & SHA-256 hash integrity
"""
import hashlib
import json
import pathlib
import re
import sys
import urllib.parse
import xml.dom.minidom as minidom

root = pathlib.Path(__file__).resolve().parent.parent
errors = []

PORTAL_PAGES = [
    "index.html",
    "jepa-x.html",
    "benchmarks.html",
    "join.html",
    "ecosystem.html",
]
ALL_CHECKED_HTML = PORTAL_PAGES + ["hivemind_at_home_dashboard.html", "404.html"]

# 1. Control characters & README hygiene
for name in ["README.md"] + ALL_CHECKED_HTML:
    p = root / name
    if not p.exists():
        errors.append(f"missing required file: {name}")
        continue
    text = p.read_bytes().decode("utf-8")
    for m in re.finditer(r"[\x00-\x08\x0b-\x1f]", text):
        line = text.count("\n", 0, m.start()) + 1
        errors.append(f"{name}:{line}: control character {m.group()!r} (unescaped LaTeX backslash?)")
    if name == "README.md":
        for m in re.finditer(r"(?m)^(ightarrow|lpha|ext\{|imes|eq\b|abla|u\$)", text):
            errors.append(
                f"README.md:{text.count(chr(10), 0, m.start()) + 1}: line starts with a LaTeX tail ({m.group()!r})"
            )
        if "\t" in text:
            errors.append("README.md: tab character found")

# 2. JSON validity (root + assets/data)
json_files = list(root.glob("*.json")) + list((root / "assets" / "data").glob("*.json"))
for f in sorted(json_files):
    try:
        json.loads(f.read_text(encoding="utf-8"))
    except ValueError as e:
        errors.append(f"{f.relative_to(root)}: invalid JSON: {e}")

# 3. XML sitemap validity
try:
    minidom.parse(str(root / "sitemap.xml"))
except Exception as e:
    errors.append(f"sitemap.xml: {e}")

# 4. SEO, accessibility & local relative link integrity across all portal pages
for name in PORTAL_PAGES:
    p = root / name
    if not p.exists():
        continue
    html = p.read_text(encoding="utf-8")
    for needle in ['rel="canonical"', 'property="og:title"', 'name="description"', 'class="skip-link"', 'aria-level="1"']:
        if needle not in html:
            errors.append(f"{name}: missing {needle}")
    if name == "index.html":
        for needle in ['id="join-roles"', "role consumer", "role producer", "role prosumer", "role trainer"]:
            if needle not in html:
                errors.append(f"index.html: missing {needle}")
    for tag in re.findall(r"<(?:canvas|svg)\b[^>]*>", html):
        if "aria-label" not in tag and "aria-hidden" not in tag:
            errors.append(f"{name}: canvas/svg without aria-label or aria-hidden: {tag[:70]}")
    for tag in re.findall(r"<img\b[^>]*>", html):
        if "alt=" not in tag:
            errors.append(f"{name}: img without alt: {tag[:70]}")
    for attr, ref in re.findall(r'(href|src)="([^"]+)"', html):
        if ref.startswith(("http://", "https://", "#", "mailto:", "steam:", "data:", "javascript:")):
            continue
        clean = urllib.parse.urlsplit(ref).path
        if not clean or clean == "./":
            continue
        if clean.startswith("/"):
            errors.append(f"{name}: root-absolute {attr} breaks project-site GitHub Pages: {ref}")
            continue
        target = (root / clean).resolve()
        if not target.exists():
            errors.append(f"{name}: broken local {attr}: {ref}")

# 5. Dashboard accessibility, embedded STATE & SHA-256 consistency
dash_path = root / "hivemind_at_home_dashboard.html"
dash_html = dash_path.read_text(encoding="utf-8")
for needle in ['rel="canonical"', 'property="og:title"', 'name="description"', 'class="skip-link"', 'aria-level="1"']:
    if needle not in dash_html:
        errors.append(f"hivemind_at_home_dashboard.html: missing {needle}")
for tag in re.findall(r"<(?:canvas|svg)\b[^>]*>", dash_html):
    if "aria-label" not in tag and "aria-hidden" not in tag:
        errors.append("hivemind_at_home_dashboard.html: canvas/svg without aria-label or aria-hidden: " + tag[:70])
for tag in re.findall(r"<img\b[^>]*>", dash_html):
    if "alt=" not in tag:
        errors.append("hivemind_at_home_dashboard.html: img without alt")

state = json.loads((root / "hivemind_at_home_state.json").read_text(encoding="utf-8"))
m = re.search(r"var STATE = (\{.*?\});\n", dash_html, re.S)
if not m or json.loads(m.group(1)) != state:
    errors.append("hivemind_at_home_dashboard.html embedded STATE differs from hivemind_at_home_state.json")
body = {k: v for k, v in state.items() if k != "dashboard_state_sha256"}
if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != state.get("dashboard_state_sha256"):
    errors.append("dashboard_state_sha256 does not match hivemind_at_home_state.json contents")

langs = state["i18n_dictionary"]
base = set(langs["en"])
for code, d in langs.items():
    if set(d) != base:
        errors.append(f"state i18n[{code}] keys differ from en: {sorted(set(d) ^ base)}")

# 6. Check 5-language parity in assets/js/site.js
site_js = (root / "assets" / "js" / "site.js").read_text(encoding="utf-8")
m_i18n = re.search(r"var I18N = (\{.*?\n  \});", site_js, re.S)
if not m_i18n:
    errors.append("assets/js/site.js: could not locate I18N block")
else:
    lang_blocks = re.findall(r"\n    (en|fr|zh|es|de): \{\n(.*?)\n    \}", m_i18n.group(1), re.S)
    parsed = {code: set(re.findall(r"^\s+([a-z0-9_]+):", blk, re.M)) for code, blk in lang_blocks}
    if set(parsed.keys()) != {"en", "fr", "zh", "es", "de"}:
        errors.append(f"assets/js/site.js: expected 5 languages, found {sorted(parsed.keys())}")
    else:
        en_keys = parsed["en"]
        for code, ks in parsed.items():
            if ks != en_keys:
                errors.append(f"assets/js/site.js I18N[{code}] keys differ from en: {sorted(ks ^ en_keys)}")

print("\n".join(errors) or "all site checks passed")
sys.exit(1 if errors else 0)
