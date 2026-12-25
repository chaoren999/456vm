#!/usr/bin/env bash
# 构建随 Mac 安装包分发的 QEMU（qemu-system-aarch64 + qemu-img），最低支持 macOS 13。
#
# 与 build-macos.sh 的区别：build-macos.sh 链接 .toolchains/qemu 里 Homebrew 瓶装的依赖库，
# 那些库最低系统是本机系统版本（macOS 27）、install name 是本机绝对路径，只能本机开发用，不能分发。
# 本脚本把依赖库（glib / pixman / zstd / libslirp / libfdt）全部按 MACOSX_DEPLOYMENT_TARGET=13.0 从源码编成静态库，
# 产出的两个可执行文件只依赖系统库和系统框架，可直接放进 .app（scripts/macos/package-app.sh）。
# 打的补丁与 build-macos.sh 相同（456vm-qemu-11.1.4-macos-cocoa.patch）。
#
# 用法：W=/tmp/qportable bash scripts/qemu/build-macos-portable.sh
#   随安装包提供的这份脚本（456 虚拟系统.app/Contents/Resources/licenses/build/）可以原地运行，不用把文件摆回仓库的
#   目录结构：W=/tmp/qportable bash "…/Contents/Resources/licenses/build/build-macos-portable.sh"
#   脚本按自己所在的位置认两种布局（见下方“布局”一段）：仓库（scripts/qemu/）与安装包（licenses/build/，补丁在
#   ../qemu/，verify-source-tree.sh 与 qemu.plist 在同一目录，SOURCE-OFFER.txt / FIRMWARE.txt 在上一级）。
#   bash build-macos-portable.sh --print-layout 只打印认出的布局与各文件的位置，不构建。
#   源码包事先放在 $W/dl，文件名与 SHA-256 见下方 SOURCES（校验值与上游公布的一致；libslirp 为 GitLab 归档，无官方校验值）。
#   glib 的 pcre2 / libffi / proxy-libintl 子项目由 meson 按 wrap 文件联网下载，并按 wrap 里的哈希校验。
# 需要：Xcode 命令行工具、python3 ≥ 3.9、能访问 PyPI（venv 里装 ninja / pkgconf / packaging / tomli）。
# 编译前核对源码树：把官方源码包重新解开、打上仓库里的补丁，逐个文件与 $W/src/qemu-11.1.4 比对
#   （scripts/qemu/verify-source-tree.sh，约一两分钟）。复用的源码树被另外改过时构建失败——改动要先进仓库里的补丁，
#   再删掉源码树重新构建。BUILDINFO.txt 的 source_sha256= / source_tree= 记下核对结果，package-app.sh 打包前检查。
# 产物：$W/out/qemu-system-aarch64（带 HVF 权限签名）、$W/out/qemu-img、$W/out/BUILDINFO.txt、
#       $W/out/unguarded-api-warnings.txt（高版本系统接口告警原文，应为空；package-app.sh 在告警不为 0 时拒绝打包）
set -euo pipefail
# 布局：脚本要用到补丁、verify-source-tree.sh、QEMU 的权限文件（qemu.plist）、SOURCE-OFFER.txt / FIRMWARE.txt 和它自己。
# 仓库里它们在 scripts/qemu/ 与 scripts/macos/entitlements/；package-app.sh 放进安装包时是 licenses/build/（脚本、
# verify-source-tree.sh、qemu.plist）、licenses/qemu/（补丁）、licenses/（两份说明）。以前只认仓库布局，随安装包提供的
# 脚本一运行就因为找不到补丁退出，而 SOURCE-OFFER.txt 写的是“按脚本开头的说明即可重新构建”（审计 R15-70）。
HERE=$(cd "$(dirname "$0")" && pwd)
QPATCH_NAME=456vm-qemu-11.1.4-macos-cocoa.patch
if [ -f "$HERE/$QPATCH_NAME" ] && [ -f "$HERE/../macos/entitlements/qemu.plist" ]; then
  LAYOUT=repo
  QPATCH="$HERE/$QPATCH_NAME"
  VERIFY_SH="$HERE/verify-source-tree.sh"
  QEMU_PLIST="$HERE/../macos/entitlements/qemu.plist"
  NOTES_DIR="$HERE/licenses"
