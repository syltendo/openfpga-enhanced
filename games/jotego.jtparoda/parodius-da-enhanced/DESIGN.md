# Parodius Da! Enhanced — design proposal

Status: **planned entry, design only.** No MRA, instance JSON or preset
has been written yet. This records the proposed menu, why it differs
from a straight copy of Gradius Enhanced, and what is patch-only versus
core work. Player-facing wording lives in [README.md](README.md).

## 1. Stock core and base version

- Core: Jotego **jtparoda** on Pocket (public since 2024-08-30, split
  from jtsimson; Surprise Attack merged into the same core in Nov
  2025). Platform id to confirm from the installed package before
  building (`jtparoda` expected). Settings are the stock jtframe DIP
  menu; no QoL layer.
- Hardware: Konami GX955 (1990), Konami CPU + Z80 sound, YM2151 +
  K053260, sprite chipset 053244/5 (half the Simpsons sprite count),
  288x224. Similar board family to The Simpsons, not Twin 16 — so
  Gradius II patch addresses do not carry over, only the design does.
- Sets: World set 1 (`parodius`, parent), World set 2 (`parodiusa`),
  Asia (`parodiuse`), Japan (`parodiusj`). Versions play essentially
  the same game; differences are presentation/region.
- **Recommendation: World set 1 first** (English, parent set), Japan
  as a later port of the recipe. Asia / World set 2 only if free.
  One Enhanced version, Free Play only, mirroring Vulcan Venture
  Enhanced; stock instances keep full coinage.

## 2. Why the Gradius recipe mostly transfers

Same skeleton: power meter (Speed / Missile / Double / Laser / Option
/ !? / Shield), Options (max 4 Vic Viper & Octopus, 3 TwinBee &
Pentarou), shield, checkpoints, alternating 2P, 10 stages x 2 loops
(game ends after loop 2). Four characters (Vic Viper, Octopus,
TwinBee, Pentarou) each carry their own meter/weapons — character
choice is already native at game start, so no menu duplicate.

Native DIPs already give: Coin A/B + Free Play, Difficulty
Easy/Normal/Hard/Very Hard (factory Normal), Lives 2/3/4/7 (default
3), Bonus Life (default 30000/100000), Cabinet, Demo Sounds, Service
Mode, Upright Controls. Free Play only frees the coin bits for QoL
reinterpretation, exactly like Gradius Enhanced.

## 3. Proposed menu (13 of 16 APF slots)

Order per Syl's rule: Difficulty, Start Stage, Start Loop, then the
comfort block. No Coinage setting (Free Play only).

1. **Difficulty** — Easy / Normal (default) / Hard / Very Hard (native).
2. **Start Stage** — 1-10, non-persistent by design intent.
3. **Start Loop** — 1-2, non-persistent by design intent.
4. **Weapon Assist** — Off (default) / Turbo Shot / Turbo Missile /
   Both. See bell trap in section 4.
5. **Hitbox** — Normal (default) / Small / Invincible. Shield hitbox
   and green-bell giant form stay stock; capsule pickup compensated.
6. **Konami Code** — On (default) / Off. Up Up Down Down Left Right
   Left Right Shot Shot+Missile, once per life: grants Missile, +2
   Options (capped at character max), Shield; preserves Speed,
   Double/Laser choice and meter position. Forgiving entry in live
   play, same rules as Gradius Enhanced. (Console ports have their
   own full-power codes, some inverted as a joke; arcade has none —
   this is an addition, disclosed as such.)
7. **Rank** — Original (default) / Low / Frozen. The signature
   Parodius setting: base rank = minimum (difficulty+stage) + power
   ups + bell stock + frame rank, and frame rank climbs faster with
   speed ups / shield / bell power. Low caps the frame-rank
   contribution; Frozen stops frame rank climbing (death still
   lowers it). Exact caps to tune in play; names state the effect.
8. **Bell Stock** — Stock (default, 0) / 1 Bomb / 3 Bombs at start
   and respawn. Blue-bell screen-clear bombs only; no white/green/red
   bell granting (timed states, rank side effects). Optional if menu
   space or patch room gets tight — first cut candidate.
