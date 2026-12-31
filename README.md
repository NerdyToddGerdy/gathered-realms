# The Gathered Realms

One fantasy overworld with 476 places and 558 stories, drawn from a shelf of RPG adventure books. Tap a hex to read its story, GM secrets, source book and page.

- `index.html`: the players' map, and what visitors to the site see. It has no GM view, and the secrets aren't in the file. (They are still in this repo.)
- `gm.html`: the full map. It opens in GM view, with secrets, party level, links between stories, and the PDF (book, page and file name) behind each one. Switch to player view to hide them. **Campaigns** draws a campaign's path on the map: green for finished stretches, dashed for what's left.
- `players.html`: the old address of the players' map. It redirects to `index.html`.

One hex is about 6 miles, four hexes are a day on foot, and a scale on the map shows it.

Settlements have a job board of nearby stories that you can filter by difficulty. Finished stories are crossed out, and progress is saved in the browser (`localStorage`).

**Save or load progress**, at the top of the Places list, moves it to another device or between a GM and players: save a file (or copy it as text), then load it and choose to merge or replace, with an undo. The file holds only ids and filter settings, never names or story text.

## Editing

The pages are generated, so edit the files in `src/`:

- `data1.py`, `data2.py`, `data3.py`, `data4.py`: places and stories (`data4.py` is the west: the Greenwold and the Great Sea), `data5.py` (the outer lands: the new north, the Wilderlands and Midgard)
- `greenwold.py`: coast, roads and rivers traced from the printed Greenwold and Great Sea maps
- `campaigns.py`: the campaigns and the order of their stops
- `ratings.py`: difficulty ratings
- `build.py`: terrain, roads, rivers and placement
- `page.html`: the look and the controls

Then rebuild with Python 3 (no packages needed):

    python3 src/build.py

To check every place in a real browser (needs Playwright):

    python3 check_views.py .

See `HANDOFF.md` for how it all works, decisions and known problems.

Saved progress uses the place ID, book code and page number, so changing those resets that story.

## Hosting

GitHub Pages serves the `main` branch from the root folder.

## Credits

Stories are short summaries in original wording with page references. The adventures, names and settings belong to their publishers, and you need the books to run them.
