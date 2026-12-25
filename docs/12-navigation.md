# 12. [실습 5] 화면 이동하기

<div class="goal-box" markdown>
**이번 장 목표**

- Navigation Compose로 여러 화면을 오간다.
- 목록에서 누른 아이템의 번호(id)를 상세 화면으로 전달한다.
- `TopAppBar` 와 뒤로 가기 버튼을 만든다.
</div>

!!! note "실전 연결"
    **목록 → 상세** 는 쇼핑몰(상품 목록 → 상품 상세), 메일(받은편지함 → 메일 읽기), 뉴스 등 거의 모든 앱의 기본 구조예요. 11장 여행지 앱을 이어서 확장합니다.

## 개념: 화면은 주소로 찾아간다

![Navigation 개념](images/nav-graph.svg)

| 이름 | 비유 | 하는 일 |
|---|---|---|
| `NavHost` | 액자 | 지금 주소에 맞는 화면을 끼워 보여 줌 |
| route (`PlaceList`, `PlaceDetail(id)`) | 주소 | 각 화면의 이름표 |
| `NavController` | 운전기사 | `navigate()` 로 이동, `popBackStack()` 으로 뒤로 |
| 백 스택 | 접시 더미 | 지나온 화면을 쌓아 둠. 뒤로 가기 = 맨 위 접시 빼기 |

## 따라 만들기

### 1단계: 라이브러리 추가

11장 프로젝트(`Places`)를 열고 다음을 추가하세요. ([04장 라이브러리 추가법](04-project-structure.md) 참고)

```toml title="gradle/libs.versions.toml"
[versions]
navigationCompose = "2.10.2"

[libraries]
androidx-navigation-compose = { group = "androidx.navigation", name = "navigation-compose", version.ref = "navigationCompose" }

[plugins]
kotlin-serialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
```

```kotlin title="build.gradle.kts (Project: Places) — 맨 바깥 파일"
plugins {
    // ...기존 줄 유지
    alias(libs.plugins.kotlin.serialization) apply false
}
```

```kotlin title="app/build.gradle.kts (Module :app)"
plugins {
    // ...기존 줄 유지
    alias(libs.plugins.kotlin.serialization)
}

dependencies {
    // ...기존 줄 유지
    implementation(libs.androidx.navigation.compose)
}
```

**Sync Now** 를 누르세요.

!!! info "왜 serialization 플러그인이 필요해요?"
    화면 주소(route)를 `@Serializable` 클래스로 만들면, 주소에 담긴 값(`id`)을 **타입이 정확하게** 주고받을 수 있어요. 예전에는 `"detail/{id}"` 같은 문자열 주소를 썼는데, 오타 하나로 앱이 꺼지는 일이 많았어요.

### 2단계: 주소(route) 정의

```kotlin title="Routes.kt"
import kotlinx.serialization.Serializable

@Serializable
object PlaceList                          // 값이 필요 없는 화면

@Serializable
data class PlaceDetail(val placeId: Int)  // id 를 받아야 하는 화면
```

### 3단계: 뒤로 가기 아이콘

`res` 우클릭 ▸ **New ▸ Vector Asset** ▸ Clip art 에서 `arrow back` 을 찾아 이름을 `ic_arrow_back` 으로 저장하세요.

### 4단계: 상세 화면

```kotlin title="PlaceDetailScreen.kt"
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PlaceDetailScreen(placeId: Int, onBack: () -> Unit) {
    val place = samplePlaces.first { it.id == placeId }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(place.name) },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(painterResource(R.drawable.ic_arrow_back), contentDescription = "뒤로")
                    }
                }
            )
        }
    ) { innerPadding ->
        Column(
            modifier = Modifier
                .padding(innerPadding)
                .padding(24.dp)
                .fillMaxSize(),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Text(place.emoji, fontSize = 96.sp)
            Text(place.name, style = MaterialTheme.typography.headlineLarge)
            Text("${place.region} · ★ ${place.rating}", style = MaterialTheme.typography.titleMedium)
            Text(
                "${place.name}에 대한 소개 글이 들어갈 자리예요. " +
                "실전 앱에서는 서버나 데이터베이스에서 받아 온 설명을 보여 줍니다.",
                style = MaterialTheme.typography.bodyLarge
            )
        }
    }
}
```

### 5단계: 목록 화면이 클릭을 알리게 바꾸기

11장의 `PlaceListScreen` 과 `PlaceItem` 에 **클릭 이벤트**를 추가해요. 목록 화면은 이동 방법을 몰라도 돼요. "이 id 눌렸어요!" 라고 **위로 알리기만** 합니다.

```kotlin hl_lines="2 8"
@Composable
fun PlaceListScreen(onPlaceClick: (Int) -> Unit, modifier: Modifier = Modifier) {
    ...
        items(samplePlaces, key = { it.id }) { place ->
            PlaceItem(
                place = place,
                ...,
                modifier = Modifier.clickable { onPlaceClick(place.id) }
            )
        }
    ...
}
```

