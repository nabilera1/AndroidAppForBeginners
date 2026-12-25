> 🎯 **이럴 때 펼치세요**
>
> - 내 앱을 만들다가 "이 기능은 어떻게 넣지?" 싶을 때 골라서 붙여 넣는다.
> - 08장(상태)과 11장(목록)까지 배웠다면 모두 읽을 수 있다.

붙여 넣은 뒤 빨간 글자는 `Alt+Enter` 로 import 하세요. 큰 앱에 바로 넣기보다 새 프로젝트에서 부품 하나만 먼저 실행해 보면 이해하기 쉬워요.

| 하고 싶은 일 | 부품 |
|---|---|
| 홈, 검색, 내 정보처럼 큰 화면을 오갈 때 | [하단 탭](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-01) |
| 지우기, 나가기처럼 되돌리기 어려운 일 앞에서 | [확인 대화상자](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-02) |
| 방금 한 일을 짧게 알리고 취소할 기회를 줄 때 | [되돌리기가 있는 스낵바](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-03) |
| 목록이 열 개를 넘어가면 | [검색창으로 목록 거르기](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-04) |
| 버튼을 다 늘어놓기에는 자리가 부족할 때 | [더 보기 메뉴](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-05) |
| 난이도, 정렬 순서처럼 여럿 가운데 하나를 고를 때 | [하나만 고르기](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-06) |
| 그림이나 카드를 여러 칸으로 보여 줄 때 | [사진첩 같은 격자](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-07) |
| 마감일, 생일을 입력받을 때 | [날짜 고르기](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-08) |
| 서버에서 받은 목록을 다시 부를 때 | [당겨서 새로고침](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-09) |
| 퀴즈 제한 시간, 뽀모도로 타이머 | [카운트다운 타이머](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-10) |
| 결과를 메신저나 메일로 보낼 때 | [다른 앱으로 공유하기](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-11) |
| 다크 모드, 알림 켜기처럼 작은 값 하나를 저장할 때 | [설정 기억하기](https://nabilera1.github.io/AndroidAppForBeginners/a4-parts/#part-12) |

## 1. 하단 탭

```kotlin
@Composable
fun TabApp() {
    val tabs = listOf("홈" to "🏠", "검색" to "🔍", "내 정보" to "🙂")
    var selected by rememberSaveable { mutableIntStateOf(0) }

    Scaffold(
        bottomBar = {
            NavigationBar {
                tabs.forEachIndexed { i, (label, emoji) ->
                    NavigationBarItem(
                        selected = i == selected,
                        onClick = { selected = i },
                        icon = { Text(emoji) },
                        label = { Text(label) }
                    )
                }
            }
        }
    ) { innerPadding ->
        Box(
            modifier = Modifier.padding(innerPadding).fillMaxSize(),
            contentAlignment = Alignment.Center
        ) {
            when (selected) {
                0 -> Text("홈 화면")
                1 -> Text("검색 화면")
                else -> Text("내 정보 화면")
            }
        }
    }
}
```

탭마다 상세 화면까지 있다면 `selected` 대신 [12장](https://wikidocs.net/519907)의 `NavHost` 에 연결하세요.

## 2. 확인 대화상자

```kotlin
@Composable
fun DeleteButton(onDelete: () -> Unit) {
    var asking by rememberSaveable { mutableStateOf(false) }

    TextButton(onClick = { asking = true }) { Text("지우기") }

    if (asking) {                                   // 상태가 true 일 때만 그린다
        AlertDialog(
            onDismissRequest = { asking = false },  // 바깥을 누르거나 뒤로 가기
            title = { Text("정말 지울까요?") },
            text = { Text("지운 내용은 되돌릴 수 없어요.") },
            confirmButton = {
                TextButton(onClick = { asking = false; onDelete() }) { Text("지우기") }
            },
            dismissButton = {
                TextButton(onClick = { asking = false }) { Text("취소") }
            }
        )
    }
}
```

대화상자를 "띄운다"가 아니라 `asking` 이라는 **상태를 true 로 바꾼다**고 생각하세요. 버튼 글자는 "예/아니요"보다 "지우기/취소"처럼 하는 일을 적으면 실수가 줄어요.

## 3. 되돌리기가 있는 스낵바

```kotlin
@Composable
fun UndoSample() {
    var items by remember { mutableStateOf(listOf("우유", "달걀", "빵")) }
    val host = remember { SnackbarHostState() }
    val scope = rememberCoroutineScope()

    Scaffold(snackbarHost = { SnackbarHost(host) }) { innerPadding ->
        Column(Modifier.padding(innerPadding).padding(16.dp)) {
            items.forEach { item ->
                TextButton(onClick = {
                    val before = items                       // 되돌릴 때 쓸 목록
                    items = items - item
                    scope.launch {
                        val result = host.showSnackbar(
                            message = "$item 삭제됨",
                            actionLabel = "되돌리기",
                            duration = SnackbarDuration.Short
                        )
                        if (result == SnackbarResult.ActionPerformed) items = before
                    }
                }) { Text("$item 지우기") }
            }
        }
    }
}
```

`showSnackbar` 는 스낵바가 사라질 때까지 기다리는 `suspend` 함수라서 `scope.launch` 안에서 불러요.

## 4. 검색창으로 목록 거르기

```kotlin
@Composable
fun SearchList(names: List<String>, modifier: Modifier = Modifier) {
    var query by rememberSaveable { mutableStateOf("") }
    val found = names.filter { it.contains(query.trim(), ignoreCase = true) }

    Column(modifier.padding(16.dp)) {
        OutlinedTextField(
            value = query,
            onValueChange = { query = it },
            label = { Text("검색") },
            singleLine = true,
            trailingIcon = {
                if (query.isNotEmpty()) TextButton(onClick = { query = "" }) { Text("지우기") }
            },
            modifier = Modifier.fillMaxWidth()
        )
        if (found.isEmpty()) Text("찾는 내용이 없어요", Modifier.padding(top = 24.dp))
        LazyColumn {
            items(found) { name -> Text(name, Modifier.padding(vertical = 12.dp)) }
        }
    }
}
```

거른 목록 `found` 는 상태로 만들지 않아요. `query` 에서 **계산할 수 있는 값**은 그때그때 계산하면 됩니다.

## 5. 더 보기 메뉴

```kotlin
@Composable
fun MoreMenu(onEdit: () -> Unit, onDelete: () -> Unit) {
    var open by remember { mutableStateOf(false) }

    Box {                                            // 메뉴가 펼쳐질 기준 위치
        TextButton(onClick = { open = true }) { Text("더 보기") }
        DropdownMenu(expanded = open, onDismissRequest = { open = false }) {
            DropdownMenuItem(text = { Text("고치기") }, onClick = { open = false; onEdit() })
            DropdownMenuItem(text = { Text("지우기") }, onClick = { open = false; onDelete() })
        }
    }
}
```

항목을 누르면 메뉴를 **먼저 닫고** 할 일을 합니다. `open = false` 를 빠뜨리면 메뉴가 계속 떠 있어요.

## 6. 하나만 고르기

```kotlin
@Composable
fun LevelPicker(selected: String, onSelect: (String) -> Unit) {
    Column(Modifier.selectableGroup()) {
        listOf("쉬움", "보통", "어려움").forEach { level ->
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .selectable(
                        selected = level == selected,
                        onClick = { onSelect(level) },
                        role = Role.RadioButton
                    )
                    .padding(12.dp)
            ) {
                RadioButton(selected = level == selected, onClick = null)   // 누르기는 줄 전체가 맡는다
                Text(level, Modifier.padding(start = 12.dp))
            }
        }
    }
}
```

동그라미만이 아니라 **줄 전체**를 누를 수 있어야 손가락으로 쓰기 편해요.

## 7. 사진첩 같은 격자

```kotlin
@Composable
fun PhotoGrid(emojis: List<String>) {
    LazyVerticalGrid(
        columns = GridCells.Adaptive(minSize = 100.dp),   // 화면이 넓으면 칸이 저절로 늘어난다
        contentPadding = PaddingValues(12.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp)
    ) {
        items(emojis) { emoji ->
            Card(Modifier.aspectRatio(1f)) {              // 정사각형
                Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                    Text(emoji, fontSize = 40.sp)
                }
            }
        }
    }
}
```

`items` 는 `androidx.compose.foundation.lazy.grid.items` 를 import 해야 해요. 목록용 `lazy.items` 를 고르면 빨간 줄이 생깁니다.

## 8. 날짜 고르기

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DueDateButton() {
    var picking by remember { mutableStateOf(false) }
    val state = rememberDatePickerState()
    val date = state.selectedDateMillis?.let {
        Instant.ofEpochMilli(it).atZone(ZoneOffset.UTC).toLocalDate()   // 달력 값은 UTC 기준
    }

    Button(onClick = { picking = true }) { Text(date?.toString() ?: "날짜 고르기") }

    if (picking) {
        DatePickerDialog(
            onDismissRequest = { picking = false },
            confirmButton = { TextButton(onClick = { picking = false }) { Text("확인") } }
        ) {
            DatePicker(state = state)
        }
    }
}
```

`Instant`, `ZoneOffset` 은 `java.time` 것을 고르세요. 달력이 돌려주는 값은 UTC 자정이라, 휴대폰 시간대로 바꾸면 나라에 따라 하루가 밀릴 수 있어요.

## 9. 당겨서 새로고침

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun RefreshList(news: List<String>, isLoading: Boolean, onRefresh: () -> Unit) {
    PullToRefreshBox(isRefreshing = isLoading, onRefresh = onRefresh) {
        LazyColumn(Modifier.fillMaxSize()) {
            items(news) { title -> Text(title, Modifier.padding(16.dp)) }
        }
    }
}
```

`isLoading` 은 [15장](https://wikidocs.net/519910)의 ViewModel 상태에서 가져오세요. 끝났을 때 `false` 로 바꾸지 않으면 동그라미가 계속 돕니다.

## 10. 카운트다운 타이머

```kotlin
@Composable
fun Countdown(seconds: Int, onFinish: () -> Unit) {
    var left by rememberSaveable(seconds) { mutableIntStateOf(seconds) }

    LaunchedEffect(seconds) {        // 화면에 나타날 때 시작하고, 사라지면 저절로 멈춘다
        while (left > 0) {
            delay(1000)
            left--
        }
        onFinish()
    }
    Text("%02d:%02d".format(left / 60, left % 60), fontSize = 48.sp)
}
```

`LaunchedEffect` 없이 `while` 을 바로 쓰면 앱이 멈춰요. 오래 걸리는 일은 늘 코루틴 안에서 합니다.

## 11. 다른 앱으로 공유하기

```kotlin
@Composable
fun ShareButton(message: String) {
    val context = LocalContext.current
    Button(onClick = {
        val send = Intent(Intent.ACTION_SEND).apply {
            type = "text/plain"
            putExtra(Intent.EXTRA_TEXT, message)
        }
        context.startActivity(Intent.createChooser(send, "어디로 보낼까요?"))
    }) { Text("공유하기") }
}
```

`Intent` 는 "이런 일을 할 수 있는 앱을 찾아 줘"라는 부탁 쪽지예요.

## 12. 설정 기억하기

```kotlin
// 파일 맨 바깥에 한 번만 적는다
val Context.settings by preferencesDataStore(name = "settings")
val DARK_MODE = booleanPreferencesKey("dark_mode")

@Composable
fun DarkModeSwitch() {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val dark by remember { context.settings.data.map { it[DARK_MODE] ?: false } }
        .collectAsStateWithLifecycle(initialValue = false)

    Row(verticalAlignment = Alignment.CenterVertically) {
        Text("다크 모드", Modifier.weight(1f))
        Switch(
            checked = dark,
            onCheckedChange = { on -> scope.launch { context.settings.edit { it[DARK_MODE] = on } } }
        )
    }
}
```

앱을 껐다 켜도 남아요. `app/build.gradle.kts` 에 `implementation("androidx.datastore:datastore-preferences:1.3.0")` 를 추가하고, 13장의 `lifecycle-runtime-compose` 도 있어야 해요. 목록처럼 여러 줄짜리 데이터는 [14장](https://wikidocs.net/519909) Room 이 알맞습니다.

## 붙여 넣은 뒤에 확인할 것

- [ ] 회전해도 값이 남아야 하면 `remember` 를 `rememberSaveable` 로 바꿨다
- [ ] 버튼을 빠르게 두 번 눌러도 문제가 없다
- [ ] 다크 모드와 큰 글씨 미리보기에서 글자가 잘리지 않는다
- [ ] 이 코드가 왜 이렇게 생겼는지 한 문장으로 설명할 수 있다

👉 부품을 골랐다면 [18. 나만의 앱 기획하기](https://nabilera1.github.io/AndroidAppForBeginners/18-my-app/)에서 앱으로 엮어 보세요.
