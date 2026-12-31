# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 4차 (2026-12-31)

- **보강안 파일**: `data/dpick-adsense-thin-expand-batch4-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch4`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 05:31 KST)
- **검증 시각**: 2026-12-31 05:31 KST · 출처 URL **32/32 HTTP 200**
- **상태**: 스테이징 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: 선행 보강 4편·1차(`trend-01·03·04·05·09`)·2차 5편·진행 중 3차(가장 짧은 순 상위 5편: `issue-20261221-07/02/03/01`, `ali-timemore`)와 겹치지 않는 차순위 5편(중복 0건).

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261221-05` | issue | 경제·증시 | 689 | **1948** / 2478 | 2 | 4 | 3 | 8 |
| 2 | `dpick-issue-20261230-trend-06` | original | 금융·재테크 | 727 | **1873** / 2348 | 2 | 4 | 3 | 5 |
| 3 | `dpick-issue-20261230-trend-07` | original | IT·반도체 | 757 | **1940** / 2475 | 2 | 4 | 3 | 7 |
| 4 | `dpick-issue-20261222-01` | issue | IT/모바일·AI | 823 | **1895** / 2407 | 2 | 4 | 3 | 6 |
| 5 | `dpick-issue-20261226-07` | original | 교육·소비 | 906 | **1951** / 2433 | 2 | 4 | 3 | 6 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 5편)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차 5편)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(진행 중 3차 5편, 레거시 47편 최단 5편)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **선정**: 레거시 47편을 글자 수 순으로 놓았을 때 7·9·12·15·24위에 해당하는 original·issue 5편. 3차(최단 1~6위)와 겹치지 않도록 중간~상위 구간에서 고르되, 1차 공공/공식 출처 검증이 가능한 기사만 남겼다.
- **중복·시의성 사전 스킵**: 연말정산·ISA·연금(issue-20261221-04·20261222-05·20261222-06)은 라이브 2027-01 매거진·기존 보강 기사와 정책·수치가 겹쳐 제외, CES 가전(20261222-03)은 유사 주제 다수로 보류, 12-20 shop·travel은 1차 출처가 없어 제외.
- **차순위 보류**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`(696자), `dpick-ali-20261220-03-baseus-bowie-mc2-air`(739자), `dpick-issue-20261221-04`(745자), `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`(774자), `dpick-original-20261220-morning-brief`(807자), `dpick-issue-20261222-03`(849자), `dpick-issue-20261222-05`(862자), `dpick-issue-20261220-01`(864자), `dpick-issue-20261222-02`(873자), `dpick-issue-20261222-09`(882자), `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`(892자), `dpick-issue-20261228-fun3-03`(895자), `dpick-travel-20261220-05-singapore-uss-night-safari`(903자), `dpick-ali-20261220-01-baseus-45w-powerbank`(907자)

## 기사별 보강 내용

### 1. `dpick-issue-20261221-05` — "12월 말 들고 있으면 배당?"…코스피 결산배당 68%는 기준일이 내년이다

