# 15. [실습 8] 인터넷으로 날씨 가져오기

<div class="goal-box" markdown>
**이번 장 목표**

- 인터넷 권한을 추가하고 서버에 요청을 보낸다.
- **Retrofit** 으로 API를 호출하고, **JSON** 을 Kotlin 객체로 바꾼다.
- 로딩 · 성공 · 실패 세 가지 화면 상태를 다룬다.
</div>

!!! note "실전 연결"
    뉴스, 쇼핑, 지도, 로그인, 챗봇… 서버와 이야기하는 모든 앱이 이 구조예요. 이 장을 이해하면 공공데이터포털 API 등 **다른 API도 같은 방법**으로 붙일 수 있어요.

## 완성 화면

![날씨 앱](images/phone-weather.svg)

## 개념: 주문하고 배달받기

![네트워크 흐름](images/network-flow.svg)

| 용어 | 비유 | 이 장에서 |
|---|---|---|
| API | 음식점 메뉴판 | Open-Meteo 날씨 API (무료, 회원가입·키 불필요) |
| 요청 (Request) | 주문서 | `GET https://api.open-meteo.com/v1/forecast?latitude=...` |
| 응답 (Response) | 배달된 음식 | JSON 글자 |
| Retrofit | 배달 대행 | 주문서 작성 + 배달 + 포장 풀기 |
| kotlinx.serialization | 통역사 | JSON ↔ data class 변환 |
| 코루틴 (`suspend`) | 기다리는 동안 딴 일 하기 | 응답을 기다려도 화면이 멈추지 않음 |

!!! tip "먼저 브라우저로 API를 열어 보세요"
    아래 주소를 웹 브라우저 주소창에 붙여 넣으면 서버가 보내 주는 JSON을 직접 볼 수 있어요.

    `https://api.open-meteo.com/v1/forecast?latitude=37.5665&longitude=126.978&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code`

    API를 붙일 때는 **항상 브라우저로 먼저 확인**하는 게 실전 습관이에요.

## 따라 만들기

### 1단계: 인터넷 권한

```xml title="AndroidManifest.xml" hl_lines="3"
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />

    <application ...>
```

!!! warning "이걸 빼먹으면"
    `SecurityException` 또는 `Unable to resolve host` 오류가 나요. 인터넷 앱 오류 1순위예요!

### 2단계: 라이브러리 추가

```toml title="gradle/libs.versions.toml"
[versions]
retrofit = "3.0.0"
kotlinxSerialization = "1.13.0"
lifecycle = "2.11.1"

[libraries]
retrofit = { group = "com.squareup.retrofit2", name = "retrofit", version.ref = "retrofit" }
retrofit-kotlinx-serialization = { group = "com.squareup.retrofit2", name = "converter-kotlinx-serialization", version.ref = "retrofit" }
kotlinx-serialization-json = { group = "org.jetbrains.kotlinx", name = "kotlinx-serialization-json", version.ref = "kotlinxSerialization" }
androidx-lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycle" }
androidx-lifecycle-runtime-compose = { group = "androidx.lifecycle", name = "lifecycle-runtime-compose", version.ref = "lifecycle" }

[plugins]
kotlin-serialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
```

```kotlin title="build.gradle.kts (Project)"
plugins {
    // ...기존 줄 유지
    alias(libs.plugins.kotlin.serialization) apply false
}
```

```kotlin title="app/build.gradle.kts"
plugins {
    // ...기존 줄 유지
    alias(libs.plugins.kotlin.serialization)
}
dependencies {
    // ...기존 줄 유지
    implementation(libs.retrofit)
    implementation(libs.retrofit.kotlinx.serialization)
    implementation(libs.kotlinx.serialization.json)
    implementation(libs.androidx.lifecycle.viewmodel.compose)
    implementation(libs.androidx.lifecycle.runtime.compose)
}
```

### 3단계: JSON 모양대로 data class 만들기

브라우저에서 본 JSON과 비교하며 읽어 보세요.

