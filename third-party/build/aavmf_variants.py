#!/usr/bin/env python3
"""Per-OEM variants of the ArmVirtQemu firmware (edk2-aarch64-code.fd) for Windows on ARM guests.

Windows builds HKLM\\HARDWARE\\DESCRIPTION\\System\\SystemBiosVersion from three
firmware identities; the third one is the EFI System Table's FirmwareVendor and
FirmwareRevision, which ArmVirtQemu hard-codes as "EDK II" / 0x10000 -- every
WoA guest showed "EDK II - 10000", a stock-EDK2 marker no retail Snapdragon
laptop has. The firmware also builds two ACPI tables itself, with EDK2's
defaults in the header: the XSDT (creator "    " rev 0x01000013) and the BGRT
boot-logo table (OEM "INTEL " / "EDK2    " rev 2, creator "    " rev 0x01000013).

This script writes one code image per variant, edk2-aarch64-code-<variant>.fd,
with:
  * FirmwareVendor / FirmwareRevision of the variant (the values the retail
    machines report, see VARIANTS);
  * BGRT OEM ID / OEM Table ID / OEM revision / Creator ID / Creator revision
    and the XSDT Creator ID / Creator revision equal to the ACPI tables QEMU
    builds for the same machines (pkg/profile/machines_woa.go: "QCOM  ",
    "QCOMEDK2", 1, creator "QCOM" 1), so every table header agrees.
The application picks the variant that matches the machine it presents
(profile FirmwareVariant / pkg/hypervisor armFirmwareVariant) and falls back to
the generic image when the file is missing.

The edits are made to the AArch64 code of three DXE drivers inside the
LZMA-compressed DXE volume, which is then recompressed in place
(ovmf_variants.DxeVolume):
  * BdsDxe: gST->FirmwareVendor = AllocateRuntimeCopyPool(StrSize(L"EDK II"), ...)
    -- a longer vendor string is placed in the zero tail of .text and the
    ADRP/ADD pair that addresses the string is re-pointed;
    gST->FirmwareRevision = 0x10000 ("mov w1, #0x10000") -- replaced by a
    MOVZ or by an LDR of a literal placed in the same tail;
  * BootGraphicsResourceTableDxe: the OEM ID string is replaced in place; the
    constants for the other header fields (MOV/MOVK sequences) are rewritten;
  * AcpiTableDxe: the XSDT creator constants are rewritten.
Every edit is matched against the exact stock instruction sequence and must be
unique; on any mismatch the script stops (different edk2 build: update the
patterns). Data placed in a .text tail is checked against every PC-relative
reference and DIR64 relocation of the module, so it cannot overlap data the
module uses. FFS files in this build carry no data checksum (FFS_FIXED_CHECKSUM),
so in-place edits keep the volume valid.

Only the first 2 MiB of the 64 MiB code image are used (the rest is zero
padding). Variants are written trimmed to the used size; the application
zero-pads a copy to the pflash size before starting QEMU (a full-size input
can be kept with --full).

Usage:
  aavmf_variants.py <edk2-aarch64-code.fd> [outdir] [--variant NAME ...] [--full]
  aavmf_variants.py <edk2-aarch64-code.fd> [outdir] --check   # variants exist and match
  aavmf_variants.py --list
  aavmf_variants.py --inspect <image.fd>                     # what an image reports
The input must be the generic (branded, see rebrand_hypervisor.py) image; the
output for a given input is byte-for-byte reproducible.
"""
from __future__ import annotations

import argparse
import hashlib
import struct
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ovmf_variants import DxeVolume  # noqa: E402

# Header identity of the ACPI tables the firmware builds itself; equal to what
# QEMU writes for every WoA catalog machine (machines_woa.go ACPIOEMID /
# ACPIOEMTableID / ACPICreatorID; OEM and creator revision 1).
ACPI_DEFAULT = ("QCOM  ", "QCOMEDK2", 1, "QCOM", 1)


@dataclass(frozen=True)
class Variant:
    vendor: str  # EFI_SYSTEM_TABLE.FirmwareVendor
    revision: int  # EFI_SYSTEM_TABLE.FirmwareRevision
    machines: tuple[str, ...]  # machines_woa.go keys that use it
    source: str  # where the values come from
    acpi: tuple[str, str, int, str, int] = field(default=ACPI_DEFAULT)


