# Inspiration Mira

Skill ecosystem for competitive ad case search and analysis, built for XFN teams.

## Structure

```
├── inspiration-smart-search/     # Main skill (single deployable unit)
│   ├── SKILL.md                  # Data retrieval, Q1-Q5 dialog, U/A/P/C analysis logic
│   └── generate_report.py       # HTML report generation (Mobbin-style) — edit this for visual changes
├── competitive-ad-html-report/   # [Legacy] Standalone sub-skill reference (kept for history)
│   ├── SKILL.md
│   ├── generate_report.py
│   ├── run.sh
│   └── example_input.json
└── CHANGELOG.md                  # Version history
```

## Current Version

- **inspiration-smart-search**: v2.4 (merged, single skill)

## Data Sources

1. **[Ads Journey] Case Collection 2026** (Lark Base) — provides individual ad cases
2. **Ad Framework Playbook** (Feishu Docx) — provides U/A/P/C terminology and definitions

## Deployment

Skills are deployed via Mira's skill_write API. Each update:
1. Edit SKILL.md (and/or generate_report.py)
2. Update CHANGELOG.md
3. Commit and push to this repo
4. Package into zip and deploy to Mira
