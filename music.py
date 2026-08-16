#!/usr/bin/env python3
"""
DEFENDER 3D — companion music controller (macOS).

A browser game cannot reach your music library or your media player (the
browser sandbox blocks it), so this small script drives the macOS "Music" app
via AppleScript instead. Run it in a terminal alongside the game.

Usage:
  python3 music.py --random               # play your whole library, shuffled
  python3 music.py --playlist "My Mix"    # play a specific playlist, shuffled
  python3 music.py --stop                 # pause playback

If Music.app isn't running, has no playable songs, or AppleScript fails, the
script prints a message and exits non-zero — in that case just use the in-game
M key, which plays the built-in synth/electronic music instead.
"""
import subprocess
import sys

APP = "Music"


def osascript(src: str) -> subprocess.CompletedProcess:
    return subprocess.run(["osascript", "-e", src], capture_output=True, text=True)


def play_playlist(name: str) -> bool:
    script = (
        f'tell application "{APP}"\n'
        f"  activate\n"
        f"  set shuffle enabled to true\n"
        f'  play playlist "{name}"\n'
        f"end tell"
    )
    return osascript(script).returncode == 0


def play_random() -> bool:
    candidates = [
        # Preferred: the special "Library" playlist (every song in the library).
        f'tell application "{APP}"\n'
        f"  activate\n"
        f"  set shuffle enabled to true\n"
        f'  play playlist "Library"\n'
        f"end tell",
        # Fallback: a random track of the first playlist, with shuffle on.
        f'tell application "{APP}"\n'
        f"  activate\n"
        f"  set shuffle enabled to true\n"
        f"  play (some track of playlist 1)\n"
        f"end tell",
    ]
    for script in candidates:
        if osascript(script).returncode == 0:
            return True
    return False


def stop() -> None:
    osascript(f'tell application "{APP}" to pause')


def main() -> None:
    args = sys.argv[1:]
    if "--stop" in args:
        stop()
        print("Music paused.")
        return
    if "--playlist" in args:
        i = args.index("--playlist")
        name = args[i + 1] if i + 1 < len(args) else ""
        if not name:
            print('Usage: python3 music.py --playlist "Playlist Name"')
            sys.exit(2)
        if play_playlist(name):
            print(f'Playing playlist "{name}" (shuffled).')
        else:
            print(f'Could not play playlist "{name}". Use the in-game M key instead.')
            sys.exit(1)
        return
    if "--random" in args:
        if play_random():
            print("Playing your Music library (shuffled).")
        else:
            print("Could not play random songs. Use the in-game M key instead.")
            sys.exit(1)
        return
    print(__doc__)


if __name__ == "__main__":
    main()
