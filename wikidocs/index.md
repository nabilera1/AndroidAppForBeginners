![표지](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/cover.png)

코딩을 한 번도 해 보지 않았어도 괜찮아요. 이 책은 **안드로이드 스튜디오를 설치하는 것부터 시작해서, 인터넷에서 날씨를 받아오고 데이터를 저장하는 앱까지** 한 걸음씩 함께 만들어 갑니다.

## 이 책으로 만들 앱 8개

| 실습 | 만들 앱 | 배우는 핵심 기술 | 실전에서 쓰이는 곳 | 코드 |
|---|---|---|---|---|
| 1 | [카운터](https://wikidocs.net/519903) | 상태(State), 버튼 클릭 | 좋아요 수, 장바구니 수량 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/08-counter.zip) |
| 2 | [나의 명함](https://wikidocs.net/519904) | Column · Row · Box 레이아웃, 이미지 | 프로필 화면, 소개 페이지 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/09-business-card.zip) |
| 3 | [팁 계산기](https://wikidocs.net/519905) | 텍스트 입력, 숫자 계산, 스위치 | 회원가입 폼, 계산기, 설정 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/10-tip-calculator.zip) |
| 4 | [여행지 목록](https://wikidocs.net/519906) | LazyColumn, data class | 쇼핑 목록, 채팅 목록, 피드 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/11-list.zip) |
| 5 | [화면 이동](https://wikidocs.net/519907) | Navigation, 값 전달 | 목록 → 상세 화면 (거의 모든 앱) | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/12-navigation.zip) |
| 6 | [수도 퀴즈](https://wikidocs.net/519908) | ViewModel, StateFlow | 게임, 설문, 화면 회전 대응 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/13-viewmodel-quiz.zip) |
| 7 | [할 일 목록](https://wikidocs.net/519909) | Room 데이터베이스, Flow | 메모, 가계부, 일기장 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/14-room-todo.zip) |
| 8 | [오늘의 날씨](https://wikidocs.net/519910) | Retrofit, 코루틴, JSON | 뉴스, 지도, 모든 서버 연동 앱 | [zip](https://nabilera1.github.io/AndroidAppForBeginners/downloads/15-network-weather.zip) |

![카운터](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/phone-counter.png)
![퀴즈](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/phone-quiz.png)
![할 일](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/phone-todo.png)
![날씨](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/phone-weather.png)


## 학습 로드맵

![학습 로드맵](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/roadmap.png)

## 이 책의 약속

- **최신 방식만** 배웁니다. 구글이 지금 공식으로 권장하는 **Kotlin + Jetpack Compose**를 사용해요. (옛날 XML 레이아웃 방식은 다루지 않습니다.)
- **그림으로 먼저** 이해합니다. 모든 장에 개념 그림과 완성 화면 그림이 있어요.
- **따라 치면 반드시 돌아가는 코드**를 제공합니다. 각 장 끝에 전체 코드가 있어요.
- **실전에서 많이 쓰는 패턴**을 기준으로 골랐습니다. 이 책의 8개 앱을 조합하면 대부분의 앱 구조를 만들 수 있어요.

## 책 밖에서 도와주는 것

- [레이아웃 실험실](https://nabilera1.github.io/AndroidAppForBeginners/playground/): 정렬과 Modifier 순서를 눌러서 바꾸며 결과와 코드를 함께 봐요. 설치가 끝나기 전에도 할 수 있어요.
- [Kotlin 연습 문제 14](https://nabilera1.github.io/AndroidAppForBeginners/a5-kotlin-drill/): 앱에서 실제로 쓰는 문법만 골라 풀어요.
- [화면 부품 모음 12](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/): 하단 탭, 대화상자, 검색창, 날짜 고르기를 골라 붙여요.
- [나만의 앱 기획하기](https://nabilera1.github.io/AndroidAppForBeginners/18-my-app/): 8개 앱을 다 만든 뒤, 빈 종이에서 내 앱을 시작하는 방법이에요.

## 각 장은 이렇게 구성돼요

> 📋 **한 장의 흐름**
>
> 1. **이번 장 목표**: 무엇을 만들고 무엇을 배우는지
> 2. **완성 화면**: 먼저 결과를 그림으로 보기
> 3. **개념 이해**: 비유와 그림으로 설명
> 4. **따라 만들기**: 단계별로 코드 추가
> 5. **전체 코드**: 복사해서 붙여 넣을 수 있는 완성본
> 6. **실전 팁 · 도전 과제 · 확인 문제**


## 준비물

- 컴퓨터: Windows 10/11(64비트), macOS, Linux 중 하나. **메모리 16GB 이상 권장** (8GB도 되지만 에뮬레이터가 느릴 수 있어요)
- 저장 공간: 20GB 이상 여유
- 안드로이드 휴대폰 (없어도 됩니다. 컴퓨터 속 가상 휴대폰 '에뮬레이터'를 써요)

> 💡 **기준 버전**
>
> 이 책은 **Android Studio Rabbit (2026.2)**, Kotlin 2.x, Compose Material 3를 기준으로 썼습니다. 메뉴 이름이 조금 달라도 같은 기능을 찾으면 됩니다. 라이브러리 버전에 노란 밑줄이 보이면 마우스를 올리고 **"Change to ..."** 를 눌러 최신 버전으로 바꿔도 괜찮아요.


준비됐나요? [01. 앱은 어떻게 만들어질까?](https://wikidocs.net/519896)부터 시작해요!

## 저자 연락처

김동균(nabilera1@naver.com)<br>
웹사이트 : [teacher.wikidocs.net](https://teacher.wikidocs.net/)<br>
블로그 : [blog.naver.com/nabilera1](https://blog.naver.com/nabilera1)
