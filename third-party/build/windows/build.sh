#!/usr/bin/bash
# 构建随应用分发的 QEMU 10.0.16 (456vm)。在 MSYS2 UCRT64 shell 中运行：
#   W=/c/build; 把本目录全部文件（含 licenses/ 子目录）与 qemu-10.0.16.tar.xz (https://download.qemu.org) 放到 $W 后执行 bash $W/build.sh
# 产物安装到 $W/inst，再用 bundle.sh 收集为可分发目录 $W/bundle。
# 之后补丁有改动时不必从头构建：把新补丁放到 $W，运行 rebuild.sh（不要手工改 $W/qemu-10.0.16/ 里的源文件）。
set -ex
W=${W:-/c/build}
V=${V:-qemu-10.0.16}
export W V
cd $W
rm -rf $V inst
# 解包、打补丁、换安装器图标：只在 source-tree.sh 里做，bundle.sh 打包前用同一段逻辑重做一遍，
# 核对编译用的源码树就是“官方源码包 + 随包的补丁”（GPL 对应源码）。
bash $W/source-tree.sh prepare
cd $V
mkdir build && cd build
../configure --prefix=$W/inst --target-list=x86_64-softmmu \
  --enable-whpx --enable-sdl --disable-sdl-image --disable-gtk --disable-vte \
  --disable-docs --disable-werror --disable-guest-agent --disable-capstone \
  --disable-curl --disable-libssh --disable-gnutls --disable-vnc --disable-spice \
  --disable-dbus-display --disable-opengl --disable-virglrenderer \
  --with-pkgversion=456vm
# QEMU 10.0 自带的部分测试程序在 MSYS2 GCC 16 下链接失败（qemu_ftruncate64 未定义），它们不随应用分发：
# 继续编译其余目标，确认模拟器本体已生成后，跳过重建直接安装
make -j"$(nproc)" -k || echo "note: some test programs failed to link (not shipped)"
test -f qemu-system-x86_64.exe && test -f qemu-img.exe
./pyvenv/bin/meson install --no-rebuild
# 构建记录 $W/inst/BUILDINFO.txt：所用补丁与源码包的 SHA-256。bundle.sh 没有它、或它与 $W 里的补丁对不上就拒绝打包
bash $W/source-tree.sh stamp
echo BUILD_RC=0
