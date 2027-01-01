#!/usr/bin/env python3
"""Validate the openFPGA Enhanced collection. Standard library only.

Usage:
    python3 tools/validate.py            # check the whole repo
    python3 tools/validate.py --release  # also fail on unpublished entries

Checks: no ROM-like files, no common/Cores/Platforms/Settings payloads,
manifest sanity, install_files exist and match SD paths, every install
file under an _enhanced/ folder (never _alternatives/ or _extras/), no
destination collisions between entries, JSON parses, Interact presets
minified and small, MRA XML well-formed with hex patches.
"""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROM_SUFFIXES = {".rom", ".zip", ".7z", ".bin", ".sav", ".srm", ".nvram"}
FORBIDDEN_PARTS = {"common", "Cores", "Platforms", "Settings"}
PRESET_WARN_BYTES = 6000
REQUIRED = ["schema_version", "id", "title", "display_name", "type", "status",
            "publication", "game", "core", "requires", "features",
            "known_issues", "install_files", "testing", "credits",
            "provenance", "license"]
errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def check_no_roms():
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix.lower() in ROM_SUFFIXES:
            err(f"ROM-like file must never be committed: {path.relative_to(ROOT)}")


def check_entry(entry_dir, destinations, release):
    rel = entry_dir.relative_to(ROOT)
    manifest_path = entry_dir / "manifest.json"
    if not (entry_dir / "README.md").exists():
        err(f"{rel}: missing README.md")
    if not manifest_path.exists():
        err(f"{rel}: missing manifest.json")
        return
    try:
        m = json.loads(manifest_path.read_text())
    except json.JSONDecodeError as e:
        err(f"{rel}: manifest.json does not parse: {e}")
        return
    for field in REQUIRED:
        if field not in m:
            err(f"{rel}: manifest missing '{field}'")
    if m.get("type") not in ("enhanced-mra", "qol-json", "hybrid"):
        err(f"{rel}: bad type {m.get('type')!r}")
    if m.get("status") not in ("planned", "draft", "hardware-retest", "stable", "archived"):
        err(f"{rel}: bad status {m.get('status')!r}")
    pub = m.get("publication", {})
    if pub.get("state") not in ("unpublished", "published"):
        err(f"{rel}: bad publication.state {pub.get('state')!r}")
    if release and pub.get("state") != "published":
        err(f"{rel}: unpublished entry in release check "
            f"(sent_upstream={pub.get('sent_upstream')})")
    expected_id = f"{entry_dir.parent.name}/{entry_dir.name}"
    if m.get("id") != expected_id:
        err(f"{rel}: manifest id {m.get('id')!r} != folder {expected_id!r}")
    if m.get("build", {}).get("rom_included") is not False and "build" in m:
        err(f"{rel}: build.rom_included must be false")

    if m.get("status") == "planned":
        if m.get("install_files"):
            err(f"{rel}: planned entry must have no install_files yet "
                f"(design only; move to draft when files exist)")
        else:
            warn(f"{rel}: planned entry, design only, no install files")
    elif not m.get("install_files"):
        err(f"{rel}: non-planned entry must list at least one install file")

    listed = set()
    for item in m.get("install_files", []):
        source, dest, kind = item.get("source"), item.get("destination"), item.get("kind")
        if source != dest:
            warn(f"{rel}: source != destination for {source!r} (allowed, but unusual)")
        parts = Path(dest).parts
        if "_enhanced" not in parts:
            err(f"{rel}: install file must live in an _enhanced/ folder "
                f"(not _alternatives/ or _extras/): {dest}")
        if {"_alternatives", "_extras"} & set(parts):
            err(f"{rel}: _alternatives/_extras folder is not the "
                f"Enhanced convention: {dest}")
        if FORBIDDEN_PARTS & set(parts):
            err(f"{rel}: destination in forbidden tree: {dest}")
        if kind == "mra" and "common" in parts:
            err(f"{rel}: MRA must sit beside its instance, never in common/: {dest}")
        path = entry_dir / "files" / source
        listed.add(source)
        if not path.exists():
            err(f"{rel}: install file missing: files/{source}")
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if dest in destinations and destinations[dest] != digest:
            err(f"destination collision with different bytes: {dest}")
        destinations[dest] = digest
        if kind in ("instance", "interact-preset", "input-preset"):
            check_json(path, rel, preset=kind != "instance")
        if kind == "mra":
            check_mra(path, rel)

    files_dir = entry_dir / "files"
    if files_dir.exists():
        for path in files_dir.rglob("*"):
            if path.is_file():
                sd_path = path.relative_to(files_dir).as_posix()
                if FORBIDDEN_PARTS & set(Path(sd_path).parts):
                    err(f"{rel}: forbidden tree under files/: {sd_path}")
                if "_enhanced" not in Path(sd_path).parts:
                    err(f"{rel}: file under files/ outside _enhanced/: {sd_path}")
                if sd_path not in listed:
                    err(f"{rel}: file under files/ not listed in manifest: {sd_path}")


def check_json(path, rel, preset):
    text = path.read_text()
    try:
        json.loads(text)
    except json.JSONDecodeError as e:
        err(f"{rel}: {path.name} does not parse: {e}")
        return
    if preset:
        if "\n" in text.strip():
            err(f"{rel}: preset JSON must be minified (single line): {path.name}")
        if len(text.encode()) > PRESET_WARN_BYTES:
            warn(f"{rel}: preset is {len(text.encode())} B; large presets "
                 f"have broken PocketOS before: {path.name}")


def check_mra(path, rel):
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        err(f"{rel}: MRA is not well-formed XML: {e}")
        return
    for tag in ("name", "setname", "rbf"):
        if root.find(tag) is None:
            err(f"{rel}: MRA missing <{tag}>")
    for patch in root.iter("patch"):
        offset = patch.get("offset", "")
        if not re.fullmatch(r"0x[0-9a-fA-F]+", offset):
            err(f"{rel}: patch offset not hex: {offset!r}")
        data = (patch.text or "").strip()
        if data and not re.fullmatch(r"[0-9a-fA-F ]+", data):
            err(f"{rel}: patch data not hex bytes at {offset}")


def main():
    release = "--release" in sys.argv[1:]
    check_no_roms()
    destinations = {}
    games = ROOT / "games"
    entries = sorted(p for p in games.glob("*/*") if p.is_dir()) if games.exists() else []
    if not entries:
        warn("no entries under games/")
    for entry in entries:
        check_entry(entry, destinations, release)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"{len(entries)} entr{'y' if len(entries)==1 else 'ies'}, "
          f"{len(destinations)} install file(s), "
          f"{len(warnings)} warning(s), {len(errors)} error(s)"
          + (" [release check]" if release else ""))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
