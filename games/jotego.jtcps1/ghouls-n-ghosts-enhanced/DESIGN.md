# Ghouls'n Ghosts Enhanced — design

Status: **planned / prototype design only.** No MRA, instance JSON, or
preset exists in this entry, nothing is installable, and nothing has
been sent to Jotego. This document records the 2027-01-01 research
prototype so the work can start the moment Syl's World set is available.

## 1. Decisive answer: the debug code is absent from World/Japan

The MAME CPS1 driver header carries Stephh's notes, explicitly "based
on the games M68000 code and some tests":

- `ghouls` (World): **"NO debug features"**
- `ghoulsu` (USA): "LOTS of debug features", behind an activation
  ritual
- `daimakai` (Japan): **"NO debug features"**, different DIP switches
  than World

This is a compile-time difference, not a DIP gate: the four program
ROMs at maincpu 0x00000–0x7FFFF differ in CRC between all three
regions, while the 0x80000 block and graphics are shared. There is no
bit to flip in World/Japan; an Enhanced variant there needs new patch
code, exactly like Vulcan Venture Enhanced. Conversely, the USA set
already contains the whole feature set, locked behind a ritual no
Pocket menu can express cleanly.

One partial exception: **Daimakaimura (Japan Resale Ver.,
`daimakair`) has a native Starting Level DIP** (11 values: 1-1, 1-2,
…, 5-2, 6; the first two bits double as the Lives field, so lives cycle
3-4-5-6 with the level), plus a Freeze/Stop switch, on a 12 MHz board.
That is stage select only — no weapon, armor, or invincibility.

## 2. What the USA debug mode gives (the feature template)

Activation in `ghoulsu`: Game Mode = Game, Coin A and Coin B = 1C/1C,
reset, insert coin, flip Game Mode to Test, set debug DIPs, start 1P.
The debug fields reinterpret the coin/difficulty/bonus bits while Game
Mode = Test:

| Field | Values | Timing |
| --- | --- | --- |
| Starting Level | 1-1, 1-2, 2-1, 2-2, 3-1, 3-2, 4-1, 4-2, 5-1, 5-2, 6 | New game only, not continue |
| Invulnerability | On/Off | Live, any time |
| Slow Motion | On/Off | Live, any time |
| Starting Weapon | Spear, Knife, Torch, Sword, Axe, Shield, Super Weapon | New game / continue |
| Armor on New Life | Golden, Silver, None (young), None (old) | Each new life; unarmored still takes two hits |
| Freeze | On/Off | Also native in Japan/Resale, undocumented |

"Super Weapon" is the Psycho Cannon; starting with it in loop 1 is
possible in debug. Weapon names above are MAME's; the menu uses the
player-facing names (Lance, Dagger, Torch, Axe, Sword, Shield, Psycho
Cannon). There is **no Start Loop** in the debug set — loop 2 must be
patched in everywhere, including USA. Slow Motion is a debug extra Syl
has not asked for; it is free to include or drop (one spare bit, §4).

## 3. Regional curation: three different games

- **Japan (`daimakai`)**: hardest, most aggressive enemies. Freeze DIP
  present, Lives 3–6, Japanese text.
- **Japan Resale (`daimakair`)**: 12 MHz (less slowdown), native
  Starting Level DIP, later B-board. The most QoL-friendly stock Japan
  variant.
- **World (`ghouls`)**: same checkpoints and chest system as Japan,
  fewer enemies, bosses take fewer hits. English. No Freeze DIP
  documented (bit present in hardware, code path unverified — §6).
- **USA (`ghoulsu`)**: by far the easiest — many more checkpoints
  (respawn close to where Arthur died), less aggressive enemies, bosses
  take fewer hits, changed chest system, Lives 2–5, plus the debug
  mode. Serious players avoid it as the main version; it is a
  curiosity/practice variant.

Difficulty is 8 levels in all regions (raw 4 = 1 Easiest … 0 = 8
Hardest); the manual default is level 2, which jtframe's MRA defaults
encode. Bonus Life defaults to 30K/60K/every 70K; the USA manual's
bonus table disagrees with the code mapping in MAME — trust the code
mapping.

