# Glow planner 2027
Private planner page for the user (dark, glowing, yellow by default, any colour). Style from a reel the user sent on Dec 28.
- `index.html`, `app.css`, `app.js`: the page. Data is saved in the page's own database (owner only).
- Colour: a new one every hour from 7:00 to 22:00 (`hourCol` in `app.js`), at night the colour the user picked. Picking a colour turns this off; the switch is on the page "Me".
- `videos.json`: the upload plan. It is a copy of `planner/videos.json`: when the plan changes, change both and publish both pages again.

Artifact "Glow planner 2027": https://claude.ai/artifact/K1VKerC3DryL2fEpGiRKsG (slug `91d5f31e-7269-4470-a62d-65cf9b40d1db`). Read the live version with `get_artifact` before publishing again.
