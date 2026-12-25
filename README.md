# 456 虚拟系统（456 VM）— 官方公开分发与开源组件合规仓库

**语言导航 / Language**：[简体中文](#简体中文说明) · [繁體中文](#繁體中文概覽) · [English](#english-overview) · [Русский](#обзор-на-русском)

- **官方网站**：https://456.com.cn
- **官方下载中心**：https://456.com.cn/download
- **使用帮助中心**：https://456.com.cn/help
- **联系客服**：https://456.com.cn/contact
- **GitHub Releases**：https://github.com/chaoren999/456vm/releases

---

## 简体中文说明

456 虚拟系统是一款面向多账号隔离办公、跨境业务与独立测试场景的桌面虚拟机软件，支持 **Windows 10/11（64 位）** 与 **macOS 13+（Apple Silicon）**。
每个虚拟机环境拥有独立的虚拟磁盘、系统环境与独立代理网络通道（支持 `SOCKS5` / `HTTP` 代理，代理断开即断网），减少多环境之间的参数与网络串扰。

本仓库是 456 虚拟系统的官方公开分发镜像与第三方开源组件合规仓库，仅承载：
1. 官方已签名校验的最新正式版 Windows / macOS 客户端安装包（位于 GitHub Releases）及版本更新记录（`CHANGELOG.md`）；
2. 安装说明、快速上手步骤与安装包 SHA-256 完整性核对方法；
3. 随客户端分发的 GPL / LGPL 第三方开源软件许可证说明（`THIRD-PARTY-NOTICES.txt`）、QEMU 修改补丁与可复现构建脚本（`third-party/`），以及每个版本在 Releases 中同步提供的代理组件完整对应源码包（`456vm-proxycore-src-<版本>.tar.gz`）。

### 最新正式版下载

| 平台 | 最新版本 | 最低系统要求 | 安装包文件名 | 大小 | 下载入口 |
| --- | --- | --- | --- | --- | --- |
| Windows (x64) | `1.0.30` | Windows 10 / 11 64 位 | `456vm-setup-1.0.30-20261225.exe` | 66.8 MB | [官方高速下载](https://iso.456.com.cn/456vm-setup-1.0.30-20261225.exe) · [GitHub 下载](https://github.com/chaoren999/456vm/releases/download/v1.0.30/456vm-setup-1.0.30-20261225.exe) |
| macOS (Apple Silicon) | `1.0.30` | macOS 13 | `456vm-1.0.30-mac-20261225.dmg` | 43.8 MB | [官方高速下载](https://iso.456.com.cn/456vm-1.0.30-mac-20261225.dmg) · [GitHub 下载](https://github.com/chaoren999/456vm/releases/download/v1.0.30/456vm-1.0.30-mac-20261225.dmg) |
| Linux (x86_64 KVM) | `1.0.30` | Ubuntu 22.04+ / Debian 12+ x86_64 (KVM) | `456vm-1.0.30-linux-amd64-20261225.tar.gz` | 36.7 MB | [官方高速下载](https://iso.456.com.cn/456vm-1.0.30-linux-amd64-20261225.tar.gz) · [GitHub 下载](https://github.com/chaoren999/456vm/releases/download/v1.0.30/456vm-1.0.30-linux-amd64-20261225.tar.gz) |

> 各安装包的完整 SHA-256 校验值见下方 `CHANGELOG.md`、官网下载中心 `https://456.com.cn/download` 或对应 GitHub Release 中的 `SHA256SUMS.txt`。

### 快速上手四步指南

1. **安装客户端与开启硬件虚拟化**
   - Windows 用户：确认系统为 64 位 Windows 10 22H2 或 Windows 11，在 BIOS 中开启虚拟化并按向导启用 Windows 虚拟机监控程序平台（详见 `https://456.com.cn/help/windows`）。
   - Mac 用户：支持 Apple Silicon（M1/M2/M3/M4）且系统为 macOS 13 及以上，安装包经 Apple Developer ID 签名与公证，拖入“应用程序”即可运行（详见 `https://456.com.cn/help/mac`）。
2. **下载官方系统母盘镜像**
   - 打开客户端后，在镜像管理中一键拉取经数字签名校验的官方预制系统镜像（详见 `https://456.com.cn/help/first-image`）。
3. **绑定独立代理网络**
   - 新建环境时填写 `SOCKS5` 或 `HTTP` 代理（格式示例：`socks5://user:pass@1.2.3.4:1080`），客户端内置连通性检测，代理断开即断网（详见 `https://456.com.cn/help/proxy`）。
4. **启动独立隔离环境**
   - 启动虚拟机即可进入独立桌面环境。激活兑换码、更换设备与常见故障排查请查阅 `https://456.com.cn/help/redeem`、`https://456.com.cn/help/switch-device` 与 `https://456.com.cn/help/errors`。

### 安装包 SHA-256 完整性校验

请只从官网下载中心（`https://456.com.cn/download`）或本官方 GitHub 仓库下载客户端安装包。下载后可在终端核对 SHA-256 摘要：

- **macOS / Linux**：
  ```bash
  shasum -a 256 456vm-*.dmg
  # 或直接对照同 Release 下载的 SHA256SUMS.txt：
  shasum -a 256 -c SHA256SUMS.txt --ignore-missing
  ```
- **Windows PowerShell**：
  ```powershell
  Get-FileHash .\456vm-setup-*.exe -Algorithm SHA256
  ```

### 第三方开源组件合规说明（`third-party/`）

- 456 虚拟系统的用户界面与后台管理服务（`vmmanager`）为专有闭源软件；随安装包一并分发的第三方开源组件（QEMU、固件与依赖库、独立进程代理组件 `456vm-proxycore`）均严格遵循各自的开源许可证（GPL-2.0、LGPL-2.1/3.0、GPL-3.0-or-later 等）。
- 完整的第三方许可证汇总见根目录 [`THIRD-PARTY-NOTICES.txt`](./THIRD-PARTY-NOTICES.txt)。
- 我们对 QEMU 的全部补丁、可复现构建脚本与三年书面源码提供承诺位于 [`third-party/`](./third-party/)（目录结构与安装包内 `licenses/` 保持一致，可在 `third-party/build/` 原地核对与构建）。
- 每个正式版本的 `456vm-proxycore`（基于 `sing-box`，GPL-3.0-or-later）完整对应源码包 `456vm-proxycore-src-<版本>.tar.gz` 均随同版本安装包同步发布在 GitHub Releases 与官方下载源 `https://iso.456.com.cn/`。

---

## 繁體中文概覽

456 虛擬系統是一款支援 **Windows 10/11（64 位元）** 與 **macOS 13+（Apple Silicon）** 的桌面虛擬機軟體，每個環境具備獨立磁碟與獨立代理網路通道（代理中斷即斷網）。

- 官方網站與繁體下載中心：https://456.com.cn/zh-tw/download
- 使用說明與常見問題：https://456.com.cn/zh-tw/help
- 本倉庫提供官方正式版安裝包鏡像（GitHub Releases）、SHA-256 校驗清單（`SHA256SUMS.txt`）以及隨附 GPL / LGPL 開源元件的補丁、建置腳本（`third-party/`）與 `456vm-proxycore-src-<版本>.tar.gz` 完整對應原始碼。

---

## English Overview

**456 VM** is a desktop virtual machine manager for **Windows 10/11 (x64)** and **macOS 13+ (Apple Silicon)**. Each profile runs in its own isolated virtual disk and dedicated proxy tunnel (`SOCKS5` / `HTTP`, fail-closed when the proxy disconnects).

- Official Website & Downloads: https://456.com.cn/en/download
- Documentation & Help Center: https://456.com.cn/en/help
- Open-Source Compliance: The 456 VM UI and `vmmanager` service are proprietary software. Third-party open-source components shipped alongside the app—QEMU (GPL-2.0 / LGPL) and the standalone proxy helper `456vm-proxycore` (GPL-3.0-or-later)—are accompanied by full license texts ([`THIRD-PARTY-NOTICES.txt`](./THIRD-PARTY-NOTICES.txt)), QEMU patches and reproducible build scripts ([`third-party/`](./third-party/)), and the complete corresponding source archive `456vm-proxycore-src-<version>.tar.gz` attached to every Release.

---

## Обзор на русском

**456 VM** — настольная система виртуальных машин для **Windows 10/11 (x64)** и **macOS 13+ (Apple Silicon)**. Каждый профиль работает с отдельным виртуальным диском и выделенным прокси-каналом (`SOCKS5` / `HTTP`, блокировка трафика при разрыве прокси).

- Официальный сайт и загрузка: https://456.com.cn/ru/download
- Справочный центр: https://456.com.cn/ru/help
- Открытые компоненты (GPL / LGPL): уведомления о лицензиях находятся в [`THIRD-PARTY-NOTICES.txt`](./THIRD-PARTY-NOTICES.txt), патчи и скрипты сборки QEMU — в [`third-party/`](./third-party/), а полный исходный код прокси-компонента `456vm-proxycore-src-<версия>.tar.gz` публикуется в каждом выпуске GitHub Releases.