elif [ -f "$HERE/../qemu/$QPATCH_NAME" ] && [ -f "$HERE/qemu.plist" ]; then
  LAYOUT=package
  QPATCH="$HERE/../qemu/$QPATCH_NAME"
  VERIFY_SH="$HERE/verify-source-tree.sh"
  QEMU_PLIST="$HERE/qemu.plist"
  NOTES_DIR="$HERE/.."
else
  echo "找不到补丁 $QPATCH_NAME 与 qemu.plist：本脚本要么在仓库的 scripts/qemu/ 里运行，要么在安装包的 licenses/build/ 里运行（补丁在 ../qemu/）" >&2
  exit 1
fi
SELF="$HERE/$(basename "$0")"
for f in "$QPATCH" "$VERIFY_SH" "$QEMU_PLIST" "$NOTES_DIR/SOURCE-OFFER.txt" "$NOTES_DIR/FIRMWARE.txt" "$SELF"; do
  [ -f "$f" ] || { echo "缺少文件：${f}（布局：${LAYOUT}）" >&2; exit 1; }
done
if [ "${1:-}" = "--print-layout" ]; then
  echo "layout=$LAYOUT"
  echo "patch=$QPATCH"
  echo "verify=$VERIFY_SH"
  echo "entitlements=$QEMU_PLIST"
  echo "notes=$NOTES_DIR"
  echo "self=$SELF"
  exit 0
fi
if [ "$(uname -s)" = "Darwin" ]; then
  for tool in nm otool lipo vtool; do
    command -v "$tool" >/dev/null 2>&1 || { echo "错误：缺少 macOS 构建校验工具：$tool" >&2; exit 1; }
  done
fi
W=${W:-/tmp/qportable}
export MACOSX_DEPLOYMENT_TARGET=13.0
DEPS="$W/deps"
OUT="$W/out"
JOBS=$(sysctl -n hw.ncpu)
QV=qemu-11.1.4

SOURCES="
$QV.tar.xz 2ec793f6eb71425797906837e05f7539df2ba580810d5bcfcbb06f2dc9b07458
glib-2.84.4.tar.xz 8a9ea10943c36fc117e253f80c91e477b673525ae45762942858aef57631bb90
pixman-0.46.4.tar.gz d09c44ebc3bd5bee7021c79f922fe8fb2fb57f7320f55e97ff9914d2346a591c
zstd-1.5.7.tar.gz eb33e51f49a15e023950cd7825ca74a4a2b43db8354825ac24fc1b7ee09e6fa3
libslirp-v4.9.1.tar.gz 3970542143b7c11e6a09a4d2b50f30a133473c41f15ed0bdcc3b7a1c450d9a5c
dtc-1.7.2.tar.xz 92d8ca769805ae1f176204230438fe52808f4e1c7944053c9eec0e649b237539
"
echo "$SOURCES" | while read -r f sum; do
  [ -n "$f" ] || continue
  echo "$sum  $W/dl/$f" | shasum -a 256 -c - >/dev/null || { echo "校验失败：$W/dl/$f" >&2; exit 1; }
done

mkdir -p "$W/src" "$W/bin"
unpack() { # 解压到 $W/src，返回目录名（以压缩包里的顶层目录为准）
  local top
  top=$(tar -tf "$W/dl/$1" | head -1 | cut -d/ -f1)
  [ -d "$W/src/$top" ] || tar -xf "$W/dl/$1" -C "$W/src"
  echo "$W/src/$top"
}

# 补丁更新后重新解压打补丁（源码目录里记下所打补丁的 SHA-256；旧的 .456vm-patched 标记视为过期）
QPATCH_SUM=$(shasum -a 256 "$QPATCH" | cut -c1-64)
QTOP=$(tar -tf "$W/dl/$QV.tar.xz" | head -1 | cut -d/ -f1)
if [ -d "$W/src/$QTOP" ] && [ "$(cat "$W/src/$QTOP/.456vm-patch.sha256" 2>/dev/null)" != "$QPATCH_SUM" ]; then
  rm -rf "$W/src/$QTOP"
fi
QSRC=$(unpack "$QV.tar.xz")
if [ ! -e "$QSRC/.456vm-patch.sha256" ]; then
  patch -d "$QSRC" -p1 < "$QPATCH"
  echo "$QPATCH_SUM" > "$QSRC/.456vm-patch.sha256"
