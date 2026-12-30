# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 10차 (2026-12-31)

- **납품 파일**: `data/dpick-adsense-thin-expand-batch10-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch10`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 06:40 KST)
- **검증 시각**: 2026-12-31 06:35 KST · 출처 URL **29/29 HTTP 200**
- **상태**: 스테이징/납품 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: GitHub `main`의 1차~9차 JSON(`dpick-adsense-thin-expand-20261231`, `batch2`~`batch9`)에서 45편 id를 모두 읽어 제외했고, 10차 선정 5편과 교집합 **0건**이다.

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-ali-20261220-04-doco-high-speed-hairdryer` | shop | 쇼핑·추천템 | 696 | **1894** / 2413 | 2 | 4 | 3 | 8 |
| 2 | `dpick-coupang-20261220-02-homeplanet-humidifier-4l` | shop | 쇼핑·추천템 | 936 | **1848** / 2372 | 2 | 4 | 3 | 6 |
| 3 | `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama` | shop | 쇼핑·추천템 | 982 | **1825** / 2347 | 2 | 4 | 3 | 6 |
| 4 | `dpick-issue-20261222-04` | issue | 글로벌 테크·하드웨어 | 908 | **1834** / 2400 | 2 | 4 | 3 | 5 |
| 5 | `dpick-issue-20261224-10` | original | 여행·글로벌 | 928 | **1853** / 2402 | 2 | 4 | 3 | 6 |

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
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **시의성·엔터테인먼트로 스킵**: `dpick-issue-20261222-09`(한강 크리스마스 마켓 기사로 행사 종료), `dpick-issue-20261228-fun3-03`(황연주 은퇴 경기 기사로 엔터테인먼트 계열), `dpick-issue-20261228-08`(12월 28~31일 경제 달력 기사로 주간 기한 경과), `dpick-original-20261220-morning-brief`(12월 20일 모닝 브리핑으로 시의성 경과), `dpick-issue-20261222-10`(호두까기인형·송년 공연 기사로 행사 종료)
- **선정 5편**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`, `dpick-coupang-20261220-02-homeplanet-humidifier-4l`, `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`, `dpick-issue-20261222-04`, `dpick-issue-20261224-10`
- **남은 후보(7편)**: `dpick-issue-20261220-07`(966자)

## 기사별 보강 내용

### 1. `dpick-ali-20261220-04-doco-high-speed-hairdryer` — 110,000rpm·최대 75m/s는 판매처 표기 — DOCO 고속 헤어드라이어 3만 8천 원대

