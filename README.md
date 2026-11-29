# Last Grid Standing

Website for the Last Grid Standing survival podcast. Static site, hosted on Render.

## Editing
- Page content lives in `src/*.html`. The shared header/footer is in `build.py`.
- After editing, run `python3 build.py` to regenerate the pages, then commit and push. Render redeploys automatically.
- Episodes: edit `assets/episodes.js` — set `status: "live"` and paste the Spotify / Apple links.
