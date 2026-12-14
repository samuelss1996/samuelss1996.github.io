**My personal portfolio**

Browse here:
* https://samuelss1996.github.io

Static Angular site hosted on GitHub Pages. The content that used to live in MongoDB is now in `src/assets/api/<lang>/*.json`.

* `npm start`: local dev server
* `npm run build`: production build into `dist/` (plus static route copies for GitHub Pages)

Every push to `master` is built and deployed by `.github/workflows/deploy.yml`.