# Windows shows the pair as "<vendor> - <revision in hex>". Values from public
# boot logs / system reports of the retail machines ("efi: EFI v2.x by <vendor>",
# SystemBiosVersion); see scripts/qemu/README.md "aarch64 固件变体".
VARIANTS: dict[str, Variant] = {
    "msft": Variant("MSFT", 0x00010000, ("ms-surface-laptop-7-13", "ms-surface-pro-11"),
                    'Surface UEFI: SystemBiosVersion "MSFT - 10000"'),
    "lenovo-n42": Variant("Lenovo", 0x00002180, ("lenovo-thinkpad-t14s-gen6-qc",),
                          'ThinkPad T14s Gen 6 (efi: by Lenovo); ThinkPad revision = BIOS version '
                          '(N42ET88W (2.18 ) -> 2180, as "Lenovo - 1380" for 1.38)'),
    "insyde-nhcn": Variant("INSYDE Corp.", 0x000001AE, ("lenovo-yoga-slim-7x-14q8x9",),
                           'Yoga Slim 7x (efi: by INSYDE Corp.); Lenovo consumer Insyde revision = '
                           'build x10 (NHCN43WW -> 430, as 5HCN30WW -> "INSYDE Corp. - 12C")'),
    "insyde-nncn": Variant("INSYDE Corp.", 0x000000FA, ("lenovo-ideapad-slim-5-14q8x9",),
                           "IdeaPad Slim 5 (Insyde, same scheme: NNCN25WW -> 250)"),
    "qcom": Variant("Qualcomm Technologies, Inc.", 0x00010000, ("dell-xps-13-9345",),
                    "XPS 13 9345 / Latitude 7455 (efi: by Qualcomm Technologies, Inc.); "
                    "revision: EDK2-based Qualcomm UEFI default"),
    "insyde-hp": Variant("INSYDE Corp.", 0x10000001, ("hp-omnibook-x-14-fe0",),
                         'OmniBook X 14 (efi: by INSYDE Corp.); HP Insyde revision "10000001"'),
    "insyde-acer": Variant("INSYDE Corp.", 0x54445105, ("acer-swift-14-ai-sf14-11",),
                           'Acer Insyde: "54445114" for V1.14 -> V1.05'),
    "insyde-asus": Variant("INSYDE Corp.", 0x00000000, ("asus-vivobook-s15-s5507qa",),
                           'Vivobook S15 S5507QA: BiosBIOSVersion {_ASUS_ - 8380, S5507QAD.367, '
                           '"INSYDE Corp. - 0"} (github.com/docker/for-win/issues/15030); SMBIOS type 0 '
                           'vendor "Insyde" (linux-hardware.org probe 4a7aecfbf4). Catalog revision 2 on'),
    # Galaxy Book4 Edge; also Vivobook S15 environments created before catalog
    # revision 2 (their snapshot names "ami", their SMBIOS vendor is AMI)
    "ami": Variant("American Megatrends", 0x0005001A, ("samsung-galaxy-book4-edge-14",),
                   'AMI Aptio V ("American Megatrends - 5001A"), matching the AMI SMBIOS BIOS vendor '
                   "of these catalog machines"),
}

STOCK_VENDOR = "EDK II"
STOCK_REVISION = 0x00010000
NOP = 0xD503201F
CODE_ALIGN = 0x10000  # trimmed images end on a 64 KiB boundary


class PatchError(RuntimeError):
    pass


# ---------------------------------------------------------------- volume / PE


def _sections(d: bytes | bytearray, start: int, end: int):
    off = start
    while off + 4 <= end:
        sz = int.from_bytes(d[off : off + 3], "little")
        typ, hdr = d[off + 3], 4
        if sz == 0xFFFFFF:
            sz, hdr = struct.unpack_from("<I", d, off + 4)[0], 8
        if sz < 4:
            break
        yield off, sz, typ, hdr
        off = (off + sz + 3) & ~3


