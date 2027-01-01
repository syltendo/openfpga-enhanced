# Changelog

All notable changes to the collection are listed here, newest first.
Per-entry changes also go in the entry's own README.

## Unreleased

- Folder convention settled: Enhanced instance JSONs, MRAs, and presets
  live in `_enhanced/` (presets mirror the instance path), not
  `_alternatives/` (regional/revision variants; some updaters skip it)
  and not `_extras/`. Gradius, Xexex, and Parodius Da! prototype files,
  manifests, docs, and templates moved; `tools/validate.py` now
  enforces `_enhanced/` for every install file.

- Local scaffold created. Not published, no remote repository.
- First entry added locally: Gradius Enhanced (Vulcan Venture Enhanced)
  for Jotego `jttwin16`. Unpublished, hardware retest pending.
- Planned entry added: Xexex Enhanced for bazset `Xexex` — design
  documents only (manifest, README, DESIGN.md), no install files.
  Japanese version proposed first; Start Stage/Loop, parallel Turbo
  Shot on its own button, Free Play, difficulty, lives, invincibility,
  and weapon/power comfort designed in DESIGN.md. The stock core's
  apparent black screen was a long load, resolved by waiting; test
  instructions say wait at least 60 seconds. Validator and schema now
  support `planned` entries with empty `install_files`.
- Planned/prototype entries added: Ghosts'n Goblins Enhanced for
  Jotego `jtgng` (World set 1, US, and Makaimura Japan revision G
  curated; Free Play, Difficulty, Start Stage/Loop, Weapon, Armor,
  Invincibility, Lives, Service Mode designed) and Ghouls'n Ghosts
  Enhanced for Jotego `jtcps1` (World recommended as the base,
  Japan/Resale/USA stock; the USA debug features are absent from
  World/Japan, so the comfort settings need new patch code). Both are
  design documents only (manifest, README, DESIGN.md), with no install
  files and no MRAs; both are blocked on Syl's own ROM sets to find the
  patch hook sites. Nothing built, installed, or published yet.
- Distribution research summarised in `docs/distribution.md`: chosen
  repository name `syltendo/openfpga-enhanced` (not created), GitHub
  SD-root release zips first, then pupdate Pocket Extras, a separate
  pocket-plugin repository, and Pocket Arcade; openFPGA Library,
  custom asset archives, and local-inventory replacement explicitly
  rejected, with reasons.
