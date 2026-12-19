# LibrePods 1.0.4 + Hyper RC4 小米适配移植（port.1）

**非官方源码测试版，尚未完成 Android 编译或真机验证，不能直接安装这个 ZIP。**

## 来源和保留

- 基础树：用户提供的原版 librepods-1.0.4.zip。保留原版所有源目录、原版 FOSS/Play flavor、版本管理、较新的耳机型号（包括 AirPods 5 和无线充电盒版本）、对应资源和日语/韩语等翻译、听力模式 Widget、Root 模块打包、账单接口以及 Linux 部分。
- 移植来源：用户提供的 Wtrwx/librepods-hyper hyper-v1.0.0-rc4 源码。原有 GPLv3 LICENSE、源码版权头和两项目的贡献者归属保留；不代表原作者或 Wtrwx 官方发行。
- 源码合并保留了 RC4 的 小米 Bluetooth Extension DexKit Hook、AACP socket Binder 过滤、仅针对 AirPods 的 4097 防抢占、MiLink 状态同步、电量灵动岛、状态提供器、MIUIx 界面、Smart Routing/TiPi 协议和状态机、PSM 31 独立开关、心率协议、日志与测试、Native SDP 适配以及可选辅助通道。
- 原版新增型号及图标不以 RC4 的统一 Pro 2 图标覆盖；主图标取实际型号的 buds 图资源，失败时仍执行其余上游 metadata 写入。
- 保留原版对话感知首选项名称，启动时迁移 RC4 的旧命名（仅在新键不存在时）。保留原版付费 flavor 访问规则，不修改账单实现。
- 耳机自动连接的新安装默认关闭（已保存值不覆写），Smart Routing 自动接管及辅助听力控制通道默认关闭；用户仍可独立恢复。Apple 模拟开关保留原本行为，不强制开启。
- 原版上游自动发布工作流归档到 docs/upstream-ci，新增仅手动触发的构建工作流，不会自动发布 Release；原版 Gradle 打包任务仍在。
- 端口版本标记为 1.0.4-hyper-port.1，包名不变，以维持模块的内部访问约定。与原版及 Hyper RC4 的签名是否一致取决于自己的签名密钥；本项目不含他人签名密钥。

## 构建（Windows / Linux）

使用 Android Studio 或装好 JDK 21、Android SDK Platform 37、NDK 30.0.14904198、CMake 3.22.1；网络需要能访问 Gradle、Google Maven、Maven Central 和依赖仓库。Android Studio 打开本项目 android 目录，或在终端运行：

Windows PowerShell：
```powershell
cd android
.\gradlew.bat assembleFossDebug
.\gradlew.bat testFossDebugUnitTest
```

Linux/macOS：
```sh
cd android
bash gradlew assembleFossDebug
bash gradlew testFossDebugUnitTest
```

APK 预期输出： android/app/build/outputs/apk/foss/debug/app-foss-debug.apk

如果使用自己的 GitHub 私有仓库，可将本目录提交（不要上传 HCI 日志、个人数据或签名文件），在 Actions 里运行 Build Hyper port (test APK)，下载同名 Artifact，解压获得 APK。该流程不需要 Release 私钥，编译或单元测试失败时以 Actions 日志为准。工作流尚未实际运行验证。

## LSPosed 使用方式（在成功构建后）

这不是单独的 Fix16，也不是 Magisk 开机脚本。源码保留同一 APK 内的 GUI 与现代 Xposed Java/Native 入口（API 101），安装后应由兼容的 LSPosed 识别为模块。无需另行安装 Fix16。保持 Fix16 和旧 LibrePods 模块关闭；由于包名相同，签名不同不能覆盖安装，先备份现有设置并保留 RC4 安装包，再自行决定是否替换。不要试图绕过系统签名校验。

建议启用实际存在且需要的作用域：系统蓝牙（com.android.bluetooth 或 com.google.android.bluetooth，按实际系统包）、小米蓝牙扩展（com.xiaomi.bluetooth）、小米互联服务（com.milink.service，使用 MIUI 面板集成时）、设置（com.android.settings 或 com.google.android.settings）。本机没有的包不必勾选。重启后验证 LSPosed 的模块加载日志。

第一次连接按此前 Hyper RC4 稳定配置开始：
- 模拟 Apple 设备：开（更改后重启蓝牙，必要时重启手机）
- 辅助听力控制通道：关
- Smart Routing 自动切换：关
- 耳机自动连接：关
- 旧独立 Fix16：关

进行 30 分钟音乐、电量读取、三种降噪模式、入盒重连、锁屏以及 iPhone 蓝牙逐项恢复测试。不要在首次测试中同时改动多个开关。高级助听/通透调节需要时再单独打开辅助通道测试。

## 验证状态

- 本地静态脚本：python tools/check_port.py
- 已核对 Java/Native 入口、六个推荐作用域、两个 flavor、原版型号列表、默认开关、Android XML 和 Kotlin 资源引用。
- 已移植 RC4 自带 17 个测试文件（包括 Native 单独回归测试），未执行 JVM 或 NDK 测试。
- Gradle wrapper 试图下载 9.4.1 时报告 Network is unreachable；环境也没有已安装的 Android SDK/NDK，因此没有生成 APK、没有确认 Kotlin/NDK 编译成功、没有验证签名和真机行为。
- 此合并不是经过验证的正式版本；原版功能和 RC4 特性的实际运行保留情况须以编译和真机测试为准。没有承诺解决所有可能的断连。
