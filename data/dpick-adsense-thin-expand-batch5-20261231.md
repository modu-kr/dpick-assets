# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 5차 (2026-12-31)

- **납품 파일**: `data/dpick-adsense-thin-expand-batch5-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch5`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 05:45 KST)
- **검증 시각**: 2026-12-31 05:44 KST · 출처 URL **28/28 HTTP 200**
- **상태**: 스테이징/납품 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: 선행 보강 4편과 1차·2차·3차·4차 각 5편에 겹치지 않는 겹치지 않는 5편(중복 0건). 4차는 GitHub `data/dpick-adsense-thin-expand-batch4-20261231.json`의 `articles[].id` 5개(`20261221-05`, `trend-06`, `trend-07`, `20261222-01`, `20261226-07`)를 먼저 확인해 제외했다.

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261223-01` | issue | IT·일자리·AI | 997 | **1843** / 2430 | 2 | 4 | 3 | 5 |
| 2 | `dpick-issue-20261226-02` | original | IT·보안 | 939 | **1832** / 2381 | 2 | 4 | 3 | 5 |
| 3 | `dpick-issue-20261229-04` | original | B2B·스마트홈 | 942 | **1833** / 2390 | 2 | 4 | 3 | 6 |
| 4 | `dpick-issue-20261222-02` | issue | 글로벌 테크·AI | 873 | **1872** / 2439 | 2 | 4 | 3 | 7 |
| 5 | `dpick-issue-20261220-01` | issue | IT·AI | 864 | **1853** / 2395 | 2 | 4 | 3 | 5 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 5편, `cfc22724`)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차 5편, `b7709eef`)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(3차 5편, `96992a0e`)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(4차 5편, `44110456`)**: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **시의성·엔터테인먼트로 스킵**: `dpick-issue-20261221-04`(12월 30·31일 ISA·연금 마감 기사로 기한 종료), `dpick-issue-20261222-05`(12월 31일 마감 연말정산 신설 항목 기사로 기한 종료), `dpick-issue-20261222-06`(연내 대중교통 공제 결제 기사로 기한 종료), `dpick-issue-20261222-09`(한강 크리스마스 마켓 기사로 행사 종료), `dpick-issue-20261222-10`(호두까기인형·송년 공연 기사로 행사 종료), `dpick-issue-20261228-fun3-03`(황연주 은퇴 경기 기사로 엔터테인먼트 계열), `dpick-issue-20261228-08`(12월 28~31일 경제 달력 기사로 주간 기한 경과), `dpick-original-20261220-morning-brief`(12월 20일 모닝 브리핑으로 시의성 경과), `dpick-original-20261220-year-end-checklist`(연말연시 체크리스트로 기한 경과)
- **선정 5편**: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
- **차순위 보류**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`(696자), `dpick-ali-20261220-03-baseus-bowie-mc2-air`(739자), `dpick-issue-20261221-04`(745자), `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`(774자), `dpick-original-20261220-morning-brief`(807자), `dpick-issue-20261222-03`(849자), `dpick-issue-20261222-05`(862자), `dpick-issue-20261222-09`(882자), `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`(892자), `dpick-issue-20261228-fun3-03`(895자), `dpick-travel-20261220-05-singapore-uss-night-safari`(903자), `dpick-ali-20261220-01-baseus-45w-powerbank`(907자), `dpick-issue-20261222-04`(908자), `dpick-coupang-20261220-05-bullsone-coolant-3l`(925자)

## 기사별 보강 내용

### 1. `dpick-issue-20261223-01` — "AI 코딩도구 도입했더니 신입 개발자 채용 40% 줄었다"…MIT·MS 연구가 드러낸 '초급 일자리' 지각변동

