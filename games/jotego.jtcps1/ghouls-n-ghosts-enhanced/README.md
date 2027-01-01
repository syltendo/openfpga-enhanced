# Ghouls'n Ghosts Enhanced

> **Status: planned, unpublished, nothing to install yet.** This folder
> is the design for an Enhanced version of Ghouls'n Ghosts for Jotego's
> `jtcps1` core. No MRA, instance JSON, or preset exists yet, nothing has
> been built or installed, and nothing has been sent to Jotego. The full
> research, the patch design, and the exact blockers are in
> [DESIGN.md](DESIGN.md).

The headline finding shapes the whole entry: the famous debug mode —
starting level, starting weapon and armor, invulnerability — exists
only in the USA program. In the World and Japan programs those features
are **absent, not hidden behind a DIP switch**, so there is no bit to
flip and an Enhanced version needs new patch code, exactly like Vulcan
Venture Enhanced. The USA debug set is the feature template; the patch
is what brings it to the version worth playing.

**No ROM is included, and none ever will be.** When this entry is built
it will need Jotego's `jtcps1` core installed and your own MAME set.
The MRA will only describe how to assemble and patch your own set.

## Which version

The four versions are genuinely different games, and the collection
keeps them curated rather than pretending otherwise:

- **Ghouls'n Ghosts (World)** — `ghouls.zip`. **This is the
  recommended Enhanced base**: English, the standard checkpoints and
  chest system, and middle difficulty.
- **Daimakaimura (Japan)** — `daimakai.zip`. The hardest version, with
  the most aggressive enemies. It stays stock for now; a Japan
  Enhanced would be a second port of the same patch once World works.
- **Daimakaimura (Japan Resale Ver.)** — `daimakair.zip`. Stock. It
  already has a native Starting Level DIP, but no weapon, armor, or
  invincibility settings.
- **Ghouls'n Ghosts (USA)** — `ghoulsu.zip`. Stock. By far the easiest
  version, with many more checkpoints, and the one that already
  contains the debug mode behind an activation ritual no Pocket menu
  can express cleanly. Its balance is already the easy mode, so it is
  the least valuable Enhanced base.

Whether the Enhanced variant sits beside stock World as its own named
version, like Vulcan Venture Enhanced does, is still my call to make.

## Controls (planned)

Buttons are in SNES positions: **B** (bottom) Attack, **A** (right)
Jump, **Start** start/continue with the stock flow. That layout still
has to be confirmed against the stock `jtcps1` input preset before
anything is built, and pause behaviour is not designed yet, so this
entry makes no Pause claim.

## Settings (planned)

In my usual menu order — Difficulty, Start Stage, Start Loop, then the
comfort settings. There is no Coinage setting: the Enhanced variant is
Free Play only, and the title and attract flow stay exactly as stock,
with no bypassing the game's own screens.

- **Difficulty** — the game's own eight levels as designed, with the
  manual default (level 2) as the default. Collapsing that to Easy /
  Normal (default) / Hard / Very Hard is possible in the patch and is
  an open decision, because eight levels is what the program actually
  has.
- **Start Stage** — 1 to 6. **Start Loop** — 1 to 2. Both apply to a
  new game only: continuing does not send you back to the start stage,
  which matches how the USA debug mode behaves. Checkpoint halves
  (1-2, 2-2, …) are not in the menu; spare bits could widen the list
  later.
- **Weapon** — Lance (default) / Dagger / Torch / Axe / Sword /
  Shield / Psycho Cannon, applied on a new game and on continue.
  Starting loop 1 with the Psycho Cannon is possible in the USA debug
  mode; keeping that here is an open choice.
- **Armor** — Silver (default) / Gold / None, applied on each new
  life. None is the debug-flavoured challenge option, and keeping it
  is an open choice too.
- **Invincibility** — Off (default) / On, designed to be live like the
  USA debug switch, so toggling it in the Pocket menu applies at once.
  Falls, the timer, and scripted deaths should still kill; that has to
  be verified against the USA behaviour, not invented.
- **Lives, Bonus Life, Allow Continue, Demo Sounds, Flip Screen,
  Freeze, and Service Mode** stay as the game's native settings.

Defaults: Free Play, native difficulty level 2, Stage 1, Loop 1, Lance,
Silver armor, Invincibility Off, 3 lives, stock Bonus Life, Service
Mode Off. At those defaults the game plays stock, just in Free Play.

A few lists show a choice twice (Start Stage repeats "6", Weapon
repeats "Lance", Armor repeats "Silver") because the menu follows the
DIP encoding, and the native Difficulty, Bonus Life, and Lives lists
are in the program's own scrambled order rather than sorted.

## Install

There is nothing to install from this entry yet. The blocker is exact:
no hook addresses are known, because finding them means disassembling
my own World set — the DIP latch sites, the coin and credit path,
new-game and continue init, the damage routine, the stage and loop
counters, the test-mode ROM check, and verified padding for the patch
stub. Nothing was fetched to fill that gap.

When the entry is built, its README will list the exact files and SD
paths here, following the collection rules: MRAs beside their instance
JSON, never in `common/`, minified presets, no ROMs.

## Known compromises and open questions

- **The debug code cannot be unlocked in World or Japan.** It is not
  there. Every comfort setting in this entry is new patch code, which
  is why the entry is planned rather than a quick DIP preset.
- **Service Mode ROM check may report NG** on the patched program,
  unless the expected-checksum table is found and updated or the check
  itself is patched. If it stays NG, the release notes will say so;
  Service Mode would still work for inputs and sound.
- **Freeze on the World version is unverified.** The switch is native
  in Japan and USA; whether the World program acts on it decides
  whether Freeze stays in this menu.
- **Two-player alternating needs a check** with the Cabinet bits
  repurposed for Start Loop and Invincibility, because cabinet type
  may gate player 2 start. Attract mode cycling and live-versus-reset
  DIP behaviour need the same pass.
- Slow Motion from the USA debug set is not in the menu. A spare bit
  could carry it if I want it; for now it stays out.

## Validation

Nothing of this entry exists to validate on hardware yet. What is
established: the 68000 DIP-decoder stub design (118 bytes) was executed
as real bytes in a subset emulator over all 65,536 DIP combinations,
and the defaults decode to stock behaviour. That was synthetic work
with no ROM set involved, and the stub must be re-assembled with a real
68000 assembler and diffed before it goes near an MRA. When the entry
is built it will follow the collection testing standards: execute the
real patched bytes in simulation first, then a hardware pass covering
attract, Service Mode, coin-free start, gameplay, sound, every setting
in live play, docked player 2, and relaunch persistence.

## Credits

Core: Jotego (`jtcps1`) — this design needs no change to his core.
Planned Enhanced design and this text: Syl (syltendo). Ghouls'n Ghosts
and Daimakaimura are Capcom's; this is a fan project, not affiliated
with Capcom, Jotego, or Analogue. See the collection
[NOTICE.md](../../../NOTICE.md) for licensing.
