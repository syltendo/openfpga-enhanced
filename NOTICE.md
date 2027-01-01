# Notice — what is whose

This repository is a fan-made collection of configuration and patch
descriptions for arcade cores on the Analogue Pocket. It ships no ROMs, no
cores, and no bitstreams.

## My original work — MIT

The JSON instance/preset files, validation and packaging scripts,
templates, manifests, and documentation that I wrote are licensed under
the MIT License in [LICENSE](LICENSE). Copyright (c) 2027 Sylvain Joly
(syltendo).

## MRA files and patch data

An Enhanced MRA in this collection is a build recipe: it names the parts
of a ROM set you already own (by filename and CRC) and lists small
`<patch>` byte changes that add the comfort features. The MRA contains no
game ROM data beyond those patch bytes.

- I claim no rights in the underlying game program. To the extent any
  patch byte sequence is a derivative of the original program, rights in
  it remain with the original rights holders; the patches are provided
  for interoperability with a copy you legally own.
- Where an MRA's structure is derived from an upstream author's MRA (for
  example a Jotego MRA), that provenance is recorded in the entry's
  `manifest.json` under `provenance`, and the upstream license applies to
  the derived parts. **Before any entry is published, its provenance and
  license line must be confirmed** — see
  [docs/licensing-and-credits.md](docs/licensing-and-credits.md).

## Upstream cores — not included, their licenses apply

Entries run on cores written by other people. Those cores are not in this
repository and must be installed from their authors. In particular,
Jotego's cores (such as `jttwin16`, `jtgng`, and `jtcps1`) are
GPL-licensed work by Jotego and contributors, and bazset's `Xexex` core
is bazset's work; nothing here relicenses them, and no core code or bitstream
is redistributed. Each entry credits its core author in its README and
manifest.

## Games and trademarks

Game titles (for example Gradius, Vulcan Venture, Ghosts'n Goblins,
Ghouls'n Ghosts, Makaimura, Daimakaimura, and Xexex), publisher names
(for example Konami and Capcom), "Analogue Pocket", and core author names are
trademarks or names of their respective owners. They are used here only to
identify which game and core an entry is for. This project is not
affiliated with, sponsored by, or endorsed by Analogue, Jotego, bazset,
Konami, Capcom, or any other publisher or core author.

## Your ROMs

You must supply your own legally obtained ROM sets. Do not open issues or
pull requests containing ROMs, ROM sets, or built `.rom` files; they will
be removed.
