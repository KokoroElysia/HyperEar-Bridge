# HyperEar Bridge — 非官方 HyperOS 耳机控制实验项目

> [!IMPORTANT]
> This is an independent, unofficial community port. It is not an official release of LibrePods or LibrePods Hyper.
>
> 本仓库是独立的非官方移植项目，并非 LibrePods 原作者或 Wtrwx 的官方发行版。这是一个非常粗糙、由 AI 辅助完成的个人实验性移植，已知仍有多项问题，也可能存在大量未发现的 Bug。不是稳定版，不建议依赖它作为唯一的日常耳机控制方案。计划以实验性 Pre-release（预发布）形式分享；本候选版更换了项目标识、字体和图片，尚待公开版本编译及真机验证。

[![License: GPL-3.0-or-later](https://img.shields.io/badge/License-GPL--3.0--or--later-blue.svg)](./LICENSE)

## 项目简介

本项目以 [LibrePods v1.0.4](https://github.com/librepods-org/librepods/tree/v1.0.4) 为基础，移植 [Wtrwx / LibrePods Hyper RC4](https://github.com/Wtrwx/librepods-hyper/tree/hyper-v1.0.0-rc4) 中面向小米 HyperOS 的适配功能，目的是在尽量保留新版上游功能的同时，改善小米手机与 AirPods 的控制连接稳定性。

本项目不是从零编写的 AirPods 客户端，也不宣称拥有上游或 Hyper 原有功能的原创权。移植和构建排查过程使用了 AI 辅助。

## 主要改动

相对于原版 v1.0.4，本移植版本引入或适配了以下来自 Hyper RC4 的实现：

- 小米蓝牙扩展的 AACP / L2CAP 控制通道冲突处理，针对 AirPods 的 4097（0x1001）控制通道。
- HyperOS 电量、设备信息、融合设备中心及灵动岛相关集成。
- Smart Routing / TiPi 多设备路由、独立的辅助听力控制通道开关，以及连接处理与诊断日志。
- MIUIx 界面支持、AirPods Pro 3 心率协议等功能。

本移植还调整了新安装的自动连接、Smart Routing 与辅助听力通道的默认设置，并修复 Android SDK / Gradle CI 构建配置。原版源码中的现代 LSPosed Java / Native 模块入口、FOSS / Play 构建配置及其他上游功能被保留在工程中；本项目不保证所有功能在每种系统与耳机固件组合上均可正常运行。

## 当前验证状态（基于更换资源前的私人测试版）

- 移植版本：`1.0.4-hyper-port.1`（2026-12-19）。
- GitHub Actions 第 5 次构建：FOSS Debug APK 编译、上传与 JVM 回归测试通过。
- 测试 APK 中已核对 LSPosed API 101 Java / Native 入口和原生库。
### 真机测试范围 / Tested devices

目前仅维护者本人在以下组合进行了有限的真机测试：

| 项目 | 实测环境 |
| --- | --- |
| 手机 | 小米 17 Pro Max |
| 系统 | HyperOS 3（Android 16） |
| 耳机 | AirPods Pro 3 |
| 耳机固件 | `9B47` |
| 连接 | 系统蓝牙音频 + LibrePods 耳机控制；另有一部 iPhone 参与多设备切换测试 |

在模拟 Apple 设备、允许 Smart Routing 自动切换与自动连接到此设备开启，辅助听力控制通道关闭的配置下，维护者的短时间测试中暂未出现先前的反复自动断连；这是有限实测，不是长期稳定性保证。**HyperOS 4 尚未实测，本项目不保证在 HyperOS 4、其他小米机型、其他 Android 系统、其他 AirPods / Beats 型号或固件上有效。** 即使上游 Hyper RC4 对 HyperOS 4 有适配说明，也不能据此认定本移植已通过 HyperOS 4 验证。

### 已知问题 / Known issues

- **多设备自动切换不对称：** 在开启模拟 Apple 设备、Smart Routing 自动切换及相关自动连接选项的测试中，小米开始播放音乐时可以自动接管 AirPods；但即使小米暂停播放，iPhone 开始播放也未能自动接管耳机。iPhone 手动连接可以成功。暂未确定原因是 LibrePods 的路由逻辑、耳机连接策略还是 iOS 设备识别机制。
- **辅助听力控制通道：请保持关闭。** 在此测试组合中，启用该通道（Vendor ATT / L2CAP PSM 31）可能影响连接稳定性，导致反复断连。不要为了开启智能切换而同时打开它。关闭该通道可能影响依赖它的部分高级功能。
- 其他功能尚未逐项或长期验证。可能存在更多连接、功能兼容性、界面及系统集成问题；无法保证修复所有 Bug，也不承诺更新频率。自动测试通过不代表所有真机功能已经正常。

以上仅记录维护者的实际使用体验，不是对所有设备的兼容性承诺。

首次预发布及后续经维护者明确批准的构建记录见 [Actions](https://github.com/KokoroElysia/HyperEar-Bridge/actions)。旧版移植记录见 [PORT-README.zh-CN.md](./PORT-README.zh-CN.md)（其中关于初始构建状态的描述属于历史记录）。

## 安装与测试

请在 [Releases](https://github.com/KokoroElysia/HyperEar-Bridge/releases) 查看经过 CI 构建及单元测试的实验性 FOSS Debug APK（如果尚无发布，请等待 CI 结束）。新版资源及界面尚未完成真机复测，不保证安装或使用稳定；旧私人测试 APK 不公开分发。预发布 APK 使用 CI 生成的调试签名，不保证未来覆盖安装兼容。

1. 备份旧版设置。由于签名可能不同，不能保证与原版或 Hyper RC4 覆盖安装兼容。
2. 安装 FOSS APK。系统需要的权限与 root / LSPosed 环境因设备而异。
3. 在兼容现代 Xposed API 101 的 LSPosed 环境启用应用内置模块，并按实际存在的系统组件选择必要作用域，例如系统蓝牙与小米蓝牙扩展；使用小米系统集成时再启用相应组件。无需另外安装 Fix16。
4. 更改作用域后，确保相关系统进程重新加载模块；必要时重启手机。
5. 建议先关闭旧的独立防抢连模块，使用以下初始配置，再逐项测试：

| 设置 | 建议初始值 |
| --- | --- |
| 模拟 Apple 设备 | 开 |
| 辅助听力控制通道 | 关 |
| 允许 Smart Routing 自动切换 | 开（本机短时间测试暂未发现断连） |
| 自动连接到此设备 | 开（本机短时间测试暂未发现断连） |

上述两个自动切换开关开启后的有限实测暂未发现反复断连，并不代表双向切换完整可用。可按需开启「开始播放媒体」。**请保持「辅助听力控制通道」关闭，即使开启 Smart Routing 和自动连接也不要打开它。** 若遇到断连，可尝试同时关闭 Smart Routing 和自动连接进行排查。

如遇异常，请提供设备型号、HyperOS / Android 版本、耳机型号和固件、LSPosed 版本及复现步骤。提交日志前请删除蓝牙地址、配对密钥、序列号及其他个人信息。

## 从源码构建

- JDK 21
- Android SDK Platform 37.0（`platforms;android-37.0`）
- Android NDK 30.0.14904198
- CMake 3.22.1
- Gradle Wrapper（随源码提供）

```bash
cd android
bash gradlew assembleFossDebug
bash gradlew testFossDebugUnitTest
```

APK 输出：`android/app/build/outputs/apk/foss/debug/app-foss-debug.apk`。

正式版本应使用本项目独立管理的签名密钥。不得上传私钥、签名密码，也不应规避 Android 签名校验。

## 来源与致谢 / Attribution

本项目基于以下开源项目的成果。请优先访问上游仓库、为原项目贡献反馈和支持：

- [LibrePods](https://github.com/librepods-org/librepods) — [kavishdevar](https://github.com/kavishdevar)、LibrePods 组织及所有贡献者，负责原始客户端与协议实现。
- [LibrePods Hyper](https://github.com/Wtrwx/librepods-hyper) — [Wtrwx](https://github.com/Wtrwx) 及相关贡献者，提供小米 HyperOS 与多设备适配；本移植依据 [Hyper RC4 标签](https://github.com/Wtrwx/librepods-hyper/tree/hyper-v1.0.0-rc4)。
- [Yu-Yuqing 的社区版](https://github.com/Yu-Yuqing/librepods) 与 Tao Zhang（[beidaoc](https://github.com/beidaoc)）的智能切换、心率与 MiLink 工作；这些贡献通过 Hyper 项目继承。
- [tyalie](https://github.com/tyalie)、[pabloaul](https://github.com/pabloaul)、[rithvikvibhu](https://github.com/rithvikvibhu)、[devnoname120](https://github.com/devnoname120)、[timgromeyer](https://github.com/timgromeyer) 等协议研究与实现贡献者。
- [Kyant0 / AndroidLiquidGlass](https://github.com/Kyant0/AndroidLiquidGlass)（Apache License 2.0）、[MIUIx](https://github.com/compose-miuix-ui/miuix) 及所有其他第三方依赖作者。

更多原始署名及许可证说明见 [原版 README](https://github.com/librepods-org/librepods/blob/v1.0.4/README.md) 和 [Hyper RC4 README](https://github.com/Wtrwx/librepods-hyper/blob/hyper-v1.0.0-rc4/README.md)。

本移植的集成、构建调整及后续测试由本仓库维护者负责，不代表上述作者认可本移植或承担本移植的问题。

## License / 许可证

Copyright (C) 2025 LibrePods contributors.

上游与 Hyper 的修改版权归相应贡献者所有。原有源码中的版权、免责声明和许可声明应予保留。本移植对 GPL 覆盖的代码继续采用 **GPL-3.0-or-later**（[完整许可文本](./LICENSE)），不对第三方拥有独立许可的资源主张版权或附加授权。

分发 APK 时，应同时提供对应的完整可修改源代码、必要构建脚本、许可及版权声明；发布版本应关联具体源代码标签或提交。第三方资源及依赖仍受其自身许可证约束。

本软件按现状提供，不附带任何明示或默示的保证。

## Trademark / 商标与独立声明

LibrePods 名称、Logo 及品牌权利属于其相应权利人。本 README 使用项目名称仅为识别源码来源和兼容对象，不表示授权、官方关联或认可。本项目不隶属于 LibrePods、LibrePods Hyper、Apple 或 Xiaomi，亦未获其背书。AirPods、AirPods Pro、AirPods Max 等为 Apple Inc. 的商标。

上游关于商标及 SF Pro 的原始说明见 [Trademark Notice](https://github.com/librepods-org/librepods/blob/v1.0.4/README.md#trademark-notice)。

## 预发布候选的资源与发布检查

本候选替换了 SF Pro、SF Symbols、产品图、应用图标、连接动画及反馈音效，删除了旧截图和未使用字体，保留 GPL 原始声明。独立显示名称为 HyperEar Bridge。为了减少 LSPosed 兼容性风险，暂保留原 applicationId；与原版不能并存、签名可能不兼容。长期维护仍需：

- 完成长时间真机测试并记录已验证功能。
- 验证替换资源后的界面显示与 LSPosed 功能；审查保留的矢量资源、第三方依赖与许可。
- 公开仓库从干净的新历史开始，不公开原私人仓库、旧构建产物或旧提交。
- 保留上游和 Hyper 的版权、许可与贡献者信息，确保公开源码与发布 APK 一致。
- 检查应用内支持链接、更新渠道，以及公开版本的包名、签名和版本标识。

## English summary

A rough, experimental, unofficial, AI-assisted community integration of LibrePods v1.0.4 and Wtrwx's LibrePods Hyper RC4, focusing on HyperOS compatibility and stable AirPods control connections. Original upstream and Hyper contributors retain credit for their work. GPL-covered modifications are licensed under GPL-3.0-or-later. Device testing is limited to Xiaomi 17 Pro Max running HyperOS 3 (Android 16) and AirPods Pro 3 firmware 9B47. HyperOS 4 and other combinations are unverified. Known issue: Xiaomi may automatically take over playback from an iPhone, but switching back to the iPhone automatically may fail even after pausing playback on Xiaomi; manual connection works in the reported test. Short-term testing with Apple device spoofing, Smart Routing automatic switching and automatic connection to this device enabled showed no recurring disconnects so far; long-term stability remains unverified. Keep the **Auxiliary Hearing Control Channel** (Vendor ATT, PSM 31) disabled because it may cause unstable connections. Many bugs may remain; this is not a production-ready release. The rebranded preview candidate has not yet been retested on physical devices. Release APKs must match the corresponding source tag; The one-time initial public CI release publishes a debug-signed experimental APK only after successful build and unit tests; subsequent releases require explicit maintainer approval. Hardware retesting and a continued asset/license review remain necessary. This project is not affiliated with or endorsed by LibrePods, LibrePods Hyper, Apple or Xiaomi.

