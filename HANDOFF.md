# The Gathered Realms: handoff

As of 27 December 2026. Pushing `main` publishes the site, so what is live is the last pushed commit.

## What it is

A clickable hex map that puts the adventures from Todd's RPG PDFs into one fantasy overworld. Tap a hex to read its story. Static site, no framework, no server.

| | |
|---|---|
| Repo | `NerdyToddGerdy/gathered-realms` (public, branch `main`) |
| Players' map (front page) | https://nerdytoddgerdy.github.io/gathered-realms/ |
| GM map | https://nerdytoddgerdy.github.io/gathered-realms/gm.html |
| Old players' address | https://nerdytoddgerdy.github.io/gathered-realms/players.html (redirects to the front page) |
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
9. People who go to the site's URL see the player page.
10. For the third batch (the `DND` folder): add all the PDFs, reuse places where it makes sense, and add hex versions of the Greenwold and the Great Sea west of the existing map, so that the old map lies east of the Greenwold.
11. The Wondrous One-Shots don't have to be in the Greenwold.
12. The Greenwold and the older map are one landmass, with no water between them.
13. Roads and places in the Greenwold and the Great Sea match the printed maps. The Broken Tower is off the beaten path, and the Long Road goes north of it.
14. GM view shows the PDF behind each story clearly: book, page and file name, at the top of the story. The GM page opens in GM view.
15. Campaign paths can be chosen on the GM map, showing both what is finished and what is still available. Only books that tell one story over several places are listed; collections of separate adventures are not.
16. The Far North is two lands of snow, one above each continent, with its adventures split between them. It doesn't run across the whole map, and there is open sea above the Great Sea. (It once ran along the whole top edge.)
17. The scale is on the screen, and places whose story gives a distance match it. The Long Road from Mara to Grayhaven takes 20 days (it is 78 hexes), so a hex is 6 miles and four are a day on foot. Before that, a hex was a day. All the books were searched for distances, and 14 older places moved to fit.
18. The Greenwold and the Great Sea must not move. The rest isn't set in stone. The map may be extended north for anything cold and south for anything else, and the easternmost island may grow.
19. The eastern continent must not look like a smooth oval. Its coast has bays, headlands and islands, and its ranges wander.
20. The Voyage of the Fallen Star follows its books: it starts at the monastery, Igni'ka is a story at the Blazing Isles, Scarlet Kate's Islet comes before Mahna Kio, the Labryne Basin is east of Tesora d'Mar, and at every stop the next fragment is the nearest one not yet found, because that is where the compass points. The build checks this (`FRAG`). The positions are in `VOYAGE` in `build.py`, which overrides `data4.py`.

Distances that still don't fit: the King's Road is 408 miles with eleven garrisons, about 37 miles apart, where its book says 50. The road from the Outland Keep to the king is 11½ days where the book says 10. Margrave Millard's manse is an hour from Iron Hill in its book, and two hexes (half a day) here, the closest two places may be.

He gave no preferences about code style, commits or testing.

## How it works

Generated pages: **never edit `index.html`, `gm.html` or `players.html` by hand.** Edit `src/`, then run `python3 src/build.py` (standard library only). Rebuilding the current source gives byte-identical pages.

| File | Holds |
|---|---|
| `src/data1.py` | The 50 towns from Fantasy Towns, each with three "leads" (town troubles) |
| `src/data2.py` | Adventures from the first batch of PDFs. `S` = own hex, `X` = placed inside an existing settlement |
| `src/data3.py` | Adventures from the second batch, same `S` and `X`. `N(x, y)` converts pixels on the Player's Guide map to hexes |
| `src/data4.py` | The third batch: the Great Sea, Greenwold, Silverdales and Ardentia, plus one-shots placed on the older map. Also its book titles and ratings |
| `src/data5.py` | The fourth batch: the new north, the Wilderlands, the southern seas, Midgard, and additions to older land |
| `src/greenwold.py` | Coast, woods, mountains, roads, rivers and islands traced from the printed maps |
| `src/campaigns.py` | Campaigns and the order of their stops |
| `src/files.py` | The PDF file name for each book code |
| `src/ratings.py` | Difficulty rules, plus hand-set ratings |
| `src/build.py` | Terrain, placement, rivers, roads, then writes both pages |
| `check_views.py` | Browser check: opens every place in both views at three screen sizes |
| `src/page.html` | All CSS, markup and JavaScript. `/*DATA*/` is replaced with the map data |

