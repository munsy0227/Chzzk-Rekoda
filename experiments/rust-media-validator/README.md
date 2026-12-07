# Rust 미디어 검사 비교

제품 코드의 [PyO3 확장](../../native/media/src/lib.rs)과 `hls_continuity.py`의 Python 검사를 직접 비교한다.
TS 동기 바이트와 fMP4 최상위 박스 경계를 검사한다. 실제 디코딩은 FFmpeg 통합 테스트에서 확인한다.

- `compare.py`는 고정 사례·생성 입력·파일의 성공 여부와 오류 메시지를 대조하고 호출 비용을 측정한다.
- `regression.py`는 임시 `sitecustomize`로 unittest와 자식 프로세스에 계측을 추가한다. Python 모드는 확장 사용을 끄고 Rust 모드는 로딩 여부를 확인한다. 이 실행기는 `resource`를 사용하는 Unix 전용이다.
- `native/media/Cargo.lock`은 확장의 Rust 의존성을 고정한다. 두 도구 모두 루트 프로젝트의 Python 환경을 사용한다.

## 실행

저장소 루트에서 Python 3.12, Rust/Cargo, uv 및 FFmpeg를 사용한다.
Rust를 끈 경우 먼저 `uv run python scripts/install_rust.py`에서 사용을 선택한다.
`--build-media`는 확장만 다시 빌드하고 기존 사용 설정을 유지한다.

```sh
uv sync --locked
uv run --no-sync python scripts/install_rust.py --build-media
uv run --no-sync python experiments/rust-media-validator/compare.py --random-cases 50000 --seconds 20 --output /tmp/chzzk-validator-benchmark.json
uv run --no-sync python experiments/rust-media-validator/regression.py --backend python --output /tmp/chzzk-validator-python-regression.json
uv run --no-sync python experiments/rust-media-validator/regression.py --backend rust --output /tmp/chzzk-validator-rust-regression.json
```

회귀 검사에는 로컬 HTTP 서버를 열 수 있는 환경이 필요하다.
`compare.py --fixtures DIR`로 `.ts`, `.m4s`, `.mp4` 파일을 추가할 수 있다.
초기화 파일은 `init.mp4`라는 이름을 사용한다. 파일은 메모리에 전부 읽으므로 짧은 조각을 넣는다.
기존 Python이 허용하는 구조를 비교하며 디코딩 가능성까지 보장하지 않는다.

실험에서 사용한 FFmpeg 표본은 다음처럼 생성했다. 새 임시 폴더에서 실행한다.

```sh
mkdir -p /tmp/chzzk-validator-fixtures
ffmpeg -hide_banner -loglevel error -f lavfi -i testsrc2=size=160x90:rate=30 -f lavfi -i sine=frequency=440:sample_rate=48000 -t 3 -c:v libx264 -threads 1 -preset ultrafast -g 30 -c:a aac -f mpegts /tmp/chzzk-validator-fixtures/sample.ts
ffmpeg -hide_banner -loglevel error -f lavfi -i testsrc2=size=160x90:rate=30 -f lavfi -i sine=frequency=440:sample_rate=48000 -t 3 -c:v libx264 -threads 1 -preset ultrafast -g 30 -c:a aac -f hls -hls_time 1 -hls_segment_type fmp4 -hls_fmp4_init_filename init.mp4 -hls_segment_filename /tmp/chzzk-validator-fixtures/segment-%d.m4s /tmp/chzzk-validator-fixtures/playlist.m3u8
```

이후 비교 명령에 `--fixtures /tmp/chzzk-validator-fixtures`를 추가한다.

벤치마크는 같은 바이트를 재사용하고 다섯 번의 측정 중앙값을 기록한다.
합성 TS는 188바이트부터 약 8MiB까지, fMP4는 init·큰 본문·작은 박스 다수로 구분한다.
함수 처리 속도와 회귀 검사 전체의 wall/CPU 시간은 서로 다른 지표다.
회귀 검사는 인위적 대기·실패·FFmpeg 인코딩을 포함하므로 실방송 성능 비교로 쓰지 않는다.

## 결과와 범위

측정 결과 및 판정은 [작업 기록](../../.ai/worklogs/2026-11-15-rust-adoption-review.md)에 보존한다.
기본 설치에 Rust를 필수로 넣거나 타 OS용 wheel을 배포하는 작업은 이 실험에 포함하지 않는다.
