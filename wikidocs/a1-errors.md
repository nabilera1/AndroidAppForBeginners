![오류 해결 3단계](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/debug-steps.png)

> 💡 **Logcat 으로 내 메시지 찍어 보기**
>
> 코드가 어디까지 실행됐는지 궁금하면 로그를 남겨 보세요.
> ```kotlin
> Log.d("MyApp", "count = $count")
> ```
> 아래쪽 **Logcat** 창 검색칸에 `tag:MyApp` 을 입력하면 내 메시지만 보여요.


## 빨간 글자 (코드 편집기)

| 증상 | 원인 | 해결 |
|---|---|---|
| `Unresolved reference: Text` | import 안 됨 | 커서를 올리고 `Alt+Enter` ▸ Import |
| `Unresolved reference: R` | 빌드 전이거나 리소스 이름 오류 | **Build ▸ Rebuild Project**. `res` 파일 이름에 대문자·띄어쓰기·한글이 있는지 확인 |
| `@Composable invocations can only happen from the context of a @Composable function` | 일반 함수나 `onClick` 람다 안에서 Composable을 부름 | `Text()` 등은 Composable 함수 안에서만. 클릭 시 화면을 바꾸려면 **상태를 바꾸세요** |
| `Val cannot be reassigned` | `val` 에 다시 값 넣음 | `var` 로 바꾸거나, 상태라면 `var x by remember { ... }` |
| `Type mismatch: inferred type is String but Int was expected` | 자료형이 다름 | `"10".toInt()`, `10.toString()` 으로 변환 |
| `by remember` 에 빨간 줄 | `getValue`/`setValue` import 누락 | `Alt+Enter` ▸ `import androidx.compose.runtime.getValue` / `setValue` |

## Gradle Sync / Build 오류

| 증상 | 해결 |
|---|---|
| Sync가 끝나지 않음 | 인터넷 확인 후 **File ▸ Sync Project with Gradle Files** 다시 실행. 학교·회사 망이면 방화벽 문제일 수 있어요 |
| `Could not find androidx...:x.y.z` | 버전 번호 오타. `libs.versions.toml` 의 버전 확인 |
| `Plugin [id: 'com.google.devtools.ksp'] was not found` | Project 수준 `build.gradle.kts` 에 `alias(libs.plugins.ksp) apply false` 추가 |
| `Serializer for class 'Xxx' is not found` | 앱 모듈에 `alias(libs.plugins.kotlin.serialization)` 플러그인 적용 + 클래스에 `@Serializable` |
| 경로 관련 이상한 오류 | 프로젝트 경로에 **한글·공백**이 있는지 확인 → 영어 경로로 옮기기 |
| 그래도 안 될 때 | **File ▸ Invalidate Caches... ▸ Invalidate and Restart** |

## 앱이 꺼져요 (실행 중 오류)

앱이 꺼지면 **Logcat** 에서 빨간색 `FATAL EXCEPTION` 을 찾고, 그 아래 `Caused by:` 줄과 **내 파일 이름이 나오는 첫 줄**(파란 링크)을 보세요.

| Logcat 메시지 | 원인 | 해결 |
|---|---|---|
| `NumberFormatException` | 빈 글자나 문자를 `toInt()` | `toIntOrNull() ?: 0` 사용 (10장) |
| `IndexOutOfBoundsException` | 리스트 범위를 벗어남 | 인덱스가 `size` 보다 작은지 확인 (13장 `next()`) |
| `NoSuchElementException` | `first { }` 에 맞는 것이 없음 | `firstOrNull { }` 로 바꾸고 null 처리 |
| `SecurityException: Permission denied (missing INTERNET permission?)` | 인터넷 권한 없음 | Manifest에 INTERNET 권한 (15장) |
| `UnknownHostException` | 인터넷 끊김 또는 주소 오타 | 에뮬레이터 인터넷 확인, `baseUrl` 확인 |
| `Cannot access database on the main thread` | Room을 코루틴 없이 호출 | DAO 함수에 `suspend` + `viewModelScope.launch` (14장) |
| `IllegalArgumentException: baseUrl must end in /` | Retrofit 주소 끝 `/` 누락 | `"https://api.open-meteo.com/"` |
| `Room cannot verify the data integrity` | Entity를 바꿨는데 version 그대로 | 공부 중이면 앱 삭제 후 재설치, 출시 앱이면 Migration |

## 에뮬레이터 문제

| 증상 | 해결 |
|---|---|
| 아주 느리거나 검은 화면 | Device Manager ▸ 기기 ▸ ⋮ ▸ **Cold Boot Now**. 가상화(하이퍼바이저) 켜기 (02장) |
| 인터넷이 안 됨 | 에뮬레이터 Wi-Fi 끄고 켜기, 컴퓨터 VPN 끄기 |
| 한글 입력이 안 됨 | 에뮬레이터 설정 ▸ 시스템 ▸ 언어 및 입력 ▸ 키보드에서 한국어 추가 |
| 기기 목록에 아무것도 없음 | Device Manager 에서 가상 기기 만들기 |

## 그래도 해결이 안 되면

1. 오류 메시지 **첫 줄 전체**를 복사해 검색해 보세요. 전 세계 개발자가 이미 겪은 문제일 가능성이 높아요.
2. 질문할 때는 **① 하려던 일 ② 오류 메시지 전체 ③ 관련 코드** 세 가지를 함께 보여 주세요.
3. AI 도우미에게 물을 때도 똑같아요. Android Studio 의 **Gemini** 창이나 다른 AI에 오류와 코드를 함께 붙여 넣고 "왜 이런 오류가 나는지 초보자에게 설명해 줘"라고 물어보세요. 단, **고쳐 준 코드를 이해하고 쓰는 습관**이 중요해요.
