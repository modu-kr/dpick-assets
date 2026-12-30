# 디픽넷 애드센스 승인 모드 — 가시 본문 <1,000자 짧은 기사 고독창성 보강안 3차 (2026-12-31)

- **납품 파일**: `data/dpick-adsense-thin-expand-batch3-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch3`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 05:27 KST)
- **검증 시각**: 2026-12-31 05:23 KST · 출처 URL **32/32 HTTP 200**
- **상태**: 스테이징/납품 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **선정 기준(수정)**: 라이브 QA 감사(`f6e7e5ac`)의 `list` 포함 가시 본문 전체(`h+p+list`) <1,000자 **68편** 중 미보강 레거시 **47편**을 모집단으로 삼아 가장 짧은 순 5편.

## 한눈에 보기

| # | 기사 id | 종류·분야 | 전(공백 제외) | 후(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261221-07` | issue·글로벌 테크 | 624 | **1968** / 2526 | 2 | 4 | 3 | 6 |
| 2 | `dpick-issue-20261221-02` | issue·IT/가전·모니터 | 664 | **1885** / 2398 | 2 | 4 | 3 | 7 |
| 3 | `dpick-issue-20261221-03` | issue·소비·유통 | 675 | **1848** / 2329 | 2 | 4 | 3 | 5 |
| 4 | `dpick-issue-20261221-01` | issue·IT/AI 플랫폼 | 679 | **1836** / 2378 | 2 | 4 | 3 | 8 |
| 5 | `dpick-ali-20261220-05-timemore-basic3-coffee-scale` | shop·쇼핑·추천템 | 682 | **1850** / 2370 | 2 | 4 | 3 | 6 |

## 선정 기준과 제외 목록

- **모집단**: 라이브 QA 감사(`data/dpick-adsense-readiness-audit-20261231.json`, 커밋 `f6e7e5ac`)의 `thinList` 68편 중 미보강 레거시 47편(issue 18 · shop 11 · original 10 · travel 5 · recipe 1 · tip 1 · briefing 1).
- **제외 유지(68편 중 레거시 아님)**: 12-20 쇼핑 특가 noindex 12편 · 기존 선보강 4편(`trend-02`, `20261221-06/08/09`) · 1차 보강 5편(`trend-01/03/04/05/09`) · 2차 보강 5편(`b7709eef`).
- **제외(레거시 47편 중)**: `dpick-issue-20261230-trend-08`(663자, 기존 지침대로 제외).
- **선정**: 레거시 47편을 글자 수 짧은 순으로 정렬해 상위 5편 — `20261221-07`(624) · `20261221-02`(664) · `20261221-03`(675) · `20261221-01`(679) · `ali-20261220-05`(682).
- **차순위 보류**: `dpick-issue-20261221-05`(689자), `dpick-ali-20261220-04-doco-high-speed-hairdryer`(696자), `dpick-issue-20261230-trend-06`(727자), `dpick-ali-20261220-03-baseus-bowie-mc2-air`(739자), `dpick-issue-20261221-04`(745자), `dpick-issue-20261230-trend-07`(757자), `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`(774자), `dpick-original-20261220-morning-brief`(807자), `dpick-issue-20261222-01`(823자), `dpick-issue-20261222-03`(849자), `dpick-issue-20261222-05`(862자), `dpick-issue-20261220-01`(864자)

## 기사별 보강 내용

### 1. `dpick-issue-20261221-07` — 코딩 없이 AI로 내 기기 광고 지우고 개조한다…'AI 역설계(디컴파일링)' 열풍

- URL: https://dpick.net/articles/dpick-issue-20261221-07 · kind `issue` · 분야 **글로벌 테크**
- 본문: **624자 → 1968자**(가시 본문 공백 제외), 2526자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「TV 운영체제별 적용 범위」 5행×4열 / 「한국·미국 제도 비교」 4행×3열
- 기준일: `2026-12-31 05:23 KST` · 기존 id·제목·이미지 경로·발행시각 유지
- 출처(전부 curl HTTP 200):
  - 클린유어TV(GitHub) — CleanYourTV 공식 저장소 — README·PROMPT.md(지원 기기·백업·복원·비활성화 절차) · https://github.com/Gathin23/cleanyourtv
  - 클린유어TV — CleanYourTV 공식 사이트 — 10주 집계(기여자 440+, 156개 브랜드 568개 TV 모델, 별점 67,600+) · https://cleanyour.tv/
  - Android Developers — Android Debug Bridge(ADB) 공식 문서 · https://developer.android.com/tools/adb
  - 국가법령정보센터 — 저작권법 [시행 2026.10.29.] 제101조의4(프로그램코드역분석)·제104조의2 · https://www.law.go.kr/LSW/lsInfoR.do?ancYnChk=0&chrClsCd=010202&efYd=20261029&lsiSeq=285693
  - U.S. Federal Register — Exemption to Prohibition on Circumvention… (89 FR 85437, 2024-24563) · https://www.federalregister.gov/documents/2024/10/28/2024-24563/exemption-to-prohibition-on-circumvention-of-copyright-protection-systems-for-access-control
  - U.S. Copyright Office — Ninth Triennial Section 1201 Proceeding, 2024 Cycle · https://www.copyright.gov/1201/2024/index.html

