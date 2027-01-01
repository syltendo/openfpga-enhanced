# Xexex Enhanced — design and research

Status: **planned entry, design only.** No MRA, instance JSON, preset,
or settings recipe has been written, and nothing has been sent
upstream. This document records what the stock core and the game
actually provide, what the Enhanced entry should add, the
implementation routes with their real constraints, and the decisions
that are Syl's to make. Player-facing wording lives in
[README.md](README.md); machine-readable state in
[manifest.json](manifest.json).

## 0. The load-time fact that frames all testing

The stock core takes a long time to load, sitting on a black screen
with no error. On Syl's Pocket (2027-01-01) all four variants first
presented as a black-screen failure; a read-only card audit showed
the bazset.Xexex 1.0.0 bitstream, four instances, four
11,927,552-byte ROMs, and four 128-byte `.nv` files all
SHA-256-identical to the author package, and the "failure" resolved
simply by waiting longer. bazset's own Xexex page says "Loading
takes a while."

Consequences baked into this design:

- Every launch/test instruction says: **wait at least 60 seconds**
  before judging a launch failed. That is a safe instruction, not a
  measured load time; measuring the real handheld and docked load
  times is a pending test item so the README can eventually state a
  fact instead of a margin.
- There is **no unresolved black-screen gate** on this entry. The
  stock core runs. What remains untested is listed in §8.
- Switching version from inside the running core hung on the loading
  squares in one upstream test build; quit the core and reopen it to
  change version. Test scripts must do the same, or a version-switch
  hang will be misread as an Enhanced-entry bug.

## 1. The stock core (bazset Xexex 1.0.0)

- Core id `bazset.Xexex`, platform id `xexex`, version 1.0.0,
  released 2026-12-30 in the openFPGA Library. Pocket port by
  bazset; arcade core is jlrh's `konami-fpga` (GPL-3.0, per bazset's
  credits). Repository: `bazset/OpenFPGA_BAZSET`, folder `Xexex/`.
- Four instances, one per version (see §2):
  `Assets/xexex/bazset.Xexex/Orius (FF ver UAA).json`,
  `Xexex (FF ver AAA).json`, `Xexex (FF ver EAA).json`,
  `Xexex (FF ver JAA).json`.
