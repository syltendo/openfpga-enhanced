# Ghosts'n Goblins Enhanced — design

Status: **planned / prototype design only.** No MRA, instance JSON, or
preset exists in this entry, nothing is installable, and nothing has
been sent to Jotego. This document records the 2027-01-01 feasibility
research so the work can start the moment Syl's ROM sets are available.

## Verdict

Feasible as a patch-only Enhanced variant on the stock `jotego.jtgng`
core, in the same shape as Vulcan Venture Enhanced: Free Play only, the
16 existing DIP bits redefined, and the program patch sanitizes every
stock DIP read so the original code never sees the redefined word. All
requested QoL items fit the 16 bits exactly. The 6809 stub payload is
written and validated on synthetic bytes (120 bytes, 458,752 checks).
What is missing is purely the per-set hook sites, free space, and
ROM-test handling, which need Syl's ROMs to disassemble.

## Curated versions

One Enhanced variant per set; the programs differ, so hooks are per-set
work. Graphics/audio chips are shared with the parent `gng` set
(Makaimura sprites differ in two chips), so a clone zip alone is not
enough — parent plus clone, merged or split.

| Set | Title | Main CPU chips (MAME region offset, CRC32) |
| --- | --- | --- |
| `gng` | Ghosts'n Goblins (World set 1) | gg4.bin 16K @0x4000 `66606beb`, gg3.bin 32K @0x8000 `9e01c65e`, gg5.bin 32K @0x10000 `d6397b2b` |
| `gngt` | Ghosts'n Goblins (US) | mmt04d.10n 16K @0x4000 `652406f6`, mmt03d.8n 32K @0x8000 `fb040b42`, mmt05d.13n 32K @0x10000 `8f7cff61` |
| `makaimurg` | Makaimura (Japan revision G) | mj04g.bin 16K @0x4000 `757c94d3`, mj03g.bin 32K @0x8000 `61b043bb`, mj05g.bin 32K @0x10000 `f2fdccf5` |

CPU is a 6809. From the local `jtgng` source: DIP bytes are read at
$3003 (DSW1) and $3004 (DSW2); coin/start $3000, joysticks $3001/$3002,
bank latch $3E00, flip/coin-counter $3D00. The MRA/Pocket `.rom`
maincpu order is `sequence=[1,0,2]`, 0x14000 bytes (fixed 32K at CPU
$8000-$FFFF, then the 16K chip split across bank 4 and the fixed
$6000-$7FFF page, then the banked 32K); assembled `.rom` is 0x58000
bytes and MRA patch offsets are `.rom` offsets. `dipsw` is a 24-bit
jtframe word but the game only receives bits 15:0, so there are **no
spare status bits** beyond the 16 DIP bits. The core's "Block yellow
flashes" OSD option is a separate status word and must not be
duplicated in the Enhanced preset.

## Stock DIPs, and the invincibility correction

DSW1: Coinage (4 bits, Free Play = 0), Coinage affects, Demo Sounds,
Service Mode, Flip Screen. DSW2: Lives 3/4/5/7, Cabinet, Bonus Life,
Difficulty, and bit 7.

Bit 7 of DSW2 is **not** a working invincibility switch on the curated
sets. Only the earliest Japanese revision (`makaimur`, probably Rev A)
implements the debug invincibility; it does nothing on Rev C/G or the
Western sets, and MAME 0.288 fixed the driver to stop showing the
setting where it is not implemented. The current Pocket "Cheat" toggle
for Makaimura Rev G therefore promises a switch the Rev G program
ignores — worth correcting in Pocket Arcade regardless of this
prototype. For Enhanced, that bit is simply one of the 16 redefined
bits, and the sanitized stock word holds it at Off.

## RAM targets

Cheat data for World set 1 and US agree on the variables; no Rev G
entry was retrieved, so the same addresses are assumed from the program
family and are a verification item, not a fact.

| RAM | Meaning |
| --- | --- |
| $0072 | Current level, 0-6 (stages 1-6 plus final boss area) |
| $0073 | Weapon: 0 Torch, 1 Lance, 2 Axe, 3 Shield/Cross, 4 labelled Dagger here (cheat.dat says "Sword"; confirm by sprite/behaviour) |
| $00AC | Armour: 0 = armour, 1 = no armour |
| $00AD | Invincibility timer; water still kills |
| $0060 | Lives |
| $00AA/$00AB | Timer |

