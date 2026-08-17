# DEFENDER 3D

A playable 3D re-imagining of the 1981 Williams arcade classic, built with Three.js.

- `game.html` — the playable game (self-contained: three.js from a CDN, inline CSS/JS).
- `PLAY.md` — controls, scoring, enemies.
- `music.py` — optional companion: plays your macOS **Music.app** playlist or whole
  library (shuffled) via AppleScript.
- `play.py` — launcher: detects music, asks what you want, then opens the game.

## Play it

Open `game.html` in a browser. Press `Enter` to start. See `PLAY.md` for full controls.

## Music

There are three ways to get music, in order of preference:

1. **Your favorite playlist** — `python3 music.py --playlist "My Mix"`
2. **Random songs from your library** — `python3 music.py --random`
3. **Built-in game music** — press `M` in-game (a procedural synth loop), and
   `M` again to turn it off.

**Easiest: run the launcher.** `python3 play.py` checks for music on the Mac, asks
**Random / Playlist / Game music**, starts it, then opens the game. If nothing is
found it opens the game with the built-in music auto-started.

Stop the external music with `python3 music.py --stop`.

A web page can't touch your music library (browser sandbox), so options 1 & 2 run
through the `music.py` / `play.py` helpers, which drive the macOS **Music** app via
AppleScript. If Music has no songs or the script fails, fall back to the built-in
`M` music.
