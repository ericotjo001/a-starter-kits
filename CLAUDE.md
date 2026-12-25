# CLAUDE.md — a-starter-kits

Each top-level folder is one kit (`PyFolderApp/`, …) with its own `CLAUDE.md`.
Versions are `v-<main>-<n>`: bump only `<n>` per release unless the user asks for a new main version.

## Releasing a kit (from any session that can push to main)
1. Add a `### v-X-Y` section at the top of the kit's `## <Kit>` part of `CHANGELOG.md`
   (it becomes the release notes); update the version in `README.md`'s table.
2. Commit and push `main`. `.github/workflows/release.yml` sees the new version, zips `<Kit>/`
   as `<Kit>-starterkit-v-X-Y.zip` and publishes release `<Kit>-v-X-Y` (it skips versions that
   already have a release). Check with `gh run list --repo ericotjo001/a-starter-kits`.
- Keep `.bat` files CRLF (`.gitattributes` enforces it).
