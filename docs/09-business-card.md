# 09. [실습 2] 나의 명함 앱

<div class="goal-box" markdown>
**이번 장 목표**

- 화면을 상자 단위로 나눠 설계하는 법을 익힌다.
- 그림 리소스와 벡터 아이콘을 넣는다.
- 작은 Composable을 조립해 한 화면을 완성한다.
</div>

## 완성 화면과 설계도

![명함 앱 설계도](images/card-layout.svg)

!!! success "실전 개발자의 첫 단계: 상자 그리기"
    코드를 치기 전에 종이에 화면을 그리고 **Column / Row 상자로 나눠** 보세요. 위 그림처럼 나누면 코드 구조가 그대로 보여요. 이 습관 하나로 레이아웃 실력이 크게 늘어요.

## 따라 만들기

### 1단계: 프로젝트와 리소스 준비

1. **Empty Activity** 로 `BusinessCard` 프로젝트를 만드세요.
2. 내 사진이나 로고를 `res/drawable` 에 `profile.png` 라는 이름으로 넣어요. (없으면 건너뛰어요. 기본 안드로이드 로고를 씁니다.)
3. 아이콘 3개 추가: `res` 우클릭 ▸ **New ▸ Vector Asset** ▸ *Clip art* 버튼 ▸ 검색해서 선택 ▸ 이름 입력 ▸ **Next ▸ Finish**

| 검색어 | 이름(Name) |
|---|---|
| `call` | `ic_call` |
| `share` | `ic_share` |
| `mail` | `ic_mail` |

### 2단계: 위쪽 (로고 + 이름 + 직함)

```kotlin
@Composable
fun ProfileHeader(name: String, title: String) {
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Image(
            painter = painterResource(R.drawable.ic_launcher_foreground), // profile.png 를 넣었다면 R.drawable.profile
            contentDescription = "프로필 사진",
            contentScale = ContentScale.Crop,
            modifier = Modifier
                .size(120.dp)
                .clip(CircleShape)
                .background(Color(0xFF3DDC84))
        )
        Spacer(Modifier.height(16.dp))
        Text(name, fontSize = 36.sp, fontWeight = FontWeight.Bold, color = Color.White)
        Text(title, fontSize = 16.sp, fontWeight = FontWeight.Bold, color = Color(0xFF3DDC84))
    }
}
```

### 3단계: 아래쪽 (연락처 한 줄을 재사용 블록으로)

```kotlin
@Composable
fun ContactRow(@DrawableRes icon: Int, text: String) {
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.padding(vertical = 6.dp)
    ) {
        Icon(
            painter = painterResource(icon),
            contentDescription = null,          // 옆에 글자가 있으니 설명 생략
            tint = Color(0xFF3DDC84)
        )
        Spacer(Modifier.width(16.dp))
        Text(text, color = Color.White)
    }
}
```

!!! info "`@DrawableRes` 는 뭐예요?"
    "이 정수는 아무 숫자가 아니라 `R.drawable.xxx` 여야 해" 라고 표시하는 꼬리표예요. 실수로 다른 값을 넣으면 안드로이드 스튜디오가 경고해 줘요.

### 4단계: 조립

```kotlin
@Composable
fun BusinessCard(modifier: Modifier = Modifier) {
    Column(
        modifier = modifier
            .fillMaxSize()
            .background(Color(0xFF073042))
            .padding(32.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Spacer(Modifier.weight(1f))          // 위쪽 빈 공간
        ProfileHeader(name = "김민지", title = "Android 개발자")
        Spacer(Modifier.weight(1f))          // 가운데 빈 공간
        Column {
            ContactRow(R.drawable.ic_call, "010-1234-5678")
            ContactRow(R.drawable.ic_share, "@minji_dev")
            ContactRow(R.drawable.ic_mail, "minji@example.com")
        }
        Spacer(Modifier.height(32.dp))
    }
}
```

`Spacer(Modifier.weight(1f))` 두 개가 남은 공간을 반씩 나눠 가져서, 프로필은 가운데에, 연락처는 아래쪽에 자리 잡아요.

### 5단계: setContent 연결

