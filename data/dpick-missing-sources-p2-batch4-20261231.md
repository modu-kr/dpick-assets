# 디픽넷 출처(sources) 없는 P2 기사 4차 공식 출처 보강 팩 (2026-12-31)

- **패치 파일**: `data/dpick-missing-sources-p2-batch4-20261231.json` (schema `dpick-patch/missing-sources-p2-pack-v1`, kind `missing-sources-p2-batch4`), 이 문서(`data/dpick-missing-sources-p2-batch4-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-31T08:31:39Z` · 기사 **447편** · SHA-256 `a98571689d5c1bb4…`
- **검증 시각**: 2026-12-31 19:35 KST · 출처 URL **29/29 HTTP 200** · 페이지 키워드 **29/29 일치**
- **상태**: 스테이징 산출물 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P2 83건 중 이미 라이브에 sources 가 채워진 24건과 thin-expand 11차 중복 1건, P2 1·2·3차 팩(30건)을 뺀 28건에서 **10건(travel 6 · issue 2 · shop 2)**에 공식 출처 **39건**을 부착. P1 팩 1~4차·P2 1~3차 팩·thin-expand 1~11차와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261220-10` | 라이프스타일·겨울 취미 | issue | 2026-12-20 | 1,073자 | **4** | 4/4 |
| 2 | `dpick-issue-20261221-08` | 글로벌 문화·트렌드 | issue | 2026-12-21 | 572자 | **3** | 3/3 |
| 3 | `dpick-iherb-20261220-03-probiotics-gut-immunity` | 쇼핑·추천템 | shop | 2026-12-20 | 1,931자 | **4** | 4/4 |
| 4 | `dpick-iherb-20261220-04-collagen-winter-skin` | 쇼핑·추천템 | shop | 2026-12-20 | 1,894자 | **4** | 4/4 |
| 5 | `dpick-adpick-20261220-01-tripcom-winter-flight-hotel` | 여행 | travel | 2026-12-20 | 1,373자 | **4** | 4/4 |
| 6 | `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours` | 여행 | travel | 2026-12-20 | 1,336자 | **4** | 4/4 |
| 7 | `bangkok-trip-checklist-hotel-cruise-esim-en` | Travel | travel | 2026-12-20 | 4,010자 | **4** | 4/4 |
| 8 | `bangkok-trip-checklist-hotel-cruise-esim-th` | ท่องเที่ยว | travel | 2026-12-20 | 4,074자 | **4** | 4/4 |
| 9 | `bangkok-hotel-chaophraya-dinner-cruise-th` | ท่องเที่ยว | travel | 2026-12-20 | 3,332자 | **4** | 4/4 |
| 10 | `osaka-amazing-pass-guide-th` | ท่องเที่ยว | travel | 2026-12-20 | 2,816자 | **4** | 4/4 |

합계: 기사 10편(travel 6 · issue 2 · shop 2, ko 6 · en 1 · th 3) · 1차 출처 **39건**(고유 URL 29개) · 전 URL HTTP 200 · 키워드 일치 29/29.

## 선정 기준과 제외

- 모집단: `data/dpick-missing-sources-triage-20261231.json`(commit `6ab7c9f3`) P2-공식 판매처·기관 확인 필요 83건(issue 23 · shop 31 · travel 29).
- 이미 라이브에 sources 가 채워진 P2 24건(thin-expand 배치 적용분)은 제외.
- 남은 P2 59건(issue 12 · shop 23 · travel 24) 중 thin-expand 11차가 다룬 `dpick-issue-20261220-07` 1건을 중복으로 제외 → 선정 가능 58건.
- P2 1차 팩(`e6a23740`, 10건)·P2 2차 팩(`c1c651bb`, 10건)·P2 3차 팩(`f158d750`, 10건)이 선점한 기사 id 를 제외 → 이번 배치 후보 **28건(shop 20 · travel 6 · issue 2)**. 이 중 10건(travel 6·issue 2·shop 2)을 선정하고 나머지 18건(shop 18)은 다음 배치로 남긴다.
- 선정 10건은 모두 라이브 `sources` 0건·`checkedAtKst` 없음, P2, index 상태임을 확인했다.
- 제외(P2 3차 팩 `f158d750` 선점 10건): `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview`, `dpick-agoda-winter-20261221-05-nhatrang-winter-resort`, `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort`, `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan`, `osaka-amazing-pass-guide-en`, `bangkok-trip-checklist-hotel-cruise-esim`, `bangkok-hotel-chaophraya-dinner-cruise-en`, `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3`, `dpick-iherb-20261220-02-omega3-retg-eye-lutein`, `dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex`
- 제외(P2 2차 팩 `c1c651bb` 선점 10건): `dpick-issue-20261222-07`, `dpick-issue-20261223-03`, `dpick-issue-20261221-06`, `dpick-issue-20261221-09`, `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort`, `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip`, `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass`, `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea`, `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort`, `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill`
- 제외(P2 1차 팩 `e6a23740` 선점 10건): `dpick-issue-20261220-02`, `dpick-issue-20261220-04`, `dpick-issue-20261220-06`, `dpick-issue-20261220-08`, `dpick-issue-20261222-10`, `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim`, `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan`, `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour`, `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli`, `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong`
- 제외(1차 P1 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(2차 P1 팩 `43ee0a1f` 선점 8건): `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger`, `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle`, `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater`, `dpick-finance-tips-20261220-01-yearend-card-rent-medical`, `dpick-finance-tips-20261220-02-isa-2026-2027`, `dpick-finance-tips-20261220-04-severance-irp`, `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed`
- 제외(3차 P1 팩 `7cd2d560` 선점 10건): `korea-net-salary-severance-calculator-2026`, `korea-net-salary-severance-calculator-2026-en`, `korea-net-salary-severance-calculator-2026-th`, `korea-online-shopping-foreigner-checklist`, `korea-online-shopping-foreigner-checklist-en`, `korea-online-shopping-foreigner-checklist-th`, `korea-severance-pay-minimum-wage-calculator-en`, `korea-severance-pay-minimum-wage-calculator-th`, `korea-housing-acquisition-tax-calculator-en`, `korea-housing-acquisition-tax-calculator-th`
- 제외(4차 P1 팩 `bc232c906c` 선점 7건): `dpick-issue-20261220-03`, `dpick-issue-20261220-09`, `dpick-issue-20261223-02`, `dpick-issue-20261223-05`, `dpick-original-20261220-winter-car-care`, `dpick-finance-tips-20261220-03-deposit-100m-split`, `dpick-original-20261221-lunch-tip`
- 짧은 기사 보강(thin-expand) 배치 1~11차 기사 id 51건과 대조해 선정 10건은 **중복 0건**.
- 다음 배치 후보 18건: `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket`, `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector`, `dpick-adpick-20261220-03-gmarket-bulk-essentials`, `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump`, `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping`, `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift`, `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster`, `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern`, `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer`, `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances`, `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery`, `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets`, `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets`, `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books`, `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker`, `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager`, `dpick-coupang-winter-20261221-06-hululu-heated-car-seat`, `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp`

### curl HTTP 200·키워드 검증에서 빠진 후보(참고)

- `dpick-issue-20261221-08` · Cambridge University Press & Assessment (cambridge.org 뉴스) — cambridge.org/news-and-insights/human-is-Cambridge-dictionary-word-of-the-year-2026 가 HTTP 403으로 차단되어 사용하지 못했고, 대신 같은 발표를 담은 cambridgeenglish.org 공식 뉴스·dictionaryblog.cambridge.org 공식 블로그·dictionary.cambridge.org 뜻풀이 페이지로 검증했다.
- `dpick-iherb-20261220-03-probiotics-gut-immunity` · iHerb 제품 페이지(LactoBif 30·5) · California Gold Nutrition 공식 사이트 — iHerb 제품 페이지(아이허브 64009·64006)와 californiagoldnutrition.com 이 HTTP 403(Cloudflare 봇 차단)으로 열리지 않아 제품 라벨 수치를 원문으로 대조하지 못했고, CFU·균주·면역 약자 주의·항생제 관련 기준은 NIH ODS·NHS·ISAPP 1차 기관 자료로 검증했다.
- `dpick-iherb-20261220-04-collagen-winter-skin` · iHerb 제품 페이지(CollagenUP 206g·464g) · California Gold Nutrition 공식 사이트 — iHerb 제품 페이지(아이허브 64903·64902)와 californiagoldnutrition.com 이 HTTP 403으로 차단되어 라벨 수치(마린 콜라겐 5g·히알루론산 60mg·비타민C 90mg)를 제품 페이지로 확인하지 못했고, 콜라겐 펩타이드 안전성·비타민C 90mg·생선 알레르기 기준은 NIH MedlinePlus·NIH ODS 1차 자료로 검증했다.
- `dpick-adpick-20261220-01-tripcom-winter-flight-hotel` · Trip.com Map View 도움말 (www.trip.com) — www.trip.com/ask/questions/trip.com-map-view.html 이 HTTP 404여서 같은 내용의 us.trip.com 도움말 페이지를 사용했다.
- `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours` · USJ(유니버설 스튜디오 재팬) · 도쿄 디즈니 리조트 · 시부야 스카이 공식 페이지 — USJ 공식 페이지(usj.co.jp)와 시부야 스카이 공식 티켓 페이지는 HTTP 200이지만 자바스크립트 껍데기만 내려와 본문 키워드 확인이 불가능했고, 도쿄 디즈니 리조트 공식 페이지(tokyodisneyresort.jp)는 응답 없음(000), 썬월드 바나힐(banahills.sunworld.vn/en/)은 HTTP 404였다. 대신 기사에서 소개한 가든스 바이 더 베이·나이트 사파리·Chao Phraya Princess·오사카 주유패스 공식 페이지로 검증했다.
- `dpick-iherb-20261220-04-collagen-winter-skin` · MedlinePlus Fish Allergy (medlineplus.gov/fishallergy.html) — 해당 URL이 HTTP 404여서 같은 기관의 MedlinePlus Food Allergy(식품 알레르기) 페이지로 대체했다.
- `dpick-issue-20261220-10` · 종로구청 보도자료 · 시네코 스튜디오 인스타그램 공지 — 2026-2027 서촌 얀바밍의 전시 기간(2027-01-30)과 55그루·70여 명 수치를 직접 담은 종로구청 공개 보도자료를 찾지 못했고(사이트 검색 0건), 인스타그램 공지는 로그인 벽으로 원문 확인이 불가능했다. 종로구주민소통센터 공식 기록(모집 공지·2026 후기·마을 아카이브)과 종로구립 종로노인종합복지관 공식 소식으로 프로젝트·협업 기관·2023년 시작·2026년 경복궁 돌담길 참여를 검증했다.

## 기사별 출처 보강안

### 1. `dpick-issue-20261220-10` — 뜨개질에 차 한 잔…집에서 즐기는 '얀바밍'과 '30일 티 챌린지'

- URL: https://dpick.net/articles/dpick-issue-20261220-10 · kind `issue` · 분야 **라이프스타일·겨울 취미** · 발행 `2026-12-20T18:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **종로구주민소통센터** — 모집 [종로구주민소통센터 x 시네코 스튜디오] 서촌 얀바밍 SEOCHON YARNBOMBING 참여자 모집 · https://jongnomaja.kr/notice/?bmode=view&idx=167294704 · 게시/기준 2025-08-12
     - 인용: 종로구주민소통센터와 시네코 스튜디오가 함께하는 서촌 얀바밍 프로젝트가 직접 뜬 뜨개 작품으로 가로수를 꾸미는 참여형 공공예술이며, 뜨개질에 관심 있는 종로구민 누구나 참여한다는 공식 안내
  2. **종로구주민소통센터** — 주민과 함께 만든 '서촌 얀바밍 프로젝트' 후기(2026.2.28.) · https://jongnomaja.kr/news/?bmode=view&idx=170283607 · 게시/기준 2026-02-28
     - 인용: 종로구주민소통센터가 시네코 스튜디오·로컬 브랜드 댄싱그랜마·상명대·서촌 주민을 연결해 얀바밍 프로젝트를 진행했고, 얀바밍이 뜨개 작품으로 거리의 나무를 감싸는 활동이라는 설명
  3. **종로구주민소통센터 마을 아카이브** — [기록] 겨울 나뭇가지에 손끝에서 피어난 예술의 온기 (기록: 김소연, 이경옥) · https://jongnomaja.kr/writing/?bmode=view&idx=168809393 · 게시/기준 2025-11-28
     - 인용: 시네코 스튜디오 허신혜 대표가 2022년 뉴욕 여행에서 얀바밍에 영감을 받았고 2023년 11월부터 서촌 얀바밍을 시작했으며 종로구 주민소통센터·댄싱그랜마가 지원했다는 인터뷰 기록
  4. **종로구립 종로노인종합복지관** — [지역복지활성화] 경희궁자이3단지경로당 회원과 이웃이 함께한 '얀바밍 프로젝트' · https://www.jongnonoin.or.kr/bbs/board.php?bo_table=0707&wr_id=2976 · 게시/기준 2026-11-26
     - 인용: 2026년에도 경로당 뜨개질 모임 어르신과 지역주민이 종로구주민소통센터와 연계한 '서촌 얀바밍' 캠페인에 동참해 경복궁 돌담길 가로수에 작품을 설치했다는 소식

### 2. `dpick-issue-20261221-08` — 2026 올해의 단어 '휴먼(Human)'…AI 콘텐츠 홍수 속 다시 귀해진 '사람의 손길'

- URL: https://dpick.net/articles/dpick-issue-20261221-08 · kind `issue` · 분야 **글로벌 문화·트렌드** · 발행 `2026-12-21T07:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Cambridge University Press & Assessment (Cambridge English)** — Human is the Cambridge Dictionary Word of the Year 2026 · https://www.cambridgeenglish.org/news/view/human-is-the-cambridge-dictionary-word-of-the-year-2026/ · 게시/기준 2026-11-18
     - 인용: 케임브리지 사전이 'human'을 2026 올해의 단어로 선정했고, AI가 사람과 기계의 경계를 흐리는 가운데 '인간'을 다시 묻는 흐름을 반영했다는 공식 발표
  2. **Cambridge Dictionary Blog (Cambridge University Press & Assessment)** — Cambridge Dictionary Word of the Year 2026: Human · https://dictionaryblog.cambridge.org/2026/11/18/word-of-the-year-2026/ · 게시/기준 2026-11-18
     - 인용: 케임브리지 사전 편집팀이 2026년 올해의 단어로 'human'을 발표하며 AI 시대에 인간의 창의성·연결·진정성이 다시 주목받는다고 설명한 공식 블로그
  3. **Cambridge Dictionary** — human adjective — definition, pictures, pronunciation and usage notes · https://dictionary.cambridge.org/dictionary/english/human · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 케임브리지 사전의 human 뜻풀이 — '신·동물·기계와 대비되는, 사람이 지닌 특성과 결점, 감정을 가진'

### 3. `dpick-iherb-20261220-03-probiotics-gut-immunity` — LactoBif 30(30억 CFU)·LactoBif 5(5억 CFU) — 아이허브 프로바이오틱스 60캡슐 함량·보관·복용 간격

- URL: https://dpick.net/articles/dpick-iherb-20261220-03-probiotics-gut-immunity · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Probiotics — Health Professional Fact Sheet · https://ods.od.nih.gov/factsheets/Probiotics-HealthProfessional/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 유산균의 생존 균수는 라벨의 CFU(콜로니 형성 단위)로 표시되며, 균주·함량·복용법 표기가 제품마다 달라 해석에 주의가 필요하다는 NIH ODS 전문가용 팩트시트
  2. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Probiotics — Consumer Fact Sheet · https://ods.od.nih.gov/factsheets/Probiotics-Consumer/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: CFU 표기가 제품의 활성 미생물 수를 나타내며, 면역 체계가 약하거나 중증 질환이 있는 사람은 세균 감염 등 문제가 생길 수 있어 주의가 필요하다는 소비자용 팩트시트
  3. **영국 국민보건서비스(NHS)** — Probiotics — NHS · https://www.nhs.uk/conditions/probiotics/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 유산균은 살아 있는 박테리아와 효모이며, 기존 질환이 있거나 면역 체계가 약한 사람은 유산균 보충제를 먹기 전 의사와 상의하라는 NHS 안내
  4. **국제 프로바이오틱스·프리바이오틱스 과학협회(ISAPP)** — Probiotics — ISAPP resource (Updated December 16, 2026) · https://isappscience.org/resource/probiotics/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: ISAPP이 정의한 프로바이오틱스 — 충분한 양을 섭취했을 때 건강상 이점을 주는 살아 있는 미생물 균주라는 설명

### 4. `dpick-iherb-20261220-04-collagen-winter-skin` — CollagenUP 마린 콜라겐 5g·히알루론산 60mg·비타민C 90mg — 206g·464g 용량과 섭취 방법

- URL: https://dpick.net/articles/dpick-iherb-20261220-04-collagen-winter-skin · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:55:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **미국 국립의학도서관 MedlinePlus (NIH)** — Collagen Peptides: MedlinePlus Supplements · https://medlineplus.gov/druginfo/natural/1606.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 콜라겐 펩타이드는 경구 섭취 시 하루 최대 10g·6개월까지 안전하게 사용될 만큼 대체로 안전하며, 노인·건조한 피부의 피부 수분·탄력 개선에 '아마도 효과 있음'으로 평가된다는 NIH MedlinePlus 정보
  2. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Vitamin C — Health Professional Fact Sheet · https://ods.od.nih.gov/factsheets/VitaminC-HealthProfessional/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 비타민C가 콜라겐 생합성에 필요하며 성인 남성 권장섭취량(RDA)이 90mg/일이고, FDA의 성인·4세 이상 비타민C 일일 기준값(DV)도 90mg이라는 NIH ODS 팩트시트
  3. **미국 국립보건원 식이보충제 사무국(NIH ODS)** — Vitamin C — Consumer Fact Sheet · https://ods.od.nih.gov/factsheets/VitaminC-Consumer/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 성인 남성 비타민C 하루 권장량 90mg, 성인 여성 75mg 안내
  4. **미국 국립의학도서관 MedlinePlus (NIH)** — Food Allergy: MedlinePlus · https://medlineplus.gov/foodallergy.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 생선이 주요 식품 알레르기 원인 중 하나로, 알레르기가 있으면 해당 식품을 피하는 것이 유일한 예방법이라는 NIH MedlinePlus 안내

### 5. `dpick-adpick-20261220-01-tripcom-winter-flight-hotel` — 겨울 항공권·호텔, 따로 찾다 비싸질까 봐 — 트립닷컴에서 한 번에 비교하는 법

- URL: https://dpick.net/articles/dpick-adpick-20261220-01-tripcom-winter-flight-hotel · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:45:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Trip.com 공식** — Customer Service Guarantee | Trip.com · https://www.trip.com/pages/customer-service/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 트립닷컴이 24/7 고객지원, 결제 후 예약 금액 보장(Price Guarantee), 항공+호텔 무료취소 보장, 도착 시 객실 미제공 시 첫날 1박 요금 한도 차액 보상 등을 공식 안내
  2. **Trip.com 공식** — 6 ways Trip.com offers outstanding service | Trip.com · https://www.trip.com/pages/service/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 트립닷컴 고객지원이 한국어를 포함한 여러 언어로 연중무휴 24시간 운영된다는 공식 안내
  3. **Trip.com 공식** — How to Set Price Alert and Save on Cheap Flights | Trip.com · https://www.trip.com/ask/questions/trip.com-price-alert.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 트립닷컴 무료 가격 알림 기능 — 희망 노선·날짜·목표가를 설정하면 가격이 내려갈 때 앱 푸시·이메일로 알려준다는 안내
  4. **Trip.com 공식** — How to Find Cheap Flights with Trip.com Map View? | Trip.com · https://us.trip.com/ask/questions/trip.com-map-view.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 트립닷컴 지도(Map View)에서 여러 목적지의 실시간 항공권 가격을 한 화면에 비교하고 가격 알림과 함께 쓸 수 있다는 안내

### 6. `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours` — 일본·동남아 입장권·투어는 도착 전에 미리 — KKday로 줄 서는 시간 줄이는 법

- URL: https://dpick.net/articles/dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours · kind `travel` · 분야 **여행** · 발행 `2026-12-20T13:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Gardens by the Bay(싱가포르 국립정원) 공식** — Flower Dome | Gardens by the Bay · https://www.gardensbythebay.com.sg/en/things-to-do/attractions/flower-dome.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 가든스 바이 더 베이 플라워돔 공식 안내(입장권·운영시간·정원 전시) — 기사에서 소개한 가든스 바이 더 베이 입장권 상품의 대상 시설
  2. **Mandai Wildlife Reserve 나이트 사파리 공식** — Night Safari Singapore | Mandai Wildlife Reserve · https://www.mandai.com/en/night-safari.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 싱가포르 나이트 사파리 공식 안내(야간 동물원 입장권·운영 정보)
  3. **Chao Phraya Princess(Tristar Floating Restaurant) 공식** — Chao Phraya Princess Dinner Cruise Thailand — Bangkok Cruise · https://www.chaophrayaprincess.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 짜오프라야 프린세스 디너 크루즈 공식 안내 — 기사에서 소개한 방콕 차오프라야 프린세스 리버크루즈+디너 뷔페 상품의 대상(짜오프라야강 야경 크루즈, 라이브 음악·국제 뷔페 포함)
  4. **스루토 간사이(SURUTTO KANSAI) 오사카 주유패스 공식** — SURUTTO KANSAI【OSAKA AMAZING PASS】 — 공식 사이트 · https://osaka-amazing-pass.com/en/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오사카 주유패스 공식 사이트 — 기사에서 소개한 오사카 주유패스 1일권·2일권 상품의 대상(약 40개 관광지 입장, 전철·버스 승차 포함)

### 7. `bangkok-trip-checklist-hotel-cruise-esim-en` — Bangkok Pre-Trip Checklist: Hotel, Chao Phraya Dinner Cruise & eSIM in One Place

- URL: https://dpick.net/en/articles/bangkok-trip-checklist-hotel-cruise-esim · kind `travel` · 분야 **Travel** · 발행 `2026-12-20T14:55:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **태국 왕실재산국 The Grand Palace 공식** — Practical Information | The Grand Palace — Dress Code·Opening Hours · https://www.royalgrandpalace.th/en/visit/practical-information · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 그랜드 팰리스 복장 규정(민소매·반바지·찢어진 바지 등 불가)과 개방시간(매일 8:30~15:30) 공식 안내
  2. **태국 왕실재산국 The Grand Palace 공식** — 4 Ways to sell tickets | The Grand Palace — 500 Baht for Foreigners · https://www.royalgrandpalace.th/en/buy-ticket · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외국인 입장권 500바트에 그랜드 팰리스·왓 프라깨우(에메랄드 사원)·퀸 시리킷 직물박물관 관람이 포함된다는 공식 안내
  3. **Chao Phraya Princess(Tristar Floating Restaurant) 공식** — Chao Phraya Princess Dinner Cruise Thailand — Bangkok Cruise · https://www.chaophrayaprincess.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 짜오프라야 프린세스 디너 크루즈 공식 안내 — 기사에서 소개한 방콕 차오프라야 프린세스 리버크루즈+디너 뷔페 상품의 대상(짜오프라야강 야경 크루즈, 라이브 음악·국제 뷔페 포함)
  4. **Airalo 공식** — Thailand eSIM — Airalo 공식 상품 페이지 · https://www.airalo.com/thailand-esim · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 태국 eSIM 공식 상품 페이지(7일 등 기간별 요금제 판매 확인 — 기사 참고가는 2026-12-20 기준으로 결제 시점에 달라질 수 있음)

### 8. `bangkok-trip-checklist-hotel-cruise-esim-th` — เช็กอีกรอบก่อนไปกรุงเทพฯ: จองโรงแรม ล่องเรือดินเนอร์เจ้าพระยา และ eSIM ให้ครบในที่เดียว

- URL: https://dpick.net/th/articles/bangkok-trip-checklist-hotel-cruise-esim · kind `travel` · 분야 **ท่องเที่ยว** · 발행 `2026-12-20T14:55:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **태국 왕실재산국 The Grand Palace 공식** — Practical Information | The Grand Palace — Dress Code·Opening Hours · https://www.royalgrandpalace.th/en/visit/practical-information · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 그랜드 팰리스 복장 규정(민소매·반바지·찢어진 바지 등 불가)과 개방시간(매일 8:30~15:30) 공식 안내
  2. **태국 왕실재산국 The Grand Palace 공식** — 4 Ways to sell tickets | The Grand Palace — 500 Baht for Foreigners · https://www.royalgrandpalace.th/en/buy-ticket · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외국인 입장권 500바트에 그랜드 팰리스·왓 프라깨우(에메랄드 사원)·퀸 시리킷 직물박물관 관람이 포함된다는 공식 안내
  3. **Chao Phraya Princess(Tristar Floating Restaurant) 공식** — Chao Phraya Princess Dinner Cruise Thailand — Bangkok Cruise · https://www.chaophrayaprincess.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 짜오프라야 프린세스 디너 크루즈 공식 안내 — 기사에서 소개한 방콕 차오프라야 프린세스 리버크루즈+디너 뷔페 상품의 대상(짜오프라야강 야경 크루즈, 라이브 음악·국제 뷔페 포함)
  4. **Airalo 공식** — Thailand eSIM — Airalo 공식 상품 페이지 · https://www.airalo.com/thailand-esim · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 태국 eSIM 공식 상품 페이지(7일 등 기간별 요금제 판매 확인 — 기사 참고가는 2026-12-20 기준으로 결제 시점에 달라질 수 있음)

### 9. `bangkok-hotel-chaophraya-dinner-cruise-th` — โรงแรมกรุงเทพราคาถูก + ล่องเรือดินเนอร์เจ้าพระยา: แพลนเที่ยวกรุงเทพ 1 วัน

- URL: https://dpick.net/th/articles/bangkok-hotel-chaophraya-dinner-cruise · kind `travel` · 분야 **ท่องเที่ยว** · 발행 `2026-12-20T15:05:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **태국 왕실재산국 The Grand Palace 공식** — Practical Information | The Grand Palace — Dress Code·Opening Hours · https://www.royalgrandpalace.th/en/visit/practical-information · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 그랜드 팰리스 복장 규정(민소매·반바지·찢어진 바지 등 불가)과 개방시간(매일 8:30~15:30) 공식 안내
  2. **태국 왕실재산국 The Grand Palace 공식** — 4 Ways to sell tickets | The Grand Palace — 500 Baht for Foreigners · https://www.royalgrandpalace.th/en/buy-ticket · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 외국인 입장권 500바트에 그랜드 팰리스·왓 프라깨우(에메랄드 사원)·퀸 시리킷 직물박물관 관람이 포함된다는 공식 안내
  3. **Chao Phraya Princess(Tristar Floating Restaurant) 공식** — Chao Phraya Princess Dinner Cruise Thailand — Bangkok Cruise · https://www.chaophrayaprincess.com/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 짜오프라야 프린세스 디너 크루즈 공식 안내 — 기사에서 소개한 방콕 차오프라야 프린세스 리버크루즈+디너 뷔페 상품의 대상(짜오프라야강 야경 크루즈, 라이브 음악·국제 뷔페 포함)
  4. **Airalo 공식** — Thailand eSIM — Airalo 공식 상품 페이지 · https://www.airalo.com/thailand-esim · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 태국 eSIM 공식 상품 페이지(7일 등 기간별 요금제 판매 확인 — 기사 참고가는 2026-12-20 기준으로 결제 시점에 달라질 수 있음)

### 10. `osaka-amazing-pass-guide-th` — บัตร Osaka Amazing Pass วิธีใช้ + แพลนเที่ยวโอซาก้า 1 วัน

- URL: https://dpick.net/th/articles/osaka-amazing-pass-guide · kind `travel` · 분야 **ท่องเที่ยว** · 발행 `2026-12-20T15:10:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:35 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **스루토 간사이(SURUTTO KANSAI) 오사카 주유패스 공식** — 1day/2day | OSAKA AMAZING PASS · https://osaka-amazing-pass.com/en/howto_about_1day.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 1day ¥3,500·2day ¥5,000, 오사카 메트로·오사카 시영버스 등 무제한 승차와 약 40곳 관광시설 입장, 이용일 3:00~다음 날 2:59 유효
  2. **스루토 간사이(SURUTTO KANSAI) 오사카 주유패스 공식** — SURUTTO KANSAI【OSAKA AMAZING PASS】 — 공식 사이트 · https://osaka-amazing-pass.com/en/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오사카 주유패스 공식 사이트 — 기사에서 소개한 오사카 주유패스 1일권·2일권 상품의 대상(약 40개 관광지 입장, 전철·버스 승차 포함)
  3. **오사카성 천수각(大阪城天守閣) 공식** — 大阪城天守閣 — 오사카성 천수각 공식 안내 · https://www.osakacastle.net/?lang=en · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 오사카성 천수각 공식 운영 안내(오전 9시~오후 6시, 마지막 입장 17:30, 12/28~1/1 휴관)
  4. **아베노 하루카스(긴테쓰부동산) 공식** — Facility information | ABENO HARUKAS OBSERVATORY (Harukas 300) · https://www.abenoharukas-300.jp/en/observatory/guide.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 하루카스 300 전망대가 지상 약 300m 아베노 하루카스 58~60층에 있으며 60층에서 오사카 전경을 360도로 볼 수 있다는 공식 안내

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | html | 일치 | 322,685B | 🌳🧶 [종로구주민소통센터 x 시네코 스튜디오]서촌 얀바밍 SEOCHON YARNBOMBING 참여자 모집 : | https://jongnomaja.kr/notice/?bmode=view&idx=167294704 |
| 2 | 200 | html | 일치 | 331,806B | 주민과 함께 만든'서촌 얀바밍 프로젝트' 후기(2026.2.28.) : 종로구주민소통센터 | https://jongnomaja.kr/news/?bmode=view&idx=170283607 |
| 3 | 200 | html | 일치 | 427,995B | [기록] 겨울 나뭇가지에 손끝에서 피어난 예술의 온기 (기록: 김소연, 이경옥) : 마을 아카이브 | https://jongnomaja.kr/writing/?bmode=view&idx=168809393 |
| 4 | 200 | html | 일치 | 42,624B | [지역복지활성화] 경희궁자이3단지경로당 회원과 이웃이 함께한 ‘얀바밍 프로젝트’ > 복지관 동향 / 종로구립 | https://www.jongnonoin.or.kr/bbs/board.php?bo_table=0707&wr_id=2976 |
| 5 | 200 | html | 일치 | 72,299B | Human is the Cambridge Dictionary Word of the Year 2026 | https://www.cambridgeenglish.org/news/view/human-is-the-cambridge-dictionary-word-of-the-year-2026/ |
| 6 | 200 | html | 일치 | 64,306B | Cambridge Dictionary Word of the Year 2026: Human | https://dictionaryblog.cambridge.org/2026/11/18/word-of-the-year-2026/ |
| 7 | 200 | html | 일치 | 368,648B | HUMAN / English meaning - Cambridge Dictionary | https://dictionary.cambridge.org/dictionary/english/human |
| 8 | 200 | html | 일치 | 301,015B | Probiotics - Health Professional Fact Sheet | https://ods.od.nih.gov/factsheets/Probiotics-HealthProfessional/ |
| 9 | 200 | html | 일치 | 133,252B | Probiotics - Consumer | https://ods.od.nih.gov/factsheets/Probiotics-Consumer/ |
| 10 | 200 | html | 일치 | 21,512B | Probiotics - NHS | https://www.nhs.uk/conditions/probiotics/ |
| 11 | 200 | html | 일치 | 232,507B | Probiotics - International Scientific Association for Probio | https://isappscience.org/resource/probiotics/ |
| 12 | 200 | html | 일치 | 65,701B | Collagen Peptides: MedlinePlus Supplements | https://medlineplus.gov/druginfo/natural/1606.html |
| 13 | 200 | html | 일치 | 314,736B | Vitamin C - Health Professional Fact Sheet | https://ods.od.nih.gov/factsheets/VitaminC-HealthProfessional/ |
| 14 | 200 | html | 일치 | 153,216B | Vitamin C - Consumer | https://ods.od.nih.gov/factsheets/VitaminC-Consumer/ |
| 15 | 200 | html | 일치 | 156,482B | Food Allergy / Anaphylaxis / Food Allergies / MedlinePlus | https://medlineplus.gov/foodallergy.html |
| 16 | 200 | html | 일치 | 467,102B | Customer Service Guarantee / Trip.com | https://www.trip.com/pages/customer-service/ |
| 17 | 200 | html | 일치 | 51,722B | 6 ways Trip.com offers outstanding service | https://www.trip.com/pages/service/ |
| 18 | 200 | html | 일치 | 573,918B | How to Set Price Alert and Save on Cheap Flights / Trip.com | https://www.trip.com/ask/questions/trip.com-price-alert.html |
| 19 | 200 | html | 일치 | 468,211B | How to Find Cheap Flights with Trip.com Map View? / Trip.com | https://us.trip.com/ask/questions/trip.com-map-view.html |
| 20 | 200 | html | 일치 | 181,511B | Flower Dome | https://www.gardensbythebay.com.sg/en/things-to-do/attractions/flower-dome.html |
| 21 | 200 | html | 일치 | 200,585B | Night Safari Singapore / Mandai Wildlife Reserve | https://www.mandai.com/en/night-safari.html |
| 22 | 200 | html | 일치 | 39,443B | Chao Phraya Princess Dinner Cruise Thailand - Bangkok Cruise | https://www.chaophrayaprincess.com/ |
| 23 | 200 | html | 일치 | 17,222B | Allows you entry into approximately 40 sightseeing spots! Al | https://osaka-amazing-pass.com/en/ |
| 24 | 200 | html | 일치 | 84,750B | Practical Information / The Grand Palace | https://www.royalgrandpalace.th/en/visit/practical-information |
| 25 | 200 | html | 일치 | 77,636B | 4 Ways to sell tickets / The Grand Palace | https://www.royalgrandpalace.th/en/buy-ticket |
| 26 | 200 | html | 일치 | 663,654B | Thailand eSIM, from $4.00 USD / World’s first eSIM store · A | https://www.airalo.com/thailand-esim |
| 27 | 200 | html | 일치 | 18,671B | 1day/2day / 【OSAKA AMAZING PASS】 | https://osaka-amazing-pass.com/en/howto_about_1day.html |
| 28 | 200 | html | 일치 | 14,139B | 大阪城天守閣 | https://www.osakacastle.net/?lang=en |
| 29 | 200 | html | 일치 | 41,725B | Facility information / ABENO HARUKAS OBSERVATORY / ABENO HAR | https://www.abenoharukas-300.jp/en/observatory/guide.html |

검증 시각 2026-12-31 19:35 KST · 29/29 HTTP 200 · 29/29 키워드 일치 · 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `dictionary.cambridge.org`, `dictionaryblog.cambridge.org`, `isappscience.org`, `jongnomaja.kr`, `medlineplus.gov`, `ods.od.nih.gov`, `osaka-amazing-pass.com`, `us.trip.com`, `www.abenoharukas-300.jp`, `www.airalo.com`, `www.cambridgeenglish.org`, `www.chaophrayaprincess.com`, `www.gardensbythebay.com.sg`, `www.jongnonoin.or.kr`, `www.mandai.com`, `www.nhs.uk`, `www.osakacastle.net`, `www.royalgrandpalace.th`, `www.trip.com` — 한국 공공·지역 기관, 해외 공공·공식 기관, 기업·시설 공식 페이지만 포함(언론사·커뮤니티·가격비교 0건).
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 선정 기사에는 현재 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 패치에서는 건드리지 않음).

