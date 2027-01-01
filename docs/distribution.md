# Distribution

Status: **nothing is published and nobody has been contacted.** This
page summarises the 2027-01-01 distribution research for the chosen
repository name, **`syltendo/openfpga-enhanced`** (displayed as
**openFPGA Enhanced**). The repository does not exist yet; creating it,
opening any pull request, and contacting any upstream author or
catalogue maintainer all wait for Syl's explicit go.

## Recommendation

There is **no generic "add this URL as an updater source" mechanism**
in pupdate, Pocket Sync, or the openFPGA Library for a non-core
collection like this one. openfpga-enhanced ships no ROMs, no cores,
and no bitstreams — only instance JSON, an Enhanced MRA beside its
instance, and minified presets at exact SD paths, plus a ROM the player
builds from their own set. The realistic channels, in order of player
experience versus effort:

1. **Now (v0.x): GitHub Releases with SD-root zips** on
   `syltendo/openfpga-enhanced` — a per-entry zip, a per-core zip, and
   a whole-collection zip. The player unzips at the SD root, builds the
   `.rom` from their own set with the included MRA, and launches from
   Alternatives. Zero gatekeepers, works for everyone, manual updates.
   This is the baseline and the only channel the first release needs.
2. **Next, cheap reach: a pupdate "Pocket Extras" listing** — one
   `additional_assets` entry per upstream core in pupdate's
   `pocket_extras.json`, added by pull request. Players then
   install/update from inside pupdate, which prompts to install the
   base core if it is missing. It is pupdate-only (Pocket Sync has no
   Pocket Extras) and still does not build ROMs. Prepare the exact JSON
   block in this repository; do not open the pull request until Syl
   says so.
3. **Best experience, real work: a pocket-plugin** (a separate
   repository, `syltendo/openfpga-enhanced-plugin`, so plugin releases
   do not collide with collection data releases). The same plugin runs
   in pupdate and Pocket Sync, can auto-run after core updates, checks
   the base core is present, installs instance/MRA/presets byte for
   byte, and — the decisive advantage — can **build the Enhanced
   `.rom` from the player's own MAME set** placed on the card, verify
   CRCs, and uninstall cleanly. It is the only channel that solves the
   "now go build a ROM with another tool" step. It fetches the
   collection index/manifests from `syltendo/openfpga-enhanced` at
   runtime, so adding a game entry does not require a plugin release.
4. **Pocket Arcade integration** as a parallel first-class surface: an
   "Enhanced" variant on the existing game fiche, installed by Pocket
   Arcade's existing MRA-conversion and preset-writing machinery from
   the player's own library, using this collection's `manifest.json` as
   the recipe source. Admin-only prototype first, one entry, Syl
   hardware-tests, then public on his word.

If only one thing beyond zips gets built, build the plugin: it is the
only channel that serves both updaters, builds the ROM, repairs after
core updates, and uninstalls cleanly.

## Explicitly not viable

- **openFPGA Library listing.** The Library catalogues cores; a coreless
  collection has no `core.json` and no bitstream, and there is no
  extras/add-ons entity. The only way in would be shipping a variant
  core with someone else's bitstream, which violates this collection's
  no-cores rule. Do not submit. The Library still matters indirectly:
  it is how players get the upstream cores.
- **Custom asset archives** (pupdate `archives`). They exist to fetch
  ROM/BIOS assets by filename/CRC — the wrong shape and the wrong
  optics for a no-ROMs collection, and they would not reliably place
  instance JSON and presets at mirrored paths.
- **Local inventory / local extras JSON replacement.** Each replaces
  the whole catalogue instead of extending it: terrible player
  experience and a support burden. Useful only for Syl's own testing,
  never a player instruction.
- **A subscribable custom JSON source** does not exist as a player
  feature in either updater. Plugin install-from-GitHub is the
  substitute.

## Release layout

Keep the scaffold, add a generated index and per-core bundles when
packaging is built:

```
syltendo/openfpga-enhanced/
  README.md                  entry table, install routes
  LICENSE / NOTICE.md        MIT for original JSON/docs/scripts
  CHANGELOG.md
  index.json                 GENERATED: every published entry, file
                             list + SHA-256, ROM output, required
                             sets, tested core versions
  docs/                      install, distribution, release layout, …
  schemas/manifest.schema.json
  tools/                     validate.py, package.py (planned)
  games/<author.core>/<game-slug>/
    manifest.json
    README.md
    DESIGN.md                planned entries only
    files/Assets/…  files/Presets/…     exact SD paths, nothing else
```

Release assets on every `vMAJOR.MINOR.PATCH` collection release:

