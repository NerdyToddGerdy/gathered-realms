# The Gathered Realms

One fantasy overworld with 261 places and 298 stories, drawn from a shelf of RPG adventure books. Tap a hex to read its story, GM secrets, source book and page.

**Spoilers:** the page includes GM notes. Players should stay away.

Settlements have a job board of nearby stories that you can filter by difficulty. Finished stories are crossed out, and progress is saved in the browser (`localStorage`).

## Editing

`index.html` is the whole site and is generated, so edit the files in `src/`:

- `data1.py`, `data2.py`, `data3.py`: places and stories
- `ratings.py`: difficulty ratings
- `build.py`: terrain, roads, rivers and placement
- `page.html`: the look and the controls

Then rebuild with Python 3 (no packages needed):

    python3 src/build.py

Saved progress uses the place ID, book code and page number, so changing those resets that story.

## Hosting

GitHub Pages serves the `main` branch from the root folder.

## Credits

Stories are short summaries in original wording with page references. The adventures, names and settings belong to their publishers, and you need the books to run them.
