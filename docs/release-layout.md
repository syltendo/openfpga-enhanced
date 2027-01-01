# Release layout

Nothing is published yet and the `syltendo/openfpga-enhanced`
repository has not been created; this is the layout the first release
will use. The channel research behind it is summarised in
[distribution.md](distribution.md).

## Repository

```
openfpga-enhanced/
  README.md                  collection overview, entry table
  LICENSE / NOTICE.md        MIT for original work; scope and credits
  CHANGELOG.md
  CONTRIBUTING.md
  docs/                      install, schema, testing, licensing, naming
  schemas/manifest.schema.json
  templates/game-entry/      copy this to start an entry
  tools/validate.py          stdlib-only checker (see docs/validation.md)
  games/
    <author.core>/           one folder per upstream core
      <game-slug>/           one folder per game entry
        manifest.json
        README.md
        DESIGN.md            planned entries only; no files/ yet
        files/               SD-card paths, exactly as they install
          Assets/<platform>/<author.core>/... 
          Presets/<author.core>/...
```

Grouping by core first keeps credit and compatibility obvious: everything
under `games/jotego.jttwin16/` needs Jotego's `jttwin16`, and a core
update that breaks entries is easy to scope.

## Release zips

Three zip shapes, all mirroring the SD card root so unzipping at the
root is the install:

- **Per entry:** `openfpga-enhanced-<game-slug>-v<version>.zip`
- **Per core:** `openfpga-enhanced-<author.core>-v<version>.zip` — every
  published entry for one upstream core; this is the pupdate Pocket
  Extras asset, so its prefix must be unambiguous in the release.
- **Whole collection:** `openfpga-enhanced-v<version>.zip` — the merge
  of every published entry's `files/` tree. The packaging step fails if
  two entries would write different bytes to the same path.

Per-core and whole-collection zips contain only `Assets/` and
`Presets/`; per-entry zips may add `README.md` and `manifest.json` at
the root. Each release also carries a generated `index.json` (every
published entry, file list with SHA-256, ROM output, required sets,
tested core versions) for the future plugin and Pocket Arcade, plus
`SHA256SUMS.txt`. See [distribution.md](distribution.md).

Inside either zip:

```
Assets/<platform>/<author.core>/_enhanced/<Game>.json
Assets/<platform>/<author.core>/_enhanced/<Game>.mra      (Enhanced)
Presets/<author.core>/Interact/<platform>/<author.core>/_enhanced/<Game>.json
README.md            the entry README (per-entry zip) or collection README
LICENSE
NOTICE.md
manifest.json        the entry manifest (per-entry) or a collection index
```

Hard rules for every zip:

- **Zero ROMs.** No `.rom`, no ROM sets, nothing under `common/`.
- No `Cores/`, `Platforms/`, platform images, or `Settings/`.
- MRAs beside their instance JSON, never in `common/` (updaters treat
  `common/` MRAs as auto-build inputs; that is not what these are).
- Instance JSONs, MRAs, and presets live in `_enhanced/` (presets
  mirror the instance path), never `_alternatives/` — that folder is
  for regional/revision variants and some updaters skip it — and never
  `_extras/`. The validator enforces this.
- Interact/preset JSON minified; bitstream-length limits do not apply
  here because no core ships, but preset size does — see validation.
- An entry whose manifest says `publication.state: unpublished` is
  excluded unless the release is explicitly overridden for a private
  test build, and the zip name then carries `-test`.

## Versioning

Collection releases use `vMAJOR.MINOR.PATCH`. Each entry also carries its
own version in its README/manifest history; a collection bump does not
imply every entry changed. The CHANGELOG says which entries changed.