- Each version needs **two** files in `Assets/xexex/common/`: the
  game `.rom` (11,927,552 bytes for every version) and a **128-byte
  factory-settings `.nv`** (e.g. `xexexj.rom` + `xexexj.nv`). The
  Windows ROM Builder makes both from the user's MAME ZIP; with
  mra-tools there is a game MRA plus a separate settings recipe
  (`xexex.settings.xml` in bazset's example) whose output is renamed
  from `.rom` to `.nv`.
- **Inputs:** the core's input definition has exactly four entries —
  Shot (`pad_btn_a`), Flint (`pad_btn_b`), Coin (`pad_btn_select`),
  Start (`pad_btn_start`). No other Pocket button reaches the game.
- **Settings:** there is **no Interact menu** in the core. Upstream
  states plainly: "Settings are fixed at the factory defaults" and
  "High scores and settings are not saved." So the EEPROM options
  the arcade board has (§3) are frozen at whatever the `.nv` file
  contains, and any change the game writes to EEPROM during play is
  lost on exit.
- Upstream known limits: version-switch hang (above); dock and
  player 2 not verified; not every version checked in every stage;
  owner-tested on Pocket.

This is the central constraint of the entry: unlike Jotego's
`jttwin16`, where an Enhanced MRA can reinterpret 20 DIP bits and the
Pocket menu already exists, here **there is no DIP bank, no settings
menu, and no spare input bit**. Every QoL feature below therefore
needs one of the routes in §6; none of them is "just write the MRA."

## 2. The game and its four sets

Xexex (Konami, 1991, board GX067; 68000 main CPU, Z80 sound, YM2151
+ K054539) is a horizontal shooter built around the Flint, a
detachable tentacled orb. Two buttons: Shot (tap to fire, hold to
charge the Flint, release for a tentacle attack; two charge levels)
and Flint (deploy/recall; launch while charged). Seven stages, then
a harder second loop; the game ends after loop 2. The Flint starts
with one tentacle, up to three via pickups, blocks bullets, and —
important for turbo design — with the Flint detached the ship rapid-
fires by holding Shot in the Japanese version (the overseas versions
removed that rapid fire).

MAME sets (parent `xexex`, driver `konami/xexex.cpp`) and the bazset
recipes, which label them "FF ver" where MAME says "ver":

| Version | Set | Archives the recipe needs | Output | `.nv` |
| --- | --- | --- | --- | --- |
| Xexex (ver EAA), Europe — parent | `xexex` | `xexex.zip` | `xexex.rom` | `xexex.nv` |
| Xexex (ver AAA), Asia | `xexexa` | `xexexa.zip`, `xexex.zip` | `xexexa.rom` | `xexexa.nv` |
| Xexex (ver JAA), Japan | `xexexj` | `xexexj.zip`, `xexex.zip` | `xexexj.rom` | `xexexj.nv` |
| Orius (ver UAA), USA | `orius` | `orius.zip`, `xexex.zip` | `orius.rom` | `orius.nv` |

All four outputs are 11,927,552 bytes; bazset publishes a SHA-256 per
output in `Xexex/mra/README.md`, which gives this entry a free
acceptance check for any future recipe work: a stock rebuild must
match the published hash before any patch is layered on. (Hashes are
deliberately not copied here; read them from bazset's file so they
can never go stale in two places.)

Regional split, which drives the base-version decision:

- **Japan (JAA), the original:** lives with checkpoints, one-hit
  death, six laser weapons (Photon Beam start; Homing, Shadow,
  Round, Spiral, Search, Ground lasers), Flint-detached rapid fire,
  alternating 2P turns, cabinet-type option in test mode, rare 1UP
  from hidden spots, default difficulty is a genuine medium.
- **Overseas (EAA/AAA/UAA Orius), all three play the same:** energy
  meter instead of lives, continue where you died, one spread shot
  (up to 5-way) plus homing missiles, no detached rapid fire,
  Flint button always launches as if charged to level 1, charge is
  slower and jumps straight to level 2, simultaneous 2P co-op,
  denser enemies, tougher bosses, and a default "Medium" that mixes
  Japanese medium-hard enemy counts with hardest-level extra units.
  Story scenes can be switched off; coin options gain
  common/independent mechanism and premium start.

**Recommendation: JAA first.** It is the richer, better-balanced
game; it is the only version with lives to expose; its weapon set
gives the weapon/power comfort settings something to select; and
its detached rapid fire gives Turbo Shot a stock rate to match
instead of inventing one. Costs: Japanese text (weapon names are
shown in English at the bottom of the screen; story scenes are not),
alternating rather than co-op 2P, and checkpoints. The overseas
recipe port comes second, reusing the patch structure; its
energy/co-op differences are exactly the parts that will not port
mechanically. **Syl to confirm** — the manifest records JAA as
proposed, not decided.

## 3. Settings the board already has (EEPROM, not DIPs)

The GX067 board stores operator settings in a 128-byte ER5911
EEPROM, edited in the Manual Test mode (test switch on the PCB).
From the operator's manual (overseas version; JAA differs where
noted):

- **Game Options:** Difficulty Level 1–8 (factory 4, "Medium");
  Stage Clear Demo on/off; Video Screen Flip; Sound Output
  stereo/monaural; Sound in Attract Mode on/off; Sound Volume 0–60.
  JAA instead offers Cabinet Type (Table / Single Control / Dual
  Control) and has no story-scene switch; overseas has the
  story-scene switch and no cabinet type.
- **Coin Options:** Free Play yes/no (factory No); coin mechanism
  and per-slot coinage; overseas independent mechanism adds Premium
  Start. JAA only sets each slot's coin value.
