# Changelog

## PyFolderApp

### v-0-1
- Portable Python **with Tkinter** (`pyembx/`): setup can download python-build-standalone
  (SHA-256 verified) — "Download it" button in the GUI, Y/n in the console, `--mode embx`.
- Windows: `getpython.bat` downloads it with built-in tools only (curl, certutil, tar), so it
  works on locked-down servers without admin rights where PowerShell scripts are blocked.
- Fixed: Windows `.bat` files now have CRLF line endings.

### v-0-0
- First version: folder-copy installer for Windows, macOS and Linux, labelled copies,
  in-place updates that keep `states/`, launchers and generated icons.
