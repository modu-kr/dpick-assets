# 디픽넷 출처(sources) 없는 P2 기사 1차 공식 출처 보강 팩 (2026-12-31)

- **패치 파일**: `data/dpick-missing-sources-p2-batch1-20261231.json` (schema `dpick-patch/missing-sources-p2-pack-v1`, kind `missing-sources-p2-batch1`), 이 문서(`data/dpick-missing-sources-p2-batch1-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-31T08:31:39Z` · 기사 **447편** · SHA-256 `a98571689d5c1bb4…`
- **검증 시각**: 2026-12-31 19:00 KST · 출처 URL **39/39 HTTP 200** · 페이지 키워드 **39/39 일치**
- **상태**: 스테이징 산출물 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P2 83건 중 이미 라이브에 sources 가 채워진 24건(thin-expand 적용분)과 thin-expand 11차 중복 1건을 뺀 58건에서 **10건(issue 5 · travel 5)**에 공식 출처 **39건**을 부착. P1 팩 1~4차·thin-expand 1~11차와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261220-02` | IT·AI | issue | 2026-12-20 | 1,006자 | **4** | 4/4 |
| 2 | `dpick-issue-20261220-04` | 트렌드·연말결산 | issue | 2026-12-20 | 1,148자 | **3** | 3/3 |
| 3 | `dpick-issue-20261220-06` | 글로벌 테크 | issue | 2026-12-20 | 1,055자 | **4** | 4/4 |
| 4 | `dpick-issue-20261220-08` | 미식·겨울 제철 | issue | 2026-12-20 | 1,032자 | **4** | 4/4 |
| 5 | `dpick-issue-20261222-10` | 공연·라이프스타일 | issue | 2026-12-22 | 977자 | **4** | 4/4 |
| 6 | `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim` | 여행 | travel | 2026-12-20 | 1,532자 | **4** | 4/4 |
| 7 | `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan` | 여행 | travel | 2026-12-20 | 1,496자 | **4** | 4/4 |
| 8 | `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour` | 여행 | travel | 2026-12-20 | 1,531자 | **4** | 4/4 |
| 9 | `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli` | 여행 | travel | 2026-12-20 | 1,461자 | **4** | 4/4 |
| 10 | `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong` | 여행 | travel | 2026-12-20 | 1,331자 | **4** | 4/4 |

합계: 기사 10편(issue 5 · travel 5, 전부 ko) · 1차 출처 **39건**(고유 URL 39개) · 전 URL HTTP 200 · 키워드 일치 39/39.

## 선정 기준과 제외

- 모집단: `data/dpick-missing-sources-triage-20261231.json`(commit `6ab7c9f3`) P2-공식 판매처·기관 확인 필요 83건(issue 23 · shop 31 · travel 29).
- 이미 라이브에 sources 가 채워진 P2 24건(thin-expand 배치 적용분)은 제외.
- 남은 P2 59건(issue 12 · shop 23 · travel 24) 중 thin-expand 11차가 다룬 `dpick-issue-20261220-07` 1건을 중복으로 제외 → 선정 가능 58건.
- 선정 10건은 모두 라이브 `sources` 0건·`checkedAtKst` 없음, P2, index(한국어 사이트맵 포함) 상태임을 확인했다.
- 제외(1차 P1 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(2차 P1 팩 `43ee0a1f` 선점 8건): `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger`, `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle`, `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater`, `dpick-finance-tips-20261220-01-yearend-card-rent-medical`, `dpick-finance-tips-20261220-02-isa-2026-2027`, `dpick-finance-tips-20261220-04-severance-irp`, `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed`
- 제외(3차 P1 팩 `7cd2d560` 선점 10건): `korea-net-salary-severance-calculator-2026`, `korea-net-salary-severance-calculator-2026-en`, `korea-net-salary-severance-calculator-2026-th`, `korea-online-shopping-foreigner-checklist`, `korea-online-shopping-foreigner-checklist-en`, `korea-online-shopping-foreigner-checklist-th`, `korea-severance-pay-minimum-wage-calculator-en`, `korea-severance-pay-minimum-wage-calculator-th`, `korea-housing-acquisition-tax-calculator-en`, `korea-housing-acquisition-tax-calculator-th`
- 제외(4차 P1 팩 `bc232c906c` 선점 7건): `dpick-issue-20261220-03`, `dpick-issue-20261220-09`, `dpick-issue-20261223-02`, `dpick-issue-20261223-05`, `dpick-original-20261220-winter-car-care`, `dpick-finance-tips-20261220-03-deposit-100m-split`, `dpick-original-20261221-lunch-tip`
- 짧은 기사 보강(thin-expand) 배치 1~11차 기사 id 51건과 대조해 선정 10건은 **중복 0건**.

### curl HTTP 200·키워드 검증에서 빠진 후보(참고)

- `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim` · K-ETA (법무부) — K-ETA 공식 누리집(www.k-eta.go.kr)은 자바스크립트 셸(약 354바이트)만 반환해 curl 본문 키워드 검증이 불가능했다. 본문의 K-ETA 안내는 일반 안내문이라 출처에서 제외했다.
- `dpick-issue-20261220-04` · 네이버 블로그 PC 주소(blog.naver.com/naver_search/224520164666) — PC 블로그 URL은 본문이 프레임으로 로드되어 curl 본문에 키워드가 없었다. 같은 글의 본문이 그대로 내려오는 PostView.naver 주소로 검증해 사용했다.
- `dpick-issue-20261220-08` · 노량진수산시장 경락시세(수협노량진수산) — 경락시세는 시장 공시 화면의 실시간 조회값이라 고정 URL·키워드로 재현 검증되지 않아 출처에 넣지 않았다. 기사 수치는 수산물안전정보서비스·해양수산부 보도자료 등 공공 1차 출처로 대응할 수 있는 부분만 부착했다.
- `dpick-issue-20261220-08` · 네이버 데이터랩·썸트렌드 — 민간 플랫폼의 동적 조회값(검색량 추이·언급량)이라 정적 URL 키워드 검증이 되지 않아 출처로 넣지 않았다.

## 기사별 출처 보강안

### 1. `dpick-issue-20261220-02` — '990g' 노트북부터 옷 케어 가전까지…CES 2027 달군 초경량·온디바이스 경쟁

- URL: https://dpick.net/articles/dpick-issue-20261220-02 · kind `issue` · 분야 **IT·AI** · 발행 `2026-12-20T08:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **LG전자** — 보도자료 — 2027년형 ‘LG 그램 프로’ 공개 (무게 990g·엑사원 3.5 온디바이스 AI) · https://www.lg.co.kr/media/release/30910 · 게시/기준 2026-12-20
     - 인용: 2027년형 LG 그램 프로(16Z99V) 16형 40.6cm·990g, 전작(16Z90U·1,199g) 대비 200g 넘게 경량화, 에어로카본 비강성 4배 이상, 71.34Wh·최대 26시간, 엑사원 3.5 기반 AI 그램 챗·AI 그램 노트, WQXGA+(2880x1800) OLED, 내년 1월 5일부터 국내 순차 출시
  2. **LG전자 뉴스룸** — “대화면 16형 노트북 무게 1kg 미만으로 더 가벼워져” LG전자, 2027년형 ‘LG 그램 프로’ 공개 · https://www.lge.co.kr/story/newsroom/236268 · 게시/기준 2026-12-20
     - 인용: CES 2027 공개, 16형 990g·에어로카본·71.34Wh 배터리, 엑사원 3.5 기반 온디바이스 AI(음성 인식·회의 요약), 코어 Ultra 시리즈3, 안티글레어 OLED
  3. **Samsung Newsroom (U.K.)** — Samsung To Unveil New Bespoke AI Appliances Designed To Make Better Use of Space and Time at CES 2027 · https://news.samsung.com/uk/samsung-to-unveil-new-bespoke-ai-appliances-designed-to-make-better-use-of-space-and-time-at-ces-2027 · 게시/기준 2026-12-23
     - 인용: 2027년형 Bespoke AI Laundry Combo — 전용 세제를 쓰는 Home Wet Cleaning(울 니트·리넨 손상 최소화)과 Outdoor Water-Repellent Care(아웃도어 의류 발수 성능 복원) 특화 코스, CES 2027(1월 5~7일) 전시
  4. **CES (Consumer Technology Association)** — Dates and Hours — CES 2027 (January 6-9, Las Vegas) · https://www.ces.tech/plan-your-visit/dates-and-hours/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: CES 2027 본 행사 1월 6~9일(라스베이거스), 미디어데이 1월 4~5일 — 본문 “내년 1월 6~9일 미국 라스베이거스 CES 2027” 일정 확인

### 2. `dpick-issue-20261220-04` — '코스피' 검색 5배, '나에게 선물' 26.7%↑…네이버·카카오 결산에 담긴 2026

- URL: https://dpick.net/articles/dpick-issue-20261220-04 · kind `issue` · 분야 **트렌드·연말결산** · 발행 `2026-12-20T12:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **네이버 검색 공식 블로그** — 2026년 네이버 검색어 연말 결산을 공개합니다 · https://blog.naver.com/PostView.naver?blogId=naver_search&logNo=224520164666 · 게시/기준 2026-12-18
     - 인용: 2026년 1월 1일~11월 30일 모바일·PC 통합 검색 데이터 — 경제·사회·생활 급증 검색어 1위 ‘코스피 지수’(5배 이상), 월별 최다 검색어 11개 중 영화·드라마 7개(63.6%), 식품 ‘두쫀쿠’ 최다·급증 검색어 1위
  2. **카카오** — “선물은 넓어지고, 취향은 깊어지다” 카카오톡 선물하기, 2026년 선물 트렌드 공개 (보도자료) · https://www.kakaocorp.com/page/detail/12233 · 게시/기준 2026-12-18
     - 인용: 2026년 1월 1일~12월 15일 선물하기 데이터 — 하루 평균 약 53만 건, 9,080여 개 브랜드·약 65만 종 상품, ‘나에게 선물’ 결제 약 2,850만 건(26.7% 증가)·상품 약 4,100만 개(27.7% 증가), 배송상품 브랜드 거래액 1위 입생로랑 뷰티
  3. **구글코리아 블로그** — 검색어로 돌아본 2026년: 더 나은 내일을 고민하고, 오늘의 즐거움을 발견하며 채워간 일상 (2026 올해의 검색어) · https://blog.google/intl/ko-kr/products/explore-get-answers/year-in-search-2026-kr/ · 게시/기준 2026-12-09
     - 인용: 구글 ‘2026 올해의 검색어’ — 전체 1위 ‘제미나이’, ‘2026 FIFA 월드컵’ 2위, ‘민생 지원금’ 상위 — 본문 “구글코리아 올해의 검색어 종합 1위 제미나이·2위 월드컵·3위 민생지원금” 확인

### 3. `dpick-issue-20261220-06` — 안경으로 말 걸고, 화면으로 눈 맞추고…'AI 디바이스' 전쟁이 시작됐다

- URL: https://dpick.net/articles/dpick-issue-20261220-06 · kind `issue` · 분야 **글로벌 테크** · 발행 `2026-12-20T14:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Meta AI Glasses Help Center** — How to use Muse on your AI glasses (Beta) · https://www.meta.com/help/ai-glasses/1391796469223757/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 미국(일리노이·텍사스 제외) 18세 이상 영어 사용자 대상 베타, 안경에서 부르는 이름(custom name) 지정, Meta AI 앱·Muse 앱 필요, 일부 기능(라이브 AI 등) 미지원 — 본문 “미국서 뮤즈 베타, 직접 정한 이름으로 호출” 확인
  2. **구글코리아 블로그** — 늘 한발 앞서 움직이는 새로운 ‘제미나이 에이전트’를 만나보세요 · https://blog.google/intl/ko-kr/company-news/technology/new-gemini-agent-kr/ · 게시/기준 2026-12-14
     - 인용: 미국·한국·캐나다·호주에서 무료 출시, ‘에이전트’ 탭 하나에서 질문·계획·백그라운드 작업을 이어가는 방식, 아침 요약·미납 청구서·임박한 메일 알림, 승인 후 결제·메시지 전송, 클라우드 격리 가상머신 실행, 내년 초 확대 — 본문 확인
  3. **Amazon** — Echo Show 16 is now shipping: How to set up and use it · https://www.aboutamazon.com/news/devices/echo-show-16-setup-features · 게시/기준 2026-12-16
     - 인용: 2026년 12월 16일 출하 시작, 가격 499.99달러(나노매트 569.99달러), 에코 쇼 15보다 약 40% 얇은 알루미늄 프레임, 가족 일정 관리·스마트홈 대시보드·포토프레임, Alexa+ 복합 요청 처리
  4. **Amazon** — Amazon introduces the all-new Echo Show 16—our most advanced, versatile smart display yet · https://www.aboutamazon.com/news/devices/echo-show-16-smart-display · 게시/기준 2026-10-28
     - 인용: 16인치 화면·Screen Styles(가족 정리함·스마트홈 대시보드·디지털 포토프레임)·표준 499.99달러·나노매트 569.99달러 (2026-12-16 출하 업데이트)

### 4. `dpick-issue-20261220-08` — '금방어' 된 겨울 대방어…1년 새 2배 넘게 뛴 까닭

- URL: https://dpick.net/articles/dpick-issue-20261220-08 · kind `issue` · 분야 **미식·겨울 제철** · 발행 `2026-12-20T16:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **수산물안전정보서비스(국립수산물품질관리원)** — 12월 수산물소개 — 방어 · https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=34360 · 게시/기준 2023-12-01
     - 인용: 12월 제철 수산물 ‘방어’ — 12월부터 1월까지 가장 맛이 좋고, 크기가 큰 대방어는 부위별 맛이 달라 비교하며 먹는 겨울 대표 횟감
  2. **수산물안전정보서비스(국립수산물품질관리원)** — 01월 수산물소개 — 클수록 맛있는 생선 ‘방어’ · https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=32241 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 방어 제철 11월~2월(산란기 2~6월), 10kg에 가까운 큰 방어를 ‘대방어’로 부르고 부위별 맛 차이가 큰 어종이라는 설명
  3. **해양수산부** — 평년보다 1℃ 높은 올여름 바다, 역대 최대 장비 보급으로 어가 피해 막는다 — 2026년 고수온·적조 종합대책 (보도자료) · https://www.mof.go.kr/doc/ko/selectDoc.do?bbsSeq=10&docSeq=66838&menuSeq=971 · 게시/기준 2026-06-02
     - 인용: 고수온(수온 28℃ 이상)·적조 정의, 작년 역대 최장기간(85일) 고수온, 고수온 특보·양식장 폐사 대응 — 본문 “고수온 특보 기간 2025년 85일” 확인
  4. **해양수산부** — 해수부 기후 위기를 넘어 해양수산의 새로운 성장 기회를 연다 — 제5차 해양수산 부문 기후변화대응 종합계획(2027~2030) (보도자료) · https://www.mof.go.kr/doc/ko/selectDoc.do?bbsSeq=10&docSeq=70093&menuSeq=971 · 게시/기준 2026-12-28
     - 인용: 최근 58년(1968~2025년) 우리나라 연근해 표층 수온 상승 폭이 전 지구 평균의 두 배를 넘어섬 — 본문 “1968~2025년 한반도 주변 바다 수온 1.6도 상승, 세계 평균의 두 배” 배경

### 5. `dpick-issue-20261222-10` — '어른용'부터 '40주년'까지 골라 보는 호두까기인형…연말 제야음악회·송년 무대 매진 행렬

- URL: https://dpick.net/articles/dpick-issue-20261222-10 · kind `issue` · 분야 **공연·라이프스타일** · 발행 `2026-12-22T09:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국립발레단** — 공연 — 호두까기인형 The Nutcracker (2026.12.11~12.27 예술의전당 오페라극장) · http://www.korean-national-ballet.kr/ko/performance/view?id=1476 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 국립발레단 호두까기인형 12월 11~27일 예술의전당 오페라극장, 안무 유리 그리고로비치, 국립심포니오케스트라 연주, R석 120,000원·S석 100,000원 — 본문 “국립발레단 그리고로비치 판본·27일까지·R석 12만 원” 확인
  2. **예술의전당** — 2026 예술의전당 & 국립발레단 〈호두까기인형〉 상세 정보 · https://www.sac.or.kr/site/main/show/show_view?SN=86292 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 2000년부터 매년 겨울 공연한 스테디셀러, 볼쇼이발레단을 33년 이끈 유리 그리고로비치 버전, 120분(1막 50분·휴식 20분·2막 50분), 48개월 이상 관람
  3. **서울관광재단 VisitSeoul** — 2026 유니버설발레단 〈호두까기인형〉 (서울 공식 관광정보) · https://korean.visitseoul.net/exhibition/2026UniversalBallet/KOPmmmuu3 · 게시/기준 2026-11-30
     - 인용: 유니버설발레단 호두까기인형 2026년 12월 17~30일 세종문화회관 대극장 — 본문 “유니버설발레단 17~30일 세종문화회관” 확인
  4. **문화포털(문화체육관광부)** — 한눈에 보는 문화정보 — 2026 유니버설발레단 〈호두까기인형〉 · https://culture.go.kr/portal/cltInfo/oneCltInfo/oneCltInfoView.do?menuNo=200010&pblprfrSn=411761 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 공연 기간 2026-12-17~12-30, 세종대극장, VIP석 140,000원·R석 120,000원·S석 90,000원·A석 60,000원·B석 30,000원, 소요시간 2시간

### 6. `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim` — 서울 겨울 호캉스 1박 2일, 명동·홍대 야경과 공항철도 AREX로 이어지는 코스

- URL: https://dpick.net/articles/dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **공항철도(AREX)** — 직통열차 소개 — 노선·소요시간·운임 · https://www.airportrailroad.com/train/express/introduce · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 서울역~인천공항1터미널 43분·2터미널 51분, 어른 13,000원(정상운임 18,500원·19,100원), 일반열차 홍대입구 정차 — 본문 AREX 직통 43분·51분·13,000원·18,500원·홍대입구 확인
  2. **서울관광재단 VisitSeoul** — 공항에서 시내로 — 공항철도(AREX) · https://korean.visitseoul.net/airport-to-seoul/643 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 직통열차 43분·성인 13,000원, 일반열차 59분·교통카드 4,750원, 홍대 등 환승 정차 — 본문 “일반열차 59분·4,750원·홍대입구” 확인
  3. **서울관광재단 VisitSeoul** — 서울스카이 (서울 공식 관광정보) · https://korean.visitseoul.net/attractions/SeoulSky/KOPowtoyc · 게시/기준 2023-07-11
     - 인용: 서울스카이 운영시간 일~목 10:30~22:00·금~토 10:30~23:00, 어른 33,000원, 잠실 롯데월드타워 117~123층 — 본문 “서울스카이 전망대” 확인
  4. **한국관광공사 대한민국 구석구석** — 서울여행, 반짝이는 겨울 야경 명소 4 (야간관광 밤밤곡곡) · https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=7e1a9ea2-4016-417c-a1cf-191eca279a39 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 남산 서울타워·서울로 7017 등 서울 도심 겨울 야경 명소 — 본문 “남산 N서울타워·서울 야경” 동선 근거

### 7. `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan` — 제주 겨울 2박 3일, 감귤밭 햇살과 한라산 설경을 담는 코스

- URL: https://dpick.net/articles/dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:10:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한라산탐방예약시스템(제주특별자치도)** — 한라산국립공원 등산허용 안내 — 입산·하산 제한시간 · https://visithalla.jeju.go.kr/contents/contents.do?id=49&language=koKR · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 동절기 입산 마감 어리목·영실 12:00, 성판악·관음사 11:30, 돈내코 10:00, 하산 마감 윗세오름 15:00·남벽분기점 14:00 — 본문 “동절기 한라산 입산·하산 마감” 확인
  2. **제주관광공사 VisitJeju** — 찬 바람이 부는 계절, 마을이 품은 따스함 — 제주 겨울 마을 (감귤·동백) · https://www.visitjeju.net/kr/themtour/view?contentsid=CNTS_300000000015296 · 게시/기준 2026-11-20
     - 인용: 12월 남원·효돈·월평 일대가 감귤이 자라는 대표 지역, 감귤 체험 농장·12월부터 피는 애기동백 — 본문 “서귀포 감귤밭·동백” 확인
  3. **제주관광공사 VisitJeju** — 제주 나우다 [감귤]을 만나 — 겨울 감귤 여행 · https://www.visitjeju.net/kr/themtour/view?contentsid=CNTS_300000000015309 · 게시/기준 2026-11-25
     - 인용: 서귀포감귤박물관, 겨울 감귤 체험 농장(제주옥림·쇠소깍산물관광농원 등) 운영 정보 — 본문 “서귀포 감귤 체험 농장” 확인
  4. **제주관광공사 VisitJeju** — 성산일출봉 — 유네스코 세계자연유산·천연기념물 제420호 · https://www.visitjeju.net/kr/detail/view?contentsid=CONT_000000000500349 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 성산일출봉이 유네스코 세계자연유산·천연기념물 제420호이며 한라산·거문오름 용암동굴계와 함께 등재, 동절기 06:00~18:00(매표 17:00까지), 첫째 주 월요일 휴무 — 본문 “동쪽 유네스코 유적지(성산일출봉·만장굴)” 확인

### 8. `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour` — 삿포로 눈축제 2027과 비에이 일일투어, 홋카이도 겨울 3박 4일

- URL: https://dpick.net/articles/dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:40:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **삿포로 눈축제 실행위원회 (さっぽろ雪まつり公式)** — 2027さっぽろ雪まつり（第77回）の開催概要について · https://www.snowfes.com/news/948.html · 게시/기준 2026-07-13
     - 인용: 2027년 제77회 삿포로 눈축제 2월 4일~11일 8일간, 대도회장 서1정목~서11정목, 쓰도무·스스키노 회장, 대설상 5기 중심 구성 — 본문 “2027년 제77회·2월 4~11일·3개 회장·대설상 5개” 확인
  2. **삿포로 눈축제 실행위원회 (さっぽろ雪まつり公式)** — 大通会場 — 2027年2月4日~2月11日 · https://www.snowfes.com/sites/odori/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오도리 회장 대설상·프로젝션 매핑·라이팅업 22:00까지 — 본문 “오도리 회장 서1~서11초·밤 조명과 프로젝션 매핑” 확인
  3. **삿포로 관광협회 웰컴 투 삿포로** — 삿포로 눈축제 (이벤트 일람) · https://www.sapporo.travel/ko/event/event-list/sapporo_snow_festival/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 2027년 2월 4~11일, 국내외 약 200만 명 이상 방문, 오도리 공원 1~12초메 약 1.5km, 일몰~22시 조명, 쓰도무·스스키노 회장 — 본문 확인
  4. **홋카이도 관광기구 HOKKAIDO LOVE!** — 삿포로 눈축제 (홋카이도 공식 관광 사이트) · https://www.visit-hokkaido.jp/kr/event/detail_11001.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오도리·스스키노·쓰도무 회장별 볼거리(대형 눈조각·조명·프로젝션 매핑·얼음조각·튜브 슬라이더·스노 래프팅) — 본문 “쓰도무 튜브 슬라이더·스노 래프팅, 스스키노 얼음조각” 확인

### 9. `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli` — 부산 겨울 바다 1박 2일, 해운대 블루라인파크 스카이캡슐·광안리 야경과 숙소

- URL: https://dpick.net/articles/dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli · kind `travel` · 분야 **여행** · 발행 `2026-12-20T14:10:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **해운대블루라인파크** — 이용안내 — 요금안내 (해변열차·스카이캡슐) · https://www.bluelinepark.com/fare.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 해변열차 1회권 10,000원·모든역권 16,000원, 스카이캡슐 1대 2인승 50,000원 — 본문 요금 확인
  2. **해운대블루라인파크** — 해운대 해변열차 — 운행시간 · https://www.bluelinepark.com/beachTramTime.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 동절기(11~2월) 해변열차 09:00~19:00 — 본문 “동절기 해변열차 09:00~19:00” 확인
  3. **해운대블루라인파크** — 스카이캡슐 — 운행시간 · https://www.bluelinepark.com/skyCapsuleTime.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 동절기 스카이캡슐 08:30~18:00 — 본문 “동절기 스카이캡슐 08:30~18:00” 확인
  4. **부산관광공사 Visit Busan** — 부산 야경 투어 (테마여행) · https://www.visitbusan.net/index.do?lang_cd=ko&menuCd=DOM_000000202002001000&uc_seq=489 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 광안리 해변에서 바라보는 광안대교 야경과 해운대 야경 — 본문 “광안리 해변·광안대교 야경” 확인

### 10. `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong` — 서울 고궁 겨울 산책, 경복궁 한복 체험·북촌 한옥마을·인사동

- URL: https://dpick.net/articles/dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong · kind `travel` · 분야 **여행** · 발행 `2026-12-20T14:30:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:00 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **궁능유적본부(국가유산청)** — 관람안내 > 관람시간 > 경복궁 · https://royal.khs.go.kr/ROYAL/contents/R702000000.do?schGroupCode=gbg · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 경복궁 1~2월·11~12월 09:00~17:00(입장마감 16:00), 정기휴일 화요일 — 본문 “동절기 09:00~17:00·입장 마감 16:00·화요일 휴궁” 확인
  2. **국가유산청** — 국가유산 관람정보 — 경복궁 관람요금·휴관일 · https://khs.go.kr/html/HtmlPage.do?mn=NS_01_25&pg=%2Fwatch_info%2FpalacesRoyalGuide.jsp · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 성인 관람요금 3,000원, 한복착용자 무료입장, 매주 화요일 휴관(공휴일 겹침 시 개방) — 본문 “성인 3,000원·한복 무료입장” 확인
  3. **서울관광재단 VisitSeoul** — 경복궁 (서울 공식 관광정보) · https://korean.visitseoul.net/area/%EA%B2%BD%EB%B3%B5%EA%B6%81/KOP000072 · 게시/기준 2015-12-02
     - 인용: 상하의를 갖춘 한복 착용 시 경복궁 무료입장, 동절기 관람시간·화요일 휴궁, 대인 3,000원 — 본문 확인
  4. **서울관광재단 VisitSeoul** — 북촌한옥마을 (서울 공식 관광정보) · https://korean.visitseoul.net/area/%EB%B6%81%EC%B4%8C%ED%95%9C%EC%98%A5%EB%A7%88%EC%9D%84/KOP000261 · 게시/기준 2015-12-02
     - 인용: 북촌한옥마을은 주민이 실제 거주하는 생활 한옥촌으로 관광객 방문시간 제한(10:00~17:00)·정숙 관광 예절 안내 — 본문 “주민 거주지, 조용히 걸으며 사진” 확인

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | html | 일치 | 38,485B | 보도자료 / 미디어 / LG | https://www.lg.co.kr/media/release/30910 |
| 2 | 200 | html | 일치 | 218,265B | “대화면 16형 노트북 무게 1kg 미만으로 더 가벼워져” LG전자, 2027년형 ‘LG 그램 프로’ 공개  | https://www.lge.co.kr/story/newsroom/236268 |
| 3 | 200 | html | 일치 | 123,131B | Samsung To Unveil New Bespoke AI Appliances Designed To Make | https://news.samsung.com/uk/samsung-to-unveil-new-bespoke-ai-appliances-designed-to-make-better-use-of-space-and-time-at-ces-2027 |
| 4 | 200 | html | 일치 | 283,188B | Dates and Hours | https://www.ces.tech/plan-your-visit/dates-and-hours/ |
| 5 | 200 | html | 일치 | 385,480B | 2026년 네이버 검색어 연말 결산을 공개합니다. : 네이버 블로그 | https://blog.naver.com/PostView.naver?blogId=naver_search&logNo=224520164666 |
| 6 | 200 | html | 일치 | 73,335B | “선물은 넓어지고, 취향은 깊어지다” 카카오톡 선물하기, 2026년 선물 트렌드 공개 / 카카오 | https://www.kakaocorp.com/page/detail/12233 |
| 7 | 200 | html | 일치 | 450,393B | 검색어로 돌아본 2026년: 더 나은 내일을 고민하고, 오늘의 즐거움을 발견하며 채워간 일상 | https://blog.google/intl/ko-kr/products/explore-get-answers/year-in-search-2026-kr/ |
| 8 | 200 | html | 일치 | 1,513,842B | How to use Muse on your AI glasses (Beta) / AI Glasses Help  | https://www.meta.com/help/ai-glasses/1391796469223757/ |
| 9 | 200 | html | 일치 | 386,499B | 늘 한발 앞서 움직이는 새로운 ‘제미나이 에이전트’를 만나보세요 | https://blog.google/intl/ko-kr/company-news/technology/new-gemini-agent-kr/ |
| 10 | 200 | html | 일치 | 213,068B | Echo Show 16 is now shipping: How to set up and use it | https://www.aboutamazon.com/news/devices/echo-show-16-setup-features |
| 11 | 200 | html | 일치 | 248,649B | Echo Show 16: smart display with Fire TV, night vision camer | https://www.aboutamazon.com/news/devices/echo-show-16-smart-display |
| 12 | 200 | html | 일치 | 1,004,026B |  | https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=34360 |
| 13 | 200 | html | 일치 | 116,873B |  | https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=32241 |
| 14 | 200 | html | 일치 | 138,074B | 보도자료 평년보다 1℃ 높은 올여름 바다, 역대 최대 장비 보급으로 어가 피해 막는다 해양수산부 | https://www.mof.go.kr/doc/ko/selectDoc.do?bbsSeq=10&docSeq=66838&menuSeq=971 |
| 15 | 200 | html | 일치 | 143,031B | 보도자료 해수부 기후 위기를 넘어 해양수산의 새로운 성장 기회를 연다 해양수산부 | https://www.mof.go.kr/doc/ko/selectDoc.do?bbsSeq=10&docSeq=70093&menuSeq=971 |
| 16 | 200 | html | 일치 | 44,033B | 공연 / (재)국립발레단 | http://www.korean-national-ballet.kr/ko/performance/view?id=1476 |
| 17 | 200 | html | 일치 | 452,084B | 상세 정보 / 공연·전시 / 예술의전당 | https://www.sac.or.kr/site/main/show/show_view?SN=86292 |
| 18 | 200 | html | 일치 | 230,986B | 2026 유니버설발레단 〈호두까기인형〉 / 크리스마스 발레 공연 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/exhibition/2026UniversalBallet/KOPmmmuu3 |
| 19 | 200 | html | 일치 | 88,285B | 한눈에 보는 문화정보 / 즐겨요 문화정보 / 문화포털 | https://culture.go.kr/portal/cltInfo/oneCltInfo/oneCltInfoView.do?menuNo=200010&pblprfrSn=411761 |
| 20 | 200 | html | 일치 | 99,877B | AREX 직통열차 서비스 개요를 확인하세요 / AREX | https://www.airportrailroad.com/train/express/introduce |
| 21 | 200 | html | 일치 | 257,950B | 공항에서 시내로 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/airport-to-seoul/643 |
| 22 | 200 | html | 일치 | 226,793B | 서울스카이 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/attractions/SeoulSky/KOPowtoyc |
| 23 | 200 | html | 일치 | 137,434B | 서울여행, 반짝이는 겨울 야경 명소 4> 여행기사 / /야간관광 밤밤곡곡:대한민국 구석구석 | https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=7e1a9ea2-4016-417c-a1cf-191eca279a39 |
| 24 | 200 | html | 일치 | 29,536B | 한라산탐방 예약시스템 | https://visithalla.jeju.go.kr/contents/contents.do?id=49&language=koKR |
| 25 | 200 | html | 일치 | 995,776B | Visit Jeju | https://www.visitjeju.net/kr/themtour/view?contentsid=CNTS_300000000015296 |
| 26 | 200 | html | 일치 | 830,997B | Visit Jeju | https://www.visitjeju.net/kr/themtour/view?contentsid=CNTS_300000000015309 |
| 27 | 200 | html | 일치 | 1,085,054B | Visit Jeju | https://www.visitjeju.net/kr/detail/view?contentsid=CONT_000000000500349 |
| 28 | 200 | html | 일치 | 27,111B | 2027さっぽろ雪まつり（第77回）の開催概要について - News - さっぽろ雪まつり | https://www.snowfes.com/news/948.html |
| 29 | 200 | html | 일치 | 140,094B | 大通会場 - さっぽろ雪まつり | https://www.snowfes.com/sites/odori/ |
| 30 | 200 | html | 일치 | 72,609B | 삿포로 눈축제 / 이벤트 일람 / 이벤트 / 웰컴 투 삿포로 | https://www.sapporo.travel/ko/event/event-list/sapporo_snow_festival/ |
| 31 | 200 | html | 일치 | 26,265B | 삿포로 눈축제｜이벤트｜HOKKAIDO LOVE! -홋카이도 공식 관광 사이트 | https://www.visit-hokkaido.jp/kr/event/detail_11001.html |
| 32 | 200 | html | 일치 | 35,680B | 해운대블루라인파크 | https://www.bluelinepark.com/fare.do |
| 33 | 200 | html | 일치 | 30,624B | 해운대블루라인파크 | https://www.bluelinepark.com/beachTramTime.do |
| 34 | 200 | html | 일치 | 28,402B | 해운대블루라인파크 | https://www.bluelinepark.com/skyCapsuleTime.do |
| 35 | 200 | html | 일치 | 169,042B | 테마여행 / 추천여행 / Visit Busan 釜山広域市 | https://www.visitbusan.net/index.do?lang_cd=ko&menuCd=DOM_000000202002001000&uc_seq=489 |
| 36 | 200 | html | 일치 | 80,579B | 궁능유적본부 - 관람안내>관람시간>경복궁 | https://royal.khs.go.kr/ROYAL/contents/R702000000.do?schGroupCode=gbg |
| 37 | 200 | html | 일치 | 224,805B | 국가유산 관람정보 / 알림·소식 / 국가유산청 | https://khs.go.kr/html/HtmlPage.do?mn=NS_01_25&pg=%2Fwatch_info%2FpalacesRoyalGuide.jsp |
| 38 | 200 | html | 일치 | 249,350B | 경복궁 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/area/%EA%B2%BD%EB%B3%B5%EA%B6%81/KOP000072 |
| 39 | 200 | html | 일치 | 246,666B | 북촌한옥마을 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/area/%EB%B6%81%EC%B4%8C%ED%95%9C%EC%98%A5%EB%A7%88%EC%9D%84/KOP000261 |

검증 시각 2026-12-31 19:00 KST · 39/39 HTTP 200 · 39/39 키워드 일치 · 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `blog.google`, `blog.naver.com`, `culture.go.kr`, `khs.go.kr`, `korean.visitkorea.or.kr`, `korean.visitseoul.net`, `news.samsung.com`, `royal.khs.go.kr`, `visithalla.jeju.go.kr`, `www.aboutamazon.com`, `www.airportrailroad.com`, `www.bluelinepark.com`, `www.ces.tech`, `www.fsis.go.kr`, `www.kakaocorp.com`, `www.korean-national-ballet.kr`, `www.lg.co.kr`, `www.lge.co.kr`, `www.meta.com`, `www.mof.go.kr`, `www.sac.or.kr`, `www.sapporo.travel`, `www.snowfes.com`, `www.visit-hokkaido.jp`, `www.visitbusan.net`, `www.visitjeju.net` — 한국 공공기관(.go.kr/.or.kr)·공공 관광기관·기업/제조사 공식 페이지·해외 관광 공식 사이트만 포함.
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 선정 기사에는 현재 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 패치에서는 건드리지 않음).

