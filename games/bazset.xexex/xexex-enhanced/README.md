# Xexex Enhanced — baked prototype

Status: **draft prototype, unpublished, hardware test pending.** Japanese
version on bazset's `Xexex` core. **Wait at least 60 seconds on launch** —
the stock core loads slowly on a black screen; that is normal.

## What's here

- **Xexex Enhanced** — Free Play, Normal difficulty (level 4/8), 3 ships.
- **Easy / Hard / Very Hard** — same game, difficulty levels 2/6/8 baked
  into the EEPROM settings file.
- **5 Ships** — Free Play, Normal, 5 player ships.
- **Stage 2–7** and **Loop 2** — start at that stage/loop (Free Play,
  Normal). Baked instances, because the stock core has no settings menu.

Controls stay stock: **A (right) Shot** (hold to charge), **B (bottom)
Flint**, Select Coin, Start. A parallel Turbo Shot on X, a live menu,
Invincibility, Flint Power and Start Weapon need core support or further
program research — see DESIGN.md. Nothing here claims them.

## Install (when Syl says go)

Build each `.rom` from your own `xexexj.zip` + `xexex.zip` with its `.mra`,
build each `.nv` with its `.settings.xml` and rename the output as the
recipe says, put both in `Assets/xexex/common/`, copy the instance JSONs
and MRAs to `Assets/xexex/bazset.Xexex/_enhanced/`. No ROMs included.
