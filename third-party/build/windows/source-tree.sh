#!/usr/bin/bash
# Windows 版 QEMU 的源码树与补丁的对应关系（GPL-2.0 的“完整对应源码”）。build.sh、rebuild.sh、bundle.sh 调用，不单独使用。
#
# 随安装包分发的 licenses\SOURCE-OFFER.txt 承诺：完整对应源码 = 官方源码包 + licenses\qemu\ 里的补丁 + 构建脚本。
# 这句话只有在“编译用的源码树就是 官方源码包 + 这份补丁”时才成立。以前 bundle.sh 只把 $W 里现成的补丁文件
# 复制进安装包，不看它与编译的源码是否一致：增量构建时改了源码树而没换补丁（或换了补丁而没重新编译），
# 发出去的补丁就不是那份二进制的对应源码，而且没有任何检查会报错。
#
# 用法：W=/c/build [V=qemu-10.0.16] bash $W/source-tree.sh <子命令>
#   prepare   解出官方源码包、打补丁、换安装器图标，得到 $W/${V}（build.sh 用；$W/$V 必须不存在）
#   sync      把已有的 $W/$V 改成与“官方源码包 + 当前补丁”一致：只覆盖内容不同的文件（它们的修改时间随之更新，
#             make 只重编这些文件），并删掉 $W/inst/BUILDINFO.txt（重新编译、安装后由 stamp 重写）。rebuild.sh 用
#   stamp     编译、安装成功后写 $W/inst/BUILDINFO.txt：记下所用补丁与源码包的 SHA-256
#   verify    打包前的核对，任何一项不满足都以非 0 退出：
#               0. $W 里的源码包就是上游发布的那一份（SHA-256 等于下面 OFFICIAL_SOURCES 钉死的值；四个子命令都先做这一项），
#                  BUILDINFO.txt 的 source_sha256= 也是它（二进制是从这份源码包构建的）；
#               1. $W/inst/BUILDINFO.txt 的 patch= 等于 $W 里补丁文件的 SHA-256（二进制是按这份补丁构建的）；
#               2. “官方源码包 + 这份补丁”的每个文件都原样在 $W/$V 里（源码树没有被另外改过）。
#             第 2 项要把源码包重新解一遍，需要几分钟。
#
# 只用 coreutils / findutils / tar / patch（msys2-setup.sh 都装了）；在 Mac 上也能运行（scripts/qemu/test_licenses.py 的测试）。
set -eu
die() { echo "错误：$*" >&2; exit 1; }

W=${W:-/c/build}
V=${V:-qemu-10.0.16}
TARBALL=$W/$V.tar.xz
PATCH=$W/456vm-$V.patch
ICON=$W/456vm.ico
INFO=$W/inst/BUILDINFO.txt
REF=$W/.source-ref

if command -v sha256sum >/dev/null 2>&1; then SHA="sha256sum"; else SHA="shasum -a 256"; fi
sha_of() { $SHA "$1" | cut -c1-64; }

# 官方源码包的 SHA-256，每行“文件名 校验值”。随包的 SOURCE-OFFER.txt 承诺对应源码是“官方源码包 + 补丁 + 构建脚本”：
# $W 里那个 tar.xz 不是上游发布的那一份（镜像站的包、下载坏了又重新打的包、改过源码后重新打成同名的包）时，
# prepare / verify 的参照树都出自它，补丁与源码树照样“对得上”，没有别的检查能发现。所以这里钉死校验值，
# 四个子命令开工前都要核对（need_inputs），对不上就不解包、不写构建记录、不放行打包。
# 换 QEMU 版本时：下载上游的 .tar.xz 与 .tar.xz.sig，用 QEMU 发布密钥
# （CEAC C9E1 5534 EBAB B82D 3FA0 3353 C9CE F108 B584）验过签名，再把新包的 SHA-256 加到这里。
# qemu-10.0.16.tar.xz 的值在 2026-12-08 按上游 .sig 核对过。scripts/windows/build-installer.sh 也读这张表（核对 BUILDINFO）。
OFFICIAL_SOURCES="
qemu-10.0.16.tar.xz 6b7fb4f4b68a5c499daf711ef5f73e6a0577f050ab95d49377459e67bbb41812
"