## 참고(판단 기록)

- **서촌 얀바밍(`dpick-issue-20261220-10`)**: 종로구주민소통센터 공식 기록 3건(2025-08-12 모집 공지, 2025-11-28 마을 아카이브 인터뷰, 2026-02-28 프로젝트 후기)과 종로구립 종로노인종합복지관 공식 소식(2026-11-26, 경복궁 돌담길 캠페인 동참)을 부착했다. 종로구청 공개 보도자료에서 2027-01-30 전시 종료일·55그루·70여 명 수치를 직접 확인하지 못해 그 수치는 출처 인용에 넣지 않았고, 프로젝트명·협업 기관(종로구주민소통센터·시네코 스튜디오·댄싱그랜마)·2023년 11월 시작·경로당 어르신 참여·경복궁 돌담길 설치만 인용했다. ‘30일 티 챌린지’는 1차 공공·공식 출처가 없어 출처를 붙이지 않았다.
- **2026 올해의 단어 `human`(`dpick-issue-20261221-08`)**: 케임브리지 대학출판부의 Cambridge English 공식 뉴스(2026-11-18), Cambridge Dictionary 공식 블로그(2026-11-18), Cambridge Dictionary의 human 뜻풀이 페이지를 부착했다. cambridge.org 뉴스 페이지는 HTTP 403으로 차단돼 사용하지 못했다. 기사의 “사전 편집자·평론가” 일반 서술과 “AI가 만든 결과물 책임” 같은 전망 문장은 특정 출처에 대응하지 않아 인용 범위에 넣지 않았다.
- **LactoBif 프로바이오틱스(`dpick-iherb-20261220-03`)**: NIH ODS Probiotics 전문가용·소비자용 팩트시트(CFU 표기·항생제 관련 설사·면역 약자 주의), 영국 NHS Probiotics 안내(살아 있는 박테리아·면역 약자 의사 상담), ISAPP 프로바이오틱스 정의 자료를 부착했다. iHerb 제품 페이지와 California Gold Nutrition 공식 사이트는 HTTP 403으로 차단돼 제품 라벨 수치(30억·5억 CFU, 가격·리뷰 수)는 원문 대조하지 못했고 출처 문구에 넣지 않았다.
- **CollagenUP 콜라겐(`dpick-iherb-20261220-04`)**: NIH MedlinePlus 콜라겐 펩타이드(하루 최대 10g·6개월 안전, 피부 수분·탄력 ‘아마도 효과 있음’), NIH ODS 비타민C 전문가용·소비자용 팩트시트(콜라겐 생합성, 남성 90mg·여성 75mg, FDA DV 90mg), NIH MedlinePlus 식품 알레르기(생선 알레르기 시 회피)를 부착했다. iHerb·California Gold Nutrition 페이지는 HTTP 403으로 차단돼 제품 라벨 수치(마린 콜라겐 5g·히알루론산 60mg·비타민C 90mg)와 가격·리뷰 수는 원문 대조하지 못했다. 히알루론산 60mg 자체의 공식 팩트시트는 확인되지 않아 인용 범위에서 뺐다.
- **트립닷컴(`dpick-adpick-20261220-01`)**: Trip.com 공식 Customer Service Guarantee(24/7 고객지원, Price Guarantee, Flight + Hotel Guarantee, 객실 미제공 시 첫날 1박 요금 한도 보상), 서비스 안내(한국어 포함 24/7), Price Alert 안내, Map View 안내(실시간 가격 지도·가격 알림 연계)를 부착했다. 기사의 전 세계 140만 곳 이상 호텔·리뷰 3,000만 건 이상·한국 고객센터 전화번호(1666-0060 등)는 공식 페이지에서 직접 확인하지 못해 출처 문구에 넣지 않았다.
- **KKday 입장권·투어(`dpick-adpick-20261220-02`)**: 기사에서 소개한 상품의 대상 시설 공식 페이지 4건 — Gardens by the Bay 플라워돔, Mandai 나이트 사파리, Chao Phraya Princess 디너 크루즈, 오사카 주유패스 공식 — 을 부착했다. USJ·시부야 스카이 공식 페이지는 HTTP 200이지만 자바스크립트 껍데기만 내려와 키워드 확인이 불가능했고, 도쿄 디즈니 리조트는 응답 없음(000), 썬월드 바나힐은 HTTP 404여서 사용하지 못했다. 기사의 KKday 원화 가격·평점·누적 예약 수는 2026-12-20 기준 변동 수치라 출처로 확인하지 않았다.
- **방콕 3편(`bangkok-trip-checklist-hotel-cruise-esim-en`·`-th`, `bangkok-hotel-chaophraya-dinner-cruise-th`)**: 같은 1차 출처 4건(태국 왕실재산국 Grand Palace 복장 규정·개방시간, 외국인 입장권 500바트·왓 프라깨우 포함, Chao Phraya Princess 공식, Airalo 태국 eSIM 공식)을 공유한다. 3차 팩에서 KO·EN 2편에 쓴 것과 동일한 공식 출처다. Airalo 정적 페이지에서는 7일권 등 기간제 상품만 확인되고 기사의 5GB·USD 7.00 수치는 결제 시점 변동가라 인용 범위에 넣지 않았다.
- **오사카 주유패스 TH(`osaka-amazing-pass-guide-th`)**: 오사카 주유패스 공식 1day/2day 안내(1day ¥3,500·2day ¥5,000, 오사카 메트로 등 무제한, 약 40곳, 3:00~다음 날 2:59 유효), 공식 홈, 오사카성 천수각 공식, 아베노 하루카스 공식(58~60층·약 300m)을 부착했다. 기사의 Klook 참고가(USD 20.30)·Harukas 300 참고가(USD 10.45) 등은 변동가라 공식 요금으로 대체해 인용하지 않았다.
- **한계**: 상시 안내·공식 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·일정·요금·제도를 뒷받침하는 1차 공공·공식 출처만 수록했다.

