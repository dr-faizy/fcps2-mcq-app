# FCPS-2 MCQ practice

General Medicine MCQ practice for FCPS Part 2: explanations, one-liners, mnemonics, redrawn tables and flowcharts, revision lists, a daily target and your own notes on any question. It works offline and can be added to a phone's home screen.

## Install on your phone
1. Open the site link in **Chrome** (Android) or **Safari** (iPhone).
2. Android: tap **⋮ → Add to Home screen** (or **Install app**). iPhone: tap **Share → Add to Home Screen**.
3. Open it once while online. After that it works with no internet.

Progress and notes are saved on the device. Use **Back up progress** / **Restore a backup** / **Paste from online app** on the home screen to move them.

## Updating the question bank
1. Replace `data/bank.json` with a new export.
2. Run `python3 tools/build.py` (this rebuilds `index.html` and bumps the offline cache in `sw.js`).
3. Commit and push. Installed apps pick up the new version the next time they open online.

## Files
- `index.html`: the app, with the question bank built in (generated, don't edit by hand)
- `tools/template.html`: the app's source
- `tools/build.py`: builds `index.html` from the template and `data/bank.json`
- `sw.js`: offline support
- `manifest.webmanifest`, `icon-*.png`: home-screen app details
