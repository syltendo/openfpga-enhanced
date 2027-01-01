# Contributing

Thanks for your interest. This is a small, curated collection, so the bar
is: a change must make a game nicer to play on the Pocket without changing
what the game is, and it must be tested the way
[docs/testing-standards.md](docs/testing-standards.md) describes.

## Hard rules

- **Never attach or commit a ROM, a ROM set, or a built `.rom` file** —
  not in a pull request, not in an issue, not as a "test file". MRAs
  reference parts by filename and CRC only.
- No core code, bitstreams, `Platforms/` files, platform images, or saved
  `Settings/` in a contribution.
- MRAs go beside their instance JSON, never in `common/`.
- Interact/preset JSON must be minified (one line). Pretty-print it in
  your editor if you like, but commit it minified.
- Credit the core author and record MRA provenance in the manifest. If you
  derived an MRA from an upstream one, say so; its license may apply.
- Claim only what you tested, and say how: simulation, Pocket handheld,
  or docked, and with which core version.

## Adding or changing an entry

1. Copy `templates/game-entry/` to `games/<author.core>/<game-slug>/`.
2. Fill in `manifest.json` (schema: `schemas/manifest.schema.json`,
   guide: [docs/manifest-schema.md](docs/manifest-schema.md)) and the
   entry README. Every shipped file must be listed in `install_files`,
   and every listed file must exist under `files/` at its SD-card path.
3. Put shipped files under `files/` mirroring the SD root
   (`files/Assets/...`, `files/Presets/...`) and nothing else there.
4. Run `python3 tools/validate.py` and fix everything it reports.
5. Test on hardware following the checklist in
   [docs/testing-standards.md](docs/testing-standards.md), and record the
   result in the manifest's `testing` section — including what you did
   **not** test.
6. Open a pull request using the template. One game per pull request.

## Naming settings

Names are player-facing design, so they follow the same rules in every
entry: difficulty is Easy / Normal (default) / Hard / Very Hard; it is
Region, never Territory; a no-death option is Hitbox Invincible where a
Hitbox setting exists, otherwise Invincibility; turbo options are grouped
as Weapon Assist where that fits; menu order is Coinage, Difficulty,
Start Stage, Start Loop, then the comfort options. If a name needs a
paragraph to explain, rename the setting.

## Bug reports

Use the bug report template. The most useful reports name the entry, the
core version, handheld or docked, the exact menu settings, and the exact
screen where it went wrong. A photo of the screen helps more than a
description of it.