## 참고(판단 기록)

- **CES 2027(`dpick-issue-20261220-02`)**: LG전자 보도자료·LG전자 뉴스룸으로 16Z99V 990g·에어로카본·엑사원 3.5·71.34Wh 등을, Samsung Newsroom(U.K.)으로 2027년형 Bespoke AI Laundry Combo의 Home Wet Cleaning·Outdoor Water-Repellent Care 코스를 확인했다. CES 2027 일정(1월 6~9일)은 CES 공식 Dates and Hours 페이지로 확인했다. 기사에 언급된 ‘주름집중케어’ 세부 명칭은 삼성 영문 뉴스룸 본문에 나오지 않아 인용 범위에서 뺐다.
- **네이버·카카오 결산(`dpick-issue-20261220-04`)**: 네이버 검색 공식 블로그(PC 주소는 본문이 프레임 로드여서 PostView 주소로 검증), 카카오 보도자료(선물하기 2026 트렌드), 구글코리아 블로그(2026 올해의 검색어)를 부착했다.
- **AI 디바이스(`dpick-issue-20261220-06`)**: Meta AI 글래스 공식 도움말(Muse 베타), 구글코리아 블로그(제미나이 에이전트 출시), Amazon 공식 페이지 2건(Echo Show 16 출하·제품 소개)을 부착했다.
- **대방어(`dpick-issue-20261220-08`)**: 수산물안전정보서비스의 12월·1월 수산물소개(방어 제철·대방어), 해양수산부의 2026 고수온·적조 종합대책(고수온·85일)과 제5차 기후변화대응 종합계획(1968~2025년 수온 상승 두 배)을 부착했다. 노량진 경락시세·네이버 데이터랩·썸트렌드는 동적 조회값이라 출처로 넣지 않았다.
- **호두까기인형(`dpick-issue-20261222-10`)**: 국립발레단 공연 페이지·예술의전당 상세 정보(그리고로비치 판본·12월 11~27일·R석 12만 원), 서울관광재단 VisitSeoul·문화포털(유니버설발레단 12월 17~30일·세종대극장·R석 12만 원)을 부착했다.
- **서울 호캉스·AREX(`dpick-travel-batch2-20261220-01`)**: 공항철도 공식 직통열차 소개(43분·51분·13,000원·정상운임), 서울관광재단 공항에서 시내로(일반열차 59분·4,750원·홍대), VisitSeoul 서울스카이(운영시간·33,000원), 한국관광공사 겨울 야경 명소(남산 서울타워·서울로 7017)를 부착했다. K-ETA 누리집은 자바스크립트 셸만 반환해 제외했다.
- **제주 겨울(`dpick-travel-batch2-20261220-02`)**: 한라산탐방예약시스템 등산허용 안내(동절기 입산·하산 마감), VisitJeju 겨울 마을·감귤 여행·성산일출봉(유네스코 세계자연유산·동절기 운영)을 부착했다.
- **삿포로 눈축제(`dpick-travel-batch2-20261220-05`)**: 삿포로 눈축제 공식(제77회 개최概要·대도회장), 삿포로 관광협회, 홋카이도 관광기구(HOKKAIDO LOVE!) 페이지로 2027년 2월 4~11일·3개 회장·대설상 5기·라이트업 22시 등을 확인했다.
- **부산 블루라인파크(`dpick-inbound-kr-20261220-01`)**: 해운대블루라인파크 공식 요금안내·해변열차 운행시간·스카이캡슐 운행시간(동절기 09:00~19:00 / 08:30~18:00)과 부산관광공사 Visit Busan 야경 투어(광안리·광안대교)를 부착했다.
- **서울 고궁(`dpick-inbound-kr-20261220-03`)**: 궁능유적본부 경복궁 관람시간(동절기 09:00~17:00·입장마감 16:00·화요일 휴궁), 국가유산청 관람정보(3,000원·한복착용자 무료), VisitSeoul 경복궁·북촌한옥마을(한복 무료입장·주민 거주지 방문 예절)을 부착했다.
- **한계**: 상시 안내·공식 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·일정·요금·제도를 뒷받침하는 1차 공공·공식 출처만 수록했다.

