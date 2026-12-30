# 출처 없는 레거시 기사 136편 현황 분류·보강 목록 — 2026-12-31

- **분류 데이터**: `data/dpick-missing-sources-triage-20261231.json` (schema `dpick-triage/missing-sources-v1`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · 444편 · `updatedAt` `2026-12-30T06:49:52Z` · 9,695,258 B · SHA-256 `d96da2589f161f51b6a4768f34328b8880ca9cda152cf0e2826aef64e3f36c36`
- **감사 연결**: `data/dpick-adsense-readiness-audit-20261231.json` (커밋 `f6e7e5ac`, SHA-256 `c229c69b77597152046edf55cdd1030a63f40d5f807bd4ec5dff3e05a185df04`)의 P1-1 — `sources` 누락 136편과 100% 일치.
- **생성 시각**: 2026-12-31 05:34 KST
- **상태**: 스테이징 분류·보강 목록 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 이 문서로 사이트 데이터를 고치지 않는다.
- **규모**: 136편 = P1 36 · P2 83 · P3 17
- **대표 검증 사례**: 12건(issue 6 · shop 6) · 후보 URL 15개 HTTP 200·키워드 확인

## 한눈에 보기

| 유형(kind) | 편수 | P1-즉시 보강 가능 | P2-공식 판매처·기관 확인 필요 | P3-비공개·통합·아카이브 후보 | noindex | thin(<1,000자) |
|---|---:|---:|---:|---:|---:|---:|
| issue | 35 | 12 | 23 | 0 | 0 | 21 |
| shop | 49 | 6 | 31 | 12 | 12 | 23 |
| travel | 29 | 0 | 29 | 0 | 0 | 5 |
| tip | 20 | 17 | 0 | 3 | 0 | 1 |
| briefing | 2 | 0 | 0 | 2 | 0 | 1 |
| original | 1 | 1 | 0 | 0 | 0 | 0 |
| **합계** | **136** | **36** | **83** | **17** | **12** | **51** |

- 공개 상태: index 124편 · noindex 12편(전부 12-20 쇼핑 특가 12편)
- 한국어 기사 사이트맵: 수록 110편 · 미수록 26편(noindex 12 + en/th 로컬 경로 별도 등재 14)
- 글자 수(공백 제외): 최소 357자 · 중앙값 1,124자 · 최대 8,508자

## 1. 우선순위 기준

| 우선순위 | 정의 | 판정 기준 | 처리 시점 |
|---|---|---|---|
| **P1-즉시 보강 가능** (36편) | 본문이 공공기관·공식 통계·보도자료·법령을 직접 인용하거나, 제조사 공식 제품 페이지 HTTP 200이 확인돼 sources[]에 바로 부착할 수 있는 글. | reasonCode: `ISSUE_OFFICIAL_CITED` · `FINANCE_OFFICIAL` · `GUIDE_OFFICIAL` · `ORIGINAL_OFFICIAL` · `SHOP_MANUFACTURER_VERIFIED` | 심사 전 1차 배치 — 즉시 sources[] 추가 |
| **P2-공식 판매처·기관 확인 필요** (83편) | 제휴 상품·여행 상품·해외 보도·기업 발표 인용 등으로, 판매처·브랜드·기관·1차 원문의 공식 페이지를 먼저 확인해야 sources[]를 넣을 수 있는 글. | reasonCode: `ISSUE_PRIMARY_CHECK` · `SHOP_SELLER_CHECK` · `TRAVEL_OFFICIAL_CHECK` · `TRAVEL_MULTILANG_CHECK` | 심사 전 2차 배치 — 공식 페이지 확인 후 sources[] 추가, 확인 실패 시 서술 완화 |
| **P3-비공개·통합·아카이브 후보** (17편) | 12-20 특가 12편(noindex), 자체 서비스 초대 가이드 3편, 아침 브리핑 2편 — 외부 1차 출처를 붙이는 것보다 비공개·통합·아카이브 결정이 먼저인 글. | reasonCode: `SHOP_1220_NOINDEX` · `SELF_PROMO` · `BRIEFING_INTEGRATE` | 심사 전 정책 결정 — 출처 보강 보류, 상태만 유지 |

- 공통 원칙: `sources[]` 항목은 기존 기사와 같은 형식(`organization`·`title`·`url`·`publishedDate`·`checkedAtKst`·`usedFor`)으로 넣는다. 제휴 링크(쿠팡 파트너스·링크프라이스·애드픽·아고다·클룩 등)는 출처가 아니므로 `sources[]`에 넣지 않는다.
- 금지 언론사 도메인·제3자 블로그는 후보에서 제외했다. 출처 보강 시점의 기준일·확인 시각을 함께 기록한다.

## 2. 유형별 집계

### 2-1. kind × priority

| kind | P1 | P2 | P3 | 합계 |
|---|---:|---:|---:|---:|
| issue | 12 | 23 | 0 | 35 |
| shop | 6 | 31 | 12 | 49 |
| travel | 0 | 29 | 0 | 29 |
| tip | 17 | 0 | 3 | 20 |
| briefing | 0 | 0 | 2 | 2 |
| original | 1 | 0 | 0 | 1 |
| **합계** | **36** | **83** | **17** | **136** |

### 2-2. kind × 공개 여부(index/noindex)

| kind | index | noindex | 설명 |
|---|---:|---:|---|
| issue | 35 | 0 | 전부 index |
| shop | 37 | 12 | 12-20 쇼핑 특가 12편만 noindex·사이트맵 제외 |
| travel | 29 | 0 | en/th 6편은 로컬 경로 별도 등재(한국어 기사 사이트맵 미수록) |
| tip | 20 | 0 | en/th 8편은 로컬 경로 별도 등재(한국어 기사 사이트맵 미수록) |
| briefing | 2 | 0 | 전부 index |
| original | 1 | 0 | 전부 index |

### 2-3. kind × 글자 수(thin 여부, 공백 제외 1,000자 미만)

| kind | thin | 1,000자 이상 | 합계 |
|---|---:|---:|---:|
| issue | 21 | 14 | 35 |
| shop | 23 | 26 | 49 |
| travel | 5 | 24 | 29 |
| tip | 1 | 19 | 20 |
| briefing | 1 | 1 | 2 |
| original | 0 | 1 | 1 |
| **합계** | **51** | **85** | **136** |

- thin 51편은 감사 thinList(68편) 중 `sources` 누락분만 해당한다. thin 목록의 세부 그룹 라벨은 감사 JSON의 `thinGroups` 키를 기준으로 하되, 내부 이름이 들어간 라벨 2개는 중립 라벨(`pending_review_4`, `pending_batch1_5`)로 치환해 내보냈다.

### 2-4. reasonCode별 편수

| reasonCode | 편수 | 설명 |
|---|---:|---|
| `SHOP_SELLER_CHECK` | 31 | shop — 제휴 상품(판매처·브랜드 공식 페이지 확인 필요) |
| `ISSUE_PRIMARY_CHECK` | 23 | issue — 해외 보도·기업 발표·업계 자료 인용(1차 원문 확인 필요) |
| `TRAVEL_OFFICIAL_CHECK` | 23 | travel — 여행·숙소·투어(공식 관광·시설 페이지 확인 필요) |
| `ISSUE_OFFICIAL_CITED` | 12 | issue — 공공기관·공식 통계·보도자료 직접 인용 |
| `SHOP_1220_NOINDEX` | 12 | shop — 12-20 특가 12편(noindex) |
| `GUIDE_OFFICIAL` | 10 | tip — 외국인용 생활 가이드 ko/en/th(법령·공공 안내) |
| `SHOP_MANUFACTURER_VERIFIED` | 6 | shop — 제조사 공식 제품 페이지 HTTP 200 확인 |
| `TRAVEL_MULTILANG_CHECK` | 6 | travel — 다국어 en/th 가이드(공식 페이지 확인 필요) |
| `FINANCE_OFFICIAL` | 5 | tip — 금융·세제 절세 가이드(법령·기관 안내) |
| `ORIGINAL_OFFICIAL` | 3 | tip/original — 기관 안내 기반 오리지널 |
| `SELF_PROMO` | 3 | tip — 자체 서비스 초대 가이드 3편 |
| `BRIEFING_INTEGRATE` | 2 | briefing — 아침 브리핑 2편(통합·아카이브 후보) |
| **합계** | **136** | |

## 3. 대표 검증 사례 — HTTP 200 확인 후보 URL

감사 P1-1의 요청(shop 49·issue 35 중 공공/공식 보도자료·제조사 공식 페이지로 즉시 보강 가능한 대표 사례)에 대해 **12건 · 후보 URL 15개**를 실제 조회로 확인했다. 모두 HTTP 200이며, 페이지 본문에서 확인 키워드가 발견됐다(확인 시각 2026-12-31 05:35~05:45 KST).

| # | 기사 id | kind | 후보 출처(organization) | URL | HTTP | 확인 키워드 |
|---:|---|---|---|---|---:|---|
| 1 | `dpick-issue-20261223-06` | issue | 서울시 보도자료 | https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472645 | 200 | `눈썰매장` |
| 2 | `dpick-issue-20261223-06` | issue | 기상청 특보 통보문 | https://www.weather.go.kr/w/special-report/list.do?date=2026-12-22&kind=&prevStn=108&reportId=cmt%3A202612221620%3A108&stnId=108 | 200 | `기상` |
| 3 | `dpick-issue-20261223-06` | issue | 한강공원 눈썰매장 개장 안내 | https://hangang.seoul.go.kr/www/eventMng/detail.do?evntSn=501&mid=538 | 200 | `눈썰매장` |
| 4 | `dpick-issue-20261223-04` | issue | 서울시 보도자료 | https://www.seoul.go.kr/news/news_report.do?nttNo=472699 | 200 | `실거래` |
| 5 | `dpick-issue-20261222-09` | issue | 서울시 보도자료 | https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472610 | 200 | `크리스마스` |
| 6 | `dpick-issue-20261222-06` | issue | 대한민국 정책브리핑 보도자료 | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156773219 | 200 | `세제개편안` |
| 7 | `dpick-issue-20261220-05` | issue | 국가데이터처 소비자물가 공표일정 | https://www.mods.go.kr/cpiOaSchdlView.es?mid=b70203020000 | 200 | `소비자물가` |
| 8 | `dpick-issue-20261221-04` | issue | 국세청 2026년 귀속 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=2304 | 200 | `연말정산` |
| 9 | `dpick-issue-20261221-04` | issue | 금융감독원 통합연금포털 — 연금저축 세제 | https://www.fss.or.kr/fss/main/contents.do?menuNo=201007 | 200 | `연금저축` |
| 10 | `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle` | shop | 필립스 공식 제품 페이지 HD9318/00 | https://www.philips.co.kr/c-p/HD9318_00/series-3000-plastic-kettle | 200 | `HD9318` |
| 11 | `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater` | shop | 신일전자 공식 제품 페이지(자매모델 SEH-W800S 표기) | https://www.shinil.co.kr/product/157 | 200 | `SEH-W800S` |
| 12 | `dpick-coupang-20261220-05-bullsone-coolant-3l` | shop | 불스원몰 공식 제품 페이지 | https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=11052 | 200 | `부동액` |
| 13 | `dpick-coupang-20261220-06-philips-na220-airfryer` | shop | 필립스 공식 제품 페이지 NA220/00 | https://www.philips.co.kr/c-p/NA220_00/2000-series-airfryer-2000-series-42l | 200 | `NA220` |
| 14 | `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` | shop | 샤오미 대한민국 공식 제품 페이지 | https://www.mi.com/kr/product/mi-vacuum-cleaner-mini/ | 200 | `청소기` |
| 15 | `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger` | shop | UGREEN 공식 제품 페이지(100W 6-Port) | https://us.ugreen.com/products/100w-6port-desktop-charger | 200 | `100W` |

**확인 메모**

- 서울시 보도자료 3건(`472645` 한강 눈썰매장 31일 연기, `472699` 11월 서울 아파트 실거래 동향, `472610` 한강 크리스마스 마켓)은 서울시 공식 “지금 서울” 게시판에서 본문 키워드가 확인됐다.
- 기상청 특보 통보문(`reportId=cmt:202612221620:108`)은 12월 22일 16:20 발표분이며, 25일 오후부터의 급격한 기온 하락·주말 아침 -10℃ 내외 전망이 본문에 있다. 단기예보(`short-term.do`)는 날짜에 따라 내용이 바뀌는 현재 예보 페이지이므로, 출처로 쓸 때는 특보 통보문처럼 발표 시각이 고정된 URL을 우선한다.
- 정책브리핑 `156773219`는 재정경제부 「2026년 세제개편안」(2026.8.3. 발표) 보도자료로, 대중교통 사용분 추가공제(40%)를 기본공제로 일원화하는 내용이 담겨 있다. 국세청 `238938`은 “2026년 귀속 연말정산 종합 안내”다.
- 국가데이터처 `cpiOaSchdlView`는 「2026년 12월 및 연간 소비자물가동향」 공표일이 12.31.(목)임을 확인하는 공표일정 페이지다. 보도자료 원문이 나오기 전까지는 일정 페이지를 근거로 쓰고, 발표 후 보도자료 URL로 교체한다.
- 필립스 공식 페이지 2건(HD9318/00, NA220/00)·불스원몰(부동액 3L)·UGREEN US 공식몰(100W 6-Port)은 페이지 제목·본문에서 모델명/제품명이 확인됐다.
- 신일전자 `product/157`은 SEH-G800 단독 페이지이며 자매모델 목록에 SEH-W800S가 표기돼 있다(SEH-W800S 단독 제품 페이지는 2026-12-31 현재 신일 공식몰에 없음). 출처로 쓸 때 “자매모델로 표기된 제조사 공식 페이지”라고 `usedFor`에 명시한다.
- 샤오미 `mi.com/kr/product/mi-vacuum-cleaner-mini/`는 “Mi 미니 청소기” 공식 페이지로 확인됐으나 페이지 HTML에 모델 코드 SSXCQ01XY가 인쇄돼 있지 않다. 모델 코드 일치를 추가 확인한 뒤 출처로 확정한다.
- 여신금융협회 공시정보포털(카드론 금리)은 2026-12-31 05:40 KST 조회에서 연결 시간 초과가 났다. 공식 공시 포털 URL은 후보로 두되 verified=false로 표시했다(재확인 필요).

## 4. 우선순위별 처리 목록

### 4-1. P1-즉시 보강 가능 — 36편

**issue — 공공기관·공식 통계·보도자료 직접 인용 (12편)**

| 기사 id | 제목 | 후보 출처 |
|---|---|---|
| `dpick-issue-20261220-03` | 두꺼운 패딩 대신 경량 외투, 외식 대신 홈파티…포근한 12월·고물가가 바꾼 연말 소비 | 기상청, 식신 등 민간 집계 |
| `dpick-issue-20261220-05` | 챗GPT 구독료·마라탕도 물가지수에…31일 발표 앞둔 '연말 장바구니' 변수 | 국가데이터처 소비자물가 공표일정 |
| `dpick-issue-20261220-09` | 코스피 5,000선 공방…'산타랠리' 시험대 오른 연말 증시 | 한국거래소(KRX) |
| `dpick-issue-20261221-04` | 12월 30일 폐장·31일 마감! 연말정산 최대 148만 5,000원 챙기는 ISA·연금 막차 공식 | 국세청 2026년 귀속 연말정산 종합 안내, 금융감독원 통합연금포털 — 연금저축 세제 |
| `dpick-issue-20261222-05` | 12월 31일 지나면 놓친다! 초2 예체능 학원비·고향사랑 44%·주말부부 월세까지 2026 연말정산 신설 공제 | 국세청 |
| `dpick-issue-20261222-06` | "대중교통 40% 공제 올해가 마지막"…내년 세제개편 전 연내 결제 체크리스트 | 대한민국 정책브리핑 보도자료, 국세청 |
| `dpick-issue-20261222-08` | "12월인데 아이스 아메리카노·빙수가 불티"…포근한 겨울 엘니뇨가 바꾼 유통가·장바구니 | CU·GS25·세븐일레븐, 기상청 |
| `dpick-issue-20261222-09` | 12m 트리에 회전목마까지…모레 개막 '한강 크리스마스 마켓'과 체험형 연말 문화 | 서울시 보도자료, 서울시 미래한강본부 한강공원 행사 안내 |
| `dpick-issue-20261223-02` | 美 의회 'AI칩 수출통제법' 만장일치 통과…1월 10일 무역휴전 만료 앞두고 中 반발 | 미국 의회 의안정보(Congress.gov), AP통신·워싱턴포스트 |
| `dpick-issue-20261223-04` | 11월 서울 아파트 거래 26.7% 급감…동북권 1.59% 상승 vs 동남권 0.23% | 서울시 보도자료, 한국부동산원 |
| `dpick-issue-20261223-05` | 카드론 금리 13.91%…고신용자·저신용자 올랐는데 중저신용자만 내렸다 | 여신금융협회 공시정보포털 |
| `dpick-issue-20261223-06` | 성탄절 체감 -10도 '반짝 한파'…주말 서울 -11도, 한강 눈썰매장은 31일로 연기 | 서울시 보도자료, 기상청 특보 통보문, 한강공원 눈썰매장 개장 안내, 한국환경공단 에어코리아 |

**shop — 제조사 공식 제품 페이지 HTTP 200 확인 (6편)**

| 기사 id | 제목 | 후보 출처 |
|---|---|---|
| `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` | 차 시트 틈새와 책상 먼지까지 — 샤오미 무선 미니 청소기 SSXCQ01XY, 5만 원대 | 샤오미 대한민국 공식 제품 페이지 |
| `dpick-coupang-20261220-05-bullsone-coolant-3l` | 영하 출근길 시동 전 10초 — 불스원 사계절 물없이 바로쓰는 부동액 3L, 1만 3천 원대 | 불스원몰 공식 제품 페이지 |
| `dpick-coupang-20261220-06-philips-na220-airfryer` | 안을 들여다보며 굽는다 — 필립스 2000 시리즈 보이는 에어프라이어 4.2L, 8만 4천 원대 | 필립스 공식 제품 페이지 NA220/00 |
| `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger` | 책상 위 6구 100W 충전소 — UGREEN GaN 6-in-1 데스크톱 충전기, 6만 원대 | UGREEN 공식 제품 페이지(100W 6-Port) |
| `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle` | 겨울 녹차·미숫가루엔 1.7L 무선 주전자 — 필립스 HD9318/00, 2만 3천 원대 | 필립스 공식 제품 페이지 HD9318/00 |
| `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater` | 사무실 책상 옆 보조난방, 800W 석영관히터 — 신일 SEH-W800S, 1만 9천 원대 | 신일전자 공식 제품 페이지(자매모델 SEH-W800S 표기) |

**tip — 금융·세제 절세 가이드 (5편)**

| 기사 id | 제목 | 후보 출처 |
|---|---|---|
| `dpick-finance-tips-20261220-01-yearend-card-rent-medical` | 2026년 귀속 연말정산 카드·월세·의료비 세액공제 놓치기 쉬운 5가지 | 국세청 |
| `dpick-finance-tips-20261220-02-isa-2026-2027` | 2026~2027 ISA 계좌 비과세·9.9% 분리과세 실전 절세 가이드 | 금융위원회, 국세청 |
| `dpick-finance-tips-20261220-03-deposit-100m-split` | 1억 모으기 예·적금 금리 비교와 세금우대·비과세 쪼개기 | 국세청, 금융위원회 |
| `dpick-finance-tips-20261220-04-severance-irp` | 퇴직금 수령 전 IRP 계좌 활용으로 퇴직소득세 줄이는 법 | 근로복지공단 |
| `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed` | 2026 생애최초·신혼부부 주택 취득세 감면 요건 및 실수하기 쉬운 함정 | 행정안전부·법령정보센터, 국토교통부 |

**tip — 외국인용 생활 가이드 ko/en/th (10편)**

| 기사 id | 제목 | 후보 출처 |
|---|---|---|
| `korea-net-salary-severance-calculator-2026` | 2026 한국 실수령액·국민연금·퇴직금 계산 가이드 — 외국인 직장인용 | 국민연금공단, 국세청, 고용노동부 |
| `korea-net-salary-severance-calculator-2026-en` | Korea Net Salary & Severance Pay Guide 2026: NPS, 4 Insurances, and Ta | 국민연금공단, 국세청 |
| `korea-net-salary-severance-calculator-2026-th` | เงินเดือนสุทธิเกาหลี 2569 + เงินชดเชยการออกจากงาน (퇴직금): วิธีคำนวณประก | 국민연금공단, 국세청 |
| `korea-online-shopping-foreigner-checklist` | 한국 살면서 쿠팡·롯데온 쇼핑할 때 외국인 체크포인트 (220V·KC·결제·배송) | 관세청, 국립전파연구원, 한국소비자원 |
| `korea-online-shopping-foreigner-checklist-en` | Shopping on Coupang & Lotte On in Korea: Foreigner Checklist for 220V, | 관세청, 국립전파연구원 |
| `korea-online-shopping-foreigner-checklist-th` | ช้อป Coupang และ Lotte On ในเกาหลีแบบคนต่างชาติ: เช็ก 220V, KC, การชำร | 관세청, 국립전파연구원 |
| `korea-severance-pay-minimum-wage-calculator-en` | Korea Severance Pay & 2026 Minimum Wage Calculator Guide | 고용노동부, 법령정보센터(law.go.kr) |
| `korea-severance-pay-minimum-wage-calculator-th` | คำนวณเงินชดเชย เกาหลี (퇴직금) + ค่าจ้างขั้นต่ำ 2569 และค่าจ้างวันหยุดราย | 고용노동부, 법령정보센터(law.go.kr) |
| `korea-housing-acquisition-tax-calculator-en` | Korea Housing Acquisition Tax Calculator: 2026 Rates & First-Time Buye | 행정안전부 지방세, 법령정보센터(law.go.kr) |
| `korea-housing-acquisition-tax-calculator-th` | คำนวณภาษีโอนกรรมสิทธิ์บ้านเกาหลี 2569 — อัตรา 1~3% และลดหย่อนบ้านหลังแ | 행정안전부 지방세, 법령정보센터(law.go.kr) |

**tip — 기관 안내 기반 오리지널 (2편)**

| 기사 id | 제목 | 후보 출처 |
|---|---|---|
| `dpick-original-20261220-year-end-checklist` | 연말~내년 초 놓치기 쉬운 생활비·세금 체크리스트 4가지 | 국세청, 정부24·복지로 |
| `dpick-original-20261220-winter-car-care` | 겨울철 한파 대비 자동차 배터리·타이어·블랙박스 관리 핵심 4가지 | 한국교통안전공단(TS), 기상청 |

**original — 기관 안내 기반 오리지널 (1편)**

| 기사 id | 제목 | 후보 출처 |
|---|---|---|
| `dpick-original-20261221-lunch-tip` | 연말·새해 대출 이자 줄이는 5가지 — 중도상환수수료·금리인하요구권·대환대출 갈아타기 | 법령정보센터(law.go.kr), 금융위원회, 한국은행, 금융감독원, 주택금융공사·금융위원회 |

### 4-2. P2-공식 판매처·기관 확인 필요 — 83편

| 기사 id | kind | 제목 | 후보 출처(요약) |
|---|---|---|---|
| `dpick-issue-20261220-01` | issue | 검색부터 결제까지 AI가 대신한다…내년 55억 원 규모 '에이전틱 커머스' 실증 | 과학기술정보통신부·IITP, 업계 보도자료 |
| `dpick-issue-20261220-02` | issue | '990g' 노트북부터 옷 케어 가전까지…CES 2027 달군 초경량·온디바이스 경쟁 | CES·제조사 뉴스룸 |
| `dpick-issue-20261220-04` | issue | '코스피' 검색 5배, '나에게 선물' 26.7%↑…네이버·카카오 결산에 담긴 2026 | 네이버·카카오 |
| `dpick-issue-20261220-06` | issue | 안경으로 말 걸고, 화면으로 눈 맞추고…'AI 디바이스' 전쟁이 시작됐다 | 삼성전자·메타·구글 |
| `dpick-issue-20261220-07` | issue | 줄 이어폰·DVD·피처폰 다시 뜬다…디지털 피로에 지갑 여는 Z세대 | 마켓리서치퓨처(Market Research Future) |
| `dpick-issue-20261220-08` | issue | '금방어' 된 겨울 대방어…1년 새 2배 넘게 뛴 까닭 | 수산물안전정보서비스(해양수산부·국립수산물품질관리원), 해양수산부·KAMIS |
| `dpick-issue-20261220-10` | issue | 뜨개질에 차 한 잔…집에서 즐기는 '얀바밍'과 '30일 티 챌린지' | 썸트렌드, 패션·뷰티 업계 |
| `dpick-issue-20261221-01` | issue | 대화형 AI 검색·유튜브 바로 결제·개인형 AI 비서 춘추전국…2026 연말 플랫폼 지형도 | 네이버·카카오·구글·오픈AI |
| `dpick-issue-20261221-02` | issue | "이 적 어떻게 잡아?"…게임 화면 보고 공략법 알려주는 AI 모니터·TV의 시대 | 삼성전자·LG전자 뉴스룸 |
| `dpick-issue-20261221-03` | issue | 1,000원대 PB 우유·마감 세일 vs 백화점 2만 원대 디저트…한국 식탁의 'K자형 소비' | 국가데이터처, 한국소비자원 |
| `dpick-issue-20261221-05` | issue | "12월 말 들고 있으면 배당?"…상장사 68%가 바꾼 배당기준일·분리과세 체크포인트 | 한국거래소·예탁결제원, 금융위원회·기획재정부 |
| `dpick-issue-20261221-06` | issue | 고물가가 바꾼 장바구니…편의점 마감할인·셰프 간편식·겨울 호떡·붕어빵 특수 | CU·GS25·세븐일레븐, 한국편의점산업협회 |
| `dpick-issue-20261221-07` | issue | 코딩 없이 AI로 내 기기 광고 지우고 개조한다…'AI 역설계(디컴파일링)' 열풍 | 해외 IT 매체·업계 |
| `dpick-issue-20261221-08` | issue | 2026 올해의 단어 '휴먼(Human)'…AI 콘텐츠 홍수 속 다시 귀해진 '사람의 손길' | 옥스퍼드·콜린스 등 사전 출판사 |
| `dpick-issue-20261221-09` | issue | 2010년대 감성 역주행…Z세대·알파 세대가 '아이폰 5c'와 10년 전 패션을 찾는 이유 | 마켓리서치퓨처 등 시장조사기관, 유튜브·틱톡 |
| `dpick-issue-20261222-01` | issue | 갤럭시폰서 "헤이 챗GPT" 부른다…삼성 기본 앱 5종 연동으로 넓어지는 모바일 AI 동맹 | 삼성전자 뉴스룸 |
| `dpick-issue-20261222-02` | issue | "AI 최전선은 주머니 속"…무료 AI 비서 푼 구글 vs 온디바이스·보안 키우는 애플 | 구글(Google), 애플(Apple) |
| `dpick-issue-20261222-03` | issue | 세탁소 갈 일 줄이는 '홈 웨트 클리닝'부터 휴머노이드 '클로이드'까지…CES 2027 앞둔 가전 전쟁 | CES(Consumer Technology Association), 삼성전자·LG전자 뉴스룸 |
| `dpick-issue-20261222-04` | issue | 오픈AI·조니 아이브의 첫 AI 기기, 내년으로 연기…중국 공급망 자회사 설립 뒷이야기 | 오픈AI(OpenAI) |
| `dpick-issue-20261222-07` | issue | "외식비 부담에 홈파티가 뜬다"…편의점 8천 원대 치킨·셰프 밀키트·와인 축제 대전 | CU·GS25·세븐일레븐 |
| `dpick-issue-20261222-10` | issue | '어른용'부터 '40주년'까지 골라 보는 호두까기인형…연말 제야음악회·송년 무대 매진 행렬 | 국립발레단·유니버설발레단·서울발레시어터, 예술의전당·세종문화회관 |
| `dpick-issue-20261223-01` | issue | "AI 코딩도구 도입했더니 신입 개발자 채용 40% 줄었다"…MIT·MS 연구가 드러낸 '초급 일자리' 지각 | MIT·마이크로소프트 연구진, 뉴욕타임스 |
| `dpick-issue-20261223-03` | issue | '시험 범위 밖 함정 문항' 하나에 120명 걸렸다…고려대 AI 부정행위가 바꾼 기말고사 | 고려대학교, 경찰청 |
| `dpick-ali-20261220-01-baseus-45w-powerbank` | shop | 주머니 속 45W 급속충전소 — Baseus 45W 미니 보조배터리, 케이블 일체형 10000mAh | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator` | shop | 겨울 아침 시동 전 1분 — ETENWOLF ZEPHYR S3 휴대용 타이어 공기압 충전기, 160PSI·7 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-ali-20261220-03-baseus-bowie-mc2-air` | shop | 귀를 막지 않는 오픈형 이어클립 — Baseus Bowie MC2 AIR, 4만 원대 클립 이어폰 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-ali-20261220-04-doco-high-speed-hairdryer` | shop | 110,000rpm 바람, 핑크빛 드라이룸 — DOCO 고속 헤어드라이어 3만 8천 원대 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-ali-20261220-05-timemore-basic3-coffee-scale` | shop | 집에서도 카페 한 잔 — TIMEMORE Basic 3 커피 스케일, 3만 6천 원대 홈카페 입문 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket` | shop | 겨울밤 침대를 데우는 2만 원대 — 한일의료기 탄소열선 고급 전기요 HL-D205(25) | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-coupang-20261220-02-homeplanet-humidifier-4l` | shop | 겨울 건조함엔 4L 대용량 — 홈플래닛 초음파 가습기 RD210, 2만 3천 원대 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-coupang-20261220-04-morui-tl30t-powerbank` | shop | 노트북도 채우는 65W·30000mAh — 모루이 PD 보조배터리 TL30T, 4만 2천 원대 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3` | shop | 비타민C 1,000mg·비타민D3 5,000IU — 아이허브 Gold C 240정과 D3 90소프트젤 함량· | iHerb 공식 상품 페이지, 제조사·브랜드 공식 페이지 |
| `dpick-iherb-20261220-02-omega3-retg-eye-lutein` | shop | rTG 오메가3 1,055mg·루테인 20mg·지아잔틴 4mg — Sports Research 오메가3와 D | iHerb 공식 상품 페이지, 제조사·브랜드 공식 페이지 |
| `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` | shop | 천장에 겨울 산을 띄우는 작은 영화관 — MAGCUBIC HY300 Pro 미니 빔프로젝터, 5만 원대 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-iherb-20261220-03-probiotics-gut-immunity` | shop | LactoBif 30(30억 CFU)·LactoBif 5(5억 CFU) — 아이허브 프로바이오틱스 60캡슐  | iHerb 공식 상품 페이지, 제조사·브랜드 공식 페이지 |
| `dpick-adpick-20261220-03-gmarket-bulk-essentials` | shop | 화장지·세제·생수 한 번에 — G마켓에서 대용량 생필품 저렴하게 사는 법 | G마켓 공식몰, 제조사 공식 제품 페이지 |
| `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump` | shop | 영하의 아침, 시동과 공기압을 한 번에 — UTRAI 1500A 점프스타터·150PSI 공기주입기 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-iherb-20261220-04-collagen-winter-skin` | shop | CollagenUP 마린 콜라겐 5g·히알루론산 60mg·비타민C 90mg — 206g·464g 용량과 섭취 | iHerb 공식 상품 페이지, 제조사·브랜드 공식 페이지 |
| `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` | shop | 겨울 가전·디지털, 11번가 슈팅배송과 해외직구로 챙기는 법 | 11번가 공식몰, 제조사 공식 제품 페이지 |
| `dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex` | shop | 마그네슘 1정 100mg·비타민B군 8종 — Doctor's Best 마그네슘 240정과 Thorne Bas | iHerb 공식 상품 페이지, 제조사·브랜드 공식 페이지 |
| `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift` | shop | 연말·명절 프리미엄 식품부터 새벽배송까지 — SSG닷컴 신세계 식탁 잘 쓰는 법 | SSG 공식몰, 제조사 공식 제품 페이지 |
| `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster` | shop | 책상 위 커피가 식지 않게 — HOMEFISH 3단 55℃ USB 온열 코스터, 3천 원대 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern` | shop | 캠핑·차박의 작은 해 — MOSLIGHTING 9900mAh 충전식 캠핑 랜턴, 1만 3천 원대 | 알리익스프레스 공식 상품 페이지 / 제조사 공식 페이지 |
| `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` | shop | 한겨울 외출 필수템, 2만 원대 — 알로코리아 알밤 충전식 손난로 보조배터리 WM503 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` | shop | 겨울 난방비 아끼는 가전 3종 — 하이마트에서 난방가전·가습기·건조기 고르는 기준 | 하이마트 공식몰, 제조사 공식 제품 페이지 |
| `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery` | shop | 연말 홈파티 한 상, 이마트몰 밀키트와 장보기로 준비하는 순서 | 이마트몰 공식몰, 제조사 공식 제품 페이지 |
| `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama` | shop | 보일러 켜기 전 몸을 데우는 잠옷 — 어나더디 피치기모 커플 잠옷 세트, 1만 5천 원대 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets` | shop | 새해 책상부터 바꾼다 — G마켓에서 데스크셋업·디지털·생활꿀템 고르는 법 | G마켓 공식몰, 제조사 공식 제품 페이지 |
| `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` | shop | 건조한 겨울 피부, 롯데온 보습·스킨케어와 연말 선물세트로 챙기는 법 | 롯데온 공식몰, 제조사 공식 제품 페이지 |
| `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books` | shop | 2027년을 설계하는 책 — 예스24에서 새해 다이어리·자기계발·재테크 도서 고르기 | 예스24 공식몰, 제조사 공식 제품 페이지 |
| `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` | shop | 크리스마스 홈파티는 2만 원대 와플메이커부터 — 유파 EKW-915WS | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` | shop | 어깨 뭉친 겨울 밤엔 무선 온열 안마 — 릴렉스파 3D텐션 목어깨 마사지기 J230, 3만 8천 원대 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-coupang-winter-20261221-06-hululu-heated-car-seat` | shop | 출근길 차가운 시트엔 12V 온열시트 — HULULU 등받이 일체형, 2만 5천 원대 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` | shop | 크리스마스 분위기 한 번에 — 아날로그 TV 오르골 무드등 1978-2B, 2만 9천 원대 | 쿠팡 상품 페이지, 제조사 공식 제품 페이지 |
| `dpick-travel-20261220-05-singapore-uss-night-safari` | travel | 싱가포르 3박 4일, 유니버설 스튜디오의 낮과 야간 사파리의 밤 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-20261220-04-taipei-101-maokong` | travel | 타이베이 주말, 101 전망대와 마오콩 곤돌라로 도시와 산을 함께 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-20261220-03-bangkok-chaophraya-cruise` | travel | 방콕 첫 여행, 왕궁의 낮과 짜오프라야 디너 크루즈의 밤 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-20261220-02-osaka-amazing-pass` | travel | 오사카 주유패스 하나로 성과 전망대까지, 하루 동선 설계 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-20261220-01-tokyo-disney-winter` | travel | 도쿄 겨울 여행의 하이라이트, 디즈니 리조트 하루를 알차게 쓰는 법 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim` | travel | 서울 겨울 호캉스 1박 2일, 명동·홍대 야경과 공항철도 AREX로 이어지는 코스 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan` | travel | 제주 겨울 2박 3일, 감귤밭 햇살과 한라산 설경을 담는 코스 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` | travel | 후쿠오카·유후인 겨울 온천 2박 3일, 료칸의 밤과 유후인노모리 열차 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill` | travel | 다낭·호이안 겨울 휴양 3박 4일, 리조트 인피니티 풀과 바나힐 골든브릿지 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour` | travel | 삿포로 눈축제 2027과 비에이 일일투어, 홋카이도 겨울 3박 4일 | 각 명소·시설 공식 페이지, 해당 국가·지역 관광청 |
| `dpick-adpick-20261220-01-tripcom-winter-flight-hotel` | travel | 겨울 항공권·호텔, 따로 찾다 비싸질까 봐 — 트립닷컴에서 한 번에 비교하는 법 | 트립닷컴 공식 항공·호텔 페이지 |
| `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours` | travel | 일본·동남아 입장권·투어는 도착 전에 미리 — KKday로 줄 서는 시간 줄이는 법 | KKday 공식 상품 페이지 |
| `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli` | travel | 부산 겨울 바다 1박 2일, 해운대 블루라인파크 스카이캡슐·광안리 야경과 숙소 | 한국관광공사 VisitKorea, 문화재청 궁능유적본부·각 시설 공식 페이지 |
| `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip` | travel | 강원도 겨울 당일치기, 남이섬 눈길과 스키·눈썰매 코스 | 한국관광공사 VisitKorea, 문화재청 궁능유적본부·각 시설 공식 페이지 |
| `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong` | travel | 서울 고궁 겨울 산책, 경복궁 한복 체험·북촌 한옥마을·인사동 | 한국관광공사 VisitKorea, 문화재청 궁능유적본부·각 시설 공식 페이지 |
| `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass` | travel | 성수동·코엑스 서울 핫플 쇼핑, 공항 eSIM·교통패스 꿀팁 | 한국관광공사 VisitKorea, 문화재청 궁능유적본부·각 시설 공식 페이지 |
| `bangkok-trip-checklist-hotel-cruise-esim` | travel | 방콕 여행 전 호텔·크루즈·eSIM 한 번에 준비하는 체크리스트 | 짜오프라야 프린세스 크루즈 공식 페이지, 태국 관광청(TAT) 공식 안내 |
| `bangkok-trip-checklist-hotel-cruise-esim-en` | travel | Bangkok Pre-Trip Checklist: Hotel, Chao Phraya Dinner Cruise | 짜오프라야 프린세스 크루즈 공식 페이지, 태국 관광청(TAT) 공식 안내 |
| `bangkok-trip-checklist-hotel-cruise-esim-th` | travel | เช็กอีกรอบก่อนไปกรุงเทพฯ: จองโรงแรม ล่องเรือดินเนอร์เจ้าพระย | 짜오프라야 프린세스 크루즈 공식 페이지, 태국 관광청(TAT) 공식 안내 |
| `bangkok-hotel-chaophraya-dinner-cruise-en` | travel | Bangkok Hotel Deals & Chao Phraya Princess Dinner Cruise: A  | 짜오프라야 프린세스 크루즈 공식 페이지, 태국 관광청(TAT) 공식 안내 |
| `bangkok-hotel-chaophraya-dinner-cruise-th` | travel | โรงแรมกรุงเทพราคาถูก + ล่องเรือดินเนอร์เจ้าพระยา: แพลนเที่ยว | 짜오프라야 프린세스 크루즈 공식 페이지, 태국 관광청(TAT) 공식 안내 |
| `osaka-amazing-pass-guide-en` | travel | Osaka Amazing Pass: How to Use It + One-Day Itinerary | Osaka Amazing Pass 공식 사이트, 오사카 관광국 공식 안내 |
| `osaka-amazing-pass-guide-th` | travel | บัตร Osaka Amazing Pass วิธีใช้ + แพลนเที่ยวโอซาก้า 1 วัน | Osaka Amazing Pass 공식 사이트, 오사카 관광국 공식 안내 |
| `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview` | travel | 강릉 겨울바다 오션뷰 호캉스 1박 2일, 정동진 해돋이와 안목 커피 한 잔 | 아고다·호텔·지자체 공식 관광 페이지, 한국관광공사 VisitKorea / 해당 국가 관광청 |
| `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea` | travel | 속초 겨울 호캉스 1박 2일, 외옹치 바다향기로와 설악 온천의 밤 | 아고다·호텔·지자체 공식 관광 페이지, 한국관광공사 VisitKorea / 해당 국가 관광청 |
| `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort` | travel | 평창 겨울방학 스키 리조트 2박 3일, 모나용평 슬로프와 발왕산 케이블카 | 아고다·호텔·지자체 공식 관광 페이지, 한국관광공사 VisitKorea / 해당 국가 관광청 |
| `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort` | travel | 오키나와 겨울방학 가족 리조트 3박 4일, 19도의 겨울과 온나 해변 산책 | 아고다·호텔·지자체 공식 관광 페이지, 한국관광공사 VisitKorea / 해당 국가 관광청 |
| `dpick-agoda-winter-20261221-05-nhatrang-winter-resort` | travel | 나트랑 겨울 휴양 리조트 3박 4일, 1월의 건기와 6km 해변 산책로 | 아고다·호텔·지자체 공식 관광 페이지, 한국관광공사 VisitKorea / 해당 국가 관광청 |
| `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` | travel | 푸껫 겨울 휴양 리조트 3박 4일, 방타오 6km 해변과 안다만의 햇살 | 아고다·호텔·지자체 공식 관광 페이지, 한국관광공사 VisitKorea / 해당 국가 관광청 |

### 4-3. P3-비공개·통합·아카이브 후보 — 17편

| 기사 id | kind | 제목 | reasonCode | 처리 |
|---|---|---|---|---|
| `dpick-shop-20261220-01-happyhwan` | shop | 상쾌환 숙취해소제 30g 52% 할인 (11,900원) — 정가 24,900원·리뷰 18,389개 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-02-zenu-coffee` | shop | 설탕 대신 스테비아·단백질로 채운 커피믹스 100개입, 51% 할인 (33,830원) | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-03-emart-tangerine` | shop | 이마트몰 베스트 1위 감귤 3kg, 43% 할인 8,980원 — 겨울 간식·주스까지 한 박스로 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-04-gmarket-spam` | shop | G마켓 베스트 1위 스팸 라이트 10개, 50% 할인 14,900원 — 개당 1,490원꼴 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-05-vivre-cleaner` | shop | 49% 할인, 리뷰 3.1만 — BLDC 무선청소기 V25000이 13만 원대로 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-06-gap-slipper` | shop | 롯데온 베스트 1위 GAP 패딩 슬리퍼, 50% 할인 — 최대혜택가 27,540원 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-07-hanam-jjukkumi` | shop | G마켓 베스트 5위 하남쭈꾸미 5팩, 47,180원 — 퇴근 후 저녁 고민 끝 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-08-vitaminc` | shop | 리뷰 8.7만·40% 할인 — 비타민C 1000mg 600정(20개월분)이 27,000원 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-09-comet-roll` | shop | 42% 할인, 코멧 베이직 점보롤 16롤 63,400원 — 화장지 쟁여둘 날 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-10-airpods5` | shop | 에어팟 5세대 노이즈캔슬링, 하이마트 최대혜택가 217,550원 — 오늘 의외로 괜찮은 가격 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-11-iherb-goldc` | shop | 아이허브 Gold C 비타민C 1,000mg 240정, 17,920원 — 리뷰 39만여 개·1정당 75원꼴 | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-shop-20261220-12-seoneulhan-dialogue` | shop | 예스24 베스트 1위 『서늘한 대화』 — 정재승의 신간, 19,800원(10% 할인) | `SHOP_1220_NOINDEX` | 현재 noindex·사이트맵 제외 상태 유지. 승인 후 삭제·최신 정보 갱신·아카이브 중 정책 결정(P1-6)에 따라 처리하고 출처 보강은 결정 |
| `dpick-original-20261220-pickle-invite` | tip | 말 한마디면 예약·전화·일정까지 챙기는 AI 비서 ‘[서비스명]’ 시작하기 (초대장 안내) | `SELF_PROMO` | 외부 1차 출처 대상이 아니므로 출처 항목을 넣지 않고, 아카이브·노출 유지·비공개 중 정책 결정. 유지 시 자체 서비스 안내 문서임을 밝히는  |
| `dpick-original-20261222-muse-invite` | tip | 메타 뮤즈(Muse) 초대코드 5NINXE — 가입 후 48시간 내 입력 시 10억 토큰 안내 | `SELF_PROMO` | 외부 1차 출처 대상이 아니므로 출처 항목을 넣지 않고, 아카이브·노출 유지·비공개 중 정책 결정. 유지 시 자체 서비스 안내 문서임을 밝히는  |
| `dpick-original-20261222-pickle-invite-2` | tip | AI 비서 [서비스명] 실사용 입문 가이드 — 처음 설정·활용 팁과 자주 묻는 질문 12 (초대 코드 WNF | `SELF_PROMO` | 외부 1차 출처 대상이 아니므로 출처 항목을 넣지 않고, 아카이브·노출 유지·비공개 중 정책 결정. 유지 시 자체 서비스 안내 문서임을 밝히는  |
| `dpick-original-20261220-morning-brief` | briefing | 12월 20일 오늘의 이슈·알뜰 특가 핵심 3줄 요약 | `BRIEFING_INTEGRATE` | 자사 기사 요약 편집물 — 외부 출처 대신 인용한 자사 기사 내부 링크를 정리하고, 유사 브리핑과 통합하거나 아카이브 처리할지 결정. |
| `dpick-original-20261221-morning-briefing` | briefing | 12월 21일 월요일 아침, 제철 감귤 8,980원·기모 내의 79%·에픽 무료 게임…오늘의 이슈·특가 3줄 | `BRIEFING_INTEGRATE` | 자사 기사 요약 편집물 — 외부 출처 대신 인용한 자사 기사 내부 링크를 정리하고, 유사 브리핑과 통합하거나 아카이브 처리할지 결정. |

**P3 묶음별 판단**

- `SHOP_1220_NOINDEX` 12편: 감사 P1-6의 12-20 쇼핑 특가 12편 정책 결정과 같은 묶음이다. 현재 noindex·follow, 사이트맵 제외, 본문 357~465자. 출처를 붙여 살릴지, 삭제·최신 정보 갱신할지 결정 전까지 출처 보강은 보류한다.
- `SELF_PROMO` 3편: 자체 서비스 소개·초대 코드 안내로 외부 1차 출처가 성립하지 않는다. 공개 유지·아카이브·비공개 중 정책 결정 대상이다. (제목에 포함된 서비스명 2건은 내부 명칭 스캔 규칙에 따라 `[서비스명]`으로 가렸다.)
- `BRIEFING_INTEGRATE` 2편: 12월 20~21일 아침 브리핑으로 다른 기사·특가를 3줄 요약한 편집물이다. 외부 출처보다 인용한 자사 기사 내부 링크가 맞으며, 유사 브리핑과 통합하거나 아카이브하는 편이 낫다.

## 5. 검증·스캔 결과

### 5-1. 내부 명칭 스캔

- 검사 대상: 분류 JSON · 이 문서의 작성 문구 전체. 공개 기사 id 슬러그(기존 발행분)는 검사 전에 가렸다.
- 한글 내부 명칭 토큰 7종: **0건** · 영문 내부 명칭 토큰 3종: 작성 문구 **0건** (검사한 토큰 문자열 자체는 문서에 적지 않는다)
- 공개 기사 id 슬러그 3건에만 영문 토큰 부분문자열이 들어 있다(기존 발행분 식별자, 새로 쓴 문구 아님 — JSON `validation.bannedInternalNameScan.publicArticleIdsWithTokenSubstring`).
- 공개 기사 제목 중 토큰이 들어간 제목 2건은 `[서비스명]`으로 가림(`titleRedactedToken: true`).
- 판정: **작성 문구 내 내부 명칭 0건(한글 7종·영문 3종 토큰 모두 0). 다만 기존에 발행된 공개 기사 id 슬러그 3건에만 영문 토큰 부분문자열이 들어 있다(공개 기사 식별자라 바꿀 수 없고 새로 쓴 문구가 아님 — 목록은 publicArticleIdsWithTokenSubstring). 공개 기사 제목 중 토큰이 든 2건은 [서비스명]으로 가렸다.**

### 5-2. 금지 언론사 스캔

- 금지 언론사 14곳 토큰: **0건** (메타 출처 도메인·본문 인용 모두 0건)
- 판정: **금지 언론사 0건 — 출처 후보·본문·설명 어디에도 금지 언론사명·도메인이 없다.**

### 5-3. 금지 키워드 스캔(감사 keywordScan 기준 4종)

- 검사한 금지 키워드 4종: **0건** — 기사 제목·이유·후보 출처·설명 문구 전체
- 판정: **감사 keywordScan의 금지 키워드 4종 0건.**

### 5-4. 라이브·manifest 무변경 · 집계 정합성

- 라이브 스냅샷: https://dpick.net/data/articles.json HTTP 200 · 9,695,258 B · SHA-256 `d96da2589f161f51b6a4768f34328b8880ca9cda152cf0e2826aef64e3f36c36` — 감사 스냅샷과 동일.
- 스냅샷 SHA-256: `d96da2589f161f51b6a4768f34328b8880ca9cda152cf0e2826aef64e3f36c36`
- 개수 대조: 감사 `articlesWithoutSources` 136 = 분류 목록 136 · 누락 id 차집합 없음
- `data/manifest.json` 변경: 없음(이 커밋은 `data/dpick-missing-sources-triage-20261231.json`·`.md` 두 파일만 추가).
- 스키마·id 중복: 없음 · kind 합계 일치 · priority 합계 일치
- reasonCode 합계: 136 (136 일치)

## 6. 부록 — 136편 전체 분류표

| ref | 기사 id | kind | priority | noindex | thin | 자 | 제목 | reasonCode |
|---:|---|---|---|---|---|---:|---|---|
| 1 | `dpick-issue-20261220-01` | issue | P2 |  | Y | 864 | 검색부터 결제까지 AI가 대신한다…내년 55억 원 규모 '에이전틱 커머스' 실증 | `ISSUE_PRIMARY_CHECK` |
| 2 | `dpick-issue-20261220-02` | issue | P2 |  |  | 1,006 | '990g' 노트북부터 옷 케어 가전까지…CES 2027 달군 초경량·온디바이스 경쟁 | `ISSUE_PRIMARY_CHECK` |
| 3 | `dpick-issue-20261220-03` | issue | P1 |  |  | 1,404 | 두꺼운 패딩 대신 경량 외투, 외식 대신 홈파티…포근한 12월·고물가가 바꾼 연말 소비 | `ISSUE_OFFICIAL_CITED` |
| 4 | `dpick-issue-20261220-04` | issue | P2 |  |  | 1,148 | '코스피' 검색 5배, '나에게 선물' 26.7%↑…네이버·카카오 결산에 담긴 2026 | `ISSUE_PRIMARY_CHECK` |
| 5 | `dpick-issue-20261220-05` | issue | P1 |  |  | 1,161 | 챗GPT 구독료·마라탕도 물가지수에…31일 발표 앞둔 '연말 장바구니' 변수 | `ISSUE_OFFICIAL_CITED` |
| 6 | `dpick-issue-20261220-06` | issue | P2 |  |  | 1,055 | 안경으로 말 걸고, 화면으로 눈 맞추고…'AI 디바이스' 전쟁이 시작됐다 | `ISSUE_PRIMARY_CHECK` |
| 7 | `dpick-issue-20261220-07` | issue | P2 |  | Y | 966 | 줄 이어폰·DVD·피처폰 다시 뜬다…디지털 피로에 지갑 여는 Z세대 | `ISSUE_PRIMARY_CHECK` |
| 8 | `dpick-issue-20261220-08` | issue | P2 |  |  | 1,032 | '금방어' 된 겨울 대방어…1년 새 2배 넘게 뛴 까닭 | `ISSUE_PRIMARY_CHECK` |
| 9 | `dpick-issue-20261220-09` | issue | P1 |  |  | 1,131 | 코스피 5,000선 공방…'산타랠리' 시험대 오른 연말 증시 | `ISSUE_OFFICIAL_CITED` |
| 10 | `dpick-issue-20261220-10` | issue | P2 |  |  | 1,073 | 뜨개질에 차 한 잔…집에서 즐기는 '얀바밍'과 '30일 티 챌린지' | `ISSUE_PRIMARY_CHECK` |
| 11 | `dpick-issue-20261221-01` | issue | P2 |  | Y | 679 | 대화형 AI 검색·유튜브 바로 결제·개인형 AI 비서 춘추전국…2026 연말 플랫폼 지형도 | `ISSUE_PRIMARY_CHECK` |
| 12 | `dpick-issue-20261221-02` | issue | P2 |  | Y | 664 | "이 적 어떻게 잡아?"…게임 화면 보고 공략법 알려주는 AI 모니터·TV의 시대 | `ISSUE_PRIMARY_CHECK` |
| 13 | `dpick-issue-20261221-03` | issue | P2 |  | Y | 675 | 1,000원대 PB 우유·마감 세일 vs 백화점 2만 원대 디저트…한국 식탁의 'K자형 소비' | `ISSUE_PRIMARY_CHECK` |
| 14 | `dpick-issue-20261221-04` | issue | P1 |  | Y | 745 | 12월 30일 폐장·31일 마감! 연말정산 최대 148만 5,000원 챙기는 ISA·연금 막차 공식 | `ISSUE_OFFICIAL_CITED` |
| 15 | `dpick-issue-20261221-05` | issue | P2 |  | Y | 689 | "12월 말 들고 있으면 배당?"…상장사 68%가 바꾼 배당기준일·분리과세 체크포인트 | `ISSUE_PRIMARY_CHECK` |
| 16 | `dpick-issue-20261221-06` | issue | P2 |  | Y | 599 | 고물가가 바꾼 장바구니…편의점 마감할인·셰프 간편식·겨울 호떡·붕어빵 특수 | `ISSUE_PRIMARY_CHECK` |
| 17 | `dpick-issue-20261221-07` | issue | P2 |  | Y | 624 | 코딩 없이 AI로 내 기기 광고 지우고 개조한다…'AI 역설계(디컴파일링)' 열풍 | `ISSUE_PRIMARY_CHECK` |
| 18 | `dpick-issue-20261221-08` | issue | P2 |  | Y | 572 | 2026 올해의 단어 '휴먼(Human)'…AI 콘텐츠 홍수 속 다시 귀해진 '사람의 손길' | `ISSUE_PRIMARY_CHECK` |
| 19 | `dpick-issue-20261221-09` | issue | P2 |  | Y | 544 | 2010년대 감성 역주행…Z세대·알파 세대가 '아이폰 5c'와 10년 전 패션을 찾는 이유 | `ISSUE_PRIMARY_CHECK` |
| 20 | `dpick-issue-20261222-01` | issue | P2 |  | Y | 823 | 갤럭시폰서 "헤이 챗GPT" 부른다…삼성 기본 앱 5종 연동으로 넓어지는 모바일 AI 동맹 | `ISSUE_PRIMARY_CHECK` |
| 21 | `dpick-issue-20261222-02` | issue | P2 |  | Y | 873 | "AI 최전선은 주머니 속"…무료 AI 비서 푼 구글 vs 온디바이스·보안 키우는 애플 | `ISSUE_PRIMARY_CHECK` |
| 22 | `dpick-issue-20261222-03` | issue | P2 |  | Y | 849 | 세탁소 갈 일 줄이는 '홈 웨트 클리닝'부터 휴머노이드 '클로이드'까지…CES 2027 앞둔 가전 전쟁 | `ISSUE_PRIMARY_CHECK` |
| 23 | `dpick-issue-20261222-04` | issue | P2 |  | Y | 908 | 오픈AI·조니 아이브의 첫 AI 기기, 내년으로 연기…중국 공급망 자회사 설립 뒷이야기 | `ISSUE_PRIMARY_CHECK` |
| 24 | `dpick-issue-20261222-05` | issue | P1 |  | Y | 862 | 12월 31일 지나면 놓친다! 초2 예체능 학원비·고향사랑 44%·주말부부 월세까지 2026 연말정산 신설 공제 | `ISSUE_OFFICIAL_CITED` |
| 25 | `dpick-issue-20261222-06` | issue | P1 |  | Y | 951 | "대중교통 40% 공제 올해가 마지막"…내년 세제개편 전 연내 결제 체크리스트 | `ISSUE_OFFICIAL_CITED` |
| 26 | `dpick-issue-20261222-07` | issue | P2 |  |  | 1,039 | "외식비 부담에 홈파티가 뜬다"…편의점 8천 원대 치킨·셰프 밀키트·와인 축제 대전 | `ISSUE_PRIMARY_CHECK` |
| 27 | `dpick-issue-20261222-08` | issue | P1 |  | Y | 939 | "12월인데 아이스 아메리카노·빙수가 불티"…포근한 겨울 엘니뇨가 바꾼 유통가·장바구니 | `ISSUE_OFFICIAL_CITED` |
| 28 | `dpick-issue-20261222-09` | issue | P1 |  | Y | 882 | 12m 트리에 회전목마까지…모레 개막 '한강 크리스마스 마켓'과 체험형 연말 문화 | `ISSUE_OFFICIAL_CITED` |
| 29 | `dpick-issue-20261222-10` | issue | P2 |  | Y | 977 | '어른용'부터 '40주년'까지 골라 보는 호두까기인형…연말 제야음악회·송년 무대 매진 행렬 | `ISSUE_PRIMARY_CHECK` |
| 30 | `dpick-issue-20261223-01` | issue | P2 |  | Y | 997 | "AI 코딩도구 도입했더니 신입 개발자 채용 40% 줄었다"…MIT·MS 연구가 드러낸 '초급 일자리' 지각변동 | `ISSUE_PRIMARY_CHECK` |
| 31 | `dpick-issue-20261223-02` | issue | P1 |  |  | 1,124 | 美 의회 'AI칩 수출통제법' 만장일치 통과…1월 10일 무역휴전 만료 앞두고 中 반발 | `ISSUE_OFFICIAL_CITED` |
| 32 | `dpick-issue-20261223-03` | issue | P2 |  |  | 1,069 | '시험 범위 밖 함정 문항' 하나에 120명 걸렸다…고려대 AI 부정행위가 바꾼 기말고사 | `ISSUE_PRIMARY_CHECK` |
| 33 | `dpick-issue-20261223-04` | issue | P1 |  |  | 1,113 | 11월 서울 아파트 거래 26.7% 급감…동북권 1.59% 상승 vs 동남권 0.23% | `ISSUE_OFFICIAL_CITED` |
| 34 | `dpick-issue-20261223-05` | issue | P1 |  |  | 1,009 | 카드론 금리 13.91%…고신용자·저신용자 올랐는데 중저신용자만 내렸다 | `ISSUE_OFFICIAL_CITED` |
| 35 | `dpick-issue-20261223-06` | issue | P1 |  |  | 1,149 | 성탄절 체감 -10도 '반짝 한파'…주말 서울 -11도, 한강 눈썰매장은 31일로 연기 | `ISSUE_OFFICIAL_CITED` |
| 36 | `dpick-shop-20261220-01-happyhwan` | shop | P3 | Y | Y | 419 | 상쾌환 숙취해소제 30g 52% 할인 (11,900원) — 정가 24,900원·리뷰 18,389개 | `SHOP_1220_NOINDEX` |
| 37 | `dpick-shop-20261220-02-zenu-coffee` | shop | P3 | Y | Y | 434 | 설탕 대신 스테비아·단백질로 채운 커피믹스 100개입, 51% 할인 (33,830원) | `SHOP_1220_NOINDEX` |
| 38 | `dpick-shop-20261220-03-emart-tangerine` | shop | P3 | Y | Y | 395 | 이마트몰 베스트 1위 감귤 3kg, 43% 할인 8,980원 — 겨울 간식·주스까지 한 박스로 | `SHOP_1220_NOINDEX` |
| 39 | `dpick-shop-20261220-04-gmarket-spam` | shop | P3 | Y | Y | 386 | G마켓 베스트 1위 스팸 라이트 10개, 50% 할인 14,900원 — 개당 1,490원꼴 | `SHOP_1220_NOINDEX` |
| 40 | `dpick-shop-20261220-05-vivre-cleaner` | shop | P3 | Y | Y | 380 | 49% 할인, 리뷰 3.1만 — BLDC 무선청소기 V25000이 13만 원대로 | `SHOP_1220_NOINDEX` |
| 41 | `dpick-shop-20261220-06-gap-slipper` | shop | P3 | Y | Y | 357 | 롯데온 베스트 1위 GAP 패딩 슬리퍼, 50% 할인 — 최대혜택가 27,540원 | `SHOP_1220_NOINDEX` |
| 42 | `dpick-shop-20261220-07-hanam-jjukkumi` | shop | P3 | Y | Y | 359 | G마켓 베스트 5위 하남쭈꾸미 5팩, 47,180원 — 퇴근 후 저녁 고민 끝 | `SHOP_1220_NOINDEX` |
| 43 | `dpick-shop-20261220-08-vitaminc` | shop | P3 | Y | Y | 381 | 리뷰 8.7만·40% 할인 — 비타민C 1000mg 600정(20개월분)이 27,000원 | `SHOP_1220_NOINDEX` |
| 44 | `dpick-shop-20261220-09-comet-roll` | shop | P3 | Y | Y | 375 | 42% 할인, 코멧 베이직 점보롤 16롤 63,400원 — 화장지 쟁여둘 날 | `SHOP_1220_NOINDEX` |
| 45 | `dpick-shop-20261220-10-airpods5` | shop | P3 | Y | Y | 394 | 에어팟 5세대 노이즈캔슬링, 하이마트 최대혜택가 217,550원 — 오늘 의외로 괜찮은 가격 | `SHOP_1220_NOINDEX` |
| 46 | `dpick-shop-20261220-11-iherb-goldc` | shop | P3 | Y | Y | 417 | 아이허브 Gold C 비타민C 1,000mg 240정, 17,920원 — 리뷰 39만여 개·1정당 75원꼴 | `SHOP_1220_NOINDEX` |
| 47 | `dpick-shop-20261220-12-seoneulhan-dialogue` | shop | P3 | Y | Y | 381 | 예스24 베스트 1위 『서늘한 대화』 — 정재승의 신간, 19,800원(10% 할인) | `SHOP_1220_NOINDEX` |
| 48 | `dpick-ali-20261220-01-baseus-45w-powerbank` | shop | P2 |  | Y | 907 | 주머니 속 45W 급속충전소 — Baseus 45W 미니 보조배터리, 케이블 일체형 10000mAh | `SHOP_SELLER_CHECK` |
| 49 | `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator` | shop | P2 |  | Y | 774 | 겨울 아침 시동 전 1분 — ETENWOLF ZEPHYR S3 휴대용 타이어 공기압 충전기, 160PSI·7800mAh | `SHOP_SELLER_CHECK` |
| 50 | `dpick-ali-20261220-03-baseus-bowie-mc2-air` | shop | P2 |  | Y | 739 | 귀를 막지 않는 오픈형 이어클립 — Baseus Bowie MC2 AIR, 4만 원대 클립 이어폰 | `SHOP_SELLER_CHECK` |
| 51 | `dpick-ali-20261220-04-doco-high-speed-hairdryer` | shop | P2 |  | Y | 696 | 110,000rpm 바람, 핑크빛 드라이룸 — DOCO 고속 헤어드라이어 3만 8천 원대 | `SHOP_SELLER_CHECK` |
| 52 | `dpick-ali-20261220-05-timemore-basic3-coffee-scale` | shop | P2 |  | Y | 682 | 집에서도 카페 한 잔 — TIMEMORE Basic 3 커피 스케일, 3만 6천 원대 홈카페 입문 | `SHOP_SELLER_CHECK` |
| 53 | `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket` | shop | P2 |  |  | 1,088 | 겨울밤 침대를 데우는 2만 원대 — 한일의료기 탄소열선 고급 전기요 HL-D205(25) | `SHOP_SELLER_CHECK` |
| 54 | `dpick-coupang-20261220-02-homeplanet-humidifier-4l` | shop | P2 |  | Y | 936 | 겨울 건조함엔 4L 대용량 — 홈플래닛 초음파 가습기 RD210, 2만 3천 원대 | `SHOP_SELLER_CHECK` |
| 55 | `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` | shop | P1 |  | Y | 892 | 차 시트 틈새와 책상 먼지까지 — 샤오미 무선 미니 청소기 SSXCQ01XY, 5만 원대 | `SHOP_MANUFACTURER_VERIFIED` |
| 56 | `dpick-coupang-20261220-04-morui-tl30t-powerbank` | shop | P2 |  | Y | 930 | 노트북도 채우는 65W·30000mAh — 모루이 PD 보조배터리 TL30T, 4만 2천 원대 | `SHOP_SELLER_CHECK` |
| 57 | `dpick-coupang-20261220-05-bullsone-coolant-3l` | shop | P1 |  | Y | 925 | 영하 출근길 시동 전 10초 — 불스원 사계절 물없이 바로쓰는 부동액 3L, 1만 3천 원대 | `SHOP_MANUFACTURER_VERIFIED` |
| 58 | `dpick-coupang-20261220-06-philips-na220-airfryer` | shop | P1 |  | Y | 943 | 안을 들여다보며 굽는다 — 필립스 2000 시리즈 보이는 에어프라이어 4.2L, 8만 4천 원대 | `SHOP_MANUFACTURER_VERIFIED` |
| 59 | `dpick-iherb-20261220-01-winter-immunity-vitamin-c-d3` | shop | P2 |  |  | 2,068 | 비타민C 1,000mg·비타민D3 5,000IU — 아이허브 Gold C 240정과 D3 90소프트젤 함량·복용 주의사항 | `SHOP_SELLER_CHECK` |
| 60 | `dpick-iherb-20261220-02-omega3-retg-eye-lutein` | shop | P2 |  |  | 2,013 | rTG 오메가3 1,055mg·루테인 20mg·지아잔틴 4mg — Sports Research 오메가3와 Doctor's Be | `SHOP_SELLER_CHECK` |
| 61 | `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` | shop | P2 |  |  | 1,151 | 천장에 겨울 산을 띄우는 작은 영화관 — MAGCUBIC HY300 Pro 미니 빔프로젝터, 5만 원대 | `SHOP_SELLER_CHECK` |
| 62 | `dpick-iherb-20261220-03-probiotics-gut-immunity` | shop | P2 |  |  | 1,931 | LactoBif 30(30억 CFU)·LactoBif 5(5억 CFU) — 아이허브 프로바이오틱스 60캡슐 함량·보관·복용 간 | `SHOP_SELLER_CHECK` |
| 63 | `dpick-adpick-20261220-03-gmarket-bulk-essentials` | shop | P2 |  |  | 1,352 | 화장지·세제·생수 한 번에 — G마켓에서 대용량 생필품 저렴하게 사는 법 | `SHOP_SELLER_CHECK` |
| 64 | `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump` | shop | P2 |  |  | 1,162 | 영하의 아침, 시동과 공기압을 한 번에 — UTRAI 1500A 점프스타터·150PSI 공기주입기 | `SHOP_SELLER_CHECK` |
| 65 | `dpick-iherb-20261220-04-collagen-winter-skin` | shop | P2 |  |  | 1,894 | CollagenUP 마린 콜라겐 5g·히알루론산 60mg·비타민C 90mg — 206g·464g 용량과 섭취 방법 | `SHOP_SELLER_CHECK` |
| 66 | `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` | shop | P2 |  |  | 1,564 | 겨울 가전·디지털, 11번가 슈팅배송과 해외직구로 챙기는 법 | `SHOP_SELLER_CHECK` |
| 67 | `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger` | shop | P1 |  |  | 1,093 | 책상 위 6구 100W 충전소 — UGREEN GaN 6-in-1 데스크톱 충전기, 6만 원대 | `SHOP_MANUFACTURER_VERIFIED` |
| 68 | `dpick-iherb-20261220-05-office-fatigue-magnesium-b-complex` | shop | P2 |  |  | 2,141 | 마그네슘 1정 100mg·비타민B군 8종 — Doctor's Best 마그네슘 240정과 Thorne Basic B 60캡슐  | `SHOP_SELLER_CHECK` |
| 69 | `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift` | shop | P2 |  |  | 1,479 | 연말·명절 프리미엄 식품부터 새벽배송까지 — SSG닷컴 신세계 식탁 잘 쓰는 법 | `SHOP_SELLER_CHECK` |
| 70 | `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster` | shop | P2 |  |  | 1,036 | 책상 위 커피가 식지 않게 — HOMEFISH 3단 55℃ USB 온열 코스터, 3천 원대 | `SHOP_SELLER_CHECK` |
| 71 | `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern` | shop | P2 |  |  | 1,025 | 캠핑·차박의 작은 해 — MOSLIGHTING 9900mAh 충전식 캠핑 랜턴, 1만 3천 원대 | `SHOP_SELLER_CHECK` |
| 72 | `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` | shop | P2 |  |  | 1,093 | 한겨울 외출 필수템, 2만 원대 — 알로코리아 알밤 충전식 손난로 보조배터리 WM503 | `SHOP_SELLER_CHECK` |
| 73 | `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` | shop | P2 |  |  | 1,975 | 겨울 난방비 아끼는 가전 3종 — 하이마트에서 난방가전·가습기·건조기 고르는 기준 | `SHOP_SELLER_CHECK` |
| 74 | `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery` | shop | P2 |  |  | 1,683 | 연말 홈파티 한 상, 이마트몰 밀키트와 장보기로 준비하는 순서 | `SHOP_SELLER_CHECK` |
| 75 | `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama` | shop | P2 |  | Y | 982 | 보일러 켜기 전 몸을 데우는 잠옷 — 어나더디 피치기모 커플 잠옷 세트, 1만 5천 원대 | `SHOP_SELLER_CHECK` |
| 76 | `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets` | shop | P2 |  |  | 1,757 | 새해 책상부터 바꾼다 — G마켓에서 데스크셋업·디지털·생활꿀템 고르는 법 | `SHOP_SELLER_CHECK` |
| 77 | `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` | shop | P2 |  |  | 2,022 | 건조한 겨울 피부, 롯데온 보습·스킨케어와 연말 선물세트로 챙기는 법 | `SHOP_SELLER_CHECK` |
| 78 | `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books` | shop | P2 |  |  | 1,944 | 2027년을 설계하는 책 — 예스24에서 새해 다이어리·자기계발·재테크 도서 고르기 | `SHOP_SELLER_CHECK` |
| 79 | `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` | shop | P2 |  |  | 1,129 | 크리스마스 홈파티는 2만 원대 와플메이커부터 — 유파 EKW-915WS | `SHOP_SELLER_CHECK` |
| 80 | `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle` | shop | P1 |  |  | 1,078 | 겨울 녹차·미숫가루엔 1.7L 무선 주전자 — 필립스 HD9318/00, 2만 3천 원대 | `SHOP_MANUFACTURER_VERIFIED` |
| 81 | `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` | shop | P2 |  |  | 1,088 | 어깨 뭉친 겨울 밤엔 무선 온열 안마 — 릴렉스파 3D텐션 목어깨 마사지기 J230, 3만 8천 원대 | `SHOP_SELLER_CHECK` |
| 82 | `dpick-coupang-winter-20261221-06-hululu-heated-car-seat` | shop | P2 |  |  | 1,012 | 출근길 차가운 시트엔 12V 온열시트 — HULULU 등받이 일체형, 2만 5천 원대 | `SHOP_SELLER_CHECK` |
| 83 | `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater` | shop | P1 |  |  | 1,116 | 사무실 책상 옆 보조난방, 800W 석영관히터 — 신일 SEH-W800S, 1만 9천 원대 | `SHOP_MANUFACTURER_VERIFIED` |
| 84 | `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` | shop | P2 |  |  | 1,126 | 크리스마스 분위기 한 번에 — 아날로그 TV 오르골 무드등 1978-2B, 2만 9천 원대 | `SHOP_SELLER_CHECK` |
| 85 | `dpick-travel-20261220-05-singapore-uss-night-safari` | travel | P2 |  | Y | 903 | 싱가포르 3박 4일, 유니버설 스튜디오의 낮과 야간 사파리의 밤 | `TRAVEL_OFFICIAL_CHECK` |
| 86 | `dpick-travel-20261220-04-taipei-101-maokong` | travel | P2 |  | Y | 927 | 타이베이 주말, 101 전망대와 마오콩 곤돌라로 도시와 산을 함께 | `TRAVEL_OFFICIAL_CHECK` |
| 87 | `dpick-travel-20261220-03-bangkok-chaophraya-cruise` | travel | P2 |  | Y | 931 | 방콕 첫 여행, 왕궁의 낮과 짜오프라야 디너 크루즈의 밤 | `TRAVEL_OFFICIAL_CHECK` |
| 88 | `dpick-travel-20261220-02-osaka-amazing-pass` | travel | P2 |  | Y | 978 | 오사카 주유패스 하나로 성과 전망대까지, 하루 동선 설계 | `TRAVEL_OFFICIAL_CHECK` |
| 89 | `dpick-travel-20261220-01-tokyo-disney-winter` | travel | P2 |  | Y | 941 | 도쿄 겨울 여행의 하이라이트, 디즈니 리조트 하루를 알차게 쓰는 법 | `TRAVEL_OFFICIAL_CHECK` |
| 90 | `dpick-travel-batch2-20261220-01-seoul-winter-hotel-arex-esim` | travel | P2 |  |  | 1,532 | 서울 겨울 호캉스 1박 2일, 명동·홍대 야경과 공항철도 AREX로 이어지는 코스 | `TRAVEL_OFFICIAL_CHECK` |
| 91 | `dpick-travel-batch2-20261220-02-jeju-winter-tangerine-hallasan` | travel | P2 |  |  | 1,496 | 제주 겨울 2박 3일, 감귤밭 햇살과 한라산 설경을 담는 코스 | `TRAVEL_OFFICIAL_CHECK` |
| 92 | `dpick-travel-batch2-20261220-03-fukuoka-yufuin-onsen-ryokan` | travel | P2 |  |  | 1,349 | 후쿠오카·유후인 겨울 온천 2박 3일, 료칸의 밤과 유후인노모리 열차 | `TRAVEL_OFFICIAL_CHECK` |
| 93 | `dpick-travel-batch2-20261220-04-danang-hoian-resort-banahill` | travel | P2 |  |  | 1,383 | 다낭·호이안 겨울 휴양 3박 4일, 리조트 인피니티 풀과 바나힐 골든브릿지 | `TRAVEL_OFFICIAL_CHECK` |
| 94 | `dpick-travel-batch2-20261220-05-sapporo-snow-festival-biei-tour` | travel | P2 |  |  | 1,531 | 삿포로 눈축제 2027과 비에이 일일투어, 홋카이도 겨울 3박 4일 | `TRAVEL_OFFICIAL_CHECK` |
| 95 | `dpick-adpick-20261220-01-tripcom-winter-flight-hotel` | travel | P2 |  |  | 1,373 | 겨울 항공권·호텔, 따로 찾다 비싸질까 봐 — 트립닷컴에서 한 번에 비교하는 법 | `TRAVEL_OFFICIAL_CHECK` |
| 96 | `dpick-adpick-20261220-02-kkday-japan-southeast-asia-tickets-tours` | travel | P2 |  |  | 1,336 | 일본·동남아 입장권·투어는 도착 전에 미리 — KKday로 줄 서는 시간 줄이는 법 | `TRAVEL_OFFICIAL_CHECK` |
| 97 | `dpick-inbound-kr-20261220-01-busan-winter-sea-blueline-gwangalli` | travel | P2 |  |  | 1,461 | 부산 겨울 바다 1박 2일, 해운대 블루라인파크 스카이캡슐·광안리 야경과 숙소 | `TRAVEL_OFFICIAL_CHECK` |
| 98 | `dpick-inbound-kr-20261220-02-gangwon-winter-nami-island-ski-daytrip` | travel | P2 |  |  | 1,433 | 강원도 겨울 당일치기, 남이섬 눈길과 스키·눈썰매 코스 | `TRAVEL_OFFICIAL_CHECK` |
| 99 | `dpick-inbound-kr-20261220-03-seoul-palace-hanbok-bukchon-insadong` | travel | P2 |  |  | 1,331 | 서울 고궁 겨울 산책, 경복궁 한복 체험·북촌 한옥마을·인사동 | `TRAVEL_OFFICIAL_CHECK` |
| 100 | `dpick-inbound-kr-20261220-04-seongsu-coex-seoul-shopping-esim-pass` | travel | P2 |  |  | 1,380 | 성수동·코엑스 서울 핫플 쇼핑, 공항 eSIM·교통패스 꿀팁 | `TRAVEL_OFFICIAL_CHECK` |
| 101 | `bangkok-trip-checklist-hotel-cruise-esim` | travel | P2 |  |  | 1,599 | 방콕 여행 전 호텔·크루즈·eSIM 한 번에 준비하는 체크리스트 | `TRAVEL_OFFICIAL_CHECK` |
| 102 | `bangkok-trip-checklist-hotel-cruise-esim-en` | travel | P2 |  |  | 4,010 | Bangkok Pre-Trip Checklist: Hotel, Chao Phraya Dinner Cruise & eSIM in | `TRAVEL_MULTILANG_CHECK` |
| 103 | `bangkok-trip-checklist-hotel-cruise-esim-th` | travel | P2 |  |  | 4,074 | เช็กอีกรอบก่อนไปกรุงเทพฯ: จองโรงแรม ล่องเรือดินเนอร์เจ้าพระยา และ eSIM | `TRAVEL_MULTILANG_CHECK` |
| 104 | `bangkok-hotel-chaophraya-dinner-cruise-en` | travel | P2 |  |  | 3,246 | Bangkok Hotel Deals & Chao Phraya Princess Dinner Cruise: A One-Day Pl | `TRAVEL_MULTILANG_CHECK` |
| 105 | `bangkok-hotel-chaophraya-dinner-cruise-th` | travel | P2 |  |  | 3,332 | โรงแรมกรุงเทพราคาถูก + ล่องเรือดินเนอร์เจ้าพระยา: แพลนเที่ยวกรุงเทพ 1  | `TRAVEL_MULTILANG_CHECK` |
| 106 | `osaka-amazing-pass-guide-en` | travel | P2 |  |  | 2,823 | Osaka Amazing Pass: How to Use It + One-Day Itinerary | `TRAVEL_MULTILANG_CHECK` |
| 107 | `osaka-amazing-pass-guide-th` | travel | P2 |  |  | 2,816 | บัตร Osaka Amazing Pass วิธีใช้ + แพลนเที่ยวโอซาก้า 1 วัน | `TRAVEL_MULTILANG_CHECK` |
| 108 | `dpick-agoda-winter-20261221-01-gangneung-winter-sea-oceanview` | travel | P2 |  |  | 1,332 | 강릉 겨울바다 오션뷰 호캉스 1박 2일, 정동진 해돋이와 안목 커피 한 잔 | `TRAVEL_OFFICIAL_CHECK` |
| 109 | `dpick-agoda-winter-20261221-02-sokcho-seorak-onsen-winter-sea` | travel | P2 |  |  | 1,248 | 속초 겨울 호캉스 1박 2일, 외옹치 바다향기로와 설악 온천의 밤 | `TRAVEL_OFFICIAL_CHECK` |
| 110 | `dpick-agoda-winter-20261221-03-pyeongchang-monayongpyeong-ski-resort` | travel | P2 |  |  | 1,322 | 평창 겨울방학 스키 리조트 2박 3일, 모나용평 슬로프와 발왕산 케이블카 | `TRAVEL_OFFICIAL_CHECK` |
| 111 | `dpick-agoda-winter-20261221-04-okinawa-winter-family-resort` | travel | P2 |  |  | 1,332 | 오키나와 겨울방학 가족 리조트 3박 4일, 19도의 겨울과 온나 해변 산책 | `TRAVEL_OFFICIAL_CHECK` |
| 112 | `dpick-agoda-winter-20261221-05-nhatrang-winter-resort` | travel | P2 |  |  | 1,391 | 나트랑 겨울 휴양 리조트 3박 4일, 1월의 건기와 6km 해변 산책로 | `TRAVEL_OFFICIAL_CHECK` |
| 113 | `dpick-agoda-winter-20261221-06-phuket-winter-beach-resort` | travel | P2 |  |  | 1,379 | 푸껫 겨울 휴양 리조트 3박 4일, 방타오 6km 해변과 안다만의 햇살 | `TRAVEL_OFFICIAL_CHECK` |
| 114 | `dpick-original-20261220-year-end-checklist` | tip | P1 |  | Y | 953 | 연말~내년 초 놓치기 쉬운 생활비·세금 체크리스트 4가지 | `ORIGINAL_OFFICIAL` |
| 115 | `dpick-original-20261220-winter-car-care` | tip | P1 |  |  | 2,206 | 겨울철 한파 대비 자동차 배터리·타이어·블랙박스 관리 핵심 4가지 | `ORIGINAL_OFFICIAL` |
| 116 | `dpick-original-20261220-pickle-invite` | tip | P3 |  |  | 1,163 | 말 한마디면 예약·전화·일정까지 챙기는 AI 비서 ‘[서비스명]’ 시작하기 (초대장 안내) | `SELF_PROMO` |
| 117 | `dpick-finance-tips-20261220-01-yearend-card-rent-medical` | tip | P1 |  |  | 2,681 | 2026년 귀속 연말정산 카드·월세·의료비 세액공제 놓치기 쉬운 5가지 | `FINANCE_OFFICIAL` |
| 118 | `dpick-finance-tips-20261220-02-isa-2026-2027` | tip | P1 |  |  | 2,470 | 2026~2027 ISA 계좌 비과세·9.9% 분리과세 실전 절세 가이드 | `FINANCE_OFFICIAL` |
| 119 | `dpick-finance-tips-20261220-03-deposit-100m-split` | tip | P1 |  |  | 2,335 | 1억 모으기 예·적금 금리 비교와 세금우대·비과세 쪼개기 | `FINANCE_OFFICIAL` |
| 120 | `dpick-finance-tips-20261220-04-severance-irp` | tip | P1 |  |  | 2,597 | 퇴직금 수령 전 IRP 계좌 활용으로 퇴직소득세 줄이는 법 | `FINANCE_OFFICIAL` |
| 121 | `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed` | tip | P1 |  |  | 3,172 | 2026 생애최초·신혼부부 주택 취득세 감면 요건 및 실수하기 쉬운 함정 | `FINANCE_OFFICIAL` |
| 122 | `korea-net-salary-severance-calculator-2026` | tip | P1 |  |  | 2,852 | 2026 한국 실수령액·국민연금·퇴직금 계산 가이드 — 외국인 직장인용 | `GUIDE_OFFICIAL` |
| 123 | `korea-net-salary-severance-calculator-2026-en` | tip | P1 |  |  | 7,411 | Korea Net Salary & Severance Pay Guide 2026: NPS, 4 Insurances, and Ta | `GUIDE_OFFICIAL` |
| 124 | `korea-net-salary-severance-calculator-2026-th` | tip | P1 |  |  | 8,508 | เงินเดือนสุทธิเกาหลี 2569 + เงินชดเชยการออกจากงาน (퇴직금): วิธีคำนวณประก | `GUIDE_OFFICIAL` |
| 125 | `korea-online-shopping-foreigner-checklist` | tip | P1 |  |  | 2,292 | 한국 살면서 쿠팡·롯데온 쇼핑할 때 외국인 체크포인트 (220V·KC·결제·배송) | `GUIDE_OFFICIAL` |
| 126 | `korea-online-shopping-foreigner-checklist-en` | tip | P1 |  |  | 7,057 | Shopping on Coupang & Lotte On in Korea: Foreigner Checklist for 220V, | `GUIDE_OFFICIAL` |
| 127 | `korea-online-shopping-foreigner-checklist-th` | tip | P1 |  |  | 7,284 | ช้อป Coupang และ Lotte On ในเกาหลีแบบคนต่างชาติ: เช็ก 220V, KC, การชำร | `GUIDE_OFFICIAL` |
| 128 | `korea-severance-pay-minimum-wage-calculator-en` | tip | P1 |  |  | 3,754 | Korea Severance Pay & 2026 Minimum Wage Calculator Guide | `GUIDE_OFFICIAL` |
| 129 | `korea-severance-pay-minimum-wage-calculator-th` | tip | P1 |  |  | 3,768 | คำนวณเงินชดเชย เกาหลี (퇴직금) + ค่าจ้างขั้นต่ำ 2569 และค่าจ้างวันหยุดราย | `GUIDE_OFFICIAL` |
| 130 | `korea-housing-acquisition-tax-calculator-en` | tip | P1 |  |  | 3,140 | Korea Housing Acquisition Tax Calculator: 2026 Rates & First-Time Buye | `GUIDE_OFFICIAL` |
| 131 | `korea-housing-acquisition-tax-calculator-th` | tip | P1 |  |  | 3,284 | คำนวณภาษีโอนกรรมสิทธิ์บ้านเกาหลี 2569 — อัตรา 1~3% และลดหย่อนบ้านหลังแ | `GUIDE_OFFICIAL` |
| 132 | `dpick-original-20261222-muse-invite` | tip | P3 |  |  | 2,120 | 메타 뮤즈(Muse) 초대코드 5NINXE — 가입 후 48시간 내 입력 시 10억 토큰 안내 | `SELF_PROMO` |
| 133 | `dpick-original-20261222-pickle-invite-2` | tip | P3 |  |  | 1,924 | AI 비서 [서비스명] 실사용 입문 가이드 — 처음 설정·활용 팁과 자주 묻는 질문 12 (초대 코드 WNF8F434XM4N) | `SELF_PROMO` |
| 134 | `dpick-original-20261220-morning-brief` | briefing | P3 |  | Y | 807 | 12월 20일 오늘의 이슈·알뜰 특가 핵심 3줄 요약 | `BRIEFING_INTEGRATE` |
| 135 | `dpick-original-20261221-morning-briefing` | briefing | P3 |  |  | 1,827 | 12월 21일 월요일 아침, 제철 감귤 8,980원·기모 내의 79%·에픽 무료 게임…오늘의 이슈·특가 3줄 요약 | `BRIEFING_INTEGRATE` |
| 136 | `dpick-original-20261221-lunch-tip` | original | P1 |  |  | 4,631 | 연말·새해 대출 이자 줄이는 5가지 — 중도상환수수료·금리인하요구권·대환대출 갈아타기 | `ORIGINAL_OFFICIAL` |

---
- 분류 데이터: `data/dpick-missing-sources-triage-20261231.json` · 생성 2026-12-31 05:34 KST · 라이브·manifest 무변경 스테이징 문서
