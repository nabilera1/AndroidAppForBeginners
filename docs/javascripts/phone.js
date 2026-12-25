/* 첫 화면의 휴대폰: 책에서 만들 앱 8개를 미리 눌러 본다 */
(function () {
  const phone = document.getElementById('phone');
  if (!phone) return;
  const base = phone.dataset.base, view = phone.querySelector('.phone-view'), info = document.getElementById('phone-info');
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const on = (sel, ev, fn) => view.querySelectorAll(sel).forEach((el) => el.addEventListener(ev, (e) => fn(el, e)));
  const PLACES = [['경복궁', '서울', 4.8, '🏯'], ['남산타워', '서울', 4.6, '🗼'], ['해운대', '부산', 4.7, '🏖️'], ['한라산', '제주', 4.9, '⛰️'], ['전주한옥마을', '전북', 4.5, '🏘️'], ['불국사', '경북 경주', 4.8, '🛕'], ['하회마을', '경북 안동', 4.6, '🌾'], ['설악산', '강원', 4.9, '🍁']];
  const QUIZ = [['프랑스의 수도는?', ['런던', '파리', '로마', '베를린'], 1], ['일본의 수도는?', ['오사카', '교토', '도쿄', '삿포로'], 2], ['호주의 수도는?', ['시드니', '멜버른', '캔버라', '퍼스'], 2], ['캐나다의 수도는?', ['오타와', '토론토', '밴쿠버', '몬트리올'], 0], ['브라질의 수도는?', ['리우데자네이루', '상파울루', '브라질리아', '살바도르'], 2]];
  const CITY = [['서울', 37.5665, 126.978], ['부산', 35.1796, 129.0756], ['제주', 33.4996, 126.5312]];
  const wmo = (c) => (c === 0 ? ['맑음', '☀️'] : c <= 2 ? ['구름 조금', '🌤️'] : c === 3 ? ['흐림', '☁️'] : c === 45 || c === 48 ? ['안개', '🌫️'] : (c >= 51 && c <= 67) || (c >= 80 && c <= 82) ? ['비', '🌧️'] : (c >= 71 && c <= 77) || c === 85 || c === 86 ? ['눈', '❄️'] : c >= 95 ? ['뇌우', '⛈️'] : ['알 수 없음', '❔']);

  // 앱마다 상태(state)를 따로 두고, 상태가 바뀌면 다시 그린다. Compose 와 같은 생각이다
  const st = { count: 0, amount: '', rate: '15', up: false, fav: new Set(), quiz: { i: 0, score: 0, sel: null, end: false }, todos: [{ t: '영어 단어 20개', d: false }, { t: '우산 챙기기', d: true }], weather: null };
  const row = ([n, r, s, e], i, link) => `<li><span class="pic">${e}</span>${link ? `<button type="button" class="go" data-go="${i}"><b>${n}</b><small>★ ${s} ${r}</small></button>` : `<div class="go"><b>${n}</b><small>★ ${s} ${r}</small></div>`}<button type="button" class="heart" data-fav="${i}" aria-pressed="${st.fav.has(i)}" aria-label="${n} 즐겨찾기">${st.fav.has(i) ? '❤️' : '🤍'}</button></li>`;
  const list = (link) => { view.innerHTML = `<h3>가 볼 만한 곳</h3><ul class="places">${PLACES.map((p, i) => row(p, i, link)).join('')}</ul>`;
    on('[data-fav]', 'click', (b) => { const i = +b.dataset.fav, top = view.scrollTop; st.fav.has(i) ? st.fav.delete(i) : st.fav.add(i); list(link); view.scrollTop = top; view.querySelector(`[data-fav="${i}"]`).focus({ preventScroll: true }); });
    on('[data-go]', 'click', (b) => { const [n, r, s, e] = PLACES[+b.dataset.go]; view.innerHTML = `<div class="bar"><button type="button" id="up" aria-label="뒤로">←</button><b>${n}</b></div><div class="mid"><span class="huge">${e}</span><h3>${n}</h3><p>${r}, ★ ${s}</p><p>목록에서 누른 여행지의 번호만 이 화면으로 넘어왔어요.</p></div>`; on('#up', 'click', () => list(true)); }); };

  const APPS = [
    ['카운터', '🔢', '08-counter', '상태와 버튼', () => {
      view.innerHTML = `<div class="mid"><output class="num">${st.count}</output><p>번 눌렀어요</p><div class="btns"><button type="button" class="tonal" data-n="-1">-1</button><button type="button" class="fill" data-n="1">+1</button></div><button type="button" class="line" data-n="0">초기화</button></div>`;
      on('[data-n]', 'click', (b) => { const n = +b.dataset.n; st.count = n ? Math.max(0, st.count + n) : 0; view.querySelector('.num').textContent = st.count; });
    }],
    ['명함', '🪪', '09-business-card', '레이아웃', () => { view.innerHTML = '<div class="mid card"><span class="face">🤖</span><h3>김민지</h3><p class="lime">Android 개발자</p><ul><li>📞 010-1234-5678</li><li>🔗 @minji_dev</li><li>✉️ minji@example.com</li></ul></div>'; }],
    ['팁 계산기', '💰', '10-tip-calculator', '입력과 계산', () => {
      view.innerHTML = `<h3>팁 계산기</h3><label>식사 금액<input id="amt" inputmode="numeric" value="${esc(st.amount)}" placeholder="50000"></label><label>팁 비율 (%)<input id="rate" inputmode="numeric" value="${esc(st.rate)}"></label><label class="sw"><span>100원 단위로 올림</span><input id="up" type="checkbox"${st.up ? ' checked' : ''}></label><div class="sum">팁 금액<output></output></div>`;
      const num = (t) => (t.trim() !== '' && Number.isFinite(+t) ? +t : 0);      // toDoubleOrNull() ?: 0.0
      const show = () => { let tip = num(st.rate) / 100 * num(st.amount); if (st.up) tip = Math.ceil(tip / 100) * 100; view.querySelector('output').textContent = '₩' + Math.round(tip).toLocaleString('ko-KR'); };
      on('#amt', 'input', (e) => { st.amount = e.value; show(); }); on('#rate', 'input', (e) => { st.rate = e.value; show(); }); on('#up', 'change', (e) => { st.up = e.checked; show(); });
      show();
    }],
    ['여행지', '🧳', '11-list', '목록', () => list(false)],
    ['화면 이동', '🗺️', '12-navigation', '목록에서 상세로', () => list(true)],
    ['수도 퀴즈', '❓', '13-viewmodel-quiz', 'ViewModel', function quiz() {
      const q = st.quiz;
      if (q.end) { view.innerHTML = `<div class="mid"><span class="huge">${q.score >= 80 ? '🎉' : '💪'}</span><h3>최종 점수: ${q.score} 점</h3><button type="button" class="fill" id="re">다시 하기</button></div>`; on('#re', 'click', () => { st.quiz = { i: 0, score: 0, sel: null, end: false }; quiz(); }); return; }
      const [text, opts, ans] = QUIZ[q.i];
      view.innerHTML = `<div class="between"><span>문제 ${q.i + 1} / 5</span><b>점수 ${q.score}</b></div><progress value="${q.i + 1}" max="5" aria-label="진행"></progress><h3 class="ask">${text}</h3><div class="opts">${opts.map((o, i) => `<button type="button" data-o="${i}" class="${q.sel === null ? '' : i === ans ? 'yes' : i === q.sel ? 'no' : 'dim'}">${o}${q.sel === null ? '' : i === ans ? ' (정답)' : ''}</button>`).join('')}</div>${q.sel === null ? '' : '<button type="button" class="fill next">다음</button>'}`;
      on('[data-o]', 'click', (b) => { if (q.sel !== null) return; q.sel = +b.dataset.o; if (q.sel === ans) q.score += 20; quiz(); view.querySelector('.next').focus(); });
      on('.next', 'click', () => { if (q.i === 4) q.end = true; else { q.i++; q.sel = null; } quiz(); view.querySelector('button').focus(); });
    }],
    ['할 일', '✅', '14-room-todo', '저장하기', function todo() {
      const order = st.todos.map((t, i) => [t, i]).sort((a, b) => a[0].d - b[0].d);
      view.innerHTML = `<form class="add"><input aria-label="새 할 일" placeholder="새 할 일 입력" maxlength="40"><button class="fill" aria-label="추가">+</button></form>${order.length ? '' : '<p>할 일이 없어요. 위에서 추가해 보세요!</p>'}<ul class="todos">${order.map(([t, i]) => `<li><label><input type="checkbox" data-t="${i}"${t.d ? ' checked' : ''}><span>${esc(t.t)}</span></label><button type="button" data-x="${i}" aria-label="${esc(t.t)} 지우기">🗑️</button></li>`).join('')}</ul>`;
      on('form', 'submit', (f, e) => { e.preventDefault(); const v = f.querySelector('input').value.trim(); if (v) { st.todos.unshift({ t: v, d: false }); todo(); view.querySelector('input').focus(); } });
      on('[data-t]', 'change', (c) => { const i = +c.dataset.t; st.todos[i].d = c.checked; todo(); view.querySelector(`[data-t="${i}"]`).focus(); });
      on('[data-x]', 'click', (b) => { st.todos.splice(+b.dataset.x, 1); todo(); view.querySelector('input').focus(); });
    }],
    ['날씨', '🌤️', '15-network-weather', '인터넷 연결', function weather(cityNo) {
      const no = typeof cityNo === 'number' ? cityNo : 0, [name, lat, lon] = CITY[no], call = (st.weather = {});
      const draw = (body) => { view.innerHTML = `<div class="mid sky"><div class="btns">${CITY.map((c, i) => `<button type="button" class="chip" data-c="${i}" aria-pressed="${i === no}">${c[0]}</button>`).join('')}</div>${body}</div>`; on('[data-c]', 'click', (b) => weather(+b.dataset.c)); on('#retry', 'click', () => weather(no)); };
      draw('<span class="spin" role="status" aria-label="불러오는 중"></span>');
      const ctl = new AbortController(), late = setTimeout(() => ctl.abort(), 8000);
      fetch(`https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code`, { signal: ctl.signal })
        .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(({ current: w }) => { if (st.weather !== call) return; const [t, e] = wmo(w.weather_code); draw(`<h3>${name}</h3><span class="huge">${e}</span><output class="num">${w.temperature_2m}°</output><p>${t}</p><div class="between"><span>바람<br><b>${w.wind_speed_10m} km/h</b></span><span>습도<br><b>${w.relative_humidity_2m}%</b></span></div>`); })
        .catch(() => { if (st.weather === call) draw('<p>인터넷 연결을 확인해 주세요.</p><button type="button" class="line" id="retry">다시 시도</button>'); })
        .finally(() => clearTimeout(late));
    }],
  ];

  function home(focus) {
    st.weather = null;
    phone.dataset.app = '';
    view.innerHTML = `<div class="launcher">${APPS.map(([n, e], i) => `<button type="button" data-a="${i}"><span>${e}</span>${n}</button>`).join('')}</div>`;
    on('[data-a]', 'click', (b) => open(+b.dataset.a));
    info.innerHTML = '아이콘을 눌러 보세요. 책을 따라 하면 여러분이 만들게 될 앱입니다.';
    if (typeof focus === 'number') view.querySelector(`[data-a="${focus}"]`).focus();
  }
  let now = 0;
  function open(i) {
    now = i;
    const [name, , page, what, draw] = APPS[i];
    st.weather = null;
    phone.dataset.app = page.slice(0, 2);
    view.scrollTop = 0;
    draw();
    info.innerHTML = `<b>${name}</b>에서 배우는 것: ${what}. <a href="${base}${page}/">${Number(page.slice(0, 2))}장에서 만들기</a>`;
  }
  phone.querySelector('.phone-home').addEventListener('click', () => home(now));
  home();
})();
