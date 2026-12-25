# a-starter-kits

Starter kits for building apps that **install as one plain folder** — no system-wide
installer, no admin rights. Hand a kit to an LLM (Claude Code, etc.) or start from it yourself:
the installer machinery is finished and tested, you plug your program in.

| Kit | Language | Version | |
|---|---|---|---|
| [PyFolderApp](PyFolderApp/) | Python + Tkinter | v-0-1 | [download](../../releases) |

## PyFolderApp — what you get

- **Installers for Windows, macOS and Linux** (`installer-windows/setup.bat`,
  `installer-macos/setup.command`, `installer-linux/setup.sh`) with a small setup dialog
  (console fallback, and fully scriptable with `--yes`).
- **Choose the Python**: the system one, a portable Python *with Tkinter* that setup downloads
  for you (python-build-standalone, SHA-256 verified), or your own portable build.
  Works on locked-down Windows servers: no admin rights, no PowerShell script files.
- **Labelled copies**: install several independent copies side by side (`MyApp-00`,
  `MyApp-work`, …), each with its own icon text, launcher and taskbar identity.
- **Safe updates**: run a newer installer over an existing copy — the program is replaced,
  user data in `states/` is kept.
- **Native launchers**: `.lnk`/`.bat` on Windows (taskbar pins keep your icon), an `.app`
  bundle on macOS, `.desktop` on Linux. Icons are generated in pure Python.
- **Release script**: `python tools/make_release.py` → `dist/<NAME>-<VERSION>.zip`.
- Standard library only; setup runs on Python 3.6+.

## Quick start

1. Download `PyFolderApp-starterkit-v-0-1.zip` from [Releases](../../releases) (or copy
   the `PyFolderApp/` folder).
2. **With an LLM**: give it the folder and say *"read CLAUDE.md and build <your app>"*.
   **By hand**: edit `src/appinfo.py` (name, version, icon), rename `src/myapp/`, write your
   program, then run `python tools/make_release.py`.
3. Your users unzip the release and double-click the installer for their OS.

Details: [`PyFolderApp/CLAUDE.md`](PyFolderApp/CLAUDE.md) (how it works, rules, testing).

## License

MIT — see [LICENSE](LICENSE). Third-party notes: [THIRD_PARTY.md](THIRD_PARTY.md).
