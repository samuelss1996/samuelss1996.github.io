#!/usr/bin/env python3
"""
Publication Data Updater for Samuel Soutullo's Academic Website

This script helps maintain the _data/publications.yml file by fetching
publication metadata from external sources (Google Scholar, ORCID, etc.)

Usage:
    python scripts/update_publications.py

External IDs:
    - Google Scholar: Bp-a2WgAAAAJ
    - ORCID: 0009-0000-1321-3847

Requirements:
    - scholarly (for Google Scholar): pip install scholarly
    - orcid (for ORCID): pip install orcid-python
"""

import yaml
from pathlib import Path

# Configuration
SCHOLAR_ID = "Bp-a2WgAAAAJ"
ORCID_ID = "0009-0000-1321-3847"
PUBLICATIONS_FILE = Path(__file__).parent.parent / "_data" / "publications.yml"

def fetch_from_scholar():
    """
    Fetch publications from Google Scholar
    
    Install: pip install scholarly
    """
    try:
        from scholarly import scholarly
        
        print(f"Fetching publications from Google Scholar (ID: {SCHOLAR_ID})...")
        author = scholarly.search_author_id(SCHOLAR_ID)
        author = scholarly.fill(author)
        
        publications = []
        for pub in author['publications']:
            pub_filled = scholarly.fill(pub)
            
            # Extract metadata
            title = pub_filled['bib'].get('title', 'Unknown Title')
            authors = pub_filled['bib'].get('author', 'Unknown Authors')
            venue = pub_filled['bib'].get('venue', 'Unknown Venue')
            year = pub_filled['bib'].get('pub_year', 'Unknown Year')
            abstract = pub_filled['bib'].get('abstract', '')
            
            # Try to get a link
            link = pub_filled.get('pub_url', '')
            if not link and 'eprint_url' in pub_filled:
                link = pub_filled['eprint_url']
            
            publications.append({
                'title': title,
                'authors': authors,
                'venue': venue,
                'year': int(year) if str(year).isdigit() else year,
                'link': link,
                'description': abstract[:200] + '...' if len(abstract) > 200 else abstract,
                'highlight': 0
            })
        
        return publications
    
    except ImportError:
        print("Error: 'scholarly' package not installed.")
        print("Install with: pip install scholarly")
        return []
    except Exception as e:
        print(f"Error fetching from Google Scholar: {e}")
        return []

def fetch_from_orcid():
    """
    Fetch publications from ORCID
    
    Install: pip install orcid-python
    """
    try:
        import orcid
        
        print(f"Fetching publications from ORCID (ID: {ORCID_ID})...")
        # Note: ORCID API requires authentication for detailed records
        # This is a simplified example
        
        api = orcid.PublicAPI('APP_ID', 'APP_SECRET')  # Replace with actual credentials
        search_results = api.search(f'orcid:{ORCID_ID}')
        
        # Process results...
        publications = []
        
        return publications
    
    except ImportError:
        print("Error: 'orcid' package not installed.")
        print("Install with: pip install orcid-python")
        return []
    except Exception as e:
        print(f"Error fetching from ORCID: {e}")
        return []

def load_current_publications():
    """Load existing publications from YAML file"""
    if PUBLICATIONS_FILE.exists():
        with open(PUBLICATIONS_FILE, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or []
    return []

def save_publications(publications):
    """Save publications to YAML file"""
    with open(PUBLICATIONS_FILE, 'w', encoding='utf-8') as f:
        yaml.dump(publications, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    print(f"Publications saved to {PUBLICATIONS_FILE}")

def merge_publications(existing, new):
    """
    Merge new publications with existing ones, avoiding duplicates
    """
    # Create a set of existing titles (normalized)
    existing_titles = {pub['title'].lower().strip() for pub in existing}
    
    merged = existing.copy()
    added_count = 0
    
    for pub in new:
        if pub['title'].lower().strip() not in existing_titles:
            merged.append(pub)
            added_count += 1
            print(f"  + Added: {pub['title']}")
    
    print(f"\nTotal: {added_count} new publications added")
    return merged

def main():
    """Main function to update publications"""
    print("=" * 70)
    print("Publication Data Updater")
    print("=" * 70)
    
    # Load existing publications
    existing_pubs = load_current_publications()
    print(f"\nCurrent publications: {len(existing_pubs)}")
    
    # Fetch from sources
    print("\n" + "=" * 70)
    new_pubs = []
    
    # Try Google Scholar
    scholar_pubs = fetch_from_scholar()
    new_pubs.extend(scholar_pubs)
    
    # Try ORCID (uncomment when configured)
    # orcid_pubs = fetch_from_orcid()
    # new_pubs.extend(orcid_pubs)
    
    if not new_pubs:
        print("\nNo new publications fetched.")
        print("This could be due to:")
        print("  1. Missing dependencies (install 'scholarly' or 'orcid-python')")
        print("  2. API rate limits")
        print("  3. Network issues")
        return
    
    # Merge and save
    print("\n" + "=" * 70)
    print("Merging publications...")
    merged_pubs = merge_publications(existing_pubs, new_pubs)
    
    # Sort by year (descending)
    merged_pubs.sort(key=lambda x: x.get('year', 0), reverse=True)
    
    # Save to file
    save_publications(merged_pubs)
    
    print("\n" + "=" * 70)
    print("Update complete!")
    print("=" * 70)

if __name__ == "__main__":
    main()