- URL: https://dpick.net/articles/dpick-issue-20261223-01 · kind `issue` · 분야 **IT·일자리·AI**
- 본문: **997자 → 1843자**(공백 제외), 2430자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「깃허브 코파일럿 도입 1년 뒤, 채용은 어떻게 달라졌나」 7행×3열 / 「연구가 사용한 데이터와 방법」 6행×2열
- 기준일: `2026-12-31 05:44 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261223-01-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - arXiv — AI-Assisted Programming and Labor Demand (Lindsey Raymond, Eleanor Wiske Dillon, 2026-11-23) · https://arxiv.org/abs/2611.31083
  - arXiv — AI-Assisted Programming and Labor Demand — HTML 원문 · https://arxiv.org/html/2611.31083
  - MIT 경제학과 — AI-Assisted Programming and Labor Demand (2026-11-06 작업논문 PDF) · https://economics.mit.edu/sites/default/files/2026-11/AILaborDemand_06Nov2026.pdf
  - MIT 경제학과 — AI-Assisted Programming and Labor Demand (2026-11-23 수정본 PDF) · https://economics.mit.edu/sites/default/files/inline-files/AILaborDemand_23Nov2026%20%281%29.pdf
  - NBER — AI-Assisted Programming and Labor Demand — 발표 슬라이드 · https://conference.nber.org/conf_papers/f247465.slides.pdf

### 2. `dpick-issue-20261226-02` — "세관신고 웹도 AI 해킹 뚫렸다"…86만 명 성명·생년월일·여권번호 앞 3자리 유출 추정

- URL: https://dpick.net/articles/dpick-issue-20261226-02 · kind `original` · 분야 **IT·보안**
- 본문: **939자 → 1832자**(공백 제외), 2381자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「이번 사고, 무엇이 확인됐고 무엇이 추정인가」 7행×3열 / 「유출 추정 정보와 주의할 점」 5행×3열
- 기준일: `2026-12-31 05:44 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261226-02-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 관세청 — 「여행자 휴대품 세관신고 웹 신고정보 해킹 긴급 대응 조치」 보도자료(2026-12-25) · https://www2.customs.go.kr/kcs/na/ntt/selectNttInfo.do?mi=2891&bbsId=1362&nttSn=10187783&nttSnUrl=b94d4546ed5856c06d34ce45ba3c61b9
  - 대한민국 정책브리핑 — 관세청, 여행자 세관신고 웹 신고정보 해킹 긴급 대응 조치(보도자료 전재) · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795472
  - KDI 경제교육·정보센터 — 관세청, 여행자 세관신고 웹 신고정보 해킹 긴급 대응 조치(2026-12-25 요약) · https://eiec.kdi.re.kr/policy/materialView.do?num=292090
  - 개인정보보호위원회 — 개인정보 유출 급증, 긴급대응과 현장 점검을 강화합니다(2026-12-14) · https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS212&mCode=C040030000&nttId=12720
  - 개인정보보호위원회 — 개인정보위, 각 부처 개인정보보호책임자(CPO)들과 공공부문 개인정보 유출 대응 강화(2026-12-23) · https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS211&mCode=C040020000&nttId=12755

### 3. `dpick-issue-20261229-04` — "가전·HVAC·IoT 한 판에서"…LG전자 '씽큐 프로' 북미 2,500가구 돌파, 내달 국내 출시

