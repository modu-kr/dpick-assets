# 디픽넷 출처(sources) 없는 P2 기사 3차 공식 출처 보강 팩 (2026-12-31)

- **패치 파일**: `data/dpick-missing-sources-p2-batch3-20261231.json` (schema `dpick-patch/missing-sources-p2-pack-v1`, kind `missing-sources-p2-batch3`), 이 문서(`data/dpick-missing-sources-p2-batch3-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-31T08:31:39Z` · 기사 **447편** · SHA-256 `a98571689d5c1bb4…`
- **검증 시각**: 2026-12-31 19:22 KST · 출처 URL **34/34 HTTP 200** · 페이지 키워드 **34/34 일치**
- **상태**: 스테이징 산출물 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P2 83건 중 이미 라이브에 sources 가 채워진 24건과 thin-expand 11차 중복 1건, P2 1·2차 팩(20건)을 뺀 38건에서 **10건(travel 7 · shop 3)**에 공식 출처 **38건**을 부착. P1 팩 1~4차·P2 1·2차 팩·thin-expand 1~11차와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview` | 여행 | travel | 2026-12-21 | 1,332자 | **4** | 4/4 |
| 2 | `dpick-agoda-winter-20261221-05-nhatrang-winter-resort` | 여행 | travel | 2026-12-21 | 1,391자 | **4** | 4/4 |
| 3 | `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` | 여행 | travel | 2026-12-21 | 1,379자 | **4** | 4/4 |
| 4 | `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` | 여행 | travel | 2026-12-20 | 1,349자 | **4** | 4/4 |
| 5 | `osaka-amazing-pass-guide-en` | Travel | travel | 2026-12-20 | 2,823자 | **4** | 4/4 |
| 6 | `bangkok-trip-checklist-hotel-cruise-esim` | 여행 | travel | 2026-12-20 | 1,599자 | **4** | 4/4 |
| 7 | `bangkok-hotel-chaophraya-dinner-cruise-en` | Travel | travel | 2026-12-20 | 3,246자 | **4** | 4/4 |
| 8 | `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3` | 쇼핑·추천템 | shop | 2026-12-20 | 2,068자 | **3** | 3/3 |
| 9 | `dpick-iherb-20261220-02-omega3-retg-eye-lutein` | 쇼핑·추천템 | shop | 2026-12-20 | 2,013자 | **4** | 4/4 |
| 10 | `dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex` | 쇼핑·추천템 | shop | 2026-12-20 | 2,141자 | **3** | 3/3 |

합계: 기사 10편(travel 7 · shop 3, ko 9 · en 1) · 1차 출처 **38건**(고유 URL 34개) · 전 URL HTTP 200 · 키워드 일치 34/34.

## 선정 기준과 제외

- 모집단: `data/dpick-missing-sources-triage-20261231.json`(commit `6ab7c9f3`) P2-공식 판매처·기관 확인 필요 83건(issue 23 · shop 31 · travel 29).
- 이미 라이브에 sources 가 채워진 P2 24건(thin-expand 배치 적용분)은 제외.
- 남은 P2 59건(issue 12 · shop 23 · travel 24) 중 thin-expand 11차가 다룬 `dpick-issue-20261220-07` 1건을 중복으로 제외 → 선정 가능 58건.
- P2 1차 팩(`e6a23740`, 10건)과 P2 2차 팩(`c1c651bb`, 10건)이 선점한 기사 id 를 제외 → 이번 배치 후보 **38건(shop 23 · travel 13 · issue 2)**. 이 중 10건(travel 7·shop 3)을 선정하고 나머지 28건(shop 20 · travel 6 · issue 2)은 다음 배치로 남긴다.
- 선정 10건은 모두 라이브 `sources` 0건·`checkedAtKst` 없음, P2, index 상태임을 확인했다.
- 제외(P2 2차 팩 `c1c651bb` 선점 10건): `dpick-issue-20261222-07`, `dpick-issue-20261223-03`, `dpick-issue-20261221-06`, `dpick-issue-20261221-09`, `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort`, `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip`, `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass`, `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea`, `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort`, `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill`
- 제외(P2 1차 팩 `e6a23740` 선점 10건): `dpick-issue-20261220-02`, `dpick-issue-20261220-04`, `dpick-issue-20261220-06`, `dpick-issue-20261220-08`, `dpick-issue-20261222-10`, `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim`, `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan`, `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour`, `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli`, `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong`
- 제외(1차 P1 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(2차 P1 팩 `43ee0a1f` 선점 8건): `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger`, `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle`, `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater`, `dpick-finance-tips-20261220-01-yearend-card-rent-medical`, `dpick-finance-tips-20261220-02-isa-2026-2027`, `dpick-finance-tips-20261220-04-severance-irp`, `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed`
- 제외(3차 P1 팩 `7cd2d560` 선점 10건): `korea-net-salary-severance-calculator-2026`, `korea-net-salary-severance-calculator-2026-en`, `korea-net-salary-severance-calculator-2026-th`, `korea-online-shopping-foreigner-checklist`, `korea-online-shopping-foreigner-checklist-en`, `korea-online-shopping-foreigner-checklist-th`, `korea-severance-pay-minimum-wage-calculator-en`, `korea-severance-pay-minimum-wage-calculator-th`, `korea-housing-acquisition-tax-calculator-en`, `korea-housing-acquisition-tax-calculator-th`
- 제외(4차 P1 팩 `bc232c906c` 선점 7건): `dpick-issue-20261220-03`, `dpick-issue-20261220-09`, `dpick-issue-20261223-02`, `dpick-issue-20261223-05`, `dpick-original-20261220-winter-car-care`, `dpick-finance-tips-20261220-03-deposit-100m-split`, `dpick-original-20261221-lunch-tip`
- 짧은 기사 보강(thin-expand) 배치 1~11차 기사 id 51건과 대조해 선정 10건은 **중복 0건**.
- 다음 배치 후보 28건: `dpick-issue-20261220-10`, `dpick-issue-20261221-08`, `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket`, `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector`, `dpick-iherb-20261220-03-probiotics-gut-immunity`, `dpick-adpick-20261220-03-gmarket-bulk-essentials`, `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump`, `dpick-iherb-20261220-04-collagen-winter-skin`, `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping`, `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift`, `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster`, `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern`, `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer`, `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances`, `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery`, `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets`, `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets`, `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books`, `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker`, `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager`, `dpick-coupang-winter-20261221-06-hululu-heated-car-seat`, `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp`, `dpick-adpick-20261220-01-tripcom-winter-flight-hotel`, `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours`, `bangkok-trip-checklist-hotel-cruise-esim-en`, `bangkok-trip-checklist-hotel-cruise-esim-th`, `bangkok-hotel-chaophraya-dinner-cruise-th`, `osaka-amazing-pass-guide-th`

### curl HTTP 200·키워드 검증에서 빠진 후보(참고)

- `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` · JR Kyushu (jrkyushu.co.jp) — 유후인노모리 공식 페이지가 HTTP 403(Access Denied)으로 차단되어 사용하지 못했고, 대신 오이타현 관광 공식 사이트의 유후인노모리·유후인 코스 기사로 검증했다.
- `dpick-agoda-winter-20261221-05-nhatrang-winter-resort` · ACV 베트남공항공사(acv.vn) — 깜란공항 소개 페이지 접속 응답 없음(000) — 베트남항공 공식 여행 가이드로 같은 35km·18번 버스 정보를 확인했다.
- `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` · 태국 관광청(tourismthailand.org) — 지역·명소 페이지가 HTTP 403(Cloudflare) — TAT 뉴스룸(2025-07-11)과 AOT 푸껫공항 공식 페이지로 대체했다.
- `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3` · iHerb 제품 페이지(61865·70316) — HTTP 403(Cloudflare 봇 차단)으로 제품 페이지 원문을 검증하지 못해, USP·함량 기준은 NIH ODS 공식 팩트시트 3건으로 대체했다.
- `dpick-iherb-20261220-02-omega3-retg-eye-lutein` · Sports Research 공식 페이지(sportsresearch.com) — HTTP 429(Vercel 보안 검사)으로 차단되어 사용하지 못했고, 대신 Doctor’s Best 공식 제품 페이지와 Lutemax 공식 페이지, NIH ODS 오메가3 팩트시트로 검증했다.
- `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` · Visit Japan Web (vjw-lp.digital.go.jp) — 기존 안내 도메인 접속 실패(000) — 디지털청 공식 서비스 페이지(services.digital.go.jp)로 대체했다.

## 기사별 출처 보강안

### 1. `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview` — 강릉 겨울바다 오션뷰 호캉스 1박 2일, 정동진 해돋이와 안목 커피 한 잔

- URL: https://dpick.net/articles/dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview · kind `travel` · 분야 **여행** · 발행 `2026-12-21T01:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한국관광공사 대한민국 구석구석** — 정동진 (여행지) — 강원도 강릉시 강동면 정동진리 해돋이 명소 · https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=68d7389a-8893-413d-97ce-c0862b0ff673 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 정동진이 강원도 강릉시 강동면 정동진리에 위치한 '전국 제일 해돋이 명소'로, 새해 일출을 보러 오는 관광객이 많은 곳임을 확인
  2. **한국관광공사 대한민국 구석구석** — 2027 정동진 해돋이 명소 총정리 — 일출시간, 해맞이 행사, 주요 프로그램, 주차장 · https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=30cfc5ef-2ce4-40f7-8d17-b5ea3e690225 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 정동진 모래시계공원 일대 해맞이 행사(2026-12-31~2027-01-01), 1월 1일 일출 예상 시각 오전 7시 39분경, 새해 첫날 해변 주변 도로 혼잡·주차 안내
  3. **강릉시 버스정보시스템** — 강릉 버스정보시스템 — 배차시간표 (112번 모래시계공원행·113번) · https://bis.gn.go.kr/schedule · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 강릉역 건너편에서 정동진 방면으로 운행하는 112번(모래시계공원 방면)·113번 노선과 배차시간표 확인
  4. **한국철도공사(코레일) 보도자료** — 한국철도, 8월 1일부터 열차운행체계 일부 개편 — KTX-이음 강릉선(서울~강릉) 운행 · https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&integrDeptCode=&key=911&nttNo=7755&pageIndex=6&searchCnd=CN&searchCtgry=&searchKrwd=%EC%82%B0%EC%B2%9C · 게시/기준 2021-07-19
     - 인용: 차세대 고속열차 KTX-이음이 강릉선(서울~강릉)에 투입되며 기존 고속열차와 운행횟수·정차역·소요시간·운임이 동일하다는 안내

### 2. `dpick-agoda-winter-20261221-05-nhatrang-winter-resort` — 나트랑 겨울 휴양 리조트 3박 4일, 1월의 건기와 6km 해변 산책로

- URL: https://dpick.net/articles/dpick-agoda-winter-20261221-05-nhatrang-winter-resort · kind `travel` · 분야 **여행** · 발행 `2026-12-21T01:40:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **베트남 국가관광청(Vietnam Tourism)** — Nha Trang — Vietnam Tourism (공식 관광 안내) · https://vietnam.travel/place-to-go/south-central-coast-central-highlands/nha-trang/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 나트랑 우기가 9~12월, 베스트 시즌이 1~8월(건기)이며 깜란국제공항이 시내 남쪽 약 30km에 있다는 안내
  2. **베트남 국가관광청(Vietnam Tourism)** — 7 reasons to visit Nha Trang — Vietnam Tourism · https://vietnam.travel/node/563 · 게시/기준 2018-01-29
     - 인용: 쩐푸 해변 약 7km 해변 산책로, 포나가르 참 탑(8세기 참족 유적), 머드 배스·온천, 나트랑만 섬 투어 등 주요 명소 소개
  3. **카인호아성 디지털 관광 플랫폼(Du lịch số Khánh Hòa)** — Route 18 Cam Ranh Airport – Nha Trang City Center — Dat Moi Bus · https://dulichso.khanhhoa.gov.vn/en/article/route-18-cam-ranh-airport-nha-trang-city-center-dat-moi-bus-b9c · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 18번 공항버스 깜란공항~나트랑 시내 구간 요금 50,000동/인, 소요 50~60분, 운행 노선 안내
  4. **베트남항공(Vietnam Airlines)** — Cam Ranh Airport — Vietnam Airlines travel guide · https://www.vietnamairlines.com/vn/en/plan-book/travel/travel-guide/san-bay-cam-ranh · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 깜란국제공항이 나트랑 시내에서 약 35km(차로 45~60분) 거리이며, 택시 250,000~350,000동·18번 버스 50,000동/인·50~60분 소요 안내

### 3. `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` — 푸껫 겨울 휴양 리조트 3박 4일, 방타오 6km 해변과 안다만의 햇살

- URL: https://dpick.net/articles/dpick-agoda-winter-20261221-06-phuket-winter-beach-resort · kind `travel` · 분야 **여행** · 발행 `2026-12-21T01:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **태국 기상청(Meteorological Department)** — Climatological Data of Thailand for 30 Year Period (1991-2020) — Station PHUKET (48564) · https://ubonmet.tmd.go.th/files/MetInfo/climate_normal.pdf · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 푸껫 관측소(48564) 1991~2020 평년값: 1월 평균 최고기온 33.0℃·평균 강수량 49.9mm·비 오는 날 5.6일, 2월 강수량 24.0mm·3.4일
  2. **태국 공항공사(AOT) 푸껫국제공항** — Smart Bus — Phuket International Airport (Public Bus Transportation) · https://phuket.airportthai.co.th/service/transportation/detail/1175 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 푸껫공항 스마트버스 100바트, 공항–방키안–수린–카말라–빠통–카론–카타–라와이 노선 안내
  3. **Phuket Smart Bus (Phuket City Development) 공식** — Phuket Smart Bus Timetable — Airport ⇄ Patong ⇄ Rawai · https://www.phuketsmartbus.com/timetable · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 스마트버스 공항~빠통·카론·카타·라와이 노선 정류장·시간표와 공항 방면 운행 안내
  4. **태국 관광청(TAT) 뉴스룸** — Phuket OneMap – A Convenient Guide to Getting Around by Public Bus · https://www.tatnews.org/2025/07/phuket-onemap-a-convenient-guide-to-getting-around-by-public-bus/ · 게시/기준 2025-07-11
     - 인용: 푸껫 스마트버스 공항↔라와이 운행 시간(08:15~23:30 / 06:45~19:30), 주요 정류장(수린·카말라·빠통·카론·카타·라와이), 편도 요금 50~170바트 안내

### 4. `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` — 후쿠오카·유후인 겨울 온천 2박 3일, 료칸의 밤과 유후인노모리 열차

- URL: https://dpick.net/articles/dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **오이타현 관광정보 공식 사이트(おんせん県おおいた)** — 由布院をアクティブに巡るおすすめ女子旅コース — 博多駅からD&S列車「ゆふいんの森」で由布院へ · https://www.visit-oita.jp/magazines/detail/591 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 하카타역에서 D&S 열차 '유후인노모리'를 타고 유후인역까지 약 2시간 10분, 유후인 대표 명소 긴린코 호수·유후시 관광안내소 안내
  2. **벳부지옥조합(別府地獄組合) 공식** — 別府地獄めぐり公式サイト — 7つの地獄(海地獄·血の池地獄·龍巻地獄·白池地獄·鬼石坊主地獄·鬼山地獄·かまど地獄) · http://www.beppu-jigoku.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 벳부 지옥순회(地獄めぐり)가 7개 지옥을 도는 관광 코스이며 해지옥(98도)·피의 못 지옥·용권지옥 등으로 구성된다는 공식 안내
  3. **다자이후텐만구(太宰府天満宮) 공식** — 太宰府天満宮｜全国天満宮総本宮 · https://www.dazaifutenmangu.or.jp/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 다자이후텐만구 공식 안내(전국 덴만구 총본궁, 참배·경내 정보)
  4. **일본 디지털청(Digital Agency) Visit Japan Web 공식** — Visit Japan Web | Digital Agency Services · https://services.digital.go.jp/en/visit-japan-web · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 입국심사·세관신고 정보를 미리 등록하고 2차원 코드로 제시하는 Visit Japan Web 공식 서비스 안내

### 5. `osaka-amazing-pass-guide-en` — Osaka Amazing Pass: How to Use It + One-Day Itinerary

- URL: https://dpick.net/en/articles/osaka-amazing-pass-guide · kind `travel` · 분야 **Travel** · 발행 `2026-12-20T15:10:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **스루토 간사이(SURUTTO KANSAI) 오사카 주유패스 공식** — 1day/2day | OSAKA AMAZING PASS · https://osaka-amazing-pass.com/en/howto_about_1day.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 1day ¥3,500·2day ¥5,000, 오사카 메트로·오사카 시영버스 등 무제한 승차와 약 40곳 관광시설 입장, 이용일 3:00~다음 날 2:59 유효
  2. **스루토 간사이(SURUTTO KANSAI) 오사카 주유패스 공식** — SURUTTO KANSAI【OSAKA AMAZING PASS】 — 공식 사이트 · https://osaka-amazing-pass.com/en/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오사카 주유패스 공식 안내(약 40개 관광지 입장, 전철·버스 승차 포함, 스마트폰 QR 방식)
  3. **오사카성 천수각(大阪城天守閣) 공식** — 大阪城天守閣 — 오사카성 천수각 공식 안내 · https://www.osakacastle.net/?lang=en · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오사카성 천수각 공식 운영 안내(오전 9시~오후 6시, 마지막 입장 17:30, 12/28~1/1 휴관)
  4. **아베노 하루카스(긴테쓰부동산) 공식** — Facility information | ABENO HARUKAS OBSERVATORY (Harukas 300) · https://www.abenoharukas-300.jp/en/observatory/guide.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 하루카스 300 전망대가 지상 약 300m 아베노 하루카스 58~60층에 있으며 60층에서 오사카 전경을 360도로 볼 수 있다는 공식 안내

### 6. `bangkok-trip-checklist-hotel-cruise-esim` — 방콕 여행 전 호텔·크루즈·eSIM 한 번에 준비하는 체크리스트

- URL: https://dpick.net/articles/bangkok-trip-checklist-hotel-cruise-esim · kind `travel` · 분야 **여행** · 발행 `2026-12-20T14:55:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **태국 왕실재산국 The Grand Palace 공식** — Practical Information | The Grand Palace — Dress Code·Opening Hours · https://www.royalgrandpalace.th/en/visit/practical-information · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 그랜드 팰리스 복장 규정(민소매·반바지·찢어진 바지 등 불가)과 개방시간(매일 8:30~15:30) 공식 안내
  2. **태국 왕실재산국 The Grand Palace 공식** — 4 Ways to sell tickets | The Grand Palace — 500 Baht for Foreigners · https://www.royalgrandpalace.th/en/buy-ticket · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외국인 입장권 500바트에 그랜드 팰리스·왓 프라깨우(에메랄드 사원)·퀸 시리킷 직물박물관 관람이 포함된다는 공식 안내
  3. **Chao Phraya Princess(Tristar Floating Restaurant) 공식** — Chao Phraya Princess Dinner Cruise Thailand — Bangkok Cruise · https://www.chaophrayaprincess.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 짜오프라야 프린세스 디너 크루즈 공식 안내(짜오프라야강 야경 크루즈, 라이브 음악·국제 뷔페·커피·차·생수 포함)
  4. **Airalo 공식** — Thailand eSIM — Airalo 공식 상품 페이지 · https://www.airalo.com/thailand-esim · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 태국 eSIM 공식 상품 페이지(7일 등 기간별 요금제 판매 확인 — 기사 참고가는 2026-12-20 기준으로 결제 시점에 달라질 수 있음)

### 7. `bangkok-hotel-chaophraya-dinner-cruise-en` — Bangkok Hotel Deals & Chao Phraya Princess Dinner Cruise: A One-Day Plan

- URL: https://dpick.net/en/articles/bangkok-hotel-chaophraya-dinner-cruise · kind `travel` · 분야 **Travel** · 발행 `2026-12-20T15:05:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **태국 왕실재산국 The Grand Palace 공식** — Practical Information | The Grand Palace — Dress Code·Opening Hours · https://www.royalgrandpalace.th/en/visit/practical-information · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 그랜드 팰리스 복장 규정(민소매·반바지·찢어진 바지 등 불가)과 개방시간(매일 8:30~15:30) 공식 안내
  2. **태국 왕실재산국 The Grand Palace 공식** — 4 Ways to sell tickets | The Grand Palace — 500 Baht for Foreigners · https://www.royalgrandpalace.th/en/buy-ticket · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외국인 입장권 500바트에 그랜드 팰리스·왓 프라깨우(에메랄드 사원)·퀸 시리킷 직물박물관 관람이 포함된다는 공식 안내
  3. **Chao Phraya Princess(Tristar Floating Restaurant) 공식** — Chao Phraya Princess Dinner Cruise Thailand — Bangkok Cruise · https://www.chaophrayaprincess.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 짜오프라야 프린세스 디너 크루즈 공식 안내(짜오프라야강 야경 크루즈, 라이브 음악·국제 뷔페·커피·차·생수 포함)
  4. **Airalo 공식** — Thailand eSIM — Airalo 공식 상품 페이지 · https://www.airalo.com/thailand-esim · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 태국 eSIM 공식 상품 페이지(7일 등 기간별 요금제 판매 확인 — 기사 참고가는 2026-12-20 기준으로 결제 시점에 달라질 수 있음)

### 8. `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3` — 비타민C 1,000mg·비타민D3 5,000IU — 아이허브 Gold C 240정과 D3 90소프트젤 함량·복용 주의사항

- URL: https://dpick.net/articles/dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3 · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:40:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Vitamin C — Health Professional Fact Sheet · https://ods.od.nih.gov/factsheets/VitaminC-HealthProfessional/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 비타민C 성인 상한섭취량(Tolerable Upper Intake) 2,000mg/일 및 고함량 섭취 시 위장장애·설사 등 주의 안내
  2. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Vitamin D — Health Professional Fact Sheet · https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 비타민D 성인 권장섭취량 600IU(19~70세)·800IU(71세 이상), 9세 이상 상한섭취량 4,000IU/일 기준
  3. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Vitamin D — Consumer (일반인용 안내) · https://ods.od.nih.gov/factsheets/VitaminD-Consumer/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 비타민D 권장량(600~800IU)·상한(4,000IU)과 지용성으로 음식과 함께 복용한다는 일반인용 안내

### 9. `dpick-iherb-20261220-02-omega3-retg-eye-lutein` — rTG 오메가3 1,055mg·루테인 20mg·지아잔틴 4mg — Sports Research 오메가3와 Doctor's Best 루테인 함량 비교

- URL: https://dpick.net/articles/dpick-iherb-20261220-02-omega3-retg-eye-lutein · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:45:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Doctor's Best 공식** — Doctor's Best Lutein with Lutemax 2020, 20 mg, 60 Softgels · https://doctorsbest.com/products/doctor-s-best-lutein-lutemax-2020-60-softgels-63505 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 루테인 20mg·지아잔틴 4mg(금잔화꽃 추출물 Lutemax 2020), 1일 1소프트젤 식사 유무 관계없이 복용이라는 제품 라벨 정보
  2. **Lutemax(OmniActive) 공식** — Lutein and Zeaxanthin for Healthy Eyes and Brain | Lutemax · https://www.lutemax.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: Lutemax 2020 원료(금잔화꽃 유래 루테인·지아잔틴) 공식 소개
  3. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Omega-3 Fatty Acids — Health Professional Fact Sheet · https://ods.od.nih.gov/factsheets/Omega3FattyAcids-HealthProfessional/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오메가3(EPA·DHA) 정의·급원 및 항응고제·항혈소판제 복용 시 주의 등 전문가용 팩트시트
  4. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Omega-3 Fatty Acids — Consumer (일반인용 안내) · https://ods.od.nih.gov/factsheets/Omega3FattyAcids-Consumer/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오메가3(EPA·DHA) 일반인용 안내 — 생선 알레르기, 항응고제·수술 전 전문가 상담 권고

### 10. `dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex` — 마그네슘 1정 100mg·비타민B군 8종 — Doctor's Best 마그네슘 240정과 Thorne Basic B 60캡슐 복용량·주의사항

- URL: https://dpick.net/articles/dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T14:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:22 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Doctor's Best 공식** — Doctor's Best High Absorption Magnesium (Lysinate Glycinate, Albion TRAACS), 100 mg · https://doctorsbest.com/products/doctor-s-best-high-absorption-magnesium-lysinate-glycinate-chelated-albion-traacs-120-tablets-100-mg-per-tablet-15 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 마그네슘 리시네이트 글리시네이트(Albion TRAACS 킬레이트), 1회 2정 마그네슘 200mg, 2정을 1일 2회 복용 안내, 다른 형태보다 최대 6배 흡수 문구
  2. **Thorne 공식** — Basic B Complex — Thorne 공식 제품 페이지 · https://www.thorne.com/products/basic-b-complex · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 활성형 비타민B군 8종과 콜린을 1캡슐에 담은 Basic B Complex 공식 제품 안내
  3. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Magnesium — Health Professional Fact Sheet · https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 성인 보충제 마그네슘 상한섭취량(Tolerable Upper Intake) 350mg/일 및 과량 섭취 시 설사·복부 불편감 안내

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | html | 일치 | 115,683B | 정동진> 여행지 :대한민국 구석구석 | https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=68d7389a-8893-413d-97ce-c0862b0ff673 |
| 2 | 200 | html | 일치 | 140,323B | 2027 정동진 해돋이 명소 총정리 :: 일출시간, 해맞이 행사, 주요 프로그램, 주차장 꿀팁까지> 여행기사 | https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=30cfc5ef-2ce4-40f7-8d17-b5ea3e690225 |
| 3 | 200 | html | 일치 | 147,734B | 강릉 버스정보시스템 | https://bis.gn.go.kr/schedule |
| 4 | 200 | html | 일치 | 106,573B | 홍보센터>홍보>보도자료 - 한국철도공사 | https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&integrDeptCode=&key=911&nttNo=7755&pageIndex=6&searchCnd=CN&searchCtgry=&searchKrwd=%EC%82%B0%EC%B2%9C |
| 5 | 200 | html | 일치 | 71,125B | Nha Trang / Vietnam Tourism | https://vietnam.travel/place-to-go/south-central-coast-central-highlands/nha-trang/ |
| 6 | 200 | html | 일치 | 77,819B | 7 reasons to visit Nha Trang / Vietnam Tourism | https://vietnam.travel/node/563 |
| 7 | 200 | html | 일치 | 586,805B | Route 18 Cam Ranh Airport – Nha Trang City Center - Dat Moi  | https://dulichso.khanhhoa.gov.vn/en/article/route-18-cam-ranh-airport-nha-trang-city-center-dat-moi-bus-b9c |
| 8 | 200 | html | 일치 | 720,408B | Vietnam Airlines / Cam Ranh Airport - Latest information and | https://www.vietnamairlines.com/vn/en/plan-book/travel/travel-guide/san-bay-cam-ranh |
| 9 | 200 | pdf | 일치 | 2,891,555B | PDF 96쪽 | https://ubonmet.tmd.go.th/files/MetInfo/climate_normal.pdf |
| 10 | 200 | html | 일치 | 38,257B | Smart Bus | https://phuket.airportthai.co.th/service/transportation/detail/1175 |
| 11 | 200 | html | 일치 | 59,433B | Phuket Smart Bus Timetable — Airport ⇄ Patong ⇄ Rawai / PKSB | https://www.phuketsmartbus.com/timetable |
| 12 | 200 | html | 일치 | 212,641B | Phuket OneMap – A Convenient Guide to Getting Around by Publ | https://www.tatnews.org/2025/07/phuket-onemap-a-convenient-guide-to-getting-around-by-public-bus/ |
| 13 | 200 | html | 일치 | 24,623B | 由布院をアクティブに巡るおすすめ女子旅コース｜旅ライターが行く！ 『五感温泉で楽しむ大分の温泉〜視覚編〜』 / 日本一の | https://www.visit-oita.jp/magazines/detail/591 |
| 14 | 200 | html | 일치 | 34,995B | 別府地獄めぐり公式サイト(別府地獄組合) | http://www.beppu-jigoku.com/ |
| 15 | 200 | html | 일치 | 64,172B | 太宰府天満宮｜全国天満宮総本宮 | https://www.dazaifutenmangu.or.jp/ |
| 16 | 200 | html | 일치 | 24,491B | Visit Japan Web / Digital Agency Services | https://services.digital.go.jp/en/visit-japan-web |
| 17 | 200 | html | 일치 | 18,671B | 1day/2day / 【OSAKA AMAZING PASS】 | https://osaka-amazing-pass.com/en/howto_about_1day.html |
| 18 | 200 | html | 일치 | 17,222B | Allows you entry into approximately 40 sightseeing spots! Al | https://osaka-amazing-pass.com/en/ |
| 19 | 200 | html | 일치 | 14,139B | 大阪城天守閣 | https://www.osakacastle.net/?lang=en |
| 20 | 200 | html | 일치 | 41,725B | Facility information / ABENO HARUKAS OBSERVATORY / ABENO HAR | https://www.abenoharukas-300.jp/en/observatory/guide.html |
| 21 | 200 | html | 일치 | 84,750B | Practical Information / The Grand Palace | https://www.royalgrandpalace.th/en/visit/practical-information |
| 22 | 200 | html | 일치 | 77,636B | 4 Ways to sell tickets / The Grand Palace | https://www.royalgrandpalace.th/en/buy-ticket |
| 23 | 200 | html | 일치 | 39,443B | Chao Phraya Princess Dinner Cruise Thailand - Bangkok Cruise | https://www.chaophrayaprincess.com/ |
| 24 | 200 | html | 일치 | 663,654B | Thailand eSIM, from $4.00 USD / World’s first eSIM store · A | https://www.airalo.com/thailand-esim |
| 25 | 200 | html | 일치 | 314,736B | Vitamin C - Health Professional Fact Sheet | https://ods.od.nih.gov/factsheets/VitaminC-HealthProfessional/ |
| 26 | 200 | html | 일치 | 470,461B | Vitamin D - Health Professional Fact Sheet | https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/ |
| 27 | 200 | html | 일치 | 155,896B | Vitamin D - Consumer | https://ods.od.nih.gov/factsheets/VitaminD-Consumer/ |
| 28 | 200 | html | 일치 | 325,025B | Doctor's Best Lutein with Lutemax 2020, 20 mg, 60 Softgels | https://doctorsbest.com/products/doctor-s-best-lutein-lutemax-2020-60-softgels-63505 |
| 29 | 200 | html | 일치 | 58,346B | Lutein and Zeaxanthin for Healthy Eyes and Brain / Lutemax | https://www.lutemax.com/ |
| 30 | 200 | html | 일치 | 481,694B | Omega-3 Fatty Acids - Health Professional Fact Sheet | https://ods.od.nih.gov/factsheets/Omega3FattyAcids-HealthProfessional/ |
| 31 | 200 | html | 일치 | 143,204B | Omega-3 Fatty Acids - Consumer | https://ods.od.nih.gov/factsheets/Omega3FattyAcids-Consumer/ |
| 32 | 200 | html | 일치 | 327,814B | Doctor's Best High Absorption Magnesium, 100 mg, 120 Tablets | https://doctorsbest.com/products/doctor-s-best-high-absorption-magnesium-lysinate-glycinate-chelated-albion-traacs-120-tablets-100-mg-per-tablet-15 |
| 33 | 200 | html | 일치 | 449,077B | Supplements / Thorne | https://www.thorne.com/products/basic-b-complex |
| 34 | 200 | html | 일치 | 258,470B | Magnesium - Health Professional Fact Sheet | https://ods.od.nih.gov/factsheets/Magnesium-HealthProfessional/ |

검증 시각 2026-12-31 19:22 KST · 34/34 HTTP 200 · 34/34 키워드 일치 · 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `bis.gn.go.kr`, `doctorsbest.com`, `dulichso.khanhhoa.gov.vn`, `info.korail.com`, `korean.visitkorea.or.kr`, `ods.od.nih.gov`, `osaka-amazing-pass.com`, `phuket.airportthai.co.th`, `services.digital.go.jp`, `ubonmet.tmd.go.th`, `vietnam.travel`, `www.abenoharukas-300.jp`, `www.airalo.com`, `www.beppu-jigoku.com`, `www.chaophrayaprincess.com`, `www.dazaifutenmangu.or.jp`, `www.lutemax.com`, `www.osakacastle.net`, `www.phuketsmartbus.com`, `www.royalgrandpalace.th`, `www.tatnews.org`, `www.thorne.com`, `www.vietnamairlines.com`, `www.visit-oita.jp` — 한국 공공기관·지자체, 공공 관광·철도·기관, 기업·시설 공식 페이지, 해외 공공·공식 기관만 포함.
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 선정 기사에는 현재 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 패치에서는 건드리지 않음).

