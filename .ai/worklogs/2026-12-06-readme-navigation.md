# 2026-12-06 README 가독성 및 Fedora·RHEL 계열 설치 안내

## 요청과 변경

- 기존 내용을 유지하면서 루트 README 한국어·영어·일본어·중국어 간체·번체판 전체를 정리했다. 상단 GUI·CLI 이미지, 소개와 기여 문구, 두 Android 튜토리얼, 기존 링크와 명령, 하단 고지를 보존했다.
- 바로가기와 GUI 첫 설정·로그인 단계를 정리했다. 긴 기능 목록은 주제별로 나누고 CLI 설정과 Rust 역할·설치 환경은 표로 정리했다. FAQ는 각 질문을 소제목으로 바꿨다.
- 추가 요청에 따라 Fedora, 등록된 RHEL 9·10, Rocky Linux·AlmaLinux 9·10에서 FFmpeg를 설치하는 방법을 추가했다. EPEL 준비와 선택형 RPM Fusion Free 절차를 분리했다. 신규 설치와 기존 패키지 교체는 둘 중 하나만 실행하며, 교체 시 삭제 예정 목록을 검토하도록 안내했다.

## 근거와 검증

- [Fedora 패키지와 코덱 제한](https://packages.fedoraproject.org/pkgs/ffmpeg/ffmpeg-free/), [Red Hat EPEL 안내](https://www.redhat.com/en/blog/install-epel-linux), [Rocky Linux 저장소](https://docs.rockylinux.org/teams/rel_eng/repo/), [AlmaLinux 저장소](https://wiki.almalinux.org/documentation/after-installation-guide.html)를 참고했다.
- RPM Fusion 설정 위키는 자동 접근이 제한돼 [Fedora](https://download1.rpmfusion.org/free/fedora/)와 [Enterprise Linux](https://download1.rpmfusion.org/free/el/) 배포 목록, Fedora 43·44와 EL 9·10의 x86_64 FFmpeg 패키지 및 [DNF 교체 명령](https://dnf5.readthedocs.io/en/latest/commands/swap.8.html)을 대조했다.
- 다섯 문서를 Markdown으로 변환해 기존 링크·이미지·명령과 상세 기능 문장, 고지를 대조했다. 언어별 코드 블록 18개에 대해 Bash 구문 검사를 통과했다. 로컬 Qt WebEngine에서 문서마다 폭 390px와 1120px로 검사했다. 영어판의 긴 채널 ID를 표에서 분리한 뒤 두 폭 모두 이미지 2개, 내부 앵커 12개, 펼침 11개, 표 7개를 확인했다. 본문과 표에 가로 넘침이 없었다.
- GitHub 게시 화면, 실제 배포판의 저장소 추가 및 패키지 설치는 검증하지 않았다. 실행 코드와 사용자 환경은 변경하지 않았고 커밋·푸시도 하지 않았다.