- Grid: 262 x 146: 14 rows of new snow, the 98 rows of the earlier map (whose older half is the eastern 128 columns), then 34 rows of new south, pointy-top hexes, odd rows shifted right. Drawn on a canvas.
- Fields on a story: `t` title, `say` player-facing text, `gm` secret, `b` book code, `p` PDF page, `lv`/`lr` book level and its range, `d` difficulty 1-5, `leads`/`ld` town troubles and their difficulty, `i` ID, `ot` the book's own title when the place name was invented.
- A story counts as a job if it has `d`. `build.py` sets `d` on every story that has `gm` text.
- Progress is in `localStorage` under `gathered-realms`: `done`, `seen`, `party`, `diff`, `camp` (the campaign path showing). Both pages share it in the same browser.

### Moving progress

The file and the copied text are the same JSON: `{"app":"gathered-realms","v":1,"done":[...],"seen":[...],"diff":0}`. In GM view it also has `party` and `camp`. A GM may hand it to players, so **it must never hold names or story text**; `camp` is a number made from the campaign's id (`campNo`), not the id or title.

Loading treats it as untrusted: at most 200,000 characters, only place and story ids this map has, renamed stories carried over (`RENAMED`). Merge only adds finished stories and visited places. Replace also removes, and takes the file's difficulty (and, in GM view, party level and campaign path). Undo reverses just what the load changed, so later ticks stay. It is forgotten when the page is closed, another file is loaded, the view is switched or the Places list is reopened.

## Decisions and why

Unless marked "Todd", Claude made these while building. They can be changed.

| Decision | Why |
|---|---|
| Settlements at least 4 hexes apart, any two places at least 2 | Turns requirement 2 into a rule the build measures and prints |
| Geography and links between books are mostly invented | The books don't share a world. The Northlands coast and towns do follow the Player's Guide map |
| The Greenwold and Great Sea follow the maps in Caravan of Peril and The Star Tide | Todd asked for hex versions of them. Coast, roads and rivers are traced in `src/greenwold.py`; labelled places are within about a hex or two of their printed spot |
| The Blazing Isles and Giant's Spur are placed by the Greenwold coast, not by Great Sea pixels | The two printed maps disagree on scale there |
| Mara stands where the Long Road leaves the printed map | The books only say it is east of the Greenwold |
| The Silverdales, Ardentia and the south of the new land are invented positions | No map in the PDFs joins them to the Greenwold |
| Brime, Knave Hill, Rutland and Lonely Cove moved to the south coast | Their stories need the sea, and the channel they stood on was filled in (requirement 12) |
| One-shots that name no Greenwold location are mostly on the older map | Todd |
| The King's Road has its own continent to the east | It needed a long, clear route. Its position across the sea is invented |
| Short summaries in original wording, with book and page | The books are commercial. The GM still needs them to run anything |
| Plain Python and one HTML template | Nothing to install, and Pages can serve the output directly |
| Difficulty replaced party level, then both were kept | Todd |
| Difficulty comes from the book's level: up to 2 Easy, 4 Moderate, 7 Hard, 10 Brutal, above that Deadly (midpoint of the range) | Gives a fixed rating that doesn't depend on the party |
| Party level appears only in GM view | Todd |
| Party level and difficulty filters are exact and combine | Simple to understand. Stories with no set level fit any party |
| Job boards: 174 settlements plus 9 friendly stops (`BOARD` in `page.html`) | "Everywhere that makes sense." Enemy camps and dungeons are left out |
| Boards show up to 6 unfinished stories within 14 hexes, and look farther if fewer than 3 are close | Keeps remote towns from having empty boards |
| The front page is the players' map, and the GM map is at `gm.html` | Todd |
| The players' map is a separate build with secrets, books, pages, levels and links removed | A switch only hides text that is still in the page |

