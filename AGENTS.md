# Factory - An Industrial Devolution recompilation project

This project builds the original 68k Macintosh game from `factory_industrial_devol.sit` into the
native Windows executable `factoryanindustrialdevolution.exe` using the nested Centris checkout.

## Commands

Run from this directory:

```powershell
.\.venv\Scripts\python -m centris build .
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\python -m centris survey .
```

Run the game with:

```powershell
.\factoryanindustrialdevolution.exe
```

Keep `FactoryAnIndustrialDevolutionData` beside the executable. It contains the month files,
graphics and sounds extracted from the original archive, and is also where preferences are written.

## Verification expectations

Before handing off changes, keep these green:

```powershell
.\.venv\Scripts\python -m unittest discover -s tests -v
cd centris
..\.venv\Scripts\python -m unittest discover -s tests -v
..\.venv\Scripts\python -m centris check-runtime
..\.venv\Scripts\python -m ruff check .
```

The nested `centris` directory is its own generic-library repository. Do not move Factory-specific
behaviour into it; use this project's `game.toml`, extraction script, or hooks instead.