**Recommendation: prototype Enhanced on World** (English, standard
checkpoints, middle difficulty), keep Japan/Resale/USA stock in the
collection, and treat a Japan Enhanced as a second port of the same
patch once World works. USA Enhanced is the least valuable: its balance
is already the easy mode, and its debug code only needs the activation
ritual removed — a small patch, but a separate one. Whether Enhanced
replaces or sits beside stock World is Syl's call; the Vulcan precedent
is a separate named variant, Free Play only.

## 4. DIP bit allocation (no core change, 24 bits already delivered)

`jtcps1` delivers `dipsw[23:0]` with `{dipsw_c, dipsw_b, dipsw_a} =
dipsw[23:0]`; the game reads them at 0x80001A/1C/1E. MRA bit *n* is
`dipsw[n]`. Bit 24 is jtframe's PCB-type extra, not a game DIP.

Free-Play-only (Vulcan precedent) frees Coin A (3) + Coin B (3) +
Cabinet (2); two unused bits add 2 more. That is exactly the 10 bits
needed, with two bits spare:

| Setting | MRA bits | Source bits | Encoding |
| --- | --- | --- | --- |
| Difficulty (native, 8 levels) | 8,9,10 | DSWB 0–2 | Native raw |
| Start Stage 1–6 | 3,4,5 | ex-Coin B | Direct index, clamp 6,7→6 |
| Start Loop 1/2 | 6 | ex-Cabinet | 1 = Loop 1, 0 = Loop 2 |
| Weapon (7 + Lance duplicate) | 0,1,2 | ex-Coin A | Direct index |
| Armor Silver/Gold/None | 11,14 | Unused DSWB 3,6 | Weights 1+2, 3 = Silver duplicate |
| Invincibility | 7 | ex-Cabinet | 1 = Off, 0 = On |
| Lives / Bonus / Continue / Demo / Flip / Freeze / Service | Native | Native | Native raw |

Menu order: Difficulty, Start Stage, Start Loop, Weapon, Armor,
Invincibility, Lives, Bonus Life, Allow Continue, Demo Sounds, Flip
Screen, Freeze, Service Mode (no Coinage element: Free Play only).
Defaults `C0,B5,FF` decode to stock behaviour (Lance, Stage 1, Loop 1,
Invincibility Off, Silver, Difficulty 2, 3 Lives).

Open warts, honestly:

- Native scrambled fields (Difficulty, Bonus Life, Lives) list choices
  in raw-value order, so menu order is not sorted. The `values=`
  attribute that fixes this on MiSTer is not compatible with non-MiSTer
  platforms, and whether Pocket preset generation honours it is
  unverified. Collapsing Difficulty to Easy/Normal/Hard/Very Hard via
  stub translation is possible (3 bits either way) and is Syl's
  decision.
- Checkpoint halves (1-2, 2-2, …) are not in the menu; spare bits
  18,19 could widen Start Stage to the USA/Resale 11-value layout
  later.
- Armor "None" and Psycho Cannon in loop 1 are debug-flavoured; keep
  or cut is Syl's call.
- Slow Motion could take spare bit 18 if wanted.

## 5. Patch design (World base; offsets TBD by disassembly)

No hook addresses are claimed here — they require disassembling Syl's
own set, which this research deliberately did not fetch. The design is
offset-agnostic:

1. **Free Play**: patch the coin/credit path so Start works with no
   credits and the credit display reads Free Play (or hide it, per
   original flow — no bypass of title/attract). Cabinet bits are gone,
   so force Upright 1P behaviour wherever the native code latches the
   cabinet bits; 2P alternating must still work (verify: cabinet type
   may gate 2P start).
2. **DIP latch hook**: at the site(s) where the game latches DSW bytes
   at boot / game start, call the decoder stub into a small RAM struct.
   Native fields keep reading the real DSW bytes; only repurposed bits
   are reinterpreted, and the stub must mask them out of any native
   latch that would misread them (coinage/cabinet latches are the
   risk).
3. **Start Stage / Start Loop**: at new-game init, seed stage and loop
   counters from the struct instead of 1/1, entering through the
   original stage-intro flow (no bypass). Loop 2 must also set whatever
   flag makes the Psycho Cannon available and the final door openable —
   find the loop counter's readers, not just its writer. Continue must
   **not** re-seed stage (USA debug semantics); weapon re-seeds on
   continue, armor on each new life.