def _fv_files(d: bytes | bytearray, base: int):
    if d[base + 40 : base + 44] != b"_FVH":
        raise PatchError(f"no firmware volume at {base:#x}")
    flen = struct.unpack_from("<Q", d, base + 32)[0]
    hlen = struct.unpack_from("<H", d, base + 48)[0]
    ext_off = struct.unpack_from("<H", d, base + 52)[0]
    off = base + hlen
    if ext_off:
        off = base + ext_off + struct.unpack_from("<I", d, base + ext_off + 16)[0]
    off = (off + 7) & ~7
    end = base + flen
    while off + 24 <= end:
        if d[off : off + 16] == b"\xff" * 16:
            break
        sz, attr, hdr = int.from_bytes(d[off + 20 : off + 23], "little"), d[off + 19], 24
        if sz == 0xFFFFFF or attr & 1:
            sz, hdr = struct.unpack_from("<Q", d, off + 24)[0], 32
        yield off, sz, hdr
        off = (off + sz + 7) & ~7


def find_module(dec: bytes | bytearray, name: str) -> int:
    """Offset of the PE32 image of the DXE driver whose UI section is `name`."""
    found = []
    for so, ss, st, sh in _sections(dec, 0, len(dec)):
        if st != 0x17:  # EFI_SECTION_FIRMWARE_VOLUME_IMAGE
            continue
        for fo, fs, fh in _fv_files(dec, so + sh):
            ui, pe = None, None
            for o, s, t, h in _sections(dec, fo + fh, fo + fs):
                if t == 0x15:
                    ui = bytes(dec[o + h : o + s]).decode("utf-16-le").rstrip("\0")
                elif t == 0x10:
                    pe = o + h
            if ui == name and pe is not None:
                if dec[fo + 19] & 0x40 or dec[fo + 17] != 0xAA:
                    raise PatchError(f"{name}: FFS file has a data checksum; in-place edits need it updated")
                found.append(pe)
    if len(found) != 1:
        raise PatchError(f"{name}: expected one PE32 image, found {len(found)}")
    return found[0]


@dataclass
class PeSection:
    name: str
    va: int
    size: int  # bytes loaded from the file (EDK2 PeCoffLoader: min(VirtualSize, SizeOfRawData))
    raw: int


