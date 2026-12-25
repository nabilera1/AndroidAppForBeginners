# 왕초보를 위한 안드로이드 스튜디오로 나만의 앱 만들기

[![학습 사이트 첫 화면](docs/images/site-preview.jpg)](https://nabilera1.github.io/AndroidAppForBeginners/)

코딩을 처음 하는 사람이 **Android Studio + Kotlin + Jetpack Compose** 로 설치부터 실전 앱 8개, 배포까지 따라 하는 학습 사이트입니다.

- 📖 **웹사이트**: <https://nabilera1.github.io/AndroidAppForBeginners/>
- 📚 **위키독스**: 같은 원고를 위키독스 책으로도 제공합니다.

첫 화면의 휴대폰에서 완성된 앱 8개를 먼저 눌러 볼 수 있고, 실습 장마다 전체 코드를 zip으로 내려받을 수 있습니다.

## 목차

| 부 | 장 |
|---|---|
| 1부 준비 | 01 앱은 어떻게 만들어질까? · 02 설치 · 03 첫 앱 실행 · 04 프로젝트 구조 |
| 2부 기초 | 05 Kotlin · 06 Compose 화면 · 07 레이아웃과 Modifier · 레이아웃 실험실 · 08 [실습 1] 카운터 |
| 3부 실전 앱 | 09 명함 · 10 팁 계산기 · 11 여행지 목록 · 12 화면 이동 · 13 ViewModel 퀴즈 · 14 Room 할 일 · 15 날씨 API |
| 4부 완성 | 16 테마와 아이콘 · 17 내 폰 설치와 배포 · 18 나만의 앱 기획하기 |
| 부록 | A 오류 해결 · B 용어 사전 · C 수업 활용(교사용) · D 화면 부품 모음 12 · E Kotlin 연습 문제 14 |

기준: Android Studio Rabbit (2026.2), Compose Material 3, Navigation 2.10, Lifecycle 2.11, Room 2.8, Retrofit 3.0

## 폴더 구조

```
docs/                 사이트 원고 (Markdown)
docs/javascripts/     첫 화면 휴대폰(phone.js), 레이아웃 실험실(playground.js)
docs/stylesheets/     색과 글꼴
overrides/            첫 화면 틀
docs/images/          그림 원본 (SVG) — tools/gen_figures.py 로 생성
docs/images/png/      위키독스·README용 PNG
tools/                그림 생성, 위키독스 변환 스크립트
tools/site_hooks.py   사이트를 만들 때 장마다 코드 zip 생성
mkdocs.yml            사이트 설정 (MkDocs Material)
.github/workflows/    main 에 push 하면 GitHub Pages 자동 배포
```

## 내 컴퓨터에서 미리 보기

```bash
pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000
```

## 코드 고치기

원고의 코드 상자가 원본입니다. 첫 줄이 `package com.example...`인 상자는 사이트를 만들 때 자동으로 그 장의 zip에 들어갑니다. 원고만 고치면 내려받기 파일도 함께 바뀝니다.

## 그림 다시 만들기

```bash
pip install cairosvg   # PNG 변환용 (한글 글꼴: 나눔글꼴 권장)
python3 tools/gen_figures.py docs/images
python3 tools/svg2png.py docs/images docs/images/png
```

## 위키독스용 원고 만들기

```bash
python3 tools/to_wikidocs.py docs wikidocs tools/wikidocs_page_ids.json
```

MkDocs 전용 문법(알림 상자, 탭, 코드 주석)을 위키독스에서 보이는 일반 마크다운으로 바꾸고, 그림 주소를 GitHub Pages의 PNG로 바꿉니다.

## 저자 연락처

김동균(nabilera1@naver.com)  
웹사이트 : [teacher.wikidocs.net](https://teacher.wikidocs.net/)  
블로그 : [blog.naver.com/nabilera1](https://blog.naver.com/nabilera1)
