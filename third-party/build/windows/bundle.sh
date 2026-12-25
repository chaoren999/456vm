#!/usr/bin/bash
# 把 build.sh 安装到 $W/inst 的 QEMU 与依赖 DLL、x86_64 固件收集到 $W/bundle（即应用目录下的 qemu 子目录）。
# $W/edk2-x86_64-code.fd 及其变体须先经 ovmf_variants.py 处理（456 开机 Logo + 按厂商改写固件身份）。
#
# 许可证（GPL 义务）：QEMU 以 GPL-2.0 发布，随二进制分发时必须带上许可证文本，并提供完整对应源码或书面承诺。
# 本脚本把下列内容放进 $B/licenses（安装后是 安装目录\qemu\licenses\），build-installer.sh 检查它们存在：
#   SOURCE-OFFER.txt、FIRMWARE.txt   书面的源码提供承诺与固件说明（本目录 licenses/ 下的两个文件）
#   BUILDINFO.txt   构建记录（build.sh / rebuild.sh 写入 $W/inst）：所用补丁与官方源码包的 SHA-256
#   qemu/        QEMU 的 COPYING、COPYING.LIB、LICENSE 与我们的补丁 456vm-<版本>.patch
#   build/       构建脚本（msys2-setup.sh、build.sh、rebuild.sh、source-tree.sh、bundle.sh、ovmf_variants.py）与 build.sh 用到的
#                安装器图标 456vm.ico：GPL 所说的“控制编译与安装的脚本”
# 随包的补丁必须就是这份二进制的对应源码：开工前由 source-tree.sh verify 核对——$W/inst 里的 QEMU 是按 $W 里这份补丁构建的
# （BUILDINFO.txt 的 patch=），而且编译用的源码树 $W/<版本> 就是“官方源码包 + 这份补丁”。对不上就不出包
# （例如手工改了源码树、或换了补丁而没有重新构建）；先用 build.sh 或 rebuild.sh 重新构建。
#   firmware/    固件与启动 ROM 的许可证（SeaBIOS、iPXE、qboot、EDK II），取自 QEMU 源码包的 roms/ 与 pc-bios/README
#   msys2/       随附 DLL 所属 MSYS2 软件包的许可证文件，PACKAGES.txt 列出每个 DLL 的软件包、版本与许可证
# 与 build.sh 一样，本目录全部文件（含 licenses/）与 qemu-10.0.16.tar.xz 都要先放到 $W。
set -ex
W=${W:-/c/build}
V=${V:-qemu-10.0.16}
B=$W/bundle
export W V
rm -rf $B && mkdir -p $B
bash $W/source-tree.sh verify
cd $W/inst
ls
cp qemu-system-x86_64.exe qemu-system-x86_64w.exe qemu-img.exe $B/ 2>/dev/null || cp qemu-system-x86_64.exe qemu-img.exe $B/
for exe in $B/*.exe; do
  ntldd -R "$exe" | grep -i ucrt64 | sed -E 's/.*=> (.*\.dll).*/\1/' | tr '\\' '/' ;