### 6단계: NavHost 로 연결

```kotlin title="PlacesApp.kt"
@Composable
fun PlacesApp() {
    val navController = rememberNavController()

    NavHost(navController = navController, startDestination = PlaceList) {
        composable<PlaceList> {
            Scaffold { innerPadding ->
                PlaceListScreen(
                    onPlaceClick = { id -> navController.navigate(PlaceDetail(id)) },
                    modifier = Modifier.padding(innerPadding)
                )
            }
        }
        composable<PlaceDetail> { backStackEntry ->
            val route: PlaceDetail = backStackEntry.toRoute()
            PlaceDetailScreen(
                placeId = route.placeId,
                onBack = { navController.popBackStack() }
            )
        }
    }
}
```

```kotlin title="MainActivity.kt 의 setContent"
setContent {
    PlacesTheme {
        PlacesApp()
    }
}
```

▶ 실행해서 아이템을 누르면 상세 화면으로, 왼쪽 위 ← 나 휴대폰의 뒤로 가기를 누르면 목록으로 돌아오면 성공!

## 전체 코드

`Place.kt` 는 11장 것을 그대로 써요. 11장의 `MainActivity.kt` 에 있던 `PlaceListScreen` 과 `PlaceItem` 은 `PlaceListScreen.kt` 로 옮겼어요.

??? example "Routes.kt 전체 (펼쳐 보기)"

    ```kotlin title="Routes.kt"
    package com.example.places

    import kotlinx.serialization.Serializable

    @Serializable
    object PlaceList                          // 값이 필요 없는 화면

    @Serializable
    data class PlaceDetail(val placeId: Int)  // id 를 받아야 하는 화면
    ```

??? example "PlaceListScreen.kt 전체 (펼쳐 보기)"

    ```kotlin title="PlaceListScreen.kt"
    package com.example.places

    import androidx.compose.foundation.background
    import androidx.compose.foundation.clickable
    import androidx.compose.foundation.layout.*
    import androidx.compose.foundation.lazy.LazyColumn
    import androidx.compose.foundation.lazy.items
    import androidx.compose.foundation.shape.RoundedCornerShape
    import androidx.compose.material3.*
    import androidx.compose.runtime.*
    import androidx.compose.runtime.saveable.rememberSaveable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.draw.clip
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp

    @Composable
    fun PlaceListScreen(onPlaceClick: (Int) -> Unit, modifier: Modifier = Modifier) {
        var favorites by rememberSaveable { mutableStateOf(setOf<Int>()) }

        LazyColumn(
            modifier = modifier,
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            item {
                Text("가 볼 만한 곳", style = MaterialTheme.typography.headlineSmall)
            }
            items(samplePlaces, key = { it.id }) { place ->
                PlaceItem(
                    place = place,
                    isFavorite = place.id in favorites,
                    onFavoriteClick = {
                        favorites = if (place.id in favorites) favorites - place.id else favorites + place.id
                    },
                    modifier = Modifier.clickable { onPlaceClick(place.id) }   // 카드를 누르면 id 를 위로 알린다
                )
            }
        }
    }

    @Composable
    fun PlaceItem(
        place: Place,
        isFavorite: Boolean,
        onFavoriteClick: () -> Unit,
        modifier: Modifier = Modifier
    ) {
        Card(
            modifier = modifier.fillMaxWidth(),
            elevation = CardDefaults.cardElevation(defaultElevation = 2.dp)
        ) {
            Row(modifier = Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .clip(RoundedCornerShape(12.dp))
                        .background(MaterialTheme.colorScheme.primaryContainer),
                    contentAlignment = Alignment.Center
                ) { Text(place.emoji, fontSize = 28.sp) }
                Spacer(Modifier.width(12.dp))
                Column(Modifier.weight(1f)) {
                    Text(place.name, style = MaterialTheme.typography.titleMedium)
                    Text("★ ${place.rating} · ${place.region}", style = MaterialTheme.typography.bodySmall)
                }
                IconToggleButton(checked = isFavorite, onCheckedChange = { onFavoriteClick() }) {
                    Text(if (isFavorite) "❤️" else "🤍", fontSize = 22.sp)
                }
            }
        }
    }
    ```

