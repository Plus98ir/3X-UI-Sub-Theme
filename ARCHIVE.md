# 3X-UI-Sub-Theme — ARCHIVE.md

## 2026-12-19
- Added 2 new Glassmorphism themes alongside Classic (`sub.html`): `themes/liquid-glass/sub.html` (Apple Liquid Glass / VisionOS spatial style) and `themes/aurora-frost/sub.html` (Northern Lights mesh + frosted glass). Both keep 100% of `sub.html` functionality, zero external requests, bilingual FA/EN, RTL/LTR, Dark/Light.
- Updated `tools/make_demo.py` and `tools/make_zip.py` to build per-theme demos (`docs/demo/<slug>/index.html`) and same-origin downloads (`docs/download/3X-UI-Sub-Theme-<slug>.zip`, `docs/download/<slug>/sub.html`).
- Captured theme screenshots (`docs/img/theme-liquid-glass.png`, `docs/img/theme-aurora-frost.png`) and added a clickable **Themes** gallery + interactive install/download **Modal** + live demo theme switcher pills to `docs/index.html`. Fixed Install grid `<pre>` overflow (`minmax(0, 1fr)` + `min-width: 0`) and modal z-index above `support.js`. Pushed `064a987`.

## 2026-11-11
- Saila (our own app) added as a featured card: Android = intent:// pinned to `ir.plus98.saila` (Saila shares the v2rayng:// scheme) with fallback to corenetbase.com/Saila/, plus download button; Windows = copy (Ctrl+V in Saila) + latest `Saila-windows-64.zip`. Pushed 3de9ebb, uploaded to the Turkey + Iran panels (`/etc/3x-ui/sub_templates/my-theme/sub.html`, backups `sub.html.bak-2026-11-11`), verified live, Sadeq OK'd it.
- Site Download fixed: the button pointed at raw.githubusercontent.com (cross-origin, so the browser opened the file instead of saving it). Now "Download ZIP" (`docs/download/3X-UI-Sub-Theme.zip`: sub.html + READMEs + LICENSE) and "or just sub.html" (`docs/download/sub.html`), both same-origin with `download`. Built by new `tools/make_zip.py`. READMEs link to them too.
- Live demo fixed: `#demo` id sat on the FA-only heading (hidden in EN), so nothing happened. Button now opens `demo/?lang=<lang>` in a new tab; `#demo` moved to a section wrapping the demo.
- Project created: sub.html, demo, screenshots, cover, bilingual page, READMEs, MIT, site `descriptions.json` entry.
