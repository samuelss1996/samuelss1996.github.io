# 📋 Post-Deployment Checklist

After deploying your website, use this checklist to ensure everything is working correctly and to complete optional enhancements.

## Immediate Verification (Within 10 minutes)

### ✅ Site Accessibility
- [ ] Visit `https://samuelss1996.github.io` and confirm it loads
- [ ] Check that the site displays without 404 errors
- [ ] Verify HTTPS is working (green padlock in browser)
- [ ] Test on mobile device for responsive design

### ✅ Navigation
- [ ] Click through all menu items (About, Research, Publications, Teaching, CV, Contact, Blog)
- [ ] Verify each page loads correctly
- [ ] Check that no links are broken
- [ ] Test back button functionality

### ✅ Content Display
- [ ] Confirm profile information appears in sidebar
- [ ] Check that social media icons link correctly
- [ ] Verify email link opens mail client
- [ ] Ensure bio text is readable and properly formatted

### ✅ Profile Links
- [ ] Test Google Scholar link → https://scholar.google.es/citations?user=Bp-a2WgAAAAJ
- [ ] Test ORCID link → https://orcid.org/0009-0000-1321-3847
- [ ] Test LinkedIn link → https://www.linkedin.com/in/samuel-soutullo/
- [ ] Test GitHub link → https://github.com/samuelsoutullo

### ✅ Research Page
- [ ] Verify ALICE-LRI content displays correctly
- [ ] Check that publications section renders
- [ ] Confirm technical details are formatted properly
- [ ] Verify future work section is visible

### ✅ Publications Page
- [ ] Confirm seed publications appear
- [ ] Check that links to papers work
- [ ] Verify formatting is consistent

## First Week Enhancements

### 🎨 Visual Assets
- [ ] Replace placeholder profile image with actual photo
- [ ] Add LiDAR diagram to Research page
- [ ] Upload CV PDF to files directory
- [ ] Consider adding a favicon

### 📝 Content Expansion
- [ ] Update publications with real data from Google Scholar
- [ ] Add more blog posts about research progress
- [ ] Include teaching materials if available
- [ ] Add any recent achievements to CV

### 🔗 External Integration
- [ ] Update LinkedIn profile to link to new website
- [ ] Add website URL to email signature
- [ ] Update Google Scholar profile with website link
- [ ] Share site link with colleagues and on social media

### 🤖 Automation Setup
- [ ] Install Python dependencies for publication updater
  ```bash
  pip install scholarly pyyaml
  ```
- [ ] Test publication update script
  ```bash
  python scripts/update_publications.py
  ```
- [ ] Consider setting up cron job for automatic updates

## First Month Improvements

### 📊 Analytics & Monitoring
- [ ] Set up Google Analytics (optional)
- [ ] Monitor site traffic and popular pages
- [ ] Track which publications get most views
- [ ] Review and respond to any contact inquiries

### 🎯 Content Refinement
- [ ] Review all pages for typos and clarity
- [ ] Update any outdated information
- [ ] Add more detailed project descriptions
- [ ] Include presentation slides or posters if available

### 🔧 Technical Optimization
- [ ] Check page load speeds
- [ ] Optimize images for web (compress if needed)
- [ ] Verify SEO settings
- [ ] Test across different browsers (Chrome, Firefox, Safari)

### 📢 Promotion
- [ ] Announce new website on social media
- [ ] Add to conference presentations
- [ ] Include in paper submissions
- [ ] Share with research group and collaborators

## Ongoing Maintenance

### Weekly Tasks
- [ ] Check for new publications on Google Scholar
- [ ] Review site for any broken links
- [ ] Respond to contact form inquiries (if configured)
- [ ] Monitor GitHub Pages build status

### Monthly Tasks
- [ ] Write new blog post about research progress
- [ ] Update CV with new achievements
- [ ] Add new research images or visualizations
- [ ] Review and update teaching information

### Quarterly Tasks
- [ ] Update project descriptions with latest results
- [ ] Refresh bio if research focus changes
- [ ] Review and optimize site structure
- [ ] Update Jekyll and dependencies
  ```bash
  bundle update
  ```

### Annual Tasks
- [ ] Comprehensive content review
- [ ] Update all profile photos if needed
- [ ] Review analytics and adjust content strategy
- [ ] Consider major redesign or feature additions

## Common Issues & Solutions

### Issue: Changes not appearing on site
**Solution:**
1. Wait 5 minutes for GitHub Pages rebuild
2. Clear browser cache (Ctrl+Shift+R or Cmd+Shift+R)
3. Check GitHub Actions tab for build errors
4. Verify changes were pushed to `master` branch

### Issue: Profile image not showing
**Solution:**
1. Ensure file is named `profile.png` or `profile.jpg`
2. Place file in `/images/` directory
3. Update `avatar:` setting in `_config.yml`
4. Push changes and wait for rebuild

### Issue: Publications not displaying
**Solution:**
1. Check YAML syntax in `_data/publications.yml`
2. Verify indentation is correct (use spaces, not tabs)
3. Ensure all required fields are present
4. Test locally with `bundle exec jekyll serve`

### Issue: Navigation links broken
**Solution:**
1. Check `permalink:` in page front matter
2. Verify `url:` in `_data/navigation.yml` matches
3. Ensure no trailing slashes in URLs
4. Test all links after each change

### Issue: Mobile layout broken
**Solution:**
1. Test responsive design at different screen sizes
2. Avoid fixed-width images (use relative widths)
3. Check that long URLs don't break layout
4. Verify theme is up to date

## Performance Optimization

### Image Optimization
```bash
# Install image optimization tools
sudo apt install imagemagick optipng jpegoptim

# Optimize PNG images
optipng images/*.png

# Optimize JPEG images  
jpegoptim --max=85 images/*.jpg
```

### Dependency Updates
```bash
# Update Ruby gems
bundle update

# Check for security vulnerabilities
bundle audit
```

## Backup Strategy

### Regular Backups
- [ ] GitHub already backs up your repository
- [ ] Download local copy periodically
  ```bash
  git clone https://github.com/samuelss1996/samuelss1996.github.io backup-$(date +%Y%m%d)
  ```
- [ ] Keep copies of original images/PDFs
- [ ] Export publication data periodically

## Success Metrics

Track these metrics to measure site success:

- [ ] **Traffic:** Number of unique visitors per month
- [ ] **Engagement:** Average time on site
- [ ] **Publications:** Views on publication pages
- [ ] **Contact:** Inquiries received via contact page
- [ ] **Citations:** Papers citing your work (via Google Scholar)
- [ ] **Collaboration:** New research connections made

## Next Steps Beyond Website

- [ ] Submit to academic directory listings
- [ ] Add to university/institute faculty pages
- [ ] Include in grant applications
- [ ] Reference in job applications
- [ ] Share in research proposal submissions
- [ ] Add QR code to posters and presentations

---

## 🎉 Congratulations!

Your academic website is now live and serving as your professional online presence. Regular updates and maintenance will keep it current and valuable for your career development.

**Remember:**
- Keep content accurate and up-to-date
- Add new achievements as they happen
- Share your research through blog posts
- Engage with visitors who reach out
- Monitor and respond to analytics

---

**Last Updated:** November 2025  
**Next Review:** December 2025  
**Status:** Active Monitoring Phase
