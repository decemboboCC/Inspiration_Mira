# Changelog

All notable changes to the Inspiration Smart Search skill ecosystem are documented here.

---

## [v2.4] - 2026-06-02

### inspiration-smart-search
- **Changed**: Merged `competitive-ad-html-report` into main skill package — `generate_report.py` now lives alongside SKILL.md in the same zip
- **Changed**: Call path updated from external skill path to `$SKILL_DIR/generate_report.py` (relative to skill install directory)
- **Added**: Multi-signal joint interpretation rule (v2.3 carry-over)
- **Note**: HTML rendering logic remains decoupled in `generate_report.py` — change HTML styles by editing only that file, without touching SKILL.md

---

## [v2.3] - 2026-06-02

### inspiration-smart-search
- **Added**: Multi-signal joint interpretation rule — case analysis must combine text descriptions AND image/video content (Global Rule #11, Workflow Step 8)
- **Added**: Output discipline rule (Section 4.3) — internal notes/annotations must never appear in user-facing Q1-Q5 output
- **Fixed**: Q1-Q5 questions completely rewritten to align with U/A/P/C framework:
  - Q1 = User stage (Awareness/Consideration/Conversion)
  - Q2 = Advertiser type
  - Q3 = Creative format (Video/Image/Carousel, with dynamic industry expansion)
  - Q4 = Product type
  - Q5 = Time window
- **Fixed**: Format hard constraint — options must use A/B/C/D lettering (not numbers/circled digits), one option per line (vertical layout)

### competitive-ad-html-report (v1.1.0)
- **Added**: Media clarity requirements section
- **Changed**: Image max width from 480px to 1080px, JPEG quality=90
- **Changed**: Video must not be compressed — use original file directly
- **Changed**: Poster extraction via PyAV at 25% position, max 1080px, quality=90
- **Changed**: Max HTML file size raised from 15MB to 50MB

---

## [v2.0] - 2026-06-01

### inspiration-smart-search
- **Changed**: Data source switched to [Ads Journey] Case Collection Lark Base + Ad Framework Playbook (replacing IM group messages)
- **Added**: Q1-Q5 multi-select pre-analysis dialog with conflict detection and bilingual support
- **Changed**: Output format changed to HTML report (replacing Feishu docs)
- **Added**: HTML rendering decoupled into independent `competitive-ad-html-report` skill

### competitive-ad-html-report (v1.0.0)
- **Added**: Initial version — Mobbin-style HTML report generator
- **Added**: Responsive layout, hover video playback, VIDEO/IMAGE badges
- **Added**: Base64 inline media, 9:19 mobile card aspect ratio

---

## [v1.0] - 2026-05-31

### inspiration-smart-search
- Initial version
- Data source: IM group messages
- Output: Feishu document
- Pre-analysis: single template field completion
