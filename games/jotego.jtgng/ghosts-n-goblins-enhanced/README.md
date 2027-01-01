# Ghosts'n Goblins Enhanced

> **Status: planned, unpublished, nothing to install yet.** This folder is
> the design for an Enhanced version of Ghosts'n Goblins for Jotego's
> `jtgng` core. No MRA, instance JSON, or preset exists yet, nothing has
> been built or installed, and nothing has been sent to Jotego. The full
> research, the patch design, and the exact blockers are in
> [DESIGN.md](DESIGN.md).

The idea follows the same shape as Vulcan Venture Enhanced: a patch-only
Enhanced MRA on the stock core, Free Play only, with the game's 16
existing DIP bits redefined as a clear settings menu. The program patch
sanitizes every stock DIP read, so the original code never sees the
redefined word, and no change to Jotego's core is needed.

**No ROM is included, and none ever will be.** When this entry is built
it will need Jotego's `jtgng` core installed and your own MAME sets (see
below). The MRA will only describe how to assemble and patch your own
set.

## Which versions

One Enhanced variant per curated version, because the three programs
differ enough that hooks and patches are per-set work:

- **Ghosts'n Goblins (World set 1)** — `gng.zip`, the parent set.
- **Ghosts'n Goblins (US)** — `gngt.zip`, plus the parent set.
- **Makaimura (Japan revision G)** — `makaimurg.zip`, plus the parent
  set. On this version the Shield is the Cross, and the menu says so.

One correction worth knowing already: the stock invincibility DIP does
not work on any of these three versions. Only the earliest Japanese
revision implements it, so a "Cheat" toggle for Makaimura revision G
promises a switch that program ignores. In the Enhanced menu,
Invincibility is a real setting added by the patch, not that dead DIP.

## Controls (planned)

Buttons are in SNES positions: **B** (bottom) Fire, **A** (right) Jump,
**Start** start/continue with the stock flow. That layout still has to
be confirmed against the stock `jtgng` input preset before anything is
built, and pause behaviour is not designed yet, so this entry makes no
Pause claim.

## Settings (planned)

In my usual menu order — Difficulty, Start Stage, Start Loop, then the
comfort settings. There is no Coinage setting: the Enhanced variants
are Free Play only, and continuing at the stage you reached is meant to
always be allowed, with no setting and no code.

- **Difficulty** — Easy / Normal (default) / Hard / Very Hard.
- **Start Stage** — 1 to 6, or Final Boss. **Start Loop** — 1 to 4.
  Neither persists in the Pocket preset: every fresh launch starts at
  Stage 1, Loop 1 unless you change it, and the title and attract flow
  stay exactly as stock, with no bypassing the game's own screens.
- **Weapon** — Stock (default) / Lance / Dagger / Torch / Axe / Shield
  (Cross on Makaimura). It is applied when you spawn, and pickups
  during a life still work, so the Shield or Cross can still be picked
  up for the final boss. Stock is untouched behaviour.
- **Armor** — Stock (default) / Always / No Armor. Always re-arms
  Arthur after a hit, which makes it deliberately weaker than
  Invincibility; No Armor is the challenge option. Pits and water kill
  either way.
- **Invincibility** — Off (default) / On. Water and pits still kill,
  and it never applies in the attract demo.
- **Lives** — 3 (default) / 4 / 5 / 7. **Service Mode** — Off
  (default) / On.

Defaults: Free Play, Normal difficulty, Stage 1, Loop 1, Weapon Stock,
Armor Stock, Invincibility Off, 3 lives, Service Mode Off. At those
defaults the game plays stock, just in Free Play.

A few lists show a choice twice (Start Stage shows "1" twice, Weapon
and Armor repeat "Stock") because the menu follows the DIP encoding.
There is no grey Default entry: all 16 bits are covered by real
settings.

## Install

There is nothing to install from this entry yet. The blocker is exact:
no Ghosts'n Goblins ROM set was available locally for the prototype, so
the patch hook sites, the free space for the patch stub, and the
ROM-test handling for the US and Japan revision G versions cannot be
determined until my own sets (`gng.zip` plus `gngt.zip` and
`makaimurg.zip`, or the assembled `.rom` files from my SD card) can be
disassembled. Nothing was fetched to fill that gap.

When the entry is built, its README will list the exact files and SD
paths here, following the collection rules: MRAs beside their instance
JSON, never in `common/`, minified presets, no ROMs. An unpatched
"Enhanced" MRA will never be shipped, because it would feed the
redefined DIP word to the stock program.

## Known compromises and open questions

- **Start Loop beyond 2 is unverified.** Loop 2 is the meaningful case
  (the true ending); loops 3 and 4 are in the menu design, but the
  loop-counter variable in RAM is not identified yet and the scaling
  may cap.
- **Continue needs a test on the real program.** Whether stock
  continue works in Free Play with Fire+Start alone, and whether
  Makaimura revision G continues at the stage reached like the US
  version, decides whether continue is free or needs a patch hook.
- **Final Boss start plus a stock weapon** hits the game's own
  Shield/Cross gate. Auto-giving the Shield or Cross in that one
  combination, with the change disclosed, is the recommendation; keeping
  the stock gate is the alternative. That choice is still open, as are
  the Armor enforcement point and whether Weapon applies on every
  respawn or only on a new game.
- **Service Mode ROM test may report nothing**, because the patch has
  to skip or adjust the program's RAM/ROM test. Only the World set 1
  test-skip is known today; the US and revision G equivalents are part
  of the disassembly work.
- Changing a setting may restart the game, like any DIP setting. Which
  settings can be live is unknown until the hooks exist, and this
  README will say exactly which once that is known.

## Validation

Nothing of this entry exists to validate on hardware yet. What is
established: the 6809 patch stub design (120 bytes) was assembled and
its real bytes executed against a model for all 65,536 DIP words —
458,752 checks, 0 failures — on synthetic bytes only, with no ROM set
involved. When the entry is built it will follow the collection
testing standards: execute the real patched bytes in simulation first,
then a hardware pass covering attract, Service Mode, coin-free start,
gameplay, sound, every setting in live play, and relaunch persistence.

## Credits

Core: Jotego (`jtgng`) — this design needs no change to his core.
Planned Enhanced design and this text: Syl (syltendo). Ghosts'n Goblins
and Makaimura are Capcom's; this is a fan project, not affiliated with
Capcom, Jotego, or Analogue. See the collection
[NOTICE.md](../../../NOTICE.md) for licensing.
