# 第三方开源组件补丁与构建脚本 / Third-Party Open-Source Patches & Build Scripts

本目录存放随 456 虚拟系统（456 VM）客户端安装包公开提供的 GPL / LGPL 第三方开源组件说明、QEMU 补丁与可复现构建脚本：

- `SOURCE-OFFER.txt`：QEMU、固件、依赖库与 `456vm-proxycore` 的源码获取方式及三年书面承诺（中英双语）。
- `FIRMWARE.txt`：随附网卡启动 ROM（iPXE）、SeaBIOS 与 UEFI（EDK II）固件来源与许可证说明。
- `qemu/456vm-qemu-11.1.4-macos-cocoa.patch`：Mac 版 QEMU 11.1.4 补丁。
- `qemu/456vm-qemu-10.0.16.patch`：Windows 版 QEMU 10.0.16 补丁。
- `build/build-macos-portable.sh`、`build/verify-source-tree.sh`、`build/qemu.plist`：Mac 版 QEMU 原地校验与可复现静态构建脚本（可在 `third-party/build/` 目录直接执行）。
- `build/windows/`：Windows 版 MSYS2 环境准备、源码树哈希核对、打补丁与构建打包脚本。

独立代理组件 `456vm-proxycore`（基于 `sing-box`，GPL-3.0-or-later）每个正式版本的完整对应源码包 `456vm-proxycore-src-<版本>.tar.gz` 可从以下位置免费下载：
- 官方下载源：https://iso.456.com.cn/456vm-proxycore-src-<版本>.tar.gz
- 官方 GitHub 仓库与 Releases：https://github.com/chaoren999/456vm
