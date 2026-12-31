#!/usr/bin/bash
# 在 Windows x64 构建机上安装 MSYS2 (https://www.msys2.org，默认 C:\msys64) 后，于 UCRT64 shell 中执行一次。
set -ex
pacman -Syuu --noconfirm --disable-download-timeout
pacman -Syuu --noconfirm --disable-download-timeout
P=mingw-w64-ucrt-x86_64
pacman -S --needed --noconfirm --disable-download-timeout base-devel git bison flex diffutils make \
  $P-toolchain $P-glib2 $P-ninja $P-pixman $P-pkgconf $P-python $P-python-pip $P-SDL2 $P-zstd $P-dtc $P-ntldd
