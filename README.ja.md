<table>
  <tr>
    <td width="58%" align="center">
      <a href="assets/screenshots/gui-recording.jpg"><img src="assets/screenshots/gui-recording.jpg" alt="GUI · リボン操作と録画プレビュー" width="100%"></a>
      <br><strong>GUI · リボン操作と録画プレビュー</strong>
    </td>
    <td width="42%" align="center">
      <a href="assets/screenshots/cli-recording.jpg"><img src="assets/screenshots/cli-recording.jpg" alt="CLI · ターミナルで録画状況を確認" width="100%"></a>
      <br><strong>CLI · ターミナルで録画状況を確認</strong>
    </td>
  </tr>
</table>

<p align="center"><sub>画像をクリックすると原寸で表示できます。</sub></p>

# CHZZK Rekoda（Chzzk-Rekoda）

**言語:** [한국어](README.md) · [English](README.en.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [更新履歴](CHANGELOG.ja.md)

**[GUI を使う](#gui) · [録画機能](#features) · [インストール](#installation) · [CLI を使う](#cli) · [Rust](#rust) · [よくある質問](#faq) · [注意事項](#notices)**

Streamlink と FFmpeg を使用して作られた、Windows、macOS、Linux 対応の CHZZK 自動録画プログラムです。

また、パソコンに詳しくない方でも簡単に使える **CHZZK 自動録画プログラム**です。  
配信が始まると自動的に録画を開始し、配信が終了すると自動的に保存します。

新機能の追加、バグ修正、パフォーマンスの改善、ドキュメントの充実など、さまざまな貢献のための [Pull Request](https://github.com/munsy0227/Chzzk-Rekoda/pulls) を歓迎します。

**Android インストールガイド**

- [[チュートリアル] Android スマートフォンにプログラムをインストールする](https://github.com/munsy0227/Chzzk-Rekoda/discussions/17)
- [[TUTORIAL] How to Install Chzzk-Rekoda in Android Systems](https://github.com/munsy0227/Chzzk-Rekoda/discussions/18)

---

<a id="gui"></a>

## 1. GUI から始める

GUI にはデスクトップ環境と FFmpeg が必要です。 GUI は既存の CLI と同じ `config.json` を使用します。

### 初回設定

1. [以下のインストール手順](#installation)に従い、最後の選択画面で **1. GUI** を選んでください。インストール後にアプリが開きます。
2. GUI 初回起動時に、言語・チャンネル検索・保存先を設定するウィザードが表示されます。完了時に保存し、チャンネルは後から追加できます。**ヘルプ → 初期設定**から再度開けます。
3. **ホーム → 自動録画開始** を選びます。有効なチャンネルの配信開始を待ち、録画を開始します。後から **チャンネル追加** でチャンネルを追加できます。

### 次回から GUI を開く

| OS | 起動方法 |
| --- | --- |
| Windows | `chzzk_gui.vbs` をダブルクリック · CMD 画面は表示しません（`chzzk_gui.bat` も同じランチャーを使用） |
| Linux | `Chzzk-Rekoda.desktop` をダブルクリック · 求められた場合は実行を許可 |
| macOS | インストール先のターミナルで `./chzzk_gui` を実行 |

macOS/Linux では `./chzzk_gui` も利用できます。既存の CLI 環境に GUI を追加する場合や uv から直接起動する場合は、次のコマンドを使います。Qt は GUI の利用時だけ必要です。

```bash
uv run --extra gui chzzk_gui.py
```

### リボンで設定を変更する

| 操作 | メニュー |
| --- | --- |
| ファイル形式と分割間隔 | **録画設定 → 基本録画** |
| 解像度と FPS | **録画設定 → 画質** |
| H.264・HEVC・AV1 エンコード | **録画設定 → H.264 / HEVC / AV1** |
| チャンネル別の保存先・分割・画質 | **チャンネルを右クリック → チャンネル編集** |
| ログイン Cookie の取得 | **録画設定 → NAVER ログイン** |
| 言語・ログ・バックグラウンド動作 | **録画設定 → アプリ・バックグラウンド** |
| 録画ファイルを処理して終了 | **録画設定 → アプリを完全に終了** |

**設定を保存** で変更を反映します。項目にポインターを置くか、説明ボタン/F1 でヘルプを表示できます。

### NAVER ログインが必要な配信

1. **ログイン画面を開く**で CLI のブラウザーログイン手順を直接開始します。
2. ブラウザーでログインし、別の CLI 画面で Enter を押すと Cookie が GUI に戻ります。
3. **設定を保存**で適用します。

GUI の CMD 画面は表示せず、ログイン時だけ別の CLI 画面を開きます。

<a id="features"></a>

### 録画機能の詳細

<details>
<summary><strong>チャンネル管理と録画プレビュー</strong></summary>

- リボンからチャンネル名・ID による検索、追加・編集・登録解除、すべての録画設定を操作できます。設定にポインターを置くか F1・説明ボタンでヘルプを表示します。
- チャンネル名と状態の間に元の配信タイトルを表示します。右クリックで設定・登録解除・保存先・自動録画の有効化を操作できます。
- CHZZK のプロフィール画像をチャンネルアイコンに使用し、取得できない場合は名前の先頭文字を表示します。
- **選択したチャンネルの録画中ファイルから5秒ごとに画像を更新**します。音声は再生しません。データ不足や読取失敗時は案内を表示して再試行します。プレビューを無効にしても録画は続きます。
- 保存した録画設定は新しい録画タスクに適用されます。DNS とログファイル保存の変更は録画プロセスを停止して再起動すると反映されます。

</details>

<details>
<summary><strong>画質・コーデック・ファイル分割・元のタイトル</strong></summary>

- 提供される `144p`、`360p`、`480p`、`720p60`、`1080p60` を直接取得します。別の解像度はエンコードし、FPS のみ変更する場合は同じ解像度の映像を使います。
- 選択したコーデック、未選択なら H.264（WebM は VP9）で変換します。提供されない画質は近い上位画質または最高画質から変換します。
- H.264 は libx264/NVENC/QSV/AMF/VAAPI/VideoToolbox に対応し、HEVC・AV1 と1つだけ選択できます。ハードウェア失敗時は libx264 を試します。H.264+WebM は MKV に保存します。
- 分割間隔と画質は全体設定の継承またはチャンネル別指定ができます。分割をオフにしたチャンネルは1ファイルに保存します。
- 分割録画の容量は現在の録画で作成した全分割ファイルの実サイズの合計です。
- 長いファイル名を短縮しハッシュを付けた場合だけ、動画や各分割ファイルの隣に元のタイトルを UTF-8 `.txt` で保存します。短いタイトルでは TXT を作成しません。

</details>

<details>
<summary><strong>直近1時間から録画する</strong></summary>

- **録画設定 → 基本録画 → 直近1時間から録画**は既定でオフです。有効にすると実際に利用可能な直近最大1時間から開始し、チャンネル編集で継承・オン・オフを選択できます。
- 次の録画開始に適用し、自動再接続では過去の内容を繰り返しません。
- タイムマシンのボタンと CDN の保存範囲は異なる場合があり、10分のみ、または過去のセグメントがない場合もあります。利用できない過去の内容は案内し、現在位置から開始します。
- 同じ配信でも画質によってさかのぼれる時間が異なります。低画質で直近の数秒しか録画できない場合は、配信で利用できる 720p60 または 1080p60 を試してください。
- CLI では**録画・画質 → 6番**で全体設定を、**チャンネル管理 → 4番**でチャンネル別設定を変更できます。

</details>

<details>
<summary><strong>韓国 CDN・Akamai・LL-HLS と欠落の復旧</strong></summary>

- 既定では従来の韓国CDNで現在位置から録画します。APIからAkamaiが提供されなくても、既知の韓国CDNアドレスのパスと署名を維持してホストをAkamaiに置き換え、接続を確認します。
- 録画開始と並行して予備一覧、同じ画質・時刻・初期化・映像データを検証し、確認済みのデータのみ復旧に使用します。韓国のアドレスがない場合は、提供または検証されたAkamai経路で継続します。
- LL-HLSの部分セグメントを優先して受信し、元の完全なセグメント単位で組み立て、検証した後に一度だけ保存します。部分セグメントの欠落・破損や未対応の形式では完全なセグメントを使用します。新しい部分セグメントを待つサーバーの正常な待機は障害と判断しません。

**復旧順序は韓国の現在経路、韓国の過去一覧の同じ区間、Akamaiです。**

- 主リクエストが2秒遅れるか失敗すると韓国の予備経路を確認し、過去経路の最初の確認が2秒を超えるとAkamaiも試します。過去の検索は実際に利用可能な直近最大1時間で、過去から録画をやり直しません。
- 同じ出力停止の再試行とファイル切り替えは90秒の復旧期限を共有し、一時的に通信量が増える場合があります。
- 次のセグメントが不明でも最後に出力した位置を保持し、ファイル切り替え後に再確認します。期限後は検証済みの最も早い後続映像から継続し、実際に後続映像を出力した後にのみ欠落範囲を通知します。後続映像がなければ再開位置を保持して待機します。

</details>

<details>
<summary><strong>録画ログ・連続性レポート・GitHub Actions</strong></summary>

- GUI の録画が停止すると、停止コマンド、アプリ終了、通信接続のエラーなどの理由をログに区別して表示します。ファイルログが有効なら、設定ファイルの隣の `log.log` でも確認できます。
- 復旧・欠落メッセージ内のセグメント時刻は、ログ先頭と同じシステムのタイムゾーンで表示します。韓国標準時の場合は `+09:00` が付きます。

- `uv run chzzk_record.py --continuity-report continuity.jsonl` でURLやCookieを含まない連続性記録を追加保存できます。
- GitHub Actionsの海外録画テストは録画終了後に欠落・未確認の中断・重複を検査し、問題があれば失敗としてイベント記録と集計JSONを保存します。
- 5分ごとの分割と古いテスト映像の削除はレポートを削除しません。韓国内の長時間録画は別のログで検証します。

GitHub Actions で **Long recording test** または **Codec smoke test → Run workflow** を開き、`channel_uuid` に録画するチャンネル UUID を入力できます。空欄の場合は従来のテストチャンネル `64a90ba95d1f9feb0a798a20bbf0f40c` を使用します。

| 項目 | 設定と結果 |
| --- | --- |
| OS | `test_os` は `linux`（既定）、`windows`、`macos`、`all` から選択し、GitHub が提供する各 OS の最新の安定版実行イメージを使用します。`all` は3つの OS で並列実行し、1つの OS が失敗しても他のテストを続けます。 |
| 録画時間 | 長時間録画は270～330分（既定300分）、各コーデックは5～20分（既定10分）です。 |
| 結果の保存 | ログ、連続性記録、集計 JSON、実際の OS と Python/FFmpeg のバージョンを OS 別のアーティファクトに7日間保存します。 |

</details>

<details>
<summary><strong>トレイ・終了操作・アイコン・フォント</strong></summary>

- 既定ではウィンドウを閉じてもシステムトレイで録画を続けます。アイコンから再表示や**終了**ができます。アプリ設定で無効にでき、トレイがない環境では閉じると終了します。CLI/GUI の重複録画と設定の上書き競合を防止します。
- **録画設定 → アプリを完全に終了**は録画ファイルの処理を待ってトレイも終了します。
- ウィンドウ・タスクバー・トレイで同じアプリアイコンを使用します。Windows で `chzzk_gui.vbs` を実行すると、インストール先にアイコン付きの **`Chzzk Rekoda.lnk`** ショートカットを作成します。Linux では GUI 起動時にユーザーのアプリメニューへアイコンとランチャーを登録します。
- GUI は `font/02_NotoSansCJK-TTF-VF/Variable/OTC/NotoSansCJK-VF.ttf.ttc` を使用し、言語に応じて KR/JP/SC/TC を選びます。Windows は DirectWrite とモニター別 DPI を使用します。配布フォルダーに `LICENSE` を同梱します。

</details>

<details>
<summary><strong>KDE Wayland で Fcitx 5 を使う</strong></summary>

KDE Wayland で Fcitx 5 を使う場合は、**システム設定 → 仮想キーボード → Fcitx 5**を選んでください。`QT_IM_MODULE=fcitx` が設定されていても、GUI は KDE の Wayland 入力を優先します。変更後は GUI を再起動してください。

</details>

---

<a id="installation"></a>

## 2. インストール

**[プログラムの ZIP をダウンロード](https://github.com/munsy0227/Chzzk-Rekoda/archive/refs/heads/main.zip)** · **[GitHub リポジトリ](https://github.com/munsy0227/Chzzk-Rekoda)**

[Windows](#windows) · [macOS / Linux](#unix) · [FFmpeg](#ffmpeg) · [Fedora / RHEL](#fedora-rhel) · [RPM Fusion](#rpm-fusion)

お使いの OS の手順に従ってください。インストール中に言語選択画面が表示されたら、先に使用する言語を選んでください。 インストーラーでは [Rust ヘルパー](#rust) の導入も選択できます。

<a id="windows"></a>

### Windows ユーザー

#### ステップ 1 · プログラムをダウンロード

1. 上の **プログラムの ZIP をダウンロード**を選ぶか、GitHub リポジトリで緑色の **[Code]** ボタンを押してください。
2. Code メニューを使った場合は **[Download ZIP]** を押してください。上の直接ダウンロードリンクを使った場合、この手順は不要です。
3. ダウンロードしたファイルを解凍してください。（見つけやすい「デスクトップ」などをおすすめします。）

> Git を使用できる場合はリポジトリをクローンしてもかまいません。

#### ステップ 2 · インストーラーを実行

1. 解凍したフォルダーに入ります。
2. `install.bat` ファイルを探してダブルクリックで実行してください。
3. 黒いウィンドウが表示され、必要なファイルが自動的にインストールされます。少し時間がかかる場合があるのでお待ちください。
4. インストールの最後に **GUI / CLI** を選択します。GUI はインストール後に画面を開き、CLI はターミナルの設定メニューを開始します。

<a id="unix"></a>

### macOS / Linux ユーザー

#### 1. ターミナルを開く

- **Mac:** `Command` + `Space` キーを押し、「ターミナル」と検索して実行してください。
- **Linux:** 使用しているターミナルアプリを実行してください。

以下のコマンドを 1 行ずつコピーしてターミナルに貼り付け、Enter を押してください。

#### 2. プログラムをダウンロード

```bash
git clone https://github.com/munsy0227/Chzzk-Rekoda.git
cd Chzzk-Rekoda
```

<a id="ffmpeg"></a>

#### 3. FFmpeg をインストール（録画に必須）

お使いの OS に該当するコマンドだけを実行してください。

**Mac ユーザー（Homebrew が必要）**

```bash
brew install ffmpeg
```

**Ubuntu/Debian ユーザー**

```bash
sudo apt install ffmpeg -y
```

**Arch Linux ユーザー**

```bash
sudo pacman -S ffmpeg uv
```

<a id="fedora-rhel"></a>

##### Fedora / RHEL / Rocky Linux / AlmaLinux

Fedora と RHEL 系では通常 `ffmpeg-free` を使います。必要なコーデックが含まれない場合は [RPM Fusion Free](#rpm-fusion) の `ffmpeg` を選んでください。両方をインストールする必要はありません。

**Fedora**

```bash
sudo dnf install ffmpeg-free
```

**Red Hat Enterprise Linux（RHEL）・Rocky Linux・AlmaLinux の 9 / 10**

まずディストリビューションに合わせて [EPEL](https://docs.fedoraproject.org/en-US/epel/getting-started/) を有効にします。設定済みの場合は最後のインストールコマンドだけを実行してください。

<details>
<summary><strong>登録済みの RHEL で CodeReady Builder と EPEL を有効にする</strong></summary>

```bash
sudo subscription-manager repos --enable "codeready-builder-for-rhel-$(rpm -E %rhel)-$(arch)-rpms"
sudo dnf install "https://dl.fedoraproject.org/pub/epel/epel-release-latest-$(rpm -E %rhel).noarch.rpm"
```

</details>

<details>
<summary><strong>Rocky Linux または AlmaLinux で CRB と EPEL を有効にする</strong></summary>

```bash
sudo dnf install dnf-plugins-core
sudo dnf config-manager --set-enabled crb
sudo dnf install epel-release
```

</details>

リポジトリ設定後に FFmpeg をインストール

```bash
sudo dnf install ffmpeg-free
```

> Fedora と EPEL の [`ffmpeg-free`](https://packages.fedoraproject.org/pkgs/ffmpeg/ffmpeg-free/) は対応コーデックが限られます。映像を変換する場合は `ffmpeg -encoders` と `ffmpeg -decoders` で必要なコーデックを確認してください。

<a id="rpm-fusion"></a>

<details>
<summary><strong>追加のコーデックが必要な場合は RPM Fusion Free を利用する</strong></summary>

[RPM Fusion](https://rpmfusion.org/Configuration) はサードパーティーのリポジトリです。ここでは FFmpeg に必要な **Free** のみを追加します。RHEL、Rocky Linux、AlmaLinux では、先に上記の手順で CodeReady Builder または CRB と EPEL を有効にしてください。

**1. お使いのディストリビューションに合うリポジトリだけを追加してください。**

Fedora

```bash
sudo dnf install "https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
```

RHEL / Rocky Linux / AlmaLinux (9, 10)

```bash
sudo dnf install "https://download1.rpmfusion.org/free/el/rpmfusion-free-release-$(rpm -E %rhel).noarch.rpm"
```

**2. `rpm -q ffmpeg-free` でインストール状況を確認し、次のいずれか一方を実行します。**

`ffmpeg-free` が未インストールの場合

```bash
sudo dnf install ffmpeg
```

`ffmpeg-free` がインストール済みの場合

> `--allowerasing` を指定すると、競合するパッケージが削除されることがあります。承認前に DNF の削除予定一覧を確認し、必要なアプリが含まれていたらキャンセルしてください。

```bash
sudo dnf swap ffmpeg-free ffmpeg --allowerasing
```

</details>

##### インストールの確認

```bash
ffmpeg -version
ffprobe -version
```

#### 4. インストールスクリプトを実行

```bash
./install
```

**1. GUI** を選ぶと初回設定ウィザードへ進みます。**2. CLI** を選ぶとターミナルの設定メニューが開きます。

---

<a id="cli"></a>

## 3. CLI を使う

ターミナルで使う場合は、インストール時に **2. CLI** を選んでください。GUI と CLI は `config.json` を共有するため、登録済みのチャンネルを追加し直す必要はありません。

### チャンネルを追加する

まず、録画したい配信者のチャンネルを登録します。インストール後に設定画面を閉じた場合は、Windows では `settings.bat`、macOS と Linux では `./settings` を実行してください。

1. **チャンネル追加メニューを開きます。** キーボードでメニュー番号を入力し、その都度 Enter を押します。
   - `1` → Enter → **Channel Settings（チャンネル設定）**
   - もう一度 `1` → Enter → **Add Channel（チャンネル追加）**
2. **チャンネルの検索方法を選びます。**
   - **チャンネル名で検索** を選んだら、検索語を入力し、名前と ID が表示された検索結果からチャンネルを選びます。
   - **チャンネル ID で直接追加** を選んだら、CHZZK チャンネル URL の末尾にある ID を入力します。公式チャンネル名を自動で取得します。
3. **チャンネル名と ID を確認します。** 登録済みの ID は検索結果に表示され、重複して追加できません。同じ名前で別の ID のチャンネルが登録済みの場合は、既存の ID も表示されるので区別できます。
4. **保存先を指定します。** 空欄のまま Enter を押すと、プロジェクト内に公式チャンネル名のフォルダーが作成され、そこに録画ファイルが保存されます。別のフォルダー名やパスを入力することもできます。
5. **登録を確定します。** 表示されたチャンネル名、ID、保存先が正しければ `Y` を入力してください。

### 設定メニュー一覧

| メニュー | 設定できる項目 |
| --- | --- |
| **1. チャンネル管理 → 4. チャンネル別の分割・画質** | チャンネルごとのファイル分割と画質 |
| **2. 録画・画質** | ファイル形式、分割、解像度、FPS |
| **3. エンコード** | H.264、HEVC、AV1 の選択 |
| **4. NAVER ログイン** | ログイン Cookie の取り込みまたは手動入力 |
| **5. ネットワーク** | DoH |
| **6. 言語・ログ** | 言語とファイルログ |
| `0` | 戻る、または終了する |

### 成人認証やメンバーシップ認証が必要な配信

**4. NAVER ログイン** で、次のいずれかの方法で Cookie（NID_AUT、NID_SES）を設定してください。

- **ブラウザログイン** を選ぶと、Chrome、Microsoft Edge、Firefox のいずれかで新しいウィンドウが開きます。そこで NAVER に直接ログインして Cookie を取り込みます。初回は互換ドライバーの準備にインターネット接続が必要な場合があります。
- **手動入力** では Cookie の値を直接入力できます。

### 録画を開始する

**Windows** では、インストール先のフォルダーにある `chzzk_record.bat` をダブルクリックしてください。

**macOS / Linux** では、ターミナルで次のコマンドを実行してください。

```bash
./chzzk_record
```

黒いターミナルウィンドウに文字が表示されれば、正常に動作しています。

> **ターミナルを閉じると録画が停止します。** 録画中は開いたままにしてください。最小化しても構いません。

---

<a id="rust"></a>

## 🦀 オプションの Rust ヘルパー

**Python だけでも録画できます。** 初回インストール時に Rust ヘルパーを導入するかどうかを選びます。

- **`1` — Rust** を選ぶと、ヘルパーと Python 3.12 対応の拡張機能をインストールします。
- **`2` — Python** を選ぶと、Python だけでインストールを続けます。Rust の導入に失敗した場合も同様です。

既定値は `2` です。選択は `native/.disabled` に保存されます。選択を変更する場合やインストールをやり直す場合は、次のコマンドを実行してください。

```bash
uv run python scripts/install_rust.py --language ja
```

### Rust が担当する処理

| 機能 | 処理内容 |
| --- | --- |
| 配信状況の確認 | Rust の実行ファイルが HTTP で配信情報を取得します。DoH が有効な場合は Python が取得します。 |
| 断片の検証 | 拡張機能が TS パケットの同期バイトと fMP4 の初期化・メディア断片の最上位ボックスの境界を検証します。拡張機能がない場合や互換性がない場合は Python が検証します。 |
| 連続性レポート | Rust の実行ファイルが、256 KiB 以上のレポートのうち対応するものを要約します。ヘルパーがない場合や、タイムアウト、エラー、未対応データがある場合は Python が要約します。 |

ポーリング、認証、録画、Streamlink/FFmpeg の実行、DoH の処理は引き続き Python が担当します。破損した断片は従来の復旧処理に渡します。CDN の選択、欠落した断片の復旧、ファイルの分割と終了処理は引き続き録画側が担当します。

### OS 別の自動インストール

インストール済みの Rust があれば再利用します。管理者権限、Windows の UAC 承認、macOS Command Line Tools のインストール確認が必要になる場合があります。

| OS | インストーラーの処理 |
| --- | --- |
| Windows・macOS（x86_64/aarch64） | Rustup インストーラーの SHA-256 を検証し、ツールチェーンとビルドに必要な依存関係を導入して、ネイティブバイナリをビルドします。 |
| Ubuntu・Debian | `apt-get install rustc cargo` |
| Fedora | `dnf install rust cargo` |
| Arch Linux | `pacman -S rust`（Cargo を含む） |

インストールに成功すると、実行ファイルは `native/bin` に配置されます。インストーラーは `maturin` で Python 3.12 対応の拡張機能もビルドし、`native/bin` に配置します。

- **Linux ディストリビューションの Rust が古すぎる場合やビルドに失敗した場合**は、ディストリビューションのツールで更新するか、[手動セットアップ手順](native/README.md)に従ってください。Linux では Rustup に自動で切り替わりません。
- **その他の OS やアーキテクチャ**では Rust を自動実行しません。[手動セットアップ手順](native/README.md)を参照してください。

### 配信状況の確認ログとエラー時の動作

- **Rust で確認中** — ヘルパーが起動して配信状況を照会すると、ログに `Rustで配信状況を確認します。` と表示されます。
- **起動時にヘルパーがない場合** — 上記のログは表示されず、Python で確認します。
- **起動後にヘルパーが利用できなくなった場合** — ログに `Rustでの状況確認を利用できないため、Pythonに切り替えます。` と表示され、Python に切り替わります。
- **HTTP 3xx リダイレクト** — Rust ヘルパーを無効にし、既存の Python のリクエスト経路で処理します。
- **通常の HTTP 4xx/5xx またはネットワークエラー** — 同じポーリング中に Python から再試行しません。

<details>
<summary><strong>手動ビルド、実行ファイルの検出、長時間テスト</strong></summary>

安定版の Rust と Cargo を用意し、リポジトリのルートで次のコマンドを実行してビルドと確認を行います。

```bash
cargo build --release --locked --manifest-path native/Cargo.toml
uv run python scripts/install_rust.py --build-media
cargo test --locked --manifest-path native/Cargo.toml
```

プログラムは `native/target/release/chzzk-native`（Windows では `chzzk-native.exe`）または `native/bin` 内の実行ファイルを探します。`native/.disabled` がなければ、手動でビルドした既存のヘルパーも自動検出します。

手動ビルド後は古い配布済みバイナリが優先されないように、次の順序で作業してください。

1. `native/bin` 内の既存の実行ファイルを新しいファイルで上書きします。
2. `native/.disabled` を削除します。

GitHub Actions で長時間テストを手動実行する方法は、[native ヘルパーの案内](native/README.md)を参照してください。

</details>

---

<a id="faq"></a>

## よくある質問（FAQ）

### 録画されたファイルはどこにありますか？

保存先を別途指定していなければ、プロジェクト内の公式チャンネル名フォルダーに保存されます。 GUI ではチャンネルを選び、**保存先を開く**で録画フォルダーを開けます。

### プログラムを終了するにはどうすればよいですか？

GUI では **録画設定 → アプリを完全に終了**を選ぶと、ファイルの処理後に終了します。ウィンドウを閉じる操作は既定ではトレイに隠します。CLI では実行中のターミナルで `Ctrl` + `C` を押してください。

### エラーはどこに報告すればよいですか？

[Issues](https://github.com/munsy0227/Chzzk-Rekoda/issues) にアクセスして症状を知らせていただければ、サポートできます。

---

<a id="notices"></a>

## 免責事項および注意事項

- 2026年12月23日の変更分から、プログラム全体に [GNU GPL バージョン 3](LICENSE) のみを適用して配布します（`GPL-3.0-only`）。
- 以前に MIT ライセンスで配布したバージョンには、引き続き MIT ライセンスが適用されます。従来のコードの [MIT 著作権表示と許諾文](NOTICE-MIT)を保持しています。
- サードパーティ製のコンポーネントにはそれぞれのライセンスが適用されます。同梱の Noto Sans CJK フォントには [SIL Open Font License 1.1](font/02_NotoSansCJK-TTF-VF/LICENSE) が適用されます。
- ソフトウェアは **「現状のまま（AS IS）」** 提供され、プログラムの使用によって発生するすべての結果に対する法的責任は、全面的に **ユーザー本人** にあります。
- **録画した動画は、私的利用および配信者が指定した範囲を超えて無断で使用できません。動画使用に関するすべての責任は録画したユーザーにあります。**
- **動画全体をアップロードする行為（公開・非公開を問わず）は著作権法違反**であり、著作権者が訴訟を起こす可能性があります。
- Deepfake 防止のため、**AI 学習資料として使用する行為も禁止される場合があります。**

### 著作権関連の例（라디유）

- 著作権は 라디유 の意思により Sandbox Network に委任されています。
- AI 学習資料として使用する行為も著作権侵害です。
- クリップは公式ファンコミュニティを除き、他の場所にアップロードできません。（公開・非公開に限定されません。）
- ガイドラインを遵守していても、라디유 または Sandbox Network 側の判断により削除される場合があります。

### 非公式プロジェクトについて

本プロジェクトおよび貢献者は、**NAVER**、**CHZZK**、またはその関連会社・子会社と、いかなる提携、権限付与、承認、公式な関係もありません。本プロジェクトは利便性を提供する目的で開発された、独立した非営利の非公式プログラムです。

### 商標について

「CHZZK」「NAVER」という名称を含む関連名称、マーク、エンブレム、画像は、それぞれの所有者の登録商標です。これらの商標の使用は識別および参照目的に限られ、商標権者との関連性を示すものではありません。本プロジェクトは、当該商標権を侵害したり、商標権者に損害を与えたりする意図がないことを明示します。

### 著作権および利用規約の遵守

本プロジェクトは、ストリーミング動画、音声、その他の第三者コンテンツの所有権を主張せず、それらのコンテンツに対するライセンスも付与しません。ユーザーは関連する著作権法、プラットフォームポリシー（CHZZK 利用規約など）、現地法令を自ら確認し遵守する責任があります。本プロジェクトを利用した保存、複製、配布、送信、または商業利用に関する責任は、全面的にユーザーにあります。
