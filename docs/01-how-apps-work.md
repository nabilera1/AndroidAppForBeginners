# 01. 앱은 어떻게 만들어질까?

<div class="goal-box" markdown>
**이번 장 목표**

- 안드로이드 앱이 만들어지는 전체 과정을 그림으로 이해한다.
- 안드로이드 스튜디오, Kotlin, Compose, Gradle이 각각 무슨 역할인지 안다.
</div>

## 앱 만들기는 요리와 비슷해요

| 요리 | 앱 만들기 | 이 책에서 쓰는 것 |
|---|---|---|
| 부엌 | 개발 도구(IDE) | **Android Studio** |
| 레시피를 쓰는 언어 | 프로그래밍 언어 | **Kotlin** |
| 접시에 예쁘게 담기 | 화면(UI) 만들기 | **Jetpack Compose** |
| 요리 과정을 알아서 해 주는 조수 | 빌드 도구 | **Gradle** |
| 완성된 요리 | 설치 파일 | **APK / AAB** |

## 코드가 앱이 되는 과정

![빌드 과정](images/build-flow.svg)

1. 우리는 **Kotlin 코드**로 "화면에 무엇을 보여 주고, 버튼을 누르면 무엇을 할지"를 씁니다.
2. 그림, 글자, 아이콘 같은 **리소스**를 함께 준비합니다.
3. ▶ 실행 버튼을 누르면 **Gradle**이 코드를 휴대폰이 이해하는 언어로 번역(컴파일)하고, 리소스와 함께 하나로 포장합니다.
4. 포장된 **APK** 파일이 에뮬레이터나 내 휴대폰에 설치되고 실행됩니다.

!!! info "APK와 AAB"
    - **APK**: 휴대폰에 바로 설치할 수 있는 파일. 개발 중에, 친구에게 줄 때 씁니다.
    - **AAB**: 구글 플레이 스토어에 올릴 때 쓰는 파일. 스토어가 각 휴대폰에 맞는 APK를 만들어 줍니다.

## 왜 Kotlin과 Compose일까?

- **Kotlin**은 2019년부터 구글이 안드로이드 공식 1순위 언어로 정한 언어예요. 짧고 읽기 쉬우며 실수를 줄여 줍니다.
- **Jetpack Compose**는 화면을 코드로 그리는 최신 방식이에요. 예전에는 XML이라는 별도 파일로 화면을 그리고 Kotlin 코드와 연결해야 했지만, Compose는 Kotlin만으로 화면을 만듭니다.

=== "Compose (이 책의 방식)"

    ```kotlin
    @Composable
    fun Greeting() {
        Text("안녕하세요!")   // 이 한 줄이 화면에 글자를 보여 줘요
    }
    ```

=== "옛날 XML 방식 (참고만)"

    ```xml
    <!-- activity_main.xml -->
    <TextView
        android:id="@+id/greeting"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="안녕하세요!" />
    ```
    그리고 Kotlin 코드에서 `findViewById`로 다시 찾아 연결해야 했어요.

## 안드로이드 앱의 4가지 재료 (맛보기)

지금은 이름만 들어 두세요. 책을 따라가면 자연스럽게 익숙해집니다.

| 이름 | 한 줄 설명 | 이 책에서 만나는 곳 |
|---|---|---|
| Activity | 앱의 '창'. 앱이 시작되는 입구 | 03장 `MainActivity` |
| Composable | 화면을 그리는 작은 함수 블록 | 06장부터 계속 |
| ViewModel | 화면이 쓰는 데이터를 보관하는 상자 | 13장 퀴즈 앱 |
| Manifest | 앱의 신분증 (이름, 아이콘, 권한) | 04장, 15장 |

## 확인 문제

1. 코드를 휴대폰이 이해하는 형태로 번역하고 포장해 주는 도구의 이름은?
2. 구글 플레이 스토어에 올릴 때 쓰는 파일 형식은?

??? success "정답 보기"
    1. Gradle (그래들)
    2. AAB (Android App Bundle)

다음 장에서는 안드로이드 스튜디오를 설치해 봅시다. 👉 [02. 안드로이드 스튜디오 설치하기](02-install.md)
