#!/usr/bin/bash
# 增量构建随应用分发的 QEMU（Windows）：补丁改了、而 $W 里已有 build.sh 完整构建过的源码树时用，不必从头 configure。
# 在 MSYS2 UCRT64 shell 中运行：
#   把仓库里最新的 456vm-qemu-10.0.16.patch（以及本目录其他有改动的文件）覆盖到 $W，然后 W=/c/build bash $W/rebuild.sh
#
# 不要手工把改好的源文件覆盖进 $W/qemu-10.0.16/ 再 make：那样补丁文件与编译的源码对不上，bundle.sh 会拒绝打包
# （见 source-tree.sh）。改动先进仓库里的补丁，由本脚本按补丁更新源码树：
#   1. source-tree.sh sync：把源码树改成“官方源码包 + 当前补丁”，只覆盖内容不同的文件，并作废旧的构建记录；
#   2. make 只重编受影响的文件，安装到 $W/inst；
#   3. source-tree.sh stamp：写 $W/inst/BUILDINFO.txt。
# 之后照常运行 bundle.sh。
set -ex
W=${W:-/c/build}
V=${V:-qemu-10.0.16}
export W V
test -d $W/$V/build || { echo "没有 $W/$V/build：先用 build.sh 完整构建一次" >&2; exit 1; }
bash $W/source-tree.sh sync
cd $W/$V/build
# 只编随包分发的三个程序（不编 QEMU 自带的测试程序，所以不需要 build.sh 里的 -k）。任何一个编译或链接失败都在这里停下：
# 否则 build/ 里上一次的旧程序还在，会被当成新的装进 $W/inst 并写上新的构建记录。
make -j"$(nproc)" qemu-system-x86_64.exe qemu-system-x86_64w.exe qemu-img.exe
./pyvenv/bin/meson install --no-rebuild
bash $W/source-tree.sh stamp
echo REBUILD_RC=0
