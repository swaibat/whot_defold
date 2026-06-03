# Whot — Defold port

A complete port of the Godot (GDScript) single-player **Whot** card game to
**Defold (Lua)**. The game logic, AI, rules, turn flow, penalties and scoring
were ported faithfully; the Defold project below is runnable out of the box
with placeholder card art.

## Run it

1. Install the [Defold editor](https://defold.com/).
2. `File → Open Project` and select `game.project` in this folder.
3. Press **Build** (or `Project → Build`). The app boots into the lobby; tap
   **QUICK PLAY** to start a match.

The project also builds from the command line with
[bob](https://defold.com/manuals/bob/) if you prefer.

## Project structure

```
game.project                 Project config (bootstrap, display 720x1280, input)
input/game.input_binding     "touch" -> left mouse / touch
assets/
  whot.font                  Bitmap font (DejaVuSans-Bold.ttf)
  cards.atlas                One animation per card ("1C", "20W", "BACK_DEFAULT", ...)
  main.atlas                 background / logo / exit ui images
  images/cards/*.png         51 placeholder card images (swap for real art, below)
  images/ui/*.png            background, logo, exit
main/
  main.collection            Bootstrap collection (socket "main")
  loader.go / loader.script  Scene manager: swaps lobby <-> game via collectionproxy
lobby/
  lobby.collection / .go
  lobby.gui / .gui_script     Menu: QUICK PLAY, PLAY ONLINE (coming soon)
game/
  game.collection            Hosts the game + gui objects
  game.go / game.script       Table logic: deal, turns, penalties, AI, win/scoring
  gui.go
  game.gui / .gui_script      HUD: history log, turn/shape badges, skip, exit,
                              shape selector, game-over panel
card/
  card.go / card.factory      A card = a single sprite driven by game.script
modules/                     Pure-Lua, engine-free, unit-tested:
  whot_rules.lua              Rules engine (port of WhotRules.gd)
  whot_ai.lua                 Strategic AI (port of WhotProAI.gd)
  card_defs.lua               Deck composition + sprite-sheet grid map
  update_manager.lua          No-op stub (see "Android updates" below)
test/run_tests.lua           22 assertions over rules/AI/deck (run with any Lua 5.x)
tools/
  gen_placeholders.py         (Re)generate placeholder card + ui PNGs (PIL)
  gen_atlases.py              Rebuild cards.atlas / main.atlas from images on disk
  slice_cards.py              Slice the real whot.webp sheet into per-card PNGs
```

## Using the real card art

The original art is one sprite sheet (`whot.webp`, 2048x1024, an 11x5 grid).
To use it instead of the placeholders:

1. Copy `whot.webp` to `assets/images/whot.webp`.
2. `python3 tools/slice_cards.py`   — cuts it into 51 PNGs named per card.
3. `python3 tools/gen_atlases.py`   — rebuilds `assets/cards.atlas`.
4. Rebuild in the Defold editor.

No code changes are needed: each card image becomes an atlas animation named
`<value><shape>` (e.g. `1C`, `20W`, `BACK_DEFAULT`), which is exactly what the
game plays via `sprite.play_flipbook`.

## Notes on the port

- **Architecture.** Godot Nodes/signals/`change_scene` became Defold
  GameObjects + message passing + collection proxies. The big code-built Godot
  HUD is rebuilt dynamically in `game.gui_script`. `ShapeSelector.gd` (not
  supplied) was reimplemented as the in-HUD shape selector.
- **Logic parity.** Deck (54 cards), matching, card effects (Hold-On,
  Pick-Two=2, Pick-Three=3, Suspension/skip, General Market, Whot=shape call),
  penalty transfer (penalties transfer rather than stack), reshuffle, alternating
  starter persistence, AI decisions and hand-point scoring all match the Godot
  source and are covered by `test/run_tests.lua`.
- **Animations simplified.** Deal / play / draw / reshuffle use clean
  `go.animate` tweens. The elaborate Godot riffle-shuffle choreography is
  intentionally simplified.
- **Coordinates.** Design space is 720x1280 (y-up). Touches are mapped from
  window pixels into design space in `game.script` so table hit-testing stays
  correct when the window is resized; GUI buttons use `gui.pick_node` (adjust
  handled automatically).
- **Android in-app updates.** Godot's `update_manager.gd` used the Android-only
  `InAppUpdateGodot` plugin. Defold has no built-in equivalent — it needs a
  native extension wrapping the Play In-App Update API. `modules/update_manager.lua`
  is a safe no-op so everything else runs on every platform.
# whot_defold
