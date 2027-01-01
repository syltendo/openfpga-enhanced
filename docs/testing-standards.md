# Testing standards

I only claim what I tested, and each entry's manifest records simulation
and hardware results separately. A green simulation is not a hardware
pass, and a hardware pass on one variant says nothing about another.

## Before hardware

- **Execute the real patched bytes.** For an Enhanced MRA, validate by
  running the actual patched program (emulation of the stub/patch), not a
  model of what the patch was meant to do. A model can stay green while
  the shipped bytes are wrong.
- Assemble the MRA from a clean set and compare against the reference
  build byte for byte (minus any Pocket header) when one exists.
- Check the settings menu against the entry README: every setting present,
  defaults as documented, choice order sensible, no grey "Default" entry
  unless every used DIP bit is covered by a real setting.
- Run `python3 tools/validate.py`.

## On hardware

Record handheld and docked separately; docked second-player behaviour is
its own test, not an assumption. For each entry, at minimum:

1. Launch: no error, attract mode runs with sound from the start.
2. Coin/Start flow exactly as documented (Free Play entries start with no
   coin; stock flow otherwise — no bypassing the game's own screens).
3. Defaults on a fresh launch match the README.
4. Controls in SNES positions (B bottom, A right, Y left, X top), plus
   Start/Select roles; second player where the game has one, docked.
5. Every comfort setting exercised in live play, including whether it
   applies live or restarts the game — and the README must say which.
6. Pause behaviour as documented for that entry (an MRA patch may freeze
   the image while music keeps playing; that limit is stated, not hidden).
7. Neighbouring systems after a fix: audio, other pads, other variants.
   A fix that breaks a neighbour is not done.
8. Relaunch: persistent settings persist; non-persistent ones (Start
   Stage/Loop where designed that way) reset.

## Recording results

- `testing.simulation`, `testing.hardware`, and `testing.pending` in the
  manifest, in plain words with counts where they exist
  (e.g. "407,449 checks, 0 failures").
- Anything not tested goes in `pending`, and the entry status stays
  `hardware-retest` until the pending list is empty or explicitly waived
  in the README with the gap disclosed.
- Release notes claim only the tested list. A brief "works" from a tester
  covers only what that tester actually ran.
