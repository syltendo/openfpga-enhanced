# Validation

`tools/validate.py` is a dependency-free Python 3 script (standard library
only) so it runs anywhere, including in CI later.

```
python3 tools/validate.py              # check the whole repo
python3 tools/validate.py --release    # also fail on unpublished entries
```

## What it checks now

- **No ROMs, ever:** rejects `.rom/.zip/.7z/.bin/.sav/.srm/.nvram` files
  and any `common/`, `Cores/`, `Platforms/`, or `Settings/` path under an
  entry's `files/`.
- **Manifest sanity:** required fields present, `status`/`type`/
  `publication.state` from the allowed sets, `rom_included` is `false`,
  folder matches `id`. A `planned` entry is design-only: it must have
  empty `install_files` (and warns so it is never mistaken for a
  shippable entry), while every other status must list at least one
  install file.
- **Install files:** each listed file exists under `files/`, destination
  matches its SD path, every install file lives in an `_enhanced/`
  folder (never `_alternatives/` or `_extras/`), MRAs sit beside their
  instance JSON (never in `common/`), and no two entries install
  different bytes to one path.
- **JSON:** parses; Interact presets are minified (single line) and under
  a size ceiling — tab-indented presets around 7.5 KB have broken
  PocketOS, so the checker warns well before that.
- **MRA:** well-formed XML, `<name>`/`<setname>`/`<rbf>` present, patch
  offsets are hex, patch data is hex bytes.
- **Publication gate:** `--release` fails while any included entry is
  `unpublished` or not yet sent upstream where the manifest says that
  matters, so a private scaffold cannot become a release by accident.

## Ideas for later (not implemented)

- Full JSON-Schema validation against `schemas/manifest.schema.json`
  (needs a `jsonschema` dependency or a vendored mini-validator).
- Interact variable checks: unique ids, names/options within PocketOS
  length limits, `defaultval` in range, masks do not overlap between
  variables that share an address.
- DIP coverage: every DIP bit the core consumes is covered by a real
  setting before a grey "Default" entry may be removed.
- MRA assembly smoke test in CI using a synthetic dummy set (never a real
  ROM set) to prove the recipe parses end to end.
- Collection index generation: build the entry table and a machine-
  readable `collection.json` from the manifests, so the README table can
  never drift from the data.
- Zip builder with the collision and zero-ROM rules from
  [release-layout.md](release-layout.md) enforced at packaging time.
