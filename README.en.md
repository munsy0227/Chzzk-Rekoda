<table>
  <tr>
    <td width="58%" align="center">
      <a href="assets/screenshots/gui-recording.jpg"><img src="assets/screenshots/gui-recording.jpg" alt="GUI · Ribbon controls and recording preview" width="100%"></a>
      <br><strong>GUI · Ribbon controls and recording preview</strong>
    </td>
    <td width="42%" align="center">
      <a href="assets/screenshots/cli-recording.jpg"><img src="assets/screenshots/cli-recording.jpg" alt="CLI · Recording progress in your terminal" width="100%"></a>
      <br><strong>CLI · Recording progress in your terminal</strong>
    </td>
  </tr>
</table>

<p align="center"><sub>Click an image to view it at full size.</sub></p>

# Chzzk-Rekoda

**Languages:** [한국어](README.md) · [English](README.en.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [Update history](CHANGELOG.en.md)

**[Start with GUI](#gui) · [Recording features](#features) · [Installation](#installation) · [Use the CLI](#cli) · [Rust](#rust) · [FAQ](#faq) · [Notices](#notices)**

Chzzk-Rekoda is an automatic CHZZK recording program for Windows, macOS, and Linux, built with Streamlink and FFmpeg.

It is also a **CHZZK automatic recording program** designed to be easy to use even for people who are not familiar with computers.  
When a broadcast starts, it automatically begins recording, and when the broadcast ends, it saves the recording by itself.

We welcome [Pull Requests](https://github.com/munsy0227/Chzzk-Rekoda/pulls) for all kinds of contributions, including new features, bug fixes, performance improvements, and documentation updates.

**Android installation tutorials**

- [[Tutorial] Install the program on an Android phone](https://github.com/munsy0227/Chzzk-Rekoda/discussions/17)
- [[TUTORIAL] How to Install Chzzk-Rekoda in Android Systems](https://github.com/munsy0227/Chzzk-Rekoda/discussions/18)

---

<a id="gui"></a>

## 1. Start with the GUI

The GUI requires a desktop environment and FFmpeg. The GUI shares the existing CLI's `config.json`.

### First-time setup

1. Follow the [installation guide below](#installation), then select **1. GUI** when asked. The app opens after installation.
2. The first GUI launch shows a wizard for language, channel search and storage folders. Select **Finish** to save your settings. You can add channels later. Reopen it from **Help → Getting started**.
3. Select **Home → Start recording**. The app waits for enabled channels to go live and starts recording. Use **Add channel** to register more channels later.

### Open the GUI next time

| Platform | How to launch |
| --- | --- |
| Windows | Double-click `chzzk_gui.vbs` · No CMD window (`chzzk_gui.bat` uses the same launcher) |
| Linux | Double-click `Chzzk-Rekoda.desktop` · Allow execution if prompted |
| macOS | Run `./chzzk_gui` in a terminal inside the installation folder |

You can also use `./chzzk_gui` on macOS/Linux. To add the GUI to an existing CLI installation or launch directly with uv, run the following command. Qt is only needed for the GUI.

```bash
uv run --extra gui chzzk_gui.py
```

### Find settings in the ribbon

| Task | Menu |
| --- | --- |
| File format and split interval | **Recording settings → Basic recording** |
| Resolution and FPS | **Recording settings → Quality** |
| H.264 · HEVC · AV1 encoding | **Recording settings → H.264 / HEVC / AV1** |
| Per-channel folder, splitting and quality | **Right-click a channel → Edit channel** |
| Import login cookies | **Recording settings → NAVER login** |
| Language, logs and background behavior | **Recording settings → App · background** |
| Finish recording files and quit | **Recording settings → Quit application** |

Select **Save settings** to apply your changes. Hover over an option or use its help button/F1 to see an explanation.

### Broadcasts that require NAVER login

1. **Open login window** starts the CLI browser-login procedure directly.
2. Log in using the browser, then press Enter in the separate CLI window to return cookies to the GUI.
3. Use **Save settings** to apply them.

The GUI normally hides its command window. A separate console opens only for login.

<a id="features"></a>

### Recording features in detail

<details>
<summary><strong>Channels and recording previews</strong></summary>

- Use the ribbon to search by channel name or ID, add/edit/unregister channels, and change every recording setting. Hover over a setting or use F1/the help button for explanations.
- The original broadcast title appears between channel name and status. Right-click a channel for settings, removal, storage folder and automatic recording activation.
- CHZZK profile images appear as channel icons when available. Failed image lookups fall back to the first character of the name.
- A **frame from the selected channel's current recording file updates every 5 seconds**. No audio is played. Insufficient data or unreadable frames show a message and retry. Disabling the preview does not stop recording.
- Saved recording options apply to new recording tasks. Restart the recorder to apply DNS and file logging changes.

</details>

<details>
<summary><strong>Quality, codecs, split files and original titles</strong></summary>

- Available `144p`, `360p`, `480p`, `720p60` and `1080p60` streams are downloaded directly. Other resolutions require encoding; FPS-only changes use a stream with the same resolution.
- Conversion uses the selected codec, or H.264 by default (VP9 for WebM). Missing qualities use the nearest higher rendition or best available and convert it.
- H.264 supports libx264/NVENC/QSV/AMF/VAAPI/VideoToolbox, mutually exclusive with HEVC and AV1. Hardware failures try libx264. H.264 with WebM saves as MKV.
- Split intervals and quality can inherit global defaults or be set per channel. Turning splitting off for one channel saves it in one file.
- Split recording size is the sum of the actual sizes of all segments in the current recording attempt.
- A UTF-8 `.txt` sidecar preserves the original title only when a long filename is shortened and hashed. This applies to individual videos and split segments. Short titles do not produce TXT files.

</details>

<details>
<summary><strong>Record the previous hour</strong></summary>

- **Recording settings → Basic recording → Record the previous hour** is off by default. Enable it to start with up to one hour actually available; channel editing offers inheritance, on and off.
- It applies to the next recording start and does not replay history on automatic reconnects.
- The time-machine button and CDN retention can differ: only ten minutes, or no history, may be available. Unavailable history is reported and recording falls back to live.
- The available history can vary by quality on the same stream. If a lower quality only gives you the last few seconds, try 720p60 or 1080p60 when available.
- In the CLI, use **Recording and quality → option 6** for the global setting and **Channels → option 4** for channel overrides.

</details>

<details>
<summary><strong>Korean CDN, Akamai, LL-HLS and gap recovery</strong></summary>

- Recording starts live on the existing Korean CDN. Even if the API does not advertise Akamai, its hostname is substituted into known Korean CDN addresses while retaining the path and signature, then tested for access.
- Standby playlists, matching rendition, time, initialization and media are checked alongside startup; only validated media is used for recovery. If no Korean address is available, recording continues on an advertised or verified Akamai path.
- LL-HLS partial segments are preferred, assembled and validated as a complete original segment before being saved once. Missing, damaged or unsupported partial groups fall back to complete segments. Normal server waits for new parts are not treated as failures.

**Recovery tries the Korean current path, the same interval in Korean history, then Akamai.**

- A primary request delayed by two seconds or failing triggers Korean alternatives; if the first history check takes over two seconds, Akamai is also tried. History searches cover up to the last hour actually available and do not restart the recording from the past.
- Retries and file switches for the same interruption share a 90-second recovery deadline and may temporarily increase downloads.
- Even when the next segment is unknown, the last delivered position is preserved and rechecked after switching files. Once the deadline expires, recording continues from the earliest validated following media. Gaps are reported only after following media is delivered; if no following media is available, recording waits with its resume position intact.

</details>

<details>
<summary><strong>Recording logs, continuity reports and GitHub Actions</strong></summary>

- When GUI recording stops, the log distinguishes a stop command, application exit and communication failures. With file logging enabled, these details also appear in `log.log` next to the configuration file.
- Segment times in recovery and gap messages use the same system timezone as the log prefix. Korean Standard Time displays the `+09:00` offset.

- Use `uv run chzzk_record.py --continuity-report continuity.jsonl` to save optional continuity evidence without URLs or cookies.
- GitHub Actions overseas recording tests check gaps, unresolved interruptions and duplicates after recording, fail on detected problems, and retain both the event report and summary JSON.
- Five-minute splitting and old test-video cleanup do not delete these reports. Long recordings in Korea are verified separately from their logs.

In GitHub Actions, open **Long recording test** or **Codec smoke test → Run workflow** and enter the recording channel UUID in `channel_uuid`. Leaving it blank uses the original test channel `64a90ba95d1f9feb0a798a20bbf0f40c`.

| Item | Settings and results |
| --- | --- |
| Operating system | Choose `linux` (default), `windows`, `macos`, or `all` in `test_os`; each uses GitHub's latest stable runner image. `all` runs the three OS tests in parallel and continues the other tests if one OS fails. |
| Duration | Long recording takes 270–330 minutes (default 300); each codec takes 5–20 minutes (default 10). |
| Artifacts | Logs, continuity evidence, summary JSON, and actual OS and Python/FFmpeg versions are retained in separate OS artifacts for seven days. |

</details>

<details>
<summary><strong>System tray, quitting, icons and fonts</strong></summary>

- Closing the window keeps recording in the system tray by default. Use its icon to restore the window or **quit**. Disable this behavior in app settings; without a tray, closing quits. Duplicate CLI/GUI recording and conflicting settings writes are prevented.
- **Recording settings → Quit application** finishes recording files and exits the tray as well.
- The window, taskbar and tray share the application icon. On Windows, running `chzzk_gui.vbs` creates an icon-bearing **`Chzzk Rekoda.lnk`** shortcut in the installation folder. On Linux, launching the GUI registers its icon and launcher in the user's application menu.
- The GUI uses `font/02_NotoSansCJK-TTF-VF/Variable/OTC/NotoSansCJK-VF.ttf.ttc`, selecting KR/JP/SC/TC families by language. Windows uses DirectWrite and per-monitor DPI. The distribution includes its `LICENSE`.

</details>

<details>
<summary><strong>Using Fcitx 5 on KDE Wayland</strong></summary>

For Fcitx 5 on KDE Wayland, select **System Settings → Virtual Keyboard → Fcitx 5**. The GUI prefers KDE's Wayland input path even when `QT_IM_MODULE=fcitx` is set. Restart the GUI after changing this setting.

</details>

---

<a id="installation"></a>

## 2. Installation

**[Download the program (ZIP)](https://github.com/munsy0227/Chzzk-Rekoda/archive/refs/heads/main.zip)** · **[GitHub repository](https://github.com/munsy0227/Chzzk-Rekoda)**

[Windows](#windows) · [macOS / Linux](#unix) · [FFmpeg](#ffmpeg) · [Fedora / RHEL](#fedora-rhel) · [RPM Fusion](#rpm-fusion)

Follow the instructions for your operating system. If the installer prompts you to choose a language, select it first. The installer also offers an [optional Rust helper](#rust).

<a id="windows"></a>

### Windows Users

#### Step 1 · Download the program

1. Use **Download the program (ZIP)** above, or click the green **[Code]** button in the GitHub repository.
2. If you used the Code menu, select **[Download ZIP]**. Skip this step if you used the direct download link above.
3. Extract the downloaded file. A location that is easy to find, such as the Desktop, is recommended.

> If you use Git, you can clone the repository instead.

#### Step 2 · Run the installer

1. Open the extracted folder.
2. Find `install.bat` and double-click it.
3. A black window will open and automatically install the required files. This can take some time, so please wait.
4. Choose **GUI / CLI** at the end of installation. GUI finishes installation and opens the app; CLI starts the terminal settings menu.

<a id="unix"></a>

### macOS / Linux Users

#### 1. Open a terminal

- **Mac:** Press `Command` + `Space`, search for "Terminal", and run it.
- **Linux:** Run the terminal app you use.

Copy the following commands one line at a time into the terminal and press Enter.

#### 2. Download the program

```bash
git clone https://github.com/munsy0227/Chzzk-Rekoda.git
cd Chzzk-Rekoda
```

<a id="ffmpeg"></a>

#### 3. Install FFmpeg (required for recording)

Run only the commands for your operating system.

**Mac users (Homebrew required)**

```bash
brew install ffmpeg
```

**Ubuntu/Debian users**

```bash
sudo apt install ffmpeg -y
```

**Arch Linux users**

```bash
sudo pacman -S ffmpeg uv
```

<a id="fedora-rhel"></a>

##### Fedora / RHEL / Rocky Linux / AlmaLinux

On Fedora and RHEL-based systems, use `ffmpeg-free` by default. If a codec you need is missing, choose `ffmpeg` from [RPM Fusion Free](#rpm-fusion). You only need one package.

**Fedora**

```bash
sudo dnf install ffmpeg-free
```

**Red Hat Enterprise Linux (RHEL), Rocky Linux and AlmaLinux 9 or 10**

Enable [EPEL](https://docs.fedoraproject.org/en-US/epel/getting-started/) for your distribution first. If it is already configured, run only the final installation command.

<details>
<summary><strong>Enable CodeReady Builder and EPEL on a registered RHEL system</strong></summary>

```bash
sudo subscription-manager repos --enable "codeready-builder-for-rhel-$(rpm -E %rhel)-$(arch)-rpms"
sudo dnf install "https://dl.fedoraproject.org/pub/epel/epel-release-latest-$(rpm -E %rhel).noarch.rpm"
```

</details>

<details>
<summary><strong>Enable CRB and EPEL on Rocky Linux or AlmaLinux</strong></summary>

```bash
sudo dnf install dnf-plugins-core
sudo dnf config-manager --set-enabled crb
sudo dnf install epel-release
```

</details>

Install FFmpeg after enabling the repositories

```bash
sudo dnf install ffmpeg-free
```

> The [`ffmpeg-free`](https://packages.fedoraproject.org/pkgs/ffmpeg/ffmpeg-free/) package in Fedora and EPEL supports a limited set of codecs. If you need to convert video, check `ffmpeg -encoders` and `ffmpeg -decoders` for the codecs you need.

<a id="rpm-fusion"></a>

<details>
<summary><strong>Optional codecs with RPM Fusion Free</strong></summary>

[RPM Fusion](https://rpmfusion.org/Configuration) is a third-party repository. These commands enable only the **Free** repository needed for FFmpeg. On RHEL, Rocky Linux and AlmaLinux, enable CodeReady Builder or CRB and EPEL as described above first.

**1. Enable the repository for your distribution only.**

Fedora

```bash
sudo dnf install "https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
```

RHEL / Rocky Linux / AlmaLinux (9, 10)

```bash
sudo dnf install "https://download1.rpmfusion.org/free/el/rpmfusion-free-release-$(rpm -E %rhel).noarch.rpm"
```

**2. Run `rpm -q ffmpeg-free`, then use just one of the two commands below.**

If `ffmpeg-free` is not installed

```bash
sudo dnf install ffmpeg
```

If `ffmpeg-free` is already installed

> `--allowerasing` allows DNF to remove conflicting packages. Review the proposed removals before confirming. Cancel if an application you need is listed.

```bash
sudo dnf swap ffmpeg-free ffmpeg --allowerasing
```

</details>

##### Verify the installation

```bash
ffmpeg -version
ffprobe -version
```

#### 4. Run the install script

```bash
./install
```

Choose **1. GUI** to continue to the first-run wizard, or **2. CLI** to open the terminal settings menu.

---

<a id="cli"></a>

## 3. Use the CLI

To use the terminal, select **2. CLI** during installation. The GUI and CLI share `config.json`, so you only need to register each channel once.

### Add a channel

Register the streamer’s channel before recording. If you closed the settings screen after installation, run `settings.bat` on Windows or `./settings` on macOS and Linux.

1. **Open the Add Channel menu.** Type each menu number and press Enter.
   - `1` → Enter → **Channel Settings**
   - `1` again → Enter → **Add Channel**
2. **Choose how to find the channel.**
   - **Search by channel name** lets you enter a search term and select a channel from results showing both names and IDs.
   - **Add directly by channel ID** lets you enter the ID at the end of the CHZZK channel URL. The program looks up the official channel name automatically.
3. **Check the channel name and ID.** Search results mark IDs you have already registered. You cannot add the same ID twice. If another registered channel has the same name, the program shows its ID so you can tell the channels apart.
4. **Choose a save path.** Press Enter with the field empty to create a folder named after the official channel inside the project and save recordings there. You can also enter another folder name or path.
5. **Confirm the registration.** If the channel name, ID, and save path are correct, enter `Y`.

### Settings at a glance

| Menu | What you can change |
| --- | --- |
| **1. Channels → 4. Channel split and quality** | File splitting and quality for individual channels |
| **2. Recording and quality** | File format, splitting, resolution, and FPS |
| **3. Encoding** | H.264, HEVC, or AV1 |
| **4. NAVER login** | Import login cookies or enter them manually |
| **5. Network** | DoH |
| **6. Language and logs** | Language and file logging |
| `0` | Go back or exit |

### Broadcasts that require age or membership verification

Open **4. NAVER login** and choose how to provide the cookies (NID_AUT and NID_SES).

- **Browser login** opens a new Chrome, Microsoft Edge, or Firefox window. Sign in to NAVER there to import the cookies. The first time you use this option, you may need an internet connection to set up a compatible driver.
- **Manual entry** lets you type the cookie values yourself.

### Start recording

**Windows** — Double-click `chzzk_record.bat` in the installation folder.

**macOS / Linux** — Run this command in the terminal.

```bash
./chzzk_record
```

Text appearing in the black terminal window means the program is running normally.

> **Closing the terminal stops recording.** Leave it open while recording. You can minimize it.

---

<a id="rust"></a>

## 🦀 Optional Rust helper

**You can record with Python alone.** During the first installation, choose whether to install the Rust helper.

- **`1` — Rust** installs the helper and a Python 3.12 compatible extension.
- **`2` — Python** skips the Rust installation. If Rust installation fails, setup also continues with Python.

The default is `2`. The installer saves your choice in `native/.disabled`. To change your choice or retry the installation, run this command.

```bash
uv run python scripts/install_rust.py --language en
```

### What Rust handles

| Task | How it works |
| --- | --- |
| Broadcast status | The Rust executable fetches live information over HTTP. If you enable DoH, Python handles these requests. |
| Fragment validation | The extension checks TS packet sync bytes and top-level box boundaries in fMP4 initialization and media fragments. Python takes over if the extension is missing or incompatible. |
| Continuity reports | The Rust executable summarizes supported reports of 256 KiB or more. Python takes over if the helper is missing, times out, fails, or encounters unsupported data. |

Python still manages polling, authentication, recording, Streamlink/FFmpeg, and DoH. Damaged fragments enter the existing recovery process. The recorder still handles CDN selection, recovery of missing fragments, file splitting, and shutdown.

### Automatic installation by operating system

The installer reuses an existing Rust installation. You may need administrator access, Windows UAC approval, or confirmation to install macOS Command Line Tools.

| Operating system | What the installer does |
| --- | --- |
| Windows and macOS (x86_64/aarch64) | Verifies the SHA-256 checksum of the Rustup installer, installs the toolchain and build dependencies, and builds the native binary. |
| Ubuntu and Debian | Uses `apt-get install` to install `rustc cargo`. |
| Fedora | `dnf install rust cargo` |
| Arch Linux | `pacman -S rust` (includes Cargo) |

The installer places the binary in `native/bin` on success. It also uses `maturin` to build the Python 3.12 compatible extension and installs it in `native/bin`.

- **If your Linux distribution's Rust version is too old or the build fails**, update Rust with the distribution's tools or follow the [manual setup instructions](native/README.md). The installer does not switch to Rustup automatically on Linux.
- **On other operating systems or architectures**, Rust does not run automatically. Follow the [manual setup instructions](native/README.md).

### Broadcast status logs and error handling

- **Rust is active** — When the helper starts and handles live checks, the log shows `Rust is checking broadcast status.`
- **Helper missing at startup** — Python handles the checks without that message.
- **Helper becomes unavailable after startup** — The log shows `Rust status checking is unavailable; switching to Python.` and Python takes over.
- **HTTP 3xx redirect** — The program disables the Rust helper and uses the existing Python request path.
- **Ordinary HTTP 4xx/5xx or network error** — The program does not retry the request through Python during the same poll.

<details>
<summary><strong>Manual builds, binary detection, and long-running tests</strong></summary>

With stable Rust and Cargo installed, run these commands from the repository root to build the helper and extension and run the helper tests.

```bash
cargo build --release --locked --manifest-path native/Cargo.toml
uv run python scripts/install_rust.py --build-media
cargo test --locked --manifest-path native/Cargo.toml
```

The program looks for `native/target/release/chzzk-native` (`chzzk-native.exe` on Windows) or a binary in `native/bin`. It automatically detects a manually built helper when `native/.disabled` is absent.

After a manual build, follow these steps in order to prevent the program from selecting an older published binary first.

1. Overwrite the existing binary in `native/bin` with the new one.
2. Remove `native/.disabled`.

See the [native helper guide](native/README.md) to run the long recording test manually in GitHub Actions.

</details>

---

<a id="faq"></a>

## FAQ

### Where are the recorded files?

If you did not set a separate save path, recordings are saved in the official channel-name folder inside the project. In the GUI, select a channel and click **Open folder** to open its recording folder.

### How do I turn off the program?

In the GUI, select **Recording settings → Quit application** to finish recording files and exit. Closing the window hides it in the tray by default. In the CLI, press `Ctrl` + `C` in the running terminal.

### Where can I report an error?

Go to [Issues](https://github.com/munsy0227/Chzzk-Rekoda/issues) and describe the problem so we can help.

---

<a id="notices"></a>

## Disclaimer and Notes

- Starting with the changes of December 23, 2026, the program as a whole is distributed under [GNU GPL version 3](LICENSE) only (`GPL-3.0-only`).
- Versions previously distributed under MIT remain under MIT. The [MIT copyright and permission notice](NOTICE-MIT) for the original code is preserved.
- Third-party components retain their own licenses. The bundled Noto Sans CJK font is licensed under the [SIL Open Font License 1.1](font/02_NotoSansCJK-TTF-VF/LICENSE).
- The software is provided **"AS IS"**, and all legal responsibility for any results caused by using the program belongs solely to **the user**.
- **Recorded videos may not be used without permission outside private use and the scope designated by the streamer, and all responsibility for video use belongs to the user who recorded them.**
- **Uploading an entire video, whether public or private, violates copyright law**, and the copyright holder may file a lawsuit.
- To prevent deepfakes, **use as AI training material may also be prohibited.**

### Copyright Example (라디유)

- Copyright has been delegated to Sandbox Network by 라디유's decision.
- Use as AI training material is also copyright infringement.
- Clips may not be uploaded anywhere except the official fan community. This is not limited by whether the upload is public or private.
- Even if the guidelines are followed, the content may be removed at the judgment of 라디유 or Sandbox Network.

### Unofficial Project Notice

This project and its contributors have no affiliation, authorization, approval, or official connection with **NAVER**, **CHZZK**, or their affiliates or subsidiaries. This project is an independent, nonprofit, unofficial program developed for convenience.

### Trademark Notice

Names including "CHZZK" and "NAVER", as well as related names, marks, emblems, and images, are registered trademarks of their respective owners. These trademarks are used only for identification and reference purposes and do not imply any relationship with the trademark holders. This project explicitly states that it has no intention to infringe trademarks or harm trademark owners.

### Copyright and Terms Compliance

This project does not claim ownership of streaming video, audio, or other third-party content, nor does it grant any license for such content. Users are responsible for checking and complying with applicable copyright laws, platform policies such as the CHZZK Terms of Service, and local laws. Responsibility for storage, reproduction, distribution, transmission, or commercial use through this project belongs solely to the user.
