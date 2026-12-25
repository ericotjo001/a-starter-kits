# MyApp

> **LLM / Claude Code: read `CLAUDE.md` first.** This folder is a starter kit for a portable,
> folder-installed Python program; `CLAUDE.md` says what to change.

A portable Python app that lives in one folder — no system-wide install.

## Install (Windows, macOS, Linux)
1. Unzip `MyApp-v-X-Y.zip`.
2. Start the installer for your computer:
   - **Windows**: double-click `installer-windows\setup.bat`
   - **macOS**: double-click `installer-macos/setup.command` (first time: right-click → Open)
   - **Linux**: run `sh installer-linux/setup.sh`
3. Choose the Python, a label (default `00`) and where to put the folder (default: Desktop).
4. Click **Open Folder** and start `MyApp-<label>` from there.

Needs Python 3.9+ with Tkinter (python.org installers include it). No Python? Setup can
download a portable Python with Tkinter into `pyembx/` (no admin rights needed).

**Update**: run the newer installer with the same label and location — the program is replaced,
your data in `states/` is kept. Different labels = independent copies side by side.