- **No lives, energy, bonus-life, or continue option** appears in
  the manual's option lists. If a lives count is adjustable at all,
  it is not through the documented EEPROM options — that is a
  program-patch question, to verify in the JAA program before
  promising a Lives menu (see §5).

Design consequences:

- **Free Play and Difficulty are native.** An Enhanced `.nv` recipe
  with Free Play = Yes and the chosen difficulty level delivers both
  with zero program patch and zero core change — provided the recipe
  format lets us set those bytes, which is the first thing to verify
  against bazset's settings recipe and the MAME default EEPROM.
- **Difficulty naming:** Syl's rule is Easy / Normal (default) /
  Hard / Very Hard, easiest to hardest. Proposed mapping onto the
  eight levels: Easy = 2, Normal = 4 (factory, non-negotiable as
  the default), Hard = 6, Very Hard = 8. The even-step mapping is a
  proposal, not a measured fact: what each level changes (enemy
  count, aggression, boss health) must be checked in play or in the
  program before the labels are claimed, especially overseas where
  "Medium" is already harder than the Japanese medium. The
  alternative — exposing all eight as "Level 1…8" — is more honest
  to the hardware but breaks the collection's naming rule; DESIGN
  recommendation is the four named steps with the level numbers
  shown in the README.
- Because the core does not save EEPROM writes, a settings change
  made in the game's own test mode cannot persist, and there is no
  test-switch input routed anyway. The `.nv` file is effectively
  read-only factory state: perfect for baked defaults, useless as a
  live settings channel unless the core starts persisting it.

## 4. Controls and the parallel Turbo Shot

Stock core mapping is Shot on A (right), Flint on B (bottom). Syl's
convention is B (bottom) for the main shot, so the Enhanced layout
swaps them and adds turbo in parallel:

| Button | Planned role |
| --- | --- |
| B (bottom) | Shot — stock exactly: tap fire, hold charge, release tentacle |
| A (right) | Flint — deploy/recall, launch while charged |
| X (top) | Turbo Shot — hold for rapid fire, parallel to Shot |
| Y (left) | Unused (kept free; no invented role) |
| Select | Coin (stock; unneeded under Free Play) |
| Start | Start / join / continue — never Pause |

Why parallel, and why it is not a simple autofire: Shot is not a
plain fire button. Holding it charges the Flint; releasing it fires
the tentacle attack. Any autofire that pulses the *same* input bit
would repeatedly start and cancel charges and trigger tentacle
releases — it would destroy the game's central mechanic. That is
why the tasking is explicit: **Turbo Shot on a separate button, not
replacing normal Shot.** The player keeps B for everything stock,
and holds X when they simply want to shoot fast.

Semantics to implement and test (the state machine is the feature):

1. **B alone:** bit-for-bit stock, including charge levels, tentacle
   release, and Flint-detached rapid fire.
2. **X alone:** rapid fire at a fixed rate; **no charge ever
   accumulates** from X, and releasing X never triggers a tentacle
   attack. Rate ceiling is the game's own: measure the JAA
   Flint-detached hold-fire rate and the on-screen shot limit, and
   set turbo at or below the fastest rate the stock game itself
   produces. Overseas, where detached rapid fire was removed, the
   same rate is a genuine addition and must be disclosed as such.
3. **B held (charging) + X pressed:** turbo is suppressed while B is
   held. Protecting the charge is worth more than firing through
   it, and it keeps one rule in the player's head: B wins.
4. **X held, then B pressed:** B takes over immediately (turbo stops,
   charge starts). On B release the tentacle attack fires as stock;
   turbo does **not** resume from the still-held X — X must be
   re-pressed. (Resume-on-hold is the alternative; re-press is
   recommended because an unexpected burst right after a tentacle
   attack is exactly the kind of surprise this design avoids. Syl
   can flip this; it is a one-line behaviour either way.)
