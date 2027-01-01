# openFPGA Enhanced Games

> **Status: public scaffold, no release yet.** Nothing here has been
> released yet. I will remove this banner when I publish the first
> release.

I make small quality-of-life versions of arcade games I love playing on my
Analogue Pocket: clearer settings menus, a few comfort options, and
sometimes an Enhanced MRA that patches the game program itself. This is my
curated collection of those files, one entry per game, grouped by the core
each entry runs on.

This collection contains **no ROMs, no cores, and no bitstreams**. You need
the original core installed and your own legally obtained ROM set. An
Enhanced MRA only describes how to assemble and patch your own set.

## What's in the collection

| Game | Entry | Core | Type | Status |
| --- | --- | --- | --- | --- |
| Gradius II | [Gradius Enhanced](games/jotego.jttwin16/gradius-enhanced/) — on the Pocket, **Vulcan Venture Enhanced** (one version) | Jotego `jttwin16` | Enhanced MRA + QoL JSON | Unpublished, hardware retest pending |
| Ghosts'n Goblins | [Ghosts'n Goblins Enhanced](games/jotego.jtgng/ghosts-n-goblins-enhanced/) — design only; World set 1, US, and Makaimura (Japan revision G) curated, one variant per version | Jotego `jtgng` | Planned Enhanced MRA (patch-only, no core change) | **Planned/prototype**: nothing built or installable yet; blocked on my own ROM sets to find the patch hook sites |
| Ghouls'n Ghosts | [Ghouls'n Ghosts Enhanced](games/jotego.jtcps1/ghouls-n-ghosts-enhanced/) — design only; **World version is the recommended base**, Japan/Resale/USA stay stock | Jotego `jtcps1` | Planned Enhanced MRA (patch-only, no core change) | **Planned/prototype**: nothing built or installable yet; the USA debug features are absent from World/Japan, so this needs new patch code and my World set for the hooks |
| Xexex | [Xexex Enhanced](games/bazset.xexex/xexex-enhanced/) — Japanese version, baked variants (Free Play, difficulty, 5 Ships, Start Stage 2–7, Loop 2) in `_enhanced/` | bazset `Xexex` | Enhanced MRA + EEPROM settings recipes | **Draft prototype**, unpublished, hardware test pending; stock core loads slowly — wait at least 60 seconds |
| Parodius Da! | [Parodius Da! Enhanced](games/jotego.jtparoda/parodius-da-enhanced/) — World version, Free Play, Rank and Bell Stock settings | Jotego `jtparoda` | Enhanced MRA + QoL JSON | **Draft prototype**, unpublished; program patch hook sites still pending |

## How an entry works

Each entry is a folder under `games/<author.core>/<game>/` with:

- `manifest.json` — what the entry is, what it needs, what I tested, and
  every file it installs;
- `README.md` — controls, settings, defaults, and known compromises, in
  plain words;
- `files/` — the exact `Assets/` and `Presets/` paths that go on the SD
  card, and nothing else. Planned entries have no `files/` yet and no
  install files at all: they carry a `DESIGN.md` with the research, the
  proposed menu, and the exact blockers instead, so nothing in them can
  be mistaken for something installable.

Two kinds of entries live here:

- **QoL JSON** — an instance JSON and/or Interact/Input presets that give
  an existing game a better menu, with no change to the game program.
- **Enhanced MRA** — an MRA whose `<patch>` elements add comfort features
  to the game program itself (for example Free Play, a Konami Code switch,
  or a smaller hitbox), plus the JSON files that expose them as settings.
  The patch needs no change to the upstream core.

## Install

Short version: install the core the normal way, build the ROM from your own
set with the entry's MRA if it has one, then copy the entry's `Assets/` and
`Presets/` folders onto your SD card, merging with what is already there.
The full steps, including backups and what never to overwrite, are in
[docs/install.md](docs/install.md). Each entry's README lists its exact
files and the ROM filename it expects.

Release zips mirror the SD card root, so unzipping one at the root of the
card is the whole install. See [docs/release-layout.md](docs/release-layout.md).
How the collection will reach players at all — GitHub release zips first,
then a pupdate Pocket Extras listing, a pocket-plugin, and Pocket Arcade,
and why the openFPGA Library is not a channel for a coreless collection —
is summarised in [docs/distribution.md](docs/distribution.md).

## My rules for this collection

- No ROMs, ever. MRAs and JSON only.
- No core files, no `Platforms/` files, no platform images, and no saved
  `Settings/` — those are yours or the core author's, not mine to ship.
- MRAs sit beside their instance JSON, never in `common/`.
- Enhanced entries live in an `_enhanced/` folder inside the core's
  Assets folder (presets mirror that path), never in `_alternatives/`
  — that folder means regional/revision variants and some updaters
  skip it — and never in `_extras/`. These are curated main variants,
  and the folder says so.
- Interact and preset JSON is minified; large pretty-printed presets have
  broken PocketOS for me before.
- I only claim what I tested. Simulation results and hardware results are
  listed separately in each entry, and anything untested is said plainly.
- Names say what a setting does. Difficulty reads Easy / Normal (default) /
  Hard / Very Hard, and it is **Region**, never Territory.

## Credits and license

The cores these entries run on are the work of their authors — Jotego's
`jttwin16`, `jtgng`, `jtcps1`, and `jtparoda`, and bazset's `Xexex`. My original JSON, scripts, and docs are
MIT licensed; patches, upstream cores, and game trademarks are covered
separately in [NOTICE.md](NOTICE.md) and
[docs/licensing-and-credits.md](docs/licensing-and-credits.md). This is a
fan project and is not affiliated with Analogue, Jotego, or any game
publisher.

## Contributing

Suggestions and test reports are welcome once this is public. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) first — in particular, never attach a
ROM, a ROM set, or a built `.rom` file to an issue or a pull request.