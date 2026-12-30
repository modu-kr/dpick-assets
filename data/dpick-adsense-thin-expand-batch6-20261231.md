# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 6차 (2026-12-31)

- **납품 파일**: `data/dpick-adsense-thin-expand-batch6-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch6`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 05:52 KST)
- **검증 시각**: 2026-12-31 05:50 KST · 출처 URL **30/30 HTTP 200**
- **상태**: 스테이징/납품 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: 선행 4편·1차·2차·3차·4차·진행 중 5차(issue 5편)와 겹치지 않는 5편(중복 0건).

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261222-03` | issue | IT/가전·CES | 849 | **1863** / 2410 | 2 | 4 | 3 | 5 |
| 2 | `dpick-issue-20261222-08` | issue | 생활물가·기후 | 939 | **1832** / 2381 | 2 | 4 | 3 | 5 |
| 3 | `dpick-issue-20261222-05` | issue | 경제·재테크 | 862 | **1832** / 2388 | 2 | 4 | 3 | 7 |
| 4 | `dpick-travel-20261220-04-taipei-101-maokong` | travel | 여행 | 927 | **1876** / 2426 | 2 | 4 | 3 | 7 |
| 5 | `dpick-travel-20261220-05-singapore-uss-night-safari` | travel | 여행 | 903 | **1818** / 2384 | 2 | 4 | 3 | 6 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 선보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 5편)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차 5편)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(3차 5편)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(4차 5편)**: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
- **제외(진행 중 5차 5편, issue)**: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **선정**: 5차가 issue 5편을 가져간 뒤 남은 레거시 중 1차 공공/공식 출처 HTTP 200 검증이 가능한 **issue 3편(CES 2027 가전·겨울 엘니뇨·2026 연말정산 신설 공제) + travel 2편(타이베이·싱가포르)**.
- **차순위 보류**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`(696자), `dpick-ali-20261220-03-baseus-bowie-mc2-air`(739자), `dpick-issue-20261221-04`(745자), `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`(774자), `dpick-original-20261220-morning-brief`(807자), `dpick-issue-20261222-09`(882자), `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`(892자), `dpick-issue-20261228-fun3-03`(895자), `dpick-ali-20261220-01-baseus-45w-powerbank`(907자), `dpick-issue-20261222-04`(908자), `dpick-coupang-20261220-05-bullsone-coolant-3l`(925자), `dpick-issue-20261224-10`(928자), `dpick-coupang-20261220-04-morui-tl30t-powerbank`(930자), `dpick-travel-20261220-03-bangkok-chaophraya-cruise`(931자)

## 기사별 보강 내용

### 1. `dpick-issue-20261222-03` — 세탁소 갈 일 줄이는 '홈 웨트 클리닝'부터 휴머노이드 '클로이드'까지…CES 2027 앞둔 가전 전쟁

