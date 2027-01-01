# Glow planner 2027
Private planner page for the user (dark, glowing, yellow by default, any colour). Style from a reel the user sent on Dec 28.
- `index.html`, `app.css`, `app.js`: the page. Data is saved in the page's own database (owner only).
- Colour: a new one every hour from 7:00 to 22:00 (`hourCol` in `app.js`), at night the colour the user picked. Picking a colour turns this off; the switch is on the page "Me".
- `videos.json`: the upload plan. It is a copy of `planner/videos.json`: when the plan changes, change both and publish both pages again.

Artifact "Glow planner 2027": https://claude.ai/artifact/K1VKerC3DryL2fEpGiRKsG (slug `91d5f31e-7269-4470-a62d-65cf9b40d1db`). Read the live version with `get_artifact` before publishing again.
- Reading (Dec 28): on top the pages of today (goal 5 a day), at the bottom a bar for the whole book over all days (`bookN`, `bookP` in `app.js`); the user's book has 207 pages. Name, pages and "Start a new book" are on the page "Me". The daily aim there only counts for the day's percent.
- Workouts (Dec 28): card under "Today's plan", collection `workouts` ({n, days, steps:[{i,n}], from, to, o}), ticks in the day as `w[workout][step]`. The user's first: Ab workout, every day: Plank; Side plank, both arms; Dead bug; Superman.
- Move (Dec 28): the user types the hours of exercise (`min` in the day stays in minutes), goal 2 hours; the old timer is gone.
- Sleep (Dec 29): the user types "Asleep at" (`bed`) and "Woke up at" (`up`, both HH:MM, in the day of waking up); the page calculates `sleep` in hours.
- Jarvis page (Dec 29): second page, a turning dotted globe with rings (canvas `globe` in `app.js`, colour of the planner), next plans, uploads, the day in numbers, goals, and a line "Tell Jarvis" that uses the same reader as "Clear your head". Stops when the page is hidden; stands still with reduced motion.
- Water (Dec 30): in liters like the Move square (`ml` in the day, in millilitres), goal 2 liters, buttons -1/4 and +1/4 or type a number. Older days saved glasses (`water`); the page counts one glass as 250 ml (our assumption).
- **Studio page (Jan 1, after the @reelcockpit Reel):** one screen for ideas, scripts and posts. Ideas are saved in the collection `ideas` ({n, hot, by, o}; `hot` = the user tapped "Make it"): read them with `db_list` before proposing ideas or starting a video, new ones from the team are added with `by`. Scripts come from `studio.json`, made by `python3 glow-planner/mk_studio.py` (run it after a new script or a changed plan, then update the page together with `videos.json`; a new folder needs a line in `M`). Posts are the next 7 days of `videos.json`. Only ever change this page with the live data kept.