The loop counter variable is not in the cheat list at all. Start Loop
needs it identified, by watching RAM across the loop transition or
finding the difficulty-scaling read.

ROM-side landmarks move by about 0x10 between World and US, so per-set
work is unavoidable. Jotego's own mame2mra config already patches `gng`
at `.rom 0xA07A` (CPU $607A) with three NOPs to skip the RAM/ROM test —
only for `gng`, which suggests the other sets pass the test in-core
today and that a patched Rev G/US program may fail a ROM checksum until
the equivalent test skip is found per set. That checksum question is
open.

## DIP bit allocation (all 16 bits, no grey Default)

Free Play only frees Coinage and Coinage-affects (5 bits); dropping
Flip Screen, Cabinet, Demo Sounds, and Bonus Life as settings (fixed at
stock defaults by the sanitizer) frees the rest. Menu order follows the
collection order; Start Stage/Loop are non-persistent in the Pocket
preset (`persist:false`) and persistent in the MRA form, the same
compromise as Vulcan Venture Enhanced.

| Bits | Setting | Options (raw order) | Default |
| --- | --- | --- | --- |
| 0-2 | Start Stage | 1, 2, 3, 4, 5, 6, Final Boss, 1 | 1 |
| 3-4 | Start Loop | 1, 2, 3, 4 | 1 |
| 5-7 | Weapon | Stock, Lance, Dagger, Torch, Axe, Shield (Cross on Makaimura), Stock, Stock | Stock |
| 8-9 | Armor | Stock, Always, No Armor, Stock | Stock |
| 10 | Invincibility | Off, On | Off |
| 11-12 | Lives | 3, 4, 5, 7 | 3 |
| 13-14 | Difficulty | Easy, Normal, Hard, Very Hard | Normal |
| 15 | Service Mode | Off, On | Off |

Menu order: Difficulty, Start Stage, Start Loop, Weapon, Armor,
Invincibility, Lives, Service Mode. Default raw word $2000; assumed MRA
`default="00,20"` (byte order to verify against a stock `jtgng` MRA).
Duplicate codes follow the Vulcan Hitbox precedent.

Semantics:

- **Weapon** is applied on spawn (new game, continue, respawn);
  pickups during a life still work, so Shield/Cross can still be picked
  up for the final boss. Stock means untouched behaviour.
- **Armor Always** re-arms Arthur (a hit still knocks him back; pits
  and water still kill), deliberately weaker than Invincibility.
  **No Armor** is the challenge option. Whether Always/No Armor are
  enforced per-frame, on spawn only, or by hooking the armour-loss
  routine is an open choice: per-frame forcing $00AC may fight the
  naked/armoured sprite state machine.
- **Invincibility** keeps $00AD topped up; water and pits still kill,
  matching the cheat. It must not apply in attract/demo.
- **Start Stage = Final Boss** with Weapon = Stock/Lance hits the stock
  Shield/Cross gate (without it Arthur is sent back). Recommendation:
  auto-give Shield/Cross in that one combination and disclose it, or
  keep the stock gate. Open choice.
- **Free Play / continue**: the sanitized Coinage is Free Play. Stock
  continue is "insert coin, hold Fire, press Start" on all three sets;
  whether it works in Free Play with Fire+Start alone, and whether
  Rev G continues at the stage reached like the US set, must be tested
  on the real program. Enhanced intent: continue always allowed at the
  stage reached, no setting, no code. If Rev G lacks it, the patch
  hooks game-over to preserve $0072 — design only until disassembly.
- **2P alternating**: Start Stage/Loop apply to both players;
  Weapon/Armor apply on each spawn. Per-player state storage beyond
  $0072/$0073/$00AC is unverified.
- **Attract/demo stays stock**: stage, weapon, armor, and
  invincibility apply only at player game start and respawn, never in
  demo init. Original flow is kept (title, then start), no bypass.

## Patch architecture

1. **Sanitize every stock DIP read.** The stub returns stock DSW1/DSW2
   bytes translated from the Enhanced word (Free Play, Coin A, Demo On,
   Flip Off, Upright, Bonus default, Lives/Difficulty translated,
   Service from bit 15, unused bit Off). At the default word it returns
   $D0/$FB: stock defaults with Free Play. Hook strategy depends on the
   program: one hook if DIP reads are centralized into a RAM shadow, a
   trampoline per read site if scattered.