```kotlin title="data/WeatherModels.kt"
@Serializable
data class WeatherResponse(
    val current: CurrentWeather
)

@Serializable
data class CurrentWeather(
    @SerialName("temperature_2m") val temperature: Double,       // JSON 이름 → 내 이름
    @SerialName("relative_humidity_2m") val humidity: Double,
    @SerialName("wind_speed_10m") val windSpeed: Double,
    @SerialName("weather_code") val weatherCode: Int
)

data class City(val name: String, val lat: Double, val lon: Double)

val cities = listOf(
    City("서울", 37.5665, 126.9780),
    City("부산", 35.1796, 129.0756),
    City("제주", 33.4996, 126.5312),
)

// 세계기상기구(WMO) 날씨 코드 → 글자와 그림
fun weatherText(code: Int): Pair<String, String> = when (code) {
    0 -> "맑음" to "☀️"
    1, 2 -> "구름 조금" to "🌤️"
    3 -> "흐림" to "☁️"
    45, 48 -> "안개" to "🌫️"
    in 51..67, in 80..82 -> "비" to "🌧️"
    in 71..77, 85, 86 -> "눈" to "❄️"
    in 95..99 -> "뇌우" to "⛈️"
    else -> "알 수 없음" to "❔"
}
```

!!! info "`@SerialName`"
    JSON의 이름(`temperature_2m`)이 Kotlin 이름 규칙에 어색할 때 **내가 쓰고 싶은 이름**(`temperature`)으로 연결해 줘요. JSON에 있지만 필요 없는 값은 data class에 안 써도 돼요. (아래 `ignoreUnknownKeys` 설정 덕분)

### 4단계: API 주문서(interface)와 Retrofit

```kotlin title="data/WeatherApi.kt"
interface WeatherApi {
    @GET("v1/forecast")
    suspend fun getCurrent(
        @Query("latitude") lat: Double,
        @Query("longitude") lon: Double,
        @Query("current") fields: String = "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
    ): WeatherResponse
}

object WeatherClient {
    private val json = Json { ignoreUnknownKeys = true }   // 모르는 값은 무시

    val api: WeatherApi = Retrofit.Builder()
        .baseUrl("https://api.open-meteo.com/")               // 끝에 / 필수!
        .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
        .build()
        .create(WeatherApi::class.java)
}
```

필요한 import:

```kotlin
import kotlinx.serialization.json.Json
import okhttp3.MediaType.Companion.toMediaType
import retrofit2.Retrofit
import retrofit2.converter.kotlinx.serialization.asConverterFactory
import retrofit2.http.GET
import retrofit2.http.Query
```

`@Query("latitude") lat` 는 주소 뒤에 `?latitude=37.5665` 를 자동으로 붙여 줘요. 우리는 함수를 부르기만 하면 Retrofit이 주소를 만들고, 요청하고, JSON을 data class로 바꿔서 돌려줘요.

### 5단계: 화면 상태 3가지 + ViewModel

```kotlin title="WeatherViewModel.kt"
sealed interface WeatherUiState {                        // (1)!
    data object Loading : WeatherUiState
    data class Success(val city: City, val weather: CurrentWeather) : WeatherUiState
    data class Error(val message: String) : WeatherUiState
}

class WeatherViewModel : ViewModel() {
    private val _uiState = MutableStateFlow<WeatherUiState>(WeatherUiState.Loading)
    val uiState: StateFlow<WeatherUiState> = _uiState.asStateFlow()

    init { load(cities.first()) }                         // 시작하자마자 서울 날씨

    fun load(city: City) {
        viewModelScope.launch {
            _uiState.value = WeatherUiState.Loading
            _uiState.value = try {
                val response = WeatherClient.api.getCurrent(city.lat, city.lon)  // (2)!
                WeatherUiState.Success(city, response.current)
            } catch (e: IOException) {                    // 인터넷 끊김 등
                WeatherUiState.Error("인터넷 연결을 확인해 주세요.")
            } catch (e: HttpException) {                  // 서버 오류 (404, 500 ...)
                WeatherUiState.Error("서버 오류가 났어요. (${e.code()})")
            }
        }
    }
}
```

1. `sealed interface` 는 "상태는 **딱 이 세 가지 중 하나**" 라고 정해 두는 문법이에요. `when` 으로 나눌 때 빠뜨린 경우가 있으면 컴파일러가 알려 줘요.
2. `suspend` 함수라서 응답이 올 때까지 **기다리지만 화면은 멈추지 않아요.** 코루틴의 힘!

