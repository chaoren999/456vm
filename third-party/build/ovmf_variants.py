#!/usr/bin/env python3
"""Brand the bundled OVMF code image (edk2-x86_64-code.fd) and generate per-OEM variants.

1. Boot logo: OVMF draws LogoDxe's HII image while booting and publishes the same
   image through the ACPI BGRT table, which Windows shows again (with its spinner)
   during its own boot. Stock OVMF carries the TianoCore logo; this script replaces
   it with the 456 logo (193x58, the stock size, so LogoDxe keeps its exact layout)
   in the generic image and in every variant. The boot manager's
   'BdsDxe: loading Boot0001 "UEFI QEMU HARDDISK ..."' lines printed over the logo
   are silenced as well.
2. OEM identity: OVMF identifies itself to the guest OS in two places that QEMU
   cannot change:
     * EFI System Table FirmwareVendor "EDK II" -> Windows shows it in
       HKLM\\HARDWARE\\DESCRIPTION\\System\\SystemBiosVersion ("EDK II - 10000");
     * the default ACPI OEM ID / OEM Table ID "INTEL " / "EDK2    " used for the
       tables OVMF builds itself (BGRT boot-logo table, RAM disk SSDT, ...).
   Those strings are rewritten in place (same lengths) and one code image is written
   per variant: edk2-x86_64-code-<variant>.fd. The application picks the variant
   that matches the machine it presents (profile.Machine.FirmwareVariant); without
   a matching file it falls back to the generic image.

3. Firmware view: what Windows can list of the firmware (runtime UEFI variables,
   boot options) must not show stock OVMF. The UEFI Shell is deleted from the DXE
   volume (no "EFI Internal Shell" boot option, nothing can boot into a shell), the
   boot manager menu is named "Setup" instead of "UiApp", and NvVarsFileLib's
   NvVars marker variable is created without runtime access. See "firmware view"
   below; --check refuses a firmware set prepared without these changes.

All edits happen inside the LZMA-compressed DXE firmware volume, which is then
recompressed into the same flash volume. Re-running on an already branded image
gives identical output (an image branded by an older version of this script gets
the missing changes and ends up identical to one made from the stock image).

Usage: ovmf_variants.py <edk2-x86_64-code.fd> [outdir] [--logo 456vm_193x58.rgba] [--logo-only]
  The generic image is (re)written as <outdir>/<input name>, in place when outdir
  is the input's directory (the default). Without --logo the RGBA logo is looked
  up next to this script, then in <repo>/assets/bootlogo/. --logo-only brands the
  image without generating OEM variants (e.g. edk2-aarch64-code.fd for macOS hosts).

       ovmf_variants.py --list
  Prints the variant table, one variant per line: name, firmware vendor, ACPI OEM ID,
  ACPI OEM table ID (tab separated). Packaging scripts take the names from here.

       ovmf_variants.py <edk2-x86_64-code.fd> [dir] --check
  Verifies, without writing anything, that the generic image carries the firmware-view
  changes (3.) and that every variant of the table exists in dir
  (default: next to the generic image), has the size of the generic image and is
  exactly what this script generates from that generic image (the decompressed DXE
  volumes are compared byte for byte). Exit status 1 and one line per problem on
  stderr otherwise. scripts/qemu/bundle.sh and scripts/windows/build-installer.sh
  refuse to package a QEMU folder that fails this check: the application silently
  falls back to the generic image when a variant file is missing, and the guest then
  reports the firmware vendor "EDK II" on a machine that claims to be a Dell or an HP.
"""
from __future__ import annotations

import argparse
import lzma
import struct
import sys
from pathlib import Path

LZMA_SECTION_GUID = bytes.fromhex("98584eee143959429d6edc7bd79403cf")
# LogoDxe file GUID; its HII package list (in the PE .rsrc) reuses the same GUID.
LOGO_DXE_GUID = bytes.fromhex("ee204df7e737fc4897f79b1047749c69")
LOGO_W, LOGO_H = 193, 58
LOGO_FILE = "456vm_193x58.rgba"

