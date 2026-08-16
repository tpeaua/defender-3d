#!/usr/bin/env python3
"""
DEFENDER 3D — launcher (music + game).

Detects music on the MacBook, asks what you want, starts it, then opens the game.

  python3 play.py

Flow:
  * If Music.app has songs -> a dialog asks: "Random" / "Playlist" / "Game music".
      - Random    -> play the whole library, shuffled.
      - Playlist  -> pick one of your playlists (or type a name).
      - Game music -> skip external music (the in-game synth loop plays).
  * If there is no music (or AppleScript fails) -> opens the game with its
    built-in synth music auto-started, no prompt.

A web page can't reach your music library (browser sandbox), so the
playlist/random options run here via AppleScript. The game's built-in music
(also toggled in-game with M) is the automatic fallback.
"""
import os
import subprocess
import sys

APP = "Music"
HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.join(HERE, "game.html")


def osascript(src):
    return subprocess.run(["osascript", "-e", src], capture_output=True, text=True)


def count_tracks():
    r = osascript(f'tell application "{APP}" to count of every track')
    if r.returncode == 0:
        try:
            return int(r.stdout.strip())
        except ValueError:
            return None
    return None


def playlist_names():
    r = osascript(f'tell application "{APP}" to get name of every user playlist')
    if r.returncode != 0:
        return []
    return [s.strip() for s in r.stdout.strip().split(",") if s.strip()]


def play_playlist(name):
    return osascript(
        f'tell application "{APP}"\n'
        f"  activate\n"
        f"  set shuffle enabled to true\n"
        f'  play playlist "{name}"\n'
        f"end tell"
    ).returncode == 0


def play_random():
    for script in (
        f'tell application "{APP}"\n  activate\n  set shuffle enabled to true\n  play playlist "Library"\nend tell',
        f'tell application "{APP}"\n  activate\n  set shuffle enabled to true\n  play (some track of playlist 1)\nend tell',
    ):
        if osascript(script).returncode == 0:
            return True
    return False


def dialog(buttons, prompt):
    b = ", ".join(f'"{x}"' for x in buttons)
    r = osascript(
        f'display dialog "{prompt}" buttons {{{b}}} default button "{buttons[0]}"'
    )
    if r.returncode != 0 or ":" not in r.stdout:
        return None
    return r.stdout.strip().split(":", 1)[1].strip()


def choose(items, prompt):
    lst = ", ".join(f'"{x}"' for x in items)
    r = osascript(f'choose from list {{{lst}}} with prompt "{prompt}"')
    if r.returncode != 0:
        return None
    return r.stdout.strip()


def prompt_text(prompt):
    r = osascript(f'display dialog "{prompt}" default answer ""')
    if r.returncode != 0 or ":" not in r.stdout:
        return None
    return r.stdout.strip().split(":", 1)[1].strip()


def open_game(use_builtin):
    url = "file://" + GAME + ("?music=1" if use_builtin else "")
    subprocess.run(["open", url])


def main():
    n = count_tracks()
    if not n:  # None (unknown) or 0 -> no music
        print("No songs found in Music — starting the game with its built-in music.")
        open_game(use_builtin=True)
        return

    print(f"Music library has {n} tracks.")
    choice = dialog(["Random", "Playlist", "Game music"], "DEFENDER 3D — music?")
    if choice == "Random":
        if play_random():
            print("Playing your library (shuffled).")
            open_game(use_builtin=False)
        else:
            print("Could not start random play — using built-in game music.")
            open_game(use_builtin=True)
    elif choice == "Playlist":
        names = playlist_names()
        pick = choose(names, "Pick a playlist") if names else prompt_text("Enter playlist name:")
        if pick and play_playlist(pick):
            print(f'Playing playlist "{pick}".')
            open_game(use_builtin=False)
        else:
            print("Could not play that playlist — using built-in game music.")
            open_game(use_builtin=True)
    else:  # "Game music" or cancelled
        print("Using the built-in game music.")
        open_game(use_builtin=True)


if __name__ == "__main__":
    main()
