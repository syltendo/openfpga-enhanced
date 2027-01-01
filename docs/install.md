# Installing an entry

Every entry installs the same way. The entry's README and `manifest.json`
give the exact filenames; this page is the general recipe.

## Before you start

1. Install the entry's core the normal way (for example through the
   openFPGA Library or your usual updater) and make sure the stock game
   launches. These entries add to a working core; they do not replace it.
2. Have your own legally obtained ROM set ready if the entry is an
   Enhanced MRA. The collection ships no ROMs.
3. Back up anything you are about to overwrite on the card, especially a
   previous prototype of the same entry.

## Steps

1. **Build the ROM (Enhanced MRA entries only).** Use an MRA builder with
   the entry's `.mra` file and your own ROM set (the manifest names the
   set, for example `vulcan.zip`). Put the built file at the exact path
   the manifest lists under `build.output_rom`, for example
   `Assets/jttwin16/common/gradius2-enhanced-vulcan.rom`. The filename
   matters: the instance JSON points at it.
2. **Copy the entry files.** Copy the entry's `files/Assets/` and
   `files/Presets/` folders to the root of the SD card, merging with the
   folders already there. A release zip is already laid out this way:
   unzip it at the card root.
3. **Do not overwrite** `Platforms/` files or platform images, and do not
   copy anything into `Settings/` — the Pocket creates saved settings
   itself at first launch. If an older prototype of the same entry left
   saved Interact/Input settings behind and the menu looks wrong, delete
   that entry's saved settings and relaunch so defaults are recreated.
4. **Launch and check.** Open the game from the core's list (Enhanced
   entries usually sit in the `_enhanced` folder), confirm the settings menu shows
   the entry's options with the documented defaults, and play a credit.

## What goes where

| SD path | What it is | Shipped here? |
| --- | --- | --- |
| `Assets/<platform>/<author.core>/_enhanced/<Game>.json` | Instance JSON (points at the ROM) | Yes |
| `Assets/<platform>/<author.core>/_enhanced/<Game>.mra` | Enhanced MRA, beside the instance | Yes, for Enhanced entries |
| `Assets/<platform>/common/<game>.rom` | The built ROM | **Never** — you build it from your set |
| `Presets/<author.core>/Interact/<platform>/<author.core>/_enhanced/<Game>.json` | Settings menu preset (minified), mirroring the instance path | Yes, when the entry has one |
| `Presets/<author.core>/Input/<platform>/<author.core>/_enhanced/<Game>.json` | Button layout preset, mirroring the instance path | Yes, when the entry has one |
| `Cores/<author.core>/...` | The core itself | No — install from its author |
| `Platforms/...`, platform images | Platform definitions and art | No — never overwritten |
| `Settings/...` | Your saved settings | No — PocketOS creates these |

## Removing an entry

Delete its instance JSON, MRA, and presets at the paths listed in its
manifest, plus the built `.rom` in `common/` if you no longer want it.
The stock game and core are untouched. If you installed an early
prototype from `_alternatives/`, delete that copy too: Enhanced entries
now live in `_enhanced/`, and saved settings or Recent entries pointing
at the old path do not carry over.
