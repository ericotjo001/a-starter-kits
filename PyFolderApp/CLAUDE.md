# CLAUDE.md — PyFolderApp starter kit (read this first)

You (an LLM / Claude Code) were given this kit to build a new **Python program that is
distributed as ONE plain folder with a folder-style installer**. The installer machinery in
`src/` is finished and tested (taken from a working app); your job is to plug the real
program in and rename the identity. **Do not rewrite the installer unless asked.**

## First steps (in this order)
1. Ask the user (only what you don't know): app name, what it does, GUI (Tkinter) or not,
   2-letter icon text, colours (optional).
2. Edit `src/appinfo.py` — the ONLY place for identity: `NAME`, `VERSION` (start `v-1-0`),
   `DESCRIPTION`, `ENTRY`, `MIN_PYTHON`, `NEEDS_TK`, `ICON_*`, `BUNDLE_PREFIX`, `LINUX_CATEGORIES`.
3. Rename `src/myapp/` to the app's package name; update `ENTRY` ("package.module:function";
   the function receives the argv list).
4. Regenerate the default icon: `python src/iconmaker.py 00 src/assets`.
5. Write the program in the package. Replace `README.md` with the app's own README
   (keep its "Install" section). Rewrite this CLAUDE.md for the new project: keep
   "Hard rules", "Versioning", "Installer behaviour" and "Folder layout", add the app's own
   design notes, delete "First steps".
6. Test (see "Testing"), then build the release zip: `python tools/make_release.py`.

## Hard rules
- Standard library (+ Tkinter) only. Third-party pure-Python libs are **vendored** into
  `src/vendor/` (on `sys.path` via `main.py`), never pip-installed by the user.
- Every path is resolved relative to the main folder via `src/paths.py`, never the CWD.
- Code lives in `src/` and is never written at runtime; everything the app writes goes in
  `states/` (kept on update). Never write outside the main folder except user-chosen files,
  OS launchers the user agreed to in setup, and the copy setup makes.
- The app runs on whatever interpreter `states/config.json` names; never hardcode a Python path.
- Setup files (`setup.py`, `install.py`, `launchers.py`, `finish.py`, `embfix.py`,
  `embx.py`, `iconmaker.py`, `appinfo.py`) stay Python 3.6-compatible and stdlib-only.
- App code: Python `MIN_PYTHON`+ syntax; keep modules under ~400 lines.

## Versioning
Releases are named `<NAME>-v-<main>-<n>` (`appinfo.VERSION`, e.g. `v-1-0`). For every new
release bump only `<n>` (v-1-1, v-1-2, …); bump `<main>` only when the user says so.
Release file: `dist/<NAME>-v-<main>-<n>.zip` → extracts to `<NAME>-v-<main>-<n>/`.

## Installer behaviour (already implemented — keep it)
1. The user unzips the release and starts the installer for their OS:
   `installer-windows/setup.bat` (double-click), `installer-macos/setup.command`
   (double-click; first time right-click → Open), `installer-linux/setup.sh`.
   Each finds a Python: `pyembx/python/` first (portable Python WITH Tkinter), then `pythonemb/`,
   then system `python3`/`python`/`py -3`. None found: Windows offers to download a portable
   Python into `pyembx/` with `installer-windows/getpython.bat` (plain batch: curl.exe, findstr,
   `certutil -hashfile` SHA-256 check, tar.exe — built into Win10 1803+/Server 2019+; NO .ps1
   script file, because locked-down servers block those by Group Policy; only if curl/tar are
   missing it runs `getpython.ps1` as text via `[scriptblock]::Create`). macOS/Linux print a
   clear message (install Python, or put a portable build into `pyembx/`).
2. `src/setup.py` shows a Tk dialog (console fallback, `--no-gui`; scripted: `--yes --mode
   system|embx|embedded --label L --dest DIR`):
   - **Python**: System (default), **Portable Python with Tkinter** (`embx`, `pyembx/`) or
     Embedded (`pythonemb/`); validated (version ≥ MIN_PYTHON,
     working Tkinter if `NEEDS_TK`). The python.org Windows *embeddable* zip has no Tkinter:
     `embfix.py` offers to download python.org's `tcltk.msi`, extract it (`msiexec /a`,
     no admin) and add it.
   - `embx`: `src/embx.py` downloads **python-build-standalone** (github.com/astral-sh/
     python-build-standalone, `install_only` builds, include Tkinter, all 3 OSes): reads
     `latest-release.json` from raw.githubusercontent.com (no GitHub API: rate-limited), then
     that release's `SHA256SUMS`, picks CPython 3.12 (else 3.13, else newest) for this OS/CPU,
     verifies SHA-256, extracts safely to `pyembx/python/`. GUI: "Download it" button; console:
     Y/n prompt; `--mode embx --yes` downloads without asking. Also `python src/embx.py`.
     embx/embedded paths are stored relative to the main folder (portable).
   - **Label** (default `00`): several copies can coexist; it names the folder `<NAME>-<label>`,
     launchers, window class/taskbar id, and the icon shows its first 2 characters.
   - **Location** (default Desktop; "Keep Here" = no copy). Setup copies the folder to
     `<location>/<NAME>-<label>` **without** `installer-*/`, CLAUDE.md, tools/, dist/
     (`install.SKIP_TOP`) and re-runs `setup.py --here` inside the copy.
