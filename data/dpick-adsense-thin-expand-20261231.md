# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 (2026-12-31)

- **납품 파일**: `data/dpick-adsense-thin-expand-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 04:11 KST)
- **검증 시각**: 2026-12-31 04:30 KST · 출처 URL **17/17 HTTP 200**
- **상태**: 스테이징/납품 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **신청자**: 유나(`@una78`) 2026-12-30 18:47 요청(애드센스 승인 100% 모드) · 유나 팀 선보강 4편(`#122`)과 중복 회피

## 한눈에 보기

| # | 기사 id | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261230-trend-01` | 세제·직장인 | 659 | **1958** / 2483 | 2 | 4 | 3 | 4 |
| 2 | `dpick-issue-20261230-trend-03` | 청년·일자리 | 637 | **1853** / 2390 | 2 | 4 | 3 | 4 |
| 3 | `dpick-issue-20261230-trend-04` | 경제·지표 | 650 | **1935** / 2368 | 2 | 4 | 3 | 3 |
| 4 | `dpick-issue-20261230-trend-05` | 소상공인·정책금융 | 633 | **1942** / 2456 | 2 | 4 | 3 | 3 |
| 5 | `dpick-issue-20261230-trend-09` | 날씨·생활 | 692 | **1869** / 2350 | 2 | 4 | 3 | 3 |

## 선정 기준과 제외 목록

- 라이브 444편 중 본문(공백 제외) **<1,000자 162편**을 전수 식별했다.
- **제외(유나 팀 선보강 4편, `#122`)** — 중복 방지: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(12-20 쇼핑 특가 12편)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(엔터테인먼트·타임 계열)**: <1,000자 목록에 해당 기사 0건
- **선정**: 브리프 우선순위 `trend-02/03/04/05` 중 남은 **trend-03·04·05** + 같은 배치 차순위 **trend-01·trend-09** = 5편
- **보류**: `dpick-issue-20261230-trend-08`(663자), `dpick-issue-20261230-trend-06`(727자), `dpick-issue-20261230-trend-07`(757자) — trend-08은 출처가 해외 기업 뉴스룸·제품 페이지뿐이어서 1차 공공 출처 요건을 맞추기 어려워 제외

## 기사별 보강 내용

### 1. `dpick-issue-20261230-trend-01` — "월급 그대로인데 세금 19만~55만 원 줄어들 전망"…소득세 과표구간 1,500만·5,300만 원으로

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-01 · kind `original` · 분야 **세제·직장인**
- 본문: **659자 → 1958자**(공백 제외), 2483자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「소득세 과표구간·식대 비과세, 무엇이 바뀌나」 6행×3열 / 「총급여별 세부담 경감 예시(지방소득세 포함)」 2행×4열
- 기준일: `2026-12-31 04:26 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-01-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 재정경제부 — 「월급방위대」 1호 과제로 「물가를 반영한 소득세 과표구간 합리적 개편 및 식대 비과세 상향」 발표 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795815
  - 대한민국 정책브리핑 — 직장인 세부담 줄인다…소득세 과표구간 상향·식대 비과세 확대 · https://www.korea.kr/news/policyNewsView.do?newsId=148978926
  - KDI 경제교육·정보센터 — 「월급방위대」 1호 과제로 「물가를 반영한 소득세 과표구간 합리적 개편 및 식대 비과세 상향」 발표 · https://eiec.kdi.re.kr/policy/materialView.do?num=292223&pg=&topic=P
  - 재정경제부 — 靑, 「월급방위대」 1호 과제로 「물가를 반영한 소득세 과표구간 합리적 개편 및 식대 비과세 상향」 발표 · https://www.mofe.go.kr/nw/nes/detailNesDtaView.do?searchBbsId1=MOSFBBS_000000000028&searchNttId1=MOSF_000000000080394&menuNo=4010100

### 2. `dpick-issue-20261230-trend-03` — "AI 배운 청년 뽑으면 월 최대 235만 원"…고용부, 1월 6일부터 참여기업 모집

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-03 · kind `original` · 분야 **청년·일자리**
- 본문: **637자 → 1853자**(공백 제외), 2390자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「청년 AI 첫 일자리 경력 지원 사업 한눈에」 6행×2열 / 「기업·청년 지원 조건 비교」 4행×3열
- 기준일: `2026-12-31 04:26 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-03-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 고용노동부 — 인공지능(AI) 전환의 시대, 청년의 인공지능(AI) 첫 경력을 함께 만들어갈 기업을 모집합니다 · https://www.moel.go.kr/news/enews/report/enewsView.do?news_seq=20491
  - 고용노동부 — 2027년 청년 AI 첫 일자리 경력지원 사업 참여기업 모집공고 · https://www.moel.go.kr/news/notice/noticeView.do?bbs_seq=20261201393
  - 한국산업인력공단 HRD4U — 청년 AI 첫 일자리 경력지원 사업 - 기업 · https://hrd4u.or.kr/youthfirstjob/biz/main.do
  - 대한민국 정책브리핑 — '청년 AI 첫 일자리' 지원…채용 기업에 1인당 월 최대 235만 원 · https://www.korea.kr/news/policyNewsView.do?newsId=148978931