# official_sha FILE：表里 FILE 的校验值；没有这一行时什么都不打印。
official_sha() {
  printf '%s\n' "$OFFICIAL_SOURCES" | sed -n "s/^$1 \([0-9a-f]\{64\}\)\$/\1/p" | tail -n 1
}

need_inputs() {
  local f want got
  for f in "$TARBALL" "$PATCH" "$ICON"; do
    [ -s "$f" ] || die "缺少 ${f}（把 scripts/qemu 的全部文件与官方源码包放到 ${W}，见 README.md）"
  done
  want=$(official_sha "$V.tar.xz")
  [ -n "$want" ] || die "source-tree.sh 里没有 $V.tar.xz 的官方校验值：先按上游的 .sig 验过源码包，再把它的 SHA-256 加到 OFFICIAL_SOURCES"
  got=$(sha_of "$TARBALL")
  [ "$got" = "$want" ] || die "$TARBALL 不是官方源码包（SHA-256 是 ${got}，上游发布的 $V.tar.xz 是 ${want}）。从 https://download.qemu.org/ 重新下载并校验 .sig；随包的 SOURCE-OFFER.txt 承诺对应源码是官方源码包 + 补丁"
}

# prepare_into DIR：在 DIR 下得到 ${V}（官方源码包 + 补丁 + 安装器图标）。build.sh 的源码准备只有这一处，
# verify / sync 用同一个函数重做一遍来对照，所以两边不会走样。
prepare_into() {
  local dest=$1
  [ ! -e "$dest/$V" ] || die "$dest/$V 已存在"
  mkdir -p "$dest"
  # 源码包内 roms/ 与 tests/lcitool 的符号链接在 Windows 上解不开，跳过后单独取出构建需要的 Makefile.include
  tar xf "$TARBALL" -C "$dest" --exclude="$V/roms" --exclude="$V/tests/lcitool" 2>"$dest/tar.err" \
    || echo "tar warnings: $(wc -l < "$dest/tar.err")"
  rm -f "$dest/tar.err"
  tar xf "$TARBALL" -C "$dest" "$V/tests/lcitool/Makefile.include"
  [ -d "$dest/$V" ] || die "$TARBALL 里没有顶层目录 $V"
  (cd "$dest/$V" && patch -p1 < "$PATCH")
  cp "$ICON" "$dest/$V/pc-bios/qemu-nsis.ico"
}

# manifest DIR：DIR 下全部普通文件的“SHA-256  ./路径”，整行排序（comm 要求）。
manifest() {
  (cd "$1" && find . -type f -print0 | xargs -0 $SHA) | sed 's/^\([0-9a-f]\{64\}\) [ *]/\1  /' | LC_ALL=C sort
}

# differing REFDIR TREE：REFDIR 里有、而 TREE 里缺失或内容不同的文件（每行一个 ./路径）。
# 只看这一个方向：TREE 里多出来的文件（build/、__pycache__ 等构建产物）不算差异。
differing() {
  local ref=$1 tree=$2
  manifest "$ref" > "$W/.source-ref.sha256"
  (cd "$tree" && sed 's/^[0-9a-f]\{64\}  //' "$W/.source-ref.sha256" | tr '\n' '\0' | xargs -0 $SHA 2>/dev/null || true) \
    | sed 's/^\([0-9a-f]\{64\}\) [ *]/\1  /' | LC_ALL=C sort > "$W/.source-tree.sha256"
  LC_ALL=C comm -23 "$W/.source-ref.sha256" "$W/.source-tree.sha256" | sed 's/^[0-9a-f]\{64\}  //' | LC_ALL=C sort
  rm -f "$W/.source-ref.sha256" "$W/.source-tree.sha256"
}