fi
# 编译用的源码树必须就是“官方源码包 + 仓库里的补丁”（GPL-2.0 的完整对应源码，随包的 SOURCE-OFFER.txt 这样承诺）。
# 上面的标记只说明这棵树当初是按哪份补丁打的，不说明之后没人改过：这里重新解包、打补丁，逐个文件比对，
# 不一致就失败（列出文件）。下面的 BUILDINFO.txt 记下核对结果。
QSRC_SUM=$(shasum -a 256 "$W/dl/$QV.tar.xz" | cut -c1-64)
QSRC_VERIFY=$(bash "$VERIFY_SH" "$W/dl/$QV.tar.xz" "$QPATCH" "$QSRC" "$W/.source-ref")
echo "$QSRC_VERIFY"
QSRC_FILES=$(printf '%s\n' "$QSRC_VERIFY" | sed -n 's/.* files=\([0-9][0-9]*\)$/\1/p' | tail -n 1)
[ -n "$QSRC_FILES" ] || { echo "源码核对没有给出文件数" >&2; exit 1; }

[ -x "$W/venv/bin/python3" ] || python3 -m venv "$W/venv"
# packaging 给 glib 用；python 3.9 没有 tomllib，QEMU 的 configure 要 tomli；meson 用 QEMU 源码包自带的版本
"$W/venv/bin/pip" install -q ninja pkgconf packaging tomli "$QSRC"/python/wheels/meson-*.whl
export PATH="$W/venv/bin:$PATH"
# pkg-config 只看自建依赖目录，不会摸到 /usr/local、Homebrew 里的库
export PKG_CONFIG_LIBDIR="$DEPS/lib/pkgconfig"
unset PKG_CONFIG_PATH
# QEMU 按动态库方式向 pkg-config 要链接参数；依赖都是静态库，要带上 Libs.private，所以给它一个 --static 包装
printf '#!/bin/sh\nexec "%s" --static "$@"\n' "$W/venv/bin/pkgconf" > "$W/bin/pkg-config-static"
chmod +x "$W/bin/pkg-config-static"

mesonbuild() { # mesonbuild <源码目录> [meson 选项...]
  local src=$1; shift
  rm -rf "$src/_build"
  mkdir -p "$DEPS"
  OBJCFLAGS="-Werror=unguarded-availability-new" meson setup "$src/_build" "$src" --prefix="$DEPS" --libdir=lib --buildtype=release \
    --default-library=static -Db_ndebug=if-release -Dc_args=-Werror=unguarded-availability-new "$@"
  meson compile -C "$src/_build" -j "$JOBS" 2>&1 | tee -a "$DEPS/deps-build.log"
  meson install -C "$src/_build" --quiet
}

if [ ! -e "$DEPS/.done" ]; then
  rm -rf "$DEPS"
  mesonbuild "$(unpack zstd-1.5.7.tar.gz)/build/meson" -Dbin_programs=false -Dbin_contrib=false \
    -Dbin_tests=false -Dzlib=disabled -Dlzma=disabled -Dlz4=disabled
  mesonbuild "$(unpack pixman-0.46.4.tar.gz)" -Dtests=disabled -Ddemos=disabled -Dgtk=disabled -Dlibpng=disabled
  mesonbuild "$(unpack dtc-1.7.2.tar.xz)" -Dtools=false -Dpython=disabled -Dtests=false \
    -Dvalgrind=disabled -Dyaml=disabled
  GSRC=$(unpack glib-2.84.4.tar.xz)
  # macOS 高版本 SDK（如 27.2 新增的 pipe2/dup3）在系统头里标有 __API_AVAILABLE，但 glib 2.84.4 的
  # foreach f : functions 调 cc.has_function(f) 未传头文件（Meson #5628），绕过 -Wl,-no_weak_imports 误开 HAVE_PIPE2，
  # 编出弱符号 _pipe2 在低版本 macOS 上绑定为 0x0 段错误。先从官方包还原 meson.build（幂等且保留 subprojects 缓存），
  # 再为该函数探测循环补齐系统头文件前缀。
  tar -xf "$W/dl/glib-2.84.4.tar.xz" -C "$W/src" "$(basename "$GSRC")/meson.build"
  "$W/venv/bin/python3" - "$GSRC/meson.build" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[1])