### 6단계: 화면

```kotlin title="WeatherScreen.kt"
@Composable
fun WeatherScreen(modifier: Modifier = Modifier, viewModel: WeatherViewModel = viewModel()) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()

    Column(
        modifier = modifier
            .fillMaxSize()
            .background(Brush.verticalGradient(listOf(Color(0xFF4FC3F7), Color(0xFF1565C0))))
            .padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        // 도시 선택 칩
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            cities.forEach { city ->
                AssistChip(
                    onClick = { viewModel.load(city) },
                    label = { Text(city.name, color = Color.White) }
                )
            }
        }
        Spacer(Modifier.weight(1f))

        when (val s = state) {                           // 상태별로 다른 화면
            WeatherUiState.Loading -> CircularProgressIndicator(color = Color.White)
            is WeatherUiState.Error -> {
                Text(s.message, color = Color.White)
                Button(onClick = { viewModel.load(cities.first()) }) { Text("다시 시도") }
            }
            is WeatherUiState.Success -> WeatherCard(s.city, s.weather)
        }

        Spacer(Modifier.weight(1f))
    }
}

@Composable
fun WeatherCard(city: City, weather: CurrentWeather) {
    val (text, emoji) = weatherText(weather.weatherCode)
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Text(city.name, color = Color.White, style = MaterialTheme.typography.headlineMedium)
        Text(emoji, fontSize = 96.sp)
        Text("${weather.temperature}°", color = Color.White, fontSize = 72.sp, fontWeight = FontWeight.Bold)
        Text(text, color = Color.White, style = MaterialTheme.typography.titleLarge)
        Spacer(Modifier.height(24.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(32.dp)) {
            InfoItem("바람", "${weather.windSpeed} km/h")
            InfoItem("습도", "${weather.humidity.toInt()}%")
        }
    }
}

@Composable
fun InfoItem(label: String, value: String) {
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Text(label, color = Color.White.copy(alpha = 0.7f))
        Text(value, color = Color.White, fontWeight = FontWeight.Bold)
    }
}
```

`setContent` 에서는 `Scaffold` 없이 `WeatherScreen()` 을 부르고, 시스템 바와 겹치지 않게 `Modifier.safeDrawingPadding()` 을 Column의 `.padding(24.dp)` 앞에 추가하면 깔끔해요.

### 7단계: 실행과 실패 테스트

1. ▶ 실행 → 잠시 빙글빙글(Loading) → 서울 날씨가 나오면 성공!
2. 부산, 제주 칩을 눌러 보세요.
3. 에뮬레이터의 **비행기 모드**를 켜고 도시를 눌러 보세요. "인터넷 연결을 확인해 주세요" 가 나오면 오류 처리도 성공!

!!! success "실전 팁: 로딩·성공·실패는 세트"
    서버와 통신하는 화면은 **항상 3가지 상태**를 그려야 해요. 실패 화면을 빼먹으면 사용자는 빈 화면만 보고 앱이 고장 났다고 생각해요.

!!! warning "API 키가 필요한 서비스를 쓸 때"
    공공데이터포털, OpenWeatherMap처럼 **키(비밀번호)** 가 필요한 API는 키를 코드에 직접 적어 GitHub에 올리지 마세요. `local.properties` 에 적고 `BuildConfig` 로 읽는 방법을 쓰세요.

## 전체 코드

프로젝트 이름을 `Weather` 로 만들었을 때의 코드예요. 이름이 다르면 맨 위 `package` 줄과 `WeatherTheme` 을 내 프로젝트 것으로 바꾸세요. `WeatherModels.kt`, `WeatherApi.kt` 는 `data` 패키지에 만들어요. **Manifest의 인터넷 권한(1단계)** 도 잊지 마세요.

