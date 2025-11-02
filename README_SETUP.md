# Samuel Soutullo — LiDAR Research Portfolio

This is the academic portfolio website for **Samuel Soutullo**, predoctoral researcher at CiTIUS (Research Centre on Intelligent Technologies), University of Santiago de Compostela, Spain.

## 🎯 About This Site

This website showcases research on 3D LiDAR sensing, intrinsic calibration, and lossless range-image generation, with a focus on the **ALICE-LRI** project.

## 🌐 External Profiles

* **Google Scholar:** [https://scholar.google.es/citations?user=Bp-a2WgAAAAJ](https://scholar.google.es/citations?user=Bp-a2WgAAAAJ)
* **ORCID:** [https://orcid.org/0009-0000-1321-3847](https://orcid.org/0009-0000-1321-3847)
* **LinkedIn:** [https://www.linkedin.com/in/samuel-soutullo/](https://www.linkedin.com/in/samuel-soutullo/)
* **GitHub:** [https://github.com/samuelsoutullo](https://github.com/samuelsoutullo)

## 📁 Site Structure

```
_pages/
  ├── about.md          # Main landing page with bio
  ├── research.md       # Detailed research overview and ALICE-LRI project
  ├── teaching.md       # Teaching activities and supervision
  ├── cv.md            # Curriculum Vitae
  └── contact.md        # Contact information and professional profiles

_data/
  ├── publications.yml  # Publication metadata (auto-updatable)
  └── navigation.yml    # Site navigation structure

_posts/
  └── 2025-01-01-welcome.md  # Welcome blog post

_config.yml             # Main site configuration
```

## 🔧 Content Management

### Publications

Publications are managed in `_data/publications.yml` and automatically rendered on the Research and Publications pages. Each entry includes:

```yaml
- title: "Paper Title"
  authors: "Author List"
  venue: "Conference/Journal Name"
  year: 2025
  link: "https://arxiv.org/abs/..."
  description: "Brief description"
  highlight: 1  # 1 for featured, 0 for regular
```

### Automation

The site can be automatically updated by:

1. **Fetching publications** from Google Scholar (ID: `Bp-a2WgAAAAJ`) or ORCID (ID: `0009-0000-1321-3847`)
2. **Updating** `_data/publications.yml` with new entries
3. **Regenerating** publication listings on relevant pages

### Adding Blog Posts

Create new Markdown files in `_posts/` following the naming convention:
```
YYYY-MM-DD-post-title.md
```

With front matter:
```yaml
---
title: "Post Title"
date: YYYY-MM-DD
categories: [blog]
tags: [LiDAR, Research, etc.]
---
```

## 🚀 Local Development

```bash
# Install dependencies
bundle install

# Serve locally
bundle exec jekyll serve

# View at http://localhost:4000
```

## 📦 Deployment

This site is deployed via GitHub Pages. Any commit to the `master` branch automatically triggers a rebuild.

## 🎨 Theme

Based on the [academicpages](https://github.com/academicpages/academicpages.github.io) template, forked from [Minimal Mistakes Jekyll Theme](https://mmistakes.github.io/minimal-mistakes/).

## 📝 License

Site content: © Samuel Soutullo  
Theme: MIT License (see LICENSE file)

## 🔄 Maintenance Notes

### Profile Images
- Main profile image: `images/profile.png`
- Research diagrams: `images/lidar-diagram.png` (placeholder)

### External Data Sources
- **Google Scholar ID:** `Bp-a2WgAAAAJ`
- **ORCID ID:** `0009-0000-1321-3847`

These can be used to programmatically fetch publication metadata and update the site.

---

**Last Updated:** January 2025  
**Maintained by:** Samuel Soutullo  
**Institution:** CiTIUS, University of Santiago de Compostela
