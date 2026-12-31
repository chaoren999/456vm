# 版本更新记录 / Changelog

本文件由签名版本清单 `releases.json` 自动生成。

## v1.0.32 (2026-12-31)

- **Windows (x64)**：`456vm-setup-1.0.32-20261231.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`71b550ac3a25d9cb8fadac7fe270df37cb137639eafaf8b8a8324e5cadd68d56`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.32-20261231.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.32)
  - 修复非英语 Windows 环境初始化时语言组件挂载超时失败（ERR_LANGPACK_ATTACH）及空间守护暂停/恢复控制通道冲突问题。
  - [zh-TW] 修復非英語 Windows 環境初始化時語言組件掛載逾時失敗（ERR_LANGPACK_ATTACH）及空間守護暫停/恢復控制通道衝突問題。
  - [en-US] Fixed language media hot-plug timeout (ERR_LANGPACK_ATTACH) during non-English Windows initialization and disk-guard pause/resume QMP channel contention.
  - [ru-RU] Исправлена ошибка тайм-аута подключения языкового носителя (ERR_LANGPACK_ATTACH) при инициализации неанглоязычных сред Windows и конфликт канала управления QMP при паузе/возобновлении.
- **macOS (Apple Silicon)**：`456vm-1.0.32-mac-20261231.dmg`（最低系统：macOS 13，SHA-256：`fb059b90dc9caf04a9b745a0db3cd8611ffca6df4aa66b5f571f779738b1f55c`）— [官方下载](https://iso.456.com.cn/456vm-1.0.32-mac-20261231.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.32)
  - 修复非英语 Windows 环境初始化时语言组件挂载超时失败（ERR_LANGPACK_ATTACH）及空间守护暂停/恢复控制通道冲突问题。
  - [zh-TW] 修復非英語 Windows 環境初始化時語言組件掛載逾時失敗（ERR_LANGPACK_ATTACH）及空間守護暫停/恢復控制通道衝突問題。
  - [en-US] Fixed language media hot-plug timeout (ERR_LANGPACK_ATTACH) during non-English Windows initialization and disk-guard pause/resume QMP channel contention.
  - [ru-RU] Исправлена ошибка тайм-аута подключения языкового носителя (ERR_LANGPACK_ATTACH) при инициализации неанглоязычных сред Windows и конфликт канала управления QMP при паузе/возобновлении.
- **Linux (x86_64 KVM)**：`456vm-1.0.32-linux-amd64-20261231.tar.gz`（最低系统：Ubuntu 22.04 / Debian 12 (x86_64 KVM)，SHA-256：`d20e6ba56cce06f9bf697e728981152b9ce5a8ba41a731b5f8490a336adde765`）— [官方下载](https://iso.456.com.cn/456vm-1.0.32-linux-amd64-20261231.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.32)
  - 修复非英语 Windows 环境初始化时语言组件挂载超时失败（ERR_LANGPACK_ATTACH）及空间守护暂停/恢复控制通道冲突问题。
  - [zh-TW] 修復非英語 Windows 環境初始化時語言組件掛載逾時失敗（ERR_LANGPACK_ATTACH）及空間守護暫停/恢復控制通道衝突問題。
  - [en-US] Fixed language media hot-plug timeout (ERR_LANGPACK_ATTACH) during non-English Windows initialization and disk-guard pause/resume QMP channel contention.
  - [ru-RU] Исправлена ошибка тайм-аута подключения языкового носителя (ERR_LANGPACK_ATTACH) при инициализации неанглоязычных сред Windows и конфликт канала управления QMP при паузе/возобновлении.
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.32.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.32.tar.gz

## v1.0.31 (2026-12-26)

- **Windows (x64)**：`456vm-setup-1.0.31-20261226.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`2c0a740eec3b6bfb64ed174d6987020052f6e3a222aadf94b639939d57a72805`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.31-20261226.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.31)
  - 新增宿主机 CPU 与内存实时使用率显示（工作台顶部栏与远程桌面工具栏同步实时刷新）
  - 新增 Linux Web 版后台一键在线平滑自更新与 456vm upgrade 运维命令
  - [zh-TW] 新增宿主機 CPU 與記憶體即時使用率顯示（工作台頂部列與遠端桌面工具列同步即時重新整理）
  - [zh-TW] 新增 Linux Web 版背景一鍵線上升級與 456vm upgrade 維運指令
  - [en-US] Added real-time host CPU and memory usage telemetry in the workspace top bar and remote desktop toolbar
  - [en-US] Added one-click privilege-separated online self-upgrade and 456vm upgrade CLI command for Linux Web Edition
  - [ru-RU] Добавлено отображение загрузки ЦП и памяти хоста в реальном времени на верхней панели и в панели удалённого рабочего стола
  - [ru-RU] Добавлено фоновое онлайн-автообновление в один клик для веб-версии Linux и команда обслуживания 456vm upgrade
