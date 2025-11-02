# Website Automation Scripts

This directory contains automation scripts for maintaining Samuel Soutullo's academic website.

## Available Scripts

### `update_publications.py`

Automatically fetches publication metadata from external sources and updates `_data/publications.yml`.

**External IDs:**
- Google Scholar: `Bp-a2WgAAAAJ`
- ORCID: `0009-0000-1321-3847`

**Installation:**
```bash
pip install scholarly orcid-python pyyaml
```

**Usage:**
```bash
python scripts/update_publications.py
```

**Features:**
- Fetches publications from Google Scholar
- Optional ORCID integration
- Merges with existing publications (avoids duplicates)
- Automatically sorts by year
- Preserves manual edits and highlights

**Notes:**
- Google Scholar may rate-limit requests
- ORCID API requires authentication for full access
- Manual review recommended after automated updates

## Future Automation Ideas

1. **Profile Image Optimizer**
   - Automatically resize and optimize images in `images/`
   - Generate responsive image variants

2. **Bio Updater**
   - Sync bio information from ORCID profile
   - Update contact information

3. **Analytics Reporter**
   - Generate monthly reports of publication citations
   - Track h-index and i10-index changes

4. **Link Checker**
   - Verify all external links in publications
   - Check for broken arXiv/DOI links

5. **Newsletter Generator**
   - Create blog posts from recent publications
   - Auto-generate research update summaries

## Cron Job Setup

To run publication updates automatically:

```bash
# Edit crontab
crontab -e

# Add line (runs weekly on Sundays at 2 AM)
0 2 * * 0 cd /path/to/samuelss1996.github.io && python scripts/update_publications.py
```

## Contributing

When adding new automation scripts:
1. Add documentation in this README
2. Include error handling
3. Preserve existing data
4. Log all changes
5. Test thoroughly before deployment