# variant -> (FirmwareVendor <= 6 chars, ACPI OEM ID 6 chars, ACPI OEM Table ID 8 chars)
VARIANTS = {
    "dell": ("Dell", "DELL  ", "Dell Inc"),
    "hp": ("HP", "HPQOEM", "SLIC-BPC"),
    "lenovo-n32": ("LENOVO", "LENOVO", "TP-N32  "),
    "lenovo-r1m": ("LENOVO", "LENOVO", "TP-R1M  "),
    "ami": ("AMI", "ALASKA", "A M I   "),
}

# The application ignores a variant file smaller than this (pkg/hypervisor windowsFirmwareVariantPath).
MIN_IMAGE_SIZE = 1 << 20

VENDOR_OLD = "EDK II".encode("utf-16-le")
OEMID_OLD = b"INTEL "
TABLEID_OLD = b"EDK2    "


# ---------------------------------------------------------------- boot logo


def find_logo(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit)
    here = Path(__file__).resolve().parent
    for cand in (here / LOGO_FILE, here.parent.parent / "assets" / "bootlogo" / LOGO_FILE):
        if cand.is_file():
            return cand
    raise SystemExit(f"boot logo {LOGO_FILE} not found next to the script or in assets/bootlogo; pass --logo")


def build_logo_hii(rgba: bytes) -> bytes:
    """EFI_HII_PACKAGE_LIST with one EFI_HII_IIBT_IMAGE_8BIT image + 256-entry palette,
    laid out exactly like the stock TianoCore package (same total size)."""
    if len(rgba) != LOGO_W * LOGO_H * 4:
        raise SystemExit(f"logo must be {LOGO_W}x{LOGO_H} RGBA ({LOGO_W * LOGO_H * 4} bytes), got {len(rgba)}")
    pixels: list[tuple[int, int, int]] = []
    freq: dict[tuple[int, int, int], int] = {}
    for i in range(0, len(rgba), 4):
        r, g, b, a = rgba[i : i + 4]
        r, g, b = r * a // 255, g * a // 255, b * a // 255  # flatten onto the black boot screen
        rgb = (0, 0, 0) if max(r, g, b) < 4 else (r & 0xFC, g & 0xFC, b & 0xFC)
        pixels.append(rgb)
        freq[rgb] = freq.get(rgb, 0) + 1
    palette = [(0, 0, 0)] + [c for c, _ in sorted(freq.items(), key=lambda kv: -kv[1]) if c != (0, 0, 0)][:255]
    palette += [(0, 0, 0)] * (256 - len(palette))
    index: dict[tuple[int, int, int], int] = {}
    for i, c in enumerate(palette):
        index.setdefault(c, i)

    def nearest(c: tuple[int, int, int]) -> int:
        if c not in index:
            index[c] = min(range(256), key=lambda i: sum((x - y) ** 2 for x, y in zip(c, palette[i])))
        return index[c]

    indices = bytes(nearest(p) for p in pixels)
    img_block = struct.pack("<BBHH", 0x14, 1, LOGO_W, LOGO_H) + indices + b"\x00"  # 8-bit image, palette #1, END
    pal_block = struct.pack("<HH", 1, 256 * 3) + b"".join(bytes((b, g, r)) for r, g, b in palette)  # BGR
    img_info_off = 12
    pkg_len = img_info_off + len(img_block) + len(pal_block)
    pkg = pkg_len.to_bytes(3, "little") + b"\x06" + struct.pack("<II", img_info_off, img_info_off + len(img_block))
    end_pkg = b"\x04\x00\x00\xdf"
    total = 20 + pkg_len + len(end_pkg)
    return LOGO_DXE_GUID + struct.pack("<I", total) + pkg + img_block + pal_block + end_pkg


def replace_logo(dec: bytearray, hii: bytes) -> None:
    ffs = dec.find(LOGO_DXE_GUID)
    if ffs < 0:
        raise RuntimeError("LogoDxe not found in DXE volume")
    ffs_size = int.from_bytes(dec[ffs + 20 : ffs + 23], "little")
    pos = dec.find(LOGO_DXE_GUID, ffs + 24, ffs + ffs_size)
    if pos < 0:
        raise RuntimeError("logo HII package list not found inside LogoDxe")
    old_len = struct.unpack_from("<I", dec, pos + 16)[0]
    if old_len != len(hii):
        raise RuntimeError(f"logo HII size {len(hii)} != stock {old_len}; LogoDxe layout differs from this firmware")
    dec[pos : pos + len(hii)] = hii


