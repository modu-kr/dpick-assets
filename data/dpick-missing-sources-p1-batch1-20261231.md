# 디픽넷 출처(sources) 없는 P1 기사 1차 공식 출처 보강 팩 (2026-12-31)

- **납품 파일**: `data/dpick-missing-sources-p1-batch1-20261231.json` (schema `dpick-patch/missing-sources-p1-pack-v1`, kind `missing-sources-p1-batch1`), 이 문서(`data/dpick-missing-sources-p1-batch1-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** · SHA-256 `d96da2589f161f51…` (분류 감사 스냅샷과 바이트 동일)
- **검증 시각**: 2026-12-31 05:49 KST · 출처 URL **23/23 HTTP 200** · 페이지 키워드 **23/23 일치**
- **상태**: 스테이징 납품 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P1-즉시 보강 가능 36건 중 **대표 검증 완료 사례 issue 6건**. 짧은 기사 보강 1~6차 배치와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261223-06` | 생활·날씨 | 2026-12-23 | 1,149자 | **4** | 4/4 |
| 2 | `dpick-issue-20261223-04` | 부동산·경제 | 2026-12-23 | 1,113자 | **4** | 4/4 |
| 3 | `dpick-issue-20261222-09` | 문화·트렌드 | 2026-12-22 | 882자 | **3** | 3/3 |
| 4 | `dpick-issue-20261222-06` | 생활경제·세테크 | 2026-12-22 | 951자 | **4** | 4/4 |
| 5 | `dpick-issue-20261220-05` | 경제·생활물가 | 2026-12-20 | 1,161자 | **4** | 4/4 |
| 6 | `dpick-issue-20261221-04` | 경제·재테크 | 2026-12-21 | 745자 | **4** | 4/4 |

합계: 기사 6편 · 1차 출처 **23건**(고유 URL 23개) · 전 URL HTTP 200 · 키워드 일치 23/23.

## 선정 기준과 제외

- 기준: `data/dpick-missing-sources-triage-20261231.json` P1-즉시 보강 가능 36건(issue 12 · tip 17 · shop 6 · original 1) 중 `verifiedRepresentatives`로 대표 검증된 **issue 6건**. 6건 모두 라이브 `sources[]` 비어 있음 확인.
- 제외(애드센스 짧은 기사 보강 배치 선점): 1차 5편 · 2차 5편 · 3차 5편 · 4차 5편 · 5차 5편 · 6차 5편 — 아래 목록과 대조해 **중복 0건**.
  - batch1: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
  - batch2: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
  - batch3: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
  - batch4: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
  - batch5: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
  - batch6: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
- 선정 기사 6편은 모두 `issue`(경제·생활·날씨·문화)이며, 본문이 서울시 보도자료·기상청·국가데이터처·국세청·금융감독원·국가법령정보센터·한국부동산원(KOSIS)·한국환경공단 등 1차 공공 자료를 직접 인용한다.

## 기사별 출처 보강안

### 1. `dpick-issue-20261223-06` — 성탄절 체감 -10도 '반짝 한파'…주말 서울 -11도, 한강 눈썰매장은 31일로 연기

- URL: https://dpick.net/articles/dpick-issue-20261223-06 · kind `issue` · 분야 **생활·날씨** · 발행 `2026-12-23T05:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 05:49 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **서울특별시** — (자료제공) 예년보다 포근한 겨울…서울시, 한강 눈썰매장 개장 12월 31일로 연기 · https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472645 · 게시/기준 2026-12-21
     - 인용: 한강공원 눈썰매장 개장일을 12월 24일에서 31일로 연기한 서울시 발표, 30일까지 인공눈 제작·슬로프 정리·안전점검 후 31일 개장 계획 확인
  2. **기상청 날씨누리** — 날씨해설 제12-108호(2026.12.22. 16:20 단기 전망 — 12.22~12.26) · https://www.weather.go.kr/w/special-report/list.do?date=2026-12-22&kind=&prevStn=108&reportId=cmt%3A202612221620%3A108&stnId=108 · 게시/기준 2026-12-22
     - 인용: 23일 아침 최저 -4~3도·낮 최고 6~10도, 25일 오후부터 찬 공기 남하로 26일 아침 중부 -10도 안팎(강원 산지·내륙 -15도 안팎), 23일 밤~24일 새벽 강원영동 순간풍속 15m/s 강풍 전망 확인
  3. **서울시 미래한강본부 한강공원** — 2026-2027 뚝섬·여의도 한강공원 눈썰매장 개장 · https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=501&mid=538 · 게시/기준 2026-12-30
     - 인용: 운영 기간 2026-12-31~2027-02-14, 운영 시간 09:00~17:00(뚝섬 1월 1~3일 20시까지 야간 개장), 뚝섬 대형 80m·소형 30m·여의도 대형 90m 슬로프 확인
  4. **한국환경공단 에어코리아** — 오늘/내일/모레 대기정보 — 대기질(미세먼지) 예보 · https://www.airkorea.or.kr/web/dustForecast?pMENU_NO=113 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 권역별 미세먼지 농도 예보 등급 확인(기사 인용 12월 23일 서울·경기·세종·충북·대구 나쁨, 그 밖의 권역 좋음~보통 예보의 공식 발표 창구)

### 2. `dpick-issue-20261223-04` — 11월 서울 아파트 거래 26.7% 급감…동북권 1.59% 상승 vs 동남권 0.23%

- URL: https://dpick.net/articles/dpick-issue-20261223-04 · kind `issue` · 분야 **부동산·경제** · 발행 `2026-12-23T03:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 05:49 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **서울특별시** — (석간) 11월 서울 아파트 매매 및 전·월세 실거래 동반 감소...주거이동 위축 우려 · https://www.seoul.go.kr/news/news_report.do?nttNo=472699 · 게시/기준 2026-12-22
     - 인용: 11월 서울 아파트 매매 3,287건(-26.7%), 전세 7,516건(-16.2%)·월세 7,948건(-14.7%), 전세 거래 비중 48.6%, 10월 매매 실거래가격지수 전월 1.09%·전년동월 13.31%, 권역별(동북 1.59%~동남 0.23%)·규모별 등락, 갱신계약 비중 50.7% 확인
  2. **서울특별시** — 서울시 부동산 정보광장 · https://land.seoul.go.kr/ · 게시/기준 기준일 없음(상시 안내)
     - 인용: 서울 아파트 매매·전월세 실거래 신고 자료 열람 창구(기사 인용 실거래 거래량·가격 통계의 기초 자료)
  3. **한국부동산원·KOSIS 국가통계포털** — 아파트 매매 실거래가격지수 (2026.06=100, 월간) · https://kosis.kr/statHtml/statHtml.do?orgId=408&tblId=DT_KAB_11672_S1 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 한국부동산원 아파트 매매 실거래가격지수 통계표 — 10월 서울 및 5개 생활권역 지수·변동률 확인
  4. **KOSIS 국가통계포털** — 최근수록자료 — 한국부동산원 공동주택 실거래가격지수(2026.11 수록, 2026-12-24 갱신) · https://kosis.kr/serviceInfo/newContrainDataDetail.do?boardIdx=2009045&boardOrgId=408 · 게시/기준 2026-12-24
     - 인용: 한국부동산원 아파트·공동주택 매매 실거래가격지수 최신 수록 시점(2026.11, 2026-12-24 자료 갱신) 확인

### 3. `dpick-issue-20261222-09` — 12m 트리에 회전목마까지…모레 개막 '한강 크리스마스 마켓'과 체험형 연말 문화

- URL: https://dpick.net/articles/dpick-issue-20261222-09 · kind `issue` · 분야 **문화·트렌드** · 발행 `2026-12-22T08:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 05:49 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **서울특별시** — 더 풍성해진 '한강 크리스마스 마켓' 이브날 개막… 12m 대형 트리·회전목마 선보여 · https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472610 · 게시/기준 2026-12-21
     - 인용: 12월 24~27일 뚝섬한강공원 일대 '2026 로맨틱 한강 크리스마스 마켓' 개최, 오두막 8동·12m 대형 트리·회전목마, 마켓 부스 50개·푸드트럭 20대 운영 확인
  2. **서울시 미래한강본부 한강공원** — 2026 로맨틱한강 크리스마스 마켓 - 2026 겨울 한강페스티벌 · https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=495&mid=538 · 게시/기준 2026-11-30
     - 인용: 행사 기간 2026-12-24~27, 운영 시간 13:00~21:00, 장소 한강플플(자벌레)·청담대교 하부, 7호선 자양역 연결 확인
  3. **서울시 미래한강본부 한강공원** — 한강플플 크리스마스 캔디케인 - 2026 겨울 한강페스티벌 · https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=494&mid=538 · 게시/기준 2026-11-27
     - 인용: 같은 기간 한강플플에서 함께 열리는 '한강플플 크리스마스 캔디케인'(2026-12-18~27) 행사 확인

### 4. `dpick-issue-20261222-06` — "대중교통 40% 공제 올해가 마지막"…내년 세제개편 전 연내 결제 체크리스트

- URL: https://dpick.net/articles/dpick-issue-20261222-06 · kind `issue` · 분야 **생활경제·세테크** · 발행 `2026-12-22T05:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 05:49 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **대한민국 정책브리핑(재정경제부)** — 2026년 세제개편안 발표 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156773219 · 게시/기준 2026-08-03
     - 인용: 2026년 세제개편안 보도자료 — 첨부 상세본에 2027년 사용분부터 대중교통 40% 우대공제 폐지·추가공제 한도 축소·문화체육 공제 총급여 요건 폐지 내용 수록
  2. **국세청** — 연말정산 종합 안내 — 신용카드 등 사용금액 소득공제 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7794&mi=2304 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 현행 대중교통이용분 40% 공제율, 신용카드 15%·현금영수증·체크카드 30%, 추가공제 연 300만 원(총급여 7천만 원 초과 200만 원) 한도, 수영장·체력단련장 시설이용료 30%(2025.7.1. 이후)·PT 등 구분 불가 시 50% 인정 확인
  3. **국세청** — 연말정산 종합 안내(2026년 귀속) · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=2304 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 2026년 귀속 연말정산 개정세법 요약·신고안내(2026년 연말정산 신고안내 2026.12.23. 게시) 확인
  4. **국가법령정보센터** — 조세특례제한법 제126조의2(신용카드 등 사용금액에 대한 소득공제) · https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030490025 · 게시/기준 2026-09-18
     - 인용: 현행 조문의 대중교통이용분 40%(제2항제2호)와 추가공제 한도(제11항) 확인 — 기사 인용 2026년 사용분 기준

### 5. `dpick-issue-20261220-05` — 챗GPT 구독료·마라탕도 물가지수에…31일 발표 앞둔 '연말 장바구니' 변수

- URL: https://dpick.net/articles/dpick-issue-20261220-05 · kind `issue` · 분야 **경제·생활물가** · 발행 `2026-12-20T13:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 05:49 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **국가데이터처** — 2025년 기준 소비자물가지수 개편결과 · https://mods.go.kr/board.es?act=view&bid=213&list_no=448388&mid=a10301040200 · 게시/기준 2026-12-18
     - 인용: 기준연도 2020년→2025년 개편, 대표품목 458개→455개·조사규격 1,049개→1,072개, 소프트웨어 구독료·클라우드 저장공간·마라탕·밀키트 등 10개 추가·13개 제외, 전월세 가중치 확대(월세 44.9→49.3, 전세 54.2→55.9), 12월 31일 공표 예정 확인(첨부 보도자료)
  2. **대한민국 정책브리핑(국가데이터처)** — 2025년 기준 소비자물가지수 개편결과 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794439 · 게시/기준 2026-12-18
     - 인용: 2025년 기준 개편 신지수 2026년 1~11월 누계 2.7% 상승, 「2026년 12월 및 연간 소비자물가동향」 12월 31일 공표 예정 확인
  3. **국가데이터처** — 2026년 11월 소비자물가동향 · https://mods.go.kr/board.es?act=view&bid=213&list_no=448189&mid=a10301040200 · 게시/기준 2026-12-02
     - 인용: 11월 소비자물가 전년동월비 2.7% 상승, 신선채소 13.5% 하락 등 11월 물가 지표 확인
  4. **국가데이터처** — 공표일정 | 보도자료 | 동향 : 소비자물가지수 · https://www.mods.go.kr/cpiOaSchdlView.es?mid=b70203020000 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 소비자물가지수 월간 공표일정(12월 및 연간 소비자물가 동향 12월 31일 공표) 확인

### 6. `dpick-issue-20261221-04` — 12월 30일 폐장·31일 마감! 연말정산 최대 148만 5,000원 챙기는 ISA·연금 막차 공식

- URL: https://dpick.net/articles/dpick-issue-20261221-04 · kind `issue` · 분야 **경제·재테크** · 발행 `2026-12-21T03:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 05:49 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **국세청** — 연말정산 종합 안내 — 연금계좌 세액공제 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 연금저축·퇴직연금(IRP) 합산 연 900만 원 세액공제 대상 납입한도, 공제율 15%(총급여 5,500만 원 이하)·12%, ISA 만기 잔액 연금계좌 전환 시 10%·300만 원 한도 추가 공제 확인
  2. **금융감독원 통합연금포털** — 세액공제 | 연금저축 세제 | 연금세제 안내 · https://www.fss.or.kr/fss/main/contents.do?menuNo=201007 · 게시/기준 기준일 없음(상시 안내)
     - 인용: 연금저축 세액공제 제도 안내 — 지방소득세 포함 16.5%·13.2% 공제율 및 납입한도 확인
  3. **국가법령정보센터** — 소득세법 제59조의3(연금계좌세액공제) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=005903&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 2026-01-01
     - 인용: 연금저축계좌 연 600만 원·연금저축과 퇴직연금계좌 합산 연 900만 원 한도 및 12%·15% 세액공제율 조문 확인
  4. **국가법령정보센터** — 조세특례제한법 제91조의18(개인종합자산관리계좌에 대한 과세특례) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 2026-09-18
     - 인용: ISA 계약기간 3년 이상·총납입한도 1억 원·비과세 한도 200만 원(서민형 400만 원)·3년 전 중도해지 추징 등 ISA 제도 요건 확인

## URL 실측 검증

| # | HTTP | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|
| 1 | 200 | 일치 | 100,586B | (자료제공) 예년보다 포근한 겨울…서울시, 한강 눈썰매장 개장 12월 31일로 연기 | https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472645 |
| 2 | 200 | 일치 | 86,925B | 특보 통보문 - 기상청 날씨누리 | https://www.weather.go.kr/w/special-report/list.do?date=2026-12-22&kind=&prevStn=108&reportId=cmt%3A202612221620%3A108&stnId=108 |
| 3 | 200 | 일치 | 1,893,671B | 2026-2027 뚝섬·여의도 한강공원 눈썰매장 개장 < 행사·공연 정보 < 축제·관광 < 미래한강본부, 한 | https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=501&mid=538 |
| 4 | 200 | 일치 | 130,814B | 에어코리아 : 오늘/내일/모레 대기정보 | https://www.airkorea.or.kr/web/dustForecast?pMENU_NO=113 |
| 5 | 200 | 일치 | 100,600B | (석간) 11월 서울 아파트 매매 및 전·월세 실거래 동반 감소...주거이동 위축 우려 | https://www.seoul.go.kr/news/news_report.do?nttNo=472699 |
| 6 | 200 | 일치 | 113,508B | 서울시 부동산 정보광장 메인 | https://land.seoul.go.kr/ |
| 7 | 200 | 일치 | 21,773B | KOSIS | https://kosis.kr/statHtml/statHtml.do?orgId=408&tblId=DT_KAB_11672_S1 |
| 8 | 200 | 일치 | 93,978B | KOSIS 국가통계포털 | https://kosis.kr/serviceInfo/newContrainDataDetail.do?boardIdx=2009045&boardOrgId=408 |
| 9 | 200 | 일치 | 104,216B | 더 풍성해진 '한강 크리스마스 마켓' 이브날 개막… 12m 대형 트리·회전목마 선보여 | https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472610 |
| 10 | 200 | 일치 | 1,888,404B | 2026 로맨틱한강 크리스마스 마켓 - 2026 겨울 한강페스티벌 < 행사·공연 정보 < 축제·관광 < 미래 | https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=495&mid=538 |
| 11 | 200 | 일치 | 1,897,323B | 한강플플 크리스마스 캔디케인 - 2026 겨울 한강페스티벌 < 행사·공연 정보 < 축제·관광 < 미래한강본부 | https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=494&mid=538 |
| 12 | 200 | 일치 | 153,646B | 2026년 세제개편안 발표 - 보도자료 / 브리핑룸 / 대한민국 정책브리핑 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156773219 |
| 13 | 200 | 일치 | 200,305B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7794&mi=2304 |
| 14 | 200 | 일치 | 200,794B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=2304 |
| 15 | 200 | 일치 | 25,622B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030490025 |
| 16 | 200 | 일치 | 104,791B | 2025년 기준 소비자물가지수 개편결과 / 소비자물가조사 / 물가 · 가계 / 보도자료 / 새소식 : 국가데 | https://mods.go.kr/board.es?act=view&bid=213&list_no=448388&mid=a10301040200 |
| 17 | 200 | 일치 | 154,237B | 2025년 기준 소비자물가지수 개편결과 - 보도자료 / 브리핑룸 / 대한민국 정책브리핑 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156794439 |
| 18 | 200 | 일치 | 104,193B | 2026년 11월 소비자물가동향 / 소비자물가조사 / 물가 · 가계 / 보도자료 / 새소식 : 국가데이터처 | https://mods.go.kr/board.es?act=view&bid=213&list_no=448189&mid=a10301040200 |
| 19 | 200 | 일치 | 35,608B | 공표일정 / 보도자료 / 동향 : 소비자물가지수 | https://www.mods.go.kr/cpiOaSchdlView.es?mid=b70203020000 |
| 20 | 200 | 일치 | 202,109B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304 |
| 21 | 200 | 일치 | 655,383B | 세액공제 / 연금저축 세제 / 연금세제 안내 / 통합연금포털 / 금융소비자보호 / | https://www.fss.or.kr/fss/main/contents.do?menuNo=201007 |
| 22 | 200 | 일치 | 7,169B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=005903&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 |
| 23 | 200 | 일치 | 13,761B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |

검증 시각 2026-12-31 05:49 KST · 23/23 HTTP 200 · 23/23 키워드 일치 · SHA-256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭(한글 7종·영문 3종) 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `hangang.seoul.go.kr`, `kosis.kr`, `land.seoul.go.kr`, `mods.go.kr`, `www.airkorea.or.kr`, `www.fss.or.kr`, `www.korea.kr`, `www.law.go.kr`, `www.mods.go.kr`, `www.nts.go.kr`, `www.seoul.go.kr`, `www.weather.go.kr` — 전부 공공기관 도메인(.go.kr/.or.kr/.kr).
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 기존 기사에는 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

