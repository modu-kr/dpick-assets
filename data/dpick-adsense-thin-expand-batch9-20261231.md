# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 9차 (2026-12-31)

- **보강안 파일**: `data/dpick-adsense-thin-expand-batch9-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch9`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 06:15 KST)
- **검증 시각**: 2026-12-31 06:15 KST · 출처 URL **17/17 HTTP 200**
- **상태**: 스테이징 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: 선행 4편·1~8차·진행 중 10차와 겹치지 않는 5편(중복 0건).

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261222-06` | issue | 생활경제·세테크 | 951 | **1869** / 2406 | 2 | 4 | 3 | 4 |
| 2 | `dpick-issue-20261221-04` | issue | 경제·재테크 | 745 | **1827** / 2383 | 2 | 4 | 3 | 6 |
| 3 | `dpick-recipe-20261230-16-yeongeunjorim` | recipe | 레시피 | 997 | **1832** / 2444 | 2 | 4 | 3 | 4 |
| 4 | `dpick-original-20261220-year-end-checklist` | tip | 경제·재테크 | 953 | **1820** / 2358 | 2 | 4 | 3 | 6 |
| 5 | `dpick-coupang-20261220-05-bullsone-coolant-3l` | shop | 쇼핑·추천템 | 925 | **1823** / 2396 | 2 | 4 | 3 | 2 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(3차)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(4차)**: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
- **제외(5차)**: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
- **제외(6차)**: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
- **제외(7차)**: `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
- **제외(8차 진행)**: `dpick-travel-20261220-01-tokyo-disney-winter`, `dpick-travel-20261220-02-osaka-amazing-pass`, `dpick-travel-20261220-03-bangkok-chaophraya-cruise`, `dpick-issue-20261229-02`, `dpick-coupang-20261220-04-morui-tl30t-powerbank`
- **제외(10차 진행)**: `dpick-ali-20261220-04-doco-high-speed-hairdryer`, `dpick-coupang-20261220-02-homeplanet-humidifier-4l`, `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`, `dpick-issue-20261222-04`, `dpick-issue-20261224-10`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **제외(종료 행사·시의성)**: `dpick-issue-20261222-10`, `dpick-issue-20261222-09`, `dpick-issue-20261228-fun3-03`, `dpick-original-20261220-morning-brief` — 호두까기인형 공연 3곳은 12월 30일, 한강 크리스마스 마켓은 12월 말 이전 종료
- **선정**: 1차 공공/공식 출처 HTTP 200 검증이 가능한 **issue 2편**(대중교통 40% 공제 폐지·ISA·연금 막차), **recipe 1편**(연근조림), **tip 1편**(연말 체크리스트), **shop 1편**(불스원 부동액)
- **차순위 보류(`deferredThinNext`)**: `dpick-issue-20261220-07`(966자), `dpick-issue-20261228-08`(981자)

## 기사별 보강 내용

### 1. `dpick-issue-20261222-06` — "대중교통 40% 공제 올해가 마지막"…내년 세제개편 전 연내 결제 체크리스트

