# 03. 첫 앱 만들고 실행하기

<div class="goal-box" markdown>
**이번 장 목표**

- 새 프로젝트를 만들고 에뮬레이터에서 실행한다.
- 안드로이드 스튜디오 화면 구성을 익힌다.
- 글자를 바꾸고 미리보기(Preview)로 바로 확인한다.
</div>

## 새 프로젝트 만들기

![새 프로젝트 만들기 순서](images/new-project.svg)

1. 시작 화면에서 **New Project** (또는 **File ▸ New ▸ New Project...**)
2. *Phone and Tablet* 에서 **Empty Activity** 선택 → **Next**
3. 아래처럼 입력하고 **Finish**

| 항목 | 입력값 | 설명 |
|---|---|---|
| Name | `MyFirstApp` | 앱 이름 (나중에 바꿀 수 있어요) |
| Package name | `com.example.myfirstapp` | 앱의 고유 주소. 스토어에 올릴 땐 `com.내이름.앱이름`처럼 바꿔요 |
| Save location | `C:\AndroidProjects\MyFirstApp` | **영어 경로** |
| Minimum SDK | API 26 이상 | 이 버전 이상의 안드로이드에서 실행돼요 |
| Build configuration language | Kotlin DSL (build.gradle.kts) | 기본값 그대로 |

!!! warning "처음에는 기다림이 필요해요"
    Finish를 누르면 오른쪽 아래에 **Gradle Sync** 진행 막대가 나옵니다. 처음에는 필요한 파일을 내려받느라 **5~10분** 걸릴 수 있어요. 진행 막대가 사라질 때까지 기다린 뒤 다음 단계로 가세요.

## 화면 둘러보기

![안드로이드 스튜디오 화면](images/studio-layout.svg)

| 번호 | 이름 | 하는 일 |
|---|---|---|
| 1 | Project 창 | 프로젝트 파일 목록. 왼쪽 위가 **Android** 보기인지 확인하세요 |
| 2 | 편집기 | 코드를 쓰는 곳 |
| 3 | 미리보기 (Split / Design) | 코드가 그린 화면을 실행하지 않고 바로 보여 줘요 |
| 4 | 기기 선택 + ▶ Run | 어떤 기기에서 실행할지 고르고 실행 |
| 5 | Logcat · Build | 앱이 남긴 메시지와 오류를 보여 줘요 |

## ▶ 실행해 보기

1. 위쪽 기기 목록에서 02장에서 만든 가상 기기를 고릅니다.
2. 초록색 **▶ Run 'app'** 버튼 (단축키 ++shift+f10++, Mac은 ++ctrl+r++)
3. 에뮬레이터에 **Hello Android!** 가 보이면 성공! 🎉

## 자동으로 만들어진 코드 읽기

`app/kotlin+java/com.example.myfirstapp/MainActivity.kt` 를 열어 보세요. (조금 다를 수 있어요)

```kotlin title="MainActivity.kt"
class MainActivity : ComponentActivity() {          // (1)!
    override fun onCreate(savedInstanceState: Bundle?) {   // (2)!
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()                          // (3)!
        setContent {                                // (4)!
            MyFirstAppTheme {                       // (5)!
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    Greeting(
                        name = "Android",
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

@Composable                                         // (6)!
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Text(
        text = "Hello $name!",
        modifier = modifier
    )
}

@Preview(showBackground = true)                     // (7)!
@Composable
fun GreetingPreview() {
    MyFirstAppTheme {
        Greeting("Android")
    }
}
```

1. `MainActivity`는 앱의 **입구(창)** 예요. 앱 아이콘을 누르면 이 클래스가 실행됩니다.
2. `onCreate`는 창이 **처음 만들어질 때** 한 번 불리는 함수예요.
3. 화면을 상태바·내비게이션 바 아래까지 꽉 채워 그리게 해 줘요.
4. `setContent { }` 안에 쓴 Composable이 **화면에 그려집니다.**
5. 앱 전체에 색과 글꼴(테마)을 입혀 줘요. 16장에서 꾸며 봅니다.
6. `@Composable`이 붙은 함수 = **화면 블록**. 06장에서 자세히 배워요.
7. `@Preview`가 붙은 함수는 **미리보기 창**에 그려져요. 실행하지 않고도 화면을 확인할 수 있어요.

## 직접 바꿔 보기

`Greeting("Android")` 부분을 내 이름으로 바꾸고, 미리보기 창 위의 새로 고침(또는 자동 갱신)을 확인하세요.

```kotlin
Greeting(name = "민지")   // 미리보기와 setContent 두 곳 모두 바꿔 보세요
```

!!! tip "Live Edit"
    앱이 실행 중일 때 코드를 고치면 **다시 실행하지 않아도** 에뮬레이터 화면이 바뀌는 기능이에요. 대부분 기본으로 켜져 있어요. 안 바뀌면 ▶ 대신 **Apply Changes**(번개 모양) 버튼을 누르세요.

## 도전 과제

1. `"Hello $name!"` 을 `"안녕, $name! 반가워"` 로 바꿔 보세요.
2. `Greeting`을 두 번 불러서 두 줄이 나오게 해 보세요. (힌트: 겹쳐 보이면 07장의 `Column`이 해답이에요!)

## 확인 문제

1. 앱 화면을 실행하지 않고 편집기 옆에서 바로 보여 주는 기능은?
2. 앱 아이콘을 눌렀을 때 가장 먼저 실행되는 클래스의 이름은?

??? success "정답 보기"
    1. 미리보기(`@Preview`)
    2. `MainActivity`

👉 [04. 프로젝트 구조 둘러보기](04-project-structure.md)