이번에는 배경을 끝까지 칠하고 싶어서 `Scaffold` 를 쓰지 않고, 시스템 바 영역만 피해 줍니다.

```kotlin
setContent {
    BusinessCardTheme {
        BusinessCard(modifier = Modifier.safeDrawingPadding())
    }
}
```

## 전체 코드

??? example "MainActivity.kt 전체"

    ```kotlin
    package com.example.businesscard

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import androidx.annotation.DrawableRes
    import androidx.compose.foundation.Image
    import androidx.compose.foundation.background
    import androidx.compose.foundation.layout.*
    import androidx.compose.foundation.shape.CircleShape
    import androidx.compose.material3.Icon
    import androidx.compose.material3.Text
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.layout.ContentScale
    import androidx.compose.ui.res.painterResource
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.tooling.preview.Preview
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.example.businesscard.ui.theme.BusinessCardTheme

    private val Navy = Color(0xFF073042)
    private val AndroidGreen = Color(0xFF3DDC84)

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                BusinessCardTheme {
                    Box(Modifier.background(Navy)) {
                        BusinessCard(modifier = Modifier.safeDrawingPadding())
                    }
                }
            }
        }
    }

    @Composable
    fun BusinessCard(modifier: Modifier = Modifier) {
        Column(
            modifier = modifier
                .fillMaxSize()
                .background(Navy)
                .padding(32.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(Modifier.weight(1f))
            ProfileHeader(name = "김민지", title = "Android 개발자")
            Spacer(Modifier.weight(1f))
            Column {
                ContactRow(R.drawable.ic_call, "010-1234-5678")
                ContactRow(R.drawable.ic_share, "@minji_dev")
                ContactRow(R.drawable.ic_mail, "minji@example.com")
            }
            Spacer(Modifier.height(32.dp))
        }
    }

    @Composable
    fun ProfileHeader(name: String, title: String) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Image(
                painter = painterResource(R.drawable.ic_launcher_foreground),
                contentDescription = "프로필 사진",
                contentScale = ContentScale.Crop,
                modifier = Modifier
                    .size(120.dp)
                    .clip(CircleShape)
                    .background(AndroidGreen)
            )
            Spacer(Modifier.height(16.dp))
            Text(name, fontSize = 36.sp, fontWeight = FontWeight.Bold, color = Color.White)
            Text(title, fontSize = 16.sp, fontWeight = FontWeight.Bold, color = AndroidGreen)
        }
    }

    @Composable
    fun ContactRow(@DrawableRes icon: Int, text: String) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier.padding(vertical = 6.dp)
        ) {
            Icon(painter = painterResource(icon), contentDescription = null, tint = AndroidGreen)
            Spacer(Modifier.width(16.dp))
            Text(text, color = Color.White)
        }
    }

    @Preview(showSystemUi = true)
    @Composable
    fun BusinessCardPreview() {
        BusinessCardTheme { BusinessCard() }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/09-business-card.zip){ .md-button }

## 실전 팁: 글자는 strings.xml 로

실제 출시하는 앱에서는 화면 글자를 코드에 직접 쓰지 않고 `res/values/strings.xml` 에 모아요. 그래야 **영어·일본어 번역**을 쉽게 추가할 수 있어요.

```xml title="res/values/strings.xml"
<resources>
    <string name="app_name">BusinessCard</string>
    <string name="job_title">Android 개발자</string>
</resources>
```

```kotlin
Text(stringResource(R.string.job_title))
```

글자 위에 커서를 놓고 ++alt+enter++ ▸ **Extract string resource** 를 누르면 자동으로 옮겨 줘요.

## 도전 과제

1. 내 이름, 직함, 연락처로 바꾸고 내 사진을 넣어 보세요.
2. 배경을 그라데이션으로 바꿔 보세요. (힌트: `Modifier.background(Brush.verticalGradient(listOf(색1, 색2)))`)
3. 연락처 줄을 누르면 `Toast` 메시지가 뜨게 해 보세요.
    ```kotlin
    val context = LocalContext.current
    Modifier.clickable { Toast.makeText(context, "복사했어요", Toast.LENGTH_SHORT).show() }
    ```

👉 [10. [실습 3] 팁 계산기](10-tip-calculator.md)
