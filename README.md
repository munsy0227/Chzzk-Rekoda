<table>
  <tr>
    <td width="58%" align="center">
      <a href="assets/screenshots/gui-recording.jpg"><img src="assets/screenshots/gui-recording.jpg" alt="GUI · 리본 메뉴와 녹화 미리보기" width="100%"></a>
      <br><strong>GUI · 리본 메뉴와 녹화 미리보기</strong>
    </td>
    <td width="42%" align="center">
      <a href="assets/screenshots/cli-recording.jpg"><img src="assets/screenshots/cli-recording.jpg" alt="CLI · 터미널에서 확인하는 녹화 현황" width="100%"></a>
      <br><strong>CLI · 터미널에서 확인하는 녹화 현황</strong>
    </td>
  </tr>
</table>

<p align="center"><sub>이미지를 누르면 원본 크기로 볼 수 있습니다.</sub></p>

# 치지직 레코다 (Chzzk-Rekoda)

**언어:** [한국어](README.md) · [English](README.en.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [업데이트 기록](CHANGELOG.md)

**[GUI 시작](#gui) · [녹화 기능](#features) · [설치 안내](#installation) · [CLI 사용](#cli) · [Rust](#rust) · [자주 묻는 질문](#faq) · [주의사항](#notices)**

Streamlink와 ffmpeg를 활용하여 만들어진 Windows, macOS, Linux를 지원하는 치지직 자동 녹화 프로그램입니다.

또한 컴퓨터를 잘 모르는 분들도 쉽게 사용할 수 있는 **치지직 자동 녹화 프로그램**입니다.  
방송이 켜지면 자동으로 녹화를 시작하고, 방송이 꺼지면 알아서 저장해줍니다.

새로운 기능 추가, 버그 수정, 성능 개선, 문서 보완 등 다양한 기여를 위한 [Pull Request](https://github.com/munsy0227/Chzzk-Rekoda/pulls)를 환영합니다.

Soop 같은 경우는 생각은 하고 있기는 한데 제가 잘 몰라서 도움을 주신다면 감사하겠습니다.

**Android 설치 튜토리얼**

- [[튜토리얼] 안드로이드 휴대폰에 프로그램 설치하기](https://github.com/munsy0227/Chzzk-Rekoda/discussions/17)
- [[TUTORIAL] How to Install Chzzk-Rekoda in Android Systems](https://github.com/munsy0227/Chzzk-Rekoda/discussions/18)

---

<a id="gui"></a>

## 1. GUI로 시작하기

GUI를 실행하려면 데스크톱 환경과 FFmpeg가 필요합니다. GUI와 CLI는 설정 파일 `config.json`을 함께 사용합니다.

### 처음 설정하기

1. [설치 안내](#installation)에 따라 설치하고 마지막 화면에서 **1. GUI**를 선택하세요. 설치가 끝나면 GUI가 열립니다.
2. **첫 설정 마법사**에서 언어를 고르고 채널을 검색한 뒤 저장 폴더를 확인하세요. 완료하면 설정이 저장됩니다. 채널은 나중에 추가해도 됩니다.
3. **홈 → 자동 녹화 시작**을 누르세요. 자동 녹화를 켠 채널에서 방송이 시작되면 프로그램이 녹화를 시작합니다.

마법사는 **도움말 → 처음 설정**에서 다시 열 수 있습니다. 채널을 더 등록하려면 **채널 추가**를 누르세요.

### 다음부터 GUI 열기

| 운영체제 | 실행 방법 |
| --- | --- |
| Windows | `chzzk_gui.vbs` 더블 클릭 · CMD 창 없이 실행 (`chzzk_gui.bat`도 같은 실행기를 사용) |
| Linux | `Chzzk-Rekoda.desktop` 더블 클릭 · 실행 허용을 물으면 허용 |
| macOS | 설치 폴더의 터미널에서 `./chzzk_gui` 실행 |

macOS/Linux에서는 `./chzzk_gui`도 사용할 수 있습니다. 기존 CLI 설치에 GUI를 추가하거나 uv로 직접 실행하려면 다음 명령을 사용하세요. Qt는 GUI를 사용할 때만 필요합니다.

```bash
uv run --extra gui chzzk_gui.py
```

### 리본에서 설정 바꾸기

| 원하는 작업 | 메뉴 |
| --- | --- |
| 저장 형식·분할 간격 | **녹화 설정 → 기본 녹화** |
| 해상도·FPS | **녹화 설정 → 화질** |
| H.264 · HEVC · AV1 인코딩 | **녹화 설정 → H.264 / HEVC / AV1** |
| 채널별 저장 폴더·분할·화질 | **채널 우클릭 → 채널 편집** |
| 로그인 쿠키 가져오기 | **녹화 설정 → 네이버 로그인** |
| 언어·로그·백그라운드 동작 | **녹화 설정 → 앱 · 백그라운드** |
| 녹화 정리 후 앱 종료 | **녹화 설정 → 프로그램 완전 종료** |

설정은 **설정 저장**을 눌러 적용하세요. 항목 위에 포인터를 잠시 두거나 설명 버튼/F1을 사용하면 도움말을 볼 수 있습니다.

### 네이버 로그인이 필요한 방송

1. **로그인 창 열기**를 눌러 CLI의 브라우저 로그인 절차를 시작하세요.
2. 브라우저에서 네이버에 로그인한 뒤 별도로 열린 CLI 창에서 Enter를 누르세요. 쿠키가 GUI로 전달됩니다.
3. GUI에서 **설정 저장**을 눌러 적용하세요.

평소에는 GUI의 CMD 창이 숨겨져 있고, 로그인할 때만 별도의 CLI 창이 열립니다.

<a id="features"></a>

### 녹화 기능 자세히 보기

<details>
<summary><strong>채널 관리와 녹화 미리보기</strong></summary>

- 리본 메뉴에서 채널 이름 검색·ID 조회, 추가·편집·등록 해제 및 모든 녹화 설정을 조정합니다. 설정에 포인터를 잠시 두거나 F1/설명 버튼을 사용하면 도움말을 볼 수 있습니다.
- 채널 이름과 상태 사이에 원본 방송 제목을 표시합니다. 채널을 우클릭하면 설정·등록 해제·저장 폴더 열기·자동 녹화 활성화를 바로 조정합니다.
- CHZZK 프로필 이미지가 있으면 채널 아이콘으로 표시합니다. 이미지 조회가 실패하면 이름의 첫 글자를 표시합니다.
- 선택한 녹화 채널의 **현재 저장 파일에서 추출한 화면을 5초마다 갱신**합니다. 소리는 재생하지 않으며, 데이터가 부족하거나 프레임을 읽지 못하면 안내 후 재시도합니다. 미리보기를 꺼도 녹화는 계속됩니다.
- 저장한 녹화 옵션은 새 녹화 작업부터 적용됩니다. 실행 중인 녹화기의 DNS·파일 로그 설정은 녹화기를 중지 후 다시 시작하면 적용됩니다.

</details>

<details>
<summary><strong>화질, 코덱, 파일 분할과 원본 제목</strong></summary>

- `144p`, `360p`, `480p`, `720p60`, `1080p60`은 실제 제공되는 스트림을 직접 받습니다. 다른 해상도는 인코딩하며, FPS만 다르면 같은 해상도의 스트림을 받아 프레임을 변환합니다.
- 변환에는 선택한 코덱을 사용하고 미선택 시 H.264(WebM은 VP9)를 사용합니다. 제공되지 않는 화질은 가까운 상위 화질 또는 최고 화질을 받아 변환합니다.
- H.264는 libx264/NVENC/QSV/AMF/VAAPI/VideoToolbox를 지원하며 HEVC·AV1과 하나만 선택합니다. 하드웨어 실패 시 libx264를 시도합니다. H.264+WebM은 MKV로 저장합니다.
- 분할 간격과 화질은 전체 기본값 또는 채널별 값으로 설정할 수 있습니다. 채널의 ‘전체 설정 사용’은 기본값을 따르며 분할 ‘사용 안 함’은 그 채널만 한 파일로 저장합니다.
- 분할 녹화의 용량은 현재 작업에서 만든 모든 분할 파일의 실제 크기를 합산한 값입니다.
- 파일명이 길어 제목이 축약·해시 처리된 경우에만 영상 또는 각 분할 파일 옆에 원본 제목을 UTF-8 `.txt`로 제공합니다. 짧은 제목에는 TXT를 만들지 않습니다.

</details>

<details>
<summary><strong>최근 1시간부터 녹화하기</strong></summary>

- **녹화 설정 → 기본 녹화 → 최근 1시간부터 녹화**는 기본적으로 꺼져 있습니다. 켜면 제공 가능한 최근 최대 1시간부터 시작하며, 채널 편집에서 전체 설정 상속·사용·사용 안 함을 선택할 수 있습니다.
- 설정은 다음 녹화 시작에 적용되고 자동 재연결 때 과거 분량을 반복하지 않습니다.
- 타임머신 버튼 유무와 CDN 보관 범위는 다를 수 있으며 실제 제공 범위가 10분이거나 과거 조각이 없을 수도 있습니다. 사용할 수 없는 과거 분량은 안내하고 현재 방송부터 시작합니다.
- 같은 방송도 화질에 따라 불러올 수 있는 구간이 다릅니다. 낮은 화질에서 최근 몇 초만 녹화된다면 방송에서 지원하는 720p60 또는 1080p60으로 시도해 보세요.
- CLI에서는 **녹화 · 화질 → 6번**에서 전체 설정을, **채널 관리 → 4번**에서 채널별 선택을 변경합니다.

</details>

<details>
<summary><strong>한국 CDN과 Akamai, LL-HLS 수신 및 누락 복구</strong></summary>

- 기본적으로 기존 한국 CDN의 현재 방송을 녹화합니다. API에 Akamai가 없어도 알려진 한국 CDN 주소의 경로·서명을 유지하고 Akamai 호스트를 대입하여 접속을 확인합니다.
- 녹화 시작과 동시에 예비 목록·동일 화질·시각·초기화·영상 데이터를 확인하며, 검증된 경로만 복구에 사용합니다. 한국 주소가 없으면 제공되거나 검증된 Akamai로 계속합니다.
- LL-HLS 부분 조각을 우선 수신하고, 원래 전체 조각 단위로 모두 검증한 후 한 번만 저장합니다. 부분 조각이 누락·손상되었거나 지원하지 않는 형식이면 전체 조각을 사용합니다. 서버가 새 부분 조각을 기다리는 정상 대기를 장애로 취급하지 않습니다.

**복구 순서는 한국 현재 경로 → 한국 과거 목록의 같은 구간 → Akamai입니다.**

- 주 요청이 2초 지연되거나 실패하면 한국 예비 경로를 확인하고, 과거 경로의 첫 확인이 2초 안에 끝나지 않으면 Akamai도 시도합니다. 과거 복구는 실제 제공되는 최근 최대 1시간을 조회하며 녹화를 과거부터 다시 시작하지 않습니다.
- 같은 출력 중단의 재시도와 파일 전환은 90초 복구 기한을 공유하며 일시적으로 다운로드량이 늘 수 있습니다.
- 다음 조각을 모르는 중단도 마지막 정상 출력 위치를 보존합니다. 파일 전환 후 해당 위치를 다시 확인하고, 복구 기한이 끝나면 검증된 가장 이른 후속 영상부터 이어갑니다. 실제 후속 영상이 출력된 뒤에만 누락 범위를 알리며, 후속 영상도 없으면 재개 위치를 유지하며 기다립니다.

</details>

<details>
<summary><strong>녹화 로그, 연속성 보고서와 GitHub Actions</strong></summary>

- GUI 녹화가 중지되면 로그에 중지 명령·프로그램 종료·통신 연결 끊김 등의 원인을 구분해 표시합니다. 파일 로그가 켜져 있으면 설정 파일 옆 `log.log`에서도 확인할 수 있습니다.
- 복구·누락 메시지의 조각 시각은 로그 앞의 시간과 같은 시스템 시간대로 표시합니다. 한국 시간대에서는 `+09:00`이 붙습니다.

- `uv run chzzk_record.py --continuity-report continuity.jsonl`로 URL·쿠키 없는 연속성 기록을 추가로 저장할 수 있습니다.
- GitHub Actions 해외 녹화 테스트는 녹화 종료 후 공백·미확인 중단·중복을 검사하며, 문제가 있으면 실패로 판정하고 원본 기록과 집계 JSON을 함께 보존합니다.
- 5분 파일 분할과 오래된 테스트 영상 정리는 연속성 기록을 삭제하지 않습니다. 한국 장기 녹화 결과는 별도 로그로 확인합니다.

GitHub Actions에서 **Long recording test** 또는 **Codec smoke test → Run workflow**를 열면 `channel_uuid`에 녹화할 채널 UUID를 입력할 수 있습니다. 비우면 기존 테스트 채널 `64a90ba95d1f9feb0a798a20bbf0f40c`를 사용합니다.

| 항목 | 설정과 결과 |
| --- | --- |
| 운영체제 | `test_os`는 `linux`(기본값), `windows`, `macos`, `all` 중 선택하며 GitHub가 제공하는 각 OS의 최신 안정 실행 이미지를 사용합니다. `all`은 세 OS에서 병렬 실행하며 한 OS가 실패해도 나머지를 계속 테스트합니다. |
| 녹화 시간 | 녹화 시간은 장시간 270–330분(기본 300분), 코덱별 5–20분(기본 10분)입니다. |
| 결과 보관 | 로그·연속성 보고서·집계 JSON·실제 OS와 Python/FFmpeg 버전을 OS별 아티팩트에 7일간 보존합니다. |

</details>

<details>
<summary><strong>트레이, 프로그램 종료, 아이콘과 글꼴</strong></summary>

- 기본적으로 창을 닫으면 시스템 트레이에서 계속 녹화합니다. 아이콘으로 창을 다시 열거나 **종료**할 수 있습니다. 앱 설정에서 이 동작을 끌 수 있으며 트레이가 없는 환경에서는 창 닫기로 종료합니다. 같은 프로젝트의 CLI/GUI 중복 녹화와 설정 덮어쓰기 충돌을 방지합니다.
- **녹화 설정 → 프로그램 완전 종료**는 녹화 파일 정리를 기다린 뒤 트레이까지 종료합니다.
- 프로그램 아이콘은 창·작업표시줄·트레이에서 동일하게 사용합니다. Windows에서 `chzzk_gui.vbs`를 실행하면 설치 폴더에 아이콘이 적용된 **`Chzzk Rekoda.lnk`** 바로가기가 생성됩니다. Linux는 GUI 실행 시 사용자 앱 목록에 아이콘과 실행 항목을 등록합니다.
- GUI는 `font/02_NotoSansCJK-TTF-VF/Variable/OTC/NotoSansCJK-VF.ttf.ttc`를 사용하며 언어별 KR/JP/SC/TC 글꼴을 선택합니다. Windows는 DirectWrite와 모니터별 DPI를 사용합니다. 배포 폴더에 `LICENSE`를 함께 제공합니다.

</details>

<details>
<summary><strong>KDE Wayland에서 Fcitx 5 사용하기</strong></summary>

KDE Wayland에서 Fcitx 5를 사용하려면 **시스템 설정 → 가상 키보드 → Fcitx 5**를 선택하세요. GUI는 `QT_IM_MODULE=fcitx`가 설정된 경우에도 KDE의 Wayland 입력 경로를 우선 사용합니다. 변경 후 GUI를 다시 시작하세요.

</details>

---

<a id="installation"></a>

## 2. 설치하기

**[프로그램 ZIP 다운로드](https://github.com/munsy0227/Chzzk-Rekoda/archive/refs/heads/main.zip)** · **[GitHub 저장소](https://github.com/munsy0227/Chzzk-Rekoda)**

[Windows](#windows) · [macOS / Linux](#unix) · [FFmpeg](#ffmpeg) · [Fedora / RHEL](#fedora-rhel) · [RPM Fusion](#rpm-fusion)

사용하는 운영체제에 맞는 안내를 따르세요. 설치 도중 언어 선택 화면이 나타나면 먼저 원하는 언어를 고르세요. 설치할 때 [Rust 가속기](#rust)를 추가할 수도 있습니다.

<a id="windows"></a>

### 🪟 윈도우 (Windows) 사용자

#### 1단계 · 프로그램 다운로드

1. 위의 **프로그램 ZIP 다운로드**를 누르세요. GitHub 저장소에서 직접 받으려면 초록색 **[Code]** 버튼을 누르세요.
2. **[Code]** 메뉴를 열었다면 **[Download ZIP]** 버튼을 누르세요. ZIP 파일을 이미 받았다면 이 단계는 건너뛰세요.
3. 바탕화면처럼 찾기 쉬운 곳에 압축을 푸세요.

> Git을 사용할 수 있다면 저장소를 복제해도 됩니다.

#### 2단계 · 설치 프로그램 실행

1. 압축을 푼 폴더 안으로 들어갑니다.
2. `install.bat` 파일을 찾아 더블 클릭해서 실행하세요.
3. 검은 창이 열리면 필요한 파일이 자동으로 설치됩니다. 시간이 조금 걸릴 수 있으니 설치가 끝날 때까지 기다리세요.
4. 설치 마지막에 **GUI / CLI**를 선택하세요. GUI는 설치를 마치고 창을 열며, CLI는 기존 터미널 설정 메뉴를 시작합니다.

<a id="unix"></a>

### 🍎 맥(macOS) / 🐧 리눅스(Linux) 사용자

#### 1. 터미널 열기

- **Mac:** `Command` + `Space` 키를 누르고 "터미널"이라고 검색해서 실행하세요.
- **Linux:** 사용하시는 터미널 앱을 실행하세요.

아래 명령어들을 한 줄씩 복사해서 터미널에 붙여넣고 엔터(Enter)를 누르세요.

#### 2. 프로그램 다운로드

```bash
git clone https://github.com/munsy0227/Chzzk-Rekoda.git
cd Chzzk-Rekoda
```

<a id="ffmpeg"></a>

#### 3. FFmpeg 설치 (녹화에 꼭 필요해요)

사용 중인 운영체제에 해당하는 명령만 실행하세요.

**Mac 사용자 (Homebrew 필요)**

```bash
brew install ffmpeg
```

**Ubuntu/Debian 사용자**

```bash
sudo apt install ffmpeg -y
```

**Arch Linux 사용자**

```bash
sudo pacman -S ffmpeg uv
```

<a id="fedora-rhel"></a>

##### Fedora / RHEL / Rocky Linux / AlmaLinux

Fedora와 RHEL 계열에서는 기본 패키지 `ffmpeg-free`를 설치하거나, 필요한 코덱이 없다면 [RPM Fusion Free](#rpm-fusion)의 `ffmpeg`를 선택하세요. 두 패키지를 모두 설치할 필요는 없습니다.

**Fedora**

```bash
sudo dnf install ffmpeg-free
```

**Red Hat Enterprise Linux(RHEL) 9·10, Rocky Linux 9·10, AlmaLinux 9·10**

먼저 배포판에 맞게 [EPEL](https://docs.fedoraproject.org/en-US/epel/getting-started/)을 활성화하세요. 이미 설정했다면 마지막 설치 명령만 실행하세요.

<details>
<summary><strong>Red Hat에 등록된 RHEL에서 CodeReady Builder와 EPEL 활성화</strong></summary>

```bash
sudo subscription-manager repos --enable "codeready-builder-for-rhel-$(rpm -E %rhel)-$(arch)-rpms"
sudo dnf install "https://dl.fedoraproject.org/pub/epel/epel-release-latest-$(rpm -E %rhel).noarch.rpm"
```

</details>

<details>
<summary><strong>Rocky Linux 또는 AlmaLinux에서 CRB와 EPEL 활성화</strong></summary>

```bash
sudo dnf install dnf-plugins-core
sudo dnf config-manager --set-enabled crb
sudo dnf install epel-release
```

</details>

저장소를 설정했다면 다음 명령으로 FFmpeg를 설치하세요.

```bash
sudo dnf install ffmpeg-free
```

> Fedora와 EPEL의 [`ffmpeg-free`](https://packages.fedoraproject.org/pkgs/ffmpeg/ffmpeg-free/)는 지원하는 코덱이 제한됩니다. 변환이 필요하다면 `ffmpeg -encoders`와 `ffmpeg -decoders`로 필요한 코덱이 있는지 확인하세요.

<a id="rpm-fusion"></a>

<details>
<summary><strong>추가 코덱이 필요할 때 RPM Fusion Free 사용하기</strong></summary>

[RPM Fusion](https://rpmfusion.org/Configuration)은 외부 저장소입니다. 아래 명령은 FFmpeg에 필요한 **Free 저장소만** 추가합니다. RHEL, Rocky Linux, AlmaLinux에서는 위의 CRB 또는 CodeReady Builder와 EPEL 설정을 먼저 마치세요.

**1. 배포판에 맞는 저장소 하나만 추가하세요.**

Fedora

```bash
sudo dnf install "https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
```

RHEL / Rocky Linux / AlmaLinux (9, 10)

```bash
sudo dnf install "https://download1.rpmfusion.org/free/el/rpmfusion-free-release-$(rpm -E %rhel).noarch.rpm"
```

**2. `rpm -q ffmpeg-free`로 설치 여부를 확인한 뒤 아래 두 명령 중 하나만 실행하세요.**

`ffmpeg-free`가 없는 경우

```bash
sudo dnf install ffmpeg
```

이미 `ffmpeg-free`를 설치한 경우

> `--allowerasing`은 충돌하는 패키지를 삭제할 수 있습니다. DNF가 표시하는 삭제 목록에 필요한 프로그램이 있으면 승인하지 말고 취소하세요.

```bash
sudo dnf swap ffmpeg-free ffmpeg --allowerasing
```

</details>

##### 설치 확인

```bash
ffmpeg -version
ffprobe -version
```

#### 4. 설치 스크립트 실행

```bash
./install
```

실행 방식 선택에서 **1. GUI**를 선택하면 첫 설정 마법사로 이어집니다. **2. CLI**를 선택하면 터미널 설정 메뉴가 열립니다.

---

<a id="cli"></a>

## 3. CLI로 사용하기

터미널에서 사용하려면 설치할 때 **2. CLI**를 선택하세요. GUI와 CLI는 같은 `config.json`을 사용하므로 이미 등록한 채널은 다시 추가할 필요가 없습니다.

### 채널 추가하기

녹화하려는 스트리머의 채널을 먼저 등록하세요. 설치 후 설정 화면을 닫았다면 Windows에서는 `settings.bat`, macOS와 Linux에서는 `./settings`를 실행하세요.

1. **채널 추가 메뉴를 엽니다.** 키보드로 메뉴 번호를 입력하고 Enter를 누르세요.
   - `1` → Enter → **채널 설정 (Channel Settings)**
   - 다시 `1` → Enter → **채널 추가 (Add Channel)**
2. **채널을 찾는 방법을 선택합니다.**
   - **채널 이름으로 검색**을 선택하면 검색어를 입력한 뒤 이름과 ID가 함께 표시된 결과에서 채널을 고를 수 있습니다.
   - **채널 ID로 직접 추가**를 선택한 뒤 치지직 채널 URL 끝의 ID를 입력하세요. 공식 채널 이름을 자동으로 조회합니다.
3. **채널 이름과 ID를 확인합니다.** 이미 등록한 ID는 검색 결과에 표시되며 중복으로 추가할 수 없습니다. 이름이 같고 ID가 다른 채널을 등록한 적이 있다면 기존 ID도 표시되므로 두 채널을 구분할 수 있습니다.
4. **저장 경로를 정합니다.** 빈칸에서 Enter를 누르면 프로젝트 안에 공식 채널 이름으로 폴더를 만들고 그곳에 녹화 파일을 저장합니다. 다른 폴더 이름이나 경로를 직접 입력해도 됩니다.
5. **등록을 확정합니다.** 표시된 채널 이름, ID, 저장 경로가 맞으면 `Y`를 입력하세요.

### 설정 메뉴 한눈에 보기

| 메뉴 | 설정할 수 있는 항목 |
| --- | --- |
| **1. 채널 관리 → 4. 채널별 분할 · 화질** | 채널별 파일 분할과 화질 |
| **2. 녹화 · 화질** | 파일 형식, 분할, 해상도, FPS |
| **3. 인코딩** | H.264, HEVC, AV1 선택 |
| **4. 네이버 로그인** | 로그인 쿠키 가져오기 또는 직접 입력 |
| **5. 네트워크** | DoH |
| **6. 언어 · 로그** | 언어와 파일 로그 |
| `0` | 뒤로 가기 또는 종료 |

### 성인 인증이나 멤버십 인증이 필요한 방송

**4. 네이버 로그인**에서 다음 두 방법 중 하나로 쿠키(NID_AUT, NID_SES)를 설정하세요.

- **브라우저 로그인**을 선택하면 Chrome, Microsoft Edge 또는 Firefox의 새 창이 열립니다. 네이버에 직접 로그인해 쿠키를 가져오세요. 처음에는 호환 드라이버를 준비하기 위해 인터넷 연결이 필요할 수 있습니다.
- **수동 입력**을 선택하면 쿠키값을 직접 입력할 수 있습니다.

### 녹화 시작하기

**Windows**에서는 설치 폴더의 `chzzk_record.bat`을 더블 클릭하세요.

**macOS / Linux**에서는 터미널에서 다음 명령을 실행하세요.

```bash
./chzzk_record
```

검은 터미널 창에 글자가 표시되면 정상적으로 실행 중입니다.

> **터미널 창을 닫으면 녹화가 멈춥니다.** 녹화하는 동안 창을 열어 두세요. 최소화해도 됩니다.

---

<a id="rust"></a>

## 🦀 선택적 Rust 가속기

**Rust가 없어도 Python만으로 녹화할 수 있습니다.** 처음 설치할 때 Rust 도우미를 사용할지 선택하세요.

- **`1` — Rust**를 선택하면 도우미와 Python 3.12 호환 확장을 설치합니다.
- **`2` — Python**을 선택하면 Rust 설치를 건너뜁니다. Rust 설치에 실패한 경우에도 Python으로 설치를 계속합니다.

기본값은 `2`입니다. 선택은 `native/.disabled`에 저장됩니다. 선택을 바꾸거나 설치를 다시 시도하려면 다음 명령을 실행하세요.

```bash
uv run python scripts/install_rust.py --language ko
```

### Rust가 처리하는 작업

| 작업 | 처리 방식 |
| --- | --- |
| 방송 상태 조회 | Rust 실행 파일이 HTTP로 방송 정보를 조회합니다. DoH를 켜면 Python이 조회합니다. |
| 조각 검사 | 확장이 TS 패킷의 동기 바이트와 fMP4 초기화·미디어 조각의 최상위 박스 경계를 검사합니다. 확장이 없거나 호환되지 않으면 Python이 검사합니다. |
| 연속성 보고서 | Rust 실행 파일이 256 KiB 이상인 보고서에서 지원되는 요약을 처리합니다. 도우미가 없거나 시간 초과, 오류, 미지원 데이터가 발생하면 Python이 요약합니다. |

Python은 계속해서 주기적인 조회 일정, 인증, 녹화, Streamlink/FFmpeg 실행과 DoH를 담당합니다. 손상된 조각은 기존 복구 절차로 보냅니다. CDN 선택, 누락 복구, 파일 분할과 종료는 기존 녹화기가 담당합니다.

### 운영체제별 자동 설치

이미 설치된 Rust는 재사용합니다. 설치 중 관리자 권한이나 Windows UAC 승인, macOS 명령행 도구 설치 확인이 필요할 수 있습니다.

| 운영체제 | 설치 프로그램이 하는 일 |
| --- | --- |
| Windows · macOS (x86_64/aarch64) | Rustup 설치 파일의 SHA-256을 확인하고 도구 모음과 빌드 의존성을 설치한 다음 네이티브 실행 파일을 빌드합니다. |
| Ubuntu · Debian | `apt-get install rustc cargo` |
| Fedora | `dnf install rust cargo` |
| Arch Linux | `pacman -S rust` (Cargo 포함) |

설치에 성공하면 실행 파일은 `native/bin`에 저장됩니다. 설치기는 `maturin`으로 Python 3.12 호환 확장도 빌드해 `native/bin`에 설치합니다.

- **Linux에서 Rust 버전이 너무 낮거나 빌드에 실패한 경우** 배포판 도구로 업데이트하거나 [수동 설치 안내](native/README.md)를 따르세요. 설치기는 Linux에서 Rustup으로 자동 전환하지 않습니다.
- **그 밖의 운영체제나 아키텍처**에서는 Rust를 자동 실행하지 않습니다. [native 사용 안내](native/README.md)의 수동 설치 절차를 따르세요.

### 방송 상태 조회 로그와 오류 처리

- **Rust로 조회 중** — 도우미가 시작되어 방송 상태를 조회하면 `Rust에서 방송 상태를 조회합니다.`가 표시됩니다.
- **시작할 때 도우미가 없는 경우** — 위 메시지 없이 Python으로 조회합니다.
- **실행 중 도우미를 사용할 수 없게 된 경우** — `Rust 상태 조회를 사용할 수 없어 Python으로 전환합니다.`가 표시되고 Python으로 전환합니다.
- **HTTP 3xx 리디렉션** — Rust 도우미를 비활성화하고 기존 Python 경로로 요청을 처리합니다.
- **일반 HTTP 4xx/5xx 또는 네트워크 오류** — 같은 조회 주기에 Python으로 다시 요청하지 않습니다.

<details>
<summary><strong>수동 빌드, 실행 파일 탐색과 장시간 테스트</strong></summary>

Rust stable과 Cargo를 준비한 뒤 저장소 루트에서 다음 명령으로 빌드하고 검사하세요.

```bash
cargo build --release --locked --manifest-path native/Cargo.toml
uv run python scripts/install_rust.py --build-media
cargo test --locked --manifest-path native/Cargo.toml
```

프로그램은 `native/target/release/chzzk-native`(Windows는 `chzzk-native.exe`) 또는 `native/bin`의 실행 파일을 찾습니다. `native/.disabled`가 없으면 기존에 직접 빌드한 도우미도 자동으로 찾습니다.

수동 빌드 후에는 이전 실행 파일이 우선 선택되지 않도록 다음 순서를 지키세요.

1. 새 실행 파일로 `native/bin`의 기존 파일을 덮어씁니다.
2. `native/.disabled`를 제거합니다.

GitHub Actions에서 장시간 테스트를 직접 실행하는 방법은 [native 사용 안내](native/README.md)를 참고하세요.

</details>

---

<a id="faq"></a>

## ❓ 자주 묻는 질문 (FAQ)

### 녹화된 파일은 어디에 있나요?

저장 경로를 따로 지정하지 않았다면, 프로젝트 안의 공식 채널 이름 폴더에 저장됩니다. GUI에서는 채널을 선택하고 **저장 폴더 열기**를 누르면 바로 열 수 있습니다.

### 프로그램을 끄려면 어떻게 하나요?

GUI는 **녹화 설정 → 프로그램 완전 종료**를 누르면 파일 정리 후 종료됩니다. 창 닫기는 기본적으로 트레이로 숨깁니다. CLI는 실행 중인 터미널에서 `Ctrl` + `C`를 누르세요.

### 오류가 발생하면 어디에 문의하나요?

[GitHub Issues](https://github.com/munsy0227/Chzzk-Rekoda/issues)에 증상을 남겨 주시면 도와드리겠습니다.

---

<a id="notices"></a>

## ⚖️ 면책사항 (Disclaimer) 및 주의사항

- 2026년 12월 23일 변경분부터 프로그램 전체를 [GNU GPL 버전 3](LICENSE)으로만 배포합니다(`GPL-3.0-only`).
- 이전에 MIT로 배포된 버전에는 MIT 라이선스가 계속 적용됩니다. 기존 코드의 [MIT 저작권 및 허가 고지](NOTICE-MIT)를 보존합니다.
- 제3자 구성 요소에는 각각의 라이선스가 적용됩니다. 함께 제공하는 Noto Sans CJK 글꼴은 [SIL Open Font License 1.1](font/02_NotoSansCJK-TTF-VF/LICENSE)을 따릅니다.
- 소프트웨어는 **"있는 그대로(AS IS)"** 제공되며, 프로그램 사용으로 인해 발생하는 모든 결과에 대한 법적 책임은 전적으로 **사용자 본인**에게 있습니다.
- **녹화한 영상은 사적인 용도 및 스트리머가 지정한 범위 외로는 무단으로 사용할 수 없으며, 영상 사용에 대한 모든 책임은 녹화한 사용자에 있습니다.**
- **동영상 전체를 업로드하는 행위(공개 또는 비공개 여부와 무관)는 저작권법 위반**으로, 저작권자가 소송을 제기할 수 있습니다.
- 딥페이크 방지를 위해, **AI 학습 자료로 사용하는 행위 역시 금지될 수 있습니다.**

### 📌 저작권 관련 예시 (라디유)

- 저작권은 라디유의 의사로 샌드박스 네트워크에 위임되었습니다.
- AI 학습 자료로 사용하는 행위 역시 저작권 침해입니다.
- 클립은 공식 팬 커뮤니티를 제외하고는 다른 곳에 올릴 수 없습니다. (공개 또는 비공개에 국한되지 않음)
- 가이드라인을 준수했다 해도 라디유 또는 샌드박스 네트워크 측의 판단으로 삭제될 수 있습니다.

### 🚫 비공식 프로젝트 안내

본 프로젝트와 기여자는 **네이버(NAVER)**, **치지직(CHZZK)** 또는 그 계열사 및 자회사와 어떠한 제휴, 권한 부여, 승인 또는 공식적인 연결 관계도 없음을 밝힙니다. 본 프로젝트는 편의를 제공할 목적으로 개발된 독립적이고 비영리적인 비공식 프로그램입니다.

### ™️ 상표권 안내

"치지직(CHZZK)", "네이버(NAVER)"라는 명칭을 포함하여 관련 명칭, 마크, 엠블럼 및 이미지는 해당 소유자의 등록 상표입니다. 이러한 상표의 사용은 식별 및 참조 목적으로만 사용되며, 상표권자와의 어떠한 연관성도 시사하지 않습니다. 본 프로젝트는 해당 상표권을 침해하거나 상표권자에게 피해를 줄 의도가 없음을 명시합니다.

### 📜 저작권 및 약관 준수

본 프로젝트는 스트리밍 영상, 오디오 또는 기타 제3자 콘텐츠의 소유권을 주장하지 않으며, 해당 콘텐츠에 대한 라이선스를 부여하지도 않습니다. 사용자는 관련 저작권법, 플랫폼 정책(치지직 이용약관 등), 현지 법령을 직접 확인하고 준수할 책임이 있으며, 본 프로젝트를 이용한 저장, 복제, 배포, 송신 또는 상업적 이용에 대한 책임은 전적으로 사용자에게 있습니다.