build_reference() {
  need_inputs
  [ -d "$W/$V" ] || die "没有源码树 $W/${V}：先用 build.sh 完整构建一次"
  rm -rf "$REF"
  prepare_into "$REF" >/dev/null
}

cmd_prepare() {
  need_inputs
  prepare_into "$W"
}

cmd_sync() {
  build_reference
  # 源码树要变了：旧的构建记录作废，重新编译、安装成功后由 stamp 重写（中途失败就没有记录，bundle.sh 拒绝打包）
  rm -f "$INFO"
  local changed n=0 f
  changed=$(differing "$REF/$V" "$W/$V")
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    mkdir -p "$W/$V/$(dirname "$f")"
    cp "$REF/$V/$f" "$W/$V/$f"
    echo "  更新 ${f#./}"
    n=$((n + 1))
  done <<EOF
$changed
EOF
  rm -rf "$REF"
  echo "源码树 $W/$V 已与 $V.tar.xz + 456vm-$V.patch 一致（更新了 $n 个文件）"
}

cmd_stamp() {
  need_inputs
  [ -d "$W/inst" ] || die "没有安装目录 $W/inst：先编译并安装"
  {
    echo "built_at=$(date '+%Y-%m-%dT%H:%M:%S%z')"
    echo "source=$V.tar.xz"
    echo "source_sha256=$(sha_of "$TARBALL")"
    echo "patch_file=456vm-$V.patch"
    echo "patch=$(sha_of "$PATCH")"
  } > "$INFO"
  cat "$INFO"
}

cmd_verify() {
  need_inputs
  local redo="用 build.sh 完整构建，或用 rebuild.sh 增量构建（它会让源码树与补丁重新一致并重写构建记录）"
  [ -f "$INFO" ] || die "$INFO 不存在：无法确认 $W/inst 里的 QEMU 是按 $PATCH 构建的（GPL 对应源码）。$redo"
  local built now
  built=$(sed -n 's/^patch=//p' "$INFO" | tail -n 1)
  now=$(sha_of "$PATCH")
  [ -n "$built" ] || die "$INFO 里没有 patch= 行。$redo"
  [ "$built" = "$now" ] || die "QEMU 是按另一版补丁构建的（BUILDINFO patch=${built}，$PATCH 是 ${now}），随包的补丁就不是对应源码。$redo"
  local built_src want_src
  built_src=$(sed -n 's/^source_sha256=//p' "$INFO" | tail -n 1)
  want_src=$(official_sha "$V.tar.xz")
  [ "$built_src" = "$want_src" ] || die "QEMU 不是从官方源码包构建的（BUILDINFO source_sha256=${built_src:-无}，上游发布的 $V.tar.xz 是 ${want_src}）。$redo"
  build_reference
  local changed
  changed=$(differing "$REF/$V" "$W/$V")
  rm -rf "$REF"
  if [ -n "$changed" ]; then
    {
      echo "源码树 $W/$V 与“$V.tar.xz + 456vm-$V.patch”不一致，下列文件缺失或内容不同："
      printf '%s\n' "$changed" | sed 's/^\.\//    /'
    } >&2
    die "编译用的源码不是随包补丁描述的那份（GPL 对应源码）。改动要先进仓库里的补丁，再把补丁放到 ${W}，然后$redo"
  fi
  echo "QEMU 源码核对通过：补丁 ${now:0:12}…，源码树与 $V.tar.xz + 456vm-$V.patch 一致"
}

case "${1:-}" in
  prepare) cmd_prepare ;;
  sync) cmd_sync ;;
  stamp) cmd_stamp ;;
  verify) cmd_verify ;;
  *) echo "用法：W=<工作目录> bash $0 prepare|sync|stamp|verify" >&2; exit 2 ;;
esac