# UefiBootManagerLib prints every boot attempt over the logo, e.g.
#   BdsDxe: loading Boot0001 "UEFI QEMU HARDDISK QM00001 " from PciRoot(0x0)/...
# Retail firmware boots silently. Emptying the format string (first CHAR16 -> NUL)
# silences it; the "failed to ..." variant is kept for troubleshooting.
BOOT_PROGRESS_FMT = '%a: %a %s "%s" from %s\n'.encode("utf-16-le") + b"\0\0"


def silence_boot_progress(dec: bytearray) -> int:
    hits, pos = 0, dec.find(BOOT_PROGRESS_FMT)
    while pos >= 0:
        dec[pos : pos + 2] = b"\0\0"
        hits += 1
        pos = dec.find(BOOT_PROGRESS_FMT, pos + 2)
    return hits


# ---------------------------------------------------------------- DXE volume


class DxeVolume:
    """The LZMA-compressed DXE firmware volume inside an OVMF code image."""

    def __init__(self, data: bytes):
        pos = data.find(LZMA_SECTION_GUID)
        while pos >= 0 and data[pos - 1] != 0x02:  # EFI_SECTION_GUID_DEFINED
            pos = data.find(LZMA_SECTION_GUID, pos + 16)
        if pos < 0:
            raise RuntimeError("compressed DXE volume not found")
        self.data = data
        self.sec_hdr = pos - 4
        self.outer_ffs = self.sec_hdr - 24
        outer_fv = data.rfind(b"_FVH", 0, self.outer_ffs) - 40
        self.fv_end = outer_fv + struct.unpack_from("<Q", data, outer_fv + 32)[0]
        sec_sz = int.from_bytes(data[self.sec_hdr : self.sec_hdr + 3], "little")
        self.data_off = struct.unpack_from("<H", data, self.sec_hdr + 20)[0]
        raw = data[self.sec_hdr + self.data_off : self.sec_hdr + sec_sz]
        self.dec = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(raw[:5] + b"\xff" * 8 + raw[13:])

    def pack(self, dec: bytes) -> bytes:
        filters = [{"id": lzma.FILTER_LZMA1, "dict_size": 1 << 24, "lc": 3, "lp": 0, "pb": 2}]
        comp = lzma.compress(dec, format=lzma.FORMAT_ALONE, filters=filters)
        comp = comp[:5] + struct.pack("<Q", len(dec)) + comp[13:]  # UEFI header carries the real size
        out = bytearray(self.data)
        s, f = self.sec_hdr, self.outer_ffs
        new_sec_sz = self.data_off + len(comp)
        new_ffs_sz = 24 + new_sec_sz
        if f + new_ffs_sz > self.fv_end:
            raise RuntimeError("recompressed volume does not fit")
        out[s : s + 3] = new_sec_sz.to_bytes(3, "little")
        out[s + self.data_off : self.fv_end] = comp + b"\xff" * (self.fv_end - (s + self.data_off + len(comp)))
        out[f + 20 : f + 23] = new_ffs_sz.to_bytes(3, "little")
        out[f + 16] = 0
        hdr_sum = (sum(out[f : f + 17]) + sum(out[f + 18 : f + 23])) & 0xFF
        out[f + 16] = (256 - hdr_sum) & 0xFF
        return bytes(out)


