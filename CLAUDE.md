# CLAUDE.md — a-starter-kits

Each top-level folder is one kit (`PyFolderApp/`, …) with its own `CLAUDE.md`.
Versions are `v-<main>-<n>`: bump only `<n>` per release unless the user asks for a new main version.

## Releasing a kit (from any session that can push)
1. Add a `### v-X-Y` section under the kit's `## <Kit>` heading in `CHANGELOG.md`
   (it becomes the release notes); update the version in `README.md`'s table.
2. Commit and push `main`.
3. `git tag <Kit>-v-X-Y && git push origin <Kit>-v-X-Y`
   → `.github/workflows/release.yml` zips `<Kit>/` as `<Kit>-starterkit-v-X-Y.zip` and publishes
   the GitHub Release. Check with `gh run list --repo ericotjo001/a-starter-kits`.
- Keep `.bat` files CRLF (`.gitattributes` enforces it).
