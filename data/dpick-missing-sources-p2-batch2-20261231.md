# 디픽넷 출처(sources) 없는 P2 기사 2차 공식 출처 보강 팩 (2026-12-31)

- **패치 파일**: `data/dpick-missing-sources-p2-batch2-20261231.json` (schema `dpick-patch/missing-sources-p2-pack-v1`, kind `missing-sources-p2-batch2`), 이 문서(`data/dpick-missing-sources-p2-batch2-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-31T08:31:39Z` · 기사 **447편** · SHA-256 `a98571689d5c1bb4…`
- **검증 시각**: 2026-12-31 19:13 KST · 출처 URL **35/35 HTTP 200** · 페이지 키워드 **35/35 일치**
- **상태**: 스테이징 산출물 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P2 83건 중 이미 라이브에 sources 가 채워진 24건과 thin-expand 11차 중복 1건, P2 1차 팩(e6a23740, 10건)을 뺀 48건에서 **10건(issue 4 · travel 6)**에 공식 출처 **36건**을 부착. P1 팩 1~4차·P2 1차 팩·thin-expand 1~11차와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261222-07` | 소비·유통 | issue | 2026-12-22 | 1,039자 | **3** | 3/3 |
| 2 | `dpick-issue-20261223-03` | IT·교육 | issue | 2026-12-23 | 1,069자 | **3** | 3/3 |
| 3 | `dpick-issue-20261221-06` | 생활물가·푸드 | issue | 2026-12-21 | 599자 | **3** | 3/3 |
| 4 | `dpick-issue-20261221-09` | 글로벌 트렌드 | issue | 2026-12-21 | 544자 | **3** | 3/3 |
| 5 | `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort` | 여행 | travel | 2026-12-21 | 1,322자 | **4** | 4/4 |
| 6 | `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip` | 여행 | travel | 2026-12-20 | 1,433자 | **4** | 4/4 |
| 7 | `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass` | 여행 | travel | 2026-12-20 | 1,380자 | **4** | 4/4 |
| 8 | `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea` | 여행 | travel | 2026-12-21 | 1,248자 | **4** | 4/4 |
| 9 | `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort` | 여행 | travel | 2026-12-21 | 1,332자 | **4** | 4/4 |
| 10 | `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill` | 여행 | travel | 2026-12-20 | 1,383자 | **4** | 4/4 |

합계: 기사 10편(issue 4 · travel 6, 전부 ko) · 1차 출처 **36건**(고유 URL 35개) · 전 URL HTTP 200 · 키워드 일치 35/35.

## 선정 기준과 제외

- 모집단: `data/dpick-missing-sources-triage-20261231.json`(commit `6ab7c9f3`) P2-공식 판매처·기관 확인 필요 83건(issue 23 · shop 31 · travel 29).
- 이미 라이브에 sources 가 채워진 P2 24건(thin-expand 배치 적용분)은 제외.
- 남은 P2 59건(issue 12 · shop 23 · travel 24) 중 thin-expand 11차가 다룬 `dpick-issue-20261220-07` 1건을 중복으로 제외 → 선정 가능 58건.
- P2 1차 팩(`e6a23740`, 10건, issue 5·travel 5)이 선점한 기사 id 를 제외 → 이번 배치 후보 **48건(issue 6 · shop 23 · travel 19)**. 이 중 10건을 선정하고 나머지 38건(issue 2 · shop 23 · travel 13)은 다음 배치로 남긴다.
- 선정 10건은 모두 라이브 `sources` 0건·`checkedAtKst` 없음, P2, index(한국어 사이트맵 포함) 상태임을 확인했다.
- 제외(P2 1차 팩 `e6a23740` 선점 10건): `dpick-issue-20261220-02`, `dpick-issue-20261220-04`, `dpick-issue-20261220-06`, `dpick-issue-20261220-08`, `dpick-issue-20261222-10`, `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim`, `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan`, `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour`, `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli`, `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong`
- 제외(1차 P1 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(2차 P1 팩 `43ee0a1f` 선점 8건): `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger`, `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle`, `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater`, `dpick-finance-tips-20261220-01-yearend-card-rent-medical`, `dpick-finance-tips-20261220-02-isa-2026-2027`, `dpick-finance-tips-20261220-04-severance-irp`, `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed`
- 제외(3차 P1 팩 `7cd2d560` 선점 10건): `korea-net-salary-severance-calculator-2026`, `korea-net-salary-severance-calculator-2026-en`, `korea-net-salary-severance-calculator-2026-th`, `korea-online-shopping-foreigner-checklist`, `korea-online-shopping-foreigner-checklist-en`, `korea-online-shopping-foreigner-checklist-th`, `korea-severance-pay-minimum-wage-calculator-en`, `korea-severance-pay-minimum-wage-calculator-th`, `korea-housing-acquisition-tax-calculator-en`, `korea-housing-acquisition-tax-calculator-th`
- 제외(4차 P1 팩 `bc232c906c` 선점 7건): `dpick-issue-20261220-03`, `dpick-issue-20261220-09`, `dpick-issue-20261223-02`, `dpick-issue-20261223-05`, `dpick-original-20261220-winter-car-care`, `dpick-finance-tips-20261220-03-deposit-100m-split`, `dpick-original-20261221-lunch-tip`
- 짧은 기사 보강(thin-expand) 배치 1~11차 기사 id 51건과 대조해 선정 10건은 **중복 0건**.

### curl HTTP 200·키워드 검증에서 빠진 후보(참고)

- `dpick-issue-20261221-08` · Cambridge University Press & Assessment / Cambridge Dictionary — 2026 올해의 단어 'human' 공식 발표 페이지(cambridge.org/news-and-insights/...)와 ELT 블로그가 curl 요청에 Cloudflare 403('Just a moment...')만 반환했고, Cambridge Dictionary WOTY 페이지(/editorial/word-of-the-year)는 2025년 내용으로 남아 있어 키워드 검증이 불가능했다. 따라서 이 기사는 이번 배치에서 보류하고 다음 배치 후보로 남긴다.
- `dpick-issue-20261220-10` · 종로구청·서울특별시 등 공공기관 — 서촌 얀바밍 프로젝트(효자로 가로수 55그루·2027년 1월 30일까지)를 뒷받침할 종로구청 보도자료·서울시 자료를 검색과 게시판 조회로 찾지 못했고, 썸트렌드 언급량 2,710%·긍정 비율 76%는 민간 플랫폼의 동적 조회값이라 정적 URL 검증이 불가능했다. 종로구립 복지관의 얀바밍 활동 글 1건만으로는 기사 핵심을 뒷받침하기에 부족해 보류했다.
- `dpick-issue-20261222-07` · 세븐일레븐(코리아세븐)·CU(BGF리테일)·롯데마트 공식 누리집 — 7-eleven.co.kr은 Incapsula 차단 페이지로, bgfretail.com·company.lottemart.com은 응답 시간 초과로 curl HTTP 200 검증이 불가능했다. 이 기사는 대신 신세계그룹 뉴스룸의 이마트24 보도자료와 이마트24 공식 상품 페이지를 부착했다.
- `dpick-issue-20261223-03` · 경찰청 보도자료(시험 부정행위 TF 47건) — 경찰청 시험 부정행위 TF 수사 현황은 정례 기자간담회 구두 설명으로 보도됐고 경찰청 보도자료 게시판에서 해당 제목의 보도자료를 확인하지 못해 부착하지 않았다. 고려대학교 공식 공지 2건과 AI 활용 가이드라인 PDF만 부착했다.
- `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort` · 모나용평 공지사항 26/27 시즌 OPEN(1701)·달라지는 점 3가지(1700) — 공지 본문이 이미지 위주로 렌더링되어 curl 본문에 '11월 22일'·'4시간' 등 텍스트가 없어 키워드 검증을 통과하지 못했다. 리프트 요금·케이블카·스키장 제원·한국관광공사 소개 페이지로 같은 사실을 대신 확인했다.
- `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview` · 강릉시 버스정보시스템·한국철도공사 KTX 운임표 — 강릉 112·113번 버스 운행 횟수와 KTX-이음 운임은 동적 조회 화면·엑셀 배포 파일 위주여서 정적 URL 키워드 검증을 통과하지 못했다. 이 기사는 다음 배치 후보로 남긴다.
- `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip` · 엘리시안강촌 공식 누리집 — www.elysian.co.kr은 자바스크립트 셸(약 1.9KB)만 반환해 2026~2027 시즌 개장 정보를 curl로 검증할 수 없었다. 남이섬 공식 요금·운항시간, 한국관광공사, 공항철도 페이지를 부착했다.
- `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill` · 베트남 전자비자 공식 누리집(evisa.gov.vn) — evisa.gov.vn은 자바스크립트 셸(약 5.8KB)만 반환해 본문 키워드 검증이 불가능했다. 바나힐 공식·다낭시 공식 포털·베트남 관광청 페이지를 부착했다.
- `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` · 태국 관광청(TAT) Phuket 페이지·태국 기상청(TMD) 평년값 — tourismthailand.org는 curl 요청에 Cloudflare 403을 반환했고, TMD 평년값은 별도 배포 문서 형태여서 정적 페이지 키워드 검증이 어려웠다. 이 기사는 다음 배치 후보로 남긴다.

## 기사별 출처 보강안

### 1. `dpick-issue-20261222-07` — "외식비 부담에 홈파티가 뜬다"…편의점 8천 원대 치킨·셰프 밀키트·와인 축제 대전

- URL: https://dpick.net/articles/dpick-issue-20261222-07 · kind `issue` · 분야 **소비·유통** · 발행 `2026-12-22T06:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **신세계그룹 뉴스룸(이마트24)** — 이마트24, 연말 먹거리·주류 상품 강화 — 박은영 셰프 협업 3종·정육·파스타 밀키트·와인 할인 · https://www.shinsegaegroupnewsroom.com/emart24-bolsters-year-end-food-and-alcohol-offerings/ · 게시/기준 2026-12-21
     - 인용: 이마트24 박은영 셰프 협업 '여신로제마라샹궈'(6,900원)·'여신고추잡채김밥'(3,700원)·'칠리새우 에그샌드위치'(4,200원), 12월 행사카드 결제 30% 할인, 정육·파스타 밀키트·'꼬모' 와인 할인 행사
  2. **이마트24** — Fresh Food — 이마트24 공식 상품 목록(박은영 셰프 협업 3종 가격) · https://emart24.co.kr/goods/ff · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 이마트24 공식 상품 페이지의 '박은영_여신로제마라샹궈' 6,900원·'박은영_여신고추잡채김밥' 3,700원·'박은영_칠리새우에그샌드위치' 4,200원 판매 가격 확인
  3. **이마트24** — 차별화 상품 — 이마트24 공식 상품 목록 · https://emart24.co.kr/goods/pl · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 이마트24 차별화 상품 목록에서 같은 셰프 협업 3종(6,900원·3,700원·4,200원)의 판매 가격 교차 확인

### 2. `dpick-issue-20261223-03` — '시험 범위 밖 함정 문항' 하나에 120명 걸렸다…고려대 AI 부정행위가 바꾼 기말고사

- URL: https://dpick.net/articles/dpick-issue-20261223-03 · kind `issue` · 분야 **IT·교육** · 발행 `2026-12-23T02:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **고려대학교 심리학부** — 교내시험 부정행위 관련 유의사항 안내 (2026.12.09) · https://psy.korea.ac.kr/NewsNEvent/NoticeView/3448 · 게시/기준 2026-12-09
     - 인용: 고려대 시험 응시 유의사항 — 휴대전화·스마트워치·AI 안경 등 전자기기 제한, 생성형 AI는 시험별 사전 허용 범위 내에서만 사용, '생성형 AI 및 외부 도움의 무단 이용'을 부정행위 유형으로 규정
  2. **고려대학교 글로벌경영전공** — 교내 시험 응시 유의사항 안내 (2026.12.11) · https://counseling.korea.ac.kr/bbs/ba/140/275301/artclView.do · 게시/기준 2026-12-11
     - 인용: 같은 유의사항을 학과 게시판에 공지 — 생성형 AI·전자기기 무단 사용을 부정행위 유형으로 안내하고 학사운영 규정 처리·학생상벌위원회 징계 심의 기준 명시
  3. **고려대학교** — 고려대학교 AI 활용 가이드라인 (2026-2학기) · https://library.korea.ac.kr/wp-content/uploads/2026/09/KU_2026-2%20AI%20guideline(ko).pdf · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 고려대 AI 활용 가이드라인 — AI 생성물을 자신의 것으로 제출·무단 사용하는 행위를 학문적 부정행위로 규정, 탐지 도구는 참고자료로만 활용하고 의심 사례에는 충분한 소명 기회 보장

### 3. `dpick-issue-20261221-06` — 고물가가 바꾼 장바구니…편의점 마감할인·셰프 간편식·겨울 호떡·붕어빵 특수

- URL: https://dpick.net/articles/dpick-issue-20261221-06 · kind `issue` · 분야 **생활물가·푸드** · 발행 `2026-12-21T05:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국가데이터처** — 2026년 11월 소비자물가동향 (보도자료, 2026-12-02) · https://www.mods.go.kr/board.es?act=view&bid=213&list_no=448189&mainXml=Y&mid=b70203010000 · 게시/기준 2026-12-02
     - 인용: 2026년 11월 소비자물가지수 전년동월비 2.7% 상승, 전월비 0.3% 하락, 생활물가지수 전년동월비 2.3% 상승, 신선식품지수 7.4% 하락 등 장바구니 물가 배경 수치
  2. **대한민국 정책브리핑** — '26.11월 소비자물가 동향 (보도자료) · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791898 · 게시/기준 2026-12-02
     - 인용: 국가데이터처 2026년 11월 소비자물가 동향 보도자료 원문 게시(전년동월비 2.7% 상승)
  3. **국가데이터처 (Statistics Korea)** — Consumer Price Index in November 2026 (Press Release, English) · https://www.mods.go.kr/boardDownload.es?bid=11751&list_no=448190&seq=1 · 게시/기준 2026-12-02
     - 인용: 영문 보도자료 — Consumer Price Index 120.40(2020=100), 전년동월비 2.7% 상승, Restaurants and hotels(외식·숙박) 3.0% 상승

### 4. `dpick-issue-20261221-09` — 2010년대 감성 역주행…Z세대·알파 세대가 '아이폰 5c'와 10년 전 패션을 찾는 이유

- URL: https://dpick.net/articles/dpick-issue-20261221-09 · kind `issue` · 분야 **글로벌 트렌드** · 발행 `2026-12-21T08:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Apple Newsroom** — Apple Introduces iPhone 5c — The Most Colorful iPhone Yet (2013-09-10) · https://www.apple.com/newsroom/2013/09/10Apple-Introduces-iPhone-5c-The-Most-Colorful-iPhone-Yet/ · 게시/기준 2013-09-10
     - 인용: 아이폰 5c 공식 발표 — 블루·그린·핑크·옐로우·화이트 5가지 색상, 하드코트 폴리카보네이트 일체형 바디, 4인치 레티나 디스플레이·A6 칩·800만 화소 카메라
  2. **Apple Newsroom (대한민국)** — Apple, 가장 컬러풀한 iPhone 5c 공개 (2013-09-10) · https://www.apple.com/kr/newsroom/2013/09/10Apple-Introduces-iPhone-5c-The-Most-Colorful-iPhone-Yet/ · 게시/기준 2013-09-10
     - 인용: 국문 공식 발표 — 블루·그린·핑크·옐로우·화이트 다섯 가지 컬러, 4인치 레티나 디스플레이, 폴리카보네이트 바디
  3. **Apple Newsroom (日本)** — Apple、iPhone 5cを発表―これまでで最もカラフルなiPhone (2013-09-11) · https://www.apple.com/jp/newsroom/2013/09/10Apple-Introduces-iPhone-5c-The-Most-Colorful-iPhone-Yet/ · 게시/기준 2013-09-11
     - 인용: 일본어 공식 발표 — 5가지 색상(ブルー、グリーン、ピンク、イエロー、ホワイト)과 폴리카보네이트 바디 사양 교차 확인

### 5. `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort` — 평창 겨울방학 스키 리조트 2박 3일, 모나용평 슬로프와 발왕산 케이블카

- URL: https://dpick.net/articles/dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort · kind `travel` · 분야 **여행** · 발행 `2026-12-21T01:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **모나용평** — 리프트&렌탈요금 (26/27 시즌) · https://www.yongpyong.co.kr/kor/skiNboard/utilizationFee/rentCharge.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 26/27 시즌 리프트 요금 — 대인 4시간 79,000원·6시간 89,000원·8시간 99,000원, 리프트권 이용 시간은 게이트 최초 통과 시점부터 계산, 정설 시간 안내
  2. **모나용평** — 발왕산 관광케이블카 · https://www.yongpyong.co.kr/kor/convenience/leports/gondola.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 발왕산 관광케이블카 — 드래곤프라자에서 해발 1,458m 정상까지 편도 3.7km, 약 18분, 대인 왕복 27,000원, 강풍·낙뢰 시 운행 중단 안내
  3. **모나용평** — 모나용평 스키장 제원 · https://yongpyong.co.kr/kor/skiNboard/introduce.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 모나용평 스키장 제원 — 슬로프 28면·리프트 14기, 레인보우파라다이스 코스 5,600m 등 슬로프 제원
  4. **한국관광공사 대한민국 구석구석** — 모나용평 스키장 · https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=8f33ac94-4c12-40e4-acc8-707fd5f2b9c0 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 한국관광공사 소개 — 해발 1,458m 발왕산 기슭, 1975년 개장, 2018 평창동계올림픽 알파인스키가 열린 레인보우 슬로프 보유

### 6. `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip` — 강원도 겨울 당일치기, 남이섬 눈길과 스키·눈썰매 코스

- URL: https://dpick.net/articles/dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip · kind `travel` · 분야 **여행** · 발행 `2026-12-20T14:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **남이섬** — 남이섬 입장요금 · https://www.namisum.com/276 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 입장요금(왕복 선박 포함) — 성인 일반 19,000원·우대 16,000원·특별우대 13,000원, 12~3월 18:01 이후 매표 시 13,000원, 오전 8시 이전 얼리버드 13,000원, 20인 이상 단체 10% 할인
  2. **남이섬** — 남이섬 운항시간 · https://www.namisum.com/275 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 선박 운항시간 — 08:00~21:00 운항, 09:00~18:00 10~20분 간격, 이른 아침·저녁 30분 간격, 섬까지 약 5분
  3. **한국관광공사 VisitKorea (영문)** — Nami Island — VISITKOREA · https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=108551 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 운영시간 08:00~21:00, 성인 19,000원·중·고등학생 16,000원·36개월~초등학생 13,000원(선박 탑승료 포함), 연중무휴
  4. **공항철도(AREX)** — AREX 직통열차 서비스 개요 · https://www.airportrailroad.com/train/express/introduce · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 서울역~인천공항1터미널 직통열차 43분·2터미널 51분, 어른 직통열차 운임 13,000원(정상운임 18,500원), 일반열차 59분 운행 안내

### 7. `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass` — 성수동·코엑스 서울 핫플 쇼핑, 공항 eSIM·교통패스 꿀팁

- URL: https://dpick.net/articles/dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass · kind `travel` · 분야 **여행** · 발행 `2026-12-20T14:40:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **스타필드 코엑스몰** — 별마당도서관 소개 · https://www.starfield.co.kr/coexmall/starfieldLibrary/library.do · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 별마당도서관 — 운영시간 10:30~22:00, 총 2,800㎡(약 850평) 복층, 13m 높이 서가, 누구나 무료 이용
  2. **서울관광재단 VisitSeoul** — 성수동 연무장길 — MZ세대 감성 복합문화거리 · https://korean.visitseoul.net/area/Yeonmujang-gil/KOP7u7jrk · 게시/기준 2025-04-24
     - 인용: 성수동 연무장길 — 제화 공장 밀집 산업의 흔적과 현대 감성이 어우러진 복합문화 거리, 카페·갤러리·편집숍·팝업스토어 밀집, 지하철 2호선 성수역 3번 출구 인근
  3. **서울관광재단 VisitSeoul** — 서울스카이 — 서울 공식 관광정보 · https://korean.visitseoul.net/attractions/SeoulSky/KOPowtoyc · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 서울스카이 전망대 — 운영시간(일~목 10:30~22:00, 금~토 23:00까지), 정상 요금 어른 33,000원
  4. **공항철도(AREX)** — AREX 직통열차 서비스 개요 · https://www.airportrailroad.com/train/express/introduce · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 서울역~인천공항1터미널 직통열차 43분·2터미널 51분, 어른 직통열차 운임 13,000원(정상운임 18,500원), 일반열차 59분 운행 안내

### 8. `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea` — 속초 겨울 호캉스 1박 2일, 외옹치 바다향기로와 설악 온천의 밤

- URL: https://dpick.net/articles/dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea · kind `travel` · 분야 **여행** · 발행 `2026-12-21T01:10:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한국관광공사 대한민국 구석구석** — 외옹치바다향기로 · https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=034ff037-924e-4e15-8ad9-d0c0de59c2b8 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외옹치바다향기로 — 속초해수욕장에서 외옹치항까지 1.74㎞, 속초해수욕장 구간 850m·외옹치 구간 890m, 외옹치 구간 대나무 명상길·하늘 데크길·안보 체험길·암석 관찰길 4개 테마 코스
  2. **한국관광공사 대한민국 구석구석** — 65년 만에 열린 비경 속초, 외옹치 바다향기로 (여행기사) · https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=9988451b-a9b7-410b-9511-945dc8f5a3eb · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외옹치 바다향기로 1.74km·속초해수욕장 구간 850m·외옹치 구간 890m, 입장료 무료, 동절기 개방시간 안내
  3. **설악케이블카** — 관광 안내 — 설악케이블카 · https://www.sorakcablecar.co.kr/tour · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 설악케이블카 권금성 관람 포인트, 속초관광수산시장·속초해수욕장·아바이마을 등 속초 관광 동선 안내
  4. **한국관광공사 대한민국 구석구석** — 척산온천지구 · https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=c2cd3fc8-60f9-4781-ad10-4d4a4f0f6854 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 척산온천지구 — 지하 4,000m에서 용출되는 53℃ 천연 알칼리성 온천수, 설악동에서 학사평·미시령으로 가는 길목

### 9. `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort` — 오키나와 겨울방학 가족 리조트 3박 4일, 19도의 겨울과 온나 해변 산책

- URL: https://dpick.net/articles/dpick-agoda-winter-20261221-04-okinawa-winter-family-resort · kind `travel` · 분야 **여행** · 발행 `2026-12-21T01:30:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **일본 기상청(JMA)** — 平年値（年・月ごとの値）那覇（沖縄県） · https://www.data.jma.go.jp/stats/etrn/view/nml_sfc_ym.php?prec_no=91&block_no=47936&year=&month=&day=&view= · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 나하 1991~2020년 평년값 — 12월 평균기온 19.0℃(최고 21.5·최저 16.8), 1월 17.3℃(최고 19.8·최저 14.9), 2월 17.5℃
  2. **沖縄都市モノレール(ゆいレール)** — 那覇空港駅 運賃表 · https://www.yui-rail.co.jp/routemap/nahakuko/?t=fare · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: ゆいレール 那覇空港駅 운임표 — 공항에서 국제거리(県庁前) 등 구간 290엔
  3. **沖縄美ら海水族館** — 沖縄美ら海水族館 公式サイト · https://churaumi.okinawa/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 추라우미 수족관 공식 — 오키나와 본섬 북부 모토부 반도 오션엑스포 파크 내 수족관 소개
  4. **VISIT OKINAWA JAPAN (오키나와 관광회의국)** — Onna Coast — Official Okinawa Travel Guide · https://visitokinawajapan.com/destinations/okinawa-main-island/northern-okinawa-main-island/onna-coast/ · 게시/기준 2021-10-26
     - 인용: 온나 해안 — 오키나와 대표 리조트 지역, 만좌모 절벽 전망, 나하공항에서 차로 약 1시간

### 10. `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill` — 다낭·호이안 겨울 휴양 3박 4일, 리조트 인피니티 풀과 바나힐 골든브릿지

- URL: https://dpick.net/articles/dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:30:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:13 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Sun World Ba Na Hills** — Sun World Ba Na Hill — Official · https://sunworld.vn/en/banahills · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 바나힐 공식 — 골든브리지·프렌치 빌리지·판타지 파크, 운영시간 08:00~22:00, 'One ticket, three days of unlimited experiences'
  2. **다낭시(Đà Nẵng) 공식 포털** — Sun World Ba Na Hills: Bảng giá năm 2026 · https://danang.gov.vn/web/dng/-/sun-world-ba-na-hills-bang-gia-nam-2026 · 게시/기준 2026-12-17
     - 인용: 2026년 바나힐 요금표 — 성인 왕복 케이블카 1,000,000동(비거주자), 2026년 1월 1일부터 케이블카 티켓은 3일 연속 유효·무제한 탑승
  3. **Vietnam Tourism (베트남 국가관광청)** — Da Nang City Travel Guide — Vietnam Tourism · https://vietnam.travel/place-to-go/south-central-coast-central-highlands/da-nang/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 다낭시 공식 관광 안내 — 미케비치, Sun World Ba Na Hills(골든브리지·프렌치 빌리지), 호이안(유네스코 세계유산)
  4. **Vietnam Tourism (베트남 국가관광청)** — Hoi An — Vietnam Tourism · https://vietnam.travel/place-to-go/central-vietnam/hoi-an/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 호이안 구시가·등불 야경, 다낭 국제공항에서 차로 약 50분

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | html | 일치 | 74,853B | “연말 모임 준비, 이마트24에서 간편하게!” 이마트24, 연말 먹거리·주류 상품 강화 – 신세계그룹 뉴스룸 | https://www.shinsegaegroupnewsroom.com/emart24-bolsters-year-end-food-and-alcohol-offerings/ |
| 2 | 200 | html | 일치 | 72,637B | Fresh Food - 이마트24 | https://emart24.co.kr/goods/ff |
| 3 | 200 | html | 일치 | 77,425B | 차별화 상품 - 이마트24 | https://emart24.co.kr/goods/pl |
| 4 | 200 | html | 일치 | 34,049B | 공지사항(글보기) / 심리광장 / 고려대학교 심리학부 | https://psy.korea.ac.kr/NewsNEvent/NoticeView/3448 |
| 5 | 200 | html | 일치 | 26,848B | K2Web Wizard | https://counseling.korea.ac.kr/bbs/ba/140/275301/artclView.do |
| 6 | 200 | pdf | 일치 | 164,587B | PDF 6쪽 | https://library.korea.ac.kr/wp-content/uploads/2026/09/KU_2026-2%20AI%20guideline(ko).pdf |
| 7 | 200 | html | 일치 | 44,030B | 2026년 11월 소비자물가동향 / 보도자료 목록 / 보도자료 / 동향 : 소비자물가지수 | https://www.mods.go.kr/board.es?act=view&bid=213&list_no=448189&mainXml=Y&mid=b70203010000 |
| 8 | 200 | html | 일치 | 150,000B | '26.11월 소비자물가 동향 - 보도자료 / 브리핑룸 / 대한민국 정책브리핑 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156791898 |
| 9 | 200 | pdf | 일치 | 364,661B | PDF 4쪽 | https://www.mods.go.kr/boardDownload.es?bid=11751&list_no=448190&seq=1 |
| 10 | 200 | html | 일치 | 135,970B | Apple Introduces iPhone 5c—The Most Colorful iPhone Yet - Ap | https://www.apple.com/newsroom/2013/09/10Apple-Introduces-iPhone-5c-The-Most-Colorful-iPhone-Yet/ |
| 11 | 200 | html | 일치 | 121,657B | Apple, 가장 컬러풀한 iPhone 5c 공개 - Apple (KR) | https://www.apple.com/kr/newsroom/2013/09/10Apple-Introduces-iPhone-5c-The-Most-Colorful-iPhone-Yet/ |
| 12 | 200 | html | 일치 | 127,148B | Apple、iPhone 5cを発表―これまでで最もカラフルなiPhone - Apple (日本) | https://www.apple.com/jp/newsroom/2013/09/10Apple-Introduces-iPhone-5c-The-Most-Colorful-iPhone-Yet/ |
| 13 | 200 | html | 일치 | 81,949B | 모나용평:리프트&렌탈요금 | https://www.yongpyong.co.kr/kor/skiNboard/utilizationFee/rentCharge.do |
| 14 | 200 | html | 일치 | 57,357B | 모나용평:발왕산 관광케이블카 | https://www.yongpyong.co.kr/kor/convenience/leports/gondola.do |
| 15 | 200 | html | 일치 | 62,053B | 모나용평:모나용평 스키장 | https://yongpyong.co.kr/kor/skiNboard/introduce.do |
| 16 | 200 | html | 일치 | 116,488B | 모나용평 스키장> 여행지 / '열린 관광' 모두의 여행:대한민국 구석구석 | https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=8f33ac94-4c12-40e4-acc8-707fd5f2b9c0 |
| 17 | 200 | html | 일치 | 609,498B | 남이섬 입장요금 | https://www.namisum.com/276 |
| 18 | 200 | html | 일치 | 587,325B | 남이섬 운항시간 | https://www.namisum.com/275 |
| 19 | 200 | html | 일치 | 590,197B | 남이섬- VISITKOREA | https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=108551 |
| 20 | 200 | html | 일치 | 99,877B | AREX 직통열차 서비스 개요를 확인하세요 / AREX | https://www.airportrailroad.com/train/express/introduce |
| 21 | 200 | html | 일치 | 186,897B | 별마당도서관 소개 / 스타필드 코엑스몰 | https://www.starfield.co.kr/coexmall/starfieldLibrary/library.do |
| 22 | 200 | html | 일치 | 237,194B | 성수동 연무장길 / MZ세대 감성 복합문화거리 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/area/Yeonmujang-gil/KOP7u7jrk |
| 23 | 200 | html | 일치 | 226,783B | 서울스카이 / 서울 공식 관광정보 웹사이트 | https://korean.visitseoul.net/attractions/SeoulSky/KOPowtoyc |
| 24 | 200 | html | 일치 | 116,951B | 외옹치바다향기로> 여행지 / '열린 관광' 모두의 여행:대한민국 구석구석 | https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=034ff037-924e-4e15-8ad9-d0c0de59c2b8 |
| 25 | 200 | html | 일치 | 134,241B | 65년 만에 열린 비경 속초, 외옹치 바다향기로> 여행기사 / 한국관광100선:대한민국 구석구석 | https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=9988451b-a9b7-410b-9511-945dc8f5a3eb |
| 26 | 200 | html | 일치 | 93,456B | 관광 안내 / 설악케이블카 | https://www.sorakcablecar.co.kr/tour |
| 27 | 200 | html | 일치 | 116,381B | 척산온천지구> 여행지 :대한민국 구석구석 | https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=c2cd3fc8-60f9-4781-ad10-4d4a4f0f6854 |
| 28 | 200 | html | 일치 | 21,940B | 気象庁｜過去の気象データ検索 | https://www.data.jma.go.jp/stats/etrn/view/nml_sfc_ym.php?prec_no=91&block_no=47936&year=&month=&day=&view= |
| 29 | 200 | html | 일치 | 214,666B | 01 那覇空港駅｜ゆいレール | https://www.yui-rail.co.jp/routemap/nahakuko/?t=fare |
| 30 | 200 | html | 일치 | 84,578B | 沖縄美ら海水族館 - 沖縄の美ら海を、次の世代へ。- | https://churaumi.okinawa/ |
| 31 | 200 | html | 일치 | 380,340B | Onna Coast / VISIT OKINAWA JAPAN / Official Okinawa Travel G | https://visitokinawajapan.com/destinations/okinawa-main-island/northern-okinawa-main-island/onna-coast/ |
| 32 | 200 | html | 일치 | 673,349B | Sun World Ba Na Hill | https://sunworld.vn/en/banahills |
| 33 | 200 | html | 일치 | 238,545B | Sun World Ba Na Hills: Bảng giá năm 2026 / Cổng TTĐT thành p | https://danang.gov.vn/web/dng/-/sun-world-ba-na-hills-bang-gia-nam-2026 |
| 34 | 200 | html | 일치 | 74,621B | Da Nang City Travel Guide | https://vietnam.travel/place-to-go/south-central-coast-central-highlands/da-nang/ |
| 35 | 200 | html | 일치 | 67,190B | Hoi An / Vietnam Tourism | https://vietnam.travel/place-to-go/central-vietnam/hoi-an/ |

검증 시각 2026-12-31 19:13 KST · 35/35 HTTP 200 · 35/35 키워드 일치 · 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `churaumi.okinawa`, `counseling.korea.ac.kr`, `danang.gov.vn`, `emart24.co.kr`, `english.visitkorea.or.kr`, `korean.visitkorea.or.kr`, `korean.visitseoul.net`, `library.korea.ac.kr`, `psy.korea.ac.kr`, `sunworld.vn`, `vietnam.travel`, `visitokinawajapan.com`, `www.airportrailroad.com`, `www.apple.com`, `www.data.jma.go.jp`, `www.korea.kr`, `www.mods.go.kr`, `www.namisum.com`, `www.shinsegaegroupnewsroom.com`, `www.sorakcablecar.co.kr`, `www.starfield.co.kr`, `www.yongpyong.co.kr`, `www.yui-rail.co.jp`, `yongpyong.co.kr` — 한국 정부·공공기관·지자체, 공공 관광기관·대학·공기업, 기업·시설 공식 페이지, 해외 공공·공식 기관만 포함.
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 선정 기사에는 현재 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 패치에서는 건드리지 않음).

