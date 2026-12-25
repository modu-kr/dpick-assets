# dpick.net — 5개 페이지·기사 상세 다국어 미번역 매핑표 (2026-12-25)

- 대상: `https://dpick.net` 라이브 `v20261225a66-1` (`i18n.js?v=20261225a66-1`, `app.js?v=20261225a66`)
- 대상 화면: `/`(홈), `/community`, `/deals`, `/ranking`, `/original`, `/articles/*`(기사 상세 UI 라벨)
- 대상 언어: `ko` 원문 + `en, ja, zh, th, lo, km, fr, ru, vi` 9개 (§i18n.js `LANGS`)
- 기계 판독용 원본: `MAPPING_TABLE.json` / `catalog_ui.json` / `scan_stats.json`

## 1. 한눈에 보기

| 구분 | 건수 | 처리 | 패치 파일 |
|---|---:|---|---|
| 기존 팩 키 누락 — `ui` (브랜드 개편 전후 키 불일치) | 43행 (언어별 11키) | 9개 언어 번역 | `by_pack/{lang}.ui.patch.json` |
| 기존 팩 키 누락 — `home` (zh/km/fr/ru 빈 팩 118키) | 118키 × 4언어 | 4개 언어 번역 + 전 페이지용으로 ui에도 수록 | `by_pack/{lang}.home.patch.json` |
| 기존 팩 키 누락 — `articles` (zh/km/fr/ru 빈 팩 3,829키) | 3,829키 × 4언어 | 4개 언어 전체 번역 | `by_pack/{lang}.articles.patch.json` |
| 신규 정적 UI 키 (팩에 아예 없음) | 106키 × 9언어 (+보조 10키: `쿠팡 판매량`·메모 문구 9) | 9개 언어 번역 | `by_pack/{lang}.ui.patch.json` |
| 동적 JS·데이터 문구(템플릿) | 규칙 18종 (샘플 68개) | 규칙(RX) + 언어별 템플릿 | `templates/rules.json`, `templates/{lang}.rules.json` |
| 매거진 신규 글 제목·요약 (`articles-index`) | 98키(제목 50·요약 48) × 9언어 | 9개 언어 번역 | `by_pack/{lang}.articles-index.patch.json` |
| **번역 제외** — 외부 커뮤니티 글·상품명·출처 필터·해시태그 | 151문자열 | 원문 유지(저작물·상품 데이터) | — |
| **번역 제외** — 기사 상세 본문(제목·요약·문단·표·출처) | 84문자열(1편 기준) | 콘텐츠 번역 트랙(범위 밖) | `articles.patch`(기존 팩 빈 언어만) |
| **번역 제외** — 매거진 카드 alt `AI 생성 연출 이미지 — {제목}` | 180문자열 | `aiAlt` 규칙 + 제목 번역 재사용 | templates |
| **제외** — `한국어`(언어 선택기의 원어 표기) | 1 | 원어 표기 유지 | — |

## 2. 스캔에서 드러난 구조적 원인 5가지

1. **zh/km/fr/ru `home`·`articles` 팩이 빈 파일(`{}`)** — `/`의 홈 전용 문구 118키와 기사 상세 본문 3,829키가 4개 언어에서 100% 한국어.
2. **`home` 팩은 `/`에서만 로드** (`i18n.js` `detectPagePacks()`; `/community`·`/deals`·`/ranking`·`/original`은 `ui + articles-index`만 로드) — 그래서 **en/ja/th/lo/vi에서도** 공용 위젯(빠른 이동·피클/뮤즈 배너·계산기 그리드·페스티벌 칩·footer 고지 등) 31~36키가 다른 네 페이지에서 미번역으로 남는다. → 해결: 이 118키를 `ui.patch.json`에 중복 수록(엔진 수정 없이 즉시 해결) + `detectPagePacks`에 `home` 추가 권장.
3. **브랜드 표기 변경으로 ui 키가 언어별로 갈라짐** — zh/km/fr/ru의 `ui.json`은 구표기 `디픽넷 (DPick)` 키 11개, en/ja/th/lo/vi는 신표기 `디픽넷` 키 11개만 보유. 라이브 HTML은 두 표기가 섞여 출력 → 서로 없는 11키씩 미번역(© 고지·<title>·`— 디픽넷 핫딜` 등). → 두 표기 키 모두 패치에 수록.
4. **동적 문구가 `app.js`·데이터에서 조립됨** — `4분 읽기`, `최대혜택가 55,010원`, `이마트몰 베스트 1위`, `79% 할인으로 8,400원 — …`, `작성: 디픽 에디터 · 기준일 …`, `언어 선택 / Language (현재: English)` 등은 완성 문자열이 팩 키와 일치하지 않아 `translateCore`가 통과시키지 못한다 → 18개 RX 규칙으로 커버(§4).
5. **매거진 50편이 `articles-index` 팩(145편=290키) 이후 추가됨** — `/original` 카드 24편 전부가 팩에 없어 제목·요약이 9개 언어 모두 미번역. → 98키 추가 번역.