2. **Apply QoL at game-start/respawn hooks**: write $0072 (stage), the
   loop variable (TBD), $0073 (weapon, unless Stock), $00AC (armor,
   unless Stock); per-frame or hit-hook maintenance for Invincibility
   ($00AD) and possibly Armor Always/No Armor.
3. **Skip or adjust the RAM/ROM test** per set (known only for `gng`:
   NOP×3 at CPU $607A). Disclose that the Service Mode ROM test then
   reports nothing.
4. **Stub space**: the payload is 120 bytes and must live in a fixed
   page ($6000-$7FFF or $8000-$FFFF) so it is always reachable; banked
   space would need bank-switch care at every hook. No free run is
   known until the ROM is scanned. If no fixed run of about 160 bytes
   (stub plus trampolines) exists, fall back to overwriting dead code
   such as the RAM/ROM test body itself — a per-set decision.
5. **MRA form**: stock mame2mra MRA as base, switches replaced,
   `md5="None"`, `<patch>` rows at `.rom` offsets. The prototype
   transform refuses an empty patch manifest, so an unpatched
   "Enhanced" MRA — which would feed the redefined DIP word to stock
   code — cannot be emitted.
6. **Pocket form**: instance JSON plus minified Interact preset per set
   (prototype presets generated at 2,454-2,455 bytes, masks covering
   bits 0-15 exactly, defaults composing to $2000). Whether the preset
   merges with or replaces the core interact (Block yellow flashes) is
   the same open question as Vulcan and needs one hardware/menu check.
   Those prototype presets are **not** in this entry: shipping a preset
   without the patched program would be a fake install file.

## Prototype validation done

The 6809 stub (sanitize plus decode routines, no scratch RAM) was
assembled by a tiny assembler and its real bytes executed in an
emulator against a Python model for all 65,536 DIP words: **458,752
checks, 0 failures**, on synthetic bytes only. The first run caught an
assembler operand bug — real-bytes validation doing its job. Prototype
tooling (analyser that runs read-only on Syl's zips or card `.rom`
files, preset generator, MRA transform with empty-manifest refusal)
exists outside this repository and is not shipped here.

## Exact blockers

1. **No ROMs locally — Syl's ROM sets are needed for the hooks.** Hook
   sites (DIP reads, game-start/respawn init, armour-loss,
   game-over/continue), free stub space, and the ROM-test skip for
   Rev G/US cannot be determined without disassembling Syl's sets.
   Needed: `gng.zip` plus `makaimurg.zip` and `gngt.zip` (parent plus
   clones), or the assembled `jtgng` `.rom` files from the SD card
   (`Assets/jtgng/common/`). Nothing was fetched.
2. **Loop counter RAM variable unknown** — Start Loop 2 is the
   meaningful case (true ending); loops 3-4 are in the allocation but
   unverified (difficulty scaling may cap, or the variable may be a
   flag, not a count).
3. **Rev G RAM map assumed**, not verified (cheat addresses retrieved
   for World/US only); weapon value 4 labelled Dagger versus cheat.dat
   "Sword" to confirm.
4. **Continue behaviour in Free Play and on Rev G untested** — decides
   whether continue is free or needs a game-over hook.
5. **ROM checksum/test**: only the `gng` test-skip offset is known;
   Rev G/US equivalents and whether the test checksums program ROM are
   open.
6. **MRA switches byte order** (`default="00,20"`) and Pocket preset
   merge behaviour versus the core interact need one check against a
   stock `jtgng` MRA/preset and on hardware. No install was done.
7. **Syl's choices**: Armor Always/No Armor enforcement point; Final
   Boss auto-Shield/Cross versus stock gate; Weapon on respawn versus
   new-game only.

Next step when Syl provides the zips or card `.rom` files: analyse the
sets read-only, disassemble the candidate sites, place the stub, build
the patch manifest per set, then sim-validate attract, Service Mode,
coin-free start, gameplay, and sound before any hardware test.

## Sources

- Local `pocket-arcade-db/raw/mame.xml` (set definitions, chip CRCs).
- Local `jtgng` source (`jtgng_main.v`, `cfg/mame2mra.toml`,
  `cfg/macros.def`): DIP addresses, `.rom` layout, test-skip patch.
- https://www.mamedev.org/releases/whatsnew_0288.txt (invincibility
  DIP correction)
- https://www.games-db.com/Game/200301457/ghostsn-goblins-world-set.html
  and https://www.games-db.com/Game/200301459/ghostsn-goblins-us.html
  (cheat RAM map)
- https://arcadeRTFM.com/m/gng
