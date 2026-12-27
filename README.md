# Mr Patton’s 4Pics1Word

A picture-based spelling activity for primary classrooms. Students look for a word that connects four clues, then build it with letter tiles or type into the answer boxes.

## In the classroom

1. Choose a numbered level. Ask students to describe what the four pictures have in common.
2. Say the proposed answer aloud and check that it fits the number of boxes.
3. Tap letters to fill the next empty box, or select a box and type. A tick marks a correct letter and a cross marks one to reconsider. Blank boxes stay neutral.
4. Use **Shuffle Letters** to rearrange the tiles. **Reset Guess** clears the current attempt. Neither action removes credit for completed levels.

The underlined level is current. A tick beside a level number means it has been solved. Changing levels clears an unfinished guess. Progress lasts until the page is reloaded.

## Update the puzzles

The game reads a published Google Sheet as CSV each time it opens. To change the source, replace `sheetURL` in `index.html` with the published CSV URL. Use a dedicated sheet containing only material suitable for public sharing.

| Columns | Content |
| --- | --- |
| A | Answer, for example **tree** |
| B–E | Four direct picture URLs in display order |
| F–I | Optional short descriptions in the same order, one per picture |

The header row is optional. If used, start with **Word**, **Image 1**, **Image 2**, **Image 3**, **Image 4**. Keep answers to familiar words. The tray shows at least 16 tiles and includes repeated letters. For a multiword answer, the ␣ tile represents a space.

Use HTTPS links to images that load without signing in. A sharing page may display a picture in a browser but fail inside the game. Blank rows are ignored. Rows with an invalid answer or missing picture references are skipped. If a picture cannot load, its description appears where available.

For a **tree** puzzle, possible descriptions include “Branches silhouetted at sunset”, “A trunk with rough bark”, “Roots in the soil” and “A canopy of green leaves”. Describe the clue without giving away the answer.

## Run and publish

Keep `index.html` and `background.jpg` together. From the repository folder run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the local game](http://127.0.0.1:8000/). For GitHub Pages, publish the root of the branch containing these files. No build or application server is needed.

**Internet access is required.** The browser contacts Google for the CSV and the picture hosts for the clues. It does not send student guesses or scores to the sheet. The game includes no analytics or third-party JavaScript.

If the list fails to load, check that the CSV is published and accessible from the classroom network, then choose **Try again**. Test the hosted game on the school network before a lesson.

## Accessibility

- Tab and Shift+Tab move between controls. Enter or Space activates a focused tile or button.
- Each box has a numbered label. Changes are announced to screen readers. Completion and correctness have visible symbols.
- Use columns F–I to make the visual clues meaningful to students using screen readers. Without descriptions the app can only announce the picture number.
- The layout switches to a two-by-two picture grid and four columns of tiles on narrow screens.

## Development checks

The optional [browser test](tests/smoke.py) uses sample CSV rows and local images. It covers retry, CSV parsing, repeated letters, keyboard and pointer input, reset, progress, missing clues and five viewport sizes.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

After changing the live sheet, check at least one real level and its four images in the hosted game. The automated test uses a simulated spreadsheet.

See the [change history](CHANGELOG.md) for maintenance notes.
