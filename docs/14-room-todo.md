# 14. [실습 7] Room으로 저장하는 할 일 앱

<div class="goal-box" markdown>
**이번 장 목표**

- 앱을 껐다 켜도 데이터가 남도록 **Room 데이터베이스**에 저장한다.
- Entity, DAO, Database 세 부품의 역할을 이해한다.
- `Flow` 로 데이터가 바뀌면 화면이 자동으로 갱신되게 만든다.
- 코루틴(`viewModelScope.launch`)으로 저장 작업을 한다.
</div>

!!! note "실전 연결"
    메모장, 가계부, 일기, 운동 기록, 단어장… **"내 폰에 저장"** 이 필요한 앱은 모두 이 구조예요.

## 완성 화면

![할 일 앱](images/phone-todo.svg)

## Room의 세 부품

![Room 구조](images/room-arch.svg)

| 부품 | 비유 | 코드 |
|---|---|---|
| **Entity** | 표의 한 줄 모양 (열 이름) | `@Entity data class Todo` |
| **DAO** | 표를 다루는 직원 (넣기·찾기·지우기) | `@Dao interface TodoDao` |
| **Database** | 표들이 들어 있는 파일 | `@Database abstract class AppDatabase` |

## 따라 만들기

### 1단계: 라이브러리 추가

Room은 코드를 **자동 생성**하는 도구(KSP)가 필요해요.

```toml title="gradle/libs.versions.toml"
[versions]
room = "2.8.5"
ksp = "2.3.16"
lifecycle = "2.11.1"

[libraries]
androidx-room-runtime = { group = "androidx.room", name = "room-runtime", version.ref = "room" }
androidx-room-ktx = { group = "androidx.room", name = "room-ktx", version.ref = "room" }
androidx-room-compiler = { group = "androidx.room", name = "room-compiler", version.ref = "room" }
androidx-lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycle" }
androidx-lifecycle-runtime-compose = { group = "androidx.lifecycle", name = "lifecycle-runtime-compose", version.ref = "lifecycle" }

[plugins]
ksp = { id = "com.google.devtools.ksp", version.ref = "ksp" }
```

```kotlin title="build.gradle.kts (Project)"
plugins {
    // ...기존 줄 유지
    alias(libs.plugins.ksp) apply false
}
```

```kotlin title="app/build.gradle.kts"
plugins {
    // ...기존 줄 유지
    alias(libs.plugins.ksp)
}

dependencies {
    // ...기존 줄 유지
    implementation(libs.androidx.room.runtime)
    implementation(libs.androidx.room.ktx)
    ksp(libs.androidx.room.compiler)
    implementation(libs.androidx.lifecycle.viewmodel.compose)
    implementation(libs.androidx.lifecycle.runtime.compose)
}
```

!!! warning "KSP 버전 오류가 나면"
    Sync 중 KSP 관련 오류가 나면 <https://github.com/google/ksp/releases> 에서 최신 버전 번호를 확인해 `ksp = "..."` 를 바꿔 주세요.

### 2단계: Entity (표의 모양)

```kotlin title="data/Todo.kt"
@Entity(tableName = "todo")
data class Todo(
    @PrimaryKey(autoGenerate = true) val id: Int = 0,   // 번호는 자동으로 1, 2, 3...
    val title: String,
    val isDone: Boolean = false
)
```

### 3단계: DAO (표를 다루는 방법)

```kotlin title="data/TodoDao.kt"
@Dao
interface TodoDao {
    @Query("SELECT * FROM todo ORDER BY isDone ASC, id DESC")  // 안 한 일 먼저, 최신 순
    fun getAll(): Flow<List<Todo>>        // (1)!

    @Insert
    suspend fun insert(todo: Todo)        // (2)!

    @Update
    suspend fun update(todo: Todo)

    @Delete
    suspend fun delete(todo: Todo)
}
```

1. `Flow` 는 **계속 흘러오는 데이터**예요. 표가 바뀔 때마다 새 목록이 자동으로 흘러와요. 그래서 저장 후 "목록 다시 불러오기"를 할 필요가 없어요!
2. `suspend` 는 "시간이 걸릴 수 있는 작업"이라는 표시예요. 저장은 화면을 멈추지 않도록 **코루틴** 안에서 해야 해요.

### 4단계: Database