9. **Lives** — 2 / 3 (default) / 4 / 7 (native).
10. **Bonus Life** — native choices, numeric order.
11. **Demo Sounds** — On (default) / Off (native).
12. **2P Controls** — Shared (default) / Dual, alternating turns.
13. **Service Mode** — Off (default) / On (native).

Deliberately not proposed: character select in menu (native),
start weapon / start shield as separate settings (Konami Code covers
it), roulette / !? removal (part of the game's identity; revisit
only if Syl asks), Sound Test (standing rule).

## 4. Controls and the bell trap

SNES positions: **B** (bottom) Shot, **A** (right) Missile/Bell,
**Y** (left) Power-Up, **X** (top) Shot+Missile, Start Start/Pause,
Select Coin (unneeded in Free Play).

Trap: in Manual mode the Missile button also fires stocked blue/red
bell powers. A naive Turbo Missile would burn the bell stock.
Weapon Assist must therefore be *smart*: Turbo Missile pulses only
while bell stock is empty; with a bell stocked, A is a clean manual
press. Turbo Shot pulses Shot only, Power-Up never pulsed, turbo
gated to live gameplay (name entry letter-by-letter). Auto Power-Up
mode (one button) must keep working: turbo applies to the combined
button without breaking auto meter spending — verify in sim.

Pause: Start/Pause like Vulcan Venture Enhanced (Free Play +
alternating turns leave Start free in play); image freezes, music
keeps playing — patch limit, disclosed. Mute/dim needs core.

## 5. Feasibility: MRA patch vs core

Patch-only (Enhanced MRA on stock jtparoda, no Jotego change):
Free Play, curated native DIPs, Start Stage/Loop (init patch; rank
minimum must be initialised for the chosen stage/loop, character and
Auto/Manual select flow kept, no attract bypass), Weapon Assist
(input-synthesis stub, smart bell guard), Hitbox/Invincible
(collision constants / death skip; terrain and shield wear decided
and documented), Konami Code (program power-up handlers), Rank
Low/Frozen (frame-rank counter stub), Bell Stock (init/respawn
poke), Start/Pause (freeze main loop).

Known MRA compromises, same as Gradius Enhanced: DIP-bit budget
(coin bits freed by Free Play; unused/cabinet bits forced), settings
changes restart the game (DIP change pulses shell reset; live
Weapon Assist/Hitbox would need jtframe status bits — optional
upstream follow-up, not a demand), Start Stage/Loop persistence
depends on preset non-persistence vs DIP word — verify combined
behaviour on hardware, choice order may follow DIP encodings.

Core work (not promised): Fast Mode (clock/slowdown is core-side;
arcade slowdown profile must be measured first — do not copy the
Gradius 1.625x number), live settings, pause mute/dim, separate
Bell button (extra input bit), R-button pause.

## 6. Validation plan

Execute real patched bytes in simulation (Konami CPU), assemble from
Syl's own World set, then hardware: attract with sound from the
start, character select all four, Auto and Manual modes, turbo +
bell stock matrix, Konami Code at 0/2/max Options per character,
Hitbox vs shield/green bell, Rank Low/Frozen feel over a full stage,
Start Stage 10 / Loop 2 rank sanity, death/checkpoint/continue,
docked pad 2 alternating turns, relaunch persistence. Neighbours
after every fix: audio, other pad, Japan port if built.

## 7. Sources

- Jotego jtparoda public release / split from jtsimson and Surprise
  Attack merge (pocket-betas tracker; Time Extension, Feb 2024).
- Shmups Wiki, Parodius Da!: controls, characters, power meter,
  bells, rank formula, loops.
- MAME DIP data via arcade-museum (World/Japan/Asia): coinage,
  difficulty, lives, bonus life, cabinet, demo sounds, service.
- MAME set list: parodius (World set 1), parodiusa (World set 2),
  parodiuse (Asia), parodiusj (Japan), GX955, Konami CPU/Z80/
  YM2151/K053260.
- Gradius Enhanced entry in this collection (menu, Konami Code,
  MRA compromises) as the design template.