# ---------------------------------------------------------------- firmware view (UEFI variables the OS can read)
#
# Windows lists every runtime-visible UEFI variable (NtEnumerateSystemEnvironmentValuesEx, GetFirmwareEnvironmentVariable),
# boot options included (bcdedit /enum firmware). Stock OVMF shows three things no retail PC has (2026-12-11, fw-identity):
#   * the "EFI Internal Shell" boot option (Fv(..)/FvFile(7C04A583-..)) and the shell itself, which is also where a guest
#     ends up when no boot option works;
#   * the boot manager menu option described "UiApp" (TianoCore's module name);
#   * the variable NvVars {964E5B22-6459-11D2-8E39-00A0C969723B}: OvmfPkg's NvVarsFileLib (the -bios / WHPX case, where the
#     variables live in \NvVars on the system disk's ESP) marks "already restored from the file" with it, created
#     NON_VOLATILE | BOOTSERVICE_ACCESS | RUNTIME_ACCESS.
# The generic image (and therefore every variant) is changed so that:
#   * the Shell FFS is deleted from the DXE volume (the files behind it move up, the volume's free space grows). OVMF
#     registers the shell option before RemoveStaleFvFileOptions runs, which deletes options whose FvFile is not in the
#     volume, so the option never survives a boot (existing NVRAM loses it on the next boot), and nothing can boot a shell;
#   * the boot manager menu's user-interface name becomes "Setup" (same length; BDS copies it into the option's
#     description when it creates the option; existing options keep theirs until the host rewrites them, see
#     pkg/ovmfboot NvVars edits);
#   * NvVarsFileLib creates its marker NON_VOLATILE | BOOTSERVICE_ACCESS (attribute 7 -> 3 in the one SetVariable call):
#     the warm-reset semantics stay (the marker is still non-volatile in the emulated store), the OS no longer sees it.
#     A marker restored from an old \NvVars still carries attribute 7 (SetVariable with other attributes fails and
#     the firmware ignores the error); the host rewrites that attribute in the file before boot (pkg/ovmfboot).
# UiApp itself stays: PlatformBootManagerLib ASSERTs (dead loop in this DEBUG build) when there is no boot manager menu,
# and the F2 / Esc hot keys (Key0000 / Key0001) point at it.

FFS2_GUID = bytes.fromhex("78e58c8c3d8a1c4f9935896185c32dd3")  # EFI_FIRMWARE_FILE_SYSTEM2_GUID
FFS3_GUID = bytes.fromhex("7ac07354cb3dca4dbd6f1e9689e7349a")  # EFI_FIRMWARE_FILE_SYSTEM3_GUID
SHELL_FILE_GUID = bytes.fromhex("83a5047c3e9e1c4fad65e05268d0b4d1")  # 7C04A583-9E3E-4F1C-AD65-E05268D0B4D1
UIAPP_FILE_GUID = bytes.fromhex("21aa2c4614760345836e8ab6f4662331")  # 462CAA21-7614-4503-836E-8AB6F4662331
BDS_DXE_GUID = bytes.fromhex("4a94336d75ec5548a54d809c75241f6c")  # 6D33944A-EC75-4855-A54D-809C75241F6C
UIAPP_NAME_OLD = "UiApp"
UIAPP_NAME_NEW = "Setup"
NVVARS_NAME = "NvVars".encode("utf-16-le") + b"\0\0"
# mov r8d, 7 / mov r8d, 3 (the Attributes argument of gRT->SetVariable in the MS x64 ABI) and call [rax+0x58] (SetVariable)
MOV_R8D_7 = b"\x41\xb8\x07\x00\x00\x00"
MOV_R8D_3 = b"\x41\xb8\x03\x00\x00\x00"
CALL_SETVARIABLE = b"\xff\x50\x58"
FFS_TYPE_PAD = 0xF0
SECTION_PE32 = 0x10
SECTION_USER_INTERFACE = 0x15


class FvFile:
    __slots__ = ("off", "size", "guid", "type", "attrs", "hdr")

    def __init__(self, off: int, size: int, guid: bytes, ftype: int, attrs: int, hdr: int):
        self.off, self.size, self.guid, self.type, self.attrs, self.hdr = off, size, guid, ftype, attrs, hdr


