#!/usr/bin/env python3
"""Translate the status-screen BG3 labels ``ナカマ`` / ``ステイタス``.

The labels are not data: the status screens store their kana tile codes as
hard-coded immediates in bank ``$03``:

  * ``$03:8CD1`` - ``ナカマ`` -> ``$7E:3404`` (character detail screen);
  * ``$03:8B5B`` - ``ステイタス`` -> ``$7E:3284`` (party list screen);
  * ``$03:8D37`` - ``ステイタス`` -> ``$7E:3484`` (character detail screen).

Each sequence is 3 or 5 pairs of ``LDA #$20xx : STA $7Exxxx`` (7 bytes per
character).  This tool replaces each sequence with a ``JSL`` into a small
wrapper in free bank ``$2C`` space; the wrapper writes the translated label at
the same tilemap address using the existing 8x8 Latin tile page (tile code =
``ASCII - 0x1F``, attribute ``$20``).  The remaining bytes of the original
sequence become ``NOP`` so the surrounding code is untouched.

The Latin glyphs already exist in that page (the original screen uses
``EXP.``/``NEXT``/``MAG.``/``EQUIPMENTS``), so no new graphics are needed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

LIB_BANK = 0x2C
FREE_LIMIT = 0x164000         # exclusive end of the free bank-$2C area

# (file offset, original byte length, destination tilemap address,
#  wrapper file offset, label key)
SITES = [
    (0x18CD1, 0x15, 0x7E3404, 0x163E00, "party"),
    (0x18B5B, 0x23, 0x7E3284, 0x163E40, "status"),
    (0x18D37, 0x23, 0x7E3484, 0x163E80, "status"),
]

# The character-detail screen fills the remainder of the ステイタス row with
# six leader dots starting at $7E:348E.  A six-character STATUS needs that
# cell, so the dot loop's X seed moves from $048E to $0490.
DOT_SEED_SITE = 0x18D66
DOT_SEED_ORIG = bytes.fromhex("a28e04")

# The exact bytes each site must hold before patching.
EXPECTED = {
    0x18CD1: bytes.fromhex("a9b5208f04347ea996208f06347ea9c9208f08347e"),
    0x18B5B: bytes.fromhex(
        "a9a4208f84327ea9b1208f86327ea98f208f88327ea9aa208f8a327e"
        "a9a4208f8c327e"),
    0x18D37: bytes.fromhex(
        "a9a4208f84347ea9b1208f86347ea98f208f88347ea9aa208f8a347e"
        "a9a4208f8c347e"),
}


def tile_code(ch: str) -> int:
    if not ("A" <= ch <= "Z"):
        raise SystemExit(f"unsupported label character {ch!r} (A-Z only)")
    return ord(ch) - 0x1F


def build_wrapper(text: str, dest: int) -> bytes:
    code = bytearray()
    code += bytes.fromhex("08c220")            # PHP REP #$20
    for i, ch in enumerate(text):
        code += bytes([0xA9, tile_code(ch), 0x20])        # LDA #$20xx
        code += bytes([0x8F]) + (dest + i * 2).to_bytes(3, "little")  # STA long
    code += bytes.fromhex("286b")              # PLP RTL
    return bytes(code)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rom", required=True, type=Path)
    ap.add_argument("--labels", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--report", type=Path)
    args = ap.parse_args()

    rom = bytearray(args.rom.read_bytes())
    cfg = json.loads(args.labels.read_text(encoding="utf-8"))
    texts = {key: cfg[key].upper() for key in ("party", "status")}
    for key, text in texts.items():
        if not text:
            raise SystemExit(f"empty label {key!r}")

    wrappers: list[tuple[int, bytes]] = []
    for site, size, dest, wrap_off, key in SITES:
        text = texts[key]
        wrapper = build_wrapper(text, dest)
        if len(wrapper) > (FREE_LIMIT - wrap_off):
            raise SystemExit(f"wrapper for {key!r} does not fit")
        wrappers.append((wrap_off, wrapper))

    # Check the original sites and the free area before touching anything.
    for site, size, dest, wrap_off, key in SITES:
        expected = EXPECTED[site]
        if len(expected) != size:
            raise SystemExit(f"internal size mismatch at {site:#x}")
        if rom[site:site + size] != expected:
            raise SystemExit(
                f"unexpected bytes at {site:#x}: "
                f"{rom[site:site + size].hex()}")
    for wrap_off, wrapper in wrappers:
        if any(rom[wrap_off:wrap_off + len(wrapper)]):
            raise SystemExit(f"wrapper area at {wrap_off:#x} is not free")

    status_len = len(texts["status"])
    shift_dots = status_len > 5
    if shift_dots:
        if rom[DOT_SEED_SITE:DOT_SEED_SITE + len(DOT_SEED_ORIG)] != DOT_SEED_ORIG:
            raise SystemExit(
                f"unexpected dot seed at {DOT_SEED_SITE:#x}: "
                f"{rom[DOT_SEED_SITE:DOT_SEED_SITE + len(DOT_SEED_ORIG)].hex()}")

    for site, size, dest, wrap_off, key in SITES:
        addr = 0x8000 + (wrap_off - (LIB_BANK * 0x8000))
        rom[site:site + size] = (
            bytes([0x22]) + addr.to_bytes(2, "little") + bytes([LIB_BANK])
            + b"\xEA" * (size - 4))
    for wrap_off, wrapper in wrappers:
        rom[wrap_off:wrap_off + len(wrapper)] = wrapper
    if shift_dots:
        seed = 0x048E + (status_len - 5) * 2
        rom[DOT_SEED_SITE:DOT_SEED_SITE + len(DOT_SEED_ORIG)] = (
            bytes([0xA2, seed & 0xFF, seed >> 8]))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(rom)
    report = {
        "input": str(args.rom),
        "output": str(args.out),
        "input_sha256": sha256(args.rom.read_bytes()),
        "output_sha256": sha256(rom),
        "labels": texts,
        "dot_seed": f"0x{0x048E + (status_len - 5) * 2:04x}" if shift_dots else None,
        "sites": [
            {"file": f"0x{site:06x}", "size": size, "dest": f"0x{dest:06x}",
             "wrapper": f"0x{wrap_off:06x}"}
            for site, size, dest, wrap_off, _ in SITES
        ],
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n",
                               encoding="utf-8")
    print(json.dumps({"output": report["output"],
                      "output_sha256": report["output_sha256"]}, indent=2))


if __name__ == "__main__":
    main()
