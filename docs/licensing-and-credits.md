# Licensing and credits

Short version: my original JSON, scripts, and docs are MIT; upstream cores
stay under their authors' licenses (Jotego's cores are GPL); game programs
and trademarks stay with their owners; patches are small byte changes
provided for use with a copy you own. [NOTICE.md](../NOTICE.md) is the
authoritative summary shipped in every release.

## Why MIT for the original work

The value here is curation and comfort settings, not lock-in. MIT lets
core authors adopt a menu layout or preset wholesale, lets other
collections mirror entries, and keeps attribution simple. A copyleft
license on JSON presets would mostly create friction with the GPL cores
they configure, without protecting anything that needs protecting.

## The three layers, kept separate

1. **Original work (MIT).** Instance/preset JSON I authored, manifests,
   docs, templates, and tools.
2. **MRA files and patch data (provenance per entry).** An MRA names ROM
   parts by filename/CRC and lists patch bytes. Two questions must be
   answered per entry before publishing, and recorded in
   `manifest.provenance`:
   - Was the MRA structure derived from an upstream author's MRA? If so,
     that part may carry the upstream license (for Jotego material, GPL),
     and the entry must comply — which can mean licensing the MRA file
     itself under GPL while the surrounding JSON/docs stay MIT. Mixed
     licensing per file is fine; pretending it is all MIT is not.
   - Patch bytes are modifications of the game program. I claim no rights
     in the underlying program; patches are for interoperability with a
     legally owned copy.
3. **Upstream cores and games (not included).** No core code, bitstreams,
   ROMs, platform files, or artwork ship here, so no upstream license is
   triggered by redistribution — because there is none. Credits are
   given anyway, core author first, in every entry.

## Trademarks and affiliation

Game titles, publisher names, "Analogue Pocket", and author names are
used nominatively to say what an entry is for. The collection name avoids
leading with any of them. Nothing here implies endorsement by Analogue,
Jotego, Konami, or any other owner.

## Pre-publish checklist (licensing)

- [ ] Every entry's `provenance` confirmed, especially MRA derivation.
- [ ] If an MRA is GPL-derived, its file header/manifest line says so and
      the corresponding source obligation is satisfied by the MRA itself
      being the source form.
- [ ] Credits name the core author and any preset/menu origin.
- [ ] No ROM, set, artwork, or platform image anywhere in the zip
      (validator-enforced).
- [ ] README/NOTICE scope notes still match what actually ships.