## 참고(판단 기록)

- **편의점 홈파티(`dpick-issue-20261222-07`)**: 신세계그룹 뉴스룸의 이마트24 보도자료(2026-12-21)로 박은영 셰프 협업 3종·가격·행사카드 30% 할인·정육·파스타 밀키트·‘꼬모’ 와인 할인을 확인했고, 이마트24 공식 상품 목록 2개 페이지로 판매 가격을 교차 확인했다. 세븐일레븐·CU·롯데마트 공식 누리집은 접속 차단·응답 지연으로 검증하지 못해 해당 수치는 출처로 넣지 않았다.
- **고려대 AI 부정행위(`dpick-issue-20261223-03`)**: 고려대학교 심리학부·글로벌경영전공의 ‘교내 시험 응시 유의사항 안내’ 공지(2026-12-09·12-11)와 고려대 AI 활용 가이드라인(2026-2학기) PDF를 부착했다. 기사 본문의 164명·120명·경찰 TF 47건 등 개별 수치는 공개 보도 기반이라 1차 공식 페이지로 확인되지 않아 인용 범위에 넣지 않았다.
- **고물가 장바구니(`dpick-issue-20261221-06`)**: 국가데이터처 ‘2026년 11월 소비자물가동향’(2026-12-02) 국문 보도자료·영문 보도자료 PDF와 대한민국 정책브리핑 게시본을 부착했다. 전년동월비 2.7% 상승, 생활물가지수 2.3% 상승, 외식·숙박(Restaurants and hotels) 3.0% 상승 수치로 본문의 고물가·외식비 부담 배경을 뒷받침한다.
- **아이폰 5c(`dpick-issue-20261221-09`)**: Apple Newsroom 미국·대한민국·일본 보도자료(2013-09-10/11)로 아이폰 5c의 5가지 색상, 폴리카보네이트 일체형 바디, 4인치 레티나 디스플레이·A6 칩·800만 화소 카메라 사양을 확인했다. 2010년대 패션 역주행 관련 업계 조사 수치는 공식 1차 출처가 없어 출처로 넣지 않았다.
- **평창 모나용평(`dpick-agoda-winter-20261221-03`)**: 모나용평 공식 리프트&렌탈요금(4·6·8시간권 79,000·89,000·99,000원), 발왕산 관광케이블카(1,458m·편도 3.7km·약 18분·왕복 27,000원), 스키장 제원(슬로프 28면·리프트 14기·레인보우파라다이스 5,600m)과 한국관광공사 모나용평 소개 페이지를 부착했다. 11월 22일 개장 공지는 이미지 위주라 키워드 검증을 통과하지 못해 뺐다.
- **남이섬·강촌(`dpick-inbound-kr-20261220-02`)**: 남이섬 공식 입장요금(19,000·16,000·13,000원, 12~3월 18:01 이후·08:00 이전 13,000원)과 운항시간(08:00~21:00, 10~20분 간격), 한국관광공사 영문 남이섬 페이지, 공항철도 AREX 직통열차(43분·51분·13,000원) 페이지를 부착했다. 엘리시안강촌 공식 누리집은 자바스크립트 셸만 반환해 제외했다.
- **성수동·코엑스(`dpick-inbound-kr-20261220-04`)**: 스타필드 코엑스몰 별마당도서관 공식 소개(10:30~22:00·2,800㎡·13m 서가), 서울관광재단의 성수 연무장길·서울스카이 페이지(10:30~22:00, 금~토 23:00, 어른 33,000원), 공항철도 AREX 페이지를 부착했다.
- **속초(`dpick-agoda-winter-20261221-02`)**: 한국관광공사의 외옹치바다향기로 여행지·여행기사(1.74km·850m·890m, 4개 테마 코스, 무료), 설악케이블카 공식 관광안내(권금성·속초관광수산시장·아바이마을), 척산온천지구 소개(53℃ 알칼리성 온천수)를 부착했다.
- **오키나와(`dpick-agoda-winter-20261221-04`)**: 일본 기상청 나하 평년값(1991~2020년, 12월 19.0℃·1월 17.3℃·2월 17.5℃), ゆいレール 那覇空港駅 운임표(290엔), 沖縄美ら海水族館 공식, 오키나와 관광회의국 Onna Coast 페이지(만좌모, 공항에서 차로 약 1시간)를 부착했다.
- **다낭·호이안(`dpick-travel-batch2-20261220-04`)**: Sun World Ba Na Hills 공식 페이지(운영 08:00~22:00, 3일 유효), 다낭시 공식 포털의 2026년 요금표(성인 1,000,000동·3일 연속 유효), 베트남 국가관광청의 다낭·호이안 페이지(미케비치·골든브리지·호이안 등불·공항에서 50분)를 부착했다. 베트남 전자비자 누리집은 자바스크립트 셸이라 제외했다.
- **한계**: 상시 안내·공식 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·일정·요금·제도를 뒷받침하는 1차 공공·공식 출처만 수록했다.