src = p.read_text(encoding="utf-8")
old = "foreach f : functions\n  if cc.has_function(f)\n"
new = (
    "glib_func_prefix = glib_conf_prefix\n"
    "foreach h : headers + ['fcntl.h', 'net/if.h', 'netdb.h', 'stdio.h', 'sys/mman.h', 'sys/socket.h', 'time.h']\n"
    "  if glib_conf.has('HAVE_' + h.underscorify().to_upper()) or cc.has_header(h)\n"
    "    glib_func_prefix += '#include <@0@>\\n'.format(h)\n"
    "  endif\n"
    "endforeach\n"
    "foreach f : functions\n"
    "  if cc.has_function(f, prefix : glib_func_prefix)\n"
)
if src.count(old) != 1:
    sys.exit(f"glib meson.build 未找到唯一的无头函数探测循环 (count={src.count(old)})")
p.write_text(src.replace(old, new, 1), encoding="utf-8")
PY
  mesonbuild "$GSRC" -Dtests=false -Dinstalled_tests=false -Dintrospection=disabled \
    -Dnls=disabled -Dman-pages=disabled -Ddocumentation=false -Ddtrace=disabled -Dsystemtap=disabled \
    -Dsysprof=disabled -Dlibelf=disabled -Dselinux=disabled -Dlibmount=disabled -Dxattr=false
  mesonbuild "$(unpack libslirp-v4.9.1.tar.gz)"
  touch "$DEPS/.done"
fi

