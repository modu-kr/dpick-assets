# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 11차 (잔여 레거시 1편, 2026-12-31)

- **납품 파일**: `data/dpick-adsense-thin-expand-batch11-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch11`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 09:01 KST)
- **검증 시각**: 2026-12-31 09:01 KST · 출처 URL **14/14 HTTP 200**
- **상태**: 스테이징/납품 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: GitHub `main`의 1차~10차 JSON(`dpick-adsense-thin-expand-20261231`, `batch2`~`batch10`)에서 50편 id를 모두 읽어 교집합 **0건**을 확인했다.

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261220-07` | issue | 글로벌 문화·트렌드 | 966 | **1989** / 2536 | 2 | 4 | 3 | 14 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 5편)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차 5편)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(3차 5편)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(4차 5편)**: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
- **제외(5차 5편)**: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
- **제외(6차 5편)**: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
- **제외(7차 5편)**: `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
- **제외(8차 5편)**: `dpick-travel-20261220-01-tokyo-disney-winter`, `dpick-travel-20261220-02-osaka-amazing-pass`, `dpick-travel-20261220-03-bangkok-chaophraya-cruise`, `dpick-issue-20261229-02`, `dpick-coupang-20261220-04-morui-tl30t-powerbank`
- **제외(9차 5편)**: `dpick-issue-20261222-06`, `dpick-issue-20261221-04`, `dpick-recipe-20261230-16-yeongeunjorim`, `dpick-original-20261220-year-end-checklist`, `dpick-coupang-20261220-05-bullsone-coolant-3l`
- **제외(10차 5편)**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`, `dpick-coupang-20261220-02-homeplanet-humidifier-4l`, `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`, `dpick-issue-20261222-04`, `dpick-issue-20261224-10`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **시의성·엔터테인먼트로 스킵**: `dpick-issue-20261222-09`(한강 크리스마스 마켓 기사로 행사 종료), `dpick-issue-20261228-fun3-03`(황연주 은퇴 경기 기사로 엔터테인먼트 계열), `dpick-issue-20261228-08`(12월 28~31일 경제 달력 기사로 주간 기한 경과), `dpick-original-20261220-morning-brief`(12월 20일 모닝 브리핑으로 시의성 경과), `dpick-issue-20261222-10`(호두까기인형·송년 공연 기사로 행사 종료)
- **선정 1편**: `dpick-issue-20261220-07`
- **남은 정상 레거시 후보**: 0편 — 이번 11차로 조건에 맞는 정상 레거시 후보 전원 처리 완료

## 기사별 보강 내용

### 1. `dpick-issue-20261220-07` — 줄 이어폰·DVD·피처폰 다시 뜬다…디지털 피로에 지갑 여는 Z세대

- URL: https://dpick.net/articles/dpick-issue-20261220-07 · kind `issue` · 분야 **글로벌 문화·트렌드**
- 본문: **966자 → 1989자**(공백 제외), 2536자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「레트로 테크 4종 한눈 비교」 4행×4열 / 「숫자로 보는 2026 레트로 테크」 8행×4열
- 기준일: `2026-12-31 09:01 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261220-07.webp`)
- 참고: 기존 라이브 기사에 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`checkedAtKst`·`imageAlt`·`imageCaption`·`imageNotice`·`compareTables`·`cautions`·`faq`·`sources`·`disclosure`를 추가했다(개발 반영 시 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - MIT Technology Review — Why nostalgia and retro tech went mainstream this year · https://www.technologyreview.com/2026/12/08/1150606/nostalgia-retro-tech-mainstream/
  - Circana — Wired Headphones Growth Is a Throwback to 2016 · https://www.circana.com/post/wired-headphones-growth-is-a-throwback-to-2016
  - 소니코리아 (뉴스와이어 보도자료) — 소니코리아, 1979년 오리지널 워크맨 헤드폰 계승한 'MDR-3R' 출시 · https://www.newswire.co.kr/newsRead.php?no=1046508
  - Sony (일본 공식 제품 페이지) — MDR-3R | ヘッドホン | ソニー · https://www.sony.jp/headphone/products/MDR-3R/
  - Pew Research Center — About half of Americans say they spend too much time on their smartphone · https://www.pewresearch.org/short-reads/2026/09/01/about-half-of-americans-say-they-spend-too-much-time-on-their-smartphone/
  - The Harris Poll — I Never Asked For This — AI fatigue deck (Q6: 54% hear so much about AI it's starting to annoy me) · https://theharrispoll.com/wp-content/uploads/2026/07/The-Harris-Poll-I-Never-Asked-for-This-Panel-KO-Deck-061726.pdf-1.pdf
  - The Harris Poll — I Never Asked For This — report page · https://theharrispoll.com/reports/i-never-asked-for-this/
  - NBC News — Discomfort with modern technology shapes Gen Z's desire to live in the past · https://www.nbcnews.com/politics/politics-news/discomfort-modern-technology-gen-z-desire-live-past-poll-rcna340897
  - Partners Universal Innovative Research Publication (PUIRP) — Trendsetters: How Gen Z Defined 2024 · http://puirp.com/index.php/research/article/view/58
  - Market Research Future — Mechanical Keyboard Market (2026–2035) · https://www.marketresearchfuture.com/reports/mechanical-keyboard-market-1215
  - ERA (영국 디지털엔터테인먼트·소매협회) — Streamed and retail entertainment sales grew four times faster than UK economy in 2025 · https://www.eraltd.org/streamed-and-retail-entertainment-sales-grew-four-times-faster-than-uk-economy-in-2025
  - RIAA (미국음반산업협회) — RIAA Year-End Recorded Revenue Report 2025 (PDF) · https://www.riaa.com/wp-content/uploads/2026/03/RIAA-Year-End-Revenue-2025.pdf
  - e-나라지표 (과학기술정보통신부 국가승인통계) — 스마트폰 과의존 현황 · https://www.index.go.kr/unity/potal/main/EachDtlPageDetail.do?idx_cd=3061
  - 한국지능정보사회진흥원 스마트쉼센터 — 스마트쉼센터 — 과의존 상담·예방교육 신청 안내 · https://www.iapc.or.kr/

## 검증

- **1차 출처 URL**: 14개 고유 URL 전부 **HTTP 200** (2026-12-31 09:01 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 공백 제외 1,989자, 공백 포함 2,536자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 55자(82자 이하) · 첫 블록 2줄 훅
- **출처 구성**: 원 보도(MIT Technology Review, NBC News 자체 설문), 소니코리아 보도자료(뉴스와이어 배포)·소니 일본 공식 제품 페이지, 시장조사(Circana, The Harris Poll, Market Research Future, PUIRP), 영국·미국 업계 공식 집계(ERA, RIAA), 미국 퓨리서치센터, 국내 국가승인통계(e-나라지표), 한국지능정보사회진흥원 스마트쉼센터
- **사실 정정·한계 표기**: MIT 테크놀로지 리뷰가 전한 "DVD·블루레이 판매 급증"은 공식 집계와 다르다. 영국 ERA 기준 2025년 DVD·블루레이 매출은 4.7% 감소(낙폭은 축소)했고 블루레이(4K UHD 포함)가 DVD를 넘어섰으며, 미국 RIAA 기준 CD 매출은 7.8% 감소, LP는 9.3% 증가했다. PUIRP의 148% 수치는 논문이 원 판매 자료를 제시하지 않아 본문·표·체크리스트에 한계를 표기했다. 미국 DEG 자료는 degonline.org가 이 환경에서 curl 000으로 열리지 않아 출처 배열과 수치에서 제외했다.
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `cautions` 3줄이 체크리스트이고, `compareTable`은 `compareTables[0]`과 같은 값이다. `image`는 라이브 값 그대로 유지했다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