## Finished

- First two batches: all 26 different PDFs are used: 24 as story sources, the Great Book of Random Tables for encounters, rumors and odd jobs, and the Prepared 2 map pack for page references. Todd sent 28 files; two were repeats.
- Third batch: 116 books and adventures from the `DND` folder. Left out because they hold no story: character sheets, stat, spell and item cards, cheat sheets, DM screens, map packs, rules supplements, level adjustment guides, and duplicate or Pathfinder editions. There is no Wondrous One-Shot 67 in the folder.
- Fourth batch: 40 books from the `DND` folder in Todd's Google Drive that weren't on the map: Warlock Lairs 41 to 60, seven issues of Kobold Quarterly with a complete adventure in them (13, 14, 16, 17, 18, 20 and 23), four D&D Adventure Club files, Book of Beginnings and eight single adventures. Left out because they hold no complete adventure: the other sixteen Kobold Quarterlies, Endless Encounters (random dungeon tables), Playing One-on-One, NoteQuest, the single-sheet templates, and books of monsters, characters, treasure and tables.
- 476 places, 192 of them settlements, holding 558 stories.
- 510 things to finish: 360 adventures and 150 town troubles.
- Names never overlap each other, a marker or a control. Cities are named first, then (zoomed out) regions, then towns and other places; the rest appear as you zoom in.
- Pan, zoom, small world map, search, book filter, place list, deep links such as `#halfstead`, keyboard control, light and dark themes.
- Save and load progress (file or copied text), with merge, replace and undo.
- Job boards, crossed-out stories (on boards, story pages, lists and map labels), difficulty, party level, GM and player views.
- nerdygerdy.net listing.

Last checked at 360, 390 and 1280 px wide: no page errors, every place opens in both views, no sideways scrolling, and no GM text in the players' map.

## Still planned

Nothing is committed to, and no questions are waiting for Todd.

## Known problems and limits

- **Secrets are not truly private.** The front page is clean, but `gm.html` and the public repo both contain the GM text.
- **Progress doesn't sync.** It moves between devices, or between GM and players, only by saving and loading it.
- **Changing a place ID, book code or page number resets saved progress for that story.** So does reordering a town's leads.
- **Adding or moving places can shift others,** because placement and terrain are generated together. Check the build output and look at the map afterwards.
- **Many ratings are estimates.** All 150 town troubles and about 60 adventures have no set level in the books, so they were judged from short summaries.
- **Few high-level adventures.** Past about level 12, most matches are "any level" stories.
- **Coverage is the main plots,** not every room or stat block. Several Northlands towns are only names on the book's map, so their text describes the region.
- **Some names are invented,** mainly for Out of the Box encounters and numbered King's Road sites. Out of the Box entries give the original title in the source line.
- **Fonts load from Google Fonts.** Offline, the page falls back to system fonts.
- **Testing is one browser check,** `check_views.py`, run by hand. It needs Playwright. Nothing runs automatically on a push.
- **The PDFs are not in the repo.** Checking or adding story text needs Todd's own copies. Keep them out, since the repo is public.
- **The older copy in Claude is behind.** The private "The Gathered Realms" artifact has the 261-place map, without the west, and no job boards, ratings or views. Treat the repo as the source of truth.

## Working on it

1. Edit `src/`, then run `python3 src/build.py`.
2. The last output line should still show `min any 2 min settlement 4`.
3. Run `python3 check_views.py .` and look for `ERR` lines or a `bad` count above 0.
4. Commit the source and the generated pages together. Pushing to `main` publishes them.

If you add a story field that players shouldn't see, also add it to the list `build.py` removes for the players' map (`index.html`).