done | sort -u > $W/dlls.txt
cat $W/dlls.txt
while read -r dll; do cp "$(cygpath -u "$dll")" $B/; done < $W/dlls.txt
# MSYS2 的 SDL2 是 sdl2-compat，运行时再动态加载 SDL3.dll（ntldd 查不到），缺了它 QEMU 会卡在隐藏的错误对话框
cp /ucrt64/bin/SDL3.dll $B/
mkdir -p $B/share
cp -r share/* $B/share/ 2>/dev/null || true
ls $B/share | head -50
cd $B/share
rm -f edk2-aarch64-* edk2-arm-* edk2-riscv-* edk2-loongarch64-* edk2-i386-code.fd edk2-i386-secure-code.fd \
      s390-* slof.bin skiboot.lid u-boot* opensbi-* hppa-firmware* palcode-* openbios-* QEMU,* qemu_vga.ndrv \
      npcm*.bin petalogix-* bamboo.dtb canyonlands.dtb vof*.bin pnv-* *.dtb 2>/dev/null || true
cp $W/edk2-x86_64-code.fd $B/share/edk2-x86_64-code.fd
# ovmf_variants.py 生成的按厂商改写固件厂商名 / ACPI OEM ID 的变体（应用按机型选用，缺失时回退上面的通用镜像）
for f in $W/edk2-x86_64-code-*.fd; do [ -f "$f" ] && cp "$f" $B/share/; done
# 变体必须齐全、完整，而且就是由包里这份通用固件生成的（审计 R19-9）。上面的通配符复制在一个变体都没有时照样成功，
# 应用找不到变体又会静默退回通用固件：那样的环境功能一切正常，只是固件厂商名成了 "EDK II"，与整机身份对不上。
# 核对不改任何文件；不过就停在这里：先运行 python3 $W/ovmf_variants.py $W/edk2-x86_64-code.fd 重新生成全部变体。
python3 $W/ovmf_variants.py $B/share/edk2-x86_64-code.fd --check
mkdir -p $B/share/icons/hicolor/32x32/apps $B/share/icons/hicolor/128x128/apps
cp $W/qemu.bmp $B/share/icons/hicolor/32x32/apps/qemu.bmp
cp $W/qemu.png $B/share/icons/hicolor/128x128/apps/qemu.png

# ---- 许可证、补丁、构建脚本与源码提供承诺 ----
L=$B/licenses
mkdir -p $L/qemu $L/build $L/firmware $L/msys2
cp $W/licenses/SOURCE-OFFER.txt $W/licenses/FIRMWARE.txt $L/
cp $W/$V/COPYING $W/$V/COPYING.LIB $W/$V/LICENSE $L/qemu/
cp $W/456vm-$V.patch $L/qemu/
cp $W/inst/BUILDINFO.txt $L/
cp $W/msys2-setup.sh $W/build.sh $W/rebuild.sh $W/source-tree.sh $W/bundle.sh $W/ovmf_variants.py $W/456vm.ico $L/build/
# 固件许可证：build.sh 解压源码时跳过了 roms/（里面的符号链接在 Windows 上解不开），这里只取出许可证文件（普通文件）
FW=$W/fw-licenses
rm -rf $FW && mkdir -p $FW
tar xf $W/$V.tar.xz -C $FW $V/roms/seabios/COPYING $V/roms/seabios/COPYING.LESSER \
  $V/roms/ipxe/COPYING $V/roms/ipxe/COPYING.GPLv2 $V/roms/ipxe/COPYING.UBDL \
  $V/roms/qboot/LICENSE $V/roms/edk2/License.txt $V/pc-bios/README
mkdir -p $L/firmware/seabios $L/firmware/ipxe $L/firmware/qboot $L/firmware/edk2
cp $FW/$V/roms/seabios/COPYING $FW/$V/roms/seabios/COPYING.LESSER $L/firmware/seabios/
cp $FW/$V/roms/ipxe/COPYING $FW/$V/roms/ipxe/COPYING.GPLv2 $FW/$V/roms/ipxe/COPYING.UBDL $L/firmware/ipxe/
cp $FW/$V/roms/qboot/LICENSE $L/firmware/qboot/
cp $FW/$V/roms/edk2/License.txt $L/firmware/edk2/
cp $FW/$V/pc-bios/README $L/firmware/README.pc-bios.txt
if [ -f $B/share/edk2-licenses.txt ]; then cp $B/share/edk2-licenses.txt $L/firmware/; fi
rm -rf $FW
# 随附 DLL 的许可证：按 DLL 查所属软件包，复制 /ucrt64/share/licenses/<包名>/，并记下软件包、版本与许可证
: > $L/msys2/PACKAGES.txt
for dll in $B/*.dll; do
  name=$(basename "$dll")
  pkg=$(pacman -Qqo "/ucrt64/bin/$name" 2>/dev/null | head -1 || true)
  if [ -z "$pkg" ]; then
    echo "$name: (不属于任何 MSYS2 软件包)" >> $L/msys2/PACKAGES.txt
    echo "警告：$name 不属于任何 MSYS2 软件包，请手工补充它的许可证" >&2
    continue
  fi
  ver=$(pacman -Q "$pkg" | cut -d' ' -f2)
  lic=$(LC_ALL=C pacman -Qi "$pkg" | sed -n 's/^Licenses *: *//p')
  short=${pkg#mingw-w64-ucrt-x86_64-}
  echo "$name: $pkg $ver; licenses: $lic; source: https://packages.msys2.org/packages/$pkg" >> $L/msys2/PACKAGES.txt
  if [ -d "/ucrt64/share/licenses/$short" ]; then
    mkdir -p "$L/msys2/$short"
    cp -r "/ucrt64/share/licenses/$short/." "$L/msys2/$short/"
  else
    echo "警告：/ucrt64/share/licenses/$short 不存在，$name 只在 PACKAGES.txt 里列出了许可证名称" >&2
  fi
done
cat $L/msys2/PACKAGES.txt
# 每个检查单独一行：set -e 不会因为 a && b 里的 a 失败而退出
test -s $L/SOURCE-OFFER.txt
test -s $L/qemu/COPYING
test -s $L/qemu/456vm-$V.patch
test -s $L/BUILDINFO.txt
test -s $L/build/source-tree.sh
# 装进包里的补丁就是 BUILDINFO 记下的那一份（上面 verify 之后 $W 里的补丁没有再被换过）
grep -q -x -F "patch=$(sha256sum $L/qemu/456vm-$V.patch | cut -c1-64)" $L/BUILDINFO.txt
test -s $L/firmware/ipxe/COPYING.GPLv2
cd $B
./qemu-system-x86_64.exe --version
./qemu-system-x86_64.exe -cpu help | grep -iE "^ *x86 (host|max|Nehalem) " || true
./qemu-system-x86_64.exe -device nvme,help | grep -E " model=| firmware-version=" || true
./qemu-system-x86_64.exe -display help
du -sh $B
echo BUNDLE_RC=0