- URL: https://dpick.net/articles/dpick-issue-20261222-06 · kind `issue` · 분야 **생활경제·세테크**
- 본문: **951자 → 1869자**(공백 제외), 2406자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026년 사용분과 2027년 사용분, 카드 소득공제 비교」 7행×3열 / 「결제 수단별 공제액 예시(총급여 5,000만 원, 교통비 연 100만 원)」 2행×4열
- 기준일: `2026-12-31 06:15 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261222-06-1.webp` 외)
- 참고: 기존 라이브 기사에 없던 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle` 필드를 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 재정경제부(대한민국 정책브리핑) — 「2026년 세제개편안 발표」 보도자료 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156773219
  - 대한민국 정책브리핑 — 「청년·서민 세 부담 낮추고 지방 지원 늘린다…세제개편안 살펴보니」 · https://www.korea.kr/news/policyNewsView.do?newsId=148969870
  - 국가법령정보센터 — 조세특례제한법 제126조의2(신용카드 등 사용금액에 대한 소득공제) — 2027년 1월 1일 시행본 · https://www.law.go.kr/lsLinkProc.do?efYd=20270101&joNo=012602&lsClsCd=L&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
  - 국세청 — 「연말정산 종합 안내」 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304

### 2. `dpick-issue-20261221-04` — 12월 30일 폐장·31일 마감! 연말정산 최대 148만 5,000원 챙기는 ISA·연금 막차 공식

- URL: https://dpick.net/articles/dpick-issue-20261221-04 · kind `issue` · 분야 **경제·재테크**
- 본문: **745자 → 1827자**(공백 제외), 2383자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「연금계좌 세액공제 한도와 공제율」 4행×4열 / 「12월 31일 전에 챙길 것과 주의할 것」 5행×3열
- 기준일: `2026-12-31 06:15 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261221-04-1.webp` 외)
- 참고: 기존 라이브 기사에 없던 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle` 필드를 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 국세청 — 「연말정산 종합 안내 — 연금계좌 세액공제」 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304
  - 국세청 세법상담센터 — 「자주묻는 Q&A 34. 연금계좌세액공제」 · https://call.nts.go.kr/call/qna/selectQnaInfo.do?ctgId=CTG11905&mi=1318
  - 국가법령정보센터 — 소득세법 제59조의3(연금계좌세액공제) · https://law.go.kr/LSW/lsLinkProc.do?efYd=20260101&joNo=005903&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11
  - 금융감독원 통합연금포털 — 「퇴직연금 세제 — 세액공제」 · https://fss.or.kr/fss/main/contents.do?menuNo=201011
  - 금융위원회 — 「개인종합자산관리계좌(ISA) 세제개편 및 기대효과」 · https://www.fsc.go.kr/comm/getFile?fileNo=2&fileTy=ATTACH&srvcId=BBSTY1&upperNo=76304
  - 우리은행 — 「ISA 만기자금을 개인형IRP로 연금전환 신청하고자 합니다」 자주하는 질문 · https://spot.wooribank.com/pot/Dream?DetailCategoryid=NODE0000000703&cc=c006332%3Ac009215&questionid=KNOW0000001543&withyou=CQCCS0002

### 3. `dpick-recipe-20261230-16-yeongeunjorim` — 연근조림 황금레시피 — 연근 300g·간장 2.5T·물엿 1.5T로 20분, 아삭하고 안 검게 조리는 법

- URL: https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim · kind `recipe` · 분야 **레시피**
- 본문: **997자 → 1832자**(공백 제외), 2444자(공백 포함) · 문단 블록 8개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「연근조림 조림장 비율 한눈에 보기(2~3인분·연근 300g 기준)」 7행×4열 / 「연근조림 실패 원인과 해결법」 5행×3열
- 기준일: `2026-12-31 06:15 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-recipe-16-1.webp` 외)
- 참고: 레시피 기사는 기존 `recipeMeta`·`ingredients`·`sauceTable`·`steps`·`images`를 그대로 두고, 본문 8개 소제목과 `compareTables`·`sources`·`cautions`·`faq`를 보강했다.
- 출처(전부 curl HTTP 200):
  - 농촌진흥청 농사로 — 연근조림 — 전통 음식 정보(재료·조리법) · https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=92366&menuId=PS03933
  - 농촌진흥청 농사로 — 연근조림 — 지역별 조리법(전남) · https://www.nongsaro.go.kr/portal/ps/psr/psrc/areaCkRyDtl.ps?cntntsNo=90851&menuId=PS03934
  - 농촌진흥청 농사로 — 이달의 식재료 — 연근(영양·구입·보관·손질) · https://www.nongsaro.go.kr/portal/ps/psr/psrb/monthFdmtDtl.ps?cntntsNo=207254
  - 식품안전나라(식품의약품안전처) — 나트륨 정보 · https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912

### 4. `dpick-original-20261220-year-end-checklist` — 연말~내년 초 놓치기 쉬운 생활비·세금 체크리스트 4가지

