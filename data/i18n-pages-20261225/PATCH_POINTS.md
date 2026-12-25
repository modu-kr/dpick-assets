# 지니 전달용 코드 패치 포인트 — 5개 페이지·기사 상세 미번역 제거 (2026-12-25)

기준 라이브: `i18n.js?v=20261225a66-1`, `app.js?v=20261225a66`, 자산 `v20261225a66-1`(추정, HTML `?v=`에서 수집).
패치 JSON만으로 해결되는 것(P0-A)과 코드 수정이 필요한 것(P0-B)을 나눈다.

---

## P0-A. 팩 JSON 적용만으로 해결 (코드 0줄)

패치 파일은 모두 `{"한국어 원문": "번역문"}` 평탄 DICT — 기존 팩 JSON에 그대로 `Object.assign`/병합하면 된다.

| 파일 | 병합 대상 | 키 수 | 대상 언어 |
|---|---|---:|---|
| `patches/by_pack/{lang}.ui.patch.json` | `/assets/i18n/{lang}/ui.json` | 244 | 9개 전부 |
| `patches/by_pack/{lang}.home.patch.json` | `/assets/i18n/{lang}/home.json` | 118 | zh, km, fr, ru |
| `patches/by_pack/{lang}.articles-index.patch.json` | `/assets/i18n/{lang}/articles-index.json` | 98 | 9개 전부 |
| `patches/by_pack/{lang}.articles.patch.json` | `/assets/i18n/{lang}/articles.json` | 3,829 | zh, km, fr, ru |
| `patches/{lang}.patch.json` | 위 4개 통합 1파일 (검수·일괄 적용용) | 342 / 4,171 | 9개 전부 |

`ui.patch.json`에는 **`home` 팩 118키가 함께 들어 있다**(en/ja/th/lo/vi는 기존 번역 재사용). 이유: `home` 팩은 `/`에서만 로드되어 `/community`·`/deals`·`/ranking`·`/original`에서 공용 위젯 31~36키가 en에서도 미번역이었다. `ui`는 6개 페이지 모두에서 로드되므로 이 중복만으로 전 페이지가 메워진다.

### (선택) `i18n.js` `detectPagePacks()` — `home`을 공용으로 승격
`i18n.js` 약 190행:
```js
function detectPagePacks() {
  var list = ["ui"];                 // ← ["ui", "home"] 로 바꾸면 home 키를 전 페이지에서 로드
  ...
  if (p === "/") { add("home"); add("articles-index"); }
```
위처럼 바꾸면 `ui.patch`의 home 중복 키 없이도 4개 페이지가 해결된다(대신 모든 페이지에서 home.json ~10KB 추가 로드). 둘 중 하나만 해도 되고, 둘 다 해도 무해하다.

---

## P0-B. `i18n.js` — 동적 문구 18개 RX 규칙 추가

`i18n.js`의 `var RX = [ ... ];`(약 345~390행) 끝에 아래를 추가한다. 규칙 id별 언어 템플릿은 `patches/templates/{lang}.rules.json`(18키), 규칙 정의(정규식·그룹)는 `patches/templates/rules.json`.

```js
// ---- 2026-12-25: 5개 페이지 + 기사 상세 동적 문구 (templates/{lang}.rules.json)
[/^(\d+)\s*분\s*읽기$/, "readMin", true],
[/^(\d+)\s*분\s*·\s*(\d{1,2})\.(\d{1,2})$/, "cardMeta", true],
[/^최대혜택가\s*([\d,]+원)$/, "bestPrice", true],
[/^(.+?)\s*베스트\s*(\d+)위$/, "storeBest", true],
[/^(\d+)%\s*할인으로\s*([\d,]+원)\s*—\s*(.+)$/, "rankPointA", true],
[/^(\d+)%\s*할인가\s*([\d,]+원)\s*—\s*(.+)$/, "rankPointB", true],
[/^(.+?)\s*베스트\s*(\d+)위\s+(.+?)\s*—\s*([\d,]+원),\s*(.+)$/, "rankPointC", true],
[/^언어 선택 \/ Language \(현재: (.+)\)$/, "langBtnTitle", true],
[/^언어 선택 \(현재: (.+)\)$/, "langBtnAria", true],
[/^(\d{4})년\s*(\d{1,2})월\s*(\d{1,2})일\s*(\d{1,2}:\d{2})$/, "artDate", true],
[/^놀이터\s*(\d+)$/, "playCount", true],
[/^계산기\s*(\d+)$/, "calcCount", true],
[/^기준일\s*(.+?)\s*KST\s*·\s*출처\s*(\d+)곳\s*\((.+)\)$/, "dealState", true],
[/^작성: 디픽 에디터 · 기준일 (\d{4}-\d{2}-\d{2}) · 가격·할인율은 오늘의 쇼핑랭킹100\((.+?) KST\)과 커뮤니티 핫딜 수집값 기준이며, 구매 전 판매처에서 가격 확인 후 구매하세요\.$/, "dealMeta", true],
[/^발행\s*(.+?)\s*·\s*확인\s*(.+?)\s*KST$/, "srcMeta", true],
[/^확인\s*(.+?)\s*KST$/, "srcMetaChecked", true],
[/^AI 생성 연출 이미지 — (.+)$/, "aiAlt", true],
[/^리뷰\s*([\d.]+만?)\s*개가\s*증명하는\s*스테디셀러$/, "reviewSteady", true]
```

