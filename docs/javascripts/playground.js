/* 레이아웃 실험실: Compose 의 배치 규칙을 브라우저로 흉내 낸다 */
(function () {
  const code = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\/\/.*$/gm, (c) => `<i>${c}</i>`);

  // ---- 1. 정렬
  const A = document.getElementById('lab-align'), s = { box: 'Column', arr: 'Center', ali: 'CenterHorizontally' };
  const ARR = { Column: ['Top', 'Center', 'Bottom', 'SpaceBetween', 'SpaceAround', 'SpaceEvenly', 'spacedBy(8.dp)'], Row: ['Start', 'Center', 'End', 'SpaceBetween', 'SpaceAround', 'SpaceEvenly', 'spacedBy(8.dp)'] };
  const ALI = { Column: ['Start', 'CenterHorizontally', 'End'], Row: ['Top', 'CenterVertically', 'Bottom'] };
  const FLEX = { Top: 'flex-start', Start: 'flex-start', Center: 'center', CenterHorizontally: 'center', CenterVertically: 'center', Bottom: 'flex-end', End: 'flex-end', SpaceBetween: 'space-between', SpaceAround: 'space-around', SpaceEvenly: 'space-evenly' };
  const pick = (name, list, now) => `<fieldset><legend>${name}</legend>${list.map((v) => `<label><input type="radio" name="${name}" value="${v}"${v === now ? ' checked' : ''}><span>${v}</span></label>`).join('')}</fieldset>`;
  function align(focus) {
    const col = s.box === 'Column';
    A.innerHTML = `<div class="lab-ctl">${pick('레이아웃', ['Column', 'Row'], s.box)}${pick(col ? 'verticalArrangement (쌓는 방향)' : 'horizontalArrangement (쌓는 방향)', ARR[s.box], s.arr)}${pick(col ? 'horizontalAlignment (반대 방향)' : 'verticalAlignment (반대 방향)', ALI[s.box], s.ali)}</div>
      <div class="lab-out"><div class="screen" style="flex-direction:${col ? 'column' : 'row'};justify-content:${FLEX[s.arr] || 'flex-start'};align-items:${FLEX[s.ali]};gap:${s.arr.startsWith('spaced') ? '8px' : 0}"><b>A</b><b>B</b><b>C</b></div>
      <pre>${code(`${s.box}(
    modifier = Modifier.fillMaxSize(),
    ${col ? 'vertical' : 'horizontal'}Arrangement = Arrangement.${s.arr},
    ${col ? 'horizontal' : 'vertical'}Alignment = Alignment.${s.ali}
) {
    Tile("A"); Tile("B"); Tile("C")
}`)}</pre></div>`;
    if (focus) A.querySelector(`input[name="${CSS.escape(focus[0])}"][value="${CSS.escape(focus[1])}"]`)?.focus();
  }
  A.addEventListener('change', (e) => {
    const n = e.target.name, v = e.target.value;
    if (n === '레이아웃') {          // 같은 뜻의 이름으로 옮긴다
      const i = ARR[s.box].indexOf(s.arr), j = ALI[s.box].indexOf(s.ali);
      s.box = v; s.arr = ARR[v][i]; s.ali = ALI[v][j];
    } else if (n.includes('Arrangement')) s.arr = v; else s.ali = v;
    align([n, v]);
  });
  align();

  // ---- 2. Modifier: 바깥에서 안으로 한 겹씩
  const M = document.getElementById('lab-mod'), MAX = 240;
  const KIND = {
    'size(140)': { code: '.size(140.dp)', size: 140 }, 'size(80)': { code: '.size(80.dp)', size: 80 },
    padding: { code: '.padding(24.dp)', pad: 24 },
    초록: { name: 'background 초록', code: '.background(Color(0xFF3DDC84))', bg: '#3DDC84' }, 노랑: { name: 'background 노랑', code: '.background(Color(0xFFFFD54F))', bg: '#FFD54F' },
    clip: { name: 'clip 둥글게', code: '.clip(RoundedCornerShape(24.dp))', clip: 24 }, border: { code: '.border(4.dp, Color.Black)', border: 4 },
  };
  let list = ['초록', 'padding', '노랑'];
  // 부모가 준 크기 범위(min~max) 안에서 크기를 정한다. 그래서 size 를 두 번 쓰면 바깥(위쪽)이 이긴다
  function lay(mods, min, max) {
    if (!mods.length) { const c = (n) => Math.min(max, Math.max(min, n)); return { w: c(56), h: c(28), html: '<span>글자</span>' }; }
    const m = KIND[mods[0]], rest = mods.slice(1);
    if (m.size) { const v = Math.min(max, Math.max(min, m.size)); return lay(rest, v, v); }
    if (m.pad) {
      const r = lay(rest, Math.max(0, min - 2 * m.pad), Math.max(0, max - 2 * m.pad));
      return { w: r.w + 2 * m.pad, h: r.h + 2 * m.pad, html: `<div style="position:absolute;left:${m.pad}px;top:${m.pad}px;width:${r.w}px;height:${r.h}px">${r.html}</div>` };
    }
    const r = lay(rest, min, max), full = 'position:absolute;inset:0;';
    r.html = m.bg ? `<div style="${full}background:${m.bg}"></div>${r.html}`
      : m.clip ? `<div style="${full}border-radius:${m.clip}px;overflow:hidden">${r.html}</div>`
        : `${r.html}<div style="${full}border:${m.border}px solid #000"></div>`;
    return r;
  }
  function mod(say) {
    const r = lay(list, 0, MAX);
    M.innerHTML = `<div class="lab-ctl"><ol class="chain">${list.map((k, i) => `<li><code>${KIND[k].code.replace('Color(0xFF3DDC84)', '초록').replace('Color(0xFFFFD54F)', '노랑')}</code><button type="button" data-up="${i}"${i ? '' : ' disabled'} aria-label="${KIND[k].name || k} 위로">▲</button><button type="button" data-down="${i}"${i < list.length - 1 ? '' : ' disabled'} aria-label="${KIND[k].name || k} 아래로">▼</button><button type="button" data-del="${i}" aria-label="${KIND[k].name || k} 빼기">빼기</button></li>`).join('') || '<li>아래에서 하나를 더해 보세요.</li>'}</ol>
      <p class="adds">더하기 ${Object.keys(KIND).map((k) => `<button type="button" data-add="${k}"${list.length > 7 ? ' disabled' : ''}>${KIND[k].name || k}</button>`).join('')}</p></div>
      <div class="lab-out"><div class="screen mod"><div style="position:relative;width:${r.w}px;height:${r.h}px">${r.html}</div></div>
      <p class="muted" aria-live="polite">전체 크기 ${r.w} × ${r.h} dp</p><pre>${code(`Text(\n    text = "글자",\n    modifier = Modifier\n${list.map((k) => '        ' + KIND[k].code).join('\n')}\n)`)}</pre></div>`;
    if (say) (M.querySelector(say + ':not(:disabled)') || M.querySelector('button'))?.focus();
  }
  M.addEventListener('click', (e) => {
    const d = e.target.closest('button')?.dataset;
    if (!d) return;
    const swap = (i, j) => { [list[i], list[j]] = [list[j], list[i]]; };
    if (d.up) { const i = +d.up; swap(i, i - 1); mod(`[data-up="${i - 1}"]`); }
    else if (d.down) { const i = +d.down; swap(i, i + 1); mod(`[data-down="${i + 1}"]`); }
    else if (d.del) { list.splice(+d.del, 1); mod('[data-del]'); }
    else if (d.add) { list.push(d.add); mod(`[data-add="${d.add}"]`); }
  });
  mod();
})();
