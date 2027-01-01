# Gradius Enhanced — Vulcan Venture Enhanced

> **Status: unpublished.** This entry is part of my local collection
> scaffold. It has not been released, and it has **not been sent to
> Jotego**. The package is rebuilt and installed on my card for a hardware
> retest; until that pass is done, treat this as a work in progress.

This is my Enhanced version of Gradius II for Jotego's `jttwin16` core.
I ship one version, based on Vulcan Venture (new), because it has
unlimited continues and the international presentation — so on the Pocket
it is called **Vulcan Venture Enhanced**. The Japanese version can follow
with the same recipe later if I want it; one version keeps this small and
easy to review.

It is a patch-only Enhanced MRA: the program patch reinterprets the
existing 20 DIP bits, the MRA carries the switch and button names, and no
change to Jotego's core is needed. The Enhanced variant is Free Play only,
which is what frees two DIP bits for the Konami Code switch. The stock
variants keep their full Coin A / Coin B settings.

**No ROM is included.** You need Jotego's `jttwin16` core installed and
your own `vulcan.zip` set; the MRA describes how to assemble and patch it.

## Controls

Buttons are in SNES positions: **Y** (left) Power-Up, **B** (bottom) Shot,
**A** (right) Shot+Missile, **Start** Start/Pause. Missile-only is
sacrificed for the combo, and Power-Up is never pulsed.

Start/Pause toggles Pause during a game. In Free Play, Start's stock
meaning is only the start/continue confirmation, so Pause is inert in
attract mode and on the game-over/continue screen, where Start keeps that
meaning; there is no mid-game player-2 join to lose, turns alternate. The
image freezes and the music keeps playing, which is the limit of a program
patch — muting or dimming would need the core to gate clocks.

## Settings

Hitbox, Konami Code (On / Off), Start Stage 1–8, Start Loop 1–4, Lives,
Bonus Life, Difficulty, Demo Sounds, Weapon Assist (Off / Turbo Shot /
Turbo Missile / Both), 2P Controls (Shared default), Service Mode. There
is no Coinage setting: Free Play only.

Defaults: Free Play, Konami Code On, Normal difficulty, Stage 1, Loop 1,
Weapon Assist Off, Hitbox Normal, 3 lives.

Hitbox Small is 8×3 (stock 16×6) with the capsule pickup window
compensated to stock. Invincible skips object/terrain death while the
shield/Force Field still wear. Attract/demo stays stock.

Konami Code: Up, Up, Down, Down, Left, Right, Left, Right, Shot,
Shot+Missile (the last two are the Shot and combo buttons, since there is
no Missile-only button), once per life. It grants the Missile for the
selected weapon type, adds 2 additional Options, and a Force Field,
through the program's own power-up handlers, preserving Speed, shot type
and the power meter. Entry is forgiving, because it happens in live play:
up to 3 seconds between accepted presses, directions may be entered as
diagonals, Shot / Shot+Missile / Power-Up presses during the direction
steps are ignored so you can keep firing, an extra repeat of the previous
input is ignored, wrong or transient directions from rolling across the
d-pad are ignored rather than resetting the sequence, and holding Shot
through the directions then pressing Shot+Missile completes the code.
Pausing mid-sequence suspends the entry window; the code itself is entered
in live play, not while paused.

## Install

1. Install Jotego's `jttwin16` core and check the stock game launches.
2. Build the ROM from your own `vulcan.zip` with
   `Vulcan Venture Enhanced.mra`, and put the result at
   `Assets/jttwin16/common/gradius2-enhanced-vulcan.rom` on the card
   (that internal filename is what the instance JSON points at).
3. Copy this entry's `files/Assets/` and `files/Presets/` to the card
   root, merging. You should end up with the instance JSON and MRA in
   `Assets/jttwin16/jotego.jttwin16/_alternatives/` and the Interact
   preset under `Presets/jotego.jttwin16/Interact/.../_alternatives/`.
4. Launch **Vulcan Venture Enhanced** from Alternatives and check the
   defaults above. If you ran an earlier prototype and the menu looks
   wrong, delete its saved Interact settings and relaunch so defaults are
   recreated.

Note: there is no Input preset file in this entry yet. The button layout
above comes from the MRA's button definitions; on my card the saved remap
(Power-Up Y, Shot B, Shot+Missile A) is my own `Settings/` state, which
this collection never ships.

## Known compromises

- Choice order follows the DIP encodings, so a few lists are not in the
  ideal ascending order (for example Start Stage reads 8 down to 1 in the
  MRA switch list).
- Start Stage/Loop are persistent DIP settings in this MRA form; they do
  not reset to 1 on every launch. (The Interact preset marks them
  non-persistent, so the menu side resets — the two behaviours are listed
  here until the hardware retest confirms the combined result.)
- Hitbox shows Normal twice because the unused fourth code is treated as
  Normal.
- Changing Weapon Assist, Hitbox or Konami Code restarts the game, like
  any DIP setting: an MRA can only declare DIP switches, and a DIP change
  pulses the shell reset. Making those settings live would need the core
  to route status-word bits to the program for the Enhanced variant, which
  is deliberately left as an optional follow-up so this version needs no
  core change.
- Pocket menu generation for an altversion was the open question in the
  original package; the MRA/ROM itself is complete and validated, and the
  Interact preset in this entry is the menu I use on my card.

## Validation

The MRA was assembled with mra-tools-c from the stock Vulcan Venture set.
The output is byte-identical to the corresponding Enhanced ROM (minus the
8-byte Pocket header), 3,342,336 bytes. The patch was validated by
executing the real patched bytes: 407,449 checks, 0 failures. Combo and
turbo behaviour were hardware-validated on Pocket in the earlier
prototype; the full QoL menu still needs a hardware pass, and this exact
package is installed on my card for that retest.

## Credits

Core: Jotego (`jttwin16`) — this entry needs no change to his core.
Enhanced MRA, settings menu, and this text: Syl (syltendo). Gradius and
Vulcan Venture are Konami's; this is a fan project, not affiliated with
Konami, Jotego, or Analogue. See the collection
[NOTICE.md](../../../NOTICE.md) for licensing.
