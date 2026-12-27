# FCPS-2 MCQ practice

General Medicine MCQ practice for FCPS Part 2: explanations, one-liners, mnemonics, topic sketches, redrawn tables and flowcharts, revision lists, results by try, a mistake notebook, a daily target, study time, topic search and your own notes on any question. It works offline and can be added to a phone's home screen.

## Install on your phone
1. Open the site link in **Chrome** (Android) or **Safari** (iPhone).
2. Android: tap **⋮ → Add to Home screen** (or **Install app**). iPhone: tap **Share → Add to Home Screen**.
3. Open it once while online. After that it works with no internet.

**Search or ask AI** finds the MCQs on a topic offline. Looking up a term with AI needs internet: this app opens the question in Claude, while the online app answers on the page.

Progress and notes are saved on the device. Use **Back up progress**, **Choose backup file** or **Paste from online app** (under "Offline app" on the home screen) to move them.

## Updating the app
**On the phone (no code needed):** open the online app in Chrome and tap **Download offline update** (under "Offline app" on its home screen). Then open this app, tap **Install update** in the same section and choose that file. New questions, features and your online answers come in; answers saved here stay.

**On the website (for everyone who installs it fresh):**
1. Download an offline update file from the online app.
2. Run `python3 tools/build.py path/to/FCPS-MCQ-offline-YYYY-MM-DD.html`. It keeps the app and question bank, drops personal answers and notes, writes `index.html` and bumps the offline cache in `sw.js`.
3. Commit and push. Installed apps pick up the new version the next time they open online.

## Files
- `index.html`: the app with the question bank built in (generated from the online app, don't edit by hand)
- `tools/build.py`: builds `index.html` from an offline update file
- `sw.js`: offline support (an update installed from a file is kept in its own cache)
- `manifest.webmanifest`, `icon-*.png`: home-screen app details