- URL: https://dpick.net/articles/dpick-ali-20261220-04-doco-high-speed-hairdryer · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **696자 → 1894자**(공백 제외), 2413자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「DOCO 고속 헤어드라이어 표기 비교」 7행×3열 / 「한국소비자원 BLDC 헤어드라이어 10종 시험 vs DOCO 표기」 7행×3열
- 기준일: `2026-12-31 06:25 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-ali-20261220-04.webp` 외 0장)
- 참고: 기존 라이브 기사에 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`imageNotice`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했다(알리·쿠팡 2편은 누락된 `imageAlt`도 실제 이미지 확인 후 추가, 개발 반영 시 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - DOCO LAB — About Us — 샤오커우 테크놀로지(상하이) 유한회사·브랜드 소개 · https://docolabshop.com/pages/about-us
  - DOCO LAB — High-speed hair dryer - space gray/clear white — 공식 글로벌몰 제품 페이지 · https://docolabshop.com/products/high-speed-hair-dryer-space-gray-clear-white
  - DOCO LAB — Hair Care Series — 공식 컬렉션 · https://docolabshop.com/collections/hair-care-series
  - 소비자24(한국소비자원) — BLDC 헤어드라이어 품질비교시험 결과 — 건조속도·열풍온도 등 주요 성능과 가격을 꼼꼼히 살펴야 · https://www.consumer.go.kr/user/ftc/consumer/cnsmrBBS/80/selectInfoCmprDetail.do?infoId=A1081476
  - 제품안전정보센터(국가기술표준원) — DOCO H800 안전확인 인증 HU073605-24001 · https://www.safetykorea.kr/release/certDetail?certNum=HU073605-24001
  - 관세청 — 특송물품 통관 — 목록통관·간이수입신고·면세제도 · https://www.customs.go.kr/kcs/cm/cntnts/cntntsView.do?cntntsId=819&mi=2821
  - 관세청 — 해외직구물품 예상세액 조회 · https://www.customs.go.kr/kcs/ad/tax/BuyTaxCalculation.do?mi=808
  - 소비자24 — 통관절차 개관 — 해외직구 전 점검 사항 · https://www.consumer.go.kr/consumer/subIndex/1254.do

### 2. `dpick-coupang-20261220-02-homeplanet-humidifier-4l` — 겨울 건조함엔 4L 대용량 — 홈플래닛 초음파 가습기 RD210, 2만 3천 원대

- URL: https://dpick.net/articles/dpick-coupang-20261220-02-homeplanet-humidifier-4l · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **936자 → 1848자**(공백 제외), 2372자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「홈플래닛 RD210 판매 페이지 표기」 8행×2열 / 「한국소비자원 초음파 가습기 4종 시험 결과(2025)」 5행×5열
- 기준일: `2026-12-31 06:25 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-coupang-20261220-02a.webp` 외 1장)
- 참고: 기존 라이브 기사에 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`imageNotice`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했다(알리·쿠팡 2편은 누락된 `imageAlt`도 실제 이미지 확인 후 추가, 개발 반영 시 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - 소비자24(한국소비자원) — 비교공감 제2025-18호 가습기 — 가습기 품질비교 결과 · https://www.consumer.go.kr/user/ftc/consumer/cnsmrBBS/79/selectInfoRptDetail.do?infoId=A1081112
  - 소비자24 — 비교공감 가습기 — 붙임4 소비자 주의사항 · https://www.consumer.go.kr/user/ftc/consumer/scCmmUtil/79/userFileInfoDownload.do?fileDetailSn=04&fileGroupNo=000224837&funcType=colctInfoFunction
  - 질병관리청 국가건강정보포털 — 겨울철 한파대비 건강수칙 · https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=2048
  - 환경부 환경보건포털 — 화학물질과 생활화학제품 — 가습기살균제 · https://www.ehtis.or.kr/cmn/sym/mnu/mpm/60001041/htmlMenuView.do
  - 한국에너지공단 — 난방비 절약 실천요령 — 냉난방 효율개선 지원안내센터 · https://min24.energy.or.kr/consult/info/view4.do
  - 대한민국 정책브리핑 — 가습기, 안전하게 사용하기 위한 세척요령(보건복지부·질병관리본부) · https://www.korea.kr/news/healthView.do?newsId=148721624

### 3. `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama` — 보일러 켜기 전 몸을 데우는 잠옷 — 어나더디 피치기모 커플 잠옷 세트, 1만 5천 원대

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **982자 → 1825자**(공백 제외), 2347자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「어나더디 잠옷 판매처 비교(2026년 12월 기준)」 6행×3열 / 「겨울철 실내 환경 권고값」 5행×3열
- 기준일: `2026-12-31 06:25 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/coupang-w02-1.webp` 외 1장)
- 참고: 기존 라이브 기사에 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`imageNotice`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했다(알리·쿠팡 2편은 누락된 `imageAlt`도 실제 이미지 확인 후 추가, 개발 반영 시 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - 어나더디 공식몰 — 마일드 소프트 긴팔 기모 커플 잠옷 파자마 세트 — 상품 상세 · https://anotherd.kr/product/detail.html?product_no=374
  - 어나더디 공식몰 — 어나더디잠옷 — 공식몰 메인 · https://anotherd.kr/
  - 주식회사 지담 — 브랜드(어나더디) — 운영사 소개 · https://jidamcorp.com/anotherd/
  - 한국에너지공단 — 일상 속 작은 실천이 난방비 절약의 핵심 — 보도자료 · https://www.energy.or.kr/front/board/View3.do?boardMngNo=3&boardNo=10024875
  - 한국에너지공단 — 난방비 절약 실천요령 — 냉난방 효율개선 지원안내센터 · https://min24.energy.or.kr/consult/info/view4.do
  - 질병관리청 국가건강정보포털 — 겨울철 한파대비 건강수칙 · https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=2048

### 4. `dpick-issue-20261222-04` — 오픈AI·조니 아이브의 첫 AI 기기, 내년으로 연기…애플 소송이 흔든 공급망

- URL: https://dpick.net/articles/dpick-issue-20261222-04 · kind `issue` · 분야 **글로벌 테크·하드웨어**
- 본문: **908자 → 1834자**(공백 제외), 2400자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「오픈AI 첫 AI 기기 주요 시점」 7행×3열 / 「애플 v. 오픈AI·io 소송 기록」 7행×2열
- 기준일: `2026-12-31 06:25 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-04-1.webp` 외 0장)
- 참고: 기존 라이브 기사에 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`imageNotice`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했다(알리·쿠팡 2편은 누락된 `imageAlt`도 실제 이미지 확인 후 추가, 개발 반영 시 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - OpenAI — A letter from Sam & Jony — io 공개(2025-05-21) 및 합류 업데이트(2025-07-09) · https://openai.com/sam-and-jony/
  - CourtListener — Apple Inc. v. Liu, 5:26-cv-07078 — docket · https://www.courtlistener.com/docket/73602437/apple-inc-v-liu/
  - CourtListener(미국 연방법원 기록) — Defendants' Counterclaims and Answer, Doc 217 (2026-11-27) · https://storage.courtlistener.com/recap/gov.uscourts.cand.474095/gov.uscourts.cand.474095.217.0.pdf
  - CourtListener(미국 연방법원 기록) — First Amended Complaint, Doc 220 · https://storage.courtlistener.com/recap/gov.uscourts.cand.474095/gov.uscourts.cand.474095.220.0.pdf
  - CourtListener(미국 연방법원 기록) — Complaint, Doc 1 (2026-07-10) · https://storage.courtlistener.com/recap/gov.uscourts.cand.474095/gov.uscourts.cand.474095.1.0.pdf

### 5. `dpick-issue-20261224-10` — 일본·동남아 근거리 81% 몰렸지만 경비는 상승…연말 연차 여행 지형도

- URL: https://dpick.net/articles/dpick-issue-20261224-10 · kind `original` · 분야 **여행·글로벌**
- 본문: **928자 → 1853자**(공백 제외), 2402자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「연말 해외여행 검색 데이터(호텔스컴바인·카약, 2026-11-25)」 8행×3열 / 「일본 숙박세 비교(2026년 12월 현재)」 3행×3열
- 기준일: `2026-12-31 06:25 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261224-10-1.webp` 외 0장)
- 참고: 기존 라이브 기사에 없던 `subtitle`·`byline`·`categoryLabel`·`checkedAt`·`imageCaption`·`imageNotice`·`compareTables`·`cautions`·`faq`·`sources`·`checkedAtKst`를 추가했다(알리·쿠팡 2편은 누락된 `imageAlt`도 실제 이미지 확인 후 추가, 개발 반영 시 템플릿의 해당 필드 렌더링 확인 필요).
- 출처(전부 curl HTTP 200):
  - 교토시 — 宿泊税について — 숙박세 제도와 2026년 3월 1일 세율 개정 · https://www.city.kyoto.lg.jp/gyozai/page/0000236942.html
  - 교토시 — よくある質問: 숙박되는 분 대상(2026년 3월 세율 개정) · https://www.city.kyoto.lg.jp/gyozai/page/0000346705.html
  - 홋카이도 — 北海道宿泊税のお知らせ — 홋카이도 숙박세 안내 · https://hokkaido-shukuhakuzei.pref.hokkaido.lg.jp/
  - 홋카이도 — 宿泊税税率一覧(2026年3月1日時点) — 2026년 4월 1일 이후 세율 · https://www.pref.hokkaido.lg.jp/fs/1/3/0/4/4/4/1/3/_/%E7%A8%8E%E7%8E%87%E4%B8%80%E8%A6%A70301.pdf
  - 삿포로시 — 宿泊税／札幌市 — 삿포로시 숙박세 · https://www.city.sapporo.jp/s024/199049.html
  - 일본정부관광국(JNTO) 서울사무소 — 방일 한국인 여행자수, 연간 누계 최초 1,000만 명 도달 — 보도자료 · https://www.japan.travel/ko/kr/topic/bodojaryo-bangil-hangugin-yeohaengjasu-yeongan-nugye-coeco-1000-man-myeong-dodal/

## 검증

- **1차 출처 URL**: 29개 고유 URL 전부 **HTTP 200** (2026-12-31 06:35 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,825~1,894자, 공백 포함 2,347~2,413자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 52자(82자 이하) · 첫 블록 2줄 훅
- **출처 구성**: 브랜드·제조사 공식(DOCO LAB, 어나더디, 지담), 공공기관(소비자24·한국소비자원, 제품안전정보센터, 관세청, 질병관리청, 환경보건포털, 한국에너지공단, 정책브리핑), 공개 법원 기록(CourtListener), 일본 지자체·JNTO 공식 자료, OpenAI 공식 글
- **한계 표기**: 쿠팡 판매 페이지(홈플래닛·어나더디)는 curl 403이라 출처 배열에서 제외하고 본문에 "2026년 12월 20·21일 판매 페이지 기준"으로 표기했다. 호텔스컴바인·카약 검색 분석은 공개 URL이 없어 본문·표에 발표일(2026-11-25)과 기준 기간을 명시했다.
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `cautions` 3줄이 체크리스트이고, `compareTable`은 `compareTables[0]`과 같은 값이다. `actionLink`·`image`·`images`는 라이브 값 그대로 유지했다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

