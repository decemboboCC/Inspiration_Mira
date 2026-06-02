# Inspiration Mira

Skill ecosystem for competitive ad case search and analysis, built for XFN teams.

## Structure

```
├── inspiration-smart-search/     # Main skill: data retrieval, Q1-Q5 dialog, U/A/P/C analysis
│   └── SKILL.md
├── competitive-ad-html-report/   # Sub-skill: HTML report generation (Mobbin-style)
│   ├── SKILL.md
│   ├── generate_report.py
│   ├── run.sh
│   └── example_input.json
└── CHANGELOG.md                  # Version history
```

## Current Version

- **inspiration-smart-search**: v2.3
- **competitive-ad-html-report**: v1.1.0

## Data Sources

1. **[Ads Journey] Case Collection 2026** (Lark Base) — provides individual ad cases
2. **Ad Framework Playbook** (Feishu Docx) — provides U/A/P/C terminology and definitions

## Deployment

Skills are deployed via Mira's skill_write API. Each update:
1. Edit SKILL.md (and/or generate_report.py)
2. Update CHANGELOG.md
3. Commit and push to this repo
4. Package into zip and deploy to Mira
