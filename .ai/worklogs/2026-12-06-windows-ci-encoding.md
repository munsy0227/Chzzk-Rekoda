# 2026-12-06 Windows 네이티브 빌드 로그 인코딩

후속 요청에 따라 비교 기록과 README를 분리해 커밋하고, 설치기 수정까지 포함한 `codex/rust-features`에서 장시간 녹화 테스트를 실행한다. `.github/workflows/long-recording-test.yml`에서 `test_os=all`만 지정하고 기본 채널, 300분, Rust 설정을 유지한다. 실행 결과는 GitHub Actions의 해당 커밋에서 확인한다.

- 요청과 근거 — [Regression tests #25](https://github.com/munsy0227/Chzzk-Rekoda/actions/runs/47637094963)의 6개 작업 중 [Windows 네이티브 작업](https://github.com/munsy0227/Chzzk-Rekoda/actions/runs/47637094963/job/146042691384)만 실패했다. 커밋 `67fa6da`에서 Rust 테스트 12개와 실행 파일 빌드는 통과했다. `scripts/install_rust.py --build-media`의 `_command()`가 maturin 실행 전에 `_say()`로 한국어를 출력하다 CP1252에서 `UnicodeEncodeError`가 발생했다.
- 변경 — `scripts/install_rust.py`를 직접 실행하고 표준 출력이 터미널에 연결되지 않은 경우에만 UTF-8로 설정했다. 대화형 터미널과 모듈을 불러 쓰는 설치기에는 영향을 주지 않는다. `tests/test_rust_install.py`에 미디어 매니페스트가 없는 임시 복사본으로 실제 CLI의 오류 안내와 종료 코드를 검사하는 테스트를 추가했다.
- 재현 및 검증 — Linux에서 `PYTHONIOENCODING=cp1252:strict`로 수정 전 동일한 오류와 새 테스트 실패를 확인했다. 수정 후 임시 복사본에서 `uv run --no-sync python scripts/install_rust.py --build-media`로 오프라인 릴리스 빌드와 설치, UTF-8 출력, 기존 실행 파일과 새 확장 로드를 확인했다. `py_compile`과 `git diff --check`도 통과했다.
- 테스트 범위 — 샌드박스에서 녹화 CI의 모의 감시 테스트 1개가 시간 초과됐다. 샌드박스 밖에서 CP1252 조건으로 설치기 30개, 네이티브 34개, 녹화 CI 14개가 통과했다. GitHub 호스트 전용 2개는 건너뛰었다. 실제 Windows 러너에서 수정본을 확인하려면 후속 푸시 후 새 실행이 필요하다.