# dtc 的 meson 固定同时编动态库和静态库；删掉所有 .dylib，链接器只能选静态库
rm -f "$DEPS"/lib/*.dylib

B="$W/build"
rm -rf "$B"
mkdir -p "$B"
cd "$B"
PKG_CONFIG="$W/bin/pkg-config-static" "$QSRC/configure" --prefix=/opt/456vm-qemu \
  --target-list=aarch64-softmmu --enable-cocoa --enable-hvf --enable-slirp --enable-vmnet \
  --enable-zstd --enable-fdt=system --enable-tools --disable-docs --disable-guest-agent \
  --disable-sdl --disable-gtk --disable-curses --disable-vnc --disable-capstone --disable-libssh \
  --disable-vde --disable-libusb --disable-gnutls --disable-nettle --disable-gcrypt --disable-png \
  --disable-plugins --disable-debug-info --disable-gio --disable-dbus-display --disable-curl \
  --disable-bzip2 --disable-lzfse --disable-snappy --disable-lzo --disable-libnfs --disable-libiscsi \
  --disable-auth-pam --disable-xkbcommon --disable-keyring --disable-blkio --disable-rust \
  --disable-pvg --disable-fuse --disable-fuse-lseek \
  --extra-cflags="-I$DEPS/include" --extra-ldflags="-L$DEPS/lib"
ninja -j"$JOBS" qemu-system-aarch64 qemu-img 2>&1 | tee "$B/ninja.log"

# 低于 macOS 13 的系统接口调用编译器只报警告（静态依赖已加 -Werror，这里同时汇总静态依赖与 QEMU 主构建日志；应为空）
avail_logs=("$B/ninja.log")
[ -f "$DEPS/deps-build.log" ] && avail_logs=("$DEPS/deps-build.log" "${avail_logs[@]}")
grep -hE "is only available on macOS (1[4-9]|[2-9][0-9])" "${avail_logs[@]}" | sort -u > "$B/availability.txt" || true

check() { # 最低系统 13.0、只依赖系统库、无未受保护的高版本弱导入符号
  local f=$1 base minos otool_out bad nm_out weak
  base=$(basename "$f")
  minos=$(vtool -show-build "$f" | awk '/minos/{print $2; exit}')
  [ "$minos" = "13.0" ] || { echo "$f: minos=${minos}，应为 13.0" >&2; return 1; }
  otool_out=$(LC_ALL=C otool -L "$f") || { echo "错误：无法读取 Mach-O 动态库依赖：$f" >&2; return 1; }
  bad=$(printf '%s\n' "$otool_out" | tail -n +2 | awk '{print $1}' | grep -vE '^(/usr/lib/|/System/Library/)' || true)
  [ -z "$bad" ] || { echo "$f 依赖非系统库：$bad" >&2; return 1; }
  nm_out=$(LC_ALL=C nm -mu "$f") || { echo "错误：无法读取 Mach-O 符号表：$f" >&2; return 1; }
  if [ "$base" = "qemu-img" ]; then
    weak=$(printf '%s\n' "$nm_out" | grep 'weak external' || true)
  else
    weak=$(printf '%s\n' "$nm_out" | grep 'weak external' | grep -vE 'weak external (__availability_version_check \(from libSystem\)|_pthread_fchdir_np \(from libSystem\)|_hv_[A-Za-z0-9_]+ \(from Hypervisor\))$' || true)
  fi
  [ -z "$weak" ] || { printf '%s 含未受保护的弱导入符号（低版本 macOS 运行会绑定为 0x0 崩溃）：\n%s\n' "$f" "$weak" >&2; return 1; }
}
rm -rf "$OUT"
mkdir -p "$OUT"
cp qemu-system-aarch64 qemu-img "$OUT/"
xattr -cr "$OUT"
codesign --force --sign - --entitlements "$QEMU_PLIST" "$OUT/qemu-system-aarch64"
codesign --force --sign - "$OUT/qemu-img"
for f in "$OUT/qemu-system-aarch64" "$OUT/qemu-img"; do check "$f"; done

# 许可证随安装包分发（QEMU 为 GPL-2.0，静态链接的 glib / proxy-libintl 为 LGPL-2.1，其余为 MIT / BSD）
L="$OUT/licenses"
mkdir -p "$L"
copylic() { # copylic <名称> <源码相对路径>...
  local name=$1; shift
  mkdir -p "$L/$name"
  for f in "$@"; do cp "$W/src/$f" "$L/$name/"; done
}
copylic qemu "$QV/COPYING" "$QV/COPYING.LIB" "$QV/LICENSE"
copylic glib glib-2.84.4/COPYING
copylic pcre2 glib-2.84.4/subprojects/pcre2-10.44/LICENCE
copylic libffi glib-2.84.4/subprojects/libffi/LICENSE
copylic proxy-libintl glib-2.84.4/subprojects/proxy-libintl/COPYING
copylic pixman pixman-0.46.4/COPYING
copylic zstd zstd-1.5.7/LICENSE
copylic libslirp libslirp-v4.9.1/COPYRIGHT
copylic dtc dtc-1.7.2/README.license dtc-1.7.2/BSD-2-Clause
cp "$QPATCH" "$L/qemu/"
# 随包的网卡启动 ROM efi-virtio.rom 来自 iPXE（GPL-2.0-or-later）：带上它的许可证文本
copylic firmware/ipxe "$QV/roms/ipxe/COPYING" "$QV/roms/ipxe/COPYING.GPLv2" "$QV/roms/ipxe/COPYING.UBDL"
cp "$W/src/$QV/pc-bios/README" "$L/firmware/README.pc-bios.txt"
# 源码提供承诺、固件说明与构建脚本（GPL 所说的“控制编译与安装的脚本”）由 package-app.sh 从仓库直接放进安装包，
# 这里也放一份，产物目录单独拿出去时同样完整
cp "$NOTES_DIR/SOURCE-OFFER.txt" "$NOTES_DIR/FIRMWARE.txt" "$L/"
mkdir -p "$L/build"
cp "$SELF" "$VERIFY_SH" "$QEMU_PLIST" "$L/build/"
# 补丁在构建期间被换过（核对用的是开头那一份）：这次构建作废
[ "$(shasum -a 256 "$QPATCH" | cut -c1-64)" = "$QPATCH_SUM" ] || { echo "构建期间补丁文件变了，重新构建" >&2; exit 1; }
{
  echo "built_at=$(date '+%Y-%m-%dT%H:%M:%S%z')"
  echo "qemu=$("$OUT/qemu-system-aarch64" --version | head -1)"
  echo "qemu_img=$("$OUT/qemu-img" --version | head -1)"
  echo "deps=glib-2.84.4 pixman-0.46.4 zstd-1.5.7 libslirp-4.9.1 dtc-1.7.2 (static)"
  echo "source=$QV.tar.xz"
  echo "source_sha256=$QSRC_SUM"
  echo "patch=$QPATCH_SUM"
  # 编译前核对过：源码树的每个文件都与“源码包 + 补丁”一致（数字是核对的文件数）
  echo "source_tree=verified:$QSRC_FILES"
  echo "unguarded_newer_api_warnings=$(wc -l < "$B/availability.txt" | tr -d ' ')"
} > "$OUT/BUILDINFO.txt"
# 告警原文随产物目录保存：scripts/macos/check-qemu-buildinfo.sh 在条数不为 0 时把它打印出来供逐条确认
cp "$B/availability.txt" "$OUT/unguarded-api-warnings.txt"
cat "$OUT/BUILDINFO.txt"
