# Factory - An Industrial Devolution, rebuilt with Centris

This repository builds the 68k Macintosh version of **Factory - An Industrial Devolution**
(Factory 1.3) into a native Windows program. It uses [Centris](https://github.com/alondero/centris),
a static recompiler and Macintosh Toolbox runtime. Static recompilation translates the original
program's machine code to C once at build time; the finished program does not contain an emulator.

The original game is not included and must not be committed. You need your own copy of the
`factory_industrial_devol.sit` StuffIt archive.

## Setup

Use Windows, Python 3.11 or later, and the MinGW-w64 C compiler. Clone with submodules, or
initialise the Centris submodule after cloning:

```powershell
git clone --recurse-submodules https://github.com/alondero/factory-recomp.git
cd factory-recomp
```

If you already cloned without submodules:

```powershell
git submodule update --init
```

Then create a virtual environment and install Centris and the Python dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e centris -r requirements.txt
```

Put `factory_industrial_devol.sit` in the repository root. If your copy is elsewhere, create the
ignored local configuration file `game.local.toml`:

```toml
[source]
archive = "D:/path/to/factory_industrial_devol.sit"
```

## Build and run

Run these commands from PowerShell:

```powershell
.\.venv\Scripts\python -m centris build .
.\factoryanindustrialdevolution.exe
```

The build writes `factoryanindustrialdevolution.exe` and a `FactoryAnIndustrialDevolutionData`
folder containing the extracted month files, graphics, sounds, and preferences. Keep
`FactoryAnIndustrialDevolutionData` beside the executable.

Use `--clean` after changing extraction or hook code:

```powershell
.\.venv\Scripts\python -m centris build . --clean
```

To inspect trap coverage for the recompiled binary:

```powershell
.\.venv\Scripts\python -m centris survey .
```

## Tests and checks

```powershell
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\python -m compileall -q extract.py tests
.\.venv\Scripts\python -m ruff check extract.py tests
```

The tests include recompiler checks, unit tests for resource file creation and the window config
hook, and headless scripted runs of the real game with deterministic virtual time. A manual
scripted run looks like:

```powershell
.\factoryanindustrialdevolution.exe --headless --script path\to\script.txt --data-dir path\to\data
```

## Project layout

| File or folder | Purpose |
| --- | --- |
| `centris/` | Generic recompiler and runtime, as a git submodule |
| `game.toml` | Machine-independent build and runtime settings |
| `game.local.toml` | Machine-specific source archive path; never committed |
| `extract.py` | Extractor for Factory's StuffIt archive |
| `hooks.c` | Fixed 640x480 screen and windowed menu/dialog presentation |
| `tests/` | Recompiler checks, unit tests, and scripted game tests |

## Legal note

Factory - An Industrial Devolution is a commercial game. This repository contains only the porting
configuration, extraction script, hooks, and tests. Do not commit the original archive, extracted
resources, built executables, save data, or `game.local.toml`. This project is not affiliated with
or endorsed by the original publisher, trademark holder, or Apple Inc.