```kotlin title="data/AppDatabase.kt"
@Database(entities = [Todo::class], version = 1)
abstract class AppDatabase : RoomDatabase() {
    abstract fun todoDao(): TodoDao

    companion object {
        @Volatile private var INSTANCE: AppDatabase? = null

        // 앱 전체에서 데이터베이스를 딱 하나만 만들어 같이 쓰기 (싱글턴)
        fun get(context: Context): AppDatabase =
            INSTANCE ?: synchronized(this) {
                Room.databaseBuilder(context.applicationContext, AppDatabase::class.java, "todo.db")
                    .build()
                    .also { INSTANCE = it }
            }
    }
}
```

### 5단계: ViewModel

```kotlin title="TodoViewModel.kt"
class TodoViewModel(application: Application) : AndroidViewModel(application) {

    private val dao = AppDatabase.get(application).todoDao()

    // DB의 Flow → 화면이 구독할 StateFlow 로 변환
    val todos: StateFlow<List<Todo>> = dao.getAll()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    fun add(title: String) {
        if (title.isBlank()) return
        viewModelScope.launch { dao.insert(Todo(title = title.trim())) }
    }

    fun toggle(todo: Todo) {
        viewModelScope.launch { dao.update(todo.copy(isDone = !todo.isDone)) }
    }

    fun delete(todo: Todo) {
        viewModelScope.launch { dao.delete(todo) }
    }
}
```

!!! info "코루틴과 viewModelScope"
    `viewModelScope.launch { }` 는 "**뒤에서** 이 작업을 해 줘, 화면은 멈추지 말고" 라는 뜻이에요. 화면(ViewModel)이 사라지면 하던 작업도 자동으로 정리돼서 안전해요.

### 6단계: 화면

```kotlin title="TodoScreen.kt"
@Composable
fun TodoScreen(modifier: Modifier = Modifier, viewModel: TodoViewModel = viewModel()) {
    val todos by viewModel.todos.collectAsStateWithLifecycle()
    var input by rememberSaveable { mutableStateOf("") }

    Column(modifier.padding(16.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            OutlinedTextField(
                value = input,
                onValueChange = { input = it },
                placeholder = { Text("새 할 일 입력") },
                singleLine = true,
                modifier = Modifier.weight(1f)
            )
            Spacer(Modifier.width(8.dp))
            FilledIconButton(onClick = { viewModel.add(input); input = "" }) {
                Text("+", fontSize = 22.sp)
            }
        }
        Spacer(Modifier.height(16.dp))

        if (todos.isEmpty()) {
            Text("할 일이 없어요. 위에서 추가해 보세요! ✨", color = Color.Gray)
        }

        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(todos, key = { it.id }) { todo ->
                TodoItem(
                    todo = todo,
                    onToggle = { viewModel.toggle(todo) },
                    onDelete = { viewModel.delete(todo) },
                    modifier = Modifier.animateItem()        // 추가·삭제 시 부드러운 애니메이션
                )
            }
        }
    }
}

@Composable
fun TodoItem(todo: Todo, onToggle: () -> Unit, onDelete: () -> Unit, modifier: Modifier = Modifier) {
    Card(modifier.fillMaxWidth()) {
        Row(Modifier.padding(horizontal = 8.dp), verticalAlignment = Alignment.CenterVertically) {
            Checkbox(checked = todo.isDone, onCheckedChange = { onToggle() })
            Text(
                text = todo.title,
                modifier = Modifier.weight(1f),
                color = if (todo.isDone) Color.Gray else Color.Unspecified,
                textDecoration = if (todo.isDone) TextDecoration.LineThrough else null
            )
            IconButton(onClick = onDelete) { Text("🗑️") }
        }
    }
}
```

`setContent` 의 Scaffold 안에서 `TodoScreen(Modifier.padding(innerPadding))` 을 부르세요.

### 7단계: 진짜 저장되는지 확인

1. 할 일을 3개 추가하고 하나를 체크하세요.
2. 에뮬레이터에서 앱을 **완전히 종료**(최근 앱 목록에서 위로 밀기)하세요.
3. 다시 실행! 목록이 그대로 있으면 성공 🎉

!!! tip "데이터베이스 안을 들여다보기: App Inspection"
    앱 실행 중 아래쪽 **App Inspection ▸ Database Inspector** 를 열면 `todo` 표를 엑셀처럼 볼 수 있어요. 직접 SQL을 실행해 볼 수도 있어요.

