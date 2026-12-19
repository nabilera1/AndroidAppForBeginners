# 04. 프로젝트 구조 둘러보기

<div class="goal-box" markdown>
**이번 장 목표**

- 프로젝트 안에서 꼭 알아야 할 5곳을 찾을 수 있다.
- 라이브러리(남이 만든 기능 묶음)를 추가하는 방법을 익힌다.
</div>

## 폴더가 너무 많아 보여도 걱정 마세요

![프로젝트 구조](images/project-tree.svg)

Project 창 왼쪽 위 보기 방식이 **Android** 로 되어 있는지 확인하세요. 이 보기에서는 자주 쓰는 파일만 깔끔하게 보여요.

| 번호 | 파일 · 폴더 | 언제 열어요? |
|---|---|---|
| ① | `AndroidManifest.xml` | 인터넷 권한 추가, 앱 이름·아이콘 설정 |
| ② | `MainActivity.kt` | **거의 항상!** 화면 코드를 씀 |
| ③ | `ui/theme/` | 앱 색상·글꼴 바꾸기 (16장) |
| ④ | `res/` | 그림(`drawable`), 앱 아이콘(`mipmap`), 글자(`values/strings.xml`) |
| ⑤ | `build.gradle.kts (Module :app)` | 라이브러리 추가, 앱 버전 올리기 |

## AndroidManifest.xml 엿보기

```xml title="app/manifests/AndroidManifest.xml"
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <!-- 15장에서 인터넷을 쓰려면 여기에 권한을 추가해요 -->
    <!-- <uses-permission android:name="android.permission.INTERNET" /> -->

    <application
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:theme="@style/Theme.MyFirstApp">
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```

- `android:label` → 홈 화면에 보이는 **앱 이름**. 실제 글자는 `res/values/strings.xml`의 `app_name`에 있어요.
- `LAUNCHER` → "이 Activity를 앱 아이콘을 눌렀을 때 시작해라"라는 뜻이에요.

## 라이브러리 추가하는 법 (중요!)

실전 앱은 혼자 모든 기능을 만들지 않아요. 구글과 다른 개발자가 만든 **라이브러리**를 가져다 씁니다. 요즘 프로젝트는 **버전 목록표(`libs.versions.toml`)** 와 **모듈 설정(`build.gradle.kts`)** 두 곳을 고쳐요.

```mermaid
flowchart LR
  A["libs.versions.toml<br/>(버전·이름 등록)"] --> B["app/build.gradle.kts<br/>(implementation 추가)"] --> C["🐘 Sync Now<br/>(다운로드)"] --> D["코드에서 import"]
```

예시: 12장에서 화면 이동 라이브러리를 추가할 때

```toml title="gradle/libs.versions.toml"
[versions]
# ...기존 내용 아래에 추가
navigationCompose = "2.10.2"

[libraries]
# ...기존 내용 아래에 추가
androidx-navigation-compose = { group = "androidx.navigation", name = "navigation-compose", version.ref = "navigationCompose" }
```

```kotlin title="app/build.gradle.kts"
dependencies {
    // ...기존 내용
    implementation(libs.androidx.navigation.compose)
}
```

파일을 고치면 위쪽에 **Sync Now** 가 나타나요. 꼭 눌러 주세요!

!!! tip "toml이 어렵다면"
    급할 때는 `build.gradle.kts`에 직접 써도 돼요.
    ```kotlin
    implementation("androidx.navigation:navigation-compose:2.10.2")
    ```
    그러면 안드로이드 스튜디오가 노란 밑줄로 "버전 목록표로 옮길까요?"라고 물어보는데, ++alt+enter++ 를 누르면 자동으로 옮겨 줘요.

## 자주 쓰는 단축키

| 기능 | Windows / Linux | macOS |
|---|---|---|
| 자동 import · 빠른 수정 | ++alt+enter++ | ++option+enter++ |
| 코드 자동 정렬 | ++ctrl+alt+l++ | ++cmd+option+l++ |
| 자동 완성 | ++ctrl+space++ | ++ctrl+space++ |
| 실행 | ++shift+f10++ | ++ctrl+r++ |
| 어디서나 검색 | ++shift++ 두 번 | ++shift++ 두 번 |

!!! tip "빨간 글자의 90%는 import 문제"
    `Text`, `Button` 등이 빨갛게 나오면 그 위에 커서를 놓고 ++alt+enter++ → **Import** 를 고르세요. 이 책의 코드를 붙여 넣은 뒤에도 같은 방법으로 해결돼요.

## 확인 문제

1. 인터넷 권한은 어느 파일에 추가할까요?
2. 라이브러리를 추가한 뒤 꼭 눌러야 하는 버튼은?

??? success "정답 보기"
    1. `AndroidManifest.xml`
    2. **Sync Now**

👉 [05. 앱 만들기에 필요한 Kotlin](05-kotlin-basics.md)