4. **Weapon / Armor**: at player init (new game, continue, respawn),
   write the weapon id and armor state from the struct. Cheat data
   references for all regions (FF0931 invincibility flag, FF095E
   powerup, FF07AD lives P1, FF06D3 timer) suggest the RAM layout is
   shared across regions — useful disassembly landmarks, unverified for
   World specifically.
5. **Invincibility**: live setting. Preferred: gate the damage routine
   on the struct flag, so toggling in the Pocket menu applies
   immediately, matching USA debug semantics. Falls, timer, and
   scripted deaths should still kill (debug invulnerability behaviour
   to verify on USA; do not fabricate). The name is **Invincibility**
   (no Hitbox setting here).
6. **Stub placement**: the 118-byte decoder plus hook glue goes in
   verified padding (FF runs) inside the program region. Every hook is
   a JSR/branch overwrite; keep a byte-exact record of overwritten
   instructions and replay them in the stub.
7. **Checksum**: CPS1 test mode has a memory/ROM check; a patched
   program will likely report NG there unless the expected-checksum
   table is found and updated, or the check is patched. A known-unknown
   to settle during disassembly — disclose in release notes if it stays
   NG (Service Mode still usable for inputs/sound). MRA `<patch>`
   offsets are in the assembled `.rom` layout, so the interleave
   mapping must be applied when converting CPU addresses to patch
   offsets. Generate the real base MRA via mame2mra plus overrides; do
   not trust stale sample MRAs.

## 6. Exact blockers

**Syl's ROM set is needed for the hooks.** Nothing here can move from
design to patch without disassembling his own World set (`ghouls.zip`),
which was not fetched. To locate in that disassembly:

- DSW latch sites, coin/credit path, new-game init, continue, respawn,
  damage routine, stage/loop counters and their readers, weapon/armor
  state bytes, test-mode ROM check and checksum table, FF padding map.
  Cross-check RAM landmarks FF06D3/FF07AD/FF0931/FF095E.
- Confirm the World Freeze bit does something, or drop Freeze from the
  World menu.
- Confirm 2P alternating with Cabinet bits repurposed; confirm
  attract/demo still cycles; confirm DIP changes from the Pocket menu
  apply live or need reset (affects Invincibility/Armor liveness
  claims).
- Syl's decisions: Difficulty presentation (native 8 levels versus
  Easy/Normal/Hard/Very Hard), Armor None and Psycho Cannon in loop 1,
  Slow Motion, and whether Enhanced sits beside stock World.
- Sim-validate (attract, Service Mode, coin-free start, gameplay,
  sound) before any hardware test. Nothing here is built or installed.

## 7. Prototype validation done

The 118-byte 68000 DIP-decoder stub was hand-encoded and its real bytes
executed in a subset emulator — per the Gradius II lesson, the bytes
are executed, not modelled. Exhaustive over all 65,536 DSWA×DSWB
combinations: defaults decode to stock, stage clamp and armor
duplicate behave, loop/invincibility active-low bits behave. Caveat:
encodings are hand-derived and the emulator is a subset; re-assemble
with a real 68000 assembler and diff bytes before embedding in any MRA.
The prototype switches fragment is **not** in this entry: shipping menu
XML without the patched program would be a fake install file.

## Sources

- Local jtframe checkout: `cores/cps1/doc/cps1.cpp` (Stephh notes,
  input ports, ROM definitions), `cfg/mame2mra.toml` (defaults,
  PCB-type bit 24), `hdl/jtcps1_game.v`, `hdl/jtcps1_main.v` (DSW read
  format).
- Vulcan Venture Enhanced MRA (Free-Play-only precedent, scattered-bit
  settings).
- Pocket Arcade catalogue data (four variants on `jtcps1`).
- https://www.arcade-history.com/?n=ghouls%27n-ghosts&page=detail&id=951
  (US-only debug, activation, cheat RAM landmarks)
- https://www.arcade-projects.com/threads/capcom-cps1-1-5-regional-differences-in-games.21661/
  (regional difficulty/checkpoints/chests, resale level select)
- https://www.mamedev.org/releases/whatsnew_0257.txt (Resale Starting
  Level and Stop DIPs, MAME 0.257)
- https://gitmemories.com/jotego/jtbin/issues/295 (MRA DIP update,
  `values=` not compatible with non-MiSTer platforms)
