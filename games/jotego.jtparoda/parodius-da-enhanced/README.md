# Parodius Da! Enhanced

> **Status: draft prototype, unpublished, do not install yet.** An
> Enhanced version of Parodius Da! for Jotego's `jtparoda` core:
> instance JSON, MRA, and Interact preset exist under `_enhanced/`,
> but the program patch hook sites are still pending, so the comfort
> settings are not proven in game yet. Research is in
> [DESIGN.md](DESIGN.md).

Parodius Da! is Gradius with the seriousness removed: same power
meter, Options and shield, four characters with their own weapons,
plus bells. So my plan gives it the same treatment as Gradius
Enhanced — one version (World, English), Free Play only, curated
settings, no ROM included, no change needed to Jotego's core.

## Controls (planned)

Buttons are in SNES positions: **B** (bottom) Shot, **A** (right)
Missile/Bell, **Y** (left) Power-Up, **X** (top) Shot+Missile,
**Start** Start/Pause. Both Auto and Manual Power-Up modes stay.

## Settings (planned)

Difficulty (Easy / Normal / Hard / Very Hard), Start Stage 1-10,
Start Loop 1-2, Weapon Assist (Off / Turbo Shot / Turbo Missile /
Both — turbo missile pauses while a bell power is stocked, so it
never burns your bombs), Hitbox (Normal / Small / Invincible),
Konami Code (On / Off, once per life: Missile, +2 Options, Shield),
Rank (Original / Low — Parodius rank climbs fast, this tames it),
Bell Stock (Stock / 3 Bombs), Lives, Bonus
Life, Demo Sounds, 2P Controls, Service Mode.

Defaults: Free Play, Normal difficulty, Stage 1, Loop 1, Weapon
Assist Off, Hitbox Normal, Konami Code On, Rank Original, stock
bell stock, 3 lives.

## Known compromises (planned)

Changing a setting restarts the game, like any DIP change in an
Enhanced MRA. Pause freezes the image while the music keeps
playing. Fast Mode is not planned: that would need core work, and
the arcade slowdown profile has to be measured before anyone
promises a number.

## Credits

Core: Jotego (`jtparoda`). Planned Enhanced design and this text:
Syl (syltendo). Parodius Da! is Konami's; this is a fan project,
not affiliated with Konami, Jotego, or Analogue. See the
collection [NOTICE.md](../../../NOTICE.md) for licensing.
