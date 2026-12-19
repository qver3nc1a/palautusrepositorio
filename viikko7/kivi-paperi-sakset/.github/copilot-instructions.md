# Repository guidance

## Project and commands

This is a small, dependency-free Python console application for rock-paper-scissors. It is a `uv` project, requires Python 3.14 or newer, and uses `uv.lock` to manage its environment.

- Start the game from the repository root:
  - `uv run python src/index.py`
- Start the browser interface:
  - `uv run python src/verkkopalvelin.py`
  - Open `http://127.0.0.1:8000` in a browser. The server binds to localhost and uses port 8000, not macOS-reserved port 5000.
- Synchronize the environment from the lockfile:
  - `uv sync`
- Run a module directly only if needed, for example:
  - `uv run python src/index.py`

There is currently no configured build step, lint command, test runner, or test suite. Do not add `pytest`, `ruff`, or other tooling merely to run a routine validation unless the task explicitly introduces test/lint tooling.

## Architecture

- `src/index.py` is the interactive entry point. It prints the mode menu, reads input, selects a game through `pelitehdas.luo_peli`, and calls `pelaa()`.
- `src/pelitehdas.py` is the factory. Mode `"a"` creates a human-vs-human game, `"b"` a cyclic AI game, and `"c"` a memory-based AI game.
- `src/kivi_paperi_sakset.py` contains the shared game loop and move validation. Subclasses implement `_toisen_siirto(ensimmaisen_siirto)` so the loop stays the same across game modes.
- `src/tuomari.py` records wins, losses, and draws and applies the Finnish move rules: `k` beats `s`, `s` beats `p`, and `p` beats `k`.
- `src/tekoaly.py` and `src/tekoaly_parannettu.py` are the two AI implementations. The base game classes in `src/kps_*.py` connect those implementations to the shared loop.
- `src/verkkopalvelin.py` serves the browser UI and JSON game endpoints using Python's standard library. It creates games through `pelitehdas.luo_peli`; `web/` contains the static HTML, CSS, and JavaScript. The browser sends moves to the existing game objects, whose shared game class records scores through `Tuomari`.

The project does not use a Python package layout or an `src` package: modules import each other as top-level names and are run with `src` on `PYTHONPATH` by executing `src/index.py`.

## Code conventions

- Keep runtime strings and prompts in Finnish, matching the existing CLI and move names.
- Represent moves with the single lowercase characters `"k"`, `"p"`, and `"s"` (kivi, paperi, sakset).
- Preserve the template-method shape in `KiviPaperiSakset`: valid moves drive the loop, `tuomari.kirjaa_siirto(...)` updates scores, and `_toisen_siirto(...)` varies by game type.
- Reuse the existing classes and game flow as much as possible. Do not reimplement or duplicate game logic; extend the shared loop and existing judge/AI behavior through their current interfaces.
- Add a new game mode through `pelitehdas.luo_peli` and a matching `KiviPaperiSakset` subclass with `_toisen_siirto`; do not duplicate the shared loop.
- Keep AI state inside AI objects. `Tekoaly.anna_siirto()` advances the cyclic move sequence; `TekoalyParannettu` stores and analyzes the player's recent move history.
- A game ends only after a first or second player move is outside `("k", "p", "s")`; preserve this behavior when changing input handling.
- If adding network functionality that listens on a port, do not use port `5000` on macOS because it is reserved there.
