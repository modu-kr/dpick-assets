# 디픽넷 checkedAtKst 누락 148편 · 범위 서식 56편 표준화 패치안 — 2026-12-31

- **패치 데이터**: `data/dpick-checked-at-kst-patch-20261231.json` (schema `dpick-patch/checked-at-kst-normalize-v1`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · 444편 · `updatedAt` `2026-12-30T06:49:52Z` · 9,695,258 B · SHA-256 `d96da2589f161f51b6a4768f34328b8880ca9cda152cf0e2826aef64e3f36c36` (조회 2026-12-31 05:14 KST)
- **감사 연결**: `data/dpick-adsense-readiness-audit-20261231.json` (커밋 `f6e7e5ac`, SHA-256 `c229c69b77597152046edf55cdd1030a63f40d5f807bd4ec5dff3e05a185df04`)의 P0-3 — 누락 148편 · 범위 서식 56편 목록과 스냅샷 실측이 그대로 일치했다.
- **생성 시각**: 2026-12-31 05:17 KST
- **상태**: 스테이징 패치안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 바뀌는 필드는 `checkedAtKst` 하나뿐이다.
- **규모**: 204편 (범위 서식 정규화 56 + 누락 보정 148)

## 한눈에 보기

| 구분 | 편수 | 처리 | 결과 형식 | 근거 등급 |
|---|---:|---|---|---|
| 범위 서식 `YYYY-MM-DD HH:MM~HH:MM KST` | 56 | 범위 종료 시각을 단일 확인 시각으로 채택 | `YYYY-MM-DD HH:mm KST` | A |
| 누락 — `checkedAt` 날짜 있음 | 6 | checkedAt 날짜 그대로 | `YYYY-MM-DD KST` | B |
| 누락 — `sources[].checkedAtKst` 날짜만 있음 | 5 | 가장 늦은 출처 확인일 | `YYYY-MM-DD KST` | B |
| 누락 — `asOfDate`(기준일) 있음 | 17 | 기준일 그대로 | `YYYY-MM-DD KST` | B |
| 누락 — 날짜 근거 없음 | 120 | `publishedAt`(UTC) → KST 변환 | `YYYY-MM-DD HH:mm KST` | C |
| **합계** | **204** | | minute 176편 · date 28편 | A 56 · B 28 · C 120 |

## 1. 표준 서식 설계

- **분 단위 표준**: `YYYY-MM-DD HH:mm KST` — 정규식 `^\d{4}-\d{2}-\d{2} \d{2}:\d{2} KST$` (기존 표준 240편과 같은 형식)
- **날짜 정밀도 표준**: `YYYY-MM-DD KST` — 정규식 `^\d{4}-\d{2}-\d{2} KST$` (원문에 날짜만 있는 28편 전용)
- **금지**: 근거 없는 시각 삽입(`00:00`·`12:00` 등 임의값), 현재 시각 일괄 덮어쓰기, 서로 다른 필드의 날짜와 시각을 합친 값(예: checkedAt 날짜 + publishedAt 시각), 기사 id 날짜에 맞추려고 KST 변환값을 조정하는 것.
- 날짜만 근거가 있는 기사는 시각을 만들어 넣지 않고 날짜 정밀도 값으로 두었다. 화면에서는 "2026-12-20 확인"처럼 날짜만 보여 주는 것을 권한다.

### 1-1. 범위 서식 56편 — 왜 종료 시각인가

- 기존 값은 `2026-12-30 13:23~13:28 KST`처럼 확인 작업 구간을 적은 서식이다. `checkedAtKst`는 '확인 시각' 한 점이므로, 확인·검수가 끝나 사실 확인이 완료된 **구간 종료 시각(13:28)**을 채택했다.
- 시작 시각은 버리지 않고 각 항목 `evidence.originalRange.start`에 보존했다. 종료 시각을 쓰면 신선도 표기에서 가장 보수적(늦은 쪽)이며, 원문 값 두 끝점 중 하나를 그대로 옮긴 것이라 새 시각을 만든 것이 아니다.
- 시작 시각을 쓰고 싶으면 `evidence.originalRange.start`로 바꿔 넣으면 된다(값은 이미 항목에 있다).

### 1-2. 누락 148편 — 근거 우선순위

1. **M1 `checkedAt`** (6편) — 확인일이 날짜로 기록돼 있음 → `YYYY-MM-DD KST`
2. **M2 `sources[].checkedAtKst`** (5편) — 출처 확인일만 날짜로 있음 → 가장 늦은 날짜를 `YYYY-MM-DD KST`
3. **M3 `asOfDate`** (17편, 다국어 계산기·가이드) — 기준일(날짜) → `YYYY-MM-DD KST`
4. **M4 `publishedAt`** (120편) — 위 근거가 전부 없음 → `publishedAt`(UTC ISO)을 Asia/Seoul(+09:00)로 변환한 날짜+시각 → `YYYY-MM-DD HH:mm KST`

- 모든 기사에 `publishedAt`은 있지만, 확인 관련 필드(checkedAt·sources 확인일·asOfDate)가 있으면 그 날짜를 먼저 쓴다. 발행 시각과 확인 시각은 다른 기록이므로 뜻이 맞는 필드를 우선했다.
- M4는 확인 전용 기록이 없어 발행 시각을 확인 기준 시각으로 **대용**한다. 이 사실은 각 항목 `note`와 `evidenceGrade: C`에 드러나 있다.
- M4 중 기사 id 날짜와 KST 발행일이 하루 다른 4편(`dpick-issue-20261220-07`~`10`, UTC 15:00~18:00Z → KST 다음 날 00:00~03:00)은 id에 맞춰 시각을 조정하지 않고 KST 변환값 그대로 두었고 `note`에 적었다.
- `sources`는 있으나 확인일이 비어 있는 1편(`dpick-original-20261222-morning-briefing`)은 M4로 갔다.

### 1-3. 근거 등급

| 등급 | 뜻 | 편수 |
|---|---|---:|
| A | 기존 확인 시각 기록(범위 서식)의 서식 정규화 — 시각 근거 원문 존재 | 56 |
| B | 명시적 날짜 근거(checkedAt·sources 확인일·asOfDate) — 날짜 정밀도, 시각 미기록 | 28 |
| C | 발행 시각(publishedAt) KST 변환 대용 — 확인 전용 기록 없음 | 120 |

## 2. 집계

### 2-1. kind × 구분

| kind | 범위 서식 | 누락 | 합계 |
|---|---:|---:|---:|
| briefing | 0 | 3 | 3 |
| festival | 4 | 0 | 4 |
| gov | 1 | 0 | 1 |
| hobby | 11 | 0 | 11 |
| issue | 0 | 35 | 35 |
| original | 27 | 5 | 32 |
| pick | 0 | 1 | 1 |
| recipe | 13 | 0 | 13 |
| shop | 0 | 49 | 49 |
| tip | 0 | 26 | 26 |
| travel | 0 | 29 | 29 |
| **합계** | **56** | **148** | **204** |

### 2-2. 결과 날짜 범위

- `2026-12-20` ~ `2026-12-30` (기존 기록에서 나온 날짜이며 새 날짜를 만들지 않았다)

## 3. 샘플 매핑

| 규칙 | 기사 id | before | after | 근거 |
|---|---|---|---|---|
| R1 | `dpick-recipe-20261230-14-baechujeon` | `2026-12-30 13:23~13:28 KST` | `2026-12-30 13:28 KST` | checkedAtKst.rangeEnd |
| R1 | `dpick-original-20261229-productive-finance-isa-2027` | `2026-12-30 04:05~04:25 KST` | `2026-12-30 04:25 KST` | checkedAtKst.rangeEnd |
| R1 | `dpick-hobby-20261225-01-winter-indoor-gardening` | `2026-12-25 21:00~21:45 KST` | `2026-12-25 21:45 KST` | checkedAtKst.rangeEnd |
| M1 | `dpick-original-20261227-winter-electricity-bill-calculator` | (없음) | `2026-12-27 KST` | checkedAt |
| M1 | `dpick-original-20261226-recommend-rechargeable-sensor-light-compare` | (없음) | `2026-12-26 KST` | checkedAt |
| M2 | `dpick-original-20261226-living-tip` | (없음) | `2026-12-26 KST` | sources[].checkedAtKst |
| M2 | `dpick-original-20261222-lunch-tip` | (없음) | `2026-12-22 KST` | sources[].checkedAtKst |
| M3 | `korea-net-salary-severance-calculator-2026` | (없음) | `2026-12-20 KST` | asOfDate |
| M3 | `osaka-amazing-pass-guide-en` | (없음) | `2026-12-20 KST` | asOfDate |
| M4 | `dpick-issue-20261223-01` | (없음) | `2026-12-23 09:00 KST` | publishedAt |
| M4 | `dpick-issue-20261220-10` | (없음) | `2026-12-21 03:00 KST` | publishedAt |
| M4 | `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` | (없음) | `2026-12-21 11:00 KST` | publishedAt |

**M4 하루 경계 예시** — `dpick-issue-20261220-10`: `publishedAt` `2026-12-20T18:00:00Z` → KST `2026-12-21 03:00 KST`. id 날짜(2026-12-20)와 하루 다르지만 KST 변환값 그대로 썼다.

## 4. 반영 방법

- 라이브 `articles.json`의 `articles[]`에서 `id`가 일치하는 항목의 `checkedAtKst`에 `after` 문자열을 그대로 넣는다. 다른 필드는 건드리지 않는다.
- `before`가 null인 항목은 현재 `checkedAtKst` 필드가 없는지, 문자열인 항목은 현재 값이 `before`와 같은지 먼저 확인한다. 다르면 그 항목은 건너뛰고 보고한다(덮어쓰기 금지).
- `afterFormat: minute` 176편은 `^\d{4}-\d{2}-\d{2} \d{2}:\d{2} KST$`, `afterFormat: date` 28편은 `^\d{4}-\d{2}-\d{2} KST$`로 검증한다.
- 날짜 28편의 `altMinuteFromPublishedAt`은 발행 시각 KST 변환 참고값이다. 엄격 정규식 444/444를 꼭 맞춰야 할 때만 선택 적용하되, 확인 시각이 아닌 발행 시각 대용임을 함께 표기해야 한다(권장하지 않음).

**반영 후 기대 상태**: 444편 중 분 단위 표준 416편 · 날짜 정밀도 28편 · `checkedAtKst` 누락 0편.

## 5. 검증

- 감사 목록 대조: 누락 148 · 범위 서식 56 → 스냅샷에서 204편 모두 찾음, 없는 id 0, 중복 id 0
- `before` 일치: 범위 서식 56/56 현재 값과 동일 · 누락 148/148 필드 없음 확인
- `after` 형식: minute 176/176 유효 · date 28/28 유효
- 바뀌는 필드: `checkedAtKst` 1개뿐 · 라이브 `articles.json`·`data/manifest.json` 무변경(스테이징 파일만 추가)

### 5-1. 내부 명칭 스캔

- 검사 대상: 패치 JSON · 이 문서의 작성 문구 전체. 공개 기사 id 슬러그(기존 발행분)는 검사 전에 가렸다.
- 한글 내부 명칭 토큰 7종: **0건** · 영문 내부 명칭 토큰 3종: 작성 문구 **0건** (검사한 토큰 문자열 자체는 문서에 적지 않는다)
- 공개 기사 id 슬러그 5건에만 영문 토큰 부분문자열이 들어 있다(기존 발행분 식별자, 새로 쓴 문구 아님 — JSON `validation.bannedInternalNameScan.publicArticleIdsWithTokenSubstring`).

## 6. 부록 — 전체 204편 매핑 목록

| # | 기사 id | kind | before | after | 규칙 |
|---:|---|---|---|---|---|
| 1 | `dpick-recipe-20261230-14-baechujeon` | recipe | `2026-12-30 13:23~13:28 KST` | `2026-12-30 13:28 KST` | R1 |
| 2 | `dpick-recipe-20261230-15-dongtaejjigae` | recipe | `2026-12-30 13:10~13:25 KST` | `2026-12-30 13:25 KST` | R1 |
| 3 | `dpick-recipe-20261230-16-yeongeunjorim` | recipe | `2026-12-30 13:10~13:25 KST` | `2026-12-30 13:25 KST` | R1 |
| 4 | `dpick-recipe-20261230-13-sogogimuguk` | recipe | `2026-12-30 13:23~13:28 KST` | `2026-12-30 13:28 KST` | R1 |
| 5 | `dpick-festival-20261230-01-oncheoncheon-light-festival` | festival | `2026-12-30 12:00~12:20 KST` | `2026-12-30 12:20 KST` | R1 |
| 6 | `dpick-festival-20261230-02-haeundae-polar-bear-festival` | festival | `2026-12-30 12:00~12:20 KST` | `2026-12-30 12:20 KST` | R1 |
| 7 | `dpick-recipe-20261230-11-tteokguk` | recipe | `2026-12-30 09:15~09:45 KST` | `2026-12-30 09:45 KST` | R1 |
| 8 | `dpick-recipe-20261230-12-gulgukbap` | recipe | `2026-12-30 09:15~09:45 KST` | `2026-12-30 09:45 KST` | R1 |
| 9 | `dpick-original-20261229-productive-finance-isa-2027` | original | `2026-12-30 04:05~04:25 KST` | `2026-12-30 04:25 KST` | R1 |
| 10 | `dpick-original-20261230-regional-love-voucher-2027-discount` | original | `2026-12-30 04:05~04:25 KST` | `2026-12-30 04:25 KST` | R1 |
| 11 | `dpick-original-20261228-edentulous-implant-insurance` | original | `2026-12-28 17:10~17:50 KST` | `2026-12-28 17:50 KST` | R1 |
| 12 | `dpick-batch-20261226-08-04-digital-piano-acoustic-guitar-apartment-floor-noise-practice-setup` | hobby | `2026-12-26 05:35~06:40 KST` | `2026-12-26 06:40 KST` | R1 |
| 13 | `dpick-batch-20261226-08-03-mobile-id-government24-digital-wallet-phone-loss-security` | original | `2026-12-26 05:35~06:40 KST` | `2026-12-26 06:40 KST` | R1 |
| 14 | `dpick-batch-20261226-08-02-thermos-lunchbox-electric-kettle-stainless-304-316-heatproof-glass` | original | `2026-12-26 05:35~06:40 KST` | `2026-12-26 06:40 KST` | R1 |
| 15 | `dpick-batch-20261226-08-01-auto-insurance-renewal-special-clauses-driver-insurance` | original | `2026-12-26 05:35~06:40 KST` | `2026-12-26 06:40 KST` | R1 |
| 16 | `dpick-batch-20261226-06-04-winter-water-propagation-terrarium-aroma-candle-safety` | hobby | `2026-12-26 05:05~05:45 KST` | `2026-12-26 05:45 KST` | R1 |
| 17 | `dpick-batch-20261226-06-03-led-desk-lamp-monitor-distance-arm-eye-strain` | original | `2026-12-26 05:05~05:45 KST` | `2026-12-26 05:45 KST` | R1 |
| 18 | `dpick-batch-20261226-06-02-winter-knit-puffer-leather-care-static-lint-dryerballs` | original | `2026-12-26 05:05~05:45 KST` | `2026-12-26 05:45 KST` | R1 |
| 19 | `dpick-batch-20261226-06-01-child-tax-credit-childcare-allowance-parent-benefit` | original | `2026-12-26 05:05~05:45 KST` | `2026-12-26 05:45 KST` | R1 |
| 20 | `dpick-batch-20261226-05-01-pension-withdrawal-health-insurance` | original | `2026-12-26 05:00~06:10 KST` | `2026-12-26 06:10 KST` | R1 |
| 21 | `dpick-batch-20261226-05-02-winter-window-insulation-diy` | original | `2026-12-26 05:00~06:10 KST` | `2026-12-26 06:10 KST` | R1 |
| 22 | `dpick-batch-20261226-05-03-wifi-6e-mesh-router-security` | original | `2026-12-26 05:00~06:10 KST` | `2026-12-26 06:10 KST` | R1 |
| 23 | `dpick-batch-20261226-05-04-year-end-recovery-gut-liver-sleep-routine` | original | `2026-12-26 05:00~06:10 KST` | `2026-12-26 06:10 KST` | R1 |
| 24 | `dpick-batch-20261226-04-04-airfryer-oven-homebaking-safety-cleaning` | hobby | `2026-12-26 04:50~05:10 KST` | `2026-12-26 05:10 KST` | R1 |
| 25 | `dpick-batch-20261226-04-03-power-strip-smartplug-powerbank-kc-fire-safety` | original | `2026-12-26 04:50~05:10 KST` | `2026-12-26 05:10 KST` | R1 |
| 26 | `dpick-batch-20261226-04-02-transit-refund-moducard-climatepass-compare` | original | `2026-12-26 04:50~05:10 KST` | `2026-12-26 05:10 KST` | R1 |
| 27 | `dpick-batch-20261226-04-01-winter-ice-fall-prevention-boots-icers` | original | `2026-12-26 04:50~05:10 KST` | `2026-12-26 05:10 KST` | R1 |
| 28 | `dpick-batch-20261226-03-04-telecom-ott-subscription-diet` | original | `2026-12-26 04:40~05:20 KST` | `2026-12-26 05:20 KST` | R1 |
| 29 | `dpick-batch-20261226-03-03-boardgame-jigsaw-puzzle-guide` | hobby | `2026-12-26 04:40~05:20 KST` | `2026-12-26 05:20 KST` | R1 |
| 30 | `dpick-batch-20261226-03-02-dishwasher-vs-food-waste-processor` | original | `2026-12-26 04:40~05:20 KST` | `2026-12-26 05:20 KST` | R1 |
| 31 | `dpick-batch-20261226-03-01-winter-onsen-rail-trip` | original | `2026-12-26 04:40~05:20 KST` | `2026-12-26 05:20 KST` | R1 |
| 32 | `dpick-batch-20261226-02-04-winter-ebook-audiobook-library` | hobby | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 33 | `dpick-batch-20261226-02-03-winter-humidity-skin-respiratory-water` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 34 | `dpick-batch-20261226-02-02-winter-car-deicer-chain-washer` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 35 | `dpick-batch-20261226-02-01-youth-savings-compare` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 36 | `dpick-batch-20261226-01-04-photo-backup-account-security` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 37 | `dpick-batch-20261226-01-03-winter-condensation-boiler` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 38 | `dpick-batch-20261226-01-02-cleaning-dryer-running-cost` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 39 | `dpick-batch-20261226-01-01-silson-yearend-claim` | original | `2026-12-26 04:00~04:40 KST` | `2026-12-26 04:40 KST` | R1 |
| 40 | `dpick-hobby-20261225-05-winter-home-training-running-gear` | hobby | `2026-12-25 21:00~21:45 KST` | `2026-12-25 21:45 KST` | R1 |
| 41 | `dpick-hobby-20261225-04-urban-sketching-beginner-kit` | hobby | `2026-12-25 21:00~21:45 KST` | `2026-12-25 21:45 KST` | R1 |
| 42 | `dpick-hobby-20261225-03-hand-drip-coffee-beginner` | hobby | `2026-12-25 21:00~21:45 KST` | `2026-12-25 21:45 KST` | R1 |
| 43 | `dpick-hobby-20261225-02-winter-night-phone-photography` | hobby | `2026-12-25 21:00~21:45 KST` | `2026-12-25 21:45 KST` | R1 |
| 44 | `dpick-hobby-20261225-01-winter-indoor-gardening` | hobby | `2026-12-25 21:00~21:45 KST` | `2026-12-25 21:45 KST` | R1 |
| 45 | `dpick-festival-20261224-01-winter-open-festivals` | festival | `2026-12-24 14:05~15:05 KST` | `2026-12-24 15:05 KST` | R1 |
| 46 | `dpick-gov-20261221-03-foodvoucher-2027` | gov | `2026-12-22 19:32~19:40 KST` | `2026-12-22 19:40 KST` | R1 |
| 47 | `dpick-recipe-20261222-01-dakbokkeumtang` | recipe | `2026-12-22 23:10~23:20 KST` | `2026-12-22 23:20 KST` | R1 |
| 48 | `dpick-hobby-20261222-01-indoor-plants` | hobby | `2026-12-22 23:10~23:25 KST` | `2026-12-22 23:25 KST` | R1 |
| 49 | `dpick-festival-20261222-01-hwacheon-sancheoneo` | festival | `2026-12-22 23:23~23:45 KST` | `2026-12-22 23:45 KST` | R1 |
| 50 | `dpick-recipe-20261222-02-kimchijjigae` | recipe | `2026-12-22 23:32~23:37 KST` | `2026-12-22 23:37 KST` | R1 |
| 51 | `dpick-recipe-20261222-03-jeyukbokkeum` | recipe | `2026-12-22 23:32~23:37 KST` | `2026-12-22 23:37 KST` | R1 |
| 52 | `dpick-recipe-20261222-04-doenjangjjigae` | recipe | `2026-12-22 23:32~23:37 KST` | `2026-12-22 23:37 KST` | R1 |
| 53 | `dpick-recipe-20261222-05-gyeranmari` | recipe | `2026-12-22 23:44~23:53 KST` | `2026-12-22 23:53 KST` | R1 |
| 54 | `dpick-recipe-20261222-06-kimchibokkeumbap` | recipe | `2026-12-22 23:44~23:53 KST` | `2026-12-22 23:53 KST` | R1 |
| 55 | `dpick-recipe-20261222-07-miyeokguk` | recipe | `2026-12-22 23:44~23:53 KST` | `2026-12-22 23:53 KST` | R1 |
| 56 | `dpick-mag-20261230-1230-consumer-dispute-standards-appliance-rail-yoga-pilates` | original | `2026-12-30 00:50~01:20 KST` | `2026-12-30 01:20 KST` | R1 |
| 57 | `dpick-original-20261220-morning-brief` | briefing | — | `2026-12-20 08:30 KST` | M4 |
| 58 | `dpick-original-20261221-morning-briefing` | briefing | — | `2026-12-21 08:30 KST` | M4 |
| 59 | `dpick-original-20261222-morning-briefing` | briefing | — | `2026-12-22 08:30 KST` | M4 |
| 60 | `dpick-issue-20261220-01` | issue | — | `2026-12-20 16:00 KST` | M4 |
| 61 | `dpick-issue-20261220-02` | issue | — | `2026-12-20 17:00 KST` | M4 |
| 62 | `dpick-issue-20261220-03` | issue | — | `2026-12-20 20:00 KST` | M4 |
| 63 | `dpick-issue-20261220-04` | issue | — | `2026-12-20 21:00 KST` | M4 |
| 64 | `dpick-issue-20261220-05` | issue | — | `2026-12-20 22:00 KST` | M4 |
| 65 | `dpick-issue-20261220-06` | issue | — | `2026-12-20 23:00 KST` | M4 |
| 66 | `dpick-issue-20261220-07` | issue | — | `2026-12-21 00:00 KST` | M4 |
| 67 | `dpick-issue-20261220-08` | issue | — | `2026-12-21 01:00 KST` | M4 |
| 68 | `dpick-issue-20261220-09` | issue | — | `2026-12-21 02:00 KST` | M4 |
| 69 | `dpick-issue-20261220-10` | issue | — | `2026-12-21 03:00 KST` | M4 |
| 70 | `dpick-issue-20261221-01` | issue | — | `2026-12-21 09:00 KST` | M4 |
| 71 | `dpick-issue-20261221-02` | issue | — | `2026-12-21 10:00 KST` | M4 |
| 72 | `dpick-issue-20261221-03` | issue | — | `2026-12-21 11:00 KST` | M4 |
| 73 | `dpick-issue-20261221-04` | issue | — | `2026-12-21 12:00 KST` | M4 |
| 74 | `dpick-issue-20261221-05` | issue | — | `2026-12-21 13:00 KST` | M4 |
| 75 | `dpick-issue-20261221-06` | issue | — | `2026-12-21 14:00 KST` | M4 |
| 76 | `dpick-issue-20261221-07` | issue | — | `2026-12-21 15:00 KST` | M4 |
| 77 | `dpick-issue-20261221-08` | issue | — | `2026-12-21 16:00 KST` | M4 |
| 78 | `dpick-issue-20261221-09` | issue | — | `2026-12-21 17:00 KST` | M4 |
| 79 | `dpick-issue-20261222-01` | issue | — | `2026-12-22 09:00 KST` | M4 |
| 80 | `dpick-issue-20261222-02` | issue | — | `2026-12-22 10:00 KST` | M4 |
| 81 | `dpick-issue-20261222-03` | issue | — | `2026-12-22 11:00 KST` | M4 |
| 82 | `dpick-issue-20261222-04` | issue | — | `2026-12-22 12:00 KST` | M4 |
| 83 | `dpick-issue-20261222-05` | issue | — | `2026-12-22 13:00 KST` | M4 |
| 84 | `dpick-issue-20261222-06` | issue | — | `2026-12-22 14:00 KST` | M4 |
| 85 | `dpick-issue-20261222-07` | issue | — | `2026-12-22 15:00 KST` | M4 |
| 86 | `dpick-issue-20261222-08` | issue | — | `2026-12-22 16:00 KST` | M4 |
| 87 | `dpick-issue-20261222-09` | issue | — | `2026-12-22 17:00 KST` | M4 |
| 88 | `dpick-issue-20261222-10` | issue | — | `2026-12-22 18:00 KST` | M4 |
| 89 | `dpick-issue-20261223-01` | issue | — | `2026-12-23 09:00 KST` | M4 |
| 90 | `dpick-issue-20261223-02` | issue | — | `2026-12-23 10:00 KST` | M4 |
| 91 | `dpick-issue-20261223-03` | issue | — | `2026-12-23 11:00 KST` | M4 |
| 92 | `dpick-issue-20261223-04` | issue | — | `2026-12-23 12:00 KST` | M4 |
| 93 | `dpick-issue-20261223-05` | issue | — | `2026-12-23 13:00 KST` | M4 |
| 94 | `dpick-issue-20261223-06` | issue | — | `2026-12-23 14:00 KST` | M4 |
| 95 | `dpick-original-20261221-lunch-tip` | original | — | `2026-12-21 12:30 KST` | M4 |
| 96 | `dpick-original-20261225-pickle-agent-invite-guide` | original | — | `2026-12-25 KST` | M1 |
| 97 | `dpick-original-20261225-pickle-assistant-usage-guide` | original | — | `2026-12-25 KST` | M1 |
| 98 | `dpick-original-20261227-2027-holidays-annual-leave` | original | — | `2026-12-27 KST` | M1 |
| 99 | `dpick-original-20261227-winter-electricity-bill-calculator` | original | — | `2026-12-27 KST` | M1 |
| 100 | `dpick-original-20261226-recommend-rechargeable-sensor-light-compare` | pick | — | `2026-12-26 KST` | M1 |
| 101 | `dpick-adpick-20261220-03-gmarket-bulk-essentials` | shop | — | `2026-12-20 22:55 KST` | M4 |
| 102 | `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` | shop | — | `2026-12-20 23:00 KST` | M4 |
| 103 | `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift` | shop | — | `2026-12-20 23:05 KST` | M4 |
| 104 | `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` | shop | — | `2026-12-21 11:15 KST` | M4 |
| 105 | `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery` | shop | — | `2026-12-21 11:20 KST` | M4 |
| 106 | `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets` | shop | — | `2026-12-21 11:25 KST` | M4 |
| 107 | `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` | shop | — | `2026-12-21 11:30 KST` | M4 |
| 108 | `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books` | shop | — | `2026-12-21 11:35 KST` | M4 |
| 109 | `dpick-ali-20261220-01-baseus-45w-powerbank` | shop | — | `2026-12-20 17:00 KST` | M4 |
| 110 | `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator` | shop | — | `2026-12-20 17:20 KST` | M4 |
| 111 | `dpick-ali-20261220-03-baseus-bowie-mc2-air` | shop | — | `2026-12-20 17:40 KST` | M4 |
| 112 | `dpick-ali-20261220-04-doco-high-speed-hairdryer` | shop | — | `2026-12-20 18:00 KST` | M4 |
| 113 | `dpick-ali-20261220-05-timemore-basic3-coffee-scale` | shop | — | `2026-12-20 18:20 KST` | M4 |
| 114 | `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` | shop | — | `2026-12-20 22:50 KST` | M4 |
| 115 | `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump` | shop | — | `2026-12-20 22:55 KST` | M4 |
| 116 | `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger` | shop | — | `2026-12-20 23:00 KST` | M4 |
| 117 | `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster` | shop | — | `2026-12-20 23:05 KST` | M4 |
| 118 | `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern` | shop | — | `2026-12-20 23:10 KST` | M4 |
| 119 | `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket` | shop | — | `2026-12-20 19:00 KST` | M4 |
| 120 | `dpick-coupang-20261220-02-homeplanet-humidifier-4l` | shop | — | `2026-12-20 19:20 KST` | M4 |
| 121 | `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` | shop | — | `2026-12-20 19:40 KST` | M4 |
| 122 | `dpick-coupang-20261220-04-morui-tl30t-powerbank` | shop | — | `2026-12-20 20:00 KST` | M4 |
| 123 | `dpick-coupang-20261220-05-bullsone-coolant-3l` | shop | — | `2026-12-20 20:20 KST` | M4 |
| 124 | `dpick-coupang-20261220-06-philips-na220-airfryer` | shop | — | `2026-12-20 20:40 KST` | M4 |
| 125 | `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` | shop | — | `2026-12-21 11:00 KST` | M4 |
| 126 | `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama` | shop | — | `2026-12-21 11:20 KST` | M4 |
| 127 | `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` | shop | — | `2026-12-21 11:40 KST` | M4 |
| 128 | `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle` | shop | — | `2026-12-21 12:00 KST` | M4 |
| 129 | `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` | shop | — | `2026-12-21 12:20 KST` | M4 |
| 130 | `dpick-coupang-winter-20261221-06-hululu-heated-car-seat` | shop | — | `2026-12-21 12:40 KST` | M4 |
| 131 | `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater` | shop | — | `2026-12-21 13:00 KST` | M4 |
| 132 | `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` | shop | — | `2026-12-21 13:20 KST` | M4 |
| 133 | `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3` | shop | — | `2026-12-20 22:40 KST` | M4 |
| 134 | `dpick-iherb-20261220-02-omega3-retg-eye-lutein` | shop | — | `2026-12-20 22:45 KST` | M4 |
| 135 | `dpick-iherb-20261220-03-probiotics-gut-immunity` | shop | — | `2026-12-20 22:50 KST` | M4 |
| 136 | `dpick-iherb-20261220-04-collagen-winter-skin` | shop | — | `2026-12-20 22:55 KST` | M4 |
| 137 | `dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex` | shop | — | `2026-12-20 23:00 KST` | M4 |
| 138 | `dpick-shop-20261220-01-happyhwan` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 139 | `dpick-shop-20261220-02-zenu-coffee` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 140 | `dpick-shop-20261220-03-emart-tangerine` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 141 | `dpick-shop-20261220-04-gmarket-spam` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 142 | `dpick-shop-20261220-05-vivre-cleaner` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 143 | `dpick-shop-20261220-06-gap-slipper` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 144 | `dpick-shop-20261220-07-hanam-jjukkumi` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 145 | `dpick-shop-20261220-08-vitaminc` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 146 | `dpick-shop-20261220-09-comet-roll` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 147 | `dpick-shop-20261220-10-airpods5` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 148 | `dpick-shop-20261220-11-iherb-goldc` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 149 | `dpick-shop-20261220-12-seoneulhan-dialogue` | shop | — | `2026-12-20 16:15 KST` | M4 |
| 150 | `dpick-finance-tips-20261220-01-yearend-card-rent-medical` | tip | — | `2026-12-20 23:20 KST` | M4 |
| 151 | `dpick-finance-tips-20261220-02-isa-2026-2027` | tip | — | `2026-12-20 23:25 KST` | M4 |
| 152 | `dpick-finance-tips-20261220-03-deposit-100m-split` | tip | — | `2026-12-20 23:30 KST` | M4 |
| 153 | `dpick-finance-tips-20261220-04-severance-irp` | tip | — | `2026-12-20 23:35 KST` | M4 |
| 154 | `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed` | tip | — | `2026-12-20 23:40 KST` | M4 |
| 155 | `dpick-original-20261220-pickle-invite` | tip | — | `2026-12-20 12:40 KST` | M4 |
| 156 | `dpick-original-20261220-winter-car-care` | tip | — | `2026-12-20 12:35 KST` | M4 |
| 157 | `dpick-original-20261220-year-end-checklist` | tip | — | `2026-12-20 08:45 KST` | M4 |
| 158 | `dpick-original-20261222-lunch-tip` | tip | — | `2026-12-22 KST` | M2 |
| 159 | `dpick-original-20261222-muse-invite` | tip | — | `2026-12-22 12:55 KST` | M4 |
| 160 | `dpick-original-20261222-pickle-invite-2` | tip | — | `2026-12-22 13:55 KST` | M4 |
| 161 | `dpick-original-20261223-lunch-tip` | tip | — | `2026-12-23 KST` | M2 |
| 162 | `dpick-original-20261224-lunch-tip` | tip | — | `2026-12-24 KST` | M2 |
| 163 | `dpick-original-20261225-living-tip` | tip | — | `2026-12-25 KST` | M2 |
| 164 | `dpick-original-20261226-living-tip` | tip | — | `2026-12-26 KST` | M2 |
| 165 | `dpick-original-20261227-living-tip` | tip | — | `2026-12-27 KST` | M1 |
| 166 | `korea-housing-acquisition-tax-calculator-en` | tip | — | `2026-12-20 KST` | M3 |
| 167 | `korea-housing-acquisition-tax-calculator-th` | tip | — | `2026-12-20 KST` | M3 |
| 168 | `korea-net-salary-severance-calculator-2026` | tip | — | `2026-12-20 KST` | M3 |
| 169 | `korea-net-salary-severance-calculator-2026-en` | tip | — | `2026-12-20 KST` | M3 |
| 170 | `korea-net-salary-severance-calculator-2026-th` | tip | — | `2026-12-20 KST` | M3 |
| 171 | `korea-online-shopping-foreigner-checklist` | tip | — | `2026-12-20 KST` | M3 |
| 172 | `korea-online-shopping-foreigner-checklist-en` | tip | — | `2026-12-20 KST` | M3 |
| 173 | `korea-online-shopping-foreigner-checklist-th` | tip | — | `2026-12-20 KST` | M3 |
| 174 | `korea-severance-pay-minimum-wage-calculator-en` | tip | — | `2026-12-20 KST` | M3 |
| 175 | `korea-severance-pay-minimum-wage-calculator-th` | tip | — | `2026-12-20 KST` | M3 |
| 176 | `bangkok-hotel-chaophraya-dinner-cruise-en` | travel | — | `2026-12-20 KST` | M3 |
| 177 | `bangkok-hotel-chaophraya-dinner-cruise-th` | travel | — | `2026-12-20 KST` | M3 |
| 178 | `bangkok-trip-checklist-hotel-cruise-esim` | travel | — | `2026-12-20 KST` | M3 |
| 179 | `bangkok-trip-checklist-hotel-cruise-esim-en` | travel | — | `2026-12-20 KST` | M3 |
| 180 | `bangkok-trip-checklist-hotel-cruise-esim-th` | travel | — | `2026-12-20 KST` | M3 |
| 181 | `dpick-adpick-20261220-01-tripcom-winter-flight-hotel` | travel | — | `2026-12-20 22:45 KST` | M4 |
| 182 | `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours` | travel | — | `2026-12-20 22:50 KST` | M4 |
| 183 | `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview` | travel | — | `2026-12-21 10:00 KST` | M4 |
| 184 | `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea` | travel | — | `2026-12-21 10:10 KST` | M4 |
| 185 | `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort` | travel | — | `2026-12-21 10:20 KST` | M4 |
| 186 | `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort` | travel | — | `2026-12-21 10:30 KST` | M4 |
| 187 | `dpick-agoda-winter-20261221-05-nhatrang-winter-resort` | travel | — | `2026-12-21 10:40 KST` | M4 |
| 188 | `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` | travel | — | `2026-12-21 10:50 KST` | M4 |
| 189 | `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli` | travel | — | `2026-12-20 23:10 KST` | M4 |
| 190 | `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip` | travel | — | `2026-12-20 23:20 KST` | M4 |
| 191 | `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong` | travel | — | `2026-12-20 23:30 KST` | M4 |
| 192 | `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass` | travel | — | `2026-12-20 23:40 KST` | M4 |
| 193 | `dpick-travel-20261220-01-tokyo-disney-winter` | travel | — | `2026-12-20 16:00 KST` | M4 |
| 194 | `dpick-travel-20261220-02-osaka-amazing-pass` | travel | — | `2026-12-20 15:50 KST` | M4 |
| 195 | `dpick-travel-20261220-03-bangkok-chaophraya-cruise` | travel | — | `2026-12-20 15:40 KST` | M4 |
| 196 | `dpick-travel-20261220-04-taipei-101-maokong` | travel | — | `2026-12-20 15:30 KST` | M4 |
| 197 | `dpick-travel-20261220-05-singapore-uss-night-safari` | travel | — | `2026-12-20 15:20 KST` | M4 |
| 198 | `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim` | travel | — | `2026-12-20 22:00 KST` | M4 |
| 199 | `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan` | travel | — | `2026-12-20 22:10 KST` | M4 |
| 200 | `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` | travel | — | `2026-12-20 22:20 KST` | M4 |
| 201 | `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill` | travel | — | `2026-12-20 22:30 KST` | M4 |
| 202 | `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour` | travel | — | `2026-12-20 22:40 KST` | M4 |
| 203 | `osaka-amazing-pass-guide-en` | travel | — | `2026-12-20 KST` | M3 |
| 204 | `osaka-amazing-pass-guide-th` | travel | — | `2026-12-20 KST` | M3 |

