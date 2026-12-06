<table>
  <tr>
    <td width="58%" align="center">
      <a href="assets/screenshots/gui-recording.jpg"><img src="assets/screenshots/gui-recording.jpg" alt="GUI · 功能区操作与录制预览" width="100%"></a>
      <br><strong>GUI · 功能区操作与录制预览</strong>
    </td>
    <td width="42%" align="center">
      <a href="assets/screenshots/cli-recording.jpg"><img src="assets/screenshots/cli-recording.jpg" alt="CLI · 在终端查看录制状态" width="100%"></a>
      <br><strong>CLI · 在终端查看录制状态</strong>
    </td>
  </tr>
</table>

<p align="center"><sub>点击图片可查看原图。</sub></p>

# CHZZK Rekoda（Chzzk-Rekoda）

**语言：** [한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

[更新记录](CHANGELOG.zh-CN.md)

这是一个使用 Streamlink 和 FFmpeg 制作的 CHZZK 自动录制程序，支持 Windows、macOS 和 Linux。

它也是一个即使不熟悉电脑的人也能轻松使用的 **CHZZK 自动录制程序**。  
直播开始时会自动开始录制，直播结束后会自动保存。

欢迎通过 [Pull Request](https://github.com/munsy0227/Chzzk-Rekoda/pulls) 参与各种贡献，包括新增功能、修复错误、改进性能和完善文档。

[[教程] 在 Android 手机上安装程序](https://github.com/munsy0227/Chzzk-Rekoda/discussions/17)

[[TUTORIAL] How to Install Chzzk-Rekoda in Android Systems](https://github.com/munsy0227/Chzzk-Rekoda/discussions/18)

**[GUI 入门](#gui) · [安装指南](#installation) · [使用 CLI](#cli) · [常见问题](#faq)**

---

<a id="gui"></a>

## 1. 从 GUI 开始

GUI 与现有 CLI 共用 `config.json`。

1. 按照[下方安装指南](#installation)安装，在最后的选择界面选择 **1. GUI**。安装完成后会打开应用。
2. 首次启动 GUI 会显示语言、频道搜索和保存文件夹向导，点击完成才保存设置，也可以稍后添加频道。从 **帮助 → 初始设置** 可重新打开。
3. 选择 **主页 → 开始自动录制**。程序会等待已启用频道开播，然后开始录制。以后可通过 **添加频道** 添加更多频道。

### 下次如何打开 GUI

| 系统 | 启动方式 |
| --- | --- |
| Windows | 双击 `chzzk_gui.vbs` · 不显示 CMD 窗口（`chzzk_gui.bat` 使用同一启动器） |
| Linux | 双击 `Chzzk-Rekoda.desktop` · 如有提示，请允许执行 |
| macOS | 在安装文件夹的终端中运行 `./chzzk_gui` |

macOS/Linux 也可使用 `./chzzk_gui`。如需为现有 CLI 安装添加 GUI，或直接通过 uv 启动，请运行以下命令。只有 GUI 需要 Qt。

```bash
uv run --extra gui chzzk_gui.py
```

### 在功能区中调整设置

| 操作 | 菜单 |
| --- | --- |
| 文件格式与分割间隔 | **录制设置 → 基本录制** |
| 分辨率与 FPS | **录制设置 → 画质** |
| H.264 · HEVC · AV1 编码 | **录制设置 → H.264 / HEVC / AV1** |
| 频道独立文件夹、分割与画质 | **右键频道 → 编辑频道** |
| 导入登录 Cookie | **录制设置 → NAVER 登录** |
| 语言、日志与后台行为 | **录制设置 → 应用 · 后台** |
| 完成文件处理后退出 | **录制设置 → 完全退出程序** |

点击 **保存设置** 应用更改。将指针停留在选项上，或使用帮助按钮/F1 查看说明。

### 需要 NAVER 登录的直播

GUI 需要桌面环境和 FFmpeg。**打开登录窗口**直接启动 CLI 的浏览器登录流程。在浏览器登录后，在独立 CLI 窗口按 Enter，将 Cookie 传回 GUI，再点击 **保存设置** 应用。GUI 本身不显示 CMD 窗口，仅登录时打开独立 CLI 窗口。

在 KDE Wayland 上使用 Fcitx 5 时，请选择**系统设置 → 虚拟键盘 → Fcitx 5**。即使设置了 `QT_IM_MODULE=fcitx`，GUI 也会优先使用 KDE 的 Wayland 输入方式。更改后请重启 GUI。

<details>
<summary>展开查看画质、编码、预览和托盘等详细功能</summary>

- 通过功能区按频道名称或 ID 搜索、添加、编辑、取消注册，并调整全部录制设置。悬停设置或使用 F1/帮助按钮查看说明。
- 频道图标优先使用 CHZZK 头像，查询失败时显示名称首字。
- **每 5 秒更新所选频道当前录制文件中的一帧画面**，不播放声音。数据不足或无法读取时显示提示并重试。关闭预览不会停止录制。
- 默认关闭窗口后继续在系统托盘录制，可通过图标恢复窗口或**退出**。应用设置中可关闭此行为；无托盘时关闭窗口会退出。防止 CLI/GUI 重复录制及设置覆盖冲突。
- 保存的录制选项应用于新的录制任务。DNS 和文件日志更改需停止并重新启动录制器。

- 频道名称和状态之间显示原始直播标题。右键频道可设置、取消注册、打开保存文件夹或启停自动录制。
- 分割间隔和画质可使用全局默认值或按频道设置。关闭某频道的分割后，该频道保存为单个文件。
- 默认使用原有韩国 CDN 从当前直播开始录制。即使 API 未提供 Akamai，也会保留已知韩国 CDN 地址的路径和签名，替换为 Akamai 主机并测试连接。开始录制时并行检查备用列表、相同画质、时间、初始化和视频数据；恢复仅使用通过验证的数据。没有韩国地址时，使用已提供或已验证的 Akamai 路径继续录制。
- 优先接收 LL-HLS 部分片段，按原始完整片段组合并验证后仅保存一次。部分片段缺失、损坏或格式不受支持时，改用完整片段。服务器等待新部分片段的正常行为不会被视为故障。
- 恢复顺序为韩国当前路径、韩国历史列表中的同一区间、Akamai。主请求延迟两秒或失败时检查韩国备用路径；历史路径的首次检查超过两秒时，也尝试 Akamai。历史恢复仅搜索实际可用的最近最多一小时，不会从过去重新开始录制。同一次输出中断的重试和文件切换共用 90 秒恢复期限，下载量可能暂时增加。即使不知道下一片段，也保留最后正常输出的位置，并在切换文件后重新检查。期限结束后，从通过验证的最早后续视频继续；仅在实际输出后续视频后提示缺失范围。如果没有后续视频，则保留恢复位置并等待。
- 使用 `uv run chzzk_record.py --continuity-report continuity.jsonl` 可另外保存不含 URL 和 Cookie 的连续性记录。GitHub Actions 海外录制测试在录制结束后检查空白、未确认中断和重复；发现问题时判为失败，并保留事件报告和汇总 JSON。每五分钟分段及旧测试视频清理不会删除报告。韩国境内长时间录制使用单独日志验证。
- 在 GitHub Actions 中打开 **Long recording test** 或 **Codec smoke test → Run workflow**，在 `channel_uuid` 中输入要录制的频道 UUID。留空时使用原测试频道 `64a90ba95d1f9feb0a798a20bbf0f40c`。`test_os` 可选择 `linux`（默认）、`windows`、`macos` 或 `all`，使用 GitHub 为各操作系统提供的最新稳定运行器镜像。`all` 会并行测试三个操作系统，某个系统失败时其余测试继续进行。长时间录制为 270–330 分钟（默认 300），每种编码为 5–20 分钟（默认 10）。日志、连续性记录、汇总 JSON 及实际操作系统和 Python/FFmpeg 版本按操作系统分别保存为制品，保留七天。
- **录制设置 → 基本录制 → 从最近一小时开始录制**默认关闭。开启后从实际可用的最近最多一小时开始；频道编辑可选择继承、开启或关闭。下次开始录制时生效，自动重连不会重复历史内容。时光机按钮与 CDN 保留范围可能不同：可能只有十分钟或完全没有历史片段。历史内容不可用时会提示并从当前直播开始。
- CLI 中可在**录制与画质 → 选项 6**修改全局设置，在**频道管理 → 选项 4**修改频道设置。
- 直接接收实际提供的 `144p`、`360p`、`480p`、`720p60`、`1080p60`。其他分辨率需要编码，仅改变 FPS 时使用相同分辨率的流。转换使用所选编码，未选时使用 H.264（WebM 为 VP9）。不提供的画质从最接近的更高画质或最佳画质转换。
- H.264 支持 libx264/NVENC/QSV/AMF/VAAPI/VideoToolbox，与 HEVC、AV1 只能启用一个。硬件失败时尝试 libx264。H.264+WebM 保存为 MKV。
- 仅当文件名过长而缩短并添加哈希时，在视频或各分段旁生成保留原始标题的 UTF-8 `.txt`。短标题不生成 TXT。
- GUI 使用 `font/02_NotoSansCJK-TTF-VF/Variable/OTC/NotoSansCJK-VF.ttf.ttc`，按语言选择 KR/JP/SC/TC 字体。Windows 使用 DirectWrite 和各显示器的 DPI，字体目录附带 `LICENSE`。
- **录制设置 → 完全退出程序**会等待录制文件处理完成后退出程序及托盘。分割录制容量为当前录制生成的所有分段文件实际大小之和。
- GUI 录制停止时，日志会区分停止命令、程序退出和通信连接故障等原因。启用文件日志后，也可在配置文件旁的 `log.log` 中查看。
- 恢复和缺失提示中的片段时间使用与日志前缀相同的系统时区。韩国标准时间显示 `+09:00` 偏移。
- 窗口、任务栏和托盘使用同一程序图标。Windows 运行 `chzzk_gui.vbs` 后，会在安装文件夹中生成带图标的 **`Chzzk Rekoda.lnk`** 快捷方式。Linux 启动 GUI 时，会在用户应用菜单中注册图标和启动项。

</details>

---

<a id="installation"></a>

## 2. 安装

**[下载程序 ZIP](https://github.com/munsy0227/Chzzk-Rekoda/archive/refs/heads/main.zip)** · **[GitHub 仓库](https://github.com/munsy0227/Chzzk-Rekoda)**

请阅读并按照与你正在使用的操作系统（Windows、Mac、Linux）对应的说明操作。
安装过程中出现语言选择界面时，请先选择想使用的语言。

### Windows 用户

**第 1 步：下载程序**

1. 点击上方的 **下载程序 ZIP**，或在 GitHub 仓库中点击绿色 **[Code]** 按钮。
2. 如果使用 Code 菜单，请点击 **[Download ZIP]**。如果已使用上方的直接下载链接，请跳过此步。
3. 解压下载的文件。（建议解压到“桌面”等容易找到的位置。）

（如果你可以使用 Git，请使用 Git。）

**第 2 步：运行安装程序**

1. 进入解压后的文件夹。
2. 找到 `install.bat` 文件并双击运行。
3. 黑色窗口会打开，并自动安装所需文件。可能需要一些时间，请等待。
4. 安装最后选择 **GUI / CLI**。GUI 完成安装后打开应用，CLI 启动终端设置菜单。

---

### macOS / Linux 用户

**第 1 步：打开终端**

- **Mac：** 按 `Command` + `Space`，搜索“终端”并运行。
- **Linux：** 运行你使用的终端应用。

**第 2 步：输入命令**
将下面的命令逐行复制到终端中，然后按 Enter。

1. **下载程序**
   ```bash
   git clone https://github.com/munsy0227/Chzzk-Rekoda.git
   cd Chzzk-Rekoda
   ```

2. **安装 FFmpeg（录制必需）**
   - **Mac 用户（需要 Homebrew）：**
     ```bash
     brew install ffmpeg
     ```
   - **Ubuntu/Debian 用户：**
     ```bash
     sudo apt install ffmpeg -y
     ```
   - **Arch Linux 用户：**
     ```bash
     sudo pacman -S ffmpeg uv
     ```

3. **运行安装脚本**
   ```bash
   ./install
   ```

选择 **1. GUI** 进入首次设置向导；选择 **2. CLI** 打开终端设置菜单。

---

<a id="cli"></a>

## 3. 使用 CLI

如果更喜欢终端，请在安装时选择 **2. CLI**。GUI 与 CLI 共用 `config.json`，无需重新添加频道。

### 添加频道与设置

必须先注册想要录制的主播，录制才会工作。  
如果安装后设置界面关闭了，请运行 `settings.bat`（Windows）或 `./settings`（Mac/Linux）。

1. 出现菜单后，按键盘数字进行选择。
   - **输入 `1` 后按 Enter**：Channel Settings（频道设置）
   - **输入 `1` 后按 Enter**：Add Channel（添加频道）

2. 选择 **添加频道的方式**。
   - **按频道名称搜索**：输入搜索词，然后从同时显示名称和 ID 的结果中选择要添加的频道。
   - **通过频道 ID 直接添加**：输入 CHZZK 频道 URL 末尾的 ID，程序会自动查询官方频道名称。

3. 确认查询到的 **频道名称和 ID**。
   - 已注册的 ID 会在搜索结果中标记，不能重复添加。
   - 如果已注册的其他 ID 使用相同名称，程序会显示现有 ID，便于区分同名频道。

4. 输入 **保存路径**。
   - 如果什么都不输入直接按 Enter，项目内会创建以官方频道名称命名的文件夹，并将录像保存到其中。
   - 如有需要，也可以输入其他文件夹名称或路径。

5. 如果显示的频道名称、ID 和保存路径正确，请输入 `Y`。

> **提示：** 要录制需要成人认证或会员认证的直播，请在设置菜单的 **4. NAVER 登录** 中选择通过新的 Chrome、Microsoft Edge 或 Firefox 窗口直接登录 NAVER 并导入 Cookie（NID_AUT、NID_SES），或手动输入 Cookie 值。首次使用浏览器登录方式时，准备兼容的驱动程序可能需要网络连接。
> **2. 录制与画质**设置格式、分割、分辨率与 FPS；**3. 编码**选择 H.264/HEVC/AV1；**5. 网络**设置 DoH；**6. 语言与日志**设置语言与文件日志。频道独立设置位于 **1. 频道管理 → 4. 频道分割与画质**。`0` 表示返回或退出。

### 开始录制

现在只要让程序保持运行即可。

#### Windows

双击文件夹中的 `chzzk_record.bat` 文件。

#### Mac / Linux

在终端中输入以下命令。
```bash
./chzzk_record
```

如果黑色窗口打开并显示文字，说明正在正常工作。  
**关闭此窗口会停止录制，请保持打开！**（可以最小化。）

---

## 🦀 可选 Rust 加速组件

首次安装时可以选择安装 Rust 辅助程序。在 x86_64/aarch64 架构的 Windows 和 macOS 上，安装程序会验证 Rustup 安装程序的 SHA-256，安装工具链和构建依赖，并构建原生二进制文件。Ubuntu/Debian 使用 `apt-get install rustc cargo`，Fedora 使用 `dnf install rust cargo`，Arch Linux 使用 `pacman -S rust`（包含 Cargo）；已安装的 Rust 会重复使用。过程可能需要管理员权限、UAC 或确认安装 macOS 命令行工具。安装菜单中 `1` 选择 Rust，`2` 选择 Python；默认值为 `2`。选择会保存在 `native/.disabled` 中；拒绝或安装失败时会继续使用 Python。如果 Linux 发行版的 Rust 版本过旧或构建失败，请使用发行版工具更新，或参阅 [native 手动安装说明](native/README.md)；安装程序不会在 Linux 上自动改用 Rustup。要更改选择或重试，请运行 `uv run python scripts/install_rust.py --language zh-CN`。成功后，二进制文件会安装到 `native/bin`。

其他操作系统或架构不会自动运行 Rust。请参阅 [native 手动安装说明](native/README.md)。手动构建后，请先将新二进制文件覆盖复制到 `native/bin`，再移除 `native/.disabled`；否则可能会优先选择旧的已发布二进制文件。只要 `native/.disabled` 不存在，程序仍会自动发现已有的手动构建辅助程序。

Rust 辅助程序为可选功能；缺少它时，程序仍可仅使用 Python 运行。安装 stable Rust 和 Cargo 后，在仓库根目录构建并检查：

```bash
cargo build --release --locked --manifest-path native/Cargo.toml
uv run python scripts/install_rust.py --build-media
cargo test --locked --manifest-path native/Cargo.toml
```

选择 Rust 后，安装程序使用 `maturin` 构建兼容 Python 3.12 的扩展并安装到 `native/bin`。扩展检查 TS 数据包的同步字节和 fMP4 初始化分片及媒体分片的顶层盒边界。扩展缺失或不兼容时由 Python 检查。损坏的分片交给原有的恢复流程。CDN 选择、缺失分片恢复、文件分割及停止录制仍由录制程序负责。

程序会查找 `native/target/release/chzzk-native`（Windows 上为 `chzzk-native.exe`）或 `native/bin` 中的可执行文件。辅助程序启动并查询直播状态时，日志会显示 `正在使用 Rust 查询直播状态。`；若启动时没有辅助程序，则不会显示此日志，程序直接使用 Python。辅助程序启动后变得不可用时，日志会显示 `Rust 状态查询不可用，正在切换至 Python。` 并切换到 Python。启用 DoH 后，直播状态查询也会走现有 Python 路径。Rust 可执行文件处理直播信息 HTTP 查询，以及大小至少为 256 KiB 的连续性报告中受支持的摘要。轮询、认证、录制、Streamlink/FFmpeg 和 DoH 实现仍由 Python 负责。报告摘要遇到辅助程序缺失、超时、错误或不支持的数据时会回退至 Python。3xx 重定向会停用 Rust 辅助程序并交由 Python 现有请求路径处理；普通 HTTP 4xx/5xx 或网络错误不会在同一次轮询中通过 Python 重试。手动 Actions 长时间检查见 [native 使用说明](native/README.md)。

<a id="faq"></a>

## 常见问题（FAQ）

**Q. 录制的文件在哪里？**
A. 如果没有另外指定保存路径，录像会保存在项目内以官方频道名称命名的文件夹中。 在 GUI 中选择频道并点击 **打开保存文件夹**，即可打开录像位置。

**Q. 如何关闭程序？**
A. GUI 中选择 **录制设置 → 完全退出程序**，等待录制文件处理完成后退出。默认关闭窗口会隐藏到托盘。CLI 中请在运行中的终端按 `Ctrl` + `C`。

**Q. 出现错误！**
A. 请到 [Issues](https://github.com/munsy0227/Chzzk-Rekoda/issues) 描述症状，我们可以帮助你。

---

## 免责声明及注意事项

- 本程序是根据 **MIT 许可证** 发布的开源软件。
- 软件按 **“原样（AS IS）”** 提供，因使用程序而产生的一切结果的法律责任完全由 **用户本人** 承担。
- **录制的视频不得在私人用途及主播指定范围之外未经许可使用，视频使用的一切责任由录制该视频的用户承担。**
- **上传完整视频的行为（无论公开或非公开）均违反版权法**，版权持有人可能提起诉讼。
- 为防止 Deepfake，**作为 AI 训练资料使用的行为也可能被禁止。**

### 版权相关示例（라디유）
- 版权已根据 라디유 的意愿委托给 Sandbox Network。
- 作为 AI 训练资料使用的行为同样属于版权侵权。
- 除官方粉丝社区外，剪辑不能上传到其他地方。（不限于公开或非公开）
- 即使遵守了指南，也可能根据 라디유 或 Sandbox Network 的判断被删除。

### 非官方项目说明
本项目及贡献者与 **NAVER**、**CHZZK** 或其关联公司及子公司不存在任何合作、授权、批准或官方连接关系。本项目是为了提供便利而开发的独立、非营利、非官方程序。

### 商标说明
包括 “CHZZK”、“NAVER” 在内的相关名称、标志、徽章和图像均为相应所有者的注册商标。这些商标仅用于识别和引用目的，不暗示与商标权人的任何关联。本项目明确声明无意侵犯相关商标权或对商标权人造成损害。

### 版权和条款遵守
本项目不主张对流媒体视频、音频或其他第三方内容拥有所有权，也不授予这些内容的任何许可。用户有责任自行确认并遵守相关版权法、平台政策（如 CHZZK 使用条款等）和当地法律。通过本项目进行保存、复制、分发、传输或商业使用的责任完全由用户承担。
