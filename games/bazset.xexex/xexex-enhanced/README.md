# Xexex Enhanced

> **Status: planned, unpublished, nothing to install yet.** This folder is
> the design for an Enhanced version of Xexex for bazset's `Xexex` core
> (1.0.0). No MRA, instance JSON, or preset exists yet, and nothing has
> been sent to bazset or to jlrh, whose `konami-fpga` arcade core the
> Pocket port is based on. The full research and the open decisions are
> in [DESIGN.md](DESIGN.md).

> **Loading takes a long time — wait before you judge it.** The stock
> core can sit on a black screen while it loads. On my Pocket every
> variant first looked like a black-screen failure with no error
> message; it was fine, I just had not waited long enough. Launch the
> game and **wait at least 60 seconds** before deciding it failed. The
> same patience applies to every test step below: a short wait is not a
> test result. (bazset's own page says the same thing in fewer words:
> "Loading takes a while.")

## Which version

The core ships four versions of the one game: Europe (EAA), Asia (AAA),
Orius (USA, UAA), and Japan (JAA). They do not play the same. The
Japanese original has lives and checkpoints, six laser weapons, and
alternating two-player turns. The overseas versions replace lives with
an energy meter, cut the weapons down to one spread shot plus homing
missiles, and add simultaneous two-player co-op.

My plan is to build the Enhanced version on the **Japanese version
first**, because it is the richer game and the one with a lives system
to expose as a setting, and to port the same recipe to an overseas
version afterwards. That choice is still mine to confirm, and DESIGN.md
lays out the trade-off.

**No ROM is included, and none ever will be.** When this entry is built
it will need bazset's core installed and your own MAME sets
(`xexexj.zip` plus the parent `xexex.zip` for the Japanese version).
Each version also needs its 128-byte factory-settings file (`.nv`)
beside the built `.rom` in `Assets/xexex/common/`; the entry will ship
recipes for both files, never the files themselves.

## Controls (planned)

Buttons are in SNES positions. The stock core maps Shot to A (right)
and Flint to B (bottom); the Enhanced layout swaps them to match my
other entries and adds Turbo Shot as its own button:

- **B** (bottom) — **Shot**, exactly as stock: tap to fire, hold to
  charge the Flint, release for the tentacle attack.
- **A** (right) — **Flint**: deploy or recall it, or launch it while
  charged.
- **X** (top) — **Turbo Shot**: hold for rapid fire. This is a
  *parallel* button, not a replacement for Shot. Normal Shot stays on
  B with its charge behaviour untouched, so you choose per moment:
  turbo for plain firing, B when you want to charge. Holding Turbo
  Shot never charges the Flint and releasing it never triggers the
  tentacle attack.
- **Y** (left) — unused.
- **Select** — Coin, as stock. With Free Play on (the planned default)
  you will not need it.
- **Start** — start, join, and continue. Deliberately **not** Pause:
  the second player joining and the continue prompt both need Start,
  so pausing lives with the Pocket menu (see Known compromises).

One honest warning: the stock core only routes Shot, Flint, Coin, and
Start to the game, so a separate Turbo Shot button cannot be done by
patching the game program alone. It needs the core to pass one more
button through. DESIGN.md explains the options; until one of them
happens, this control layout is a design, not a promise.

## Settings (planned)

In my usual menu order — Coinage, Difficulty, Start Stage, Start Loop,
then the comfort settings:

- **Coinage** — Free Play by default. This is the game's own EEPROM
  Coin Option, so it needs no patch, just the right settings file.
- **Difficulty** — Easy / Normal (default) / Hard / Very Hard, mapped
  onto the game's own eight EEPROM difficulty levels. Normal is the
  factory level (4 of 8, "Medium").
- **Start Stage** — 1 to 7. **Start Loop** — 1 to 2 (the game ends
  after the second loop). Neither setting persists: every fresh launch
  starts at Stage 1, Loop 1 unless you change it, and the title and
  attract flow stay exactly as stock — no bypassing the game's own
  screens.
- **Lives** — for the Japanese version, whose lives the overseas
  versions do not have. The exact choices wait on checking what the
  program supports; the default stays stock.
- **Invincibility** — Off (default) / On. It is named for what it
  does; there is no small-hitbox option planned, so this is not
  "Hitbox Invincible".
- **Weapon / power comfort** — starting Flint tentacles (stock is one,
  maximum three) and possibly a starting weapon choice among the six
  Japanese lasers. The exact menu shape is an open decision in
  DESIGN.md; the default is stock either way.

Defaults: Free Play, Normal difficulty, Stage 1, Loop 1, Invincibility
Off, stock lives, stock weapon and Flint.

## Install

There is nothing to install from this entry yet. For the stock core,
follow bazset's instructions: copy the core package to the card, build
each version's `.rom` and `.nv` from your own MAME set with the ROM
Builder or the MRA recipes, put both files in `Assets/xexex/common/`,
then launch a version from the openFPGA menu — **and wait for the long
load** (at least 60 seconds) before touching anything. To change
version, quit the core completely and reopen it; switching version
from inside the running core has hung on the loading squares.

When the Enhanced entry is built, its README will list the exact files
and SD paths here, following the collection rules: MRAs beside their
instance JSON, never in `common/`, minified presets, no ROMs.

## Known compromises

- **Long load.** Stated at the top because it already fooled me once:
  black screen, no error, just wait longer.
- **No settings menu in the stock core.** Settings are fixed at
  factory defaults and are not saved; high scores are not saved
  either. The planned menu therefore needs core support, or the
  settings get baked into per-variant builds as a prototype. Either
  way, changing a setting mid-game may restart the game, like a DIP
  change does in my other Enhanced entries — the README will say
  exactly which settings are live once that is known.
- **Pause is limited.** Start cannot be Pause (join/continue), and no
  spare button reaches the game in the stock core. Whether the Pocket
  menu pauses this core cleanly — frozen or black image, sound cut,
  clean resume — is still untested. A patch-only pause would freeze
  the program while the music keeps playing, which is the known limit
  of that approach.
- **Dock and player 2 are unverified upstream**, and not every
  version has been checked in every stage. Those are test items for
  this entry, not assumptions.
- **Turbo Shot rate is not chosen yet.** It must not outrun what the
  game itself allows (the Flint-detached rapid fire and the shot
  limit set the ceiling), and it must never interfere with charging:
  while B is held to charge, Turbo Shot is suppressed in the plan.

## Validation

Nothing of this entry exists to validate yet. What is established: the
stock bazset Xexex 1.0.0 core runs on my Pocket once you wait out the
load, and my card files (bitstream, four instances, four
11,927,552-byte ROMs, four 128-byte `.nv` files) matched the author
package byte for byte by SHA-256. When the entry is built it will
follow the collection testing standards: execute the real patched
bytes before hardware, then a hardware pass covering launch (with the
long wait), defaults, every setting in live play, the
Shot/Turbo/Flint button combinations, docked player 2, and relaunch
persistence.

## Credits

Pocket core: bazset (`bazset.Xexex`). Arcade core it is based on:
jlrh's `konami-fpga` (GPL-3.0). Planned Enhanced design and this text:
Syl (syltendo). Xexex and Orius are Konami's; this is a fan project,
not affiliated with Konami, bazset, jlrh, or Analogue. See the
collection [NOTICE.md](../../../NOTICE.md) for licensing.