- URL: https://dpick.net/articles/dpick-issue-20261222-03 · kind `issue` · 분야 **IT·AI**
- 본문: **849자 → 1863자**(공백 제외), 2410자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2027년형 비스포크 AI 콤보, 코스별로 무엇을 하나」 4행×3열 / 「CES 2027 주요 일정과 숫자」 6행×3열
- 기준일: `2026-12-31 05:52 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-03-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - LG전자 뉴스룸 — 「“대화면 16형 노트북 무게 1kg 미만으로 더 가벼워져” LG전자, 2027년형 'LG 그램 프로' 공개」 · https://www.lge.co.kr/story/newsroom/236268
  - LG전자 뉴스룸 — 「LG전자, CES 2027에서 고객의 더 나은 일상을 실현하는 피지컬 AI 비전 소개」 · https://www.lge.co.kr/story/newsroom/236255
  - LG전자 뉴스룸 — 「LG전자, CES 2027서 AI로 진화한 <더 프리뷰(The Preview)> 미디어 엔터테인먼트 경험 선보인다」 · https://www.lge.co.kr/story/newsroom/236258
  - 삼성전자 뉴스룸 — 「삼성전자, CES 2027서 '비스포크 AI 콤보' 신모델 공개」 · https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-ces-2027%EC%84%9C-%EB%B9%84%EC%8A%A4%ED%8F%AC%ED%81%AC-ai-%EC%BD%A4%EB%B3%B4-%EC%8B%A0%EB%AA%A8%EB%8D%B8-%EA%B3%B5%EA%B0%9C
  - Consumer Technology Association(CES) — 「CES 2027」 · https://www.ces.tech/

### 2. `dpick-issue-20261222-08` — "12월인데 아이스 아메리카노·빙수가 불티"…포근한 겨울 엘니뇨가 바꾼 유통가·장바구니

- URL: https://dpick.net/articles/dpick-issue-20261222-08 · kind `issue` · 분야 **경제·재테크**
- 본문: **939자 → 1832자**(공백 제외), 2381자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「기상청 3개월전망(2026년 12월~2027년 2월)」 6행×4열 / 「이상 고온이 바꾼 12월 초 유통가 매출(전년 동기 대비)」 7행×3열
- 기준일: `2026-12-31 05:52 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-08-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 기상청 — 「3개월전망(2026년 12월~2027년 2월) 올겨울 평년보다 기온 높고, 강수량 많겠으나 기온 변동 클 가능성」 · https://www.kma.go.kr/kma/news/press_01.jsp?mode=view&num=1194776
  - 기상청 날씨누리 — 「3개월전망 해설(서울·인천·경기, 2026년 12월~2027년 2월)」 · https://www.weather.go.kr/w/repositary/xml/fct/mon/fct_mon3_109_20261123.pdf
  - 대한민국 정책브리핑 — 「3개월전망[26년 12월_27년 2월] 올겨울 평년보다 기온 높고, 강수량 많겠으나 기온 변동 클 가능성」 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156790334
  - 기상청 — 「2026년 겨울 기후전망」 · https://www.weather.go.kr/w/repositary/xml/fct/mon/fct_ssn_20261201.pdf
  - 기상청 기후정보포털 — 「기후정보포털」 · https://www.climate.go.kr/

### 3. `dpick-issue-20261222-05` — 12월 31일 지나면 놓친다! 초2 예체능 학원비·고향사랑 44%·주말부부 월세까지 2026 연말정산 신설 공제

