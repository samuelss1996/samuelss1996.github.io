# 🚀 Quick Start Guide - Samuel Soutullo's Academic Website

## ✅ What Has Been Done

Your academicpages website is now **ready for deployment** with complete content about your LiDAR research and the ALICE-LRI project.

### Generated Content

| Category | Files | Status |
|----------|-------|--------|
| **Pages** | about.md, research.md, teaching.md, cv.md, contact.md | ✅ Complete |
| **Data** | publications.yml, navigation.yml | ✅ Complete |
| **Blog** | 2025-01-01-welcome.md | ✅ Complete |
| **Config** | _config.yml updated | ✅ Complete |
| **Scripts** | update_publications.py | ✅ Complete |
| **Docs** | 3 comprehensive guides | ✅ Complete |

### Profile Integration

All your external profiles are linked:
- ✅ Google Scholar: `Bp-a2WgAAAAJ`
- ✅ ORCID: `0009-0000-1321-3847`
- ✅ LinkedIn: `samuel-soutullo`
- ✅ GitHub: `samuelsoutullo`

---

## 🎯 Before You Deploy

### Essential Items (5 minutes)

1. **Add your profile photo**
   ```bash
   # Copy your photo to images folder and rename it:
   cp /path/to/your/photo.jpg images/profile.png
   ```

2. **Add LiDAR diagram** *(optional but recommended)*
   ```bash
   # Add a visualization of ALICE-LRI:
   cp /path/to/diagram.png images/lidar-diagram.png
   ```

3. **Add CV PDF** *(optional)*
   ```bash
   # Place your CV PDF:
   cp /path/to/cv.pdf files/cv.pdf
   ```

---

## 🚀 Deploy to GitHub Pages

### Option 1: Quick Deploy (Recommended)

```bash
cd /home/samuel/GitHub/samuelss1996.github.io

# Stage all new files
git add .

# Commit everything
git commit -m "Initial deployment: Samuel Soutullo research portfolio"

# Push to GitHub
git push origin master
```

**Done!** Your site will be live at `https://samuelss1996.github.io` in 2-5 minutes.

### Option 2: Selective Deploy

```bash
# Stage only generated files
git add _pages/ _data/ _posts/ _config.yml scripts/
git add *.md

# Review what will be committed
git status

# Commit
git commit -m "Add research content and ALICE-LRI project details"

# Push
git push origin master
```

---

## 🧪 Test Locally First

If you want to preview before deploying:

```bash
# Install dependencies (first time only)
bundle install

# Start local server
bundle exec jekyll serve

# Open browser to:
# http://localhost:4000
```

Press `Ctrl+C` to stop the server when done.

---

## 📁 Key File Locations

| What | Where |
|------|-------|
| Main bio | `_pages/about.md` |
| ALICE-LRI details | `_pages/research.md` |
| Publications list | `_data/publications.yml` |
| Site settings | `_config.yml` |
| Navigation menu | `_data/navigation.yml` |
| Profile photo | `images/profile.png` |
| CV PDF | `files/cv.pdf` |

---

## ✏️ Making Changes

### Edit Your Bio
```bash
# Open and edit:
nano _pages/about.md
# or
code _pages/about.md
```

### Add a Publication
```bash
# Edit publications file:
nano _data/publications.yml

# Add new entry following the format:
# - title: "Paper Title"
#   authors: "Author List"
#   venue: "Conference/Journal"
#   year: 2025
#   link: "https://..."
#   description: "Brief description"
#   highlight: 0
```

### Add a Blog Post
```bash
# Create new post (use current date):
nano _posts/2025-11-01-my-new-post.md

# Add front matter:
# ---
# title: "Post Title"
# date: 2025-11-01
# categories: [blog]
# tags: [LiDAR, Research]
# ---
#
# Your content here...
```

### Update Contact Info
```bash
# Edit contact page:
nano _pages/contact.md
```

After any changes:
```bash
git add .
git commit -m "Update: brief description of changes"
git push origin master
```

---

## 🤖 Auto-Update Publications

Once you install dependencies:

```bash
# Install required packages
pip install scholarly pyyaml

# Run the updater
python scripts/update_publications.py

# Commit the updates
git add _data/publications.yml
git commit -m "Update publications from Google Scholar"
git push
```

---

## 📊 What Each Page Contains

### 🏠 About (`/`)
- Your bio and research focus
- Introduction to ALICE-LRI
- Links to detailed sections

### 🔬 Research (`/research/`)
- Complete ALICE-LRI project description
- Technical details and performance metrics
- Publications list (auto-populated)
- Future work roadmap

### 📚 Publications (`/publications/`)
- Automatically generated from your publication files
- Links to papers and preprints

### 🎓 Teaching (`/teaching/`)
- Course information
- Thesis supervision

### 📄 CV (`/cv/`)
- Education and experience
- Skills and expertise
- Publications and teaching

### 📬 Contact (`/contact/`)
- Email and affiliation
- All professional profile links

### 📝 Blog (`/year-archive/`)
- Research updates
- Technical posts
- Conference notes

---

## 🆘 Troubleshooting

### Site not updating?
1. Check GitHub Actions tab for build errors
2. Wait 5 minutes for rebuild
3. Clear browser cache (`Ctrl+F5`)

### Images not showing?
1. Verify files are in `/images/` folder
2. Check filename in `_config.yml` matches actual file
3. Use `.png` or `.jpg` format

### Navigation broken?
1. Check `permalink:` in page front matter
2. Verify `url:` in `_data/navigation.yml` matches
3. Ensure no typos in paths

### Need help?
- Check `DEPLOYMENT_GUIDE.md` for detailed instructions
- See `README_SETUP.md` for structure overview
- Review `ALICE_LRI_REFERENCE.md` for content guidelines

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `QUICKSTART.md` (this file) | Get started in 5 minutes |
| `DEPLOYMENT_GUIDE.md` | Complete deployment checklist |
| `README_SETUP.md` | Site structure and maintenance |
| `ALICE_LRI_REFERENCE.md` | Project content guidelines |
| `scripts/README.md` | Automation documentation |

---

## 🎉 You're All Set!

Your website is **ready to go live** with:

- ✅ Professional academic layout
- ✅ Complete ALICE-LRI project description
- ✅ Publication management system
- ✅ All external profiles linked
- ✅ Blog infrastructure
- ✅ Automation scripts
- ✅ Comprehensive documentation

### Final Checklist

- [ ] Add profile photo to `images/profile.png`
- [ ] (Optional) Add LiDAR diagram to `images/lidar-diagram.png`
- [ ] (Optional) Add CV PDF to `files/cv.pdf`
- [ ] Test locally with `bundle exec jekyll serve`
- [ ] Push to GitHub with `git push origin master`
- [ ] Wait 5 minutes and visit `https://samuelss1996.github.io`
- [ ] Share your new site!

---

**Need to deploy right now?**

```bash
cd /home/samuel/GitHub/samuelss1996.github.io
git add .
git commit -m "Deploy Samuel Soutullo research portfolio"
git push origin master
```

**That's it!** Your site goes live automatically. 🚀

---

*Created: November 2025*  
*Status: Production Ready ✅*
