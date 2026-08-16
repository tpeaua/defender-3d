# DEFENDER 3D — built with Meridian

A playable 3D re-imagining of the 1981 Williams arcade classic, materialized as a
**reproducible Meridian workflow-as-data**.

- `game.html` — the authored game (self-contained: three.js from CDN, inline CSS/JS).
- `PLAY.md` — controls, scoring, enemies.
- `defender-spec.json` — the **Meridian `DomainSpec`**: a workflow whose `fs.write`
  steps write the game + readme into `build/`.
- `defender-seed.json` — the workflow's **inputs** (the file contents).
- `tools/embed.py` — regenerates the spec + seed from `game.html` / `PLAY.md`.
- `music.py` — optional companion: plays your macOS **Music.app** playlist or whole
  library (shuffled) via AppleScript, alongside the game.
- `build/` — produced by `meridian run` (the reproducible output).

## Play it

Open `game.html` in a browser (or `build/index.html` after a meridian run).
Press `Enter` to start. See `PLAY.md` for full controls.

## Music

There are three ways to get music, in order of preference:

1. **Your favorite playlist** — `python3 music.py --playlist "My Mix"`
2. **Random songs from your library** — `python3 music.py --random`
3. **Built-in game music** — press `M` in-game (a procedural synth loop), and
   `M` again to turn it off.

**Easiest: run the launcher.** `python3 play.py` checks for music on the Mac,
asks **Random / Playlist / Game music**, starts it, then opens the game. If
nothing is found it opens the game with the built-in music auto-started.

Stop the external music with `python3 music.py --stop`.

A web page can't touch your music library (browser sandbox), so options 1 & 2 run
through the `music.py` / `play.py` helpers, which drive the macOS **Music** app via
AppleScript. If Music has no songs or the script fails, fall back to the built-in
`M` music.

## Build it with Meridian (reproducibly, replayable for $0)

```sh
# 1. (optional) re-sync the spec after editing the game:
python3 tools/embed.py

# 2. validate + preview the workflow:
meridian validate defender-spec.json
meridian plan defender-spec.json --json

# 3. run it live (writes build/index.html + build/PLAY.md):
meridian run defender-spec.json --allow fs.write --cwd . \
    --input defender-seed.json --out run.jsonl --json

# 4. prove it: replay reproduces the output byte-for-byte with ZERO live effects:
meridian replay run.jsonl

# 5. confirm the generated game matches the authored source:
diff game.html build/index.html && echo "byte-identical ✓"
```

The workflow is pure data — `defender.Source.html` / `.readme` are the inputs, and
the two `fs.write` steps are the only effects (both default-deny; you must grant
`--allow fs.write`). `meridian replay` reuses the recorded effects, so re-running
costs nothing and reproduces `build/` identically.