??? example "PlaceDetailScreen.kt 전체 (펼쳐 보기)"

    ```kotlin title="PlaceDetailScreen.kt"
    package com.example.places

    import androidx.compose.foundation.layout.*
    import androidx.compose.material3.*
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.res.painterResource
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp

    @OptIn(ExperimentalMaterial3Api::class)
    @Composable
    fun PlaceDetailScreen(placeId: Int, onBack: () -> Unit) {
        val place = samplePlaces.first { it.id == placeId }

        Scaffold(
            topBar = {
                TopAppBar(
                    title = { Text(place.name) },
                    navigationIcon = {
                        IconButton(onClick = onBack) {
                            Icon(painterResource(R.drawable.ic_arrow_back), contentDescription = "뒤로")
                        }
                    }
                )
            }
        ) { innerPadding ->
            Column(
                modifier = Modifier
                    .padding(innerPadding)
                    .padding(24.dp)
                    .fillMaxSize(),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Text(place.emoji, fontSize = 96.sp)
                Text(place.name, style = MaterialTheme.typography.headlineLarge)
                Text("${place.region} · ★ ${place.rating}", style = MaterialTheme.typography.titleMedium)
                Text(
                    "${place.name}에 대한 소개 글이 들어갈 자리예요. " +
                    "실전 앱에서는 서버나 데이터베이스에서 받아 온 설명을 보여 줍니다.",
                    style = MaterialTheme.typography.bodyLarge
                )
            }
        }
    }
    ```

??? example "PlacesApp.kt 전체 (펼쳐 보기)"

    ```kotlin title="PlacesApp.kt"
    package com.example.places

    import androidx.compose.foundation.layout.padding
    import androidx.compose.material3.Scaffold
    import androidx.compose.runtime.Composable
    import androidx.compose.ui.Modifier
    import androidx.navigation.compose.NavHost
    import androidx.navigation.compose.composable
    import androidx.navigation.compose.rememberNavController
    import androidx.navigation.toRoute

    @Composable
    fun PlacesApp() {
        val navController = rememberNavController()

        NavHost(navController = navController, startDestination = PlaceList) {
            composable<PlaceList> {
                Scaffold { innerPadding ->
                    PlaceListScreen(
                        onPlaceClick = { id -> navController.navigate(PlaceDetail(id)) },
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
            composable<PlaceDetail> { backStackEntry ->
                val route: PlaceDetail = backStackEntry.toRoute()
                PlaceDetailScreen(
                    placeId = route.placeId,
                    onBack = { navController.popBackStack() }
                )
            }
        }
    }
    ```

??? example "MainActivity.kt 전체 (펼쳐 보기)"

    ```kotlin title="MainActivity.kt"
    package com.example.places

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import com.example.places.ui.theme.PlacesTheme

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                PlacesTheme { PlacesApp() }
            }
        }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/12-navigation.zip){ .md-button }

## 핵심 정리 그림

```mermaid
sequenceDiagram
    participant U as 사용자
    participant L as PlaceListScreen
    participant A as PlacesApp (NavHost)
    participant D as PlaceDetailScreen
    U->>L: 경복궁 카드 클릭
    L->>A: onPlaceClick(1)
    A->>A: navController.navigate(PlaceDetail(1))
    A->>D: placeId = 1 로 화면 표시
    U->>D: ← 뒤로
    D->>A: onBack()
    A->>A: popBackStack()
    A->>L: 목록 화면 다시 표시
```

!!! success "실전 팁: 화면은 내비게이션을 모르게"
    `PlaceListScreen` 이 `navController` 를 직접 받지 않고 `onPlaceClick` 람다만 받도록 했어요. 이렇게 하면 화면을 **미리보기·테스트·재사용**하기 쉬워져요. 실무 코드도 대부분 이 방식이에요.

!!! info "하단 탭(바텀 내비게이션)은?"
    홈 · 검색 · 내 정보 같은 하단 탭도 같은 `NavHost` 에 화면을 등록하고, `NavigationBar` 의 각 탭에서 `navigate()` 를 부르면 돼요. 도전 과제 2에서 만들어 보세요.

!!! note "Navigation 3"
    구글은 더 단순한 차세대 라이브러리 **Navigation 3**(`androidx.navigation3`)도 내놓았어요. 개념(주소, 백 스택)은 같으니 이 장을 이해하면 쉽게 옮겨 갈 수 있어요. 아직은 Navigation Compose(이 장의 방식)를 쓰는 앱과 자료가 훨씬 많아요.

## 도전 과제

1. 상세 화면에 **"지도에서 보기"** 버튼을 추가해 지도 앱을 열어 보세요.
    ```kotlin
    val context = LocalContext.current
    Button(onClick = {
        val uri = Uri.parse("geo:0,0?q=${Uri.encode(place.name)}")
        context.startActivity(Intent(Intent.ACTION_VIEW, uri))
    }) { Text("지도에서 보기") }
    ```
2. `NavigationBar` 로 "전체" / "즐겨찾기" 두 탭을 만들어 보세요.

## 확인 문제

1. 이전 화면으로 돌아갈 때 부르는 `NavController` 의 함수는?
2. 목록 화면에 `navController` 를 직접 넘기지 않고 람다를 넘기는 이유는?

??? success "정답 보기"
    1. `popBackStack()`
    2. 화면이 이동 방법과 분리되어 미리보기·테스트·재사용이 쉬워지기 때문

👉 [13. [실습 6] ViewModel로 만드는 퀴즈 앱](13-viewmodel-quiz.md)