### 3. `dpick-issue-20261230-trend-04` — "기업 체감경기 2년 만에 최대 하락"…12월 CBSI 100.7, 새해 1월 전망 97.7

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-04 · kind `original` · 분야 **경제·지표**
- 본문: **650자 → 1935자**(공백 제외), 2368자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026년 12월 기업 체감경기 주요 지표」 6행×4열 / 「제조업·비제조업 하락 요인과 기업 경영 애로」 2행×3열
- 기준일: `2026-12-31 04:26 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-04-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 한국은행 — 2026년 12월 기업경기조사 결과 및 경제심리지수(ESI) · https://www.bok.or.kr/portal/bbs/B0000501/view.do?menuNo=200690&nttId=11068254
  - 한국은행 — 2026년 12월 기업경기조사 결과 및 경제심리지수(ESI)(국문) PDF · https://www.bok.or.kr/fileSrc/portal/f32af2cca93b4501bdbe08248c6bbcce/2/f47463f3ae4c4ca3aac286f365d2318c.pdf
  - 한국은행 경제통계시스템(ECOS) — 기업경기조사 통계(통계보기) · https://ecos.bok.or.kr/#/Short/0000000284

### 4. `dpick-issue-20261230-trend-05` — "소상공인에 16조 6,500억 원 새로 푼다"…이차보전 2조 신설, 7% 고금리 대출은 4.5%로

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-05 · kind `original` · 분야 **소상공인·정책금융**
- 본문: **633자 → 1942자**(공백 제외), 2456자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2027년 소상공인 정책금융, 2026년과 비교」 6행×3열 / 「2027년 자금 유형별 규모와 조건」 5행×3열
- 기준일: `2026-12-31 04:26 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-05-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 중소벤처기업부 — 금융 문턱은 낮추고, 성장 기회는 넓힌다 중기부, '27년 소상공인 정책금융 16.7조원 신규 공급 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156795876
  - KDI 경제교육·정보센터 — 금융 문턱은 낮추고, 성장 기회는 넓힌다 중기부, '27년 소상공인 정책금융 16.7조원 신규 공급 · https://eiec.kdi.re.kr/policy/materialView.do?num=292221
  - 중소벤처기업부 — 금융 문턱은 낮추고, 성장 기회는 넓힌다 중기부, ‘27년 소상공인 정책금융 16.7조원 신규 공급 · https://www.mss.go.kr/site/smba/ex/bbs/View.do?cbIdx=86&bcIdx=1073801&parentSeq=1073801

### 5. `dpick-issue-20261230-trend-09` — "31일 전국 눈비, 새해 첫날 서울 -13도"…연말연시 한파 예보

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-09 · kind `original` · 분야 **날씨·생활**
- 본문: **692자 → 1869자**(공백 제외), 2350자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「연말연시 날씨 한눈에(12월 30일 17시 발표)」 5행×4열 / 「31일~1월 1일 지역별 예상 적설·강수」 6행×3열
- 기준일: `2026-12-31 04:26 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-09-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 기상청 — 예보 통보문(2026년 12월 30일 17:00 발표, 전국) · https://www.weather.go.kr/w/forecast/notice.do?stnId=108
  - 기상청 — 예보 통보문(2026년 12월 30일 17:00 발표, 서울·인천·경기) · https://www.weather.go.kr/w/forecast/notice.do?stnId=109
  - 기상청 날씨누리 — 예보 종합(단기예보) · https://www.weather.go.kr/w/weather/forecast/short-term.do

## 검증

- **1차 출처 URL**: 17개 고유 URL 전부 **HTTP 200** (2026-12-31 04:26 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII(휴대전화·주민번호·개인 이메일) 0 · 내부 경로 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,853~1,958자, 공백 포함 2,350~2,483자 (1,800~2,500자)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`compareTables`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

