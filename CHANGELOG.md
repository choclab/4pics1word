# Change history

## Unreleased

- Fixed tile availability after clearing, replacing or shuffling letters, including repeated letters.
- Kept empty boxes neutral and cleared the completion badge when a guess changes. Completed levels retain credit for the session.
- Added CSV handling for quoted fields, optional headings and blank lines. Added a retry action and missing-picture messages.
- Replaced spreadsheet-derived HTML with DOM elements and text. Removed the dependency on externally hosted feedback icons.
- Added keyboard-accessible tiles, status announcements, optional clue descriptions and layouts for narrow screens.
- Added a browser smoke test using a simulated spreadsheet.