`RULES_TXT[lang]`(약 47~105행)에 `templates/{lang}.rules.json`의 18개 값을 병합하면 된다. 템플릿은 `{n} {p} {s} {t} {d} {m} {dd} {note} {name} {src} {x} {y} {c} {title} {day} {rk}` 플레이스홀더를 사용한다.

`applyRules()`(약 392~440행)는 현재 `T[id].replace("{n}", m[1])`처럼 1개 그룹만 치환한다. 다중 그룹용으로 아래 형태의 일반 치환을 추가:

```js
// applyRules() 안, 기존 if-chain 뒤에 추가
var RULE_VARS = {
  readMin: ["n"], cardMeta: ["m","d","dd"], bestPrice: ["p"], storeBest: ["s","n"],
  rankPointA: ["d","p","note"], rankPointB: ["d","p","note"], rankPointC: ["s","n","name","p","note"],
  langBtnTitle: ["x"], langBtnAria: ["x"], artDate: ["y","m","d","t"],
  playCount: ["n"], calcCount: ["n"], dealState: ["t","n","s"], dealMeta: ["day","rk"],
  srcMeta: ["p","c"], srcMetaChecked: ["c"], aiAlt: ["title"], reviewSteady: ["x"]
};
function fillTpl(id, m) {
  var T = RULES_TXT[LANG]; if (!T || T[id] == null) return null;
  var vars = RULE_VARS[id] || [], out = T[id];
  for (var i = 0; i < vars.length; i++) {
    var g = m[i + 1] == null ? "" : m[i + 1];
    // 하위 문구는 재귀 번역 (매장명·메모·제목 등)
    if (id === "storeBest" && i === 0) g = translateCore(g) || g;
    if ((id === "rankPointA" || id === "rankPointB") && i === 2) g = translateCore(g) || g;
    if (id === "rankPointC") {
      if (i === 0) g = fillTpl("storeBest", [null, g, m[2]]) || g;   // "{매장} 베스트 {n}위" → storeBest
      if (i === 2) g = translateCore(g) || g;                        // 상품명
      if (i === 4) g = translateCore(g) || g;
    }
    if (id === "dealState" && i === 2) g = translateCore(g) || g;
    if (id === "aiAlt" && i === 0) g = translateCore(g) || g;
    out = out.replace(new RegExp("\\{" + vars[i] + "\\}", "g"), g);
  }
  return out;
}
// RX 루프에서: var id = RX[i][1]; if (RULE_VARS[id]) return fillTpl(id, m);
```
> `storeBest`의 매장명(`쿠팡 판매량`, `이마트몰`, `아이허브`, `예스24`, `롯데온`, `G마켓`, `하이마트`)은 `ui.patch`에 단독 키로 들어 있다(`쿠팡 판매량`은 신규). `rankPointA/B/C`의 메모 문구(`다 떨어지기 전에 쟁여두기 좋은 생필품` 등 9개, `리뷰 10.3만 개가 증명하는 스테디셀러`는 `reviewSteady` 규칙)도 `ui.patch` 키로 포함되어 `translateCore` 재귀 호출로 번역된다.

### `i18n.js:655` — #langBtn title/aria 조립 문자열
현재: `aria-label="언어 선택 (현재: ' + escHtml(cur.native) + ')" title="언어 선택 / Language (현재: ' + escHtml(cur.native) + ')"`
→ `DPickI18n.t('langBtnTitle', {x: cur.native})` / `t('langBtnAria', {x: cur.native})`로 생성하거나, 위 RX 규칙(`langBtnTitle`/`langBtnAria`)이 DOM 치환 단계에서 처리하도록 두면 된다. (attr 번역 대상은 `placeholder/title/aria-label/alt/value` — `translateAttrs`가 이미 처리.)

