'use strict';

// GitHub Pages has no server-side fallback for Angular routes, so a deep link such as
// /projects/<id> would return 404. After the build, copy index.html into one folder per
// route (so every known URL answers 200) and as 404.html (so anything else still boots
// the app and lets the Angular router handle it).

const fs = require('fs');
const path = require('path');

const dist = path.resolve(__dirname, '..', 'dist');
const api = path.resolve(__dirname, '..', 'src', 'assets', 'api', 'en');
const index = fs.readFileSync(path.join(dist, 'index.html'));

const routes = ['projects', 'activities', 'documents'];
const read = file => JSON.parse(fs.readFileSync(path.join(api, file), 'utf8')).data;

for (const article of read('article_all_videogame_app_web.json')) {
    routes.push(`projects/${article._id}`);
}
for (const article of read('article_all_activity.json')) {
    routes.push(`activities/${article._id}`);
}

for (const route of routes) {
    fs.mkdirSync(path.join(dist, route), {recursive: true});
    fs.writeFileSync(path.join(dist, route, 'index.html'), index);
}

fs.writeFileSync(path.join(dist, '404.html'), index);
fs.writeFileSync(path.join(dist, '.nojekyll'), '');
console.log(`Generated ${routes.length} static routes + 404.html`);