- URL: https://dpick.net/articles/dpick-issue-20261229-04 · kind `original` · 분야 **B2B·스마트홈**
- 본문: **942자 → 1833자**(공백 제외), 2390자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「LG 씽큐(가정용)와 LG 씽큐 프로(B2B) 비교」 6행×3열 / 「LG 씽큐 프로 확대 로드맵」 5행×3열
- 기준일: `2026-12-31 05:44 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261229-04-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - LG전자 뉴스룸 — LG전자 B2B 전용 AI홈 솔루션 'LG 씽큐 프로' 글로벌 서비스 확대(2026-12-27) · https://www.lge.co.kr/story/newsroom/236272
  - LG전자 미디어 보도자료 — B2B 전용 AI홈 솔루션 'LG 씽큐 프로' 글로벌 서비스 확대(2026-12-28) · https://www.lg.co.kr/media/release/30933
  - LG전자 미디어 보도자료 — CES 2027에서 고객의 더 나은 일상을 실현하는 피지컬 AI 비전 소개(2026-12-01) · https://www.lg.co.kr/media/release/30850
  - LG전자 미디어 보도자료 — CES 2027서 AI로 진화한 <더 프리뷰> 미디어 엔터테인먼트 경험 선보인다(2026-12-07) · https://www.lg.co.kr/media/release/30866
  - LG전자 미디어 보도자료 — 2027년형 'LG 그램 프로' 공개(2026-12-21) · https://www.lg.co.kr/media/release/30910
  - LG전자 미디어 보도자료 — 홈로봇 'LG 클로이드' 공개…'제로 레이버 홈' 비전 향한 행보 가속(2026-01-05) · https://www.lg.co.kr/media/release/29743

### 4. `dpick-issue-20261222-02` — "AI 최전선은 주머니 속"…무료 AI 비서 푼 구글 vs 온디바이스·보안 키우는 애플

- URL: https://dpick.net/articles/dpick-issue-20261222-02 · kind `issue` · 분야 **글로벌 테크·AI**
- 본문: **873자 → 1872자**(공백 제외), 2439자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「구글 제미나이 에이전트와 애플 시리 AI 비교」 6행×3열 / 「구글 제미나이 에이전트 국가별 기능 차이」 6행×3열
- 기준일: `2026-12-31 05:44 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-02-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - Google 블로그 — 늘 한발 앞서 움직이는 새로운 '제미나이 에이전트'를 만나보세요(2026-12-14) · https://blog.google/intl/ko-kr/company-news/technology/new-gemini-agent-kr/
  - Google 블로그 — Meet the new Gemini agent, built to stay steps ahead(2026-12-14) · https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/
  - Google — New Gemini agent — Proactive AI chat assistant 안내 페이지 · https://gemini.google/overview/agent/
  - Apple Newsroom — Siri AI, a profoundly more capable and personal assistant, is here(2026-09-14) · https://www.apple.com/newsroom/2026/09/siri-ai-a-profoundly-more-capable-and-personal-assistant-is-here/
  - Apple Newsroom — Apple introduces Siri AI, a profoundly more capable and personal assistant(2026-06-08) · https://www.apple.com/newsroom/2026/06/apple-introduces-siri-ai-a-profoundly-more-capable-and-personal-assistant/
  - Apple Newsroom — Apple unveils next generation of Apple Intelligence, Siri AI, and more(2026-06-08) · https://www.apple.com/newsroom/2026/06/apple-unveils-next-generation-of-apple-intelligence-siri-ai-and-more/
  - Apple Security Blog — Private Cloud Compute · https://security.apple.com/blog/private-cloud-compute/

### 5. `dpick-issue-20261220-01` — 검색부터 결제까지 AI가 대신한다…내년 55억 원 규모 '에이전틱 커머스' 실증

- URL: https://dpick.net/articles/dpick-issue-20261220-01 · kind `issue` · 분야 **IT·AI**
- 본문: **864자 → 1853자**(공백 제외), 2395자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「에이전틱 커머스 실증, 무엇을 검증하나」 6행×2열 / 「2027년 에이전틱 AI 주요 사업 한눈에」 5행×3열
- 기준일: `2026-12-31 05:44 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261220-01.webp` 외 0장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 과학기술정보통신부 — 과기정통부, 「에이전틱 AI 커넥트 2026」 개최 보도자료(2026-12-18) · https://www.msit.go.kr/bbs/view.do?sCode=user&bbsSeqNo=94&nttSeqNo=3188117
  - 대한민국 정책브리핑 — 과기정통부, 「에이전틱 AI 커넥트 2026」 개최(보도자료 전재) · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794444
  - KDI 경제교육·정보센터 — 과기정통부, 「에이전틱 AI 커넥트 2026」 개최(2026-12-18 요약) · https://eiec.kdi.re.kr/policy/materialView.do?num=291651
  - 과학기술정보통신부 — [보도참고] 실행 중심의 에이전틱 AI 생태계 선점 본격 추진 — 에이전틱 AI 이니셔티브(2026-07-23) · https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&mId=307&mPid=208&nttSeqNo=3187582&sCode=user
  - 과학기술정보통신부 — 자율형 인공지능 생태계 조성, 국민이 체감하는 서비스로(2026-12-03) · https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&nttSeqNo=3188043&sCode=user

## 검증

- **1차 출처 URL**: 28개 고유 URL 전부 **HTTP 200** (2026-12-31 05:44 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,832~1,872자, 공백 포함 2,381~2,439자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **출처 도메인**: `.go.kr`/`.or.kr`/`.kr` 공공기관(관세청·정책브리핑·KDI·개인정보보호위원회·과기정통부·LG전자)과 공식 기관·기업 채널(arXiv·MIT 경제학과·NBER, Google 블로그·Gemini 안내, Apple Newsroom·보안 블로그).
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

