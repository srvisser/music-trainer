# Music trainer

A phone-friendly app for learning music theory and training your ear, with lessons, exams, a synth to try sounds on, a song sketchpad with audio and MIDI export, a hearing report, a tuner, a beat maker and a vibe guide for modular synths. Final exams give patch cards and a weekly boss challenge gives a jam idea, both written for the modules you choose under Jam, My setup.

**Open the app:** https://srvisser.github.io/music-trainer/

On an iPhone or iPad, open the link in Safari, tap Share and choose Add to Home Screen. Progress is stored on the device. Copy it to another device from Settings.

## Files

- `app/` is the source: `index.html`, `skins.css` for themes, `art.js` for pictures, `snd/` for recorded notes.
- `web/build.py` builds the website into `docs/`, with the icon and offline use. Run `python3 web/build.py` after every change.
- `docs/` is the built website. Do not edit it by hand. GitHub Pages serves the `gh-pages` branch, which holds only this folder. To update it: `git subtree split --prefix docs -b gh-pages && git push origin gh-pages`.

## Keeping progress

Saved progress uses the ids of chapters and lessons, such as `c4.6.2`. Add a new chapter with `putCh` in `app/index.html` and give it a new id. Never change or reuse an existing id, and never rename the storage key `mtt`.

## Modules

`RIGK` in `app/index.html` lists the modules the app knows. Never change or reuse a key: saved setups and setup codes use them.

## Credits

- Piano: Salamander Grand Piano by Alexander Holm, CC BY 3.0. Electric piano, guitar and vibraphone: FluidR3 by Frank Wen, CC BY 3.0. Shortened and converted to mono.
- Vocals in `app/vox/`: sung vowels from the Human Voice Dataset by vocobox (MIT) and shouts from Freesound (CC0). Sources and licences are in `app/vox/LICENSES.txt`.
- Clef and accidental outlines: Bravura by Steinberg, SIL Open Font License 1.1.