- URL: https://dpick.net/articles/dpick-issue-20261222-05 · kind `issue` · 분야 **경제·재테크**
- 본문: **862자 → 1832자**(공백 제외), 2388자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026년 귀속 연말정산, 달라진 공제 한눈에」 7행×3열 / 「신용카드 등 소득공제 기본한도(2026년 귀속)」 2행×4열
- 기준일: `2026-12-31 05:52 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-05-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 국세청 — 「연말정산 꼼꼼하게 챙겨서 혜택으로 돌려받으세요」(보도자료, 2026-12-16) · https://nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2201&nttSn=1356780
  - 국세청 — 「2026년 귀속 연말정산 종합 안내」 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=40613
  - 국세청 — 「혼인세액공제」 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=239096
  - 대한민국 정책브리핑 — 「잠깐! 2026년 달라진 연말정산 혜택 확인하셨나요?」 · https://www.korea.kr/multi/visualNewsView.do?newsId=148978195
  - 대한민국 정책브리핑 — 「새해엔 초등 저학년 예체능 학원비 세액공제…청년미래적금도 신설」 · https://www.korea.kr/news/policyNewsView.do?newsId=148957544
  - 대한민국 정책브리핑 — 「고향사랑기부로 '설 선물 준비+세액공제' 일석이조 누린다」 · https://www.korea.kr/news/policyNewsView.do?newsId=148959271
  - 법제처 국가법령정보센터 — 「조세특례제한법 제92조(혼인에 대한 세액공제)」 · https://law.go.kr/LSW/lsLinkProc.do?joNo=009200&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11

### 4. `dpick-travel-20261220-04-taipei-101-maokong` — 타이베이 주말, 101 전망대와 마오콩 곤돌라로 도시와 산을 함께

- URL: https://dpick.net/articles/dpick-travel-20261220-04-taipei-101-maokong · kind `travel` · 분야 **여행**
- 본문: **927자 → 1876자**(공백 제외), 2426자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「타이베이 101 전망대 요금·운영(공식 안내)」 8행×3열 / 「마오콩 곤돌라 요금·운영(공식)」 6행×3열
- 기준일: `2026-12-31 05:52 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-travel-20261220-04a.webp` 외 2장)
- 참고: 여행 기사는 기존 `actionLink`(제휴 링크)·`stayCta`(아고다)·`disclosure`를 그대로 두고, `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle`만 추가했다.
- 출처(전부 curl HTTP 200):
  - TAIPEI 101 — 「Observatory Ticket Information」 · https://www.taipei-101.com.tw/en/observatory/ticket/information
  - TAIPEI 101 — 「Observatory」 · https://www.taipei-101.com.tw/en/observatory
  - 貓空纜車 (Maokong Gondola) — 「票價表」 · https://www.gondola.taipei/cp.aspx?n=E6E0CD5467B035F9
  - 貓空纜車 (Maokong Gondola) — 「營運時間」 · https://www.gondola.taipei/cp.aspx?n=BFE4B2ABA0D9FB61
  - 臺北市立動物園 (Taipei Zoo) — 「臺北市立動物園」 · https://www.zoo.gov.taipei/
  - 臺北捷運 (Taipei Metro) — 「Taipei Metro」 · https://english.metro.taipei/
  - 台灣觀光署 (Taiwan Tourism Administration) — 「Taiwan」 · https://www.taiwan.net.tw/

### 5. `dpick-travel-20261220-05-singapore-uss-night-safari` — 싱가포르 3박 4일, 유니버설 스튜디오의 낮과 야간 사파리의 밤

- URL: https://dpick.net/articles/dpick-travel-20261220-05-singapore-uss-night-safari · kind `travel` · 분야 **여행**
- 본문: **903자 → 1818자**(공백 제외), 2384자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「싱가포르 주요 명소 운영·요금 참고(2026-12-31 확인)」 6행×3열 / 「3박 4일 추천 동선」 4행×3열
- 기준일: `2026-12-31 05:52 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-travel-20261220-05a.webp` 외 2장)
- 참고: 여행 기사는 기존 `actionLink`(제휴 링크)·`stayCta`(아고다)·`disclosure`를 그대로 두고, `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle`만 추가했다.
- 출처(전부 curl HTTP 200):
  - Visit Singapore (Singapore Tourism Board) — 「Universal Studios Singapore」 · https://www.visitsingapore.com/see-do-singapore/attractions/universal-studios-singapore/
  - Visit Singapore (Singapore Tourism Board) — 「Night Safari」 · https://www.visitsingapore.com/see-do-singapore/attractions/night-safari/
  - Visit Singapore (Singapore Tourism Board) — 「Singapore Cable Car」 · https://www.visitsingapore.com/see-do-singapore/transport/singapore-cable-car/
  - Mandai Wildlife Reserve — 「Night Safari」 · https://www.mandai.com/en/night-safari.html
  - Mandai Wildlife Reserve — 「Night Safari Admission Tickets」 · https://www.mandai.com/en/tickets-and-passes/single-attractions/night-safari.html
  - Sentosa — 「Sentosa」 · https://www.sentosa.com.sg/

## 검증

- **1차 출처 URL**: 30개 고유 URL 전부 **HTTP 200** (2026-12-31 05:50 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,818~1,876자, 공백 포함 2,381~2,426자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **출처 도메인**: `.go.kr`/`.or.kr`/`.kr` 공공기관과 공식 기업·관광·시설 채널(삼성전자 뉴스룸, CES, TAIPEI 101, 마오콩 곤돌라, 타이베이 동물원·지하철·관광청, Visit Singapore, Mandai, Sentosa).
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

