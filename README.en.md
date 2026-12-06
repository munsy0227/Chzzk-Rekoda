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

**Languages:** [한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

[Update history](CHANGELOG.en.md)

Chzzk-Rekoda is an automatic CHZZK recording program for Windows, macOS, and Linux, built with Streamlink and FFmpeg.

It is also a **CHZZK automatic recording program** designed to be easy to use even for people who are not familiar with computers.  
When a broadcast starts, it automatically begins recording, and when the broadcast ends, it saves the recording by itself.

We welcome [Pull Requests](https://github.com/munsy0227/Chzzk-Rekoda/pulls) for all kinds of contributions, including new features, bug fixes, performance improvements, and documentation updates.

[[Tutorial] Install the program on an Android phone](https://github.com/munsy0227/Chzzk-Rekoda/discussions/17)

[[TUTORIAL] How to Install Chzzk-Rekoda in Android Systems](https://github.com/munsy0227/Chzzk-Rekoda/discussions/18)

**[Start with GUI](#gui) · [Installation](#installation) · [Use the CLI](#cli) · [FAQ](#faq)**

---

<a id="gui"></a>

## 1. Start with the GUI

The GUI shares the existing CLI's `config.json`.

1. Follow the [installation guide below](#installation), then select **1. GUI** when asked. The app opens after installation.
2. The first GUI launch shows a wizard for language, channel search and storage folders. Finish saves your settings; you may add channels later. Reopen it from **Help → Getting started**.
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

The GUI requires a desktop environment and FFmpeg. **Open login window** starts the CLI browser-login procedure directly. Log in using the browser, then press Enter in the separate CLI window to return cookies to the GUI. Use **Save settings** to apply them. The GUI has no CMD window; a separate console opens only for login.

For Fcitx 5 on KDE Wayland, select **System Settings → Virtual Keyboard → Fcitx 5**. The GUI prefers KDE's Wayland input path even when `QT_IM_MODULE=fcitx` is set. Restart the GUI after changing this setting.

<details>
<summary>More about quality, codecs, previews and tray behavior</summary>

- Use the ribbon to search by channel name or ID, add/edit/unregister channels, and change every recording setting. Hover over a setting or use F1/the help button for explanations.
- CHZZK profile images appear as channel icons when available. Failed image lookups fall back to the first character of the name.
- A **frame from the selected channel's current recording file updates every 5 seconds**. No audio is played. Insufficient data or unreadable frames show a message and retry. Disabling the preview does not stop recording.
- Closing the window keeps recording in the system tray by default. Use its icon to restore the window or **quit**. Disable this behavior in app settings; without a tray, closing quits. Duplicate CLI/GUI recording and conflicting settings writes are prevented.
- Saved recording options apply to new recording tasks. Restart the recorder to apply DNS and file logging changes.

- The original broadcast title appears between channel name and status. Right-click a channel for settings, removal, storage folder and automatic recording activation.
- Split intervals and quality can inherit global defaults or be set per channel. Turning splitting off for one channel saves it in one file.
- Recording starts live on the existing Korean CDN. Even if the API does not advertise Akamai, its hostname is substituted into known Korean CDN addresses while retaining the path and signature, then tested for access. Standby playlists, matching rendition, time, initialization and media are checked alongside startup; only validated media is used for recovery. If no Korean address is available, recording continues on an advertised or verified Akamai path.
- LL-HLS partial segments are preferred, assembled and validated as a complete original segment before being saved once. Missing, damaged or unsupported partial groups fall back to complete segments. Normal server waits for new parts are not treated as failures.
- Recovery tries the Korean current path, the same interval in Korean history, then Akamai. A primary request delayed by two seconds or failing triggers Korean alternatives; if the first history check takes over two seconds, Akamai is also tried. History searches cover up to the last hour actually available and do not restart the recording from the past. Retries and file switches for the same interruption share a 90-second recovery deadline and may temporarily increase downloads. Even when the next segment is unknown, the last delivered position is preserved and rechecked after switching files. Once the deadline expires, recording continues from the earliest validated following media. Gaps are reported only after following media is delivered; if no following media is available, recording waits with its resume position intact.
- Use `uv run chzzk_record.py --continuity-report continuity.jsonl` to save optional continuity evidence without URLs or cookies. GitHub Actions overseas recording tests check gaps, unresolved interruptions and duplicates after recording, fail on detected problems, and retain both the event report and summary JSON. Five-minute splitting and old test-video cleanup do not delete these reports. Long recordings in Korea are verified separately from their logs.
- In GitHub Actions, open **Long recording test** or **Codec smoke test → Run workflow** and enter the recording channel UUID in `channel_uuid`. Leaving it blank uses the original test channel `64a90ba95d1f9feb0a798a20bbf0f40c`. Choose `linux` (default), `windows`, `macos`, or `all` in `test_os`; each uses GitHub's latest stable runner image. `all` runs the three OS tests in parallel and continues the other tests if one OS fails. Long recording takes 270–330 minutes (default 300); each codec takes 5–20 minutes (default 10). Logs, continuity evidence, summary JSON, and actual OS and Python/FFmpeg versions are retained in separate OS artifacts for seven days.
- **Recording settings → Basic recording → Record the previous hour** is off by default. Enable it to start with up to one hour actually available; channel editing offers inheritance, on and off. It applies to the next recording start and does not replay history on automatic reconnects. The time-machine button and CDN retention can differ: only ten minutes, or no history, may be available. Unavailable history is reported and recording falls back to live.
- In the CLI, use **Recording and quality → option 6** for the global setting and **Channels → option 4** for channel overrides.
- Available `144p`, `360p`, `480p`, `720p60` and `1080p60` streams are downloaded directly. Other resolutions require encoding; FPS-only changes use a stream with the same resolution. Conversion uses the selected codec, or H.264 by default (VP9 for WebM). Missing qualities use the nearest higher rendition or best available and convert it.
- H.264 supports libx264/NVENC/QSV/AMF/VAAPI/VideoToolbox, mutually exclusive with HEVC and AV1. Hardware failures try libx264. H.264 with WebM saves as MKV.
- A UTF-8 `.txt` sidecar preserves the original title only when a long filename is shortened and hashed. This applies to individual videos and split segments. Short titles do not produce TXT files.
- The GUI uses `font/02_NotoSansCJK-TTF-VF/Variable/OTC/NotoSansCJK-VF.ttf.ttc`, selecting KR/JP/SC/TC families by language. Windows uses DirectWrite and per-monitor DPI. The distribution includes its `LICENSE`.
- **Recording settings → Quit application** finishes recording files and exits the tray as well. Split recording size is the sum of the actual sizes of all segments in the current recording attempt.
- When GUI recording stops, the log distinguishes a stop command, application exit and communication failures. With file logging enabled, these details also appear in `log.log` next to the configuration file.
- Segment times in recovery and gap messages use the same system timezone as the log prefix. Korean Standard Time displays the `+09:00` offset.
- The window, taskbar and tray share the application icon. On Windows, running `chzzk_gui.vbs` creates an icon-bearing **`Chzzk Rekoda.lnk`** shortcut in the installation folder. On Linux, launching the GUI registers its icon and launcher in the user's application menu.

</details>

---

<a id="installation"></a>

## 2. Installation

**[Download the program (ZIP)](https://github.com/munsy0227/Chzzk-Rekoda/archive/refs/heads/main.zip)** · **[GitHub repository](https://github.com/munsy0227/Chzzk-Rekoda)**

Read and follow the instructions for your operating system: Windows, Mac, or Linux.
When the language selection screen appears during installation, choose the language you want first.

### Windows Users

**Step 1: Download the program**

1. Use **Download the program (ZIP)** above, or click the green **[Code]** button in the GitHub repository.
2. If you used the Code menu, select **[Download ZIP]**. Skip this step if you used the direct download link above.
3. Extract the downloaded file. A location that is easy to find, such as the Desktop, is recommended.

(If you can use Git, use Git.)

**Step 2: Run the installer**

1. Open the extracted folder.
2. Find `install.bat` and double-click it.
3. A black window will open and automatically install the required files. This can take some time, so please wait.
4. Choose **GUI / CLI** at the end of installation. GUI finishes installation and opens the app; CLI starts the terminal settings menu.

---

### macOS / Linux Users

**Step 1: Open a terminal**

- **Mac:** Press `Command` + `Space`, search for "Terminal", and run it.
- **Linux:** Run the terminal app you use.

**Step 2: Enter commands**
Copy the following commands one line at a time into the terminal and press Enter.

1. **Download the program**
   ```bash
   git clone https://github.com/munsy0227/Chzzk-Rekoda.git
   cd Chzzk-Rekoda
   ```

2. **Install FFmpeg (required for recording)**
   - **Mac users (Homebrew required):**
     ```bash
     brew install ffmpeg
     ```
   - **Ubuntu/Debian users:**
     ```bash
     sudo apt install ffmpeg -y
     ```
   - **Arch Linux users:**
     ```bash
     sudo pacman -S ffmpeg uv
     ```

3. **Run the install script**
   ```bash
   ./install
   ```

Choose **1. GUI** to continue to the first-run wizard, or **2. CLI** to open the terminal settings menu.

---

<a id="cli"></a>

## 3. Use the CLI

If you prefer a terminal, select **2. CLI** during installation. Both interfaces share `config.json`, so you do not need to register your channels again.

### Add channels and configure recording

You must register the streamer you want to record before recording can work.  
If the settings screen closed after installation, run `settings.bat` on Windows or `./settings` on Mac/Linux.

1. When the menu appears, press a number on the keyboard to choose an item.
   - **Enter `1` and press Enter**: Channel Settings
   - **Enter `1` and press Enter**: Add Channel

2. Choose how to **add a channel**.
   - **Search by channel name**: enter a search term, then select a channel from results that show both its name and ID.
   - **Add directly by channel ID**: enter the ID at the end of the CHZZK channel URL, and the official channel name is retrieved automatically.

3. Verify the **channel name and ID** that were found.
   - An already registered ID is marked in the search results and cannot be added twice.
   - If another registered ID has the same name, its existing ID is shown so you can distinguish channels with identical names.

4. Enter the **save path**.
   - If you press Enter without typing anything, a folder named after the official channel is created inside the project and recordings are saved there.
   - You can enter another folder name or path when needed.

5. If the displayed channel name, ID, and save path are correct, enter `Y`.

> **Tip:** To record broadcasts that require adult or membership verification, open **4. NAVER login** and either sign in to NAVER directly in a new Chrome, Microsoft Edge, or Firefox window to import the cookies (NID_AUT, NID_SES), or enter the values manually. The browser login method may require an internet connection to prepare a compatible driver on first use.
> Use **2. Recording and quality** for format, splitting, resolution and FPS; **3. Encoding** for H.264/HEVC/AV1; **5. Network** for DoH; and **6. Language and logs** for language and file logging. Per-channel overrides are under **1. Channels → 4. Channel split and quality**. `0` goes back or exits.

### Start recording

Now you only need to leave the program running.

#### Windows

Double-click `chzzk_record.bat` in the folder.

#### Mac / Linux

Enter the following command in the terminal.
```bash
./chzzk_record
```

If a black window is open and text is appearing, it is working normally.  
**If you close this window, recording stops, so keep it open!** You may minimize it.

---

## 🦀 Optional Rust helper

You can opt in to installing the Rust helper during the first installation. On x86_64/aarch64 Windows and macOS, the installer verifies the Rustup installer SHA-256, installs the toolchain and build dependencies, and builds the native binary. On Ubuntu/Debian it installs `rustc cargo` with `apt-get install`; Fedora uses `dnf install rust cargo`; Arch Linux uses `pacman -S rust` (which includes Cargo). Already installed Rust is reused. Administrator access, UAC, or confirmation for macOS Command Line Tools may be required. In the install menu, `1` selects Rust and `2` selects Python; the default is `2`. The choice is saved in `native/.disabled`; declining or failing installation continues with Python. If a Linux distribution's Rust is too old or the build fails, update it with the distribution tools or follow the [manual setup instructions](native/README.md); the installer does not automatically fall back to Rustup on Linux. To change the choice or retry, run `uv run python scripts/install_rust.py --language en`. On success, the binary is installed in `native/bin`.

Rust is not automatically run on other operating systems or architectures. Follow the [manual setup instructions](native/README.md). After a manual build, copy the new binary over the one in `native/bin` before removing `native/.disabled`; otherwise the older published binary may be selected first. An existing manually built helper is still discovered when `native/.disabled` is absent.

The helper is optional; the program runs with Python alone when it is absent. With stable Rust and Cargo, build and check it from the repository root:

```bash
cargo build --release --locked --manifest-path native/Cargo.toml
uv run python scripts/install_rust.py --build-media
cargo test --locked --manifest-path native/Cargo.toml
```

When you enable Rust, the installer uses `maturin` to build a Python 3.12 compatible extension in `native/bin`. It checks TS packet sync bytes and top-level box boundaries in fMP4 initialization and media fragments. Python takes over if the extension is missing or incompatible. Damaged fragments enter the existing recovery process. The recorder still manages CDN selection, recovery, file splitting and shutdown.

The program looks for `native/target/release/chzzk-native` (`chzzk-native.exe` on Windows) or a binary in `native/bin`. When the helper starts and handles broadcast-status lookups, the log says `Rust is checking broadcast status.` If it is missing at startup, Python is used without that message. If it becomes unavailable after starting, the log says `Rust status checking is unavailable; switching to Python.` and Python takes over. Enabling DoH also routes live-status lookups through the existing Python path. The Rust executable handles live-info HTTP lookups and supported continuity-report summaries for reports at least 256 KiB. Python continues to handle polling, authentication, recording, Streamlink/FFmpeg, and the DoH implementation. Report summaries fall back to Python when the helper is missing, times out, fails, or encounters unsupported data. A 3xx redirect disables the Rust helper and is handled by Python's existing request path; ordinary HTTP 4xx/5xx and network errors are not retried through Python in the same poll. See the [native helper guide](native/README.md) for the manual Actions soak test.

<a id="faq"></a>

## FAQ

**Q. Where are the recorded files?**
A. If you did not set a separate save path, recordings are saved in the official channel-name folder inside the project. In the GUI, select a channel and click **Open folder** to open its recording folder.

**Q. How do I turn off the program?**
A. In the GUI, select **Recording settings → Quit application** to finish recording files and exit. Closing the window hides it in the tray by default. In the CLI, press `Ctrl` + `C` in the running terminal.

**Q. An error occurs!**
A. Go to [Issues](https://github.com/munsy0227/Chzzk-Rekoda/issues) and describe the problem so we can help.

---

## Disclaimer and Notes

- This program is open-source software distributed under the **MIT License**.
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