## 참고(판단 기록)

- **강릉 겨울바다(`dpick-agoda-winter-20261221-01`)**: 한국관광공사 정동진 여행지·2027 정동진 해돋이 기사, 강릉시 버스정보시스템 배차시간표(112·113번), 코레일 보도자료(KTX-이음 강릉선)를 부착했다. KTX-이음 일반실 운임 2.6만~2.7만 원·소요 1시간 50분~2시간 10분 등 개별 운임·시각 수치는 실시간 예매 페이지에서만 확인돼 출처 문구에 넣지 않았다.
- **나트랑(`dpick-agoda-winter-20261221-05`)**: 베트남 국가관광청의 나트랑 페이지(우기 9~12월, 베스트 시즌 1~8월, 깜란공항 약 30km)와 ‘7 reasons’ 기사(쩐푸 7km 해변·포나가르 탑·머드 배스), 카인호아성 디지털 관광 플랫폼의 18번 공항버스 안내(50,000동·50~60분), 베트남항공 깜란공항 가이드(35km·택시 250,000~350,000동·18번 버스)를 부착했다. 기상수문청 평년값(12월 224mm·1월 54mm·2월 13mm)은 공개 페이지에서 해당 수치를 직접 확인하지 못해 출처로 넣지 않았다.
- **푸껫(`dpick-agoda-winter-20261221-06`)**: 태국 기상청 1991~2020 평년값 PDF(푸껫 48564: 1월 평균 최고 33.0℃·강수 49.9mm·5.6일, 2월 24.0mm·3.4일), AOT 푸껫국제공항 스마트버스 안내(100바트·노선), Phuket Smart Bus 공식 시간표, 태국 관광청 뉴스룸(08:15~23:30 / 06:45~19:30·정류장·요금)을 부착했다. 태국 관광청 지역 페이지(tourismthailand.org)는 HTTP 403으로 차단돼 사용하지 못했다.
- **후쿠오카·유후인(`dpick-travel-batch2-20261220-03`)**: 오이타현 관광 공식 사이트의 유후인 코스 기사(하카타~유후인 유후인노모리 약 2시간 10분·긴린코 호수), 벳부지옥조합 공식(지옥순회 7개 지옥), 다자이후텐만구 공식, 일본 디지털청 Visit Japan Web 공식 페이지를 부착했다. JR큐슈 공식 페이지는 HTTP 403으로 차단돼 사용하지 못했고, 후쿠오카 지하철 패스 요금은 공식 페이지에서 확인되지 않아 인용 범위에서 뺐다.
- **오사카 주유패스 EN(`osaka-amazing-pass-guide-en`)**: 오사카 주유패스 공식 1day/2day 안내(1day ¥3,500·2day ¥5,000, 오사카 메트로 등 무제한, 약 40곳, 3:00~다음 날 2:59 유효), 공식 홈, 오사카성 천수각 공식(9:00~18:00·마지막 입장 17:30), 아베노 하루카스 공식(58~60층·약 300m)을 부착했다. 기사의 Klook 참고가(USD 20.30)는 공식 판매가(¥3,500)와 차이가 있어 공식 요금만 인용했다.
- **방콕 2편(`bangkok-trip-checklist-hotel-cruise-esim`·`bangkok-hotel-chaophraya-dinner-cruise-en`)**: 같은 1차 출처 4건(태국 왕실재산국 Grand Palace 복장 규정·개방시간, 외국인 입장권 500바트·왓 프라깨우 포함, Chao Phraya Princess 공식, Airalo 태국 eSIM 공식)을 공유한다. Airalo 정적 페이지에서는 7일권 등 기간제 상품만 확인되고 기사의 5GB·USD 7.00 수치는 결제 시점 변동가라 인용 범위에 넣지 않았다.
- **아이허브 3편(`dpick-iherb-20261220-01`·`02`·`05`)**: iHerb 제품 페이지(61865·70316·63505 등)와 Sports Research 공식 페이지는 각각 HTTP 403(Cloudflare)·429(Vercel 보안 검사)로 차단돼 사용하지 못했다. 대신 미국 NIH ODS 공식 팩트시트(비타민C 2,000mg 상한, 비타민D 4,000IU 상한·600/800IU 권장, 오메가3 EPA·DHA, 마그네슘 350mg 상한)와 제조사 공식 페이지(Doctor’s Best 루테인 20mg·지아잔틴 4mg, Doctor’s Best 마그네슘 리시네이트 글리시네이트 1정 100mg·2정 200mg, Thorne Basic B Complex 8종 B군+콜린, Lutemax 2020 원료)로 검증했다. 기사의 할인가·리뷰 수·평점은 2026-12-20 아이허브 기준 변동 수치라 출처로 확인하지 않았다.
- **한계**: 상시 안내·공식 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·일정·요금·제도를 뒷받침하는 1차 공공·공식 출처만 수록했다.