class FirmwareVolume:
    """A PI firmware volume (FFS2/FFS3) inside the decompressed DXE buffer: its file list, in volume order."""

    def __init__(self, buf: bytes | bytearray, off: int):
        if buf[off + 40 : off + 44] != b"_FVH" or buf[off + 16 : off + 32] not in (FFS2_GUID, FFS3_GUID):
            raise RuntimeError(f"no firmware volume at {off:#x}")
        self.buf, self.off = buf, off
        self.length = struct.unpack_from("<Q", buf, off + 32)[0]
        if self.length > len(buf) - off:
            raise RuntimeError(f"firmware volume at {off:#x} overruns the buffer")
        attrs = struct.unpack_from("<I", buf, off + 44)[0]
        self.erase = 0xFF if attrs & 0x800 else 0x00  # EFI_FVB2_ERASE_POLARITY
        hdr_len = struct.unpack_from("<H", buf, off + 48)[0]
        ext = struct.unpack_from("<H", buf, off + 52)[0]
        first = off + hdr_len
        if ext:
            first = off + ext + struct.unpack_from("<I", buf, off + ext + 16)[0]
        self.first = (first + 7) & ~7
        self.end = off + self.length
        self.files: list[FvFile] = []
        pos = self.first
        while pos + 24 <= self.end:
            if buf[pos : pos + 24] == bytes([self.erase]) * 24:
                break  # free space
            size = int.from_bytes(buf[pos + 20 : pos + 23], "little")
            attrs = buf[pos + 19]
            hdr = 24
            if attrs & 0x01:  # FFS_ATTRIB_LARGE_FILE
                size, hdr = struct.unpack_from("<Q", buf, pos + 24)[0], 32
            if size < hdr or pos + size > self.end:
                raise RuntimeError(f"bad FFS file header at {pos:#x}")
            self.files.append(FvFile(pos, size, bytes(buf[pos : pos + 16]), buf[pos + 18], attrs, hdr))
            pos = (pos + size + 7) & ~7
        self.used_end = pos

    def find(self, guid: bytes) -> FvFile | None:
        hits = [f for f in self.files if f.guid == guid and f.type != FFS_TYPE_PAD]
        if len(hits) > 1:
            raise RuntimeError(f"file {guid.hex()} occurs {len(hits)} times")
        return hits[0] if hits else None

    def sections(self, f: FvFile):
        """(offset, type, header size, total size) of the leaf sections of file f."""
        pos, end = f.off + f.hdr, f.off + f.size
        while pos + 4 <= end:
            size = int.from_bytes(self.buf[pos : pos + 3], "little")
            hdr = 4
            if size == 0xFFFFFF:
                size, hdr = struct.unpack_from("<I", self.buf, pos + 4)[0], 8
            if size < hdr or pos + size > end:
                raise RuntimeError(f"bad section header at {pos:#x}")
            yield pos, self.buf[pos + 3], hdr, size
            pos = (pos + size + 3) & ~3


def dxe_firmware_volume(dec: bytes | bytearray) -> FirmwareVolume:
    """The firmware volume of the decompressed DXE buffer that holds BdsDxe (the DXE drivers and applications)."""
    pos = dec.find(b"_FVH")
    while pos >= 0:
        try:
            fv = FirmwareVolume(dec, pos - 40)
        except (RuntimeError, struct.error):
            fv = None
        if fv is not None and fv.find(BDS_DXE_GUID) is not None:
            return fv
        pos = dec.find(b"_FVH", pos + 4)
    raise RuntimeError("no firmware volume with BdsDxe in the DXE volume")


def remove_shell(dec: bytearray) -> bool:
    """Delete the UEFI Shell FFS from the DXE volume; the files behind it move up (8-byte FFS alignment kept) and the
    freed bytes become erased free space. Returns False when the volume has no shell (already removed)."""
    fv = dxe_firmware_volume(dec)
    shell = fv.find(SHELL_FILE_GUID)
    if shell is None:
        return False
    idx = next(i for i, f in enumerate(fv.files) if f.off == shell.off)
    later = fv.files[idx + 1 :]
    for f in later:
        if f.attrs & 0x3A:  # FFS_ATTRIB_DATA_ALIGNMENT / _ALIGNMENT_2: moving the file could break its data alignment
            raise RuntimeError(f"file {f.guid.hex()} after the shell has an alignment requirement ({f.attrs:#x})")
    start = shell.off
    tail_start = later[0].off if later else fv.used_end
    moved = bytes(dec[tail_start : fv.used_end])
    shift = tail_start - start
    if shift % 8:
        raise RuntimeError("shell file is not 8-byte aligned in the volume")
    dec[start : start + len(moved)] = moved
    dec[start + len(moved) : fv.used_end] = bytes([fv.erase]) * shift
    after = FirmwareVolume(dec, fv.off)
    want = [(f.guid, f.size) for f in fv.files if f.off != shell.off]
    if [(f.guid, f.size) for f in after.files] != want:
        raise RuntimeError("file list changed unexpectedly while removing the shell")
    return True