5. **Flint button (A) in every combination:** unchanged. Deploy,
   recall, and charged launch behave as stock whether X is held or
   not; a charged launch still requires B held, never X.
6. **Attract/demo, name entry, continue prompt:** X is inert outside
   live play, the same gating Syl's turbo settings use elsewhere
   (turbo must never eat letters or confirmations).

Implementation truth: the patch cannot see X. The core routes four
inputs; a fifth (per player) must come from the core — an input
definition entry plus the bit delivered to the game side, where the
patched program (or core logic acting on the patch's behalf)
synthesizes shot pulses while masking the charge logic. Core-side
autofire onto the existing Shot bit is **rejected** for the reason
above. If core support is refused or delayed, the fallback is a
baked variant where turbo replaces nothing but is toggled by a
setting — still needs the button — so realistically Turbo Shot is
the feature that most needs the upstream conversation in §6.

Player 2 gets the same layout on the second pad (docked). On JAA
that pad matters on alternating turns; overseas it is simultaneous
co-op, and both players' turbo/charge states must be independent.

## 5. The other QoL settings

Menu order follows Syl's standing order: Coinage, Difficulty, Start
Stage, Start Loop, then the comfort block. Defaults are stock
except Free Play.

- **Coinage — Free Play default.** Native EEPROM option (§3). If a
  live menu exists, Coinage offers Free Play first, then the coin
  choices grouped by coin count per Syl's rule; if settings are
  baked, the Enhanced variant is simply Free Play only and the stock
  instances keep coin play, mirroring the Gradius Enhanced choice.
- **Difficulty — Easy / Normal / Hard / Very Hard** over EEPROM
  levels 2/4/6/8 proposed (§3), Normal = factory 4.
- **Start Stage 1–7, Start Loop 1–2.** The headline comfort feature
  alongside turbo. Non-persistent by design: a fresh launch is
  Stage 1 / Loop 1, the setting applies to the next game started,
  and the stock title/attract/start flow is never bypassed (no
  jumping straight into gameplay from the Pocket menu). Starting
  mid-game must initialize what the stage transition normally
  carries: weapon, Flint tentacles, speed, lives/energy, score,
  loop difficulty state, and the between-stage cutscene behaviour
  (skip or show — decide once, document it). Prior art that the
  program tolerates this: long-standing MAME cheat data for the
  overseas version selects the starting level (values up to 7)
  before pressing Start, and the stage/loop structure is a simple
  7-stage, 2-loop progression. That cheat is evidence of
  feasibility, not a patch recipe; addresses differ per version and
  nothing is copied from it.
- **Lives (JAA).** No EEPROM lives option is documented, so this is
  a patch: set the starting lives (and continue lives, if separate)
  from the setting. Choices and the stock count must be read from
  the JAA program first — this document deliberately does not state
  a stock count it has not verified. Overseas there are no lives;
  the equivalent comfort there would be starting/max energy, which
  is a different setting with a different name, not "Lives" reused.
- **Invincibility — Off / On.** Named exactly that (there is no
  hitbox setting, so not "Hitbox Invincible"). JAA: skip the death
  on enemy/bullet/terrain contact; decide and document terrain
  behaviour (the ship sparks on surfaces stock — invincibility
  should not turn walls into a shortcut that breaks stage
  scripting, and getting stuck inside terrain must be tested).
  Overseas: energy does not deplete, which is not the same feel as
  true invincibility if hit-flash/knockback remains — again, name
  what it does. Both players, attract stays stock, and the setting
  must not leak into the continue/checkpoint flow. MAME cheat data
  (invincibility and infinite-energy flags per player, overseas)
  again shows the program has clean single points for this.
- **Weapon / power comfort.** Two candidate settings, menu shape is
  Syl's call:
  - *Flint Power* — starting tentacles 1 (stock) / 2 / 3, applied
    at game start and after each death/continue, or only at game
    start (decide; respawn application is the comfort version).
  - *Start Weapon* (JAA) — Photon Beam (stock) or one of the six
    lasers at game start. Overseas equivalent is shot spread level
    and homing-missile level (cheat data shows bullet power,
    Flint power, and homing power as separate per-player values
    with small ranges, so a "Power" setting there maps to three
    numbers, not one).
  - A single *Full Power* on/off is simpler but vaguer; Syl's naming
    rule (the name states the exact effect) argues for the two
    explicit settings, defaulting to stock. Speed is **not**
    proposed: stock speed-ups are plentiful and a starting-speed
    setting risks overshooting stage design.
- **Hitbox:** not proposed. The Flintlock's hitbox is large by
  design and the Flint is the shield; a small-hitbox patch is a
  bigger research project than this entry needs. Invincibility
  covers the comfort case.
- **Demo/attract sound, screen flip, volume:** stock EEPROM options
  the core freezes. Exposing them is only worth it if a live menu
  exists anyway; they are not entry features. Sound Tests are not
  offered, per Syl's standing rule.

## 6. Implementation routes

Three routes, in recommended order. They compose: route C proves
the patch, route A makes it a real entry, route B is the defaults
layer either way.

### A. Core support + Enhanced MRA (the release shape)

Ask bazset (and jlrh if the change belongs in `konami-fpga`) for the
minimum core surface, mirroring what the Gradius entry left as its
optional follow-up:

1. An Interact menu whose variables reach the game side as status
   bits the patched program can read (Start Stage/Loop, Lives,
   Invincibility, Flint Power, Start Weapon), with non-persistent
   variables for Start Stage/Loop.
2. One extra input bit per player for Turbo Shot (X, top), delivered
   separately from Shot so the patch can pulse fire without touching
   charge logic.
3. Optionally, EEPROM persistence (`.nv` written back) and/or
   exposing Free Play/difficulty through the menu by letting the
   core seed the EEPROM image — nice, not required, since route B
   covers defaults.

With that, the entry is a normal collection citizen: instance JSON
+ Enhanced MRA beside it in
`Assets/xexex/bazset.Xexex/_alternatives/`, minified Interact/Input
presets, built `.rom` + `.nv` in `common/` from the user's sets,
settings that restart the game only where a DIP change would (and
the README says which). Nothing here needs the core author to adopt
the QoL design itself — only to route bits, the same ask as
Gradius.

### B. EEPROM settings recipe (defaults layer, no core change)

Ship a settings recipe (in the style of bazset's
`xexex.settings.xml`) that builds the 128-byte `.nv` with Free Play
on and factory difficulty, beside the instance like an MRA. The
user builds it into `Assets/xexex/common/` next to the `.rom`; the
collection never ships the `.nv` itself and never ships anything
under `common/`. First verification step: confirm which EEPROM
bytes carry Free Play and difficulty, by diffing factory images
against images the game's own test mode saves in MAME, per version.
This route alone already delivers the two most-wanted defaults.

### C. Baked variants (prototype / fallback, no core change)

One instance per baked choice: e.g. seven Start Stage instances, or
a single "Xexex Enhanced" with Free Play + Invincibility baked in.
Proves patch points on real hardware without waiting for upstream,
and Start Stage alone is genuinely useful. But combinations
explode (stage × loop × invincibility × weapon), Turbo Shot is
impossible without the extra input bit, and a shelf of near-identical
instances is not the collection's shape. Use C to validate, not to
ship — unless upstream declines A, in which case Syl decides whether
a small baked set (Free Play + Start Stage instances) is worth
publishing as-is.

Rejected: patch-only pause on Start (join/continue conflict, §7);
core autofire onto the Shot bit (§4); shipping a prebuilt `.nv` or
any `common/` payload (collection rules); reinterpreting "DIPs"
that do not exist.

## 7. Pause, honestly

Syl's standing rules for his own cores — Pocket-menu pause on black
with mute and clean resume, R-button pause at 75% brightness — are
core features. This is not Syl's core, and the stock core routes no
spare button, so:

- **Start/Pause is out.** Overseas, player 2 joins mid-game with
  Start and both players continue with it; JAA alternating turns
  and the continue prompt need it too. The Gradius entry could
  reuse Start only because Free Play plus alternating turns left it
  free; Xexex does not.
- **Pocket-menu pause is untested on this core.** Whether opening
  the Pocket menu freezes the game, what the image and sound do,
  and whether resume is clean (music restart, no stuck notes, no
  timer drift) is a pending hardware item. Until measured, the
  README claims nothing.
- **Patch-only pause** (freeze the main loop on some input) would
  leave the Z80/YM2151/K054539 sound side playing, exactly the
  Gradius patch limit, and still needs an input bit the core does
  not route. If route A happens, asking for one more bit (R) and a
  core-side clock gate is the honest version; it is an upstream
  feature request, not an entry promise.

## 8. Test plan and open items

Before building:

- [ ] Syl confirms base version (JAA proposed) and the weapon/power
      menu shape (§5), plus the turbo resume rule (§4, item 4).
- [ ] Verify EEPROM byte map for Free Play/difficulty per version
      (MAME test-mode saves vs factory image diff); confirm the
      settings-recipe format can express them.
- [ ] Read stock lives count and continue behaviour from the JAA
      program; confirm a lives patch point exists.
- [ ] Measure stock load time, handheld and docked, all four
      versions (wait the full load each time); replace the 60-second
      instruction with measured facts.
- [ ] Pocket-menu pause behaviour on the stock core (§7).
- [ ] Docked player 2 on stock core (alternating JAA, co-op
      overseas) — upstream unverified.
- [ ] Stock rebuild acceptance: mra-tools output SHA-256 matches
      bazset's published hash for the chosen version before patching.

Once built, per `docs/testing-standards.md`: execute the real
patched bytes in simulation (not a model of intent), assemble from
a clean set, then hardware — launch with the long wait, attract with
sound from the start, defaults fresh, every setting in live play
including live-vs-restart behaviour, the full Shot/Turbo/Flint
combination matrix of §4 for both players, Start Stage into every
stage and loop 2, invincibility against bullets/enemies/terrain/
bosses, death/continue/checkpoint flows with each comfort setting
on, docked 2P, version switching only via quit-and-reopen, and
relaunch persistence (Start Stage/Loop reset, the rest persist).
Neighbouring systems after every fix: audio, other pad, other
versions.

## 9. Sources

- bazset, `OpenFPGA_BAZSET` repository: `Xexex/` page (versions,
  controls, installation, known limits, credits) and
  `Xexex/mra/README.md` (archives, outputs, sizes, SHA-256,
  settings recipe), read 2027-01-01.
- openFPGA Library core list: Xexex, bazset, 1.0.0, 2026-12-30.
- Syl's card audit and hardware report, 2027-01-01 (SHA-matched
  files; black screen resolved by waiting longer), via collection
  memory.
- Konami Xexex Operator's Manual (archive.org scan): play
  instructions, Manual Test mode, Game Options and Coin Options
  lists, EEPROM initialization note.
- MAME driver facts via machine records: sets `xexex` (EAA,
  parent), `xexexa` (AAA), `xexexj` (JAA), `orius` (UAA), GX067,
  68000/Z80/YM2151/K054539, ER5911 128-byte EEPROM, 384×256.
- Shmups Wiki, Xexex: controls and charge/Flint mechanics, weapons,
  loops, revisional differences (JAA vs overseas).
- Gaming Hell, Xexex version comparison: energy vs lives,
  checkpoints, difficulty defaults, test-mode differences, 2P
  structure.
- Pugsy's MAME cheat data for the overseas version (starting level,
  invincibility, energy, bullet/Flint/homing power) — used only as
  feasibility evidence for patch points, no addresses copied.