class PeImage:
    """A PE32+ image inside the decompressed volume, addressed by RVA."""

    def __init__(self, buf: bytearray, off: int, name: str):
        self.buf, self.off, self.name = buf, off, name
        if buf[off : off + 2] != b"MZ":
            raise PatchError(f"{name}: not a PE image")
        pe = off + struct.unpack_from("<I", buf, off + 0x3C)[0]
        if buf[pe : pe + 4] != b"PE\0\0" or struct.unpack_from("<H", buf, pe + 4)[0] != 0xAA64:
            raise PatchError(f"{name}: not an AArch64 PE image")
        nsec, optsz = struct.unpack_from("<H", buf, pe + 6)[0], struct.unpack_from("<H", buf, pe + 20)[0]
        opt = pe + 24
        if struct.unpack_from("<H", buf, opt)[0] != 0x20B:
            raise PatchError(f"{name}: not PE32+")
        self.image_base = struct.unpack_from("<Q", buf, opt + 24)[0]
        nrva = struct.unpack_from("<I", buf, opt + 108)[0]
        self.reloc_dir = struct.unpack_from("<II", buf, opt + 112 + 5 * 8) if nrva > 5 else (0, 0)
        self.sections: list[PeSection] = []
        for i in range(nsec):
            s = opt + optsz + 40 * i
            nm = bytes(buf[s : s + 8]).rstrip(b"\0").decode("ascii", "replace")
            vsz, va, rsz, rptr = struct.unpack_from("<IIII", buf, s + 8)
            size = rsz if vsz == 0 or vsz > rsz else vsz
            self.sections.append(PeSection(nm, va, size, rptr))
        self.text = self.section(".text")

    def section(self, name: str) -> PeSection:
        for s in self.sections:
            if s.name == name:
                return s
        raise PatchError(f"{self.name}: no {name} section")

    def where(self, rva: int) -> int:
        for s in self.sections:
            if s.va <= rva < s.va + s.size:
                return self.off + s.raw + (rva - s.va)
        raise PatchError(f"{self.name}: RVA {rva:#x} is not file-backed")

    def u32(self, rva: int) -> int:
        return struct.unpack_from("<I", self.buf, self.where(rva))[0]

    def put32(self, rva: int, v: int) -> None:
        struct.pack_into("<I", self.buf, self.where(rva), v)

    def put(self, rva: int, data: bytes) -> None:
        o = self.where(rva)
        self.where(rva + len(data) - 1)
        self.buf[o : o + len(data)] = data

    def get(self, rva: int, n: int) -> bytes:
        o = self.where(rva)
        return bytes(self.buf[o : o + n])

    def insns(self):
        t = self.text
        for rva in range(t.va, t.va + t.size, 4):
            yield rva, self.u32(rva)

    def find_bytes(self, data: bytes) -> list[int]:
        out = []
        for s in self.sections:
            lo = self.off + s.raw
            blob = bytes(self.buf[lo : lo + s.size])
            p = blob.find(data)
            while p >= 0:
                out.append(s.va + p)
                p = blob.find(data, p + 1)
        return out

    # ----- what the module references (for placing new data safely)

    def referenced(self) -> set[int]:
        """RVAs the module addresses: ADR, LDR (literal), ADRP + ADD/LDR/STR, DIR64 relocations."""
        refs: set[int] = set()
        code = list(self.insns())
        for i, (pc, w) in enumerate(code):
            if (w & 0x9F000000) == 0x10000000:  # ADR
                refs.add(pc + _adr_imm(w))
            elif (w & 0x3B000000) == 0x18000000:  # LDR (literal)
                refs.add(pc + _sext((w >> 5) & 0x7FFFF, 19) * 4)
            elif (w & 0x9F000000) == 0x90000000:  # ADRP
                rd, page = w & 31, (pc & ~0xFFF) + (_adr_imm(w) << 12)
                for _, w2 in code[i + 1 : i + 33]:
                    if (w2 >> 5) & 31 != rd:
                        continue
                    if (w2 & 0x7F800000) == 0x11000000:  # ADD (immediate)
                        refs.add(page + (((w2 >> 10) & 0xFFF) << (12 if w2 & (1 << 22) else 0)))
                    elif (w2 & 0x3B000000) == 0x39000000:  # LDR/STR (unsigned offset)
                        refs.add(page + (((w2 >> 10) & 0xFFF) << (w2 >> 30)))
        rva, size = self.reloc_dir
        end = rva + size
        while rva and rva + 8 <= end:
            page, blk = struct.unpack_from("<II", self.buf, self.where(rva))
            if blk < 8:
                break
            for k in range(8, blk, 2):
                e = struct.unpack_from("<H", self.buf, self.where(rva + k))[0]
                if e >> 12 == 10:  # IMAGE_REL_BASED_DIR64
                    v = struct.unpack_from("<Q", self.buf, self.where(page + (e & 0xFFF)))[0]
                    refs.add(v - self.image_base)
            rva += blk
        return refs


class Tail:
    """Free space at the end of .text for new constants (allocated from the top)."""

    def __init__(self, img: PeImage):
        t = img.text
        lo = img.off + t.raw
        blob = bytes(img.buf[lo : lo + t.size])
        used = len(blob.rstrip(b"\0"))
        refs = [r for r in img.referenced() if t.va <= r < t.va + t.size]
        self.img = img
        self.floor = max([t.va + used] + [r + 1 for r in refs])  # nothing at or above is used
        self.top = t.va + t.size

    def alloc(self, data: bytes, align: int = 8) -> int:
        rva = (self.top - len(data)) & ~(align - 1)
        if rva < self.floor + 16:  # keep a gap to the module's own data
            raise PatchError(f"{self.img.name}: no room in .text for {len(data)} bytes")
        self.img.put(rva, data)
        self.top = rva
        return rva


# ---------------------------------------------------------------- AArch64 encodings


def _sext(v: int, bits: int) -> int:
    return v - (1 << bits) if v & (1 << (bits - 1)) else v