- URL: https://dpick.net/articles/dpick-issue-20261221-05 · kind `issue` · 분야 **경제·증시**
- 본문: **689자 → 1948자**(공백 제외), 2478자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「결산배당 기준일 제도, 무엇이 달라졌나」 6행×3열 / 「고배당기업 배당소득 분리과세 한눈에 보기」 7행×2열
- 기준일: `2026-12-31 05:31 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261221-05-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 국세청 — 배당도 받고 세금혜택도 누리고…고배당기업 배당에 대한 분리과세로 세부담 완화(보도참고자료, 2026-03-09) · https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2201&nttSn=1349597
  - 금융위원회 — 조세특례제한법 시행령 개정안 국무회의 의결 — 배당소득 과세특례 대상기업 공시방법 및 지원계획(2026-02-24) · https://fsc.go.kr/no010101/86322
  - 법제처 국가법령정보센터 — 조세특례제한법 제104조의27(고배당기업 주식 배당소득에 대한 과세특례) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=010427&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
  - 금융위원회 — 배당액을 보고 투자할 수 있도록 배당절차를 개선하겠습니다 — 글로벌 스탠다드에 부합하는 배당절차 개선방안(2023-01-31) · https://www.fsc.go.kr/no010101/79358
  - KDI 경제교육·정보센터(금융감독원 자료) — 올해부터 분기배당도 배당액이 얼마인지 알고 투자할 수 있습니다(2025-02-16) · https://eiec.kdi.re.kr/policy/materialView.do?num=263294
  - 한국상장회사협의회 — 12월 결산 상장사 2026년 정기총회 운영 현황 및 주요 특징(2026-04-14) · https://www.klca.or.kr/
  - 한국예탁결제원 — 유가증권시장 12월 결산 상장법인 결산 현금배당 종목 현황 · https://www.ksd.or.kr/
  - 법제처 국가법령정보센터 — 자본시장과 금융투자업에 관한 법률 제165조의12(이익배당의 특례) · https://www.law.go.kr/LSW/lsLinkProc.do?lsNm=%EC%9E%90%EB%B3%B8%EC%8B%9C%EC%9E%A5%EA%B3%BC+%EA%B8%88%EC%9C%B5%ED%88%AC%EC%9E%90%EC%97%85%EC%97%90+%EA%B4%80%ED%95%9C+%EB%B2%95%EB%A5%A0&mode=4

### 2. `dpick-issue-20261230-trend-06` — "예금 최고금리 역전"…SC제일은행 4.25%, 저축은행 최고 4.22% 제쳤다

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-06 · kind `original` · 분야 **금융·재테크**
- 본문: **727자 → 1873자**(공백 제외), 2348자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「12월 29일 기준 1년 정기예금 금리 비교」 7행×3열 / 「1,000만 원 12개월 예치 세후 이자(단리·이자소득세 15.4%)」 5행×3열
- 기준일: `2026-12-31 05:31 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-06-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 전국은행연합회 소비자포털 — 예금상품금리비교(1년 정기예금) · https://portal.kfb.or.kr/compare/receiving_deposit_3.php
  - 저축은행중앙회 — 상품공시 - 맞춤상품검색 - 정기예금 · https://www.fsb.or.kr/ratcodi_0100.act
  - 금융감독원 금융상품한눈에 — 정기예금 | 저축 | 금융감독원 금융상품통합비교공시 · https://finlife.fss.or.kr/finlife/svings/fdrmDpst/list.do?menuNo=700002
  - 한국은행 — 통화정책방향(2026.11.26) 보도자료 · https://www.bok.or.kr/portal/bbs/P0000559/view.do?depth=201150&menuNo=200690&nttId=11067084&oldMenuNo=200690&pageIndex=1&pageUnit=10&programType=newsData
  - 예금보험공사 — 예금자보호 제도 안내(1인당 원금과 이자 합계 1억 원) · https://www.kdic.or.kr/

### 3. `dpick-issue-20261230-trend-07` — 삼성전기 3분기 영업이익 6,910억 '역대 최대'…엔비디아 루빈 기판·AI MLCC가 끌었다