## 3. 세부 매핑

### 3.1 기존 팩 키 누락 (브랜드 표기 갈림, 11키 × 9언어)
누락 언어: en·ja·th·lo·vi → 구표기 `디픽넷 (DPick)` 키 11개 / zh·km·fr·ru → 신표기 `디픽넷` 키 11개.
대상: `© 2026 디픽넷 (DPick). 본 서비스는…`, `© 2026 디픽넷 (DPick). 디픽매거진은…`, `디픽넷 — 오늘의 이슈·…`, `디픽매거진 — 오늘의 이슈·정부혜택·추천템 | 디픽넷`, `— 디픽넷 (DPick) 핫딜`, `핫딜을 찾을 수 없습니다 — 디픽넷`, `© 2026 디픽넷 (DPick). 이 게시글은…`, `디픽넷(DPick)에서 직접 계산해 보세요 → …` 등.

### 3.2 `home` 팩 118키 (zh/km/fr/ru)
en.home.json의 키 118개 전체(빠른 이동·놀이터18/계산기21·피클 초대 배너·뮤즈 초대코드·계산기 카드 12종 제목/설명/태그·홈 섹션 설명·면책·제휴 고지·메타 타이틀/설명 등). 키 목록은 `patches/by_pack/zh.home.patch.json`의 키 = 원문.

### 3.3 `articles` 팩 3,829키 (zh/km/fr/ru)
기존 en/ja/th/lo/vi `articles.json`의 키 3,829개(기사 본문 문단·소제목·표·출처·이미지 대체텍스트)를 zh/km/fr/ru로 번역. (`by_pack/{lang}.articles.patch.json`)

### 3.4 신규 정적 UI 키 106개 (전 언어, `ui` 팩에 추가)
주요 항목(전체 목록은 `MAPPING_TABLE.json`의 `groups.new_ui_keys`):

| 원문 | 위치(컨테이너) | 상태 |
|---|---|---|
| `핵심 포인트` | 기사 상세 `div.orig-points-title` | 키 없음 |
| `알리익스프레스에서 보기 →` / `알리익스프레스에서 찾기` | `span.ali-card-cta` / `a.rank-buy` | 키 없음 |
| `가격·재고·배송 조건은 판매처 페이지에서 확인하세요. …` | `p.ali-note` | 키 없음 |
| `커뮤니티 반응과 할인 폭을 기준으로 추린 실시간 특가입니다. …` | `/deals` `p.hero-sub` | 키 없음 |
| `지금 연동된 제휴 특가가 없습니다` / `오늘의 쇼핑랭킹100에서 판매처별 …` | `p.empty-title` / `p.empty-desc` | 키 없음 |
| `디픽넷 콘텐츠` / `해외·한국생활 가이드` / `디픽넷 콘텐츠·가이드` | footer `span.fg-title`, aria-label | 키 없음 |
| `한국 eSIM 비교`, `인천공항→서울 교통·교통카드`, `한국 여행자보험`, `한국 첫 90일 체크리스트`, `한국 쇼핑·택스리펀드`, `한국 편의점 가이드`, `한국 한 달 생활비 계산`, `2027 코리아그랜드세일`, `피클·뮤즈 초대장`, `저작권·게시 중단`, `인천공항→서울 이동 가이드` | footer 가이드 링크 | 키 없음 |
| 계산기 카드 12종 제목(`연금저축·IRP 세액공제 계산기` …) + 설명 12개 + 키워드 태그 22개(`실업급여`…`기념일`) | `h3`, `p`, `span` (전 페이지 공용 위젯) | 키 없음 |
| `dp-dw` 다운로드 위젯: `ISA 절세 비교` 등 5 + `연말정산 환급금, 3분이면 계산 끝` + `10개`·`24종`·`무료`·`진행 중`·`코리아 페스티벌` | `span.dp-dw-*` | 키 없음 |
| `금융·생활 계산기 24종` (aria-label), `분류 전체 보기`, `메타 뮤즈 초대코드 안내`, `놀이터 18코너 바로가기`, `빠른 이동`(zh/km/fr/ru) | aria-label | 일부 키 없음 |
| `디픽넷 (DPick) RSS`, `디픽넷(DPick)은 커뮤니티 인기글, …`(meta description) | `<link title>`, `meta` | 키 없음 |
| 거래처 이니셜 `쿠` `롯` `옥` `뽐` `오늘` | `span.tb-glyph` | 수동 번역(§오버라이드) |

