#!/usr/bin/env bash
# 核对“编译用的 QEMU 源码树 == 官方源码包 + 仓库里的补丁”（GPL-2.0 的完整对应源码）。Mac 版构建
# scripts/qemu/build-macos-portable.sh 在编译前调用；Windows 版的同一项核对在 source-tree.sh verify 里。
#
# 随安装包分发的 licenses/SOURCE-OFFER.txt 承诺：完整对应源码 = 官方源码包 + licenses/qemu/ 里的补丁 + 构建脚本。
# 构建脚本会复用已经解开的源码树（只看树里 .456vm-patch.sha256 这个标记），所以有人在树里直接改过一行、
# 标记没变时，编出来的二进制就不是“官方源码包 + 这份补丁”，而 BUILDINFO 的 patch= 只是仓库补丁文件的哈希，查不出来。
# 本脚本把源码包重新解到临时目录、打上补丁，逐个文件与源码树比对。
#
# 用法：bash scripts/qemu/verify-source-tree.sh <源码包> <补丁> <源码树> <临时目录>
#   <源码包>    官方 qemu-*.tar.xz（顶层目录以包内为准）
#   <补丁>      在顶层目录里以 patch -p1 应用的补丁
#   <源码树>    编译用的源码树
#   <临时目录>  解包用，必须不存在或是上次运行留下的（本脚本会整个删除后重建，结束时删除）
# 只看一个方向：“源码包 + 补丁”的每个文件都必须原样在源码树里。源码树里多出来的文件
# （.456vm-patch.sha256 标记、meson 下载的子项目、__pycache__ 等）不算差异。
# 通过时在标准输出打印一行“源码核对通过 … files=<文件数>”，退出 0；不一致时列出文件，退出 1。
set -euo pipefail
die() { echo "错误：$*" >&2; exit 1; }

[ $# -eq 4 ] || { echo "用法：$0 <源码包> <补丁> <源码树> <临时目录>" >&2; exit 2; }
TARBALL=$1 PATCH=$2 TREE=$3 REF=$4
[ -s "$TARBALL" ] || die "源码包不存在：$TARBALL"
[ -s "$PATCH" ] || die "补丁不存在：$PATCH"
[ -d "$TREE" ] || die "源码树不存在：$TREE"
case "$REF" in
  "" | / | . | ..) die "临时目录不合法：$REF" ;;
esac
# 临时目录要整个删掉重建：只接受不存在的路径，或带有本脚本标记的旧目录，免得传错参数删掉别的东西。
if [ -e "$REF" ] && [ ! -e "$REF/.456vm-source-ref" ]; then
  die "临时目录 $REF 已存在且不是本脚本留下的，换一个路径"
fi

if command -v sha256sum >/dev/null 2>&1; then SHA="sha256sum"; else SHA="shasum -a 256"; fi

rm -rf "$REF"
mkdir -p "$REF/x"
: > "$REF/.456vm-source-ref"
trap 'rm -rf "$REF"' EXIT

tar -xf "$TARBALL" -C "$REF/x"
TOP=$(ls "$REF/x")
[ -n "$TOP" ] && [ "$(printf '%s\n' "$TOP" | wc -l | tr -d ' ')" = 1 ] && [ -d "$REF/x/$TOP" ] \
  || die "$TARBALL 里应当只有一个顶层目录"
patch -s -d "$REF/x/$TOP" -p1 < "$PATCH" || die "补丁 $PATCH 打不上 $TARBALL"

# manifest DIR [列表文件]：DIR 下普通文件的“SHA-256  ./路径”，整行排序（comm 要求）。
# 给了列表文件时只算列表里的路径（每行一个 ./路径；缺失的文件没有输出）。
normalize() { sed 's/^\([0-9a-f]\{64\}\) [ *]/\1  /' | LC_ALL=C sort; }
(cd "$REF/x/$TOP" && find . -type f -print0 | xargs -0 $SHA) | normalize > "$REF/ref.sha256"
(cd "$TREE" && sed 's/^[0-9a-f]\{64\}  //' "$REF/ref.sha256" | tr '\n' '\0' | xargs -0 $SHA 2>/dev/null || true) \
  | normalize > "$REF/tree.sha256"
changed=$(LC_ALL=C comm -23 "$REF/ref.sha256" "$REF/tree.sha256" | sed 's/^[0-9a-f]\{64\}  //' | LC_ALL=C sort)
count=$(wc -l < "$REF/ref.sha256" | tr -d ' ')
[ "$count" -gt 0 ] || die "$TARBALL 里没有文件"

if [ -n "$changed" ]; then
  {
    echo "源码树 $TREE 与“$(basename "$TARBALL") + $(basename "$PATCH")”不一致，下列文件缺失或内容不同："
    printf '%s\n' "$changed" | sed 's/^\.\//    /'
  } >&2
  die "编译用的源码不是随包补丁描述的那份（GPL 对应源码）。改动要先进仓库里的补丁；然后删掉 $TREE 重新构建（构建脚本会重新解包、打补丁）"
fi
echo "源码核对通过：$TREE 与 $(basename "$TARBALL") + $(basename "$PATCH") 一致 files=$count"
