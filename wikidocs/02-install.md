> 🎯 **이번 장 목표**
>
> - 안드로이드 스튜디오를 설치하고 첫 실행 설정을 마친다.
> - 컴퓨터 속 가상 휴대폰(에뮬레이터)을 만든다.

![설치 4단계](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/install-steps.png)

## 1단계: 내려받기

1. 웹 브라우저에서 **<https://developer.android.com/studio>** 에 접속합니다.
2. 초록색 **Download Android Studio** 버튼을 누릅니다.
3. 약관에 동의(체크)하고 다운로드합니다. 파일이 1GB가 넘어서 시간이 조금 걸려요.

> ⚠️ **설치 경로에 한글을 넣지 마세요**
>
> Windows 사용자 이름이 한글(예: `C:\Users\김민지`)이면 오류가 날 수 있어요. 설치 경로와 나중에 만들 프로젝트 폴더는 **영어와 숫자로만** 된 곳(예: `C:\AndroidProjects`)을 쓰세요.


## 2단계: 설치 마법사

**▶ Windows**


1. 내려받은 `android-studio-....exe` 실행
2. **Next** → 구성 요소에서 *Android Virtual Device* 체크 유지 → **Next**
3. 설치 위치는 기본값 그대로 → **Install** → **Finish**


**▶ macOS**


1. 내려받은 `.dmg` 파일 열기
2. Android Studio 아이콘을 **Applications** 폴더로 끌어다 놓기
3. 응용 프로그램에서 Android Studio 실행 (처음엔 "인터넷에서 받은 앱" 경고 → **열기**)

> 📝 **참고**
>
> Apple 실리콘(M1~M4) Mac은 **Mac with Apple chip** 버전을 받아야 에뮬레이터가 빨라요.



## 3단계: 첫 실행과 SDK 받기

처음 실행하면 **Setup Wizard(설정 마법사)** 가 나옵니다.

1. *Import settings*: **Do not import settings** 선택
2. 사용 통계 전송 여부: 원하는 대로
3. Install Type: **Standard** 선택 (초보자에게 가장 좋아요)
4. 테마: 어두운 *Dark* / 밝은 *Light* 중 고르기
5. 라이선스 화면: 왼쪽 목록의 항목마다 **Accept** 를 눌러야 **Finish** 가 활성화돼요
6. SDK(안드로이드 개발 재료)를 내려받습니다. **10~30분** 걸릴 수 있으니 기다려 주세요.

> ℹ️ **SDK란?**
>
> Software Development Kit의 줄임말이에요. 안드로이드 버전별 부품, 빌드 도구, 에뮬레이터 이미지가 들어 있는 **개발 재료 상자**입니다.


## 4단계: 에뮬레이터(가상 휴대폰) 만들기

1. 시작 화면에서 **More Actions ▸ Virtual Device Manager** (프로젝트가 열려 있으면 오른쪽 세로 막대의 📱 **Device Manager**)
2. **+ (Create Virtual Device)** 클릭
3. *Phone* 탭에서 **Pixel** 시리즈 중 하나 선택 → **Next**
4. 시스템 이미지: 가장 위의 **최신 API (권장 표시)** 옆 ⬇ 다운로드 → 선택 → **Finish**
5. 목록에 생긴 기기의 ▶ 버튼을 누르면 가상 휴대폰이 켜집니다.

> 💡 **에뮬레이터가 너무 느리거나 안 켜질 때**
>
> - Windows: *Windows 기능 켜기/끄기*에서 **Windows 하이퍼바이저 플랫폼**을 켜고 재부팅하세요.
> - BIOS에서 가상화(Intel VT-x / AMD-V, SVM)가 꺼져 있으면 켜야 해요.
> - 메모리가 부족하면 진짜 휴대폰을 USB로 연결해서 쓰는 방법도 있어요. ([17장](https://wikidocs.net/519912) 참고)


## 한글이 깨지거나 글자가 너무 작을 때

**File ▸ Settings**(Mac은 **Android Studio ▸ Settings**) → *Editor ▸ Font* 에서 글꼴 크기를 16 정도로 키우면 눈이 편해요. 한글 주석이 보기 좋게 나오도록 **D2Coding** 같은 글꼴을 설치해 써도 좋습니다.

## 체크리스트

- [ ] 안드로이드 스튜디오가 실행된다
- [ ] SDK 다운로드가 끝났다
- [ ] 가상 기기를 만들고 ▶로 켜 보았다

모두 체크했다면 첫 앱을 만들 준비 완료! 👉 [03. 첫 앱 만들고 실행하기](https://wikidocs.net/519898)
