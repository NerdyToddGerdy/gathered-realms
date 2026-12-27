# The Gathered Realms: handoff

As of 27 December 2026. Everything below is pushed and live.

## What it is

A clickable hex map that puts the adventures from Todd's RPG PDFs into one fantasy overworld. Tap a hex to read its story. Static site, no framework, no server.

| | |
|---|---|
| Repo | `NerdyToddGerdy/gathered-realms` (public, branch `main`; the site was last changed in `460ce3c`) |
| Main map | https://nerdytoddgerdy.github.io/gathered-realms/ |
| Players' map | https://nerdytoddgerdy.github.io/gathered-realms/players.html |
| Listed on | https://nerdygerdy.net, under "Tools for your table" (repo `NerdyToddGerdy/nerdy-gerdy-games`, `index.html`) |
| Hosting | GitHub Pages, from the root of `main`. A push goes live in about a minute |

## What Todd asked for

These are his requests. Treat them as requirements.

1. One overworld hex map that includes all the PDFs. Clicking a hex brings up its story.
2. Places shouldn't always be next to each other, and there should be some distance between cities.
3. For the second batch of PDFs: grow the existing map, extend it if needed, and a rebuild is fine too.
4. Host it on GitHub and list it on nerdygerdy.net.
5. A job board for nearby storylines everywhere it makes sense, such as cities and villages.
6. Finished stories are crossed out.
7. A difficulty rating on stories. He first asked for this instead of party level, then asked to keep party level as well.
8. Separate GM and player views. Players only need to see difficulty. The GM can see campaign levels.

He gave no preferences about code style, commits or testing.

## How it works

Generated pages: **never edit `index.html` or `players.html` by hand.** Edit `src/`, then run `python3 src/build.py` (standard library only). Rebuilding the current source gives byte-identical pages.

| File | Holds |
|---|---|
| `src/data1.py` | The 50 towns from Fantasy Towns, each with three "leads" (town troubles) |
| `src/data2.py` | Adventures from the first batch of PDFs. `S` = own hex, `X` = placed inside an existing settlement |
| `src/data3.py` | Adventures from the second batch, same `S` and `X`. `N(x, y)` converts pixels on the Player's Guide map to hexes |
| `src/ratings.py` | Difficulty rules, plus hand-set ratings |
| `src/build.py` | Terrain, placement, rivers, roads, then writes both pages |
| `check_views.py` | Browser check: opens every place in both views at three screen sizes |
| `src/page.html` | All CSS, markup and JavaScript. `/*DATA*/` is replaced with the map data |

- Grid: 128 x 98, pointy-top hexes, odd rows shifted right. Drawn on a canvas.
- Fields on a story: `t` title, `say` player-facing text, `gm` secret, `b` book code, `p` PDF page, `lv`/`lr` book level and its range, `d` difficulty 1-5, `leads`/`ld` town troubles and their difficulty, `i` ID, `ot` the book's own title when the place name was invented.
- A story counts as a job if it has `d`. `build.py` sets `d` on every story that has `gm` text.
- Progress is in `localStorage` under `gathered-realms`: `done`, `seen`, `gm`, `party`, `diff`. Both pages share it in the same browser.

## Decisions and why

Unless marked "Todd", Claude made these while building. They can be changed.

| Decision | Why |
|---|---|
| Settlements at least 4 hexes apart, any two places at least 2 | Turns requirement 2 into a rule the build measures and prints |
| Geography and links between books are mostly invented | The books don't share a world. The Northlands coast and towns do follow the Player's Guide map |
| The King's Road has its own continent to the east | It needed a long, clear route. Its position across the sea is invented |
| Short summaries in original wording, with book and page | The books are commercial. The GM still needs them to run anything |
| Plain Python and one HTML template | Nothing to install, and Pages can serve the output directly |
| Difficulty replaced party level, then both were kept | Todd |
| Difficulty comes from the book's level: up to 2 Easy, 4 Moderate, 7 Hard, 10 Brutal, above that Deadly (midpoint of the range) | Gives a fixed rating that doesn't depend on the party |
| Party level appears only in GM view | Todd |
| Party level and difficulty filters are exact and combine | Simple to understand. Stories with no set level fit any party |
| Job boards: 112 settlements plus 9 friendly stops (`BOARD` in `page.html`) | "Everywhere that makes sense." Enemy camps and dungeons are left out |
| Boards show up to 6 unfinished stories within 14 hexes, and look farther if fewer than 3 are close | Keeps remote towns from having empty boards |
| Main map opens in player view | It is linked from a public homepage, so visitors shouldn't land on spoilers |
| `players.html` is a separate build with secrets, books, pages, levels and links removed | A switch only hides text that is still in the page |

## Finished

- All 26 different PDFs are used: 24 as story sources, the Great Book of Random Tables for encounters, rumors and odd jobs, and the Prepared 2 map pack for page references. Todd sent 28 files; two were repeats.
- 261 places, 112 of them settlements, holding 298 stories.
- 356 things to finish: 206 adventures and 150 town troubles.
- Pan, zoom, small world map, search, book filter, place list, deep links such as `#halfstead`, keyboard control, light and dark themes.
- Job boards, crossed-out stories (on boards, story pages, lists and map labels), difficulty, party level, GM and player views.
- nerdygerdy.net listing.

Last checked at 360, 390 and 1280 px wide: no page errors, every place opens in both views, no sideways scrolling, and no GM text in `players.html`.

## Still planned

Nothing is committed to. One question is waiting for Todd:

- **Homepage wording.** The nerdygerdy.net listing says "Made for GMs, so expect spoilers," which is out of date now that the map opens in player view. The suggested replacement is "Browse as a player, or switch to GM view for the secrets." He hasn't answered, so ask before changing it (`index.html`, line 181).

Possible next steps that he has not asked for: export and import of progress, so it can move between devices.

## Known problems and limits

- **Secrets are not truly private.** `players.html` is clean, but the main map and the public repo both contain the GM text.
- **Progress stays in one browser.** It doesn't sync between devices or between GM and players.
- **Changing a place ID, book code or page number resets saved progress for that story.** So does reordering a town's leads.
- **Adding or moving places can shift others,** because placement and terrain are generated together. Check the build output and look at the map afterwards.
- **198 ratings are estimates.** All 150 town troubles and 48 adventures have no set level in the books, so they were judged from short summaries.
- **Few high-level adventures.** Past about level 12, most matches are "any level" stories.
- **Coverage is the main plots,** not every room or stat block. Several Northlands towns are only names on the book's map, so their text describes the region.
- **Some names are invented,** mainly for Out of the Box encounters and numbered King's Road sites. Out of the Box entries give the original title in the source line.
- **Some region names overlap city labels** when zoomed out on a large screen (seen at Farrador/Macandire and Blighted Lands/Onist).
- **Fonts load from Google Fonts.** Offline, the page falls back to system fonts.
- **Testing is one browser check,** `check_views.py`, run by hand. It needs Playwright. Nothing runs automatically on a push.
- **The PDFs are not in the repo.** Checking or adding story text needs Todd's own copies. Keep them out, since the repo is public.
- **The older copy in Claude is behind.** The private "The Gathered Realms" artifact has the 261-place map but no job boards, ratings or views. Treat the repo as the source of truth.

## Working on it

1. Edit `src/`, then run `python3 src/build.py`.
2. The last output line should still show `min any 2 min settlement 4`.
3. Run `python3 check_views.py .` and look for `ERR` lines or a `bad` count above 0.
4. Commit the source and both generated pages together. Pushing to `main` publishes them.

If you add a story field that players shouldn't see, also add it to the list `build.py` removes for `players.html`.
