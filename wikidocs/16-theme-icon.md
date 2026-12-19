> 🎯 **이번 장 목표**
>
> - Material 3 테마의 색 역할(color role)을 이해하고 앱 색을 바꾼다.
> - 다크 모드와 다이내믹 컬러를 다룬다.
> - 나만의 앱 아이콘과 앱 이름을 정한다.

## 색에 역할 이름 붙이기

![Material 3 색 역할](https://raw.githubusercontent.com/nabilera1/AndroidAppForBeginners/main/docs/images/png/theme-colors.png)

버튼마다 `Color(0xFF006D3B)` 처럼 직접 색을 쓰면, 나중에 색을 바꿀 때 모든 곳을 고쳐야 하고 다크 모드에서도 어색해져요. 대신 **역할 이름**을 쓰세요.

```kotlin
Text("제목", color = MaterialTheme.colorScheme.primary)
Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.secondaryContainer)) { ... }
```

| 역할 | 쓰는 곳 |
|---|---|
| `primary` / `onPrimary` | 주요 버튼, 강조 / 그 위의 글자 |
| `primaryContainer` / `onPrimaryContainer` | 부드러운 강조 배경 (선택된 칩, 프로필 원) |
| `secondary`, `tertiary` | 보조 강조 |
| `surface` / `onSurface` | 카드·화면 배경 / 기본 글자 |
| `error` | 오류 메시지, 삭제 버튼 |

> 💡 **on○○ 규칙**
>
> `onPrimary` 는 "primary 색 **위에** 올라가는 글자색" 이에요. 짝을 맞춰 쓰면 글자가 항상 잘 보여요.


## 내 색으로 바꾸기

### 방법 1: Material Theme Builder (추천)

1. 웹 브라우저에서 **Material Theme Builder** (<https://material-foundation.github.io/material-theme-builder/>) 접속
2. 왼쪽에서 **Primary 색 하나**만 고르면 나머지 색이 자동으로 어울리게 만들어져요.
3. 오른쪽 위 **Export ▸ Jetpack Compose (Theme.kt)** 로 내려받기
4. 받은 `Color.kt`, `Theme.kt` 내용을 내 프로젝트의 `ui/theme` 폴더 파일에 덮어쓰기 (맨 위 `package` 줄은 내 프로젝트 것으로 유지!)

### 방법 2: 직접 고치기

📄 `ui/theme/Color.kt`

```kotlin
val Green40 = Color(0xFF006D3B)
val Green80 = Color(0xFF7ADA9C)
```

📄 `ui/theme/Theme.kt`

```kotlin
private val LightColorScheme = lightColorScheme(
    primary = Green40,
    // secondary = ..., tertiary = ...
)
private val DarkColorScheme = darkColorScheme(
    primary = Green80,
)
```

## 다크 모드와 다이내믹 컬러

`Theme.kt` 를 열면 이런 코드가 있어요.

```kotlin
@Composable
fun MyAppTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),   // 휴대폰이 다크 모드면 true
    dynamicColor: Boolean = true,                 // 안드로이드 12+ 배경화면 색 따라가기
    content: @Composable () -> Unit
) { ... }
```

- **다이내믹 컬러**가 켜져 있으면 휴대폰 배경화면 색에 맞춰 앱 색이 바뀌어요. 그래서 **내가 정한 색이 안 보일 수 있어요!**
- 브랜드 색을 꼭 지키고 싶다면 `dynamicColor: Boolean = false` 로 바꾸세요.

## 글꼴 바꾸기

1. 글꼴 파일(`.ttf`)을 `res/font` 폴더에 넣어요. (폴더가 없으면 `res` 우클릭 ▸ **New ▸ Android Resource Directory** ▸ Resource type: *font*) 파일 이름은 영어 소문자로! 예: `nanum_square_round.ttf`
2. `Type.kt` 에서 적용해요.

📄 `ui/theme/Type.kt`

```kotlin
val Nanum = FontFamily(Font(R.font.nanum_square_round))

val Typography = Typography(
    bodyLarge = TextStyle(fontFamily = Nanum, fontSize = 16.sp),
    titleLarge = TextStyle(fontFamily = Nanum, fontWeight = FontWeight.Bold, fontSize = 22.sp),
    headlineMedium = TextStyle(fontFamily = Nanum, fontWeight = FontWeight.Bold, fontSize = 28.sp)
)
```

> ⚠️ **글꼴 라이선스**
>
> 앱에 넣는 글꼴은 **상업적 사용·임베딩이 허용**된 것을 쓰세요. 네이버 나눔글꼴, 구글 Noto Sans KR 등은 무료로 쓸 수 있어요.


## 앱 아이콘 만들기

1. Project 창에서 `res` 우클릭 ▸ **New ▸ Image Asset**
2. Icon type: **Launcher Icons (Adaptive and Legacy)**
3. **Foreground Layer**: *Image* 로 내 그림을 고르거나, *Clip art* / *Text* 로 간단히 만들기
4. **Background Layer**: 배경색 고르기
5. **Options** 탭의 *Monochrome* 레이어도 켜 두면 안드로이드 13+ 의 **테마 아이콘**에도 예쁘게 나와요.
6. **Next ▸ Finish** → 다시 실행하면 홈 화면 아이콘이 바뀌어요.

> ℹ️ **적응형(Adaptive) 아이콘**
>
> 휴대폰 제조사마다 아이콘 모양(동그라미, 둥근 네모 등)이 달라요. 적응형 아이콘은 **앞 그림 + 배경** 두 겹으로 되어 있어서 어떤 모양으로 잘려도 자연스러워요. 중요한 그림은 가운데 **안전 영역(원)** 안에 두세요.


## 앱 이름 바꾸기

📄 `res/values/strings.xml`

```xml
<string name="app_name">나의 할 일</string>
```

## 실전 체크리스트

- [ ] 색은 `MaterialTheme.colorScheme.○○` 로 썼다
- [ ] 다크 모드 미리보기(`uiMode = UI_MODE_NIGHT_YES`)를 확인했다
- [ ] 큰 글씨(`fontScale = 1.5f`)에서도 글자가 잘리지 않는다
- [ ] 이미지와 아이콘 버튼에 `contentDescription` 을 넣었다 (화면 낭독기 사용자 배려)
- [ ] 앱 아이콘과 앱 이름을 정했다

👉 [17. 내 폰에 설치하고 배포하기](https://wikidocs.net/519912)
