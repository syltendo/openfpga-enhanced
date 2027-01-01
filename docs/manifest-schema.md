# Entry manifest

Every entry has a `manifest.json` next to its README. It is the single
source of truth for what the entry is, what it needs, what it installs,
and what was actually tested. The machine-readable schema is
[`schemas/manifest.schema.json`](../schemas/manifest.schema.json);
`tools/validate.py` checks the rules that matter day to day.

## Fields

| Field | Meaning |
| --- | --- |
| `schema_version` | Manifest format version. Currently `1`. |
| `id` | Stable slug: `<author.core>/<game-slug>`, matching the folder. |
| `title` | Collection-facing name, e.g. "Gradius Enhanced". |
| `display_name` | Name shown on the Pocket, e.g. "Vulcan Venture Enhanced". May differ from `title` when one version ships first. |
| `type` | `enhanced-mra`, `qol-json`, or `hybrid`. |
| `status` | `planned` (design only, no install files yet), `draft`, `hardware-retest`, `stable`, or `archived`. |
| `publication` | `{state, sent_upstream, notes}` — `state` is `unpublished` or `published`; `sent_upstream` records whether the package has been sent to the core author. Release tooling refuses to ship an `unpublished` entry unless explicitly overridden. |
| `game` | `{title, variant, region, year, publisher}` — the exact game version the entry is built on. One entry, one base version, unless the README says otherwise. |
| `core` | `{author, shortname, platform_id, tested_versions}` — e.g. author `jotego`, shortname `jttwin16`, platform_id `jttwin16`. `tested_versions` lists only versions actually run; empty means "not recorded", never "all versions". |
| `requires.rom_sets` | `[{setname, zip, note}]` — sets the user must supply. Names and CRCs only, never the sets themselves. |
| `features` | Short player-facing list of what the entry adds. |
| `controls` | Button mapping in SNES positions (B bottom, A right, Y left, X top) plus Start/Select. |
| `defaults` | Setting defaults as the player sees them. |
| `known_issues` | Compromises and limits, stated plainly. Empty list means none known, not "none exist". |
| `build` | For Enhanced entries: `{method, mra, output_rom, rom_included}`. `rom_included` must be `false`. |
| `install_files` | `[{source, destination, kind}]` — `source` is under the entry's `files/`, `destination` is the SD-card path. They are normally identical. `kind` is `instance`, `mra`, `interact-preset`, or `input-preset`. Empty only for a `planned` entry; every other status must list at least one file. |
| `testing` | `{simulation, hardware, pending}` — separate lists, so a simulation result is never read as a hardware result. |
| `credits` | `[{name, role}]` — core author first. |
| `provenance` | Where each shipped file came from and its license line; must be confirmed before publishing (see licensing doc). |
| `license` | `{original_files, note}` — normally `MIT` for my JSON/docs, with the patch-data note pointing at NOTICE.md. |

## Rules the validator enforces

- No ROM-like files anywhere in the repo (`.rom`, `.zip`, `.bin`, `.sav`,
  and friends), and nothing under a `common/`, `Cores/`, `Platforms/`, or
  `Settings/` path in `files/`.
- Every `install_files` entry exists, its destination matches its place
  under `files/`, and no two entries install different bytes to the same
  destination.
- JSON parses; Interact presets are minified and below the size that has
  broken PocketOS before; MRA files are well-formed XML with hex patch
  offsets.
- `rom_included` is `false`, and an entry marked `unpublished` is flagged
  in release checks.