- **macOS (Apple Silicon)**：`456vm-1.0.31-mac-20261226.dmg`（最低系统：macOS 13，SHA-256：`08c6813b5e8fdc1341fce8efdd3fe196fee50f1770957c28b4703901a47aa54e`）— [官方下载](https://iso.456.com.cn/456vm-1.0.31-mac-20261226.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.31)
  - 新增宿主机 CPU 与内存实时使用率显示（工作台顶部栏与远程桌面工具栏同步实时刷新）
  - 新增 Linux Web 版后台一键在线平滑自更新与 456vm upgrade 运维命令
  - [zh-TW] 新增宿主機 CPU 與記憶體即時使用率顯示（工作台頂部列與遠端桌面工具列同步即時重新整理）
  - [zh-TW] 新增 Linux Web 版背景一鍵線上升級與 456vm upgrade 維運指令
  - [en-US] Added real-time host CPU and memory usage telemetry in the workspace top bar and remote desktop toolbar
  - [en-US] Added one-click privilege-separated online self-upgrade and 456vm upgrade CLI command for Linux Web Edition
  - [ru-RU] Добавлено отображение загрузки ЦП и памяти хоста в реальном времени на верхней панели и в панели удалённого рабочего стола
  - [ru-RU] Добавлено фоновое онлайн-автообновление в один клик для веб-версии Linux и команда обслуживания 456vm upgrade
- **Linux (x86_64 KVM)**：`456vm-1.0.31-linux-amd64-20261226.tar.gz`（最低系统：Ubuntu 22.04 / Debian 12 (x86_64 KVM)，SHA-256：`5e8b1a1fe0f7561c3b2c009e62983ff03b92b2c6eb36ef8bd2042042603a54ce`）— [官方下载](https://iso.456.com.cn/456vm-1.0.31-linux-amd64-20261226.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.31)
  - 新增宿主机 CPU 与内存实时使用率显示（工作台顶部栏与远程桌面工具栏同步实时刷新）
  - 新增 Linux Web 版后台一键在线平滑自更新与 456vm upgrade 运维命令
  - [zh-TW] 新增宿主機 CPU 與記憶體即時使用率顯示（工作台頂部列與遠端桌面工具列同步即時重新整理）
  - [zh-TW] 新增 Linux Web 版背景一鍵線上升級與 456vm upgrade 維運指令
  - [en-US] Added real-time host CPU and memory usage telemetry in the workspace top bar and remote desktop toolbar
  - [en-US] Added one-click privilege-separated online self-upgrade and 456vm upgrade CLI command for Linux Web Edition
  - [ru-RU] Добавлено отображение загрузки ЦП и памяти хоста в реальном времени на верхней панели и в панели удалённого рабочего стола
  - [ru-RU] Добавлено фоновое онлайн-автообновление в один клик для веб-версии Linux и команда обслуживания 456vm upgrade
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.31.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.31.tar.gz

## v1.0.30 (2026-12-26)

- **Windows (x64)**：`456vm-setup-1.0.30-20261225.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`751ceea0cf811c5b8539b93303864db68d57feb737950206fb3dbe08bf775c72`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.30-20261225.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.30)
  - 系统初始化速度大幅提升（Windows 与 macOS 初始化耗时最高缩短 55%）
  - 虚拟机启动速度、网络吞吐、磁盘缓存与后台能效调度全面优化
  - 修复 Linux Web 控制台下鼠标移至 Windows 任务栏指针消失的问题，并升级高帧率 WebVNC 渲染
  - 强化跨平台主机路径、回环控制通道与代理域名解析隔离安全边界
  - [zh-TW] 系統初始化速度大幅提升（Windows 與 macOS 初始化耗時最高縮短 55%）
  - [zh-TW] 虛擬機啟動速度、網路吞吐、磁碟快取與背景能效排程全面最佳化
  - [zh-TW] 修復 Linux Web 主控台下滑鼠移至 Windows 工作列游標消失的問題，並升級高幀率 WebVNC 渲染
  - [zh-TW] 強化跨平台主機路徑、回環控制通道與代理網域解析隔離安全邊界
  - [en-US] Dramatically accelerated system initialization (up to 55% faster Windows and macOS setup)
  - [en-US] Optimized VM startup latency, network datapath throughput, block caching, and host QoS scheduling
  - [en-US] Fixed disappearing mouse cursor over the Windows taskbar in Linux WebVNC and upgraded Tight rendering
  - [en-US] Hardened cross-platform host-path, loopback IPC, and proxy DNS-pinning isolation boundaries
  - [ru-RU] Значительно ускорена инициализация систем (до 55% быстрее для Windows и macOS)
  - [ru-RU] Оптимизированы скорость запуска ВМ, пропускная способность сети, кэширование дисков и планировщик энергоэффективности
  - [ru-RU] Исправлено исчезновение курсора мыши над панелью задач Windows в Linux WebVNC и ускорен рендеринг Tight
  - [ru-RU] Усилена изоляция путей хоста, локальных каналов управления и DNS-привязки прокси
- **macOS (Apple Silicon)**：`456vm-1.0.30-mac-20261225.dmg`（最低系统：macOS 13，SHA-256：`f0ddca771fbe9d10e586c75671510c27f879560fe1b4ccd1fe69d23e3d03475d`）— [官方下载](https://iso.456.com.cn/456vm-1.0.30-mac-20261225.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.30)
  - 系统初始化速度大幅提升（Windows 与 macOS 初始化耗时最高缩短 55%）
  - 虚拟机启动速度、网络吞吐、磁盘缓存与后台能效调度全面优化
  - 修复 Linux Web 控制台下鼠标移至 Windows 任务栏指针消失的问题，并升级高帧率 WebVNC 渲染
  - 强化跨平台主机路径、回环控制通道与代理域名解析隔离安全边界
  - [zh-TW] 系統初始化速度大幅提升（Windows 與 macOS 初始化耗時最高縮短 55%）
  - [zh-TW] 虛擬機啟動速度、網路吞吐、磁碟快取與背景能效排程全面最佳化
  - [zh-TW] 修復 Linux Web 主控台下滑鼠移至 Windows 工作列游標消失的問題，並升級高幀率 WebVNC 渲染
  - [zh-TW] 強化跨平台主機路徑、回環控制通道與代理網域解析隔離安全邊界
  - [en-US] Dramatically accelerated system initialization (up to 55% faster Windows and macOS setup)
  - [en-US] Optimized VM startup latency, network datapath throughput, block caching, and host QoS scheduling
  - [en-US] Fixed disappearing mouse cursor over the Windows taskbar in Linux WebVNC and upgraded Tight rendering
  - [en-US] Hardened cross-platform host-path, loopback IPC, and proxy DNS-pinning isolation boundaries
  - [ru-RU] Значительно ускорена инициализация систем (до 55% быстрее для Windows и macOS)
  - [ru-RU] Оптимизированы скорость запуска ВМ, пропускная способность сети, кэширование дисков и планировщик энергоэффективности
  - [ru-RU] Исправлено исчезновение курсора мыши над панелью задач Windows в Linux WebVNC и ускорен рендеринг Tight
  - [ru-RU] Усилена изоляция путей хоста, локальных каналов управления и DNS-привязки прокси
- **Linux (x86_64 KVM)**：`456vm-1.0.30-linux-amd64-20261225.tar.gz`（最低系统：Ubuntu 22.04+ / Debian 12+ x86_64 (KVM)，SHA-256：`dc0cc021e441ea6c56c4a1db8c79a68bcfe6d2febe0606727c5976bb6cd427be`）— [官方下载](https://iso.456.com.cn/456vm-1.0.30-linux-amd64-20261225.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.30)
  - 系统初始化速度大幅提升（Windows 与 macOS 初始化耗时最高缩短 55%）
  - 虚拟机启动速度、网络吞吐、磁盘缓存与后台能效调度全面优化
  - 修复 Linux Web 控制台下鼠标移至 Windows 任务栏指针消失的问题，并升级高帧率 WebVNC 渲染
  - 强化跨平台主机路径、回环控制通道与代理域名解析隔离安全边界
  - [zh-TW] 系統初始化速度大幅提升（Windows 與 macOS 初始化耗時最高縮短 55%）
  - [zh-TW] 虛擬機啟動速度、網路吞吐、磁碟快取與背景能效排程全面最佳化
  - [zh-TW] 修復 Linux Web 主控台下滑鼠移至 Windows 工作列游標消失的問題，並升級高幀率 WebVNC 渲染
  - [zh-TW] 強化跨平台主機路徑、回環控制通道與代理網域解析隔離安全邊界
  - [en-US] Dramatically accelerated system initialization (up to 55% faster Windows and macOS setup)
  - [en-US] Optimized VM startup latency, network datapath throughput, block caching, and host QoS scheduling
  - [en-US] Fixed disappearing mouse cursor over the Windows taskbar in Linux WebVNC and upgraded Tight rendering
  - [en-US] Hardened cross-platform host-path, loopback IPC, and proxy DNS-pinning isolation boundaries
  - [ru-RU] Значительно ускорена инициализация систем (до 55% быстрее для Windows и macOS)
  - [ru-RU] Оптимизированы скорость запуска ВМ, пропускная способность сети, кэширование дисков и планировщик энергоэффективности
  - [ru-RU] Исправлено исчезновение курсора мыши над панелью задач Windows в Linux WebVNC и ускорен рендеринг Tight
  - [ru-RU] Усилена изоляция путей хоста, локальных каналов управления и DNS-привязки прокси
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.30.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.30.tar.gz

## v1.0.29 (2026-12-25)

- **Windows (x64)**：`456vm-setup-1.0.29-20261225.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`318bb83137057c47946e736ac42ad32318e82a6b79d03cfb35d035e53956a2d4`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.29-20261225.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.29)
  - 优化默认安装目录与自定义迁移存储路径下的离线母盘识别、安全中心排除与窗口升级接管一致性
  - 修复跨平台剪贴板与文件拖拽传输在极端取消场景下的连接缓冲回收竞态，提升长时间运行稳定性
  - 同步升级内置网页控制台组件，支持远程桌面断开自动重连与免费版 Windows 剪贴板及文件拖拽
  - [zh-TW] 最佳化預設安裝目錄與自訂遷移儲存路徑下的離線母碟識別、安全中心排除與視窗升級接管一致性
  - [zh-TW] 修復跨平台剪貼簿與檔案拖曳傳輸在極端取消場景下的連線緩衝回收競態，提升長時間執行穩定性
  - [zh-TW] 同步升級內建網頁主控台元件，支援遠端桌面斷線自動重連與免費版 Windows 剪貼簿及檔案拖曳
  - [en-US] Aligned offline base-image import, Windows Security exclusions, and macOS window upgrade takeover across default install and relocated storage directories
  - [en-US] Fixed a rare clipboard and drag-and-drop data-channel buffer pool race on cancelled transfers for rock-solid long-running stability
  - [en-US] Updated embedded web console with automatic WebVNC reconnect and FreeVM Windows clipboard & file drag-and-drop support
  - [ru-RU] Согласованы офлайн-импорт базового образа, исключения Безопасности Windows и обновление окна macOS при переносе каталога данных
  - [ru-RU] Устранено состояние гонки пула буферов канала буфера обмена и перетаскивания файлов при отмене передачи
  - [ru-RU] Обновлена встроенная веб-консоль: автоматическое переподключение WebVNC и поддержка буфера обмена и перетаскивания файлов для бесплатных ВМ Windows
- **macOS (Apple Silicon)**：`456vm-1.0.29-mac-20261225.dmg`（最低系统：macOS 13，SHA-256：`cbaad6c51ff399b1c84663c75f2a646a1e9bc9aa67f3af6a086a60660c16ec08`）— [官方下载](https://iso.456.com.cn/456vm-1.0.29-mac-20261225.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.29)
  - 优化默认安装目录与自定义迁移存储路径下的离线母盘识别、安全中心排除与窗口升级接管一致性
  - 修复跨平台剪贴板与文件拖拽传输在极端取消场景下的连接缓冲回收竞态，提升长时间运行稳定性
  - 同步升级内置网页控制台组件，支持远程桌面断开自动重连与免费版 Windows 剪贴板及文件拖拽
  - [zh-TW] 最佳化預設安裝目錄與自訂遷移儲存路徑下的離線母碟識別、安全中心排除與視窗升級接管一致性
  - [zh-TW] 修復跨平台剪貼簿與檔案拖曳傳輸在極端取消場景下的連線緩衝回收競態，提升長時間執行穩定性
  - [zh-TW] 同步升級內建網頁主控台元件，支援遠端桌面斷線自動重連與免費版 Windows 剪貼簿及檔案拖曳
  - [en-US] Aligned offline base-image import, Windows Security exclusions, and macOS window upgrade takeover across default install and relocated storage directories
  - [en-US] Fixed a rare clipboard and drag-and-drop data-channel buffer pool race on cancelled transfers for rock-solid long-running stability
  - [en-US] Updated embedded web console with automatic WebVNC reconnect and FreeVM Windows clipboard & file drag-and-drop support
  - [ru-RU] Согласованы офлайн-импорт базового образа, исключения Безопасности Windows и обновление окна macOS при переносе каталога данных
  - [ru-RU] Устранено состояние гонки пула буферов канала буфера обмена и перетаскивания файлов при отмене передачи
  - [ru-RU] Обновлена встроенная веб-консоль: автоматическое переподключение WebVNC и поддержка буфера обмена и перетаскивания файлов для бесплатных ВМ Windows
- **Linux (x86_64 KVM)**：`456vm-1.0.29-linux-amd64-20261225.tar.gz`（最低系统：Ubuntu 22.04+ / Debian 12+ x86_64 (KVM)，SHA-256：`6016dc1aa85874371e5e03da3d333cc2e64ee4ca0df0c41262a54c658fd378f5`）— [官方下载](https://iso.456.com.cn/456vm-1.0.29-linux-amd64-20261225.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.29)
  - 修复 Linux KVM 新建 Windows 11 环境初始化串口枚举锁定问题，升级后点击「重试」即可自动重建干净系统盘完成初始化
  - 支持便携版 QEMU 无 libpng 环境自动回退原生 PPM 转 PNG 诊断截图，并启用宿主机 /dev/kvm 状态与权限实时检测
  - 新增网页远程桌面断开自动重连与免费版 Windows 网页剪贴板同步及拖拽传文件支持，消除剪贴板通道缓冲池竞态
  - [zh-TW] 修復 Linux KVM 新建 Windows 11 環境初始化序列埠列舉鎖定問題，升級後點擊「重試」即可自動重建乾淨系統碟完成初始化
  - [zh-TW] 支援可攜版 QEMU 無 libpng 環境自動回退原生 PPM 轉 PNG 診斷截圖，並啟用宿主機 /dev/kvm 狀態與權限即時檢測
  - [zh-TW] 新增網頁遠端桌面斷線自動重連與免費版 Windows 網頁剪貼簿同步及拖曳傳檔支援，消除剪貼簿通道緩衝池競態
  - [en-US] Fixed Linux KVM Windows 11 initialization serial enumeration lockup and enabled automatic clean overlay rebuild when retrying failed uninitialized environments
  - [en-US] Added pure-Go PPM-to-PNG QMP diagnostic screenshot fallback for portable QEMU and live /dev/kvm readiness & permission probing
  - [en-US] Added bounded automatic WebVNC reconnect, FreeVM Windows web clipboard & file drag-and-drop support, and fixed a clipdnd buffer pool race
  - [ru-RU] Исправлена блокировка последовательного порта COM2 при инициализации Windows 11 на Linux KVM с автоматическим пересозданием чистого диска при повторе
  - [ru-RU] Добавлено резервное преобразование диагностических снимков экрана PPM в PNG без libpng и проверка доступности /dev/kvm
  - [ru-RU] Добавлены автоматическое переподключение WebVNC, буфер обмена и перетаскивание файлов для бесплатных ВМ Windows, устранена гонка пула буферов clipdnd
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.29.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.29.tar.gz

## v1.0.28 (2026-12-24)

- **Linux (x86_64 KVM)**：`456vm-1.0.28-linux-amd64-20261224.tar.gz`（最低系统：Ubuntu 22.04 / Debian 12 (x86_64 KVM)，SHA-256：`1a8c841ad3c285752f15397f8de5ed0b79828d7021349bd3d5b286d02155d41e`）— [官方下载](https://iso.456.com.cn/456vm-1.0.28-linux-amd64-20261224.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.28)
  - WebVNC 远程桌面支持 RFB Tight 与 libjpeg-turbo SIMD 硬件级 JPEG 加速及静止无损刷新，大幅降低 1080p 动态画面带宽与编码延迟
  - 浏览器端采用独立 Web Worker + OffscreenCanvas 离主线程渲染与原生 createImageBitmap 解码，主线程零阻塞，并新增「流畅 / 均衡 / 清晰」三档画质切换
  - 多路 NUMA Linux 服务器自动将虚拟机绑定至最空闲的单 NUMA 节点，显著降低跨路内存访问延迟
  - [zh-TW] WebVNC 遠端桌面支援 RFB Tight 與 libjpeg-turbo SIMD 硬體級 JPEG 加速及靜止無損重新整理，大幅降低 1080p 動態畫面頻寬與編碼延遲
  - [zh-TW] 瀏覽器端採用獨立 Web Worker + OffscreenCanvas 離主執行緒渲染與原生 createImageBitmap 解碼，主執行緒零阻塞，並新增「流暢 / 均衡 / 清晰」三檔畫質切換
  - [zh-TW] 多路 NUMA Linux 伺服器自動將虛擬機綁定至最空閒的單 NUMA 節點，顯著降低跨路記憶體存取延遲
  - [en-US] WebVNC remote desktop now supports RFB Tight with libjpeg-turbo SIMD JPEG acceleration and lossless idle refresh, dramatically cutting 1080p motion bandwidth and encoding latency
  - [en-US] Dedicated Web Worker + OffscreenCanvas off-main-thread rendering with native createImageBitmap decode for zero UI blocking, plus Smooth / Balanced / Sharp quality presets
  - [en-US] Multi-socket NUMA Linux hosts automatically pin VMs to the least-loaded eligible single NUMA node to eliminate cross-socket memory latency
  - [ru-RU] Удалённый рабочий стол WebVNC теперь поддерживает RFB Tight с SIMD-ускорением JPEG на базе libjpeg-turbo и обновлением без потерь в простое, значительно снижая трафик и задержку для 1080p
  - [ru-RU] Отрисовка вне главного потока через выделенный Web Worker + OffscreenCanvas с нативным декодированием createImageBitmap без блокировки интерфейса и три режима качества (Плавно / Баланс / Чётко)
  - [ru-RU] Серверы Linux с несколькими узлами NUMA автоматически привязывают ВМ к наименее загруженному узлу NUMA для снижения задержки доступа к памяти
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.28.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.28.tar.gz

## v1.0.27 (2026-12-24)

- **Linux (x86_64 KVM)**：`456vm-1.0.27-linux-amd64-20261224.tar.gz`（最低系统：Ubuntu 22.04 / Debian 12 (x86_64 KVM)，SHA-256：`b9238e4a30d5f4da4c7b670cf890987924125be1abef14501a855ee914ac0b1b`）— [官方下载](https://iso.456.com.cn/456vm-1.0.27-linux-amd64-20261224.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.27)
  - 修复 Linux 版 QEMU VNC 键盘映射文件缺失导致交互模式启动失败的问题
  - 新增打包与安装期 QEMU VNC RFB 握手完整性自检
  - [zh-TW] 修復 Linux 版 QEMU VNC 鍵盤映射檔案缺失導致互動模式啟動失敗的問題
  - [zh-TW] 新增打包與安裝期 QEMU VNC RFB 握手完整性自檢
  - [en-US] Fix missing QEMU VNC keymap files on Linux preventing interactive VM launch
  - [en-US] Add packaging and install-time QEMU VNC RFB handshake verification
  - [ru-RU] Исправлено отсутствие файлов раскладки клавиатуры QEMU VNC в Linux при интерактивном запуске ВМ
  - [ru-RU] Добавлена проверка рукопожатия QEMU VNC RFB при сборке и установке
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.27.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.27.tar.gz

## v1.0.26 (2026-12-24)

- **Windows (x64)**：`456vm-setup-1.0.26-20261224.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`36c1775221b1012a990effa3bdef48d33dcb5301518abf9d8a04e00314fa2a27`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.26-20261224.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.26)
  - 全栈性能优化：母盘流式稀疏解包、毫秒级环境列表与跨境网络吞吐大幅提速
  - 存储目录确认与无损热迁移：默认安装子目录存储，支持同盘秒迁与跨盘 64KiB 稀疏热切换
  - Web 远程桌面与多盘体验升级：支持付费环境双向中文/图片剪贴板与文件拖拽传输
  - [zh-TW] 全棧效能最佳化：母盤串流稀疏解包、毫秒級環境列表與跨境網路吞吐大幅提速
  - [zh-TW] 儲存目錄確認與無損熱遷移：預設安裝子目錄儲存，支援同磁碟秒遷與跨磁碟 64KiB 稀疏熱切換
  - [zh-TW] Web 遠端桌面與多磁碟體驗升級：支援付費環境雙向中文/圖片剪貼簿與檔案拖放傳輸
  - [en-US] Full-stack performance boost: streaming sparse base extraction, sub-3ms SWR list load, and faster cross-border network throughput
  - [en-US] Install-directory default storage & zero-downtime hot migration: instant same-volume clone and 64KiB sparse cross-volume relocation
  - [en-US] Web remote desktop & multi-disk upgrade: bidirectional UTF-8/image clipboard and drag-and-drop file transfer for paid environments
  - [ru-RU] Ускорение всего стека: потоковая разреженная распаковка образов, мгновенная загрузка списка сред и повышенная пропускная способность сети
  - [ru-RU] Хранилище в каталоге установки и горячий перенос данных без простоя: мгновенное клонирование на одном томе и разреженный перенос между дисками
  - [ru-RU] Веб-консоль и работа с несколькими дисками: двусторонний буфер обмена UTF-8/изображений и перетаскивание файлов для платных сред
- **macOS (Apple Silicon)**：`456vm-1.0.26-mac-20261224.dmg`（最低系统：macOS 13，SHA-256：`155699dba78dd7447ede2f211f8f2ce73baaa4d97492239bb4a81be663a453fb`）— [官方下载](https://iso.456.com.cn/456vm-1.0.26-mac-20261224.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.26)
  - 全栈性能优化：母盘流式稀疏解包、毫秒级环境列表与跨境网络吞吐大幅提速
  - 存储目录确认与无损热迁移：默认安装子目录存储，支持同盘秒迁与跨盘 64KiB 稀疏热切换
  - Web 远程桌面与多盘体验升级：支持付费环境双向中文/图片剪贴板与文件拖拽传输
  - [zh-TW] 全棧效能最佳化：母盤串流稀疏解包、毫秒級環境列表與跨境網路吞吐大幅提速
  - [zh-TW] 儲存目錄確認與無損熱遷移：預設安裝子目錄儲存，支援同磁碟秒遷與跨磁碟 64KiB 稀疏熱切換
  - [zh-TW] Web 遠端桌面與多磁碟體驗升級：支援付費環境雙向中文/圖片剪貼簿與檔案拖放傳輸
  - [en-US] Full-stack performance boost: streaming sparse base extraction, sub-3ms SWR list load, and faster cross-border network throughput
  - [en-US] Install-directory default storage & zero-downtime hot migration: instant same-volume clone and 64KiB sparse cross-volume relocation
  - [en-US] Web remote desktop & multi-disk upgrade: bidirectional UTF-8/image clipboard and drag-and-drop file transfer for paid environments
  - [ru-RU] Ускорение всего стека: потоковая разреженная распаковка образов, мгновенная загрузка списка сред и повышенная пропускная способность сети
  - [ru-RU] Хранилище в каталоге установки и горячий перенос данных без простоя: мгновенное клонирование на одном томе и разреженный перенос между дисками
  - [ru-RU] Веб-консоль и работа с несколькими дисками: двусторонний буфер обмена UTF-8/изображений и перетаскивание файлов для платных сред
- **Linux (x86_64 KVM)**：`456vm-1.0.26-linux-amd64-20261224.tar.gz`（最低系统：Ubuntu 22.04 / Debian 12 (x86_64 KVM)，SHA-256：`a131b49a7823935c4d22ddd7f98d252df23a0b158f7bfed8f4b3962a576a083f`）— [官方下载](https://iso.456.com.cn/456vm-1.0.26-linux-amd64-20261224.tar.gz) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.26)
  - 全栈性能优化：母盘流式稀疏解包、毫秒级环境列表与跨境网络吞吐大幅提速
  - 存储目录确认与无损热迁移：默认安装子目录存储，支持同盘秒迁与跨盘 64KiB 稀疏热切换
  - Web 远程桌面与多盘体验升级：支持付费环境双向中文/图片剪贴板与文件拖拽传输
  - [zh-TW] 全棧效能最佳化：母盤串流稀疏解包、毫秒級環境列表與跨境網路吞吐大幅提速
  - [zh-TW] 儲存目錄確認與無損熱遷移：預設安裝子目錄儲存，支援同磁碟秒遷與跨磁碟 64KiB 稀疏熱切換
  - [zh-TW] Web 遠端桌面與多磁碟體驗升級：支援付費環境雙向中文/圖片剪貼簿與檔案拖放傳輸
  - [en-US] Full-stack performance boost: streaming sparse base extraction, sub-3ms SWR list load, and faster cross-border network throughput
  - [en-US] Install-directory default storage & zero-downtime hot migration: instant same-volume clone and 64KiB sparse cross-volume relocation
  - [en-US] Web remote desktop & multi-disk upgrade: bidirectional UTF-8/image clipboard and drag-and-drop file transfer for paid environments
  - [ru-RU] Ускорение всего стека: потоковая разреженная распаковка образов, мгновенная загрузка списка сред и повышенная пропускная способность сети
  - [ru-RU] Хранилище в каталоге установки и горячий перенос данных без простоя: мгновенное клонирование на одном томе и разреженный перенос между дисками
  - [ru-RU] Веб-консоль и работа с несколькими дисками: двусторонний буфер обмена UTF-8/изображений и перетаскивание файлов для платных сред
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.26.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.26.tar.gz

## v1.0.25 (2026-12-22)

- **Windows (x64)**：`456vm-setup-1.0.25-20261222.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`33ceb0d85a3f0ba988bc7527cf1a34e6e19043287e28bf5af60aee4b54846d54`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.25-20261222.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.25)
  - 修复 macOS 免费虚拟机安装 Windows 11 卡在 55% 及第一阶段重启后断网与 3D 切换异常，新增后台防 App Nap 节流保护、宿主机内存自适应推荐与磁盘空间不足实时告警
  - 修复 Windows 与 macOS 虚拟机输入框处出现双鼠标光标（箭头与竖杠重叠）以及小键盘 NumLock 指示灯与输入状态反转的问题
  - 全链路提速：大幅缩短多语言环境初始化与 CBS 组件检测耗时，优化母盘后台预热内存感知调度，全面提升虚拟机内网络与 DNS 并发吞吐、macOS 文件零拷贝拖出及 3D ProMotion 高刷渲染流畅度
  - [zh-TW] 修復 macOS 免費虛擬機安裝 Windows 11 卡在 55% 及第一階段重啟後斷網與 3D 切換異常，新增背景防 App Nap 節流保護、宿主機記憶體自適應推薦與磁碟空間不足即時告警
  - [zh-TW] 修復 Windows 與 macOS 虛擬機輸入框處出現雙滑鼠游標（箭頭與直線重疊）以及數字鍵盤 NumLock 指示燈與輸入狀態反轉的問題
  - [zh-TW] 全鏈路提速：大幅縮短多語言環境初始化與 CBS 組件偵測耗時，最佳化母盤背景預熱記憶體感知排程，全面提升虛擬機內網路與 DNS 並行吞吐、macOS 檔案零拷貝拖出及 3D ProMotion 高刷渲染流暢度
  - [en-US] Fixed macOS FreeVM Windows 11 ISO installs stalling at 55% and post-WinPE reboot network/3D handoff issues, adding App Nap throttling protection, host-RAM-aware memory defaults, and low-disk alerts
  - [en-US] Fixed dual mouse cursor (arrow overlapping text I-beam) and inverted NumLock keypad state across Windows and macOS VMs
  - [en-US] End-to-end performance boost: significantly faster multi-language CBS initialization, RAM-aware warm-base background scheduling, higher in-VM network and DNS throughput, zero-copy APFS drag-out cloning, and smoother 3D Metal ProMotion rendering
  - [ru-RU] Исправлено зависание установки Windows 11 из ISO на 55% в бесплатных ВМ на macOS, сбои сети и 3D после перезагрузки WinPE; добавлена защита от троттлинга App Nap, автоподбор ОЗУ и уведомления о нехватке места на диске
  - [ru-RU] Исправлено наложение двух курсоров мыши (стрелки и текстового курсора) и инверсия состояния индикатора NumLock в ВМ на Windows и macOS
  - [ru-RU] Комплексное ускорение: значительно ускорена языковая инициализация CBS, умное фоновое прогревание базовых образов, повышена пропускная способность сети и DNS, мгновенное клонирование файлов APFS при перетаскивании и поддержка 3D Metal ProMotion до 120 Гц
- **macOS (Apple Silicon)**：`456vm-1.0.25-mac-20261222.dmg`（最低系统：macOS 13，SHA-256：`2b71996ae3c15ed95c28c0e7a11baf902cc39d491e9f7279bd95cde4a4f66d88`）— [官方下载](https://iso.456.com.cn/456vm-1.0.25-mac-20261222.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.25)
  - 修复 macOS 免费虚拟机安装 Windows 11 卡在 55% 及第一阶段重启后断网与 3D 切换异常，新增后台防 App Nap 节流保护、宿主机内存自适应推荐与磁盘空间不足实时告警
  - 修复 Windows 与 macOS 虚拟机输入框处出现双鼠标光标（箭头与竖杠重叠）以及小键盘 NumLock 指示灯与输入状态反转的问题
  - 全链路提速：大幅缩短多语言环境初始化与 CBS 组件检测耗时，优化母盘后台预热内存感知调度，全面提升虚拟机内网络与 DNS 并发吞吐、macOS 文件零拷贝拖出及 3D ProMotion 高刷渲染流畅度
  - [zh-TW] 修復 macOS 免費虛擬機安裝 Windows 11 卡在 55% 及第一階段重啟後斷網與 3D 切換異常，新增背景防 App Nap 節流保護、宿主機記憶體自適應推薦與磁碟空間不足即時告警
  - [zh-TW] 修復 Windows 與 macOS 虛擬機輸入框處出現雙滑鼠游標（箭頭與直線重疊）以及數字鍵盤 NumLock 指示燈與輸入狀態反轉的問題
  - [zh-TW] 全鏈路提速：大幅縮短多語言環境初始化與 CBS 組件偵測耗時，最佳化母盤背景預熱記憶體感知排程，全面提升虛擬機內網路與 DNS 並行吞吐、macOS 檔案零拷貝拖出及 3D ProMotion 高刷渲染流暢度
  - [en-US] Fixed macOS FreeVM Windows 11 ISO installs stalling at 55% and post-WinPE reboot network/3D handoff issues, adding App Nap throttling protection, host-RAM-aware memory defaults, and low-disk alerts
  - [en-US] Fixed dual mouse cursor (arrow overlapping text I-beam) and inverted NumLock keypad state across Windows and macOS VMs
  - [en-US] End-to-end performance boost: significantly faster multi-language CBS initialization, RAM-aware warm-base background scheduling, higher in-VM network and DNS throughput, zero-copy APFS drag-out cloning, and smoother 3D Metal ProMotion rendering
  - [ru-RU] Исправлено зависание установки Windows 11 из ISO на 55% в бесплатных ВМ на macOS, сбои сети и 3D после перезагрузки WinPE; добавлена защита от троттлинга App Nap, автоподбор ОЗУ и уведомления о нехватке места на диске
  - [ru-RU] Исправлено наложение двух курсоров мыши (стрелки и текстового курсора) и инверсия состояния индикатора NumLock в ВМ на Windows и macOS
  - [ru-RU] Комплексное ускорение: значительно ускорена языковая инициализация CBS, умное фоновое прогревание базовых образов, повышена пропускная способность сети и DNS, мгновенное клонирование файлов APFS при перетаскивании и поддержка 3D Metal ProMotion до 120 Гц
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.25.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.25.tar.gz

## v1.0.24 (2026-12-22)

- **Windows (x64)**：`456vm-setup-1.0.24-20261222.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`7c62198778db92ad2ff3e3ac487591c587b9bee7030a5c59e477746672941caa`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.24-20261222.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.24)
  - 大幅提速 macOS 与 Windows 免费虚拟机安装 Windows 11 ISO 的速度：采用高速 VirtIO SCSI 光驱直通引导、安装阶段异步写缓存（WinPE 部署完成后自动持久化刷盘并平滑切换为安全回写）及 qcow2 元数据延迟引用计数优化
  - 修复 Windows 免费虚拟机单插槽多核 CPU 拓扑（完整释放 Windows 11 家庭版/专业版全部多核性能），阻止安装期间空闲自动休眠挂起，并扩充 xHCI USB 根端口数量
  - [zh-TW] 大幅提升 macOS 與 Windows 免費虛擬機安裝 Windows 11 ISO 的速度：採用高速 VirtIO SCSI 光碟機直通開機、安裝階段非同步寫入快取（WinPE 部署完成後自動持久化寫入磁碟並平滑切換為安全回寫）及 qcow2 中繼資料延遲參照計數最佳化
  - [zh-TW] 修復 Windows 免費虛擬機單插槽多核心 CPU 拓撲（完整釋放 Windows 11 家用版／專業版全部多核心效能），防止安裝期間閒置自動休眠掛起，並擴充 xHCI USB 根連接埠數量
  - [en-US] Dramatically accelerated Windows 11 ISO installation in macOS and Windows Free VMs via high-speed VirtIO SCSI optical boot, installer-phase async write caching with automatic post-WinPE fsync transition to durable writeback, and qcow2 lazy_refcounts metadata optimization
  - [en-US] Fixed single-socket multi-core SMP CPU topology in Windows Free VMs (unlocking all assigned CPU cores on Windows 11 Home/Pro), prevented idle S3 suspend hangs during installation, and expanded xHCI USB root ports
  - [ru-RU] Значительно ускорена установка образов Windows 11 ISO в бесплатных ВМ на macOS и Windows за счёт высокоскоростной загрузки через оптический привод VirtIO SCSI, асинхронного кэширования записи на этапе установки с автоматической синхронизацией на диск и переходом в безопасный режим writeback после WinPE, а также оптимизации метаданных qcow2 lazy_refcounts
  - [ru-RU] Исправлена односокетная многоядерная топология процессора SMP в бесплатных ВМ на Windows (разблокированы все выделенные ядра в Windows 11 Домашняя/Профессиональная), предотвращено зависание при переходе в спящий режим S3 во время установки и увеличено число корневых USB-портов xHCI
- **macOS (Apple Silicon)**：`456vm-1.0.24-mac-20261222.dmg`（最低系统：macOS 13，SHA-256：`9f7e99253222653e28d85a584e882056716b5f6f00f230196600828354f3b663`）— [官方下载](https://iso.456.com.cn/456vm-1.0.24-mac-20261222.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.24)
  - 大幅提速 macOS 与 Windows 免费虚拟机安装 Windows 11 ISO 的速度：采用高速 VirtIO SCSI 光驱直通引导、安装阶段异步写缓存（WinPE 部署完成后自动持久化刷盘并平滑切换为安全回写）及 qcow2 元数据延迟引用计数优化
  - 修复 Windows 免费虚拟机单插槽多核 CPU 拓扑（完整释放 Windows 11 家庭版/专业版全部多核性能），阻止安装期间空闲自动休眠挂起，并扩充 xHCI USB 根端口数量
  - [zh-TW] 大幅提升 macOS 與 Windows 免費虛擬機安裝 Windows 11 ISO 的速度：採用高速 VirtIO SCSI 光碟機直通開機、安裝階段非同步寫入快取（WinPE 部署完成後自動持久化寫入磁碟並平滑切換為安全回寫）及 qcow2 中繼資料延遲參照計數最佳化
  - [zh-TW] 修復 Windows 免費虛擬機單插槽多核心 CPU 拓撲（完整釋放 Windows 11 家用版／專業版全部多核心效能），防止安裝期間閒置自動休眠掛起，並擴充 xHCI USB 根連接埠數量
  - [en-US] Dramatically accelerated Windows 11 ISO installation in macOS and Windows Free VMs via high-speed VirtIO SCSI optical boot, installer-phase async write caching with automatic post-WinPE fsync transition to durable writeback, and qcow2 lazy_refcounts metadata optimization
  - [en-US] Fixed single-socket multi-core SMP CPU topology in Windows Free VMs (unlocking all assigned CPU cores on Windows 11 Home/Pro), prevented idle S3 suspend hangs during installation, and expanded xHCI USB root ports
  - [ru-RU] Значительно ускорена установка образов Windows 11 ISO в бесплатных ВМ на macOS и Windows за счёт высокоскоростной загрузки через оптический привод VirtIO SCSI, асинхронного кэширования записи на этапе установки с автоматической синхронизацией на диск и переходом в безопасный режим writeback после WinPE, а также оптимизации метаданных qcow2 lazy_refcounts
  - [ru-RU] Исправлена односокетная многоядерная топология процессора SMP в бесплатных ВМ на Windows (разблокированы все выделенные ядра в Windows 11 Домашняя/Профессиональная), предотвращено зависание при переходе в спящий режим S3 во время установки и увеличено число корневых USB-портов xHCI
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.24.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.24.tar.gz

## v1.0.23 (2026-12-21)

- **Windows (x64)**：`456vm-setup-1.0.23-20261221.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`2115acb93f0886020676e75a08547f78c3ee9addeb3fedeb5896114fc77a078d`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.23-20261221.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.23)
  - 修复 macOS（Apple 芯片）免费虚拟机从官方 Windows 11 ARM64 ISO 安装时弹出「缺少计算机所需的介质驱动程序」的问题，安装光盘改用 USB 光驱引导自动进入无人值守安装
  - 优化免费虚拟机 Windows 11 ARM64 驱动预置流程：通过 offlineServicing 离线注入经 WHQL 签名的 VirtIO 存储、网卡与显示驱动，首次进入桌面即可自动联网并自适应窗口分辨率
  - [zh-TW] 修復 macOS（Apple 晶片）免費虛擬機從官方 Windows 11 ARM64 ISO 安裝時彈出「缺少電腦所需的媒體驅動程式」的問題，安裝光碟改用 USB 光碟機開機自動進入無人值守安裝
  - [zh-TW] 最佳化免費虛擬機 Windows 11 ARM64 驅動預置流程：透過 offlineServicing 離線注入經 WHQL 簽署的 VirtIO 儲存、網路卡與顯示驅動程式，首次進入桌面即可自動連網並自適應視窗解析度
  - [en-US] Fixed the "A media driver your computer needs is missing" prompt when installing official Windows 11 ARM64 ISOs in macOS Free VMs by booting the installer ISO via USB CD-ROM for seamless unattended setup
  - [en-US] Improved Windows 11 ARM64 driver provisioning in Free VMs by staging WHQL-signed VirtIO storage, network, and display drivers via offlineServicing so networking and dynamic display resolution work out-of-the-box on first boot
  - [ru-RU] Исправлена ошибка «Не найден необходимый драйвер носителя» при установке официальных образов Windows 11 ARM64 в бесплатных ВМ на macOS за счёт загрузки установочного ISO через USB CD-ROM
  - [ru-RU] Улучшена подготовка драйверов Windows 11 ARM64 в бесплатных ВМ: подписанные WHQL драйверы VirtIO для хранилища, сети и дисплея интегрируются на этапе offlineServicing, обеспечивая работу сети и автоматического разрешения экрана сразу при первом запуске
- **macOS (Apple Silicon)**：`456vm-1.0.23-mac-20261221.dmg`（最低系统：macOS 13，SHA-256：`2aad4e50216bc826d8ad8962d394793abf2af4fd0f940aabf698e59371c67ba8`）— [官方下载](https://iso.456.com.cn/456vm-1.0.23-mac-20261221.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.23)
  - 修复 macOS（Apple 芯片）免费虚拟机从官方 Windows 11 ARM64 ISO 安装时弹出「缺少计算机所需的介质驱动程序」的问题，安装光盘改用 USB 光驱引导自动进入无人值守安装
  - 优化免费虚拟机 Windows 11 ARM64 驱动预置流程：通过 offlineServicing 离线注入经 WHQL 签名的 VirtIO 存储、网卡与显示驱动，首次进入桌面即可自动联网并自适应窗口分辨率
  - [zh-TW] 修復 macOS（Apple 晶片）免費虛擬機從官方 Windows 11 ARM64 ISO 安裝時彈出「缺少電腦所需的媒體驅動程式」的問題，安裝光碟改用 USB 光碟機開機自動進入無人值守安裝
  - [zh-TW] 最佳化免費虛擬機 Windows 11 ARM64 驅動預置流程：透過 offlineServicing 離線注入經 WHQL 簽署的 VirtIO 儲存、網路卡與顯示驅動程式，首次進入桌面即可自動連網並自適應視窗解析度
  - [en-US] Fixed the "A media driver your computer needs is missing" prompt when installing official Windows 11 ARM64 ISOs in macOS Free VMs by booting the installer ISO via USB CD-ROM for seamless unattended setup
  - [en-US] Improved Windows 11 ARM64 driver provisioning in Free VMs by staging WHQL-signed VirtIO storage, network, and display drivers via offlineServicing so networking and dynamic display resolution work out-of-the-box on first boot
  - [ru-RU] Исправлена ошибка «Не найден необходимый драйвер носителя» при установке официальных образов Windows 11 ARM64 в бесплатных ВМ на macOS за счёт загрузки установочного ISO через USB CD-ROM
  - [ru-RU] Улучшена подготовка драйверов Windows 11 ARM64 в бесплатных ВМ: подписанные WHQL драйверы VirtIO для хранилища, сети и дисплея интегрируются на этапе offlineServicing, обеспечивая работу сети и автоматического разрешения экрана сразу при первом запуске
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.23.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.23.tar.gz

## v1.0.22 (2026-12-21)

- **Windows (x64)**：`456vm-setup-1.0.22-20261221.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`045a7cbbd8182c83884fb62e89c71ce6bb433fb51fd9dff5346b8cbbf1ab5343`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.22-20261221.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.22)
  - 修复文件与 ISO 镜像选择框在部分系统窗口焦点下无法点选的问题，改用主窗口原生面板并完整兼容各类 .iso / .ipsw 关联类型
  - 主界面侧边栏、登录页与 macOS 应用菜单新增当前版本号展示，并在「设置」页新增「关于与版本」与手动检查更新入口
  - 优化应用内更新退出体验：拉起新版本安装程序或打开安装盘后自动关闭主窗口并退出旧版程序，存在运行中虚拟机（含后台运行与免费虚拟机）时提供一键安全关机保护
  - [zh-TW] 修復檔案與 ISO 映像檔選擇框在部分系統視窗焦點下無法點選的問題，改用主視窗原生面板並完整相容各類 .iso / .ipsw 關聯類型
  - [zh-TW] 主介面側邊欄、登入頁與 macOS 應用程式選單新增目前版本號顯示，並在「設定」頁新增「關於與版本」與手動檢查更新入口
  - [zh-TW] 最佳化應用程式內更新退出體驗：拉起新版本安裝程式或開啟安裝碟後自動關閉主視窗並退出舊版程式，存在執行中虛擬機（含背景執行與免費虛擬機）時提供一鍵安全關機保護
  - [en-US] Fixed an issue where the ISO and file picker dialog could lose click focus on macOS, adopting a native main-window sheet with full .iso and .ipsw type compatibility
  - [en-US] Added always-visible app version display across the sidebar, sign-in footer, macOS About menu, and a new "About & Version" section in Settings with manual update checks
  - [en-US] Improved in-app update handoff: automatically closes the main window and exits the previous version after launching the installer or DMG, with one-click graceful shutdown protection when paid profiles or Free VMs are running
  - [ru-RU] Исправлена проблема с выбором файлов и ISO-образов в системном диалоге на macOS за счёт нативной панели главного окна и полной поддержки типов .iso / .ipsw
  - [ru-RU] Добавлено постоянное отображение текущей версии приложения в боковой панели, на экране входа, в меню «О программе» macOS и в новом разделе «О программе и версии» в настройках с ручной проверкой обновлений
  - [ru-RU] Улучшено завершение работы при обновлении: после запуска установщика или открытия DMG старое окно и фоновая служба закрываются автоматически, а при наличии запущенных профилей или бесплатных ВМ предлагается безопасное завершение работы в один клик
- **macOS (Apple Silicon)**：`456vm-1.0.22-mac-20261221.dmg`（最低系统：macOS 13，SHA-256：`d626e2f12d099e85f459d618a300fda5f470c08155decb3537c828321e71fc7d`）— [官方下载](https://iso.456.com.cn/456vm-1.0.22-mac-20261221.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.22)
  - 修复文件与 ISO 镜像选择框在部分系统窗口焦点下无法点选的问题，改用主窗口原生面板并完整兼容各类 .iso / .ipsw 关联类型
  - 主界面侧边栏、登录页与 macOS 应用菜单新增当前版本号展示，并在「设置」页新增「关于与版本」与手动检查更新入口
  - 优化应用内更新退出体验：拉起新版本安装程序或打开安装盘后自动关闭主窗口并退出旧版程序，存在运行中虚拟机（含后台运行与免费虚拟机）时提供一键安全关机保护
  - [zh-TW] 修復檔案與 ISO 映像檔選擇框在部分系統視窗焦點下無法點選的問題，改用主視窗原生面板並完整相容各類 .iso / .ipsw 關聯類型
  - [zh-TW] 主介面側邊欄、登入頁與 macOS 應用程式選單新增目前版本號顯示，並在「設定」頁新增「關於與版本」與手動檢查更新入口
  - [zh-TW] 最佳化應用程式內更新退出體驗：拉起新版本安裝程式或開啟安裝碟後自動關閉主視窗並退出舊版程式，存在執行中虛擬機（含背景執行與免費虛擬機）時提供一鍵安全關機保護
  - [en-US] Fixed an issue where the ISO and file picker dialog could lose click focus on macOS, adopting a native main-window sheet with full .iso and .ipsw type compatibility
  - [en-US] Added always-visible app version display across the sidebar, sign-in footer, macOS About menu, and a new "About & Version" section in Settings with manual update checks
  - [en-US] Improved in-app update handoff: automatically closes the main window and exits the previous version after launching the installer or DMG, with one-click graceful shutdown protection when paid profiles or Free VMs are running
  - [ru-RU] Исправлена проблема с выбором файлов и ISO-образов в системном диалоге на macOS за счёт нативной панели главного окна и полной поддержки типов .iso / .ipsw
  - [ru-RU] Добавлено постоянное отображение текущей версии приложения в боковой панели, на экране входа, в меню «О программе» macOS и в новом разделе «О программе и версии» в настройках с ручной проверкой обновлений
  - [ru-RU] Улучшено завершение работы при обновлении: после запуска установщика или открытия DMG старое окно и фоновая служба закрываются автоматически, а при наличии запущенных профилей или бесплатных ВМ предлагается безопасное завершение работы в один клик
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.22.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.22.tar.gz

## v1.0.21 (2026-12-21)

- **Windows (x64)**：`456vm-setup-1.0.21-20261221.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`684b6c5a7053db2319c6f29ea7a45dc033b66a102a6dc67693133187e92ba82b`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.21-20261221.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.21)
  - 新增虚拟机「后台运行」功能：支持付费环境与免费虚拟机无窗口后台启动、批量后台打开，以及运行中一键「转入后台 / 显示窗口」秒级热切换（隐藏窗口与任务栏/程序坞图标，不影响虚拟机内桌面渲染与脚本操作）
  - 免费虚拟机体验全面升级：Windows 安装自动离线注入网卡与显卡等全套驱动、免驱识别增强工具盘，优化 TUN 代理环境下的直连联网，并支持 1080p 至 4K 多档显示分辨率调节与 3D 引擎自动就绪
  - 分流网络检测新增「忽略风险，强制继续 / 打开」：支持按环境记住分流放行选择，并在放行期间自动拦截 WebRTC 宽带 IP 泄露
  - [zh-TW] 新增虛擬機「背景執行」功能：支援付費環境與免費虛擬機無視窗背景啟動、批次背景開啟，以及執行中一鍵「轉入背景 / 顯示視窗」秒級熱切換（隱藏視窗與工作列/Dock 圖示，不影響虛擬機內桌面渲染與腳本操作）
  - [zh-TW] 免費虛擬機體驗全面升級：Windows 安裝自動離線注入網卡與顯卡等全套驅動、免驅識別增強工具碟，最佳化 TUN 代理環境下的直連聯網，並支援 1080p 至 4K 多檔顯示解析度調節與 3D 引擎自動就緒
  - [zh-TW] 分流網路檢測新增「忽略風險，強制繼續 / 開啟」：支援按環境記住分流放行選擇，並在放行期間自動攔截 WebRTC 寬頻 IP 洩露
  - [en-US] Added VM Background Mode: start paid profiles and Free VMs hidden in the background (including batch background open) and hot-toggle between "Run in Background" and "Show Window" anytime without interrupting guest desktop rendering or automation
  - [en-US] Upgraded Free VM out-of-the-box experience: automatic offline Windows network and GPU driver injection during setup, inbox-readable USB Guest Tools media, improved direct networking under host TUN VPNs, and selectable 1080p–4K display resolutions with automatic 3D engine setup
  - [en-US] Added per-profile "Ignore Risk & Continue / Open" for split-routing detection, with automatic WebRTC broadband IP leak protection while active
  - [ru-RU] Добавлен фоновый режим ВМ: запуск платных профилей и бесплатных ВМ без окна (включая пакетный фоновый запуск) и мгновенное переключение «В фоновый режим / Показать окно» на лету без остановки рендеринга рабочего стола и скриптов автоматизации
  - [ru-RU] Комплексно улучшены бесплатные ВМ: автоматическая офлайн-интеграция сетевых и графических драйверов при установке Windows, USB-носитель гостевых инструментов без дополнительных драйверов, стабильная работа прямой сети при включённом TUN VPN и выбор разрешения экрана от 1080p до 4K с автоустановкой 3D-движка
  - [ru-RU] При обнаружении раздельной маршрутизации добавлена опция «Игнорировать риск и продолжить / открыть» с сохранением выбора для профиля и автоматической защитой от утечки реального IP через WebRTC
- **macOS (Apple Silicon)**：`456vm-1.0.21-mac-20261221.dmg`（最低系统：macOS 13，SHA-256：`32fe7a2accaa9e9e8602d96774170d8df30135ae3ffe11c6b8840017f51319dd`）— [官方下载](https://iso.456.com.cn/456vm-1.0.21-mac-20261221.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.21)
  - 新增虚拟机「后台运行」功能：支持付费环境与免费虚拟机无窗口后台启动、批量后台打开，以及运行中一键「转入后台 / 显示窗口」秒级热切换（隐藏窗口与任务栏/程序坞图标，不影响虚拟机内桌面渲染与脚本操作）
  - 免费虚拟机体验全面升级：Windows 安装自动离线注入网卡与显卡等全套驱动、免驱识别增强工具盘，优化 TUN 代理环境下的直连联网，并支持 1080p 至 4K 多档显示分辨率调节与 3D 引擎自动就绪
  - 分流网络检测新增「忽略风险，强制继续 / 打开」：支持按环境记住分流放行选择，并在放行期间自动拦截 WebRTC 宽带 IP 泄露
  - [zh-TW] 新增虛擬機「背景執行」功能：支援付費環境與免費虛擬機無視窗背景啟動、批次背景開啟，以及執行中一鍵「轉入背景 / 顯示視窗」秒級熱切換（隱藏視窗與工作列/Dock 圖示，不影響虛擬機內桌面渲染與腳本操作）
  - [zh-TW] 免費虛擬機體驗全面升級：Windows 安裝自動離線注入網卡與顯卡等全套驅動、免驅識別增強工具碟，最佳化 TUN 代理環境下的直連聯網，並支援 1080p 至 4K 多檔顯示解析度調節與 3D 引擎自動就緒
  - [zh-TW] 分流網路檢測新增「忽略風險，強制繼續 / 開啟」：支援按環境記住分流放行選擇，並在放行期間自動攔截 WebRTC 寬頻 IP 洩露
  - [en-US] Added VM Background Mode: start paid profiles and Free VMs hidden in the background (including batch background open) and hot-toggle between "Run in Background" and "Show Window" anytime without interrupting guest desktop rendering or automation
  - [en-US] Upgraded Free VM out-of-the-box experience: automatic offline Windows network and GPU driver injection during setup, inbox-readable USB Guest Tools media, improved direct networking under host TUN VPNs, and selectable 1080p–4K display resolutions with automatic 3D engine setup
  - [en-US] Added per-profile "Ignore Risk & Continue / Open" for split-routing detection, with automatic WebRTC broadband IP leak protection while active
  - [ru-RU] Добавлен фоновый режим ВМ: запуск платных профилей и бесплатных ВМ без окна (включая пакетный фоновый запуск) и мгновенное переключение «В фоновый режим / Показать окно» на лету без остановки рендеринга рабочего стола и скриптов автоматизации
  - [ru-RU] Комплексно улучшены бесплатные ВМ: автоматическая офлайн-интеграция сетевых и графических драйверов при установке Windows, USB-носитель гостевых инструментов без дополнительных драйверов, стабильная работа прямой сети при включённом TUN VPN и выбор разрешения экрана от 1080p до 4K с автоустановкой 3D-движка
  - [ru-RU] При обнаружении раздельной маршрутизации добавлена опция «Игнорировать риск и продолжить / открыть» с сохранением выбора для профиля и автоматической защитой от утечки реального IP через WebRTC
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.21.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.21.tar.gz

## v1.0.20 (2026-12-20)

- **Windows (x64)**：`456vm-setup-1.0.20-20261220.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`4c4017fcd8c6cab07a032472dac22e7fb8e15d5d80f7b18aa75354a138c90918`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.20-20261220.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.20)
  - 创建环境支持自定义系统与浏览器语言：默认跟随代理地区，可按需切换为 40 种主流语言（时区仍自动对齐出口 IP），切换时提供跨区一致性风险提示
  - 代理配置新增显式「不使用代理」选项：支持直接选择本机直连创建环境，并在提交前给出真实公网 IP 暴露风险确认提示
  - [zh-TW] 建立環境支援自訂系統與瀏覽器語言：預設跟隨代理地區，可按需切換為 40 種主流語言（時區仍自動對齊出口 IP），切換時提供跨區一致性風險提示
  - [zh-TW] 代理設定新增顯式「不使用代理」選項：支援直接選擇本機直連建立環境，並在送出前給出真實公網 IP 暴露風險確認提示
  - [en-US] Added custom OS and browser language selection when creating profiles: defaults to following the proxy region, with optional override across 40 languages (keeping timezone aligned to the exit IP) and cross-region mismatch risk confirmation
  - [en-US] Added an explicit "No Proxy" direct-connection option in profile proxy settings with real public IP exposure risk confirmation before saving
  - [ru-RU] Добавлен выбор пользовательского языка системы и браузера при создании профилей: по умолчанию язык следует региону прокси, доступен выбор из 40 языков (часовой пояс остаётся привязанным к выходному IP) с предупреждением о риске несоответствия региону
  - [ru-RU] В настройках прокси профиля добавлена явная вкладка «Без прокси» для прямого подключения с подтверждением риска раскрытия реального публичного IP-адреса
- **macOS (Apple Silicon)**：`456vm-1.0.20-mac-20261220.dmg`（最低系统：macOS 13，SHA-256：`d224f3bbe5f5cf890d9753c3bb7823e40b2702d88ef53618926ffafd9469725b`）— [官方下载](https://iso.456.com.cn/456vm-1.0.20-mac-20261220.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.20)
  - 创建环境支持自定义系统与浏览器语言：默认跟随代理地区，可按需切换为 40 种主流语言（时区仍自动对齐出口 IP），切换时提供跨区一致性风险提示
  - 代理配置新增显式「不使用代理」选项：支持直接选择本机直连创建环境，并在提交前给出真实公网 IP 暴露风险确认提示
  - [zh-TW] 建立環境支援自訂系統與瀏覽器語言：預設跟隨代理地區，可按需切換為 40 種主流語言（時區仍自動對齊出口 IP），切換時提供跨區一致性風險提示
  - [zh-TW] 代理設定新增顯式「不使用代理」選項：支援直接選擇本機直連建立環境，並在送出前給出真實公網 IP 暴露風險確認提示
  - [en-US] Added custom OS and browser language selection when creating profiles: defaults to following the proxy region, with optional override across 40 languages (keeping timezone aligned to the exit IP) and cross-region mismatch risk confirmation
  - [en-US] Added an explicit "No Proxy" direct-connection option in profile proxy settings with real public IP exposure risk confirmation before saving
  - [ru-RU] Добавлен выбор пользовательского языка системы и браузера при создании профилей: по умолчанию язык следует региону прокси, доступен выбор из 40 языков (часовой пояс остаётся привязанным к выходному IP) с предупреждением о риске несоответствия региону
  - [ru-RU] В настройках прокси профиля добавлена явная вкладка «Без прокси» для прямого подключения с подтверждением риска раскрытия реального публичного IP-адреса
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.20.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.20.tar.gz

## v1.0.19 (2026-12-20)

- **Windows (x64)**：`456vm-setup-1.0.19-20261220.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`1ae9eb9aae10427a90c218043af36f0a2423b2bdef39e10227586e4957eef590`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.19-20261220.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.19)
  - 大幅提升 macOS 与 Windows 端创建 Windows 环境的初始化速度：优化无人值守零延迟重启、事件驱动就绪检测、即时封装确认与收尾开机流程，显著缩短等待时间
  - 升级后台离线预热引擎：在代理检测与语言包准备完成后自动提前预热，并离线预先提交多语言系统维护重启，新建环境启动更快
  - [zh-TW] 大幅提升 macOS 與 Windows 端建立 Windows 環境的初始化速度：優化無人值守零延遲重啟、事件驅動就緒偵測、即時封裝確認與收尾開機流程，顯著縮短等待時間
  - [zh-TW] 升級背景離線預熱引擎：在代理偵測與語言包準備完成後自動提前預熱，並離線預先提交多語言系統維護重啟，新建環境啟動更快
  - [en-US] Significantly accelerated Windows profile initialization on both macOS (Apple Silicon) and Windows hosts with zero-delay unattended reboots, event-driven post-boot readiness detection, instant seal acknowledgement, and faster clean-up boot completion
  - [en-US] Upgraded the background warm-base engine: proactively pre-warms language layers as soon as proxy checks and language packs finish, and pre-commits Windows multilingual servicing reboots offline so newly created profiles start faster
  - [ru-RU] Значительно ускорена инициализация профилей Windows на macOS (Apple Silicon) и Windows благодаря автоматической перезагрузке без задержки, событийной проверке готовности после загрузки, мгновенному подтверждению запечатывания и быстрому завершающему запуску
  - [ru-RU] Обновлён фоновый движок предварительного прогрева базового образа: языковые слои прогреваются заранее сразу после проверки прокси и загрузки языковых пакетов, а сервисные перезагрузки многоязычной среды Windows фиксируются офлайн для более быстрого запуска новых профилей
- **macOS (Apple Silicon)**：`456vm-1.0.19-mac-20261220.dmg`（最低系统：macOS 13，SHA-256：`e96a423ca3d5554fba4cacab8bafbebdf0679e43b34277d2136d5d6c9045ed5d`）— [官方下载](https://iso.456.com.cn/456vm-1.0.19-mac-20261220.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.19)
  - 大幅提升 macOS 与 Windows 端创建 Windows 环境的初始化速度：优化无人值守零延迟重启、事件驱动就绪检测、即时封装确认与收尾开机流程，显著缩短等待时间
  - 升级后台离线预热引擎：在代理检测与语言包准备完成后自动提前预热，并离线预先提交多语言系统维护重启，新建环境启动更快
  - [zh-TW] 大幅提升 macOS 與 Windows 端建立 Windows 環境的初始化速度：優化無人值守零延遲重啟、事件驅動就緒偵測、即時封裝確認與收尾開機流程，顯著縮短等待時間
  - [zh-TW] 升級背景離線預熱引擎：在代理偵測與語言包準備完成後自動提前預熱，並離線預先提交多語言系統維護重啟，新建環境啟動更快
  - [en-US] Significantly accelerated Windows profile initialization on both macOS (Apple Silicon) and Windows hosts with zero-delay unattended reboots, event-driven post-boot readiness detection, instant seal acknowledgement, and faster clean-up boot completion
  - [en-US] Upgraded the background warm-base engine: proactively pre-warms language layers as soon as proxy checks and language packs finish, and pre-commits Windows multilingual servicing reboots offline so newly created profiles start faster
  - [ru-RU] Значительно ускорена инициализация профилей Windows на macOS (Apple Silicon) и Windows благодаря автоматической перезагрузке без задержки, событийной проверке готовности после загрузки, мгновенному подтверждению запечатывания и быстрому завершающему запуску
  - [ru-RU] Обновлён фоновый движок предварительного прогрева базового образа: языковые слои прогреваются заранее сразу после проверки прокси и загрузки языковых пакетов, а сервисные перезагрузки многоязычной среды Windows фиксируются офлайн для более быстрого запуска новых профилей
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.19.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.19.tar.gz

## v1.0.18 (2026-12-19)

- **Windows (x64)**：`456vm-setup-1.0.18-20261219.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`8c2717afd2a918e221ebca1d8099fa8740502791cb7bfc91361a7cc99ea87619`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.18-20261219.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.18)
  - 新增代理表单填写方式：选择协议（SOCKS5 / HTTP / HTTPS）并分别填写 IP、端口、账号与密码即可添加或绑定代理，特殊字符自动编码
  - 支持智能粘贴识别：在代理表单或批量导入中直接粘贴 IP:端口:账号:密码 等常见格式即可自动拆解填入
  - [zh-TW] 新增代理表單填寫方式：選擇協定（SOCKS5 / HTTP / HTTPS）並分別填寫 IP、連接埠、帳號與密碼即可新增或綁定代理，特殊字元自動編碼
  - [zh-TW] 支援智慧貼上辨識：在代理表單或批次匯入中直接貼上 IP:連接埠:帳號:密碼 等常見格式即可自動拆解填入
  - [en-US] Added a structured proxy form: choose a protocol (SOCKS5, HTTP, or HTTPS) and enter the IP, port, username, and password separately when adding proxies or binding them to profiles, with automatic encoding for special characters
  - [en-US] Added smart paste recognition: paste common vendor formats such as IP:port:username:password into the form or bulk import to split and fill fields automatically
  - [ru-RU] Добавлена форма ввода прокси: выберите протокол (SOCKS5, HTTP или HTTPS) и укажите IP, порт, логин и пароль в отдельных полях при добавлении прокси или привязке к профилям (спецсимволы кодируются автоматически)
  - [ru-RU] Добавлено умное распознавание при вставке: строки формата IP:порт:логин:пароль автоматически разбираются по полям в форме и при массовом импорте
- **macOS (Apple Silicon)**：`456vm-1.0.18-mac-20261219.dmg`（最低系统：macOS 13，SHA-256：`8240741a49b495a93308e46eb901191e961c429de2df1394a27d37ac7644eae6`）— [官方下载](https://iso.456.com.cn/456vm-1.0.18-mac-20261219.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.18)
  - 新增代理表单填写方式：选择协议（SOCKS5 / HTTP / HTTPS）并分别填写 IP、端口、账号与密码即可添加或绑定代理，特殊字符自动编码
  - 支持智能粘贴识别：在代理表单或批量导入中直接粘贴 IP:端口:账号:密码 等常见格式即可自动拆解填入
  - [zh-TW] 新增代理表單填寫方式：選擇協定（SOCKS5 / HTTP / HTTPS）並分別填寫 IP、連接埠、帳號與密碼即可新增或綁定代理，特殊字元自動編碼
  - [zh-TW] 支援智慧貼上辨識：在代理表單或批次匯入中直接貼上 IP:連接埠:帳號:密碼 等常見格式即可自動拆解填入
  - [en-US] Added a structured proxy form: choose a protocol (SOCKS5, HTTP, or HTTPS) and enter the IP, port, username, and password separately when adding proxies or binding them to profiles, with automatic encoding for special characters
  - [en-US] Added smart paste recognition: paste common vendor formats such as IP:port:username:password into the form or bulk import to split and fill fields automatically
  - [ru-RU] Добавлена форма ввода прокси: выберите протокол (SOCKS5, HTTP или HTTPS) и укажите IP, порт, логин и пароль в отдельных полях при добавлении прокси или привязке к профилям (спецсимволы кодируются автоматически)
  - [ru-RU] Добавлено умное распознавание при вставке: строки формата IP:порт:логин:пароль автоматически разбираются по полям в форме и при массовом импорте
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.18.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.18.tar.gz

## v1.0.17 (2026-12-19)

- **Windows (x64)**：`456vm-setup-1.0.17-20261219.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`cb88d70a08265ff8fa54bdeb7a19f83792ea64e3184dc55921f43e9a70879207`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.17-20261219.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.17)
  - 新增「问题反馈」页面，支持直接粘贴或拖拽截图、录屏视频与文字反馈并实时接收客服回复
  - 修复 macOS 26 及更早系统版本创建 Windows 环境最后一步偶发崩溃的问题
  - 优化环境二次创建速度，支持本地离线预热缓存加速同母盘新环境初始化
  - 优化安装与升级体验，覆盖安装或启动新版时自动优雅退出无运行任务的老版本程序
  - [zh-TW] 新增「問題回報」頁面，支援直接貼上或拖曳截圖、螢幕錄影與文字回報並即時接收客服回覆
  - [zh-TW] 修復 macOS 26 及更早系統版本建立 Windows 環境最後一步偶發崩潰的問題
  - [zh-TW] 最佳化環境二次建立速度，支援本機離線預熱快取加速同母盤新環境初始化
  - [zh-TW] 最佳化安裝與升級體驗，覆蓋安裝或啟動新版時自動優雅退出無執行中任務的舊版程式
  - [en-US] Added a rich-media Bug Feedback page supporting direct clipboard paste or drag-and-drop of screenshots, screen recordings, and text with real-time support replies
  - [en-US] Fixed a crash during the final initialization step of Windows environments on macOS 26 and earlier macOS releases
  - [en-US] Accelerated secondary environment creation with a streamlined pipeline and local offline warm-base caching
  - [en-US] Improved installer and upgrade flow to automatically and gracefully exit idle older versions
  - [ru-RU] Добавлен раздел «Обратная связь» с поддержкой прямой вставки из буфера обмена и перетаскивания скриншотов, видеозаписей экрана и текста с ответами поддержки в реальном времени
  - [ru-RU] Исправлен сбой на завершающем шаге инициализации сред Windows в macOS 26 и более ранних версиях macOS
  - [ru-RU] Ускорено повторное создание сред благодаря оптимизации конвейера инициализации и локальному офлайн-кэшу прогретого базового образа
  - [ru-RU] Улучшены установка и обновление: прежняя версия без активных задач теперь автоматически и корректно завершается
- **macOS (Apple Silicon)**：`456vm-1.0.17-mac-20261219.dmg`（最低系统：macOS 13，SHA-256：`0f847dd747233c770495111d97833184e5b17060a8ff7bae427e7ac43179a0e6`）— [官方下载](https://iso.456.com.cn/456vm-1.0.17-mac-20261219.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.17)
  - 新增「问题反馈」页面，支持直接粘贴或拖拽截图、录屏视频与文字反馈并实时接收客服回复
  - 修复 macOS 26 及更早系统版本创建 Windows 环境最后一步偶发崩溃的问题
  - 优化环境二次创建速度，支持本地离线预热缓存加速同母盘新环境初始化
  - 优化安装与升级体验，覆盖安装或启动新版时自动优雅退出无运行任务的老版本程序
  - [zh-TW] 新增「問題回報」頁面，支援直接貼上或拖曳截圖、螢幕錄影與文字回報並即時接收客服回覆
  - [zh-TW] 修復 macOS 26 及更早系統版本建立 Windows 環境最後一步偶發崩潰的問題
  - [zh-TW] 最佳化環境二次建立速度，支援本機離線預熱快取加速同母盤新環境初始化
  - [zh-TW] 最佳化安裝與升級體驗，覆蓋安裝或啟動新版時自動優雅退出無執行中任務的舊版程式
  - [en-US] Added a rich-media Bug Feedback page supporting direct clipboard paste or drag-and-drop of screenshots, screen recordings, and text with real-time support replies
  - [en-US] Fixed a crash during the final initialization step of Windows environments on macOS 26 and earlier macOS releases
  - [en-US] Accelerated secondary environment creation with a streamlined pipeline and local offline warm-base caching
  - [en-US] Improved installer and upgrade flow to automatically and gracefully exit idle older versions
  - [ru-RU] Добавлен раздел «Обратная связь» с поддержкой прямой вставки из буфера обмена и перетаскивания скриншотов, видеозаписей экрана и текста с ответами поддержки в реальном времени
  - [ru-RU] Исправлен сбой на завершающем шаге инициализации сред Windows в macOS 26 и более ранних версиях macOS
  - [ru-RU] Ускорено повторное создание сред благодаря оптимизации конвейера инициализации и локальному офлайн-кэшу прогретого базового образа
  - [ru-RU] Улучшены установка и обновление: прежняя версия без активных задач теперь автоматически и корректно завершается
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.17.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.17.tar.gz

## v1.0.16 (2026-12-19)

- **Windows (x64)**：`456vm-setup-1.0.16-20261219.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`d7a38853b205147e85a49110917fa5d5bceef00f821bffc31d33e7bdf29342be`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.16-20261219.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.16)
  - 修复部分禁连 .cn 域名或中国大陆 IP 的海外住宅代理在检测代理及环境启动时误报网络不可达的问题
  - [zh-TW] 修復部分禁連 .cn 網域或中國大陸 IP 的海外住宅代理在檢測代理及環境啟動時誤報網路無法連線的問題
  - [en-US] Fixed false network-unreachable errors during proxy testing and environment startup when using overseas residential proxies that block .cn domains or mainland China IPs
  - [ru-RU] Исправлена ложная ошибка недоступности сети при проверке прокси и запуске окружения через зарубежные резидентские прокси, блокирующие домены .cn или IP-адреса материкового Китая
- **macOS (Apple Silicon)**：`456vm-1.0.16-mac-20261219.dmg`（最低系统：macOS 13，SHA-256：`55ebc9cb2027f140f136524243664ae6f0894574e804c63dc2a49a03362c69a9`）— [官方下载](https://iso.456.com.cn/456vm-1.0.16-mac-20261219.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.16)
  - 修复部分禁连 .cn 域名或中国大陆 IP 的海外住宅代理在检测代理及环境启动时误报网络不可达的问题
  - [zh-TW] 修復部分禁連 .cn 網域或中國大陸 IP 的海外住宅代理在檢測代理及環境啟動時誤報網路無法連線的問題
  - [en-US] Fixed false network-unreachable errors during proxy testing and environment startup when using overseas residential proxies that block .cn domains or mainland China IPs
  - [ru-RU] Исправлена ложная ошибка недоступности сети при проверке прокси и запуске окружения через зарубежные резидентские прокси, блокирующие домены .cn или IP-адреса материкового Китая
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.16.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.16.tar.gz

## v1.0.15 (2026-12-18)

- **Windows (x64)**：`456vm-setup-1.0.15-20261218.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`c77d1670d19ed602f4474a46a0937ff3e58fc558b88753bcb9916fc9bfe361de`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.15-20261218.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.15)
  - 新增新用户注册默认赠送 3 天个人版免费体验（含独立代理与整机硬件指纹）
  - 优化体验与套餐到期后的续费、卡密兑换及邀请好友领时长引导
  - [zh-TW] 新增新用戶註冊預設贈送 3 天個人版免費體驗（含獨立代理與整機硬體指紋）
  - [zh-TW] 最佳化體驗與方案到期後的續約、序號兌換及邀請好友領時長引導
  - [en-US] Added a 3-day Personal (Starter) free trial by default for new user signups (includes dedicated proxy and full-machine hardware fingerprint)
  - [en-US] Improved post-expiry renewal, activation code redemption, and friend-referral reward guidance
  - [ru-RU] Добавлен бесплатный 3-дневный пробный период тарифа «Старт» по умолчанию при регистрации новых пользователей (включая выделенный прокси и полный аппаратный отпечаток)
  - [ru-RU] Улучшены подсказки по продлению, активации кодов и получению бонусных дней за приглашение друзей после истечения срока доступа
- **macOS (Apple Silicon)**：`456vm-1.0.15-mac-20261218.dmg`（最低系统：macOS 13，SHA-256：`5b5f792338d596b208136bd1e1e0a940c29ffb4b5a77d701083cb7de632d8bf1`）— [官方下载](https://iso.456.com.cn/456vm-1.0.15-mac-20261218.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.15)
  - 新增新用户注册默认赠送 3 天个人版免费体验（含独立代理与整机硬件指纹）
  - 优化体验与套餐到期后的续费、卡密兑换及邀请好友领时长引导
  - [zh-TW] 新增新用戶註冊預設贈送 3 天個人版免費體驗（含獨立代理與整機硬體指紋）
  - [zh-TW] 最佳化體驗與方案到期後的續約、序號兌換及邀請好友領時長引導
  - [en-US] Added a 3-day Personal (Starter) free trial by default for new user signups (includes dedicated proxy and full-machine hardware fingerprint)
  - [en-US] Improved post-expiry renewal, activation code redemption, and friend-referral reward guidance
  - [ru-RU] Добавлен бесплатный 3-дневный пробный период тарифа «Старт» по умолчанию при регистрации новых пользователей (включая выделенный прокси и полный аппаратный отпечаток)
  - [ru-RU] Улучшены подсказки по продлению, активации кодов и получению бонусных дней за приглашение друзей после истечения срока доступа
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.15.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.15.tar.gz

## v1.0.14 (2026-12-17)

- **Windows (x64)**：`456vm-setup-1.0.14-20261217.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`1ab3e53a91dbf8be5e6f0322d1372dfa0ccd27211c2d657e72c26114153f660d`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.14-20261217.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.14)
  - 修复至强 E5 等处理器电脑上 Windows 虚拟机初始化最后一步超时失败的问题
  - 提升系统初始化原地重启与开机代理握手的串口通信稳定性
  - [zh-TW] 修復 Xeon E5 等處理器電腦上 Windows 虛擬機初始化最後一步逾時失敗的問題
  - [zh-TW] 提升系統初始化原地重啟與開機代理握手的序列埠通訊穩定性
  - [en-US] Fixed a timeout in the final step of Windows VM initialization on Xeon E5 and slower CPUs
  - [en-US] Improved serial handshake stability across in-place reboots during system setup
  - [ru-RU] Исправлен сбой по тайм-ауту на последнем шаге инициализации ВМ Windows на процессорах Xeon E5 и более медленных ЦП
  - [ru-RU] Повышена стабильность обмена по последовательному порту при перезагрузках во время настройки системы
- **macOS (Apple Silicon)**：`456vm-1.0.14-mac-20261217.dmg`（最低系统：macOS 13，SHA-256：`8414eaa2637bb27012629d26021770856357f12bb0f89183212f40271337121b`）— [官方下载](https://iso.456.com.cn/456vm-1.0.14-mac-20261217.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.14)
  - 修复至强 E5 等处理器电脑上 Windows 虚拟机初始化最后一步超时失败的问题
  - 提升系统初始化原地重启与开机代理握手的串口通信稳定性
  - [zh-TW] 修復 Xeon E5 等處理器電腦上 Windows 虛擬機初始化最後一步逾時失敗的問題
  - [zh-TW] 提升系統初始化原地重啟與開機代理握手的序列埠通訊穩定性
  - [en-US] Fixed a timeout in the final step of Windows VM initialization on Xeon E5 and slower CPUs
  - [en-US] Improved serial handshake stability across in-place reboots during system setup
  - [ru-RU] Исправлен сбой по тайм-ауту на последнем шаге инициализации ВМ Windows на процессорах Xeon E5 и более медленных ЦП
  - [ru-RU] Повышена стабильность обмена по последовательному порту при перезагрузках во время настройки системы
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.14.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.14.tar.gz

## v1.0.13 (2026-12-16)

- **Windows (x64)**：`456vm-setup-1.0.13-20261215.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`fadb8c38b3bde8c1f61b7ce75931da3f38df540e4f869a05c0963a8ec4a67f72`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.13-20261215.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.13)
  - 新增虚拟机本地极速快照（创建、恢复、删除，付费隔离环境与免费虚拟机均支持）
  - 免费虚拟机新增双向剪贴板与拖拽传文件、共享文件夹、本地端口转发及 Metal/Vulkan 3D 硬件加速
  - 免费虚拟机支持 Windows 11 官方镜像 PCIe VirtIO 极速自动安装与一键挂载增强工具盘
  - [zh-TW] 新增虛擬機本機極速快照（建立、還原、刪除，付費隔離環境與免費虛擬機均支援）
  - [zh-TW] 免費虛擬機新增雙向剪貼簿與拖曳傳檔、共用資料夾、本機連接埠轉發及 Metal/Vulkan 3D 硬體加速
  - [zh-TW] 免費虛擬機支援 Windows 11 官方映像 PCIe VirtIO 極速自動安裝與一鍵掛載增強工具光碟
  - [en-US] Added instant local VM snapshots (create, restore, delete) for both Isolated Environments and Free VMs
  - [en-US] Added bidirectional clipboard & drag-and-drop file transfer, shared folders, local port forwarding, and Metal/Vulkan 3D GPU acceleration for Free VMs
  - [en-US] Accelerated Windows 11 ISO setup on Free VMs via PCIe VirtIO with one-click Guest Tools ISO mounting
  - [ru-RU] Добавлены мгновенные локальные снимки ВМ (создание, восстановление, удаление) для изолированных сред и бесплатных ВМ
  - [ru-RU] Для бесплатных ВМ добавлены двусторонний буфер обмена и перетаскивание файлов, общие папки, проброс локальных портов и 3D-ускорение Metal/Vulkan
  - [ru-RU] Ускорена установка Windows 11 из ISO в бесплатных ВМ через PCIe VirtIO с подключением диска гостевых инструментов в один клик
- **macOS (Apple Silicon)**：`456vm-1.0.13-mac-20261215.dmg`（最低系统：macOS 13，SHA-256：`8cb2d8d4972cc49ff87fc159c96be077a86e92e134e2dd1c9687d8ed145b34e5`）— [官方下载](https://iso.456.com.cn/456vm-1.0.13-mac-20261215.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.13)
  - 新增虚拟机本地极速快照（创建、恢复、删除，付费隔离环境与免费虚拟机均支持）
  - 免费虚拟机新增双向剪贴板与拖拽传文件、共享文件夹、本地端口转发及 Metal/Vulkan 3D 硬件加速
  - 免费虚拟机支持 Windows 11 官方镜像 PCIe VirtIO 极速自动安装与一键挂载增强工具盘
  - [zh-TW] 新增虛擬機本機極速快照（建立、還原、刪除，付費隔離環境與免費虛擬機均支援）
  - [zh-TW] 免費虛擬機新增雙向剪貼簿與拖曳傳檔、共用資料夾、本機連接埠轉發及 Metal/Vulkan 3D 硬體加速
  - [zh-TW] 免費虛擬機支援 Windows 11 官方映像 PCIe VirtIO 極速自動安裝與一鍵掛載增強工具光碟
  - [en-US] Added instant local VM snapshots (create, restore, delete) for both Isolated Environments and Free VMs
  - [en-US] Added bidirectional clipboard & drag-and-drop file transfer, shared folders, local port forwarding, and Metal/Vulkan 3D GPU acceleration for Free VMs
  - [en-US] Accelerated Windows 11 ISO setup on Free VMs via PCIe VirtIO with one-click Guest Tools ISO mounting
  - [ru-RU] Добавлены мгновенные локальные снимки ВМ (создание, восстановление, удаление) для изолированных сред и бесплатных ВМ
  - [ru-RU] Для бесплатных ВМ добавлены двусторонний буфер обмена и перетаскивание файлов, общие папки, проброс локальных портов и 3D-ускорение Metal/Vulkan
  - [ru-RU] Ускорена установка Windows 11 из ISO в бесплатных ВМ через PCIe VirtIO с подключением диска гостевых инструментов в один клик
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.13.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.13.tar.gz

## v1.0.12 (2026-12-15)

- **Windows (x64)**：`456vm-setup-1.0.12-20261215.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`c7efeea3cd1b1545402df5e4811313c576f1beba52a8e3f7a2e635e13901719e`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.12-20261215.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.12)
  - 新增邀请返会员与免费虚拟机多系统自选 ISO 下载与管理
  - 修复 Mac 与 Windows 虚拟机鼠标光标偶发不可见的问题
  - 优化免费虚拟机删除与后台下载进度显示
  - [zh-TW] 新增邀請返會員與免費虛擬機多系統自選 ISO 下載與管理
  - [zh-TW] 修復 Mac 與 Windows 虛擬機滑鼠游標偶發不可見的問題
  - [zh-TW] 優化免費虛擬機刪除與背景下載進度顯示
  - [en-US] Added referral rewards and Free VM workspace with direct OS ISO downloads
  - [en-US] Fixed an issue where the guest mouse cursor could become invisible on macOS and Windows
  - [en-US] Improved Free VM deletion and background download progress display
  - [ru-RU] Добавлены реферальные награды и бесплатные ВМ с прямой загрузкой ISO-образов ОС
  - [ru-RU] Исправлена проблема, из-за которой курсор мыши в гостевой ОС мог становиться невидимым на macOS и Windows
  - [ru-RU] Улучшено удаление бесплатных ВМ и отображение прогресса фоновой загрузки
- **macOS (Apple Silicon)**：`456vm-1.0.12-mac-20261215.dmg`（最低系统：macOS 13，SHA-256：`04e7a5198e1c41cc7b112a9ade8e8abdfde8796c6ddcbdb91af419144bd8a066`）— [官方下载](https://iso.456.com.cn/456vm-1.0.12-mac-20261215.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.12)
  - 新增邀请返会员与免费虚拟机多系统自选 ISO 下载与管理
  - 修复 Mac 与 Windows 虚拟机鼠标光标偶发不可见的问题
  - 优化免费虚拟机删除与后台下载进度显示
  - [zh-TW] 新增邀請返會員與免費虛擬機多系統自選 ISO 下載與管理
  - [zh-TW] 修復 Mac 與 Windows 虛擬機滑鼠游標偶發不可見的問題
  - [zh-TW] 優化免費虛擬機刪除與背景下載進度顯示
  - [en-US] Added referral rewards and Free VM workspace with direct OS ISO downloads
  - [en-US] Fixed an issue where the guest mouse cursor could become invisible on macOS and Windows
  - [en-US] Improved Free VM deletion and background download progress display
  - [ru-RU] Добавлены реферальные награды и бесплатные ВМ с прямой загрузкой ISO-образов ОС
  - [ru-RU] Исправлена проблема, из-за которой курсор мыши в гостевой ОС мог становиться невидимым на macOS и Windows
  - [ru-RU] Улучшено удаление бесплатных ВМ и отображение прогресса фоновой загрузки
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.12.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.12.tar.gz

## v1.0.11 (2026-12-15)

- **Windows (x64)**：`456vm-setup-1.0.11-20261215.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`393128720626b3fd9d9177ce772b11048e1d5db7be4008f3efa1007fc30f2f75`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.11-20261215.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.11)
  - 新增好友裂变奖励：邀请 3 名真实用户即可免费领取 3 天个人版会员（可无限叠加）
  - 新增免费虚拟机：支持本地官方母盘一键创建、自选 ISO/IPSW 镜像及运行中热插拔 ISO
  - 官方系统 ISO 列表支持云端动态下发与热更新
  - [zh-TW] 新增好友裂變獎勵：邀請 3 名真實用戶即可免費領取 3 天個人版會員（可無限疊加）
  - [zh-TW] 新增免費虛擬機：支持本地官方母盤一鍵建立、自選 ISO/IPSW 映像及運行中熱插拔 ISO
  - [zh-TW] 官方系統 ISO 列表支持雲端動態下發與熱更新
  - [en-US] Referral rewards: invite 3 genuine users to claim 3 free days of Personal plan (unlimited stacking)
  - [en-US] Free VMs: create from official base images, custom ISO/IPSW installers, and live hot-swap ISO support
  - [en-US] Cloud-managed official OS ISO catalog for instant updates
  - [ru-RU] Реферальная программа: пригласите 3 реальных пользователей и получите 3 дня тарифа Personal бесплатно (без ограничений)
  - [ru-RU] Бесплатные ВМ: создание из официальных образов, свои ISO/IPSW и горячая замена ISO на лету
  - [ru-RU] Динамический облачный каталог официальных образов ОС ISO
- **macOS (Apple Silicon)**：`456vm-1.0.11-mac-20261215.dmg`（最低系统：macOS 13，SHA-256：`770b8a57cc06cd3794ffffbb54f22738429d5339d5fed59717d7206915a43ee6`）— [官方下载](https://iso.456.com.cn/456vm-1.0.11-mac-20261215.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.11)
  - 新增好友裂变奖励：邀请 3 名真实用户即可免费领取 3 天个人版会员（可无限叠加）
  - 新增免费虚拟机：支持本地官方母盘一键创建、自选 ISO/IPSW 镜像及运行中热插拔 ISO
  - 官方系统 ISO 列表支持云端动态下发与热更新
  - [zh-TW] 新增好友裂變獎勵：邀請 3 名真實用戶即可免費領取 3 天個人版會員（可無限疊加）
  - [zh-TW] 新增免費虛擬機：支持本地官方母盤一鍵建立、自選 ISO/IPSW 映像及運行中熱插拔 ISO
  - [zh-TW] 官方系統 ISO 列表支持雲端動態下發與熱更新
  - [en-US] Referral rewards: invite 3 genuine users to claim 3 free days of Personal plan (unlimited stacking)
  - [en-US] Free VMs: create from official base images, custom ISO/IPSW installers, and live hot-swap ISO support
  - [en-US] Cloud-managed official OS ISO catalog for instant updates
  - [ru-RU] Реферальная программа: пригласите 3 реальных пользователей и получите 3 дня тарифа Personal бесплатно (без ограничений)
  - [ru-RU] Бесплатные ВМ: создание из официальных образов, свои ISO/IPSW и горячая замена ISO на лету
  - [ru-RU] Динамический облачный каталог официальных образов ОС ISO
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.11.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.11.tar.gz

## v1.0.10 (2026-12-14)

- **Windows (x64)**：`456vm-setup-1.0.10-20261214.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`720fafc22a90a0d09bf96292cb1c9eec45e862b53cd190817e772129d9e6624e`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.10-20261214.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.10)
  - 新增双向复制粘贴与文件拖拽（支持 Windows 与 macOS），并修复多语言包初始化重启后的连接稳定性
  - 硬件身份与固件隐身全面增强（AMD/Intel 平台主桥与声卡对齐、WoA PCI 设备与 UEFI 启动项去特征、全机型 SMBIOS 完整度与 ACPI 温度区补齐、每环境唯一 GPT 磁盘/分区 GUID）
  - 新建 Windows 环境默认系统盘容量升级为 256 GB（稀疏分配）
  - [zh-TW] 新增雙向複製貼上與檔案拖曳（支援 Windows 與 macOS），並修正多語言包初始化重新啟動後的連線穩定性
  - [zh-TW] 硬體身分與韌體隱匿全面增強（AMD/Intel 平台主橋與音效卡對齊、WoA PCI 裝置與 UEFI 開機項目去特徵、全機型 SMBIOS 完整度與 ACPI 溫度區補齊、每環境唯一 GPT 磁碟/分割區 GUID）
  - [zh-TW] 新建 Windows 環境預設系統碟容量升級為 256 GB（稀疏配置）
  - [en-US] Added bidirectional clipboard sync and file drag-and-drop (Windows & macOS), and improved post-reboot stability during language pack setup
  - [en-US] Enhanced hardware identity and firmware stealth across x64 and WoA (chipset host bridge & audio alignment, UEFI boot entry cleanup, full SMBIOS & ACPI thermal tables, per-profile GPT disk/partition GUIDs)
  - [en-US] Increased default system disk size for new Windows profiles to 256 GB (sparse allocation)
  - [ru-RU] Добавлены двусторонний буфер обмена и перетаскивание файлов (Windows и macOS), повышена стабильность после перезагрузки при установке языковых пакетов
  - [ru-RU] Усилена маскировка оборудования и прошивки на x64 и WoA (мост и аудиосистема, очистка записей загрузки UEFI, полные таблицы SMBIOS и ACPI ThermalZone, уникальные GUID дисков и разделов GPT)
  - [ru-RU] Увеличен объём системного диска по умолчанию для новых профилей Windows до 256 ГБ (разреженное выделение)
- **macOS (Apple Silicon)**：`456vm-1.0.10-mac-20261214.dmg`（最低系统：macOS 13，SHA-256：`a1b7338b4441d8dbfc352ca58fa4e49cda51aa81d687ecf67db410b0a4f13e24`）— [官方下载](https://iso.456.com.cn/456vm-1.0.10-mac-20261214.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.10)
  - 新增双向复制粘贴与文件拖拽（支持 Windows 与 macOS），并修复多语言包初始化重启后的连接稳定性
  - 硬件身份与固件隐身全面增强（AMD/Intel 平台主桥与声卡对齐、WoA PCI 设备与 UEFI 启动项去特征、全机型 SMBIOS 完整度与 ACPI 温度区补齐、每环境唯一 GPT 磁盘/分区 GUID）
  - 新建 Windows 环境默认系统盘容量升级为 256 GB（稀疏分配）
  - [zh-TW] 新增雙向複製貼上與檔案拖曳（支援 Windows 與 macOS），並修正多語言包初始化重新啟動後的連線穩定性
  - [zh-TW] 硬體身分與韌體隱匿全面增強（AMD/Intel 平台主橋與音效卡對齊、WoA PCI 裝置與 UEFI 開機項目去特徵、全機型 SMBIOS 完整度與 ACPI 溫度區補齊、每環境唯一 GPT 磁碟/分割區 GUID）
  - [zh-TW] 新建 Windows 環境預設系統碟容量升級為 256 GB（稀疏配置）
  - [en-US] Added bidirectional clipboard sync and file drag-and-drop (Windows & macOS), and improved post-reboot stability during language pack setup
  - [en-US] Enhanced hardware identity and firmware stealth across x64 and WoA (chipset host bridge & audio alignment, UEFI boot entry cleanup, full SMBIOS & ACPI thermal tables, per-profile GPT disk/partition GUIDs)
  - [en-US] Increased default system disk size for new Windows profiles to 256 GB (sparse allocation)
  - [ru-RU] Добавлены двусторонний буфер обмена и перетаскивание файлов (Windows и macOS), повышена стабильность после перезагрузки при установке языковых пакетов
  - [ru-RU] Усилена маскировка оборудования и прошивки на x64 и WoA (мост и аудиосистема, очистка записей загрузки UEFI, полные таблицы SMBIOS и ACPI ThermalZone, уникальные GUID дисков и разделов GPT)
  - [ru-RU] Увеличен объём системного диска по умолчанию для новых профилей Windows до 256 ГБ (разреженное выделение)
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.10.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.10.tar.gz

## v1.0.9 (2026-12-13)

- **Windows (x64)**：`456vm-setup-1.0.9-20261213.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`b36fcbc7acdd2a695b2bbf957049c521f748dae2abbcbbbd07c736865c257f2f`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.9-20261213.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.9)
  - 优化多环境列表刷新，减少重复传输，修复列表状态回退和切换账号后显示异常的问题。
  - 加强系统母盘导入校验。导出诊断信息时，默认不包含截图。
  - [zh-TW] 改善多環境清單重新整理，減少重複傳輸，修正清單狀態回復舊值及切換帳號後顯示異常的問題。
  - [zh-TW] 加強系統母碟匯入檢查。匯出診斷資訊時，預設不包含螢幕截圖。
  - [en-US] Reduced repeated data transfers when refreshing multiple environments. Fixed stale lists after changes or account switches.
  - [en-US] Added base image import checks. Diagnostic exports now exclude screenshots by default.
  - [ru-RU] Уменьшен объём передачи данных при обновлении списка сред. Исправлено отображение устаревших данных после смены аккаунта.
  - [ru-RU] Усилена проверка базовых образов при импорте. Снимки экрана по умолчанию исключены из отчётов.
- **macOS (Apple Silicon)**：`456vm-1.0.9-mac-20261213.dmg`（最低系统：macOS 13，SHA-256：`ae3e5db81e86a1dd3e99975b91929d27520357642987a10513e4d98e95a1cddb`）— [官方下载](https://iso.456.com.cn/456vm-1.0.9-mac-20261213.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.9)
  - 优化多环境列表刷新，减少重复传输，修复列表状态回退和切换账号后显示异常的问题。
  - 加强系统母盘导入校验。导出诊断信息时，默认不包含截图。
  - [zh-TW] 改善多環境清單重新整理，減少重複傳輸，修正清單狀態回復舊值及切換帳號後顯示異常的問題。
  - [zh-TW] 加強系統母碟匯入檢查。匯出診斷資訊時，預設不包含螢幕截圖。
  - [en-US] Reduced repeated data transfers when refreshing multiple environments. Fixed stale lists after changes or account switches.
  - [en-US] Added base image import checks. Diagnostic exports now exclude screenshots by default.
  - [ru-RU] Уменьшен объём передачи данных при обновлении списка сред. Исправлено отображение устаревших данных после смены аккаунта.
  - [ru-RU] Усилена проверка базовых образов при импорте. Снимки экрана по умолчанию исключены из отчётов.
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.9.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.9.tar.gz

## v1.0.8 (2026-12-13)

- **Windows (x64)**：`456vm-setup-1.0.8-20261213.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`ec7b5616598977462681d2a525267e4468d3da2b23e283a818abbae6f1285780`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.8-20261213.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.8)
  - 修复 Windows 虚拟机中鼠标指针偶尔卡在左右双箭头、重新移入窗口后形状不正确的问题。
  - [zh-TW] 修正 Windows 虛擬機中滑鼠指標偶爾卡在左右雙箭頭、重新移入視窗後形狀不正確的問題。
  - [en-US] Fixed the mouse pointer getting stuck as a horizontal resize arrow or showing the wrong shape when returning to a Windows VM window.
  - [ru-RU] Исправлена ошибка, из-за которой указатель мыши в виртуальной машине Windows оставался в виде горизонтальной двойной стрелки или отображался неправильно при возврате в окно.
- **macOS (Apple Silicon)**：`456vm-1.0.8-mac-20261213.dmg`（最低系统：macOS 13，SHA-256：`02cf0efa75b7eb63cce7c7be797f6327c32a4b3131f70846c51929eff6b21b20`）— [官方下载](https://iso.456.com.cn/456vm-1.0.8-mac-20261213.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.8)
  - 修复 Windows 虚拟机中鼠标指针偶尔卡在左右双箭头、重新移入窗口后形状不正确的问题。
  - [zh-TW] 修正 Windows 虛擬機中滑鼠指標偶爾卡在左右雙箭頭、重新移入視窗後形狀不正確的問題。
  - [en-US] Fixed the mouse pointer getting stuck as a horizontal resize arrow or showing the wrong shape when returning to a Windows VM window.
  - [ru-RU] Исправлена ошибка, из-за которой указатель мыши в виртуальной машине Windows оставался в виде горизонтальной двойной стрелки или отображался неправильно при возврате в окно.
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.8.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.8.tar.gz

## v1.0.7 (2026-12-13)

- **Windows (x64)**：`456vm-setup-1.0.7-20261213.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`7ae43e42e2953550d3c9f3eaed436f3bf4e5cf9050ec57be64221503d8854db9`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.7-20261213.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.7)
  - 系统镜像、语言包和更新支持多节点并行下载，繁忙时自动切换来源，下载中断后可续传
  - 优化虚拟机窗口缩放和全屏切换，修复部分鼠标定位问题
  - 新版默认使用浅色主题，可在设置中切换
  - [zh-TW] 系統映像、語言套件和更新支援多節點平行下載，忙碌時自動切換來源，下載中斷後可續傳
  - [zh-TW] 改善虛擬機視窗縮放與全螢幕切換，修正部分滑鼠定位問題
  - [zh-TW] 新版預設使用淺色主題，可在設定中切換
  - [en-US] Download system images, language packs and updates from several nodes at once. Downloads switch sources when busy and resume after interruptions.
  - [en-US] Improved window scaling, full-screen transitions and mouse positioning.
  - [en-US] Light mode is now the default. You can change it in Settings.
  - [ru-RU] Образы систем, языковые пакеты и обновления загружаются с нескольких узлов одновременно. Загрузка возобновляется после обрыва и переключается на свободные узлы.
  - [ru-RU] Улучшены масштабирование окна, переход в полноэкранный режим и позиционирование мыши.
  - [ru-RU] По умолчанию включена светлая тема. Её можно изменить в настройках.
- **macOS (Apple Silicon)**：`456vm-1.0.7-mac-20261213.dmg`（最低系统：macOS 13，SHA-256：`edfe671fa75d27f403c6ea9bcd66f93706d1e187363c292fa5f015dd0e88bb32`）— [官方下载](https://iso.456.com.cn/456vm-1.0.7-mac-20261213.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.7)
  - 系统镜像、语言包和更新支持多节点并行下载，繁忙时自动切换来源，下载中断后可续传
  - 优化虚拟机窗口缩放和全屏切换，修复部分鼠标定位问题
  - 新版默认使用浅色主题，可在设置中切换
  - [zh-TW] 系統映像、語言套件和更新支援多節點平行下載，忙碌時自動切換來源，下載中斷後可續傳
  - [zh-TW] 改善虛擬機視窗縮放與全螢幕切換，修正部分滑鼠定位問題
  - [zh-TW] 新版預設使用淺色主題，可在設定中切換
  - [en-US] Download system images, language packs and updates from several nodes at once. Downloads switch sources when busy and resume after interruptions.
  - [en-US] Improved window scaling, full-screen transitions and mouse positioning.
  - [en-US] Light mode is now the default. You can change it in Settings.
  - [ru-RU] Образы систем, языковые пакеты и обновления загружаются с нескольких узлов одновременно. Загрузка возобновляется после обрыва и переключается на свободные узлы.
  - [ru-RU] Улучшены масштабирование окна, переход в полноэкранный режим и позиционирование мыши.
  - [ru-RU] По умолчанию включена светлая тема. Её можно изменить в настройках.
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.7.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.7.tar.gz

## v1.0.6 (2026-12-11)

- **Windows (x64)**：`456vm-setup-1.0.6-20261211.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`3a3999ac7074ef0a3bb0ce6b44045e4dc345e1432ee5d3add94b46346590f4e5`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.6-20261211.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.6)
  - 新建环境的初始化明显更快，完成后会弹出通知
  - 虚拟机窗口始终清晰显示：屏幕放不下时自动换成合适的分辨率，不再缩放发虚
  - 代理检测新增“微软判定的地区”，与出口国家不一致时提醒
  - 繁体中文等语言的系统界面翻译更完整
  - 多项细节与稳定性改进
  - [zh-TW] 新建環境的初始化明顯更快，完成後會跳出通知
  - [zh-TW] 虛擬機視窗始終清晰顯示：螢幕放不下時自動換成合適的解析度，不再縮放模糊
  - [zh-TW] 代理檢測新增「微軟判定的地區」，與出口國家不一致時提醒
  - [zh-TW] 繁體中文等語言的系統介面翻譯更完整
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] New environments initialize much faster and notify you when they are ready
  - [en-US] The VM window is always sharp: when it does not fit, the VM switches to a resolution that fits instead of scaling the picture
  - [en-US] The proxy check now shows where Microsoft places the exit IP and warns when it differs from the exit country
  - [en-US] More complete system UI translation for Traditional Chinese and other languages
  - [en-US] Minor fixes and stability improvements
  - [ru-RU] Новые среды инициализируются заметно быстрее и сообщают о готовности уведомлением
  - [ru-RU] Окно ВМ всегда чёткое: если оно не помещается, ВМ переключается на подходящее разрешение вместо масштабирования картинки
  - [ru-RU] Проверка прокси показывает, где Microsoft определяет выходной IP, и предупреждает, если это не страна выхода
  - [ru-RU] Более полный перевод системного интерфейса для традиционного китайского и других языков
  - [ru-RU] Мелкие исправления и повышение стабильности
- **macOS (Apple Silicon)**：`456vm-1.0.6-mac-20261211.dmg`（最低系统：macOS 13，SHA-256：`b3510973ddfe2fc4b800831304092eac0291ec9c887ea3a99ec3644a519c155c`）— [官方下载](https://iso.456.com.cn/456vm-1.0.6-mac-20261211.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.6)
  - 新建环境的初始化明显更快，完成后会弹出通知
  - 虚拟机窗口始终清晰显示：屏幕放不下时自动换成合适的分辨率，不再缩放发虚
  - 代理检测新增“微软判定的地区”，与出口国家不一致时提醒
  - 繁体中文等语言的系统界面翻译更完整
  - 多项细节与稳定性改进
  - [zh-TW] 新建環境的初始化明顯更快，完成後會跳出通知
  - [zh-TW] 虛擬機視窗始終清晰顯示：螢幕放不下時自動換成合適的解析度，不再縮放模糊
  - [zh-TW] 代理檢測新增「微軟判定的地區」，與出口國家不一致時提醒
  - [zh-TW] 繁體中文等語言的系統介面翻譯更完整
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] New environments initialize much faster and notify you when they are ready
  - [en-US] The VM window is always sharp: when it does not fit, the VM switches to a resolution that fits instead of scaling the picture
  - [en-US] The proxy check now shows where Microsoft places the exit IP and warns when it differs from the exit country
  - [en-US] More complete system UI translation for Traditional Chinese and other languages
  - [en-US] Minor fixes and stability improvements
  - [ru-RU] Новые среды инициализируются заметно быстрее и сообщают о готовности уведомлением
  - [ru-RU] Окно ВМ всегда чёткое: если оно не помещается, ВМ переключается на подходящее разрешение вместо масштабирования картинки
  - [ru-RU] Проверка прокси показывает, где Microsoft определяет выходной IP, и предупреждает, если это не страна выхода
  - [ru-RU] Более полный перевод системного интерфейса для традиционного китайского и других языков
  - [ru-RU] Мелкие исправления и повышение стабильности
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.6.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.6.tar.gz

## v1.0.5 (2026-12-11)

- **Windows (x64)**：`456vm-setup-1.0.5-20261211.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`a86fbb5a3eec19d05ef38532e8c391ce01a9265361f891896e06fa0137ab08b3`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.5-20261211.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.5)
  - 修复虚拟机窗口的鼠标问题：指针与实际鼠标位置一致，鼠标可以自由移出窗口
  - 点「打开」后虚拟机窗口会显示到最前面（任务栏按钮闪烁提示），并新增「显示窗口」按钮
  - 有新版本或母盘更新时会及时提示
  - 多项细节与稳定性改进
  - [zh-TW] 修正虛擬機視窗的滑鼠問題：指標與實際滑鼠位置一致，滑鼠可以自由移出視窗
  - [zh-TW] 按下「開啟」後虛擬機視窗會顯示到最前面（工作列按鈕閃爍提示），並新增「顯示視窗」按鈕
  - [zh-TW] 有新版本或母碟更新時會即時提示
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] Fixed the mouse in the VM window: the pointer now matches your real mouse and moves freely out of the window
  - [en-US] After you click Start, the VM window comes to the front (its taskbar button flashes), and there is a new Show window button
  - [en-US] New app versions and base image updates are now announced promptly
  - [en-US] Many minor fixes and stability improvements
  - [ru-RU] Исправлена работа мыши в окне виртуальной машины: указатель совпадает с реальной мышью и свободно выходит за пределы окна
  - [ru-RU] После нажатия «Запустить» окно виртуальной машины выводится на передний план (кнопка на панели задач мигает); добавлена кнопка «Показать окно»
  - [ru-RU] О новых версиях программы и обновлениях базовых образов теперь сообщается сразу
  - [ru-RU] Множество мелких исправлений и улучшений стабильности
- **macOS (Apple Silicon)**：`456vm-1.0.5-mac-20261211.dmg`（最低系统：macOS 13，SHA-256：`6f28a36373b08340cf10da921d9227b261109e2975a233c1fd55983724b2f939`）— [官方下载](https://iso.456.com.cn/456vm-1.0.5-mac-20261211.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.5)
  - 点击“打开”后虚拟机窗口会显示在最前面，并新增“显示窗口”按钮
  - 有新版本或母盘更新时会及时提示
  - 多项细节与稳定性改进
  - [zh-TW] 點擊「開啟」後虛擬機視窗會顯示在最前面，並新增「顯示視窗」按鈕
  - [zh-TW] 有新版本或母碟更新時會及時提示
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] After you click Start, the VM window comes to the front; new Show window button
  - [en-US] New app versions and base image updates are now announced promptly
  - [en-US] Minor fixes and stability improvements
  - [ru-RU] После нажатия «Запустить» окно ВМ выводится на передний план; новая кнопка «Показать окно»
  - [ru-RU] О новых версиях приложения и обновлениях базовых образов теперь сообщается сразу
  - [ru-RU] Мелкие исправления и повышение стабильности
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.5.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.5.tar.gz

## v1.0.4 (2026-12-11)

- **Windows (x64)**：`456vm-setup-1.0.4-20261211.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`9892fd01babe6a14604f6629094bb8bd93cf7ba30c29b4269710734e474f89f8`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.4-20261211.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.4)
  - 修复用较早母盘创建的环境开机卡住、进不了 Windows 的问题
  - 环境初始化出问题时更快停下并说明原因，可在设置中导出诊断信息
  - 付款时直接显示支付宝二维码，用支付宝扫一扫即可付款
  - 任务栏和窗口图标更清晰
  - 每个环境使用各自独立的固件标识
  - 改进 Intel 电脑上的兼容性，以及多项细节与稳定性改进
  - [zh-TW] 修正以較早母碟建立的環境開機卡住、無法進入 Windows 的問題
  - [zh-TW] 環境初始化出問題時更快停下並說明原因，可在設定中匯出診斷資訊
  - [zh-TW] 付款時直接顯示支付寶 QR Code，用支付寶掃一掃即可付款
  - [zh-TW] 工作列與視窗圖示更清晰
  - [zh-TW] 每個環境使用各自獨立的韌體識別資訊
  - [zh-TW] 改進 Intel 電腦上的相容性，以及多項細節與穩定性改進
  - [en-US] Fixed profiles created from older base images getting stuck at startup instead of booting Windows
  - [en-US] Initialization problems now stop sooner with a clear reason, and diagnostics can be exported in Settings
  - [en-US] Checkout shows an Alipay QR code right away: scan it with Alipay to pay
  - [en-US] Sharper taskbar and window icons
  - [en-US] Each profile now has its own firmware identity
  - [en-US] Better compatibility on Intel PCs, plus minor fixes and stability improvements
  - [ru-RU] Исправлено зависание при запуске профилей, созданных из старых базовых образов
  - [ru-RU] Сбой инициализации теперь выявляется быстрее и с понятной причиной; диагностику можно экспортировать в настройках
  - [ru-RU] При оплате сразу показывается QR-код Alipay: отсканируйте его в Alipay
  - [ru-RU] Более чёткие значки на панели задач и в окнах
  - [ru-RU] У каждого профиля теперь своя идентификация прошивки
  - [ru-RU] Улучшена совместимость с компьютерами на Intel, а также мелкие исправления и повышение стабильности
- **macOS (Apple Silicon)**：`456vm-1.0.4-mac-20261211.dmg`（最低系统：macOS 13，SHA-256：`aea3296488ed0c2f26e9355105dbae36dc8bd3c2075c22bcec94020a5b9fc53d`）— [官方下载](https://iso.456.com.cn/456vm-1.0.4-mac-20261211.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.4)
  - 环境初始化出问题时更快停下并说明原因，可在设置中导出诊断信息
  - 付款时直接显示支付宝二维码，用支付宝扫一扫即可付款
  - 应用图标更清晰，程序坞里的虚拟机窗口也显示应用图标
  - 多项细节与稳定性改进
  - [zh-TW] 環境初始化出問題時更快停下並說明原因，可在設定中匯出診斷資訊
  - [zh-TW] 付款時直接顯示支付寶 QR Code，用支付寶掃一掃即可付款
  - [zh-TW] 應用程式圖示更清晰，Dock 裡的虛擬機視窗也顯示應用程式圖示
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] Initialization problems now stop sooner with a clear reason, and diagnostics can be exported in Settings
  - [en-US] Checkout shows an Alipay QR code right away: scan it with Alipay to pay
  - [en-US] Sharper app icon, now also shown for VM windows in the Dock
  - [en-US] Minor fixes and stability improvements
  - [ru-RU] Сбой инициализации теперь выявляется быстрее и с понятной причиной; диагностику можно экспортировать в настройках
  - [ru-RU] При оплате сразу показывается QR-код Alipay: отсканируйте его в Alipay
  - [ru-RU] Более чёткий значок приложения, теперь и у окон ВМ в Dock
  - [ru-RU] Мелкие исправления и повышение стабильности
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.4.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.4.tar.gz

## v1.0.3 (2026-12-10)

- **Windows (x64)**：`456vm-setup-1.0.3-20261210.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`208b8b73f442a4695a943d5a83128df3ce9657c696639907b77e473af266ac86`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.3-20261210.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.3)
  - 安装包已使用代码签名证书签名，安装时显示已验证的发布者
  - 多项细节与稳定性改进
  - [zh-TW] 安裝程式已使用程式碼簽章憑證簽署，安裝時顯示已驗證的發行者
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] The installer is now code-signed and shows a verified publisher
  - [en-US] Minor fixes and stability improvements
  - [ru-RU] Установщик подписан сертификатом подписи кода и показывает проверенного издателя
  - [ru-RU] Мелкие исправления и повышение стабильности
- **macOS (Apple Silicon)**：`456vm-1.0.3-mac-20261210.dmg`（最低系统：macOS 13，SHA-256：`19d549f1a86edbffa316b3b37251df281cd1e99ff846cc41d0e3c6ceeaa213aa`）— [官方下载](https://iso.456.com.cn/456vm-1.0.3-mac-20261210.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.3)
  - 安装包已通过苹果公证，下载后可直接打开
  - 多项细节与稳定性改进
  - [zh-TW] 安裝包已通過蘋果公證，下載後可直接開啟
  - [zh-TW] 多項細節與穩定性改進
  - [en-US] The installer is now notarized by Apple and opens without extra steps
  - [en-US] Minor fixes and stability improvements
  - [ru-RU] Установщик заверен Apple и открывается без дополнительных шагов
  - [ru-RU] Мелкие исправления и повышение стабильности
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.3.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.3.tar.gz

## v1.0.2 (2026-12-10)

- **Windows (x64)**：`456vm-setup-1.0.2-20261210.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`681334175347b2ef06faae7e69bd8fcb0479e7a57267c772743757beb6240e07`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.2-20261210.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.2)
  - 新增俄语界面
  - 在线购买改为手机付款：扫码后在手机上选择支付宝或微信支付
  - 多项稳定性与安全改进
  - [zh-TW] 新增俄語介面
  - [zh-TW] 線上購買改為手機付款：掃碼後在手機上選擇支付寶或微信支付
  - [zh-TW] 多項穩定性與安全性改進
  - [en-US] Russian interface added
  - [en-US] Online purchases now finish on your phone: scan the code, then choose Alipay or WeChat Pay
  - [en-US] Stability and security improvements
  - [ru-RU] Добавлен русский интерфейс
  - [ru-RU] Онлайн-покупка теперь завершается на телефоне: отсканируйте код и выберите Alipay или WeChat Pay
  - [ru-RU] Улучшения стабильности и безопасности
- **macOS (Apple Silicon)**：`456vm-1.0.2-mac-20261210.dmg`（最低系统：macOS 13，SHA-256：`11edd7a8da2882b5d949b585e700b82e8e1f587dc7131a29851fd7e828f3c35a`）— [官方下载](https://iso.456.com.cn/456vm-1.0.2-mac-20261210.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.2)
  - 新增俄语界面
  - 在线购买改为手机付款：扫码后在手机上选择支付宝或微信支付
  - 多项稳定性与安全改进
  - [zh-TW] 新增俄語介面
  - [zh-TW] 線上購買改為手機付款：掃碼後在手機上選擇支付寶或微信支付
  - [zh-TW] 多項穩定性與安全性改進
  - [en-US] Russian interface added
  - [en-US] Online purchases now finish on your phone: scan the code, then choose Alipay or WeChat Pay
  - [en-US] Stability and security improvements
  - [ru-RU] Добавлен русский интерфейс
  - [ru-RU] Онлайн-покупка теперь завершается на телефоне: отсканируйте код и выберите Alipay или WeChat Pay
  - [ru-RU] Улучшения стабильности и безопасности
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.2.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.2.tar.gz

## v1.0.1 (2026-12-10)

- **Windows (x64)**：`456vm-setup-1.0.1-20261210.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`852645e77a1374385d52694950f4d8861c948e45e84c66b1e0c6ce27df565bd2`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.1-20261210.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.1)
  - 新建环境的系统标识与所选地区更一致
  - 客户端打开官网页面时使用当前界面语言
  - 下载、初始化与稳定性多项改进
  - [zh-TW] 新建環境的系統識別與所選地區更一致
  - [zh-TW] 用戶端開啟官網頁面時使用目前的介面語言
  - [zh-TW] 下載、初始化與穩定性多項改進
  - [en-US] New environments match their chosen region more consistently
  - [en-US] Website links open in the app's current language
  - [en-US] Improvements to downloads, setup and stability
- **macOS (Apple Silicon)**：`456vm-1.0.1-mac-20261210.dmg`（最低系统：macOS 13，SHA-256：`875c53f81bc2d8f3877762ce1201035a3e4ee8ce13c625154321f4f9d139afe6`）— [官方下载](https://iso.456.com.cn/456vm-1.0.1-mac-20261210.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.1)
  - 新建环境的系统标识与所选地区更一致
  - 客户端打开官网页面时使用当前界面语言
  - 下载、初始化与稳定性多项改进
  - [zh-TW] 新建環境的系統識別與所選地區更一致
  - [zh-TW] 用戶端開啟官網頁面時使用目前的介面語言
  - [zh-TW] 下載、初始化與穩定性多項改進
  - [en-US] New environments match their chosen region more consistently
  - [en-US] Website links open in the app's current language
  - [en-US] Improvements to downloads, setup and stability
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.1.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.1.tar.gz

## v1.0.0 (2026-12-10)

- **Windows (x64)**：`456vm-setup-1.0.0-20261210.exe`（最低系统：Windows 10 / 11 64 位，SHA-256：`7abfae9deb77e939bc85df523990988141a00a5682608c6147c87182417b6d3e`）— [官方下载](https://iso.456.com.cn/456vm-setup-1.0.0-20261210.exe) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.0)
  - 首个公开版本
  - [zh-TW] 首個公開版本
  - [en-US] First public release
- **macOS (Apple Silicon)**：`456vm-1.0.0-mac-20261210.dmg`（最低系统：macOS 13，SHA-256：`e5a1f7b7510011ea9d293cea56776bc227423bba5ec2ef4a6f26fbe61aebcec6`）— [官方下载](https://iso.456.com.cn/456vm-1.0.0-mac-20261210.dmg) · [GitHub Release](https://github.com/chaoren999/456vm/releases/tag/v1.0.0)
  - 首个公开版本
  - [zh-TW] 首個公開版本
  - [en-US] First public release
- **GPL 对应源码包**：`456vm-proxycore-src-1.0.0.tar.gz` — https://iso.456.com.cn/456vm-proxycore-src-1.0.0.tar.gz