### 2. `dpick-issue-20261221-02` — "이 적 어떻게 잡아?"…게임 화면 보고 공략법 알려주는 AI 모니터·TV의 시대

- URL: https://dpick.net/articles/dpick-issue-20261221-02 · kind `issue` · 분야 **IT/가전·모니터**
- 본문: **664자 → 1885자**(가시 본문 공백 제외), 2398자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「LG 울트라기어 에보(45GX950C) 주요 사양」 5행×2열 / 「AI 화면 기능, 무엇이 어디로 가나」 4행×3열
- 기준일: `2026-12-31 05:23 KST` · 기존 id·제목·이미지 경로·발행시각 유지
- 출처(전부 curl HTTP 200):
  - LG전자 — AI가 게임 공략법 알려주는 프리미엄 게이밍 모니터 공개 (2026-12-17 보도자료) · https://www.lg.co.kr/media/release/30904
  - LG전자 뉴스룸 — LG전자, AI가 게임 공략법 알려주는 프리미엄 게이밍 모니터 공개 (2026.12.17) · https://www.lge.co.kr/story/newsroom/236266
  - LG전자 뉴스룸 — LG전자, CES 2027서 AI로 진화한 '더 프리뷰' 미디어 엔터테인먼트 경험 선보인다 (2026.12.07) · https://www.lge.co.kr/story/newsroom/236258
  - LG전자 — 세계 최초 4色 광원…LG 쿼드 컬러 마이크로 RGB AI (2026-12-16 보도자료) · https://www.lg.co.kr/media/release/30898
  - LG Global Newsroom — LG Electronics to Unveil Brightest UltraGear 5K2K OLED Gaming Monitor Yet, With AI Sidekick, at CES 2027 (2026-12-17) · https://www.lg.com/global/newsroom/news/media-entertainment-solution/lg-electronics-to-unveil-brightest-ultragear-5k2k-oled-gaming-monitor-yet-with-an-ai-sidekick-at-ces-2027/
  - Microsoft Learn — Manage Recall for Windows clients · https://learn.microsoft.com/en-us/windows/client-management/Manage-Recall
  - Microsoft Support — Privacy and control over your Recall experience · https://support.microsoft.com/en-us/windows/privacy/privacy-and-control-over-your-recall-experience

### 3. `dpick-issue-20261221-03` — 1,000원대 PB 우유·마감 세일 vs 백화점 2만 원대 디저트…한국 식탁의 'K자형 소비'

- URL: https://dpick.net/articles/dpick-issue-20261221-03 · kind `issue` · 분야 **소비·유통**
- 본문: **675자 → 1848자**(가시 본문 공백 제외), 2329자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026년 1분기 소득 5분위별 가계수지」 6행×4열 / 「2026년 상반기 유통업태별 매출 증감률」 6행×3열
- 기준일: `2026-12-31 05:23 KST` · 기존 id·제목·이미지 경로·발행시각 유지
- 출처(전부 curl HTTP 200):
  - 국가데이터처 — 2026년 1/4분기 가계동향조사 결과 보도자료 (2026-05-28) · https://mods.go.kr/board.es?act=view&bid=214&list_no=445277&mid=a10301010000
  - 대한민국 정책브리핑 — 2026년 1/4분기 가계동향조사 결과 — 부처 브리핑(2026-05-28) · https://www.korea.kr/briefing/policyBriefingView.do?newsId=156764007
  - 산업통상부 — '26년 상반기 및 6월 주요 유통업체 매출 동향 (2026-07-29) · https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172066/view
  - 국가데이터처 — 2026년 11월 소비자물가동향 (2026-12-02) · https://www.mods.go.kr/board.es?act=view&bid=213&list_no=448189&mid=a10301040100
  - 대한민국 정책브리핑 — 11월 소비자물가 2.7%↑…3개월 연속 둔화 (2026-12-02) · https://www.korea.kr/news/policyNewsView.do?newsId=148977009