??? example "WeatherModels.kt 전체 (펼쳐 보기)"

    ```kotlin title="WeatherModels.kt"
    package com.example.weather.data

    import kotlinx.serialization.SerialName
    import kotlinx.serialization.Serializable

    @Serializable
    data class WeatherResponse(
        val current: CurrentWeather
    )

    @Serializable
    data class CurrentWeather(
        @SerialName("temperature_2m") val temperature: Double,       // JSON 이름 → 내 이름
        @SerialName("relative_humidity_2m") val humidity: Double,
        @SerialName("wind_speed_10m") val windSpeed: Double,
        @SerialName("weather_code") val weatherCode: Int
    )

    data class City(val name: String, val lat: Double, val lon: Double)

    val cities = listOf(
        City("서울", 37.5665, 126.9780),
        City("부산", 35.1796, 129.0756),
        City("제주", 33.4996, 126.5312),
    )

    // 세계기상기구(WMO) 날씨 코드 → 글자와 그림
    fun weatherText(code: Int): Pair<String, String> = when (code) {
        0 -> "맑음" to "☀️"
        1, 2 -> "구름 조금" to "🌤️"
        3 -> "흐림" to "☁️"
        45, 48 -> "안개" to "🌫️"
        in 51..67, in 80..82 -> "비" to "🌧️"
        in 71..77, 85, 86 -> "눈" to "❄️"
        in 95..99 -> "뇌우" to "⛈️"
        else -> "알 수 없음" to "❔"
    }
    ```

??? example "WeatherApi.kt 전체 (펼쳐 보기)"

    ```kotlin title="WeatherApi.kt"
    package com.example.weather.data

    import kotlinx.serialization.json.Json
    import okhttp3.MediaType.Companion.toMediaType
    import retrofit2.Retrofit
    import retrofit2.converter.kotlinx.serialization.asConverterFactory
    import retrofit2.http.GET
    import retrofit2.http.Query

    interface WeatherApi {
        @GET("v1/forecast")
        suspend fun getCurrent(
            @Query("latitude") lat: Double,
            @Query("longitude") lon: Double,
            @Query("current") fields: String = "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        ): WeatherResponse
    }

    object WeatherClient {
        private val json = Json { ignoreUnknownKeys = true }   // 모르는 값은 무시

        val api: WeatherApi = Retrofit.Builder()
            .baseUrl("https://api.open-meteo.com/")               // 끝에 / 필수!
            .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
            .build()
            .create(WeatherApi::class.java)
    }
    ```

??? example "WeatherViewModel.kt 전체 (펼쳐 보기)"

    ```kotlin title="WeatherViewModel.kt"
    package com.example.weather

    import androidx.lifecycle.ViewModel
    import androidx.lifecycle.viewModelScope
    import com.example.weather.data.City
    import com.example.weather.data.CurrentWeather
    import com.example.weather.data.WeatherClient
    import com.example.weather.data.cities
    import java.io.IOException
    import kotlinx.coroutines.flow.MutableStateFlow
    import kotlinx.coroutines.flow.StateFlow
    import kotlinx.coroutines.flow.asStateFlow
    import kotlinx.coroutines.launch
    import retrofit2.HttpException

    sealed interface WeatherUiState {
        data object Loading : WeatherUiState
        data class Success(val city: City, val weather: CurrentWeather) : WeatherUiState
        data class Error(val message: String) : WeatherUiState
    }

    class WeatherViewModel : ViewModel() {
        private val _uiState = MutableStateFlow<WeatherUiState>(WeatherUiState.Loading)
        val uiState: StateFlow<WeatherUiState> = _uiState.asStateFlow()

        init { load(cities.first()) }                         // 시작하자마자 서울 날씨

        fun load(city: City) {
            viewModelScope.launch {
                _uiState.value = WeatherUiState.Loading
                _uiState.value = try {
                    val response = WeatherClient.api.getCurrent(city.lat, city.lon)
                    WeatherUiState.Success(city, response.current)
                } catch (e: IOException) {                    // 인터넷 끊김 등
                    WeatherUiState.Error("인터넷 연결을 확인해 주세요.")
                } catch (e: HttpException) {                  // 서버 오류 (404, 500 ...)
                    WeatherUiState.Error("서버 오류가 났어요. (${e.code()})")
                }
            }
        }
    }
    ```