def rename_ui_app(dec: bytearray) -> bool:
    """Rename the boot manager menu application (UiApp's user-interface section) to UIAPP_NAME_NEW.
    Returns False when it already has that name."""
    fv = dxe_firmware_volume(dec)
    ui = fv.find(UIAPP_FILE_GUID)
    if ui is None:
        raise RuntimeError("UiApp not found in the DXE volume")
    old = UIAPP_NAME_OLD.encode("utf-16-le") + b"\0\0"
    new = UIAPP_NAME_NEW.encode("utf-16-le") + b"\0\0"
    for pos, stype, hdr, size in fv.sections(ui):
        if stype != SECTION_USER_INTERFACE:
            continue
        name = bytes(dec[pos + hdr : pos + size])
        if name == new:
            return False
        if name != old:
            raise RuntimeError(f"UiApp's user-interface name is {name!r}, expected {old!r}")
        dec[pos + hdr : pos + size] = new
        return True
    raise RuntimeError("UiApp has no user-interface section")


def _bds_pe32(dec: bytes | bytearray) -> tuple[int, int]:
    """(offset, length) of BdsDxe's PE32 image in the decompressed DXE buffer."""
    fv = dxe_firmware_volume(dec)
    bds = fv.find(BDS_DXE_GUID)
    for pos, stype, hdr, size in fv.sections(bds):
        if stype == SECTION_PE32:
            return pos + hdr, size - hdr
    raise RuntimeError("BdsDxe has no PE32 section")


def _nvvars_marker_sites(dec: bytes | bytearray) -> list[tuple[int, bytes]]:
    """(offset of the 'mov r8d, imm32', its current bytes) for every gRT->SetVariable(L"NvVars", ...) call in BdsDxe.

    The call is matched by its operands, not by a fixed byte pattern: a RIP-relative 'lea rcx' that addresses the
    L"NvVars" string, a 'mov r8d, 7' (or 3, already patched) at most 32 bytes before it, and 'call [rax+0x58]'
    (EFI_RUNTIME_SERVICES.SetVariable) at most 48 bytes after it. GetVariable (call [rax+0x48]) and the file open
    (the name in r8) do not match."""
    pe, n = _bds_pe32(dec)
    img = bytes(dec[pe : pe + n])
    strings = set()
    p = img.find(NVVARS_NAME)
    while p >= 0:
        strings.add(p)
        p = img.find(NVVARS_NAME, p + 2)
    if not strings:
        return []
    sites = []
    p = img.find(b"\x48\x8d\x0d")  # lea rcx, [rip+disp32]
    while p >= 0:
        disp = struct.unpack_from("<i", img, p + 3)[0]
        # EDK2 PE32 images use file alignment == section alignment, so file offsets equal RVAs
        if p + 7 + disp in strings:
            before = img[max(0, p - 32) : p]
            after = img[p : p + 48]
            for mov in (MOV_R8D_7, MOV_R8D_3):
                q = before.rfind(mov)
                if q >= 0 and CALL_SETVARIABLE in after:
                    sites.append((pe + max(0, p - 32) + q, mov))
                    break
        p = img.find(b"\x48\x8d\x0d", p + 1)
    return sites


def hide_nvvars_marker(dec: bytearray) -> bool:
    """Make NvVarsFileLib create its NvVars marker variable without EFI_VARIABLE_RUNTIME_ACCESS (attribute 7 -> 3).
    Returns False when the image has already been patched. Raises when the call is not found exactly once."""
    sites = _nvvars_marker_sites(dec)
    if len(sites) != 1:
        raise RuntimeError(f"expected one SetVariable(L\"NvVars\") call in BdsDxe, found {len(sites)}")
    off, cur = sites[0]
    if cur == MOV_R8D_3:
        return False
    dec[off : off + len(MOV_R8D_3)] = MOV_R8D_3
    return True


