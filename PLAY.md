# DEFENDER 3D — how to play

A 3D re-imagining of the 1981 Williams arcade classic, built with three.js.

## Goal

Fly over the planet surface and protect the **10 humanoids**. Landers descend and
abduct them; if a Lander carries a humanoid up to the top of the sky it becomes a
**Mutant**. Lose all 10 humanoids and the planet explodes.

## Controls

| Key | Action |
| --- | --- |
| `W` / `↑` | climb |
| `S` / `↓` | dive |
| `A` / `←` | strafe left |
| `D` / `→` | strafe right |
| `Shift` | thrust (speed up) |
| `Ctrl` (or `C`) | reverse (slow / fly back) |
| `F` | fire front lasers (hold for auto-fire) |
| `G` | fire rear lasers (hold for auto-fire) |
| `E` | toggle targeting scopes |
| `B` | drop bomb (falls and explodes on impact) |
| `H` | hyperspace (emergency jump) |
| `M` | music on/off |
| `Enter` | start (from title) |
| `R` | restart (after game over) |

## Scoring & enemies

| Enemy | Points | Behavior |
| --- | --- | --- |
| Lander | 150 | descends, abducts humanoids, then climbs to mutate them |
| Mutant | 150 | fast, homing, shoots |
| Baiter | 200 | very fast, homing — appears if you loiter |
| Bomber | 250 | flies across, drops mines |
| Pod | 1000 | releases Swarmers |
| Swarmer | 150 | small, swarms you |
| Mine | 50 | falls from Bombers |

- **Catch** a falling humanoid (fly under it): +250.
- **Land it back on the surface** (dive to the ground while holding it): +500.
- Extra ship every **10,000** points.
- Bombs are unlimited. Hyperspace refills +1 each wave (max 5).

## Running

Open `game.html` (or the meridian-generated `build/index.html`) in any modern
browser. The game loads three.js from a CDN, so it needs a network connection on
first load.