---

## P0-C. `app.js` — 하드코딩 한국어 문자열 (규칙으로 커버되지만, 코드 정리가 더 안전한 곳)

| 줄 | 현재 코드 | 권장 |
|---:|---|---|
| 1555 | `'<span class="rac-cat">' + esc(a.readMinutes \|\| 4) + '분 읽기</span>'` | `DPickI18n.t('readMin', {n: a.readMinutes \|\| 4})` (RX `readMin`로도 커버됨) |
| 1405 | `'<span class="rank-benefit">최대혜택가 ' + esc(rankWon(it.benefitPrice)) + '</span>'` | `DPickI18n.t('bestPrice', {p: rankWon(it.benefitPrice)})` |
| 679, 695 | `title="' + esc(k.tag) + ' 글 모아보기"` | `DPickI18n.t('tickerTitle', {x: DPickI18n.translate(k.tag)})` — 규칙 추가 필요(`^(.+?)\s*글 모아보기$` → `tickerTitle`, 템플릿 예: `More {x} posts`). 태그 10종(`여행, 스타트업, 식품, 교육, 핫딜, 정책, AI, 부동산, 투자, 물가`)은 `ui.patch`에 기존 번역 존재(`AI`는 신규 추가). |
| 1602 | `upd.textContent = "기준일 " + state.feeds.generatedAtKst + " · 출처 " + srcNames.length + "곳 (" + ... + ")"` | RX `dealState`로 커버(문자열 형태 동일). |
| 1607 | `metaLine.textContent = "작성: 디픽 에디터 · 기준일 " + kstDay + " · 가격·할인율은 오늘의 쇼핑랭킹100(" + rankKst + ")과 커뮤니티 핫딜 수집값 기준이며, 구매 전 판매처에서 가격 확인 후 구매하세요."` | RX `dealMeta`로 커버. |
| 908, 925 | `tb-glyph` (`쿠`, `롯`, `옥`, `뽐`, `오늘`) | `ui.patch` 단독 키(수동 번역: en C/L/A/P/Today 등)로 DOM 치환됨. |
| 1418, 1422 | `esc(it.sourceLabel)`, `esc(it.point \|\| "")` — `/data/ranking100.json` 값 그대로 출력 | RX `storeBest`/`rankPointA·B·C`로 DOM 단계에서 번역됨. 데이터 생성기 쪽에서도 `sourceLabel`·`point`를 언어별로 만들 거면 별도 트랙. |

> `tickerTitle` 규칙은 `templates/rules.json`에 포함돼 있지 않다(스캔에서 attr 샘플 `여행 글 모아보기` 10개는 `ui.patch`에 **완성 키**로 들어가 현재 바로 번역됨). 태그가 바뀌면 RX가 안전 — 필요 시 추가.

---

## P1. 서버 렌더 문자열 (팩 키 추가만으로 처리 — 코드 수정 불필요)
- `핵심 포인트`(기사 `div.orig-points-title`), `발행 … · 확인 … KST`/`확인 … KST`(`span.src-meta`), 기사 날짜 `<time>2026년 12월 24일 21:00</time>` — HTML을 만드는 Worker 템플릿에서 출력되는 텍스트 노드라, `articles.patch`/`ui.patch` 키와 RX 규칙(`artDate`, `srcMeta`, `srcMetaChecked`)이 있으면 그대로 번역된다.
- `<meta name="description">`, `<title>`은 i18n.js `translateMeta`가 팩 키로 치환(en/ja/th/lo/vi는 `home` 팩에 있었으나 zh/km/fr/ru는 빈 팩이라 미번역 → `home.patch`로 해결).

## P2. 남은 것 (콘텐츠 트랙, 범위 밖)
- **기사 상세 본문(12-24~25 신규 50편)**: `articles` 팩이 12-23 이전 3,829키만 보유 → 신규 50편의 제목·요약·문단·표·출처는 9개 언어 모두 한국어. 별도 콘텐츠 번역(제목 50+요약 48은 이번 `articles-index.patch`로 커버, 본문은 미포함).
- **동적 데이터 문구의 완전 현지화**: `/data/ranking100.json`의 `point`(상품별 자유 문구)는 규칙으로 대부분 번역되지만, 상품명 자체와 `오늘 제철 그대로` 같은 상품별 메모는 데이터 문구라 규칙이 못 잡는 경우가 있다.
- **잔존 한글 경고 132건**(체크리스트 W1): 번역문 안 고유명사·URL·일부 MT 파편(km 32·ru 56·zh 29·fr 10·en 5). 금지 브랜드 0.
