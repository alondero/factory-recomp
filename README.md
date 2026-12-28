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

## Centris updates

Every day the "Update centris" workflow looks for a newer Centris that passed its own checks. It builds and tests the game with
it, and commits it to `main` if everything works. If not, the game keeps its version and an issue links to the failed run. It can
also be started by hand under Actions. Players get the update with the next release.

## Releases

The [releases page](https://github.com/alondero/factory-recomp/releases) has ready-made builds for Windows and Android. They leave out the
original's pictures, sounds, text and other data, so you need your own copy of `factory_industrial_devol.sit`:

1. Unpack the download.
2. Put `factory_industrial_devol.sit` in its folder, still packed.
3. Start the game. The first start reads your copy, which can take a minute.

On Android (5.0 or later, 64-bit ARM), install the `.apk` instead. It asks for `factory_industrial_devol.sit` when it first starts. Its icon is the
original's, the only picture from it that the app holds.

v0.0.1 predates these builds and holds only source code.

Maintainers publish a release with *Actions > Release > Run workflow*, which asks for a version tag such as `v1.0.0`. The
workflow builds and tests the game, checks that none of the original's data is in the executable, and checks that the
download plays like the ordinary build once completed. It takes the original from a private repository, which needs the
first two of these settings under *Settings > Secrets and variables > Actions*:

- the variable `ORIGINALS_REPO`: the private repository with `factory_industrial_devol.sit` in its root, as `owner/name`;
- the secret `ORIGINALS_PAT`: a fine-grained token that can only read the contents of that repository;
- the secret `ANDROID_KEYSTORE`: the key that signs the Android app, as a keystore file in base64;
- the secret `ANDROID_KEYSTORE_PASSWORD`: its password.

Make the keystore once and keep a copy of it: Android installs an update only if it has the same key.

```sh
keytool -genkeypair -keystore release.keystore -storetype PKCS12 -alias release -keyalg RSA -keysize 4096 -validity 20000 -dname "CN=release"
base64 -w0 release.keystore
```

**Do not share the result of an ordinary `centris build`: it contains the original's data.** To make a build you can
share, run `python -m centris package . v1.0.0` (needs `pip install pyinstaller`).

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

## Licence

The code in this repository is released under the MIT licence; see [LICENSE](LICENSE). The licence does not cover
Factory - An Industrial Devolution itself, which belongs to its owners and is not included. This project is not affiliated with or
endorsed by them or by Apple Inc.