### 3.5 동적 템플릿 18종 (§`templates/rules.json`, `templates/{lang}.rules.json`)

| id | 라이브 한국어 예 | 위치 | 원인 |
|---|---|---|---|
| `readMin` | `4분 읽기` | `app.js:1555` `rac-cat` | `esc(a.readMinutes) + '분 읽기'` |
| `cardMeta` | `8분 · 12.24` | `orig-card-meta` | 조립 문자열 |
| `bestPrice` | `최대혜택가 55,010원` | `app.js:1405` `rank-benefit` | `'최대혜택가 ' + rankWon()` |
| `storeBest` | `쿠팡 판매량 베스트 3위` | `app.js:1418` `rank-src` | `/data/ranking100.json`의 `sourceLabel` |
| `rankPointA` | `79% 할인으로 8,400원 — 다 떨어지기 전에 쟁여두기 좋은 생필품` | `app.js:1422` `rank-point` | `ranking100.json`의 `point` |
| `rankPointB` | `22% 할인가 10,550원 — 리뷰 11.4만 개가 증명하는 스테디셀러` | 〃 | 〃 |
| `rankPointC` | `이마트몰 베스트 1위 감귤 3kg — 15,980원, 오늘 제철 그대로` | 〃 | 〃 |
| `langBtnTitle` / `langBtnAria` | `언어 선택 / Language (현재: English)` | `i18n.js:655` `#langBtn` | 조립 문자열 |
| `artDate` | `2026년 12월 24일 21:00` | 기사 상세 `<time>` (서버 렌더) | 날짜 포맷 |
| `srcMeta` / `srcMetaChecked` | `발행 2026-12-24 · 확인 2026-12-24 21:20 KST` | `span.src-meta` (서버 렌더) | 조립 문자열 |
| `dealState` | `기준일 2026-12-25 11:30 KST · 출처 3곳 (…)` | `p#dealUpdated` (`app.js:1602`) | `"기준일 " + …` |
| `dealMeta` | `작성: 디픽 에디터 · 기준일 2026-12-25 · 가격·할인율은 …` | `p#dealMetaLine` (`app.js:1607`) | 템플릿 리터럴 |
| `playCount` / `calcCount` | `놀이터18` / `계산기21` | `a.qb-item` | 숫자 포함 하드코딩 |
| `aiAlt` | `AI 생성 연출 이미지 — {제목}` | `img[alt]` (orig-card) | 접두어 + 제목 |
| `reviewSteady` | `리뷰 10.3만 개가 증명하는 스테디셀러` | `ranking100.json` `point` 내부 문구 | 조립 |

### 3.6 `articles-index` 신규 98키 (9개 언어)
live `/data/articles.json` 194편 중 `articles-index` 팩에 없는 50편의 `title`·`summary`. 예: `오늘 밤 11시·새벽 1시까지…서울 크리스마스 빛 축제·스케이트장`, `2027년 첫 해 포항 호미곶서 오전 7시 33분…제29회 해맞이축전 밤샘 일정`, `겨울철 난방 매트 3종 비교 — …` 등. 전체 키 = `by_pack/{lang}.articles-index.patch.json`.

### 3.7 번역 제외 목록 (근거)
- **외부 피드/상품 데이터 151**: 커뮤니티 글 제목(`a.card-link`, `span.t3-title`, `a.top3-item`), 상품명(`h3.rank-title`, 사이드 랭킹 `a`), 출처 필터 `option`(`재정경제부 보도자료 (24)` …), 카테고리 해시태그 `button.chip`(`#주방용품`). 저작물·상품 원문이므로 번역하지 않는다.
- **기사 상세 본문 84(1편 기준)**: `h1.art-title`·`p.art-summary`·`h2.art-h`·`p.art-para`·표(`th`,`div.benefit-*`)·`span.src-used`·`span.src-meta`·`a`(출처 링크)·이미지 alt. 이는 `articles` 팩(콘텐츠 번역)이 담당한다. 현재 팩은 12-23 이전 3,829키만 보유 → **12-24~25 신규 50편 본문은 전 언어 미번역**(별도 콘텐츠 번역 트랙 필요).
- **`한국어`**: 언어 선택기 원어 표기(번역 금지).