3. **Update in place**: pointing a newer installer at an existing `<NAME>-<label>` replaces
   `src/` (old one moved aside; restored if copying fails; fails cleanly if that copy is running
   on Windows) and **keeps `states/`, `pyembx/` and `pythonemb/`**; config is merged.
4. Writes `states/config.json` (`{"python", "mode", "label"}`), the labelled icons
   (`states/icons/`: PNG/ICO/ICNS/SVG, pure Python from `src/assets/glyphs.py`) and launchers
   in the main folder:
   - Windows: `<NAME>-<label>.lnk` + `.bat` + `.pyw` (pythonw, no console); optional Start-menu
     + Desktop shortcuts carrying the AppUserModelID so a taskbar pin keeps the icon (`winshell.py`).
   - macOS: `<NAME>-<label>.app` (Info.plist, icns, shell script exec'ing the configured Python);
     quarantine removed.
   - Linux: `<NAME>-<label>.desktop` + `.sh`; optional `~/.local/share/applications` entry.
5. Finish: one short message (`finish.py`): "installed in …" / "updated, data kept" with
   **Open Folder** / Close; the console window closes by itself on success (pauses on errors).

## Folder layout
```
<NAME>/                      main folder (in the zip: <NAME>-v-X-Y/)
├── CLAUDE.md, README.md     (CLAUDE.md, tools/ are dev-only: not in the zip/installs)
├── installer-windows/setup.bat (+ getpython.bat/.ps1)   installer-macos/setup.command   installer-linux/setup.sh
├── <NAME>-<label>.*         launchers made by setup (not in the zip)
├── src/
│   ├── appinfo.py           identity — edit this
│   ├── main.py              entry: sys.path, version check, taskbar id, calls appinfo.ENTRY
│   ├── paths.py             all paths; label(), wm_class(), icon_dir()
│   ├── taskbar.py           apply_identity(toplevel) — Windows pin icon, call per window
│   ├── winshell.py          Windows AppUserModelID (ctypes COM)
│   ├── setup.py install.py launchers.py finish.py embfix.py embx.py iconmaker.py   the installer
│   ├── assets/              default "00" icons + glyphs.py (font atlas: A-Z a-z 0-9 - _)
│   ├── vendor/              vendored third-party libs (create when needed)
│   └── myapp/               THE PROGRAM (rename) — app.py is a sample Tk window
├── states/                  written at runtime (only README.txt shipped)
├── pyembx/                  portable Python with Tkinter, downloaded by setup (only README.txt shipped)
├── pythonemb/               optional portable Python, user-supplied (only README.txt shipped)
└── tools/make_release.py    builds dist/<NAME>-<VERSION>.zip
```

## Writing the program
- GUI: create the root as `tk.Tk(className=paths.wm_class())`, title `paths.wm_class()`, icon
  `paths.icon_dir() / "icon-64.png"`, and call `taskbar.apply_identity(window)` for every
  top-level window (see `src/myapp/app.py`).
- Settings/data/logs: under `paths.STATES_DIR` (`paths.ensure_dir`).
- Console (non-GUI) program: set `NEEDS_TK = False`. Note the launchers start the app without a
  terminal (Windows pythonw, Linux `Terminal=false`, macOS .app); for a console app change
  `launchers.py` accordingly (Windows: `python.exe` in the .lnk/.bat; Linux: `Terminal=true`;
  macOS: have the .app run `open -a Terminal` on a `.command` script).
- Native files in `src/vendor/` on macOS are un-quarantined by setup already.

## Testing
- `python -m py_compile` over all `.py` files.
- Linux/headless: `python3 tools/make_release.py`, unzip to a temp dir, then
  `python3 <unzipped>/src/setup.py --yes --mode system --label t1 --dest <tmp>` → check
  `<tmp>/<NAME>-t1/` has `src/`, `states/config.json`, `states/icons/`, launchers, and NO
  `installer-*`/CLAUDE.md/tools. Write a file into `states/`, run the same command again →
  it says "updated" and the file is still there. Start the app with `<NAME>-t1.sh`
  (use `xvfb-run -a` without a display).
- Portable Python: same with `--mode embx` (downloads ~30-60 MB into `pyembx/`); config.json
  must then hold a relative `pyembx/...` path.
- `.bat` files must keep CRLF line endings.
- Windows/macOS: ask the user to run the installer and report the final message.