- URL: https://dpick.net/articles/dpick-original-20261220-year-end-checklist · kind `tip` · 분야 **경제·재테크**
- 본문: **953자 → 1820자**(공백 제외), 2358자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「오늘 12월 31일 마감 항목 정리」 4행×4열 / 「2027년 1월에 이어서 챙길 일정」 4행×4열
- 기준일: `2026-12-31 06:15 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-original-20261220-year-end-checklist.webp` 외)
- 참고: 기존 라이브 기사에 없던 `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle` 필드를 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 국세청 — 「연말정산 종합 안내 — 연금계좌 세액공제」 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304
  - 국세청 세법상담센터 — 「자주묻는 Q&A 34. 연금계좌세액공제」 · https://call.nts.go.kr/call/qna/selectQnaInfo.do?ctgId=CTG11905&mi=1318
  - 국가법령정보센터 — 소득세법 제59조의3(연금계좌세액공제) · https://law.go.kr/LSW/lsLinkProc.do?efYd=20260101&joNo=005903&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11
  - 국가법령정보센터 — 조세특례제한법 제126조의2(신용카드 등 사용금액에 대한 소득공제) · https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032251107
  - 금융위원회 — 「개인종합자산관리계좌(ISA) 세제개편 및 기대효과」 · https://www.fsc.go.kr/comm/getFile?fileNo=2&fileTy=ATTACH&srvcId=BBSTY1&upperNo=76304
  - 영동군 — 「2027년 자동차세 연납 신청·납부 안내」 · https://www.yd21.go.kr/kr/html/sub02/020101.html?mode=V&no=9b1e2ba795bb18ac18e60db36e647e9e

### 5. `dpick-coupang-20261220-05-bullsone-coolant-3l` — 영하 출근길 시동 전 10초 — 불스원 사계절 물없이 바로쓰는 부동액 3L, 1만 3천 원대

- URL: https://dpick.net/articles/dpick-coupang-20261220-05-bullsone-coolant-3l · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **925자 → 1823자**(공백 제외), 2396자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 5
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「불스원 사계절 물없이 바로쓰는 부동액 3L 제품 정보」 7행×2열 / 「일반 3L와 핑크 3L 비교」 5행×3열
- 기준일: `2026-12-31 06:15 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-coupang-20261220-05a.webp` 외)
- 참고: 쇼핑 기사는 기존 `actionLink`·`disclosure`(쿠팡 파트너스 고지)를 유지하고, `sources`·`compareTables`·`cautions`·`faq`·`checkedAtKst`·`subtitle`을 보강했다.
- 출처(전부 curl HTTP 200):
  - 불스원몰 — 「사계절 물없이 바로쓰는 부동액 3L」 · https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=11052
  - 불스원몰 — 「사계절 물 없이 바로쓰는 부동액 핑크 3L」 · https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=13134

## 참고 메모

- **라이브 기사와의 중복 인상 정리**: `#1 dpick-issue-20261222-06`(「"대중교통 40% 공제 올해가 마지막"…내년 세제개편 전 연내 결제 체크리스트」)은 라이브 `dpick-issue-20261229-05`(「"버스·지하철 40% 공제, 올해가 마지막"…2027년 1월 1일 사용분부터 15%·30%로」)와 같은 소재다. 라이브 12-29 기사가 법률 공포(12-22) 보도 중심인 것과 달리, 이 보강안 #1은 "연내 결제 체크리스트" 각도로 카드별 공제율 변화·추가공제 한도 100만 원 축소·문화비 요건 폐지·연말정산 전 확인 3줄을 정리해 차별화했다.

## 검증

- **1차 출처 URL**: 17개 고유 URL 전부 **HTTP 200** (2026-12-31 06:15 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,820~1,869자, 공백 포함 2,358~2,444자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **출처 도메인**: `.go.kr`/`.or.kr`/`.kr` 공공기관과 공식 기관·기업 채널(서울관광재단 Visit Seoul, 불스원몰, 우리은행).
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`는 기존 스키마 필드 그대로다. `cautions`가 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 보강안에서는 건드리지 않음).

