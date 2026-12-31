# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 7차 (2026-12-31)

- **보강안 파일**: `data/dpick-adsense-thin-expand-batch7-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch7`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 06:00 KST)
- **검증 시각**: 2026-12-31 06:00 KST · 출처 URL **16/16 HTTP 200**
- **상태**: 스테이징 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: GitHub `main`의 1차~5차 JSON(`dpick-adsense-thin-expand-20261231`, `batch2`~`batch5`)에서 25편 id를 모두 읽어 제외했고, 6차 선행 선택 5편과도 겹치지 않는 **중복 0건** 5편이다.

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-ali-20261220-03-baseus-bowie-mc2-air` | shop | 쇼핑·추천템 | 739 | **1870** / 2411 | 2 | 4 | 3 | 5 |
| 2 | `dpick-ali-20261220-01-baseus-45w-powerbank` | shop | 쇼핑·추천템 | 907 | **1850** / 2372 | 2 | 4 | 3 | 5 |
| 3 | `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` | shop | 쇼핑·추천템 | 892 | **1839** / 2404 | 2 | 4 | 3 | 3 |
| 4 | `dpick-coupang-20261220-06-philips-na220-airfryer` | shop | 쇼핑·추천템 | 943 | **1852** / 2437 | 2 | 4 | 3 | 3 |
| 5 | `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator` | shop | 쇼핑·추천템 | 774 | **1938** / 2477 | 2 | 4 | 3 | 6 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 5편, `cfc22724`)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차 5편, `b7709eef`)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(3차 5편, `96992a0e`)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(4차 5편, `4696435e`)**: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
- **제외(5차 5편, `4277900d`)**: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
- **제외(6차 선행 선택 5편, `main` 미푸시)**: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **시의성·엔터테인먼트로 스킵**: `dpick-issue-20261221-04`(12월 30·31일 ISA·연금 마감 기사로 기한 종료), `dpick-issue-20261222-06`(연내 대중교통 공제 결제 기사로 기한 종료), `dpick-issue-20261222-09`(한강 크리스마스 마켓 기사로 행사 종료), `dpick-issue-20261222-10`(호두까기인형·송년 공연 기사로 행사 종료), `dpick-issue-20261228-fun3-03`(황연주 은퇴 경기 기사로 엔터테인먼트 계열), `dpick-issue-20261228-08`(12월 28~31일 경제 달력 기사로 주간 기한 경과), `dpick-original-20261220-morning-brief`(12월 20일 모닝 브리핑으로 시의성 경과), `dpick-original-20261220-year-end-checklist`(연말연시 체크리스트로 기한 경과)
- **선정 5편(shop)**: `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
- **차순위 보류**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`(696자), `dpick-issue-20261222-04`(908자), `dpick-coupang-20261220-05-bullsone-coolant-3l`(925자), `dpick-issue-20261224-10`(928자), `dpick-coupang-20261220-04-morui-tl30t-powerbank`(930자), `dpick-travel-20261220-03-bangkok-chaophraya-cruise`(931자), `dpick-coupang-20261220-02-homeplanet-humidifier-4l`(936자), `dpick-travel-20261220-01-tokyo-disney-winter`(941자), `dpick-issue-20261220-07`(966자), `dpick-issue-20261229-02`(977자), `dpick-travel-20261220-02-osaka-amazing-pass`(978자), `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`(982자), `dpick-recipe-20261230-16-yeongeunjorim`(997자)

## 기사별 보강 내용

### 1. `dpick-ali-20261220-03-baseus-bowie-mc2-air` — 귀를 막지 않는 오픈형 이어클립 — Baseus Bowie MC2 AIR, 4만 원대 클립 이어폰

- URL: https://dpick.net/articles/dpick-ali-20261220-03-baseus-bowie-mc2-air · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **739자 → 1870자**(공백 제외), 2411자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「Baseus Bowie MC2 Air 공식 사양」 7행×2열 / 「구매처별 비교(2026년 12월 기준)」 5행×3열
- 기준일: `2026-12-31 06:03 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-ali-20261220-03.webp` 외 0장)
- 참고: 기존 라이브 shop 기사에는 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했고, 쿠팡 2편은 누락돼 있던 `imageAlt`도 실제 이미지 2장을 확인해 넣었다(개발 반영 시 shop 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - Baseus — Baseus Bowie MC2 Air Open-Ear True Wireless Earbuds — 공식 제품 페이지(미국) · https://www.baseus.com/products/bowie-mc2-air-open-ear-true-wireless-earbuds
  - Baseus — Bowie MC2 Air — 공식 제품 페이지(유럽) · https://eu.baseus.com/products/bowie-mc2-air-open-ear-true-wireless-earbuds
  - 관세청 — 특송물품 통관 — 목록통관·간이수입신고·면세제도 · https://www.customs.go.kr/kcs/cm/cntnts/cntntsView.do?cntntsId=819&mi=2821
  - 관세청 — 해외직구물품 예상세액 조회 · https://www.customs.go.kr/kcs/ad/tax/BuyTaxCalculation.do?mi=808
  - 소비자24 — 통관절차 개관 — 해외직구 전 점검 사항 · https://www.consumer.go.kr/consumer/subIndex/1254.do

### 2. `dpick-ali-20261220-01-baseus-45w-powerbank` — 주머니 속 45W 급속충전소 — Baseus 45W 미니 보조배터리, 케이블 일체형 10000mAh

- URL: https://dpick.net/articles/dpick-ali-20261220-01-baseus-45w-powerbank · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **907자 → 1850자**(공백 제외), 2372자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「Baseus PicoGo AC22 공식 사양」 6행×2열 / 「구매처별 비교(2026년 12월 기준)」 5행×3열
- 기준일: `2026-12-31 06:03 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-ali-20261220-01.webp` 외 0장)
- 참고: 기존 라이브 shop 기사에는 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했고, 쿠팡 2편은 누락돼 있던 `imageAlt`도 실제 이미지 2장을 확인해 넣었다(개발 반영 시 shop 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - Baseus — PicoGo AC22 Ultra Mini Power Bank with Built-in USB-C Cable 10000mAh 45W — 공식 제품 페이지 · https://www.baseus.com/products/picogo-ac22-ultra-mini-power-bank-with-built-in-usb-c-cable-10000mah-45w
  - Baseus — Fast Charging Power Banks — 공식 컬렉션 페이지 · https://www.baseus.com/collections/power-banks
  - 관세청 — 특송물품 통관 — 목록통관·간이수입신고·면세제도 · https://www.customs.go.kr/kcs/cm/cntnts/cntntsView.do?cntntsId=819&mi=2821
  - 관세청 — 해외직구물품 예상세액 조회 · https://www.customs.go.kr/kcs/ad/tax/BuyTaxCalculation.do?mi=808
  - 소비자24 — 통관절차 개관 — 해외직구 전 점검 사항 · https://www.consumer.go.kr/consumer/subIndex/1254.do

### 3. `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` — 차 시트 틈새와 책상 먼지까지 — 샤오미 무선 미니 청소기 SSXCQ01XY, 5만 원대

- URL: https://dpick.net/articles/dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **892자 → 1839자**(공백 제외), 2404자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「샤오미 Mi 미니 청소기 공식 사양」 7행×2열 / 「쿠팡 구매 정보(2026년 12월 20일 기준)」 5행×3열
- 기준일: `2026-12-31 06:03 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-coupang-20261220-03a.webp` 외 1장)
- 참고: 기존 라이브 shop 기사에는 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했고, 쿠팡 2편은 누락돼 있던 `imageAlt`도 실제 이미지 2장을 확인해 넣었다(개발 반영 시 shop 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - Xiaomi 코리아 — Mi 미니 청소기 — 공식 제품 페이지 · https://www.mi.com/kr/product/mi-vacuum-cleaner-mini/
  - Xiaomi 코리아 — Mi Vacuum Cleaner Mini FAQ — 공식 지원 페이지 · https://www.mi.com/kr/support/faq/details/KA-39138/
  - Xiaomi (US) — Mi Vacuum Cleaner Mini — 공식 제품 페이지(영문) · https://www.mi.com/us/product/mi-vacuum-cleaner-mini/

### 4. `dpick-coupang-20261220-06-philips-na220-airfryer` — 안을 들여다보며 굽는다 — 필립스 2000 시리즈 보이는 에어프라이어 4.2L, 8만 4천 원대

- URL: https://dpick.net/articles/dpick-coupang-20261220-06-philips-na220-airfryer · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **943자 → 1852자**(공백 제외), 2437자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「필립스 2000 시리즈 에어프라이어 NA220/00 공식 사양」 7행×2열 / 「쿠팡 구매 정보(2026년 12월 20일 기준)」 5행×3열
- 기준일: `2026-12-31 06:03 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-coupang-20261220-06a.webp` 외 1장)
- 참고: 기존 라이브 shop 기사에는 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했고, 쿠팡 2편은 누락돼 있던 `imageAlt`도 실제 이미지 2장을 확인해 넣었다(개발 반영 시 shop 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - 필립스 코리아 — 2000 시리즈 에어프라이어 2000 시리즈 4.2L NA220/00 — 공식 제품 페이지 · https://www.philips.co.kr/c-p/NA220_00/2000-series-airfryer-2000-series-42l
  - 필립스 코리아 — NA220/00 제품 지원 — 매뉴얼·FAQ·문제 해결 · https://www.philips.co.kr/c-p/NA220_00/2000-series-airfryer-2000-series-42l/support
  - 필립스 코리아 — 에어프라이어 제품 비교 및 보기 — 공식 컬렉션 페이지 · https://www.philips.co.kr/c-m-ho/cooking/airfryer/latest

### 5. `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator` — 겨울 아침 시동 전 1분 — ETENWOLF ZEPHYR S3 휴대용 타이어 공기압 충전기, 160PSI·7800mAh

- URL: https://dpick.net/articles/dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **774자 → 1938자**(공백 제외), 2477자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「ETENWOLF ZEPHYR S3 공식 사양」 7행×2열 / 「구매처별 비교(2026년 12월 기준)」 5행×3열
- 기준일: `2026-12-31 06:03 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-ali-20261220-02.webp` 외 0장)
- 참고: 기존 라이브 shop 기사에는 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했고, 쿠팡 2편은 누락돼 있던 `imageAlt`도 실제 이미지 2장을 확인해 넣었다(개발 반영 시 shop 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - ETENWOLF — Zephyr S3 Heavy Duty Tire Inflator Air Compressor — 공식 제품 페이지 · https://etenwolf.com/products/zephyr-s3-tire-inflator-portable-air-compressor
  - ETENWOLF — What's the Difference Between ETENWOLF S3, S5, S6, S6SE, and S7? — 공식 도움말 · https://etenwolf.com/a/helpcenter/tire-inflator/what%e2%80%99s-the-difference-between-etenwolf-s3-s5-s6-s6se-and-s7
  - ETENWOLF — Tire Inflators — 공식 컬렉션 페이지 · https://etenwolf.com/collections/tire-inflators
  - 관세청 — 특송물품 통관 — 목록통관·간이수입신고·면세제도 · https://www.customs.go.kr/kcs/cm/cntnts/cntntsView.do?cntntsId=819&mi=2821
  - 관세청 — 해외직구물품 예상세액 조회 · https://www.customs.go.kr/kcs/ad/tax/BuyTaxCalculation.do?mi=808
  - 소비자24 — 통관절차 개관 — 해외직구 전 점검 사항 · https://www.consumer.go.kr/consumer/subIndex/1254.do

## 참고 메모

- **시의성 제외 후보 재평가**: `timelyOrEntertainmentSkipped` 중 `dpick-issue-20261221-04`·`dpick-issue-20261222-06`·`dpick-original-20261220-year-end-checklist` 3편은 7차 선정 시점(06:00 KST)에 기한이 임박·종료된 기사로 보고 제외했으나, 같은 날 9차에서 당일 마감 기사로 재평가해 선정했다(차수 간 판단 차이 기록).

## 검증

- **1차 출처 URL**: 16개 고유 URL 전부 **HTTP 200** (2026-12-31 06:00 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,839~1,938자, 공백 포함 2,372~2,477자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 67자(82자 이하) · 첫 블록 2줄 훅
- **출처 도메인**: 제조사·브랜드 공식 사이트(baseus.com, mi.com, philips.co.kr, etenwolf.com)와 정부·공공기관(customs.go.kr·consumer.go.kr).
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `cautions` 3줄이 체크리스트이고, `compareTable`은 `compareTables[0]`과 같은 값이다. `actionLink`·`image`·`images`는 라이브 값 그대로 유지했다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 보강안에서는 건드리지 않음).