## 전체 코드

프로젝트 이름을 `Todo` 로 만들었을 때의 코드예요. 이름이 다르면 맨 위 `package` 줄과 `TodoTheme` 을 내 프로젝트 것으로 바꾸세요. `Todo.kt`, `TodoDao.kt`, `AppDatabase.kt` 는 `data` 패키지에 만들어요.

??? example "Todo.kt 전체 (펼쳐 보기)"

    ```kotlin title="Todo.kt"
    package com.example.todo.data

    import androidx.room.Entity
    import androidx.room.PrimaryKey

    @Entity(tableName = "todo")
    data class Todo(
        @PrimaryKey(autoGenerate = true) val id: Int = 0,   // 번호는 자동으로 1, 2, 3...
        val title: String,
        val isDone: Boolean = false
    )
    ```

??? example "TodoDao.kt 전체 (펼쳐 보기)"

    ```kotlin title="TodoDao.kt"
    package com.example.todo.data

    import androidx.room.Dao
    import androidx.room.Delete
    import androidx.room.Insert
    import androidx.room.Query
    import androidx.room.Update
    import kotlinx.coroutines.flow.Flow

    @Dao
    interface TodoDao {
        @Query("SELECT * FROM todo ORDER BY isDone ASC, id DESC")  // 안 한 일 먼저, 최신 순
        fun getAll(): Flow<List<Todo>>

        @Insert
        suspend fun insert(todo: Todo)

        @Update
        suspend fun update(todo: Todo)

        @Delete
        suspend fun delete(todo: Todo)
    }
    ```

??? example "AppDatabase.kt 전체 (펼쳐 보기)"

    ```kotlin title="AppDatabase.kt"
    package com.example.todo.data

    import android.content.Context
    import androidx.room.Database
    import androidx.room.Room
    import androidx.room.RoomDatabase

    @Database(entities = [Todo::class], version = 1)
    abstract class AppDatabase : RoomDatabase() {
        abstract fun todoDao(): TodoDao

        companion object {
            @Volatile private var INSTANCE: AppDatabase? = null

            // 앱 전체에서 데이터베이스를 딱 하나만 만들어 같이 쓰기 (싱글턴)
            fun get(context: Context): AppDatabase =
                INSTANCE ?: synchronized(this) {
                    Room.databaseBuilder(context.applicationContext, AppDatabase::class.java, "todo.db")
                        .build()
                        .also { INSTANCE = it }
                }
        }
    }
    ```

??? example "TodoViewModel.kt 전체 (펼쳐 보기)"

    ```kotlin title="TodoViewModel.kt"
    package com.example.todo

    import android.app.Application
    import androidx.lifecycle.AndroidViewModel
    import androidx.lifecycle.viewModelScope
    import com.example.todo.data.AppDatabase
    import com.example.todo.data.Todo
    import kotlinx.coroutines.flow.SharingStarted
    import kotlinx.coroutines.flow.StateFlow
    import kotlinx.coroutines.flow.stateIn
    import kotlinx.coroutines.launch

    class TodoViewModel(application: Application) : AndroidViewModel(application) {

        private val dao = AppDatabase.get(application).todoDao()

        // DB의 Flow → 화면이 구독할 StateFlow 로 변환
        val todos: StateFlow<List<Todo>> = dao.getAll()
            .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

        fun add(title: String) {
            if (title.isBlank()) return
            viewModelScope.launch { dao.insert(Todo(title = title.trim())) }
        }

        fun toggle(todo: Todo) {
            viewModelScope.launch { dao.update(todo.copy(isDone = !todo.isDone)) }
        }

        fun delete(todo: Todo) {
            viewModelScope.launch { dao.delete(todo) }
        }
    }
    ```

