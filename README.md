# 왕초보를 위한 안드로이드 스튜디오로 나만의 앱 만들기

![표지](docs/images/png/cover.png)

코딩을 처음 하는 사람이 **Android Studio + Kotlin + Jetpack Compose** 로 설치부터 실전 앱 8개, 배포까지 따라 하는 학습 사이트입니다.

- 📖 **웹사이트**: <https://nabilera1.github.io/AndroidAppForBeginners/>
- 📚 **위키독스**: 같은 원고를 위키독스 책으로도 제공합니다.

## 목차

| 부 | 장 |
|---|---|
| 1부 준비 | 01 앱은 어떻게 만들어질까? · 02 설치 · 03 첫 앱 실행 · 04 프로젝트 구조 |
| 2부 기초 | 05 Kotlin · 06 Compose 화면 · 07 레이아웃과 Modifier · 08 [실습 1] 카운터 |
| 3부 실전 앱 | 09 명함 · 10 팁 계산기 · 11 여행지 목록 · 12 화면 이동 · 13 ViewModel 퀴즈 · 14 Room 할 일 · 15 날씨 API |
| 4부 완성 | 16 테마와 아이콘 · 17 내 폰 설치와 배포 |
| 부록 | A 오류 해결 · B 용어 사전 · C 수업 활용(교사용) |

기준: Android Studio Rabbit (2026.2), Compose Material 3, Navigation 2.10, Lifecycle 2.11, Room 2.8, Retrofit 3.0

## 폴더 구조

```
docs/                 사이트 원고 (Markdown)
docs/images/          그림 원본 (SVG) — tools/gen_figures.py 로 생성
docs/images/png/      위키독스·README용 PNG
tools/                그림 생성, 위키독스 변환 스크립트
mkdocs.yml            사이트 설정 (MkDocs Material)
.github/workflows/    main 에 push 하면 GitHub Pages 자동 배포
```

## 내 컴퓨터에서 미리 보기

```bash
pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000
```

## 그림 다시 만들기

```bash
pip install cairosvg   # PNG 변환용 (한글 글꼴: 나눔글꼴 권장)
python3 tools/gen_figures.py docs/images
python3 tools/svg2png.py docs/images docs/images/png
```

## 위키독스용 원고 만들기

```bash
python3 tools/to_wikidocs.py docs wikidocs_out
```

MkDocs 전용 문법(알림 상자, 탭, 코드 주석)을 위키독스에서 보이는 일반 마크다운으로 바꾸고, 그림 주소를 GitHub Pages의 PNG로 바꿉니다.

## 라이선스

글과 그림: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ko) · 예제 코드: 자유롭게 사용 가능 (MIT)
