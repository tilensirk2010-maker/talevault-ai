cd "$(dirname "$0")"; cat film_a.js film_b.js film_c.js film_z.js > main.js; sed 's/view.js/main.js/' view.html > index.html; node --check main.js 2>&1 | head -5
