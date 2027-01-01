# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

The Gathered Realms is a clickable fantasy hex map of places and stories drawn from RPG adventure books. It is a static site: a Python script generates two self-contained HTML pages: the players' map (`index.html`, the public front page) and the full GM map (`gm.html`).

Read `HANDOFF.md` for the owner's requirements, design decisions and why they were made, known problems, and open questions.

## Commands

```sh
python3 src/build.py      # regenerate the HTML pages (~10s, standard library only)
python3 check_views.py .  # browser check of every place in both views (needs Playwright + Chromium)
```

There is no unit test suite, linter, package manager or CI. After a change, rebuild and confirm the last output line still shows `min any 2 min settlement 4`. Then run `check_views.py`: there should be no `ERR` lines, every `bad` count should be 0 (including map names that overlap each other, a control or the window edge), and `ov` should equal the window width. It also prints a folder of screenshots to look at.

`index.html`, `gm.html` and `players.html` (a redirect from the players' map's old address) are generated but committed, because GitHub Pages serves the root of `main` directly. Never edit them by hand; edit `src/`, rebuild, and commit the output with the source. Pushing to `main` publishes the live site. The build is deterministic, so rebuilding unchanged source should produce no diff.

## Architecture

`src/build.py` runs top to bottom as one script: terrain → site placement → rivers → roads → JSON → HTML. It inserts the data at `/*DATA*/` in `src/page.html`, which holds all the CSS and JS (canvas drawing, side panel, filters, job boards).

- `data1.py`: towns from *Fantasy Towns*, via `t(...)`. Trailing positional strings are the town's `leads` (job board entries).
- `data2.py`: adventure sites via `s(...)`, and extra stories hosted in an existing place via `x(host, ...)`.
- `data3.py`: the same helpers for the enlarged map, with different signatures (`s` takes a `(col,row)` tuple). `N(X,Y)` converts Player's Guide map pixels to hex coordinates.
- `data4.py`: the west (Great Sea, Greenwold, Silverdales, Ardentia), plus a few additions to the older map. Coordinates are absolute on the finished, wider map; `G` and `I` convert pixels of the two source maps and `E` takes a hex on the older map. It also holds the titles of its book codes (`BOOK`, GM page only), the difficulty of its "Any" stories (`d=`), and `LONG`, the computed roads drawn first.
- `data5.py`: the outer lands (new north, Wilderlands, southern seas, Midgard) and later additions to older land. Same helpers as `data4.py`. It is placed last, so **add new places here**: they can't move anything older, and the build asserts that. Rows are counted as in `data4.py`, so new northern rows are negative and new southern rows are above 97.
- `greenwold.py`: coast, woods, mountains, roads, rivers and islands traced from the two printed maps, in the same pixels as `G` and `I`. The build follows these hex by hex. Only places missing from the printed Greenwold map get computed roads (`PRINTED`), and those stay away from the Broken Tower.
- `ratings.py`: difficulty 1–5, computed from a story's level range. `STORY` overrides that by `(place, book)`; `TOWN` has one digit per lead.

### Coordinates and placement

- `data1`/`data2` rows are shifted down by `D=36` during the build; `data3` coordinates are absolute. `MOVE` in `build.py` overrides the position of a few sites.
- Coordinates are only a target. Each site goes to the nearest hex that suits its `terr` and spacing (settlements at least 4 hexes apart, anything else 2). The build prints `moved ...` when a site lands more than 3 away, and exits with `cannot place <id>` if nothing fits.
- The Greenwold and the Great Sea must not move (owner's rule).
- The build has two halves, then a last step for the outer lands. The older, eastern map is laid out first in its own 128-column coordinates; then everything is shifted right by `data4.OFF` columns and the west is added with its own seed (`random.seed(23)`). Changing `data4.S` therefore can't move anything placed by the first half.
- The halves were joined by filling the water between them (`SEAM` in `build.py`, with its own seed). The four older places in `data4.SHORE` need the sea, so the build moves them to the south coast and redraws their roads. Two older rivers are carried on to the sea at Knave Hill.
- The Far North is two separate lands of snow, one above each continent (`NW` and `NE` in `build.py`), with open sea between them and above the Great Sea (owner's rule). An older belt of snow along the whole top edge is still made first, then cut back to them.
- The "broken coasts" step roughens the coasts of the eastern continent, Midgard and the Wilderlands and bends the eastern ranges. `CAPE` and `BAYS` are its headlands and inlets.
- The outer lands step adds `data5.TOP` rows above and `BOT` below, shifting every older row down by `TOP` (it must be even). `M.y0` tells the page, which adds it to the `AREA` label rows.
- Each half shares one RNG (`random.seed(11)` for the older map). Adding or reordering sites, or adding any `random` call, can shift other sites, rivers and roads, so expect map changes beyond the site you edited.
- Rivers are routed through specific place IDs in the `chain(...)` calls, so renaming or removing a place can break the build.

- `VOYAGE` in `build.py` sets the final hexes of the Voyage of the Fallen Star, last and without random numbers. The build stops if a stop's nearest remaining star fragment isn't the next one (`FRAG`).

### GM and player copies

`gm.html` contains everything. It always opens in GM view, and hides GM content in player view. `index.html` must not contain GM content at all. `build.py` enforces that in two ways:

- It deletes GM keys from each story (`gm`, `b`, `p`, `ot`, `lv`, `lr`) and empties the site links. **Any new GM-only field must be added to that list.**
- It strips markup between `<!--gm-->` and `<!--/gm-->`, and JS between `/*gm*/` and `/*/gm*/`.

In page JS, `M.players` marks the player copy and `gm` is the current view. Story IDs in `index.html` still include the book code and page.

### Saved progress

Story IDs are `<place id>.<book code><page>`, with `.<n>` appended for the nth lead in a town. They are the keys for progress in `localStorage` (`gathered-realms`), so changing a place ID, book code or page, or reordering leads, resets or misassigns users' progress. If a story must move to another place, add its old and new ID to `RENAMED` in `page.html` (loaded files use it too).

### Things to keep in sync

- `campaigns.py` lists story IDs in play order. The build stops if one is missing or can't be finished.
- One hex is 6 miles and four hexes are a day on foot, so the Long Road from Mara to Grayhaven takes the 20 days its book gives (owner's rule). If a story gives a distance, its place should match: `STATED` in `build.py` lists those distances and the build stops if one is wrong. Older places reach theirs through the `shift(...)` calls in the outer lands step.
- New book code: add its PDF's file name to `files.py` (the build stops without it) and its title to `BOOK` in `page.html`, or in `data4.py` or `data5.py` for sources used there.
- Region labels (`AREA` in `page.html`) use finished-map columns, so they move if `OFF` changes.
- Stories from `P2` also need a battle map page in `MAPS`.
- Adding or removing a lead: update that town's digits in `TOWN` (the build asserts the counts match).
- A story rated "any level" generally needs a `STORY` entry; without one it is rated from the range 1–20.
- The place and story counts (476 and 558) are hard-coded in `README.md` and the `page.html` meta tags.

## Content rules

Stories are short summaries in original wording with page references. Do not paste text from the source books, and keep the PDFs out of this public repo.