??? example "WeatherScreen.kt 전체 (펼쳐 보기)"

    ```kotlin title="WeatherScreen.kt"
    package com.example.weather

    import androidx.compose.foundation.background
    import androidx.compose.foundation.layout.*
    import androidx.compose.material3.*
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.getValue
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.graphics.Brush
    import androidx.compose.ui.graphics.Color
    import androidx.compose.ui.text.font.FontWeight
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import androidx.lifecycle.compose.collectAsStateWithLifecycle
    import androidx.lifecycle.viewmodel.compose.viewModel
    import com.example.weather.data.City
    import com.example.weather.data.CurrentWeather
    import com.example.weather.data.cities
    import com.example.weather.data.weatherText

    @Composable
    fun WeatherScreen(modifier: Modifier = Modifier, viewModel: WeatherViewModel = viewModel()) {
        val state by viewModel.uiState.collectAsStateWithLifecycle()

        Column(
            modifier = modifier
                .fillMaxSize()
                .background(Brush.verticalGradient(listOf(Color(0xFF4FC3F7), Color(0xFF1565C0))))
                .safeDrawingPadding()                       // 시스템 바와 겹치지 않게
                .padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            // 도시 선택 칩
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                cities.forEach { city ->
                    AssistChip(
                        onClick = { viewModel.load(city) },
                        label = { Text(city.name, color = Color.White) }
                    )
                }
            }
            Spacer(Modifier.weight(1f))

            when (val s = state) {                           // 상태별로 다른 화면
                WeatherUiState.Loading -> CircularProgressIndicator(color = Color.White)
                is WeatherUiState.Error -> {
                    Text(s.message, color = Color.White)
                    Button(onClick = { viewModel.load(cities.first()) }) { Text("다시 시도") }
                }
                is WeatherUiState.Success -> WeatherCard(s.city, s.weather)
            }

            Spacer(Modifier.weight(1f))
        }
    }

    @Composable
    fun WeatherCard(city: City, weather: CurrentWeather) {
        val (text, emoji) = weatherText(weather.weatherCode)
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text(city.name, color = Color.White, style = MaterialTheme.typography.headlineMedium)
            Text(emoji, fontSize = 96.sp)
            Text("${weather.temperature}°", color = Color.White, fontSize = 72.sp, fontWeight = FontWeight.Bold)
            Text(text, color = Color.White, style = MaterialTheme.typography.titleLarge)
            Spacer(Modifier.height(24.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(32.dp)) {
                InfoItem("바람", "${weather.windSpeed} km/h")
                InfoItem("습도", "${weather.humidity.toInt()}%")
            }
        }
    }

    @Composable
    fun InfoItem(label: String, value: String) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text(label, color = Color.White.copy(alpha = 0.7f))
            Text(value, color = Color.White, fontWeight = FontWeight.Bold)
        }
    }
    ```

??? example "MainActivity.kt 전체 (펼쳐 보기)"

    ```kotlin title="MainActivity.kt"
    package com.example.weather

    import android.os.Bundle
    import androidx.activity.ComponentActivity
    import androidx.activity.compose.setContent
    import androidx.activity.enableEdgeToEdge
    import com.example.weather.ui.theme.WeatherTheme

    class MainActivity : ComponentActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            enableEdgeToEdge()
            setContent {
                WeatherTheme { WeatherScreen() }
            }
        }
    }
    ```

[이 장의 코드 내려받기 (zip)](downloads/15-network-weather.zip){ .md-button }

## 도전 과제

1. 내가 사는 도시를 `cities` 에 추가해 보세요. (위도·경도는 지도 앱에서 찾을 수 있어요)
2. API 주소에 `&daily=temperature_2m_max,temperature_2m_min&timezone=Asia/Seoul` 을 추가해서 **최고·최저 기온**도 보여 주세요. data class에 `daily` 를 추가해야 해요.
3. 14장 Room을 이용해 **마지막으로 본 도시**를 기억해 보세요. (또는 DataStore)

## 확인 문제

1. 인터넷을 쓰는 앱이 Manifest에 꼭 추가해야 하는 한 줄은?
2. 서버 통신 화면에 필요한 3가지 상태는?

??? success "정답 보기"
    1. `<uses-permission android:name="android.permission.INTERNET" />`
    2. 로딩(Loading), 성공(Success), 실패(Error)

👉 [16. 테마와 앱 아이콘 꾸미기](16-theme-icon.md)