### 4. `dpick-issue-20261221-01` — 대화형 AI 검색·유튜브 바로 결제·개인형 AI 비서 춘추전국…2026 연말 플랫폼 지형도

- URL: https://dpick.net/articles/dpick-issue-20261221-01 · kind `issue` · 분야 **IT/AI 플랫폼**
- 본문: **679자 → 1836자**(가시 본문 공백 제외), 2378자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026 연말 플랫폼 3대 축」 3행×4열 / 「한국 vs 미국: 영상 결제는 지금 어디까지」 4행×3열
- 기준일: `2026-12-31 05:23 KST` · 기존 id·제목·이미지 경로·발행시각 유지
- 출처(전부 curl HTTP 200):
  - Google Blog — UCP checkout expands across Google and more platforms (2026-12-10) · https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/
  - YouTube Blog — G마켓이 유튜브 쇼핑 제휴 프로그램의 첫 '오픈마켓' 파트너로 합류합니다! (2026-11-30) · https://blog.youtube/intl/ko-kr/news-and-events/youtube-shopping-gmarket/
  - Google Blog — 2026년 디지털 광고 및 커머스 전망 (2026-02-12) · https://blog.google/intl/ko-kr/company-news/technology/2026-digital-ads-commerce-outlook-kr/
  - Google Blog — AI 검색의 새로운 시대 — I/O 2026 (2026-05-19) · https://blog.google/intl/ko-kr/company-news/technology/search-io-2026/
  - Google Blog — 구글 I/O 2026: 에이전틱 제미나이 시대의 시작 (2026-05-19) · https://blog.google/intl/ko-kr/company-news/technology/sundar-pichai-io-2026-kr/
  - Google Korea Blog — 구글 검색: AI 모드를 이제 한국에서도 만나볼 수 있습니다 (2025-09-08) · https://blog.google/intl/ko-kr/products/explore-get-answers/ai-mode-in-korean/
  - Google 검색 고객센터 — Google 검색의 AI 모드로 AI 기반 대답 받기 · https://support.google.com/websearch/answer/16011537?hl=ko-KR
  - OpenAI — Introducing ChatGPT agent (2025-07-17) · https://openai.com/index/introducing-chatgpt-agent/

### 5. `dpick-ali-20261220-05-timemore-basic3-coffee-scale` — 집에서도 카페 한 잔 — TIMEMORE Basic 3 커피 스케일, 3만 6천 원대 홈카페 입문

- URL: https://dpick.net/articles/dpick-ali-20261220-05-timemore-basic3-coffee-scale · kind `shop` · 분야 **None**
- 본문: **682자 → 1850자**(가시 본문 공백 제외), 2370자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「TIMEMORE Basic 3 공식 사양」 7행×2열 / 「구매처별 비교(2026년 12월 확인)」 4행×3열
- 기준일: `2026-12-31 05:23 KST` · 기존 id·제목·이미지 경로·발행시각 유지
- 출처(전부 curl HTTP 200):
  - TIMEMORE — Basic 3.0 Electronic Espresso Scale with Timer — 공식 제품 페이지 · https://www.timemore.com/products/timemore-basic-3-0-electronic-espresso-scale-with-timer
  - TIMEMORE — Coffee Scales — 공식 컬렉션 페이지 · https://www.timemore.com/collections/coffee-scale
  - TIMEMORE UK — TIMEMORE Basic 3.0 — 공식 제품 안내 · https://timemore.uk/coffee-scales/basic-3/
  - 관세청 — 특송물품 통관 — 목록통관·간이수입신고·면세제도 · https://www.customs.go.kr/kcs/cm/cntnts/cntntsView.do?cntntsId=819&mi=2821
  - 관세청 — 해외직구물품 예상세액 조회 · https://www.customs.go.kr/kcs/ad/tax/BuyTaxCalculation.do?mi=808
  - 소비자24 — 통관절차 개관 — 해외직구 전 점검 사항 · https://www.consumer.go.kr/consumer/subIndex/1254.do

## 검증

- **1차 출처 URL**: 32개 고유 URL 전부 **HTTP 200** (2026-12-31 05:23 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 명칭·경로 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,836~1,968자, 공백 포함 2,329~2,526자 (기준 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`·`sources`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