def has_nvvars_file_lib(dec: bytes | bytearray) -> bool:
    """BdsDxe links OvmfPkg's NvVarsFileLib (x86 OVMF; ArmVirtQemu has no NvVars file and no marker)."""
    pe, n = _bds_pe32(dec)
    return NVVARS_NAME in bytes(dec[pe : pe + n])


def harden_firmware_view(dec: bytearray) -> dict[str, bool]:
    """Apply the firmware-view changes (see above) to a decompressed DXE volume; each step is idempotent and
    reports whether it changed anything. The NvVars marker step only applies to firmware with NvVarsFileLib."""
    done = {"shell_removed": remove_shell(dec), "ui_app_renamed": rename_ui_app(dec)}
    if has_nvvars_file_lib(dec):
        done["nvvars_marker_hidden"] = hide_nvvars_marker(dec)
    return done


def firmware_view_problems(dec: bytes | bytearray) -> list[str]:
    """What is still stock in a decompressed DXE volume (empty when harden_firmware_view has been applied)."""
    try:
        fv = dxe_firmware_volume(dec)
    except (RuntimeError, struct.error) as e:
        return [f"DXE volume not understood ({e})"]
    problems = []
    if fv.find(SHELL_FILE_GUID) is not None:
        problems.append("still carries the UEFI Shell (boot option \"EFI Internal Shell\")")
    try:
        probe = bytearray(dec)
        if rename_ui_app(probe):
            problems.append(f"boot manager menu is still named {UIAPP_NAME_OLD!r}")
    except RuntimeError as e:
        problems.append(str(e))
    if has_nvvars_file_lib(dec):
        sites = _nvvars_marker_sites(dec)
        if len(sites) != 1:
            problems.append(f"expected one SetVariable(L\"NvVars\") call in BdsDxe, found {len(sites)}")
        elif sites[0][1] != MOV_R8D_3:
            problems.append("NvVars marker variable is still runtime-visible (attribute 7)")
    return problems


# ---------------------------------------------------------------- OEM identity


def replace_all(buf: bytearray, old: bytes, new: bytes) -> int:
    assert len(old) == len(new), (old, new)
    n, pos = 0, 0
    while True:
        pos = buf.find(old, pos)
        if pos < 0:
            return n
        buf[pos : pos + len(old)] = new
        n += 1
        pos += len(old)


def rebrand_identity(dec: bytearray, vendor: str, oem_id: str, table_id: str) -> tuple[int, ...]:
    vendor_new = vendor.encode("utf-16-le").ljust(len(VENDOR_OLD), b"\0")
    # Table builders load the table ID as an imm64 and derive the next header
    # field (OEM revision | creator ID) with "sub rax, 0x324b4443" (the low
    # dword of "EDK2" minus 2). Keep the OEM revision at 2 for the new ID.
    new_tid = table_id.encode("ascii")
    sub_old = b"\x48\x2d" + struct.pack("<I", 0x324B4443)
    sub_new = b"\x48\x2d" + struct.pack("<I", struct.unpack("<I", new_tid[:4])[0] - 2)
    counts = (
        replace_all(dec, VENDOR_OLD + b"\0\0", vendor_new + b"\0\0"),
        replace_all(dec, OEMID_OLD, oem_id.encode("ascii")),
        replace_all(dec, TABLEID_OLD, new_tid),
        replace_all(dec, sub_old, sub_new),
    )
    if not all(counts):
        raise RuntimeError(f"expected strings not found (vendor/oemid/tableid/rev hits = {counts}); input must be the generic image")
    return counts


def variant_file_name(generic: Path, name: str) -> str:
    return f"{generic.stem}-{name}{generic.suffix}"