??? example "TodoScreen.kt 전체 (펼쳐 보기)"

    ```kotlin title="TodoScreen.kt"
    package com.example.todo

    import androidx.compose.foundation.layout.*
    import androidx.compose.foundation.lazy.LazyColumn
    import androidx.compose.foundation.lazy.items
    import androidx.compose.material3.*
    import androidx.compose.runtime.*
    import androidx.compose.runtime.saveable.rememberSaveable
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.style.TextDecoration
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import androidx.lifecycle.compose.collectAsStateWithLifecycle
    import androidx.lifecycle.viewmodel.compose.viewModel
    import com.example.todo.data.Todo

    @Composable
    fun TodoScreen(modifier: Modifier = Modifier, viewModel: TodoViewModel = viewModel()) {
        val todos by viewModel.todos.collectAsStateWithLifecycle()
        var input by rememberSaveable { mutableStateOf("") }

        Column(modifier.padding(16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                OutlinedTextField(
                    value = input,
                    onValueChange = { input = it },
                    placeholder = { Text("새 할 일 입력") },
                    singleLine = true,
                    modifier = Modifier.weight(1f)
                )
                Spacer(Modifier.width(8.dp))
                FilledIconButton(onClick = { viewModel.add(input); input = "" }) {
                    Text("+", fontSize = 22.sp)
                }
            }
            Spacer(Modifier.height(16.dp))

            if (todos.isEmpty()) {
                Text("할 일이 없어요. 위에서 추가해 보세요! ✨", color = Color.Gray)
            }

            LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                items(todos, key = { it.id }) { todo ->
                    TodoItem(
                        todo = todo,
                        onToggle = { viewModel.toggle(todo) },
                        onDelete = { viewModel.delete(todo) },
                        modifier = Modifier.animateItem()        // 추가·삭제 시 부드러운 애니메이션
                    )
                }
            }
        }
    }

    @Composable
    fun TodoItem(todo: Todo, onToggle: () -> Unit, onDelete: () -> Unit, modifier: Modifier = Modifier) {
        Card(modifier.fillMaxWidth()) {
            Row(Modifier.padding(horizontal = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                Checkbox(checked = todo.isDone, onCheckedChange = { onToggle() })
                Text(
                    text = todo.title,
                    modifier = Modifier.weight(1f),
                    color = if (todo.isDone) Color.Gray else Color.Unspecified,
                    textDecoration = if (todo.isDone) TextDecoration.LineThrough else null
                )
                IconButton(onClick = onDelete) { Text("🗑️") }
            }
        }
    }
    ```

??? example "MainActivity.kt 전체 (펼쳐 보기)"

    ```kotlin title="MainActivity.kt"
    package com.example.todo

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.padding
    import androidx.compose.material3.Scaffold
    import androidx.compose.ui.Modifier
    import com.example.todo.ui.theme.TodoTheme

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                TodoTheme {
                    Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                        TodoScreen(Modifier.padding(innerPadding))
                    }
                }
            }
        }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/14-room-todo.zip){ .md-button }

## 데이터가 흐르는 길

```mermaid
sequenceDiagram
    participant UI as TodoScreen
    participant VM as TodoViewModel
    participant DB as Room (todo.db)
    UI->>VM: add("우유 사기")
    VM->>DB: insert (코루틴)
    DB-->>VM: Flow: 새 목록 자동 전달
    VM-->>UI: StateFlow 갱신 → 재구성
```

## 실전 팁

- **Entity를 바꾸면** (예: `priority` 열 추가) `version` 을 2로 올려야 해요. 공부할 때는 앱을 지우고 다시 설치하는 것이 가장 쉬워요. 출시한 앱은 **Migration** 을 작성해야 사용자 데이터가 지켜져요.
- 간단한 설정값(다크 모드 켜기, 마지막 로그인 이름)만 저장할 때는 Room 대신 **DataStore** 가 더 알맞아요.

## 도전 과제

1. 체크된 일만 한 번에 지우는 **"완료 항목 지우기"** 버튼을 만들어 보세요. (힌트: DAO에 `@Query("DELETE FROM todo WHERE isDone = 1") suspend fun clearDone()`)
2. 할 일 개수와 완료 개수를 위쪽에 `"3개 중 1개 완료"` 로 보여 주세요.
3. 12장 내비게이션을 이용해 할 일을 누르면 **수정 화면**으로 가게 만들어 보세요.

## 확인 문제

1. Room의 세 부품 이름은?
2. DAO 함수가 `Flow<List<Todo>>` 를 돌려줄 때 좋은 점은?

??? success "정답 보기"
    1. Entity, DAO, Database
    2. 표가 바뀔 때마다 새 목록이 자동으로 전달되어 화면이 저절로 갱신된다

👉 [15. [실습 8] 인터넷으로 날씨 가져오기](15-network-weather.md)
