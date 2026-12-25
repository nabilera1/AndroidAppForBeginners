# 11. [실습 4] 여행지 목록 앱

<div class="goal-box" markdown>
**이번 장 목표**

- `data class` 로 데이터 모델을 만든다.
- `LazyColumn` 으로 긴 목록을 효율적으로 보여 준다.
- 목록 한 칸(아이템)을 `Card` 로 꾸미고, 즐겨찾기 상태를 관리한다.
</div>

!!! note "실전 연결"
    쇼핑몰 상품 목록, 채팅방 목록, SNS 피드, 설정 메뉴… 앱 화면의 절반 이상이 **목록**이에요. 이 장이 가장 많이 쓰게 될 패턴입니다.

## LazyColumn의 비밀

![LazyColumn 원리](images/lazy-list.svg)

`Column` 에 1,000개를 넣으면 1,000개를 **모두** 만들어서 느려져요. `LazyColumn` 은 **화면에 보이는 것만** 만들고, 스크롤할 때 필요한 것을 그때그때 만들어요. (Lazy = 게으른, 필요할 때만 일한다!)

| | `Column` | `LazyColumn` |
|---|---|---|
| 아이템 수 | 적을 때 (~20개) | 많거나 개수를 모를 때 |
| 스크롤 | `verticalScroll` 직접 추가 | 기본 내장 |
| 가로 버전 | `Row` | `LazyRow` |
| 격자 버전 | - | `LazyVerticalGrid` |

## 따라 만들기

### 1단계: 데이터 모델과 샘플 데이터

`Place.kt` 파일을 새로 만들어요. (패키지 폴더 우클릭 ▸ **New ▸ Kotlin Class/File** ▸ *File*)

```kotlin title="Place.kt"
package com.example.places

data class Place(
    val id: Int,
    val name: String,
    val region: String,
    val rating: Double,
    val emoji: String
)

val samplePlaces = listOf(
    Place(1, "경복궁", "서울", 4.8, "🏯"),
    Place(2, "남산타워", "서울", 4.6, "🗼"),
    Place(3, "해운대", "부산", 4.7, "🏖️"),
    Place(4, "한라산", "제주", 4.9, "⛰️"),
    Place(5, "전주한옥마을", "전북", 4.5, "🏘️"),
    Place(6, "불국사", "경북 경주", 4.8, "🛕"),
    Place(7, "하회마을", "경북 안동", 4.6, "🌾"),
    Place(8, "설악산", "강원", 4.9, "🍁"),
    Place(9, "여수 밤바다", "전남", 4.7, "🌃"),
    Place(10, "감천문화마을", "부산", 4.5, "🎨"),
)
```

!!! info "실전에서는?"
    지금은 데이터를 코드에 직접 적었지만, 실전 앱은 **데이터베이스(14장)** 나 **서버(15장)** 에서 가져와요. 화면 코드는 그대로 두고 데이터 출처만 바꾸면 되니, 데이터 모델을 따로 두는 게 중요해요.

### 2단계: 목록 한 칸 만들기

```kotlin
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
        Row(
            modifier = Modifier.padding(12.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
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

### 3단계: LazyColumn 으로 목록 그리기

```kotlin
@Composable
fun PlaceListScreen(modifier: Modifier = Modifier) {
    // 즐겨찾기한 id 모음 (Set: 중복 없는 모음)
    var favorites by rememberSaveable { mutableStateOf(setOf<Int>()) }

    LazyColumn(
        modifier = modifier,
        contentPadding = PaddingValues(16.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        item {                                            // 맨 위 머리글 1개
            Text("가 볼 만한 곳", style = MaterialTheme.typography.headlineSmall)
        }
        items(samplePlaces, key = { it.id }) { place ->   // 데이터 개수만큼 반복
            PlaceItem(
                place = place,
                isFavorite = place.id in favorites,
                onFavoriteClick = {
                    favorites = if (place.id in favorites) favorites - place.id
                                else favorites + place.id
                }
            )
        }
    }
}
```

| 코드 | 뜻 |
|---|---|
| `item { }` | 아이템 **하나** 추가 (머리글, 광고 배너 등) |
| `items(리스트) { }` | 리스트 **개수만큼** 반복해서 추가 |
| `key = { it.id }` | 각 아이템의 고유 번호. 삭제·정렬할 때 엉뚱한 칸이 바뀌지 않게 해 줘요 |
| `contentPadding` | 목록 바깥 여백 (스크롤해도 유지) |

## 전체 코드

??? example "MainActivity.kt 전체 (Place.kt 는 위 1단계 그대로)"

    ```kotlin
    package com.example.places

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import androidx.compose.foundation.background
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
    import androidx.compose.ui.tooling.preview.Preview
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import com.example.places.ui.theme.PlacesTheme

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                PlacesTheme {
                    Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                        PlaceListScreen(Modifier.padding(innerPadding))
                    }
                }
            }
        }
    }

    @Composable
    fun PlaceListScreen(modifier: Modifier = Modifier) {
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
                    }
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

    @Preview(showBackground = true)
    @Composable
    fun PlaceListPreview() {
        PlacesTheme { PlaceListScreen() }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/11-list.zip){ .md-button }

## 실전 팁: 인터넷 사진 넣기

실제 여행지 사진을 인터넷 주소로 보여 주려면 **Coil** 라이브러리를 많이 써요. (15장에서 인터넷 권한을 추가한 뒤 해 보세요.)

```kotlin
// build.gradle.kts
implementation("io.coil-kt.coil3:coil-compose:3.7.0")
implementation("io.coil-kt.coil3:coil-network-okhttp:3.7.0")

// 화면
AsyncImage(
    model = "https://example.com/gyeongbokgung.jpg",
    contentDescription = place.name,
    contentScale = ContentScale.Crop,
    modifier = Modifier.size(56.dp).clip(RoundedCornerShape(12.dp))
)
```

## 도전 과제

1. 맨 위에 `"즐겨찾기만 보기"` `Switch` 를 두고, 켜면 즐겨찾기만 보이게 해 보세요. (힌트: `samplePlaces.filter { it.id in favorites }`)
2. 별점 높은 순으로 정렬해 보세요. (힌트: `sortedByDescending { it.rating }`)
3. `LazyRow` 로 지역 필터 칩(서울, 부산, 제주…)을 가로로 나열해 보세요. (`FilterChip` 사용)

## 확인 문제

1. 아이템이 500개인 목록에 더 알맞은 것은 `Column` 과 `LazyColumn` 중 무엇일까요?
2. `items()` 에 `key` 를 주는 이유는?

??? success "정답 보기"
    1. `LazyColumn`
    2. 각 아이템을 고유하게 구분해서, 추가·삭제·정렬할 때 상태가 엉뚱한 칸으로 옮겨 가지 않게 하려고

👉 [12. [실습 5] 화면 이동하기](12-navigation.md)