```
openfpga-enhanced-v<version>.zip                      whole collection, SD-root layout
openfpga-enhanced-<author.core>-v<version>.zip        per-core bundle (Pocket Extras asset)
openfpga-enhanced-<game-slug>-v<version>.zip          per-entry, SD-root layout
index.json                                            for plugin / Pocket Arcade fetch
SHA256SUMS.txt
```

Per-core and whole-collection zips contain only `Assets/` and
`Presets/`; per-entry zips may add `README.md` and `manifest.json` at
the root for a human unzipping by hand. Pocket Extras asset prefixes
must be unambiguous across assets in the same release.

Hard packaging rules — packaging fails the release otherwise:

- Zero `.rom` files and zero ROM sets; nothing under any `common/`.
- No `Cores/`, `Platforms/`, platform images, or `Settings/`.
- MRAs beside their instance JSON, never in `common/` (updaters treat
  `common/` MRAs as auto-build inputs).
- Interact/Input presets minified and under a size ceiling, shipped
  byte-for-byte; installers must never re-serialise JSON.
- Two entries writing different bytes to one path is a failure.
- Unpublished and planned entries are excluded unless the build is
  explicitly a private `-test` build.
- Every file's SHA-256 is recorded in `index.json`; entries carry
  `tested_versions` and installers warn, rather than silently install,
  outside the tested range.

## Risks every channel must respect

- **The ROM step.** Manual installs leave a tool step most players will
  fumble; the plugin and Pocket Arcade exist to remove it. Manual docs
  name the exact set and output path, and installers refuse cleanly —
  naming the missing or wrong set — when CRCs do not match. Never fetch
  ROMs over HTTP.
- **Core updates may overwrite or orphan entry files.** Distinct
  "Enhanced" names in `_alternatives/` should not collide with stock
  files, but that is per-core behaviour, not a guarantee. A channel
  that re-runs after core updates (plugin auto-run, Pocket Arcade
  re-install) is materially more robust than a one-shot unzip. Whether
  pupdate re-applies Pocket Extras after a core update is unverified;
  assume a manual re-run until proven.
- **Preset mirror paths are fragile.** A preset one folder off silently
  does nothing, and a stale saved `Settings/` file can override new
  defaults until reset. Installers write exact manifest paths, never
  ship `Settings/`, and update flows warn about or offer to clear the
  entry's own saved settings.
- **Unattended updates cancel plugin prompts.** The plugin's auto-run
  path must be prompt-free when everything is already in order:
  verify-and-repair silently, ask only when a real choice is needed,
  and degrade to a log line.
- **Provenance before publishing.** An MRA derived from an upstream
  author's MRA may carry that author's licence (for example GPL). Each
  entry's manifest records provenance, and it must be resolved before
  the first release — the Gradius Enhanced entry already flags this.
- **Unverified claims stay out of the README.** Whether Pocket Sync
  accepts a coreless Assets/Presets zip by drag-and-drop, and whether
  Pocket Extras self-heals after core updates, must be tested on a real
  install before either is promised to players.

## Phased plan

1. **v0.1 manual:** finalise the scaffold, build `package.py` and
   `index.json`, ship per-entry/per-core/whole-collection zips on
   GitHub Releases with install docs. Resolve MRA provenance for the
   first entry before publishing; Syl's hardware retest is the gate,
   as with his cores.
2. **Pocket Extras listing:** prepare the `pocket_extras.json` block
   (one `additional_assets` entry per core) in this repository; pull
   request to pupdate only on Syl's go.
3. **Plugin:** `syltendo/openfpga-enhanced-plugin`, with an MRA
   assembler validated byte-identical against mra-tools-c per entry,
   install/uninstall/repair, auto-run after cores, and a catalogue
   pull request only on Syl's go.
4. **Pocket Arcade:** admin-only Enhanced variant prototype on one
   fiche from `index.json`, then public on Syl's word.

Each phase is independently useful and none blocks the others.

## Sources

- pupdate documentation and repository, including Pocket Extras,
  plugins, asset archives, and local inventory:
  https://mattpannella.github.io/pupdate/ and
  https://github.com/mattpannella/pupdate
- pocket-plugin specification and catalogue:
  https://github.com/openfpga-library/pocket-plugin and
  https://github.com/openfpga-library/pocket-plugin-inventory
- Pocket Sync: https://github.com/neil-morrison44/pocket-sync
- openFPGA Library: https://github.com/openfpga-library/analogue-pocket
- Analogue developer documentation on packaging a core and on the SD
  folder structure: https://www.analogue.co/developer/docs/openfpga/