def check_variants(generic: Path, directory: Path) -> list[str]:
    """Problems with the per-OEM variants of `generic` in `directory`; an empty list means every
    variant is there and is exactly what this script generates from that generic image."""
    try:
        data = generic.read_bytes()
        vol = DxeVolume(data)
    except Exception as e:  # not an OVMF code image: any parsing step may fail
        return [f"{generic.name}: not a usable generic OVMF code image ({e})"]
    if len(data) < MIN_IMAGE_SIZE:
        return [f"{generic.name}: only {len(data)} bytes, not a complete OVMF code image"]
    # The generic image must be the current script's output: a firmware set prepared by an older ovmf_variants.py (the
    # UEFI Shell, "UiApp", a runtime-visible NvVars marker) must not be packaged (fw-identity).
    view = firmware_view_problems(vol.dec)
    if view:
        return [f"{generic.name}: {p}" for p in view]
    problems: list[str] = []
    for name, (vendor, oem_id, table_id) in VARIANTS.items():
        want = bytearray(vol.dec)
        try:
            rebrand_identity(want, vendor, oem_id, table_id)
        except RuntimeError as e:
            return [f"{generic.name}: {e}"]
        path = directory / variant_file_name(generic, name)
        if not path.is_file():
            problems.append(f"{path.name}: missing")
            continue
        raw = path.read_bytes()
        if len(raw) < MIN_IMAGE_SIZE:
            problems.append(f"{path.name}: only {len(raw)} bytes (truncated; the application ignores it and uses the generic image)")
            continue
        if len(raw) != len(data):
            problems.append(f"{path.name}: {len(raw)} bytes, the generic image has {len(data)}")
            continue
        try:
            got = DxeVolume(raw).dec
        except Exception as e:
            problems.append(f"{path.name}: not an OVMF code image ({e})")
            continue
        if got == bytes(want):
            continue
        vendor_new = vendor.encode("utf-16-le").ljust(len(VENDOR_OLD), b"\0") + b"\0\0"
        if vendor_new not in got or oem_id.encode("ascii") not in got or table_id.encode("ascii") not in got:
            problems.append(f"{path.name}: does not carry vendor={vendor!r} oem={oem_id!r} table={table_id!r}")
        else:
            problems.append(f"{path.name}: was not generated from this {generic.name} (another firmware build, boot logo or script version)")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path, nargs="?")
    ap.add_argument("outdir", type=Path, nargs="?")
    ap.add_argument("--logo", help=f"{LOGO_W}x{LOGO_H} raw RGBA boot logo")
    ap.add_argument("--logo-only", action="store_true", help="brand the image only, no OEM variants")
    ap.add_argument("--list", action="store_true", help="print the variant table and exit")
    ap.add_argument("--check", action="store_true", help="verify the variant files instead of writing them")
    args = ap.parse_args()
    if args.list:
        for name, (vendor, oem_id, table_id) in VARIANTS.items():
            print(f"{name}\t{vendor}\t{oem_id}\t{table_id}")
        return 0
    if args.src is None:
        ap.error("the generic code image (edk2-x86_64-code.fd) is required")
    src: Path = args.src
    out: Path = args.outdir or src.parent
    if args.check:
        problems = check_variants(src, out)
        for p in problems:
            print(p, file=sys.stderr)
        if problems:
            print(f"firmware variants in {out} do not match {src.name}: regenerate them with ovmf_variants.py {src.name}", file=sys.stderr)
            return 1
        print(f"{len(VARIANTS)} firmware variants match {src.name}: {' '.join(VARIANTS)}")
        return 0
    logo = find_logo(args.logo)
    hii = build_logo_hii(logo.read_bytes())

    vol = DxeVolume(src.read_bytes())
    branded = bytearray(vol.dec)
    replace_logo(branded, hii)
    silenced = silence_boot_progress(branded)
    if silenced == 0 and BOOT_PROGRESS_FMT[2:] not in branded:  # already silenced -> fine; absent -> new OVMF
        print("warning: boot progress message not found; it may still print over the logo", file=sys.stderr)
    view = harden_firmware_view(branded)

    generic = out / src.name
    generic.write_bytes(vol.pack(bytes(branded)))
    print(f"{generic.name}: boot logo <- {logo.name}, boot progress messages silenced: {silenced}, firmware view: "
          + ", ".join(f"{k}={'now' if v else 'already'}" for k, v in view.items()))
    if args.logo_only:
        return 0
    for name, (vendor, oem_id, table_id) in VARIANTS.items():
        dec = bytearray(branded)
        counts = rebrand_identity(dec, vendor, oem_id, table_id)
        dst = out / variant_file_name(src, name)
        dst.write_bytes(vol.pack(bytes(dec)))
        print(f"{dst.name}: vendor={vendor!r} oem={oem_id!r} table={table_id!r} hits={counts} + boot logo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