def _adr_imm(w: int) -> int:
    return _sext((((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 3), 21)


def enc_adrp(rd: int, pc: int, target: int) -> int:
    imm = ((target & ~0xFFF) - (pc & ~0xFFF)) >> 12
    if not -(1 << 20) <= imm < (1 << 20):
        raise PatchError("ADRP target out of range")
    imm &= (1 << 21) - 1
    return 0x90000000 | ((imm & 3) << 29) | ((imm >> 2) << 5) | rd


def enc_ldr_lit(rt: int, pc: int, target: int, x64: bool) -> int:
    off = target - pc
    if off % 4 or not -(1 << 20) <= off < (1 << 20):
        raise PatchError("LDR literal out of range")
    return (0x58000000 if x64 else 0x18000000) | (((off >> 2) & 0x7FFFF) << 5) | rt


def enc_movz(rd: int, imm16: int, hw: int, x64: bool) -> int:
    return (0xD2800000 if x64 else 0x52800000) | (hw << 21) | (imm16 << 5) | rd


def enc_movk(rd: int, imm16: int, hw: int, x64: bool) -> int:
    return (0xF2800000 if x64 else 0x72800000) | (hw << 21) | (imm16 << 5) | rd


def str_imm(rt: int, rn: int, off: int, x64: bool) -> int:
    return (0xF9000000 if x64 else 0xB9000000) | ((off >> (3 if x64 else 2)) << 10) | (rn << 5) | rt


def emit_const(img: PeImage, tail: Tail, slots: list[int], rd: int, value: int, x64: bool) -> None:
    """Make `rd` hold `value` using the instruction slots of the stock MOV/MOVK
    sequence (in order); spare slots become NOPs. Values needing more halfwords
    than slots are loaded from a literal in the .text tail."""
    halves = [(value >> (16 * h)) & 0xFFFF for h in range(4 if x64 else 2)]
    nz = [h for h, v in enumerate(halves) if v] or [0]
    if len(nz) <= len(slots):
        seq = [enc_movz(rd, halves[nz[0]], nz[0], x64)] + [enc_movk(rd, halves[h], h, x64) for h in nz[1:]]
    else:
        lit = tail.alloc(struct.pack("<Q" if x64 else "<I", value), 8 if x64 else 4)
        seq = [enc_ldr_lit(rd, slots[0], lit, x64)]
    seq += [NOP] * (len(slots) - len(seq))
    for pc, w in zip(slots, seq):
        img.put32(pc, w)


def match_seq(img: PeImage, pattern: list[tuple[int, int]], window: int = 6) -> list[list[int]]:
    """All occurrences of `pattern` = [(word, mask), ...] where each element
    follows the previous one within `window` instructions. Returns the RVAs."""
    code = list(img.insns())
    hits = []
    for i, (pc, w) in enumerate(code):
        if (w & pattern[0][1]) != pattern[0][0]:
            continue
        at, j = [pc], i
        for word, mask in pattern[1:]:
            for k in range(j + 1, min(j + 1 + window, len(code))):
                if (code[k][1] & mask) == word:
                    at.append(code[k][0])
                    j = k
                    break
            else:
                break
        if len(at) == len(pattern):
            hits.append(at)
    return hits


def one(hits: list, what: str):
    if len(hits) != 1:
        raise PatchError(f"{what}: expected one match, found {len(hits)} (different edk2 build?)")
    return hits[0]


RD = 0xFFFFFFE0  # mask: any destination register
RT_RN = 0xFFFFFC00  # mask: any Rt / Rn (STR)


# ---------------------------------------------------------------- the three drivers


def vendor_ref(img: PeImage) -> tuple[int, int, int, int]:
    """(string RVA, ADRP RVA, ADD RVA, register) of the FirmwareVendor string."""
    out = []
    code = list(img.insns())
    for i, (pc, w) in enumerate(code):
        if (w & 0x9F000000) != 0x90000000:
            continue
        rd, page = w & 31, (pc & ~0xFFF) + (_adr_imm(w) << 12)
        for pc2, w2 in code[i + 1 : i + 9]:
            if (w2 & 0xFFC00000) == 0x91000000 and (w2 >> 5) & 31 == rd:
                tgt = page + ((w2 >> 10) & 0xFFF)
                out.append((tgt, pc, pc2, rd))
                break
    return out


def bds_patch(img: PeImage, tail: Tail, vendor: str, revision: int) -> None:
    stock = (STOCK_VENDOR + "\0").encode("utf-16-le")
    s_rva = one(img.find_bytes(stock), "BdsDxe FirmwareVendor string")
    adrp_pc, add_pc, rd = one([r[1:] for r in vendor_ref(img) if r[0] == s_rva], "BdsDxe FirmwareVendor ADRP/ADD")
    new = (vendor + "\0").encode("utf-16-le")
    if len(new) <= len(stock):
        img.put(s_rva, new.ljust(len(stock), b"\0"))
    else:
        rva = tail.alloc(new, 8)
        img.put32(adrp_pc, enc_adrp(rd, adrp_pc, rva))
        add = img.u32(add_pc)
        img.put32(add_pc, (add & ~(0xFFF << 10)) | ((rva & 0xFFF) << 10))
    # gST->FirmwareRevision = 0x10000: "mov wN, #0x10000" ... "str wN, [xM, #0x20]"
    mov, _ = one(
        [h for h in match_seq(img, [(enc_movz(0, 1, 1, False), RD), (str_imm(0, 0, 0x20, False), RT_RN)], 4)
         if img.u32(h[1]) & 31 == img.u32(h[0]) & 31],
        "BdsDxe FirmwareRevision",
    )
    emit_const(img, tail, [mov], img.u32(mov) & 31, revision, False)


ORR_X_2020 = 0xB203C3E0  # mov xN, #0x2020202020202020
ORR_W_2020 = 0x3203C3E0  # mov wN, #0x20202020


def creator_rev_slots(img: PeImage, what: str) -> tuple[list[int], int]:
    # "mov wN, #0x13 ; movk wN, #0x100, lsl #16" (0x01000013) ... "str wN, [xM, #0x20]"
    h = one(match_seq(img, [(enc_movz(0, 0x13, 0, False), RD), (enc_movk(0, 0x100, 1, False), RD),
                            (str_imm(0, 0, 0x20, False), RT_RN)], 4), what)
    return h[:2], img.u32(h[0]) & 31


def bgrt_patch(img: PeImage, tail: Tail, acpi: tuple[str, str, int, str, int]) -> None:
    oem_id, table_id, oem_rev, creator, creator_rev = acpi
    s = one(img.find_bytes(b"INTEL \0"), "BGRT OEM ID")
    img.put(s, oem_id.encode("ascii") + b"\0")
    # OEM Table ID "EDK2    ": mov xN, #0x2020202020202020 ; movk xN, #0x4445 ; movk xN, #0x324b, lsl #16
    h = one(match_seq(img, [(ORR_X_2020, RD), (enc_movk(0, 0x4445, 0, True), RD),
                            (enc_movk(0, 0x324B, 1, True), RD)], 4), "BGRT OEM Table ID")
    emit_const(img, tail, h, img.u32(h[0]) & 31, int.from_bytes(table_id.encode("ascii"), "little"), True)
    # OEM revision 2 + Creator ID "    " (one 64-bit store at +0x18)
    h = one(match_seq(img, [(enc_movz(0, 2, 0, True), RD), (enc_movk(0, 0x2020, 2, True), RD),
                            (enc_movk(0, 0x2020, 3, True), RD), (str_imm(0, 0, 0x18, True), RT_RN)], 6),
            "BGRT OEM revision / Creator ID")
    val = oem_rev | int.from_bytes(creator.encode("ascii"), "little") << 32
    emit_const(img, tail, h[:3], img.u32(h[0]) & 31, val, True)
    slots, rd = creator_rev_slots(img, "BGRT Creator revision")
    emit_const(img, tail, slots, rd, creator_rev, False)


def xsdt_patch(img: PeImage, tail: Tail, acpi: tuple[str, str, int, str, int]) -> None:
    _, _, _, creator, creator_rev = acpi
    # Creator ID "    ": mov wN, #0x20202020 ... str wN, [xM, #0x1c]
    h = one(match_seq(img, [(ORR_W_2020, RD), (str_imm(0, 0, 0x1C, False), RT_RN)], 4), "XSDT Creator ID")
    emit_const(img, tail, h[:1], img.u32(h[0]) & 31, int.from_bytes(creator.encode("ascii"), "little"), False)
    slots, rd = creator_rev_slots(img, "XSDT Creator revision")
    emit_const(img, tail, slots, rd, creator_rev, False)


# ---------------------------------------------------------------- inspect (reads the code back)


def _reg_value(img: PeImage, slots_from: int, rd: int, x64: bool, upto: int) -> int | None:
    """Value of `rd` built by MOVZ/MOVK/ORR/LDR-literal between slots_from and upto."""
    v = None
    for pc in range(slots_from, upto + 4, 4):
        w = img.u32(pc)
        if w & 31 != rd:
            continue
        if (w & 0x7F800000) == 0x52800000:  # MOVZ
            v = ((w >> 5) & 0xFFFF) << (16 * ((w >> 21) & 3))
        elif (w & 0x7F800000) == 0x72800000 and v is not None:  # MOVK
            hw = (w >> 21) & 3
            v = (v & ~(0xFFFF << (16 * hw))) | (((w >> 5) & 0xFFFF) << (16 * hw))
        elif (w & 0xBF000000) == 0x18000000:  # LDR literal
            lit = pc + _sext((w >> 5) & 0x7FFFF, 19) * 4
            v = int.from_bytes(img.get(lit, 8 if w >> 30 else 4), "little")
        elif w in (ORR_X_2020 | rd, ORR_W_2020 | rd):
            v = 0x2020202020202020 if x64 else 0x20202020
    return v


def _stores(img: PeImage, off: int, x64: bool) -> list[tuple[int, int]]:
    return [(pc, w & 31) for pc, w in img.insns() if (w & RT_RN) == str_imm(0, 0, off, x64)]


def _pairs(img: PeImage, a: tuple[int, bool], b: tuple[int, bool], gap: int) -> list[tuple[int, int, int, int]]:
    """(pcA, rtA, pcB, rtB): a store to +a followed within `gap` bytes by a store to +b."""
    sb = _stores(img, *b)
    return [(pa, ra, pb, rb) for pa, ra in _stores(img, *a) for pb, rb in sb if 0 < pb - pa <= gap]


def describe(data: bytes) -> dict[str, object]:
    """FirmwareVendor/Revision and ACPI header fields an image produces (read back from the code)."""
    vol = DxeVolume(data)
    dec = bytearray(vol.dec)
    out: dict[str, object] = {}

    bds = PeImage(dec, find_module(dec, "BdsDxe"), "BdsDxe")
    # gST->FirmwareVendor = AllocateRuntimeCopyPool(..., <string>)  (str x0, [xN, #0x18])
    # gST->FirmwareRevision = <revision>                            (str wN, [xM, #0x20])
    cands = []
    for st18, _, st20, rt in _pairs(bds, (0x18, True), (0x20, False), 0x40):
        refs = [r for r in vendor_ref(bds) if 0 < st18 - r[2] <= 0x30]
        rev = _reg_value(bds, st20 - 0x10, rt, False, st20 - 4)
        if len(refs) == 1 and rev is not None:
            cands.append((refs[0][0], rev))
    tgt, rev = one(cands, "BdsDxe FirmwareVendor / FirmwareRevision")
    out["FirmwareVendor"] = bds.get(tgt, 128).decode("utf-16-le", "replace").split("\0")[0]
    out["FirmwareRevision"] = rev

    bgrt = PeImage(dec, find_module(dec, "BootGraphicsResourceTableDxe"), "BootGraphicsResourceTableDxe")
    # CopyMem(Header.OemId, <string>, 6): "mov x2, #6" next to the ADRP/ADD that loads x1
    refs = [r for r in vendor_ref(bgrt) if r[3] == 1 and enc_movz(2, 6, 0, True) in
            [bgrt.u32(pc) for pc in range(r[1] - 8, r[2] + 12, 4)]]
    out["BGRT.OemId"] = bgrt.get(one(refs, "BGRT OEM ID")[0], 6).decode("ascii", "replace")
    st18, rd, st20, rt = one(_pairs(bgrt, (0x18, True), (0x20, False), 0x10), "BGRT header stores")
    bl = next(pc for pc in range(st18 - 4, st18 - 0x40, -4) if (bgrt.u32(pc) & 0xFC000000) == 0x94000000)
    tid = _reg_value(bgrt, bl - 0x18, 0, True, bl - 4)  # WriteUnaligned64(&OemTableId, x0)
    out["BGRT.OemTableId"] = (tid or 0).to_bytes(8, "little").decode("ascii", "replace")
    v = _reg_value(bgrt, st18 - 0x24, rd, True, st18 - 4) or 0
    out["BGRT.OemRevision"] = v & 0xFFFFFFFF
    out["BGRT.CreatorId"] = (v >> 32).to_bytes(4, "little").decode("ascii", "replace")
    out["BGRT.CreatorRevision"] = _reg_value(bgrt, st20 - 0x10, rt, False, st20 - 4)

    acpi = PeImage(dec, find_module(dec, "AcpiTableDxe"), "AcpiTableDxe")
    cands = []
    for pa, ra, pb, rb in _pairs(acpi, (0x1C, False), (0x20, False), 0x14):
        cid = _reg_value(acpi, pa - 0x10, ra, False, pa - 4)
        crev = _reg_value(acpi, pb - 0x10, rb, False, pb - 4)
        if cid is not None and crev is not None:
            cands.append((cid, crev))
    cid, crev = one(cands, "XSDT Creator ID / revision")
    out["XSDT.CreatorId"] = cid.to_bytes(4, "little").decode("ascii", "replace")
    out["XSDT.CreatorRevision"] = crev
    return out


# ---------------------------------------------------------------- driver


def used_size(data: bytes) -> int:
    n = len(data.rstrip(b"\0"))
    return (n + CODE_ALIGN - 1) // CODE_ALIGN * CODE_ALIGN


def build_variant(data: bytes, name: str, full: bool = False) -> bytes:
    v = VARIANTS[name]
    vol = DxeVolume(data)
    dec = bytearray(vol.dec)
    for mod, fn in (
        ("BdsDxe", lambda img, t: bds_patch(img, t, v.vendor, v.revision)),
        ("BootGraphicsResourceTableDxe", lambda img, t: bgrt_patch(img, t, v.acpi)),
        ("AcpiTableDxe", lambda img, t: xsdt_patch(img, t, v.acpi)),
    ):
        img = PeImage(dec, find_module(dec, mod), mod)
        fn(img, Tail(img))
    if len(dec) != len(vol.dec):
        raise PatchError("volume size changed")
    out = vol.pack(bytes(dec))
    got = describe(out)
    want = {
        "FirmwareVendor": v.vendor, "FirmwareRevision": v.revision,
        "BGRT.OemId": v.acpi[0], "BGRT.OemTableId": v.acpi[1], "BGRT.OemRevision": v.acpi[2],
        "BGRT.CreatorId": v.acpi[3], "BGRT.CreatorRevision": v.acpi[4],
        "XSDT.CreatorId": v.acpi[3], "XSDT.CreatorRevision": v.acpi[4],
    }
    if got != want:
        raise PatchError(f"{name}: read-back mismatch: {got} != {want}")
    if full:
        return out
    n = used_size(data)
    if out[n:].strip(b"\0"):
        raise PatchError("data beyond the trimmed size")
    return out[:n]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("image", nargs="?", help="generic edk2-aarch64-code.fd")
    ap.add_argument("outdir", nargs="?", help="output directory (default: next to the image)")
    ap.add_argument("--variant", action="append", choices=sorted(VARIANTS), help="only these variants")
    ap.add_argument("--full", action="store_true", help="keep the full image size (default: trimmed)")
    ap.add_argument("--check", action="store_true", help="verify the variant files instead of writing them")
    ap.add_argument("--list", action="store_true", help="print the variant table")
    ap.add_argument("--inspect", metavar="FD", help="print what an image reports")
    a = ap.parse_args()
    if a.list:
        for k, v in VARIANTS.items():
            print(f"{k:12} {v.vendor!r} - {v.revision:X}  {', '.join(v.machines)}")
        return 0
    if a.inspect:
        for k, val in describe(Path(a.inspect).read_bytes()).items():
            print(f"{k:22} {val:#x}" if isinstance(val, int) else f"{k:22} {val!r}")
        return 0
    if not a.image:
        ap.error("image required")
    src = Path(a.image)
    data = src.read_bytes()
    stock = describe(data)
    if stock["FirmwareVendor"] != STOCK_VENDOR or stock["FirmwareRevision"] != STOCK_REVISION:
        raise SystemExit(f"{src}: not the generic image ({stock['FirmwareVendor']!r} - {stock['FirmwareRevision']:X})")
    outdir = Path(a.outdir) if a.outdir else src.parent
    bad = 0
    for name in a.variant or VARIANTS:
        img = build_variant(data, name, a.full)
        dst = outdir / f"{src.stem}-{name}{src.suffix}"
        if a.check:
            ok = dst.is_file() and dst.read_bytes() == img
            bad += not ok
            print(f"{'ok' if ok else 'MISMATCH'}  {dst}")
            continue
        tmp = dst.with_name(dst.name + ".tmp")
        tmp.write_bytes(img)
        tmp.replace(dst)
        print(f"{dst}  {VARIANTS[name].vendor} - {VARIANTS[name].revision:X}  "
              f"{len(img)} bytes  sha256 {hashlib.sha256(img).hexdigest()[:16]}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