- URL: https://dpick.net/articles/dpick-issue-20261230-trend-07 · kind `original` · 분야 **IT·반도체**
- 본문: **757자 → 1940자**(공백 제외), 2475자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「삼성전기 공시·보도자료로 본 실적과 주요 계약」 6행×3열 / 「2026년 3분기 사업부문별 매출」 4행×4열
- 기준일: `2026-12-31 05:31 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-07-1.webp` 외 2장)
- 출처(전부 curl HTTP 200):
  - 삼성전기 뉴스룸 — 삼성전기, 2026년 3분기 경영실적 · https://www.samsungsem.com/kr/newsroom/news/view.do?id=10627
  - 삼성전기 뉴스룸 — 삼성전기, 글로벌 대형기업과 3,605억 원 규모 '메모리 반도체용 패키지기판' 장기 공급계약 체결 · https://www.samsungsem.com/kr/newsroom/news/view.do?id=10601
  - 삼성전기 뉴스룸 — 삼성전기, 세종사업장 4조 2,700억 원, 베트남법인 2조 5,100억 원 투자... AI 서버용 반도체 기판 증설 · https://www.samsungsem.com/kr/newsroom/news/view.do?id=10561
  - 삼성전기 뉴스룸 — 삼성전기-엔비디아, AI 인프라 확충 위한 협력 강화 · https://www.samsungsem.com/kr/newsroom/news/view.do?id=10702
  - 삼성전기 뉴스룸 — 삼성전기-엔비디아, 세종사업장서 신공장 현장 점검 및 '루빈(Rubin)'용 패키지 기판 샘플 투입식 개최 · https://www.samsungsem.com/kr/newsroom/news/view.do?id=10781
  - 삼성전기 뉴스룸 — 삼성전기, 2025년 4분기 경영실적 · https://www.samsungsem.com/kr/newsroom/news/view.do?id=10041
  - 삼성전기 — 2026년 3분기 실적발표 자료(국문) · https://samsungsem.com/resources/file/kr/ir/earnings_release/3Q26_Earnings_Release_kor.pdf

### 4. `dpick-issue-20261222-01` — 갤럭시폰서 "헤이 챗GPT" 부른다…삼성 기본 앱 5종 연동으로 넓어지는 모바일 AI 동맹

- URL: https://dpick.net/articles/dpick-issue-20261222-01 · kind `issue` · 분야 **IT/모바일·AI**
- 본문: **823자 → 1895자**(공백 제외), 2407자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「갤럭시 AI 에이전트별 호출 방식과 연동 범위」 4행×3열 / 「안드로이드 앱펑션(AppFunctions) 핵심」 5행×2열
- 기준일: `2026-12-31 05:31 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-01-1.webp` 외 1장)
- 참고: 기존 라이브 `issue` 기사에는 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst` 필드가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 삼성전자(공식 뉴스룸) — Galaxy AI Expands Multi-Agent Ecosystem To Give Users More Choice and Flexibility(2026-02-22) · https://www.samsung.com/ae/news/local/galaxy-ai-expands-multi-agent-ecosystem-to-give-users-more-choice-and-flexibility/
  - Android Developers — Overview of AppFunctions(AI | Android Developers) · https://developer.android.com/ai/appfunctions
  - Android Developers Blog — Build intelligent Android apps: Integrate into Android's intelligence system using AppFunctions(2026-07-21) · https://android-developers.googleblog.com/2026/07/build-intelligent-android-apps-appfunctions.html
  - Android Developers Blog — The Intelligent OS: Making AI agents more helpful for Android apps(2026-02-25) · https://android-developers.googleblog.com/2026/02/the-intelligent-os-making-ai-agents.html
  - 얼리어답터뉴스(언론 보도 인용) — 갤럭시 '헤이 챗GPT' 호출어, 비서 판을 흔든다(2026-12-23) · https://www.eanews.kr/news/1091586
  - AIBIZ뉴스(언론 보도 인용) — 갤럭시 '헤이 챗GPT' 개발 정황, 검색 앱과 나란히 놓을 수 있나(2026-12-21) · https://abiz.kiam.kr/article/%EA%B0%A4%EB%9F%AD%EC%8B%9C-%ED%97%A4%EC%9D%B4-%EC%B1%97gpt-%EA%B0%9C%EB%B0%9C-%EC%A0%95%ED%99%A9-%EA%B2%80%EC%83%89-%EC%95%B1%EA%B3%BC-%EB%82%98%EB%9E%80%ED%9E%88-%EB%86%93%EC%9D%84-%EC%88%98-%EC%9E%88%EB%82%98

### 5. `dpick-issue-20261226-07` — "내년 대학 등록금 최대 2.84% 인상"…5년 만에 3% 아래로

- URL: https://dpick.net/articles/dpick-issue-20261226-07 · kind `original` · 분야 **교육·소비**
- 본문: **906자 → 1951자**(공백 제외), 2433자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「연도별 대학 등록금 법정 인상 한도」 6행×3열 / 「2026학년도 평균 등록금과 2.84% 적용 시 증가액」 5행×3열
- 기준일: `2026-12-31 05:31 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261226-07-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 교육부 — 2027학년도 대학(대학원) 등록금 인상률 산정방법 공고(보도자료, 2026-12-24) · https://www.moe.go.kr/boardCnts/viewRenew.do?boardID=294&boardSeq=108161&lev=0&m=020402
  - 대한민국 정책브리핑 — 2027학년도 대학 등록금 인상 한도 2.84%…직전 대비 0.35%p↓(2026-12-24) · https://www.korea.kr/news/policyNewsView.do?newsId=148978745
  - 교육부·한국대학교육협의회 — 2026년 4월 대학정보공시 분석 결과(등록금 현황) · https://www.academyinfo.go.kr/
  - 법제처 국가법령정보센터 — 고등교육법 제11조(등록금 및 등록금심의위원회) · https://www.law.go.kr/LSW/lsLinkProc.do?lsNm=%EA%B3%A0%EB%93%B1%EA%B5%90%EC%9C%A1%EB%B2%95&mode=4
  - 교육부(대한민국 정책브리핑 설명자료) — 교육부는 등록금 동결과 연계한 국가장학금 Ⅱ유형을 전면 재검토할 예정입니다(2025-12-16) · https://www.korea.kr/briefing/actuallyView.do?newsId=148956605
  - 한국장학재단 — 2027년 1학기 국가장학금 1차 신청 개시(보도자료, 2026-12-02) · https://www.kosaf.go.kr/ko/info.do?mode=view&pg=press01_02&seqNo=21553

