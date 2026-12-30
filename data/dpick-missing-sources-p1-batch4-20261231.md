# 디픽넷 출처(sources) 없는 P1 기사 4차(완결편) 공식 출처 보강 팩 (2026-12-31)

- **납품 파일**: `data/dpick-missing-sources-p1-batch4-20261231.json` (schema `dpick-patch/missing-sources-p1-pack-v1`, kind `missing-sources-p1-batch4`), 이 문서(`data/dpick-missing-sources-p1-batch4-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** · SHA-256 `d96da2589f161f51…` (분류 감사 스냅샷과 바이트 동일)
- **검증 시각**: 2026-12-31 07:00 KST · 출처 URL **29/29 HTTP 200** · 페이지 키워드 **29/29 일치**
- **상태**: 스테이징 납품 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P1-즉시 보강 가능 36건 중 1·2·3차 팩(24건)을 뺀 **잔여 12건 전수 대조** → 짧은 기사 보강 6·7·9차와 겹치는 5건은 `excluded`, 겹침이 없는 **7건(issue 4 · tip 2 · original 1)**에 공식 출처 **34건**을 부착. 이전 팩·짧은 기사 보강 1~10차와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261220-03` | 소비·유통 | issue | 2026-12-20 | 1,404자 | **4** | 4/4 |
| 2 | `dpick-issue-20261220-09` | 경제·재테크 | issue | 2026-12-20 | 1,131자 | **4** | 4/4 |
| 3 | `dpick-issue-20261223-02` | 글로벌 테크·반도체 | issue | 2026-12-23 | 1,124자 | **3** | 3/3 |
| 4 | `dpick-issue-20261223-05` | 금융·소비자 | issue | 2026-12-23 | 1,009자 | **5** | 5/5 |
| 5 | `dpick-original-20261220-winter-car-care` | 생활꿀팁 | tip | 2026-12-20 | 2,206자 | **3** | 3/3 |
| 6 | `dpick-finance-tips-20261220-03-deposit-100m-split` | 경제·재테크 | tip | 2026-12-20 | 2,335자 | **7** | 7/7 |
| 7 | `dpick-original-20261221-lunch-tip` | 생활·금융 | original | 2026-12-21 | 4,631자 | **8** | 8/8 |

합계: 기사 7편(issue 4 · tip 2 · original 1, 전부 ko) · 1차 출처 **34건**(고유 URL 29개) · 전 URL HTTP 200 · 키워드 일치 29/29.

## 선정 기준과 제외

- 기준: `data/dpick-missing-sources-triage-20261231.json` P1-즉시 보강 가능 36건(issue 12 · tip 17 · shop 6 · original 1)에서 1·2·3차 팩 24건을 뺀 잔여 12건을 전수 대조했다. 7편 모두 라이브 `sources[]`가 비어 있음을 확인했다.
- 제외(1차 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(2차 팩 `43ee0a1f` 선점 8건): `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger`, `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle`, `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater`, `dpick-finance-tips-20261220-01-yearend-card-rent-medical`, `dpick-finance-tips-20261220-02-isa-2026-2027`, `dpick-finance-tips-20261220-04-severance-irp`, `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed`
- 제외(3차 팩 `7cd2d560` 선점 10건): `korea-net-salary-severance-calculator-2026`, `korea-net-salary-severance-calculator-2026-en`, `korea-net-salary-severance-calculator-2026-th`, `korea-online-shopping-foreigner-checklist`, `korea-online-shopping-foreigner-checklist-en`, `korea-online-shopping-foreigner-checklist-th`, `korea-severance-pay-minimum-wage-calculator-en`, `korea-severance-pay-minimum-wage-calculator-th`, `korea-housing-acquisition-tax-calculator-en`, `korea-housing-acquisition-tax-calculator-th`
- 짧은 기사 보강 배치(애드센스 thin-expand) 1~10차 기사 id 50건과 대조해 선정 7건은 **중복 0건**. 아래 5건은 이미 해당 배치가 본문을 보강했으므로 `excluded`로 분리했다.
  - `dpick-issue-20261222-05` — 애드센스 짧은 기사 보강 6차 배치(commit 0ec3897249, data/dpick-adsense-thin-expand-batch6-20261231.json)에서 이미 본문 보강 완료 — 4차 팩은 짧은 기사 보강 1~10차와 겹침 0건 원칙에 따라 제외
  - `dpick-issue-20261222-08` — 애드센스 짧은 기사 보강 6차 배치(commit 0ec3897249, data/dpick-adsense-thin-expand-batch6-20261231.json)에서 이미 본문 보강 완료 — 4차 팩은 짧은 기사 보강 1~10차와 겹침 0건 원칙에 따라 제외
  - `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` — 애드센스 짧은 기사 보강 7차 배치(commit 27ba5dcb44, data/dpick-adsense-thin-expand-batch7-20261231.json)에서 이미 본문 보강 완료 — 4차 팩은 짧은 기사 보강 1~10차와 겹침 0건 원칙에 따라 제외
  - `dpick-coupang-20261220-06-philips-na220-airfryer` — 애드센스 짧은 기사 보강 7차 배치(commit 27ba5dcb44, data/dpick-adsense-thin-expand-batch7-20261231.json)에서 이미 본문 보강 완료 — 4차 팩은 짧은 기사 보강 1~10차와 겹침 0건 원칙에 따라 제외
  - `dpick-original-20261220-year-end-checklist` — 애드센스 짧은 기사 보강 9차 배치(commit b19e1e8227, data/dpick-adsense-thin-expand-batch9-20261231.json)에서 이미 본문 보강 완료 — 4차 팩은 짧은 기사 보강 1~10차와 겹침 0건 원칙에 따라 제외
  - thin-expand 1차(commit `63f72b6737`): `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
  - thin-expand 2차(commit `b7709eef94`): `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
  - thin-expand 3차(commit `96992a0efc`): `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
  - thin-expand 4차(commit `4696435e4d`): `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
  - thin-expand 5차(commit `4277900dc3`): `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
  - thin-expand 6차(commit `0ec3897249`): `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
  - thin-expand 7차(commit `27ba5dcb44`): `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
  - thin-expand 8차(commit `ee3979c35c`): `dpick-travel-20261220-01-tokyo-disney-winter`, `dpick-travel-20261220-02-osaka-amazing-pass`, `dpick-travel-20261220-03-bangkok-chaophraya-cruise`, `dpick-issue-20261229-02`, `dpick-coupang-20261220-04-morui-tl30t-powerbank`
  - thin-expand 9차(commit `b19e1e8227`): `dpick-issue-20261222-06`, `dpick-issue-20261221-04`, `dpick-recipe-20261230-16-yeongeunjorim`, `dpick-original-20261220-year-end-checklist`, `dpick-coupang-20261220-05-bullsone-coolant-3l`
  - thin-expand 10차(commit `72f9d7ef9b`): `dpick-ali-20261220-04-doco-high-speed-hairdryer`, `dpick-coupang-20261220-02-homeplanet-humidifier-4l`, `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`, `dpick-issue-20261222-04`, `dpick-issue-20261224-10`

### curl HTTP 200 검증에 실패해 출처로 넣지 못한 후보 도메인

- `dpick-issue-20261220-09` · 한국거래소(KRX) 정보데이터시스템 / www.krx.co.kr — curl HTTP 403(www.krx.co.kr) — 봇 차단으로 HTTP 200 검증 불가. 대신 금융위원회 금융시장동향(26.12.18) PDF로 12월 18일 KOSPI 5,150.5·외국인 순매도를 확인했다.
- `dpick-issue-20261223-05` · 여신금융협회 공시정보포털(gongsi.crefia.or.kr) — curl 연결 시간 초과(000) — 도메인 접속 불가로 HTTP 200 검증 실패. 카드론 금리 원 공시(8개사 평균 13.91%)는 넣지 못했고, 카드사 공식 공시(KB국민카드)와 금융위원회 중금리대출·가계대출 총량 1차 자료로 대체했다.
- `dpick-original-20261220-winter-car-care` · 한국교통안전공단(www.kotsa.or.kr / main.kotsa.or.kr) — curl 연결 시간 초과(000) — main.kotsa.or.kr 로 리다이렉트 후 접속 불가로 HTTP 200 검증 실패. 기상청 3개월전망·과거관측과 한국앤컴퍼니 공식 뉴스로 대체했다.

## 기사별 출처 보강안

### 1. `dpick-issue-20261220-03` — 두꺼운 패딩 대신 경량 외투, 외식 대신 홈파티…포근한 12월·고물가가 바꾼 연말 소비

- URL: https://dpick.net/articles/dpick-issue-20261220-03 · kind `issue` · 분야 **소비·유통** · 발행 `2026-12-20T11:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **기상청** — 3개월전망(2026년 12월~2027년 2월) — 올겨울 평년보다 기온 높고, 강수량 많겠으나 기온 변동 클 가능성 (보도자료) · https://www.kma.go.kr/kma/servlet/NeoboardProcess?bid=press&fno=3&k=ATC202611230929443_5b53f155-cafa-4595-9246-0936f0dcf94a.pdf&mode=download&num=1194776&ses=USERSESSION · 게시/기준 2026-11-23
     - 인용: 강한 엘니뇨 영향으로 12월·2월 평균기온이 평년보다 높을 확률 50%, 북극해 해빙 감소 등으로 찬 대륙고기압이 일시 확장하며 기온 변동성이 클 것으로 전망 — 본문 "포근한 12월" 배경 확인
  2. **기상청 날씨누리** — 과거관측 — 일별자료(서울, 2026년 12월) · https://www.weather.go.kr/w/weather/land/past-obs/obs-by-day.do?mm=12&obs=1&stn=108&yy=2026 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 2026년 12월 2일 서울 최고기온 15.7℃(평균 10.3℃) 관측값 확인 — 본문 "기상청에 따르면 지난 2일 서울 낮 최고기온은 15.7도"
  3. **국가데이터처** — 2026년 11월 소비자물가동향 (보도자료) · https://www.mods.go.kr/board.es?act=view&bid=213&list_no=448189&mid=a10301040100 · 게시/기준 2026-12-02
     - 인용: 2026년 11월 소비자물가지수 전년동월비 2.7% 상승, 음식·숙박 3.0% 상승 — 본문 "외식 물가 11월 3.0%"·고물가 배경 확인
  4. **국가데이터처** — 품목성질별 동향 — 2026년 11월(소비자물가지수) · https://www.mods.go.kr/cpitemper.es?mid=b70201030000 · 게시/기준 2026-12-02
     - 인용: 외식 부문 소비자물가지수 전년동월비 3.0%(전월비 0.2%) — 본문 "외식 물가 상승률 11월 3.0%" 수치 확인

### 2. `dpick-issue-20261220-09` — 코스피 5,000선 공방…'산타랠리' 시험대 오른 연말 증시

- URL: https://dpick.net/articles/dpick-issue-20261220-09 · kind `issue` · 분야 **경제·재테크** · 발행 `2026-12-20T17:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **금융위원회** — 금융시장동향(26.12.18) · https://www.fsc.go.kr/comm/getFile?srvcId=BBSTY1&upperNo=88425&fileTy=ATTACH&fileNo=1 · 게시/기준 2026-12-21
     - 인용: 12월 18일 KOSPI 5,150.5(전일 대비 -0.06%), 외국인 코스피 순매도 -6,180억원 기록 — 본문 "코스피 5150.48 마감·외국인 순매도" 확인
  2. **관세청** — 2026년 12월 1일~12월 10일 수출입 현황 [잠정치] (보도자료) · https://www.korea.kr/common/download.do?fileId=198608332&tblKey=GMN · 게시/기준 2026-12-11
     - 인용: 12월 1~10일 수출 전년동기 대비 83.4% 증가(377억 달러), 반도체 수출 243.8% 증가(181억 달러) — 본문 "1~10일 수출 83.4%, 반도체 243.8%" 확인
  3. **한국은행** — 통화정책방향(2026.11.26) · https://www.bok.or.kr/portal/bbs/P0000559/view.do?menuNo=200690&nttId=11067084 · 게시/기준 2026-11-26
     - 인용: 기준금리 3.00%→3.25% 0.25%p 인상, 글로벌 AI 투자 우려로 주가가 큰 폭 조정 — 본문 "AI 투자 불확실성·금리" 변수 배경 확인
  4. **재정경제부** — 확대거시경제금융회의 — 美 정책금리 인상의 국내외 시장 영향 점검 (보도자료) · https://www.korea.kr/briefing/pressReleaseView.do?newsId=148977694 · 게시/기준 2026-12-10
     - 인용: 최근 국내 증시가 AI 산업 불확실성·반도체 업황 전망 변화로 높은 변동성을 보이며 증안펀드 가동 준비 — 본문 "변동성·AI 투자 불확실성" 배경 확인

### 3. `dpick-issue-20261223-02` — 美 의회 'AI칩 수출통제법' 만장일치 통과…1월 10일 무역휴전 만료 앞두고 中 반발

- URL: https://dpick.net/articles/dpick-issue-20261223-02 · kind `issue` · 분야 **글로벌 테크·반도체** · 발행 `2026-12-23T01:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **미국 하원 기록관(Office of the Clerk, U.S. House of Representatives)** — Roll Call 382 — Bill Number S. 6088, Export Controls Modernization Act (Dec 21, 2026) · https://clerk.house.gov/Votes/2026382?BillNum=S.6088&RollCallNum=382 · 게시/기준 2026-12-21
     - 인용: 119대 의회 2회기 S.6088 수출통제 현대화법 하원 표결 — 찬성 331·반대 0으로 가결(On Motion to Suspend the Rules and Pass) 확인 — 본문 "찬성 331표, 반대 0표"
  2. **미국 하원 외교위원회(House Committee on Foreign Affairs)** — Chairman Mast Applauds House Passage of the Export Controls Modernization Act of 2026 (Press Release) · https://foreignaffairs.house.gov/news/press-releases/chairman-mast-applauds-house-passage-of-the-export-controls-modernization-act-of-2026 · 게시/기준 2026-12-21
     - 인용: 수출통제 현대화법 구성 — OVERWATCH Act(AI 감시)·Chip Security Act(칩 보안)·MATCH Act(동맹 장비 통제 정합)·BLADE Act(AI 모델 증류 차단), 민사 제재 2배·소멸시효 5년→10년 — 본문 패키지 구성·증류 차단·벌금 인상 확인
  3. **중화인민공화국 외교부** — 2026년 12월 21일 외교부 대변인 궈자쿤 정례 브리핑 · https://www.fmprc.gov.cn/web/fyrbt_673021/202612/t20261221_12083587.shtml · 게시/기준 2026-12-21
     - 인용: 궈자쿤 대변인 "미국의 국가 안보 확대해석·수출통제 남용·불법 제재에 단호히 반대", 주권·안보·발전 이익 수호 조치 — 본문 중국 외교부 대변인 발언 확인

### 4. `dpick-issue-20261223-05` — 카드론 금리 13.91%…고신용자·저신용자 올랐는데 중저신용자만 내렸다

- URL: https://dpick.net/articles/dpick-issue-20261223-05 · kind `issue` · 분야 **금융·소비자** · 발행 `2026-12-23T04:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **금융위원회** — 중금리대출을 더 낮은 금리로, 더 많이 공급하여 포용금융을 확산해 나가겠습니다 — 제4차 포용적 금융 대전환 회의 (보도자료) · https://www.fsc.go.kr/no010101/86785 · 게시/기준 2026-04-27
     - 인용: 민간중금리대출 가계대출 총량 관리 인센티브 확대(최대 80% 제외)·금리요건 개편 — 본문 "중금리대출 공급 확대 인센티브" 배경 확인
  2. **금융위원회** — 부동산 시장 안정을 위한 금융 종합대책 (보도자료, 8·13 대책) · https://fsc.go.kr/po010101/87517 · 게시/기준 2026-08-13
     - 인용: 2026년 가계대출 총량 증가율 관리 목표 1.5%→3.0% 상향, 가계부채 총량관리 기조 — 본문 "가계대출 총량 한도" 배경 확인
  3. **금융위원회** — 2026년 11월 가계대출 동향(잠정) 및 「가계부채 점검회의」 개최 (보도자료) · https://www.fsc.go.kr/no010101/88341 · 게시/기준 2026-12-10
     - 인용: 2026년 11월 全금융권 가계대출 +5.8조원, 여전사 +0.6조원·신용대출 증가폭 축소 — 본문 카드사 대출·가계대출 총량 맥락 확인
  4. **금융위원회** — 12.2일부터 여전업권 최초로 사잇돌대출이 출시됩니다 (보도자료) · https://www.fsc.go.kr/no010101/88295 · 게시/기준 2026-12-02
     - 인용: 2026년 하반기 민간중금리대출 금리상한 카드 12.26%·캐피탈 14.37%, 여전업권 민간중금리대출 공급 10.6조원 전망 — 본문 중금리대출 금리상한·공급 확대 맥락 확인
  5. **KB국민카드** — 대출상품 신용점수별 평균 수수료율 — 장기카드대출(카드론) 신용평가사 신용점수 기준(2026년 11월 30일 기준) · https://card.kbcard.com/SVC/DVIEW/HSHMCXCRSZZC0008 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: KB국민카드 카드론 신용점수 구간별 금리(900점 초과 12.15%·801~900점 12.76%·701~800점 14.49%·601~700점 17.58%·501~600점 18.54%, 평균 14.44%)와 조달금리 4.23% 공시 — 본문 신용점수 구간별 카드론 금리·조달금리 구조 확인(공시 기준일 2026-11-30)

### 5. `dpick-original-20261220-winter-car-care` — 겨울철 한파 대비 자동차 배터리·타이어·블랙박스 관리 핵심 4가지

- URL: https://dpick.net/articles/dpick-original-20261220-winter-car-care · kind `tip` · 분야 **생활꿀팁** · 발행 `2026-12-20T03:35:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **기상청** — 3개월전망(2026년 12월~2027년 2월) — 올겨울 평년보다 기온 높고, 강수량 많겠으나 기온 변동 클 가능성 (보도자료) · https://www.kma.go.kr/kma/servlet/NeoboardProcess?bid=press&fno=3&k=ATC202611230929443_5b53f155-cafa-4595-9246-0936f0dcf94a.pdf&mode=download&num=1194776&ses=USERSESSION · 게시/기준 2026-11-23
     - 인용: 북극해 해빙 감소 등의 영향으로 찬 대륙고기압이 일시 확장하며 기온이 큰 폭으로 떨어지는 시기가 있을 것으로 전망 — 본문 "한파 대비" 배경 확인
  2. **기상청 날씨누리** — 과거관측 — 일별자료(서울, 2026년 12월) · https://www.weather.go.kr/w/weather/land/past-obs/obs-by-day.do?mm=12&obs=1&stn=108&yy=2026 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 2026년 12월 서울 일별 최저기온(18~19일 -2.1/-4.4℃, 26일 -12.9℃ 등) — 본문 "한파" 시기 실제 기온 확인
  3. **한국앤컴퍼니(한국 배터리)** — 겨울철 車 긴급출동 10건 중 6건은 배터리 충전…한국앤컴퍼니가 전하는 겨울철 배터리 관리법 (공식 뉴스) · https://www.hankookandcompany.com/ko/media/news/article-3417.do · 게시/기준 2026-12-01
     - 인용: 겨울철 블랙박스 저전압 차단값 12.3~12.4V 권장, 단거리 운행·장기 주차 시 배터리 충전 관리 필요, 겨울철 긴급출동 중 배터리 충전 비중 — 본문 "저전압 차단 12.3~12.4V" 확인

### 6. `dpick-finance-tips-20261220-03-deposit-100m-split` — 1억 모으기 예·적금 금리 비교와 세금우대·비과세 쪼개기

- URL: https://dpick.net/articles/dpick-finance-tips-20261220-03-deposit-100m-split · kind `tip` · 분야 **경제·재테크** · 발행 `2026-12-20T14:30:00Z`
- 패치: `sourcesPatch` — `sources[]` **7건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한국은행** — 통화정책방향(2026.11.26) · https://www.bok.or.kr/portal/bbs/P0000559/view.do?menuNo=200690&nttId=11067084 · 게시/기준 2026-11-26
     - 인용: 기준금리 3.00%→3.25% 0.25%p 인상(2026.11.26) — 본문 "11월 26일 기준금리 연 3.00%→3.25% 인상" 확인
  2. **국가법령정보센터** — 조세특례제한법 제88조의2(비과세종합저축에 대한 과세특례) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C88%EC%A1%B0%EC%9D%982&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 비과세종합저축 1인당 저축원금 5천만원 이하, 2028.12.31까지 가입분 이자·배당소득 비과세, 65세 이상은 기초연금 수급자·장애인·독립유공자·국가유공 상이자·기초생활수급자 등 — 본문 비과세종합저축 한도·요건 확인
  3. **국가법령정보센터** — 예금자보호법 제32조(보험금의 계산 등) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C32%EC%A1%B0&lsNm=%EC%98%88%EA%B8%88%EC%9E%90%EB%B3%B4%ED%98%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 보험금은 1억원 이상의 범위에서 대통령령으로 정하는 금액을 한도로 함(개정 2025.1.21) — 본문 "예금자보호 1억원" 법적 근거 확인
  4. **예금보험공사** — 예금자보호제도 FAQ · https://www.kdic.or.kr/sp/dpstrprot/ProtSystFaq/selectScrn.do · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 2025년 9월 1일부터 예금보호한도 1억원(원금과 이자 합산, 가입시점 무관), 별도 신청 불필요, 퇴직연금(DC·IRP)·연금저축·ISA는 보호상품 운용분만 보호, 상호금융은 각 중앙회가 별도 보호 — 본문 예금자보호 1억원·별도 보호한도 확인
  5. **금융위원회** — 오늘부터 새로운 예금보호한도 1억원 시대가 열립니다 (2025-09-01) · https://www.fsc.go.kr/po010101/85200 · 게시/기준 2025-09-01
     - 인용: 2025년 9월 1일 예금보호한도 1억원(원금 및 이자 포함) 시행 — 본문 "2025년 9월 1일부터 1억원 보호" 확인
  6. **국세청** — 자주묻는 Q&A — 금융소득 · https://call.nts.go.kr/call/qna/selectQnaInfo.do?ctgId=CTG11775&mi=1441 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 금융소득(이자·배당) 연 2천만원 초과 시 종합과세, 이자소득 원천징수 14%(지방소득세 포함 15.4%) — 본문 "15.4% 원천징수·금융소득 2,000만원 종합과세" 확인
  7. **국세청** — 연말정산 종합 안내 — 원천징수 세율 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7703&mi=2304 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 거주자 이자소득·배당소득 원천징수세율 각 14% — 본문 일반과세 15.4%(소득세 14%+지방소득세 1.4%) 구성 확인

### 7. `dpick-original-20261221-lunch-tip` — 연말·새해 대출 이자 줄이는 5가지 — 중도상환수수료·금리인하요구권·대환대출 갈아타기

- URL: https://dpick.net/articles/dpick-original-20261221-lunch-tip · kind `original` · 분야 **생활·금융** · 발행 `2026-12-21T03:30:00Z`
- 패치: `sourcesPatch` — `sources[]` **8건** 추가, `checkedAtKst` `2026-12-31 07:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국가법령정보센터** — 은행법 제30조의2(금리인하 요구) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C30%EC%A1%B0%EC%9D%982&lsNm=%EC%9D%80%ED%96%89%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 재산 증가·신용등급 또는 개인신용평점 상승 등 신용상태 개선이 인정되면 은행에 금리인하를 요구할 수 있음 — 본문 금리인하요구권 근거 확인
  2. **국가법령정보센터** — 은행법 시행령 제18조의4(금리인하 요구) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C18%EC%A1%B0%EC%9D%984&lsNm=%EC%9D%80%ED%96%89%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 개인은 취업·승진·재산 증가·개인신용평점 상승 등 신용상태 개선 시 요구 가능, 은행은 요구받은 날부터 10영업일 이내(자료 보완 기간 제외) 수용 여부·사유를 통지 — 본문 "10영업일 이내" 확인
  3. **국가법령정보센터** — 금융소비자 보호에 관한 법률 제20조(불공정영업행위의 금지) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C20%EC%A1%B0&lsNm=%EA%B8%88%EC%9C%B5%EC%86%8C%EB%B9%84%EC%9E%90%20%EB%B3%B4%ED%98%B8%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문·상시 공시)
     - 인용: 대출계약 성립일부터 3년 이내 상환 등 예외를 제외하고 중도상환수수료 부과 금지(제1항 제4호 나목) — 본문 "3년 이내 상환" 근거 확인
  4. **금융위원회** — '26.2.26일, 마이데이터 기반 금리인하요구 서비스 시행 (보도자료) · https://www.fsc.go.kr/no010101/86329 · 게시/기준 2026-02-25
     - 인용: 2026.2.26 시행, 마이데이터 13개사·금융회사 57개사(총 70개사) 참여, 정기 신청 최대 월 1회, 금리인하요구권 수용률 ’24년 33.7%·’25년 상반기 28.8% — 본문 수용률·참여기관·자동 신청 확인
  5. **금융위원회** — 1월 13일(월) 신규 대출부터 중도상환수수료율이 인하됩니다 (보도자료) · https://www.fsc.go.kr/no010101/83833 · 게시/기준 2025-01-09
     - 인용: 실비용 내 부과·금소법 감독규정 개정, 2025.1.13 이후 신규 계약 적용, 은행권 고정금리 주택담보대출 1.43%→0.56%·변동금리 신용대출 0.83%→0.11% — 본문 수수료율 개편 수치 확인
  6. **한국은행** — 통화정책방향(2026.11.26) · https://www.bok.or.kr/portal/bbs/P0000559/view.do?menuNo=200690&nttId=11067084 · 게시/기준 2026-11-26
     - 인용: 기준금리 3.00%→3.25% 0.25%p 인상(2026.11.26) — 본문 "기준금리 3.00%에서 3.25%로 0.25%포인트 인상" 확인(7·8월 인상 이력은 금통위 의결 자료 기준)
  7. **금융위원회** — 이제 사장님 신용대출도 스마트폰으로 쉽고 편리하게 갈아탈 수 있습니다 — 개인사업자 신용대출 갈아타기 서비스 개시 (보도자료) · https://www.fsc.go.kr/po010101/86471 · 게시/기준 2026-03-17
     - 인용: 2026.3.18 개인사업자 신용대출(10억원 이하 운전자금) 대환대출 인프라 개시, ’25년 말까지 약 42만명 이용·1인당 연 169만원 절감(평균 금리 인하폭 1.44%p, 총 이동 22.8조원) — 본문 대환대출 실적 확인
  8. **금융위원회** — 부동산 시장 안정을 위한 금융 종합대책 (보도자료, 8·13 대책) · https://fsc.go.kr/po010101/87517 · 게시/기준 2026-08-13
     - 인용: 1주택자 전세대출 보증비율 축소·투기적 목적 비거주 1주택자 전세대출 보증 제한·DSR 소득산정 기준 합리화(2027.1 시행), 고위험 주담대 위험가중치 상향(2027.1분기) — 본문 2027년 전세대출·DSR 제도 변경 확인

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | pdf | 일치 | 369,486B | PDF 4쪽 | https://www.kma.go.kr/kma/servlet/NeoboardProcess?bid=press&fno=3&k=ATC202611230929443_5b53f155-cafa-4595-9246-0936f0dcf94a.pdf&mode=download&num=1194776&ses=USERSESSION |
| 2 | 200 | html | 일치 | 116,454B | 과거관측 - 일별자료 - 기상청 날씨누리 | https://www.weather.go.kr/w/weather/land/past-obs/obs-by-day.do?mm=12&obs=1&stn=108&yy=2026 |
| 3 | 200 | html | 일치 | 104,103B | 2026년 11월 소비자물가동향 / 전체 / 물가 · 가계 / 보도자료 / 새소식 : 국가데이터처 | https://www.mods.go.kr/board.es?act=view&bid=213&list_no=448189&mid=a10301040100 |
| 4 | 200 | html | 일치 | 47,686B | 품목성질별 동향 / 소비자물가지수 동향 / 동향 : 소비자물가지수 | https://www.mods.go.kr/cpitemper.es?mid=b70201030000 |
| 5 | 200 | pdf | 일치 | 131,350B | PDF 1쪽 | https://www.fsc.go.kr/comm/getFile?srvcId=BBSTY1&upperNo=88425&fileTy=ATTACH&fileNo=1 |
| 6 | 200 | pdf | 일치 | 452,257B | PDF 4쪽 | https://www.korea.kr/common/download.do?fileId=198608332&tblKey=GMN |
| 7 | 200 | html | 일치 | 1,020,120B | 통화정책방향(2026.11.26) / 통화정책 보도자료(상세) / 보도자료 / 뉴스 및 의사록 / 뉴스/정보 | https://www.bok.or.kr/portal/bbs/P0000559/view.do?menuNo=200690&nttId=11067084 |
| 8 | 200 | html | 일치 | 166,785B | 이 부총리 "미 금리인상에도 금융시장 안정적…증안펀드 가동 준비" - 정책뉴스 / 뉴스 / 대한민국 정책브리 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=148977694 |
| 9 | 200 | html | 일치 | 403,813B | Office of the Clerk, U.S. House of Representatives | https://clerk.house.gov/Votes/2026382?BillNum=S.6088&RollCallNum=382 |
| 10 | 200 | html | 일치 | 50,734B | Chairman Mast Applauds House Passage of the Export Controls  | https://foreignaffairs.house.gov/news/press-releases/chairman-mast-applauds-house-passage-of-the-export-controls-modernization-act-of-2026 |
| 11 | 200 | html | 일치 | 69,793B | 2026年12月21日外交部发言人郭嘉昆主持例行记者会_中华人民共和国外交部 | https://www.fmprc.gov.cn/web/fyrbt_673021/202612/t20261221_12083587.shtml |
| 12 | 200 | html | 일치 | 157,874B | 보도자료 - 위원회 소식 - 알림마당 - 금융위원회 | https://www.fsc.go.kr/no010101/86785 |
| 13 | 200 | html | 일치 | 116,461B | 금융정책 - 정책일반 - 정책마당 - 금융위원회 | https://fsc.go.kr/po010101/87517 |
| 14 | 200 | html | 일치 | 306,674B | 보도자료 - 위원회 소식 - 알림마당 - 금융위원회 | https://www.fsc.go.kr/no010101/88341 |
| 15 | 200 | html | 일치 | 129,405B | 보도자료 - 위원회 소식 - 알림마당 - 금융위원회 | https://www.fsc.go.kr/no010101/88295 |
| 16 | 200 | html | 일치 | 190,578B | 대출상품 신용점수별 평균 수수료율>신용카드상품>상품공시실>고객센터 / 국민의 행복생활 파트너 KB국민카드 | https://card.kbcard.com/SVC/DVIEW/HSHMCXCRSZZC0008 |
| 17 | 200 | html | 일치 | 271,587B | [겨울철 車 긴급출동 10건 중 6건은 배터리 충전…한국앤컴퍼니가 전하는 겨울철 배터리 관리법] - 한국앤컴 | https://www.hankookandcompany.com/ko/media/news/article-3417.do |
| 18 | 200 | html | 일치 | 1,467,749B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C88%EC%A1%B0%EC%9D%982&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |
| 19 | 200 | html | 일치 | 128,465B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C32%EC%A1%B0&lsNm=%EC%98%88%EA%B8%88%EC%9E%90%EB%B3%B4%ED%98%B8%EB%B2%95&mode=11 |
| 20 | 200 | html | 일치 | 500,082B | 제도·정책 예금자보호제도 예금자보호제도 FAQ | https://www.kdic.or.kr/sp/dpstrprot/ProtSystFaq/selectScrn.do |
| 21 | 200 | html | 일치 | 99,825B | 금융정책 - 정책일반 - 정책마당 - 금융위원회 | https://www.fsc.go.kr/po010101/85200 |
| 22 | 200 | html | 일치 | 84,412B | 자주묻는Q&A | https://call.nts.go.kr/call/qna/selectQnaInfo.do?ctgId=CTG11775&mi=1441 |
| 23 | 200 | html | 일치 | 200,296B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7703&mi=2304 |
| 24 | 200 | html | 일치 | 184,049B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C30%EC%A1%B0%EC%9D%982&lsNm=%EC%9D%80%ED%96%89%EB%B2%95&mode=11 |
| 25 | 200 | html | 일치 | 165,153B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C18%EC%A1%B0%EC%9D%984&lsNm=%EC%9D%80%ED%96%89%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 |
| 26 | 200 | html | 일치 | 147,684B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C20%EC%A1%B0&lsNm=%EA%B8%88%EC%9C%B5%EC%86%8C%EB%B9%84%EC%9E%90%20%EB%B3%B4%ED%98%B8%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 |
| 27 | 200 | html | 일치 | 121,895B | 보도자료 - 위원회 소식 - 알림마당 - 금융위원회 | https://www.fsc.go.kr/no010101/86329 |
| 28 | 200 | html | 일치 | 151,036B | 보도자료 - 위원회 소식 - 알림마당 - 금융위원회 | https://www.fsc.go.kr/no010101/83833 |
| 29 | 200 | html | 일치 | 126,669B | 금융정책 - 정책일반 - 정책마당 - 금융위원회 | https://www.fsc.go.kr/po010101/86471 |

검증 시각 2026-12-31 07:00 KST · 29/29 HTTP 200 · 29/29 키워드 일치 · 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭(한글 7종·영문 3종) 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `call.nts.go.kr`, `card.kbcard.com`, `clerk.house.gov`, `foreignaffairs.house.gov`, `fsc.go.kr`, `www.bok.or.kr`, `www.fmprc.gov.cn`, `www.fsc.go.kr`, `www.hankookandcompany.com`, `www.kdic.or.kr`, `www.kma.go.kr`, `www.korea.kr`, `www.law.go.kr`, `www.mods.go.kr`, `www.nts.go.kr`, `www.weather.go.kr` — 한국 공공기관(.go.kr/.or.kr), 외국 정부 공식 기관(.gov/.gov.cn), 카드사·제조사 공식 공시만 포함.
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 기존 기사에는 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. `excluded` 5건은 이 팩에서 건드리지 않는다(짧은 기사 보강 배치가 이미 본문 보강). 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

## 참고(판단 기록)

- **이상 고온·연말 소비(`dpick-issue-20261220-03`)**: 기상청 3개월전망(2026-11-23)의 엘니뇨·평년보다 높은 기온 전망, 기상청 날씨누리 과거관측의 2026-12-02 서울 15.7℃, 국가데이터처 2026년 11월 소비자물가동향(총지수 2.7%·음식·숙박 3.0%)과 품목성질별 동향(외식 3.0%)을 부착했다. 기사에 인용된 백화점·무신사·지그재그·식신 등 민간 집계는 1차 공공 출처가 없어 출처로 넣지 않았다.
- **코스피 5,000선(`dpick-issue-20261220-09`)**: 한국거래소 홈페이지(www.krx.co.kr)는 curl HTTP 403으로 접근이 막혀, 금융위원회 「금융시장동향(26.12.18)」 PDF의 KOSPI 5,150.5·외국인 순매도(-6,180억원)로 12월 18일 종가를 확인했다. 여기에 관세청 12월 1~10일 수출입 현황(수출 83.4%·반도체 243.8%), 한국은행 통화정책방향(기준금리 3.25%·AI 투자 우려로 주가 조정), 재정경제부 확대거시경제금융회의(증시 변동성·증안펀드 준비)를 더했다. NH투자증권·신한투자증권 전망은 증권사 자체 자료라 출처로 넣지 않았다.
- **AI칩 수출통제법(`dpick-issue-20261223-02`)**: 미국 하원 기록관 Roll Call 382(S.6088, 찬성 331·반대 0), 하원 외교위원회 보도자료(OVERWATCH·Chip Security·MATCH·BLADE 구성, 민사 제재 2배·소멸시효 5→10년), 중국 외교부 12월 21일 정례 브리핑(궈자쿤 대변인 발언)을 부착했다. congress.gov·AP·WP는 curl 403 또는 언론사라 제외했다.
- **카드론 금리(`dpick-issue-20261223-05`)**: 8개 전업카드사 평균 13.91%의 원 공시인 여신금융협회 공시정보포털(gongsi.crefia.or.kr)이 curl 연결 불가(000)여서 원 공시 자체는 넣지 못했다. 대신 KB국민카드 공식 상품공시(2026-11-30 기준, 카드론 신용점수 구간별 금리·평균 14.44%·조달금리 4.23%)와 금융위원회의 중금리대출 활성화 방안(4.27)·8·13 부동산 금융 종합대책·2026년 11월 가계대출 동향·여전업권 사잇돌대출 출시(12.2, 카드 중금리대출 금리상한 12.26%) 보도자료를 부착했다. 기사 수치(13.91%) 자체의 1차 출처는 여신금융협회 공시이며, 접속 가능한 환경에서 해당 URL을 sources에 추가 확인하는 것이 좋다.
- **겨울철 자동차 관리(`dpick-original-20261220-winter-car-care`)**: 한국교통안전공단(kotsa.or.kr)은 리다이렉트 후 curl 연결 불가(000)라 넣지 못했다. 기상청 3개월전망(찬 대륙고기압 일시 확장·기온 변동성), 기상청 과거관측(12월 서울 최저기온, 26일 -12.9℃), 한국앤컴퍼니 공식 뉴스(블랙박스 저전압 차단 12.3~12.4V 권장, 겨울철 긴급출동 중 배터리 충전 비중)를 부착했다. 콘티넨탈 타이어 코리아·블랙박스 제조사 매뉴얼은 공식 URL 확인이 되지 않아 제외했다.
- **예·적금 세제(`dpick-finance-tips-20261220-03-deposit-100m-split`)**: 한국은행 통화정책방향(2026-11-26, 기준금리 3.25%), 조세특례제한법 제88조의2(비과세종합저축 5천만원·2028.12.31·65세 이상 기초연금 수급자), 예금자보호법 제32조(1억원 이상 범위), 예금보험공사 FAQ(2025.9.1 1억원·원금+이자), 금융위원회 2025-09-01 보도자료, 국세청 Q&A·원천징수 세율(14% → 지방세 포함 15.4%, 금융소득 2천만원 종합과세)을 부착했다. 기사에 인용된 12월 20일 기준 예·적금 평균금리(3.67~3.96%)는 금융감독원 금융상품통합비교공시의 실시간 조회값이라 정적 URL로 고정 확인되지 않아 출처에 넣지 않았다.
- **대출 이자 줄이기(`dpick-original-20261221-lunch-tip`)**: 은행법 제30조의2·시행령 제18조의4(금리인하요구권·10영업일 통지), 금융소비자보호법 제20조(중도상환수수료 3년), 금융위원회 마이데이터 금리인하요구 서비스(2026-02-25, 수용률 33.7%·28.8%), 중도상환수수료율 개편(2025-01-09, 1.43%→0.56% 등), 한국은행 기준금리(3.25%), 개인사업자 신용대출 갈아타기(2026-03-17, 42만명·연 169만원·1.44%p), 8·13 금융 종합대책(2027.1 전세대출 보증비율·DSR 소득산정)을 부착했다. HUG·HF 보증료율과 2026년 은행연합회 공시 수수료율은 개별 협회 공시 페이지의 동적 조회값이라 정적 검증에서 제외했다.
- **한계**: 법령 조문과 상시 안내·공시 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·제도·요건을 뒷받침하는 1차 공공·공식 출처만 수록했다.