## 참고 메모

- **제목 정정(편집 승인)**: `#1 dpick-issue-20261221-05`는 구 제목 「"12월 말 들고 있으면 배당?"…상장사 68%가 바꾼 배당기준일·분리과세 체크포인트」를 「"12월 말 들고 있으면 배당?"…코스피 결산배당 68%는 기준일이 내년이다」로 바꿨다. 구 제목의 "상장사 68%"가 본문 수치(금액 기준 68%, 기업 수 기준 51%)와 어긋나 정정하며, 편집 승인 사항으로 기록한다. 라이브 반영 시 제목 교체가 필요하다(라이브는 구 제목 유지).
- **출처 표기**: `#4 dpick-issue-20261222-01`의 출처 #1은 삼성전자 공식 뉴스룸 페이지로 교체했고, 앱 코드 분석을 보도한 언론 기사 2건(얼리어답터뉴스·AIBIZ뉴스)은 `organization`에 "언론 보도 인용"으로 표기했다. 앱 코드 분석 원문(안드로이드 어소리티)은 봇 차단(HTTP 403)으로 직접 검증하지 못했다.

## 검증

- **출처 URL**: 32개 고유 URL 전부 **HTTP 200** (2026-12-31 05:31 KST) — 1차 공공·공식 채널 30건 + 앱 코드 분석을 보도한 언론 기사 인용 2건(organization에 '언론 보도 인용' 표기)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,873~1,951자, 공백 포함 2,348~2,478자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 7~8개 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **출처 구성**: `.go.kr`/`.or.kr`/`.kr` 공공기관과 공식 기업·개발자 채널(삼성전자 공식 뉴스룸, 삼성전기 뉴스룸, Android Developers) 30건 + 앱 코드 분석을 보도한 언론 기사 인용 2건(얼리어답터뉴스·AIBIZ뉴스, `organization`에 '언론 보도 인용' 표기). 앱 코드 분석 원문(안드로이드 어소리티)은 봇 차단(HTTP 403)으로 직접 검증하지 못해, 이를 인용한 국내 보도와 삼성전자·구글 공식 자료로 대체했다.
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 보강안에서는 건드리지 않음).

