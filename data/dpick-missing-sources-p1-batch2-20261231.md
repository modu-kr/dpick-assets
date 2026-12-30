# 디픽넷 출처(sources) 없는 P1 기사 2차 공식 출처 보강 팩 (2026-12-31)

- **납품 파일**: `data/dpick-missing-sources-p1-batch2-20261231.json` (schema `dpick-patch/missing-sources-p1-pack-v1`, kind `missing-sources-p1-batch2`), 이 문서(`data/dpick-missing-sources-p1-batch2-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** · SHA-256 `d96da2589f161f51…` (분류 감사 스냅샷과 바이트 동일)
- **검증 시각**: 2026-12-31 06:01 KST · 출처 URL **32/32 HTTP 200** · 페이지 키워드 **32/32 일치**
- **상태**: 스테이징 납품 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P1-즉시 보강 가능 36건 중 **shop 4건 + tip 4건, 총 8건**. 1차 팩(6건)·짧은 기사 보강 1~7차 배치와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-coupang-20261220-05-bullsone-coolant-3l` | 쇼핑·추천템 | shop | 2026-12-20 | 925자 | **3** | 3/3 |
| 2 | `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger` | 쇼핑·추천템 | shop | 2026-12-20 | 1,093자 | **2** | 2/2 |
| 3 | `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle` | 쇼핑·추천템 | shop | 2026-12-21 | 1,078자 | **4** | 4/4 |
| 4 | `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater` | 쇼핑·추천템 | shop | 2026-12-21 | 1,116자 | **4** | 4/4 |
| 5 | `dpick-finance-tips-20261220-01-yearend-card-rent-medical` | 경제·재테크 | tip | 2026-12-20 | 2,681자 | **5** | 5/5 |
| 6 | `dpick-finance-tips-20261220-02-isa-2026-2027` | 경제·재테크 | tip | 2026-12-20 | 2,470자 | **5** | 5/5 |
| 7 | `dpick-finance-tips-20261220-04-severance-irp` | 경제·재테크 | tip | 2026-12-20 | 2,597자 | **5** | 5/5 |
| 8 | `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed` | 경제·재테크 | tip | 2026-12-20 | 3,172자 | **4** | 4/4 |

합계: 기사 8편 · 1차 출처 **32건**(고유 URL 32개) · 전 URL HTTP 200 · 키워드 일치 32/32.

## 선정 기준과 제외

- 기준: `data/dpick-missing-sources-triage-20261231.json` P1-즉시 보강 가능 36건(issue 12 · tip 17 · shop 6 · original 1) 중 ① 대표 검증 완료(verifiedRepresentatives) shop 6건 가운데 진행 중 7차 배치가 선점하지 않은 4건, ② P1 금융·세제 tip 가이드 4건. 8건 모두 라이브 `sources[]` 비어 있음 확인.
- 제외(1차 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(애드센스 짧은 기사 보강 배치 선점): 1~6차 30편 · 진행 중 7차 5편 · 진행 중 8차 5편 — 아래 목록과 대조해 **중복 0건**.
  - batch1: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
  - batch2: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
  - batch3: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
  - batch4: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
  - batch5: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
  - batch6: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
  - batch7_in_progress: `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
  - batch8_in_progress: `dpick-travel-20261220-01-tokyo-disney-winter`, `dpick-travel-20261220-02-osaka-amazing-pass`, `dpick-travel-20261220-03-bangkok-chaophraya-cruise`, `dpick-issue-20261229-02`, `dpick-coupang-20261220-04-morui-tl30t-powerbank`
- 7차가 대표 shop 6건 중 `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`·`dpick-coupang-20261220-06-philips-na220-airfryer`를 선점해 이번 팩에서 뺐다. 8차 선택분(travel 3건·issue 1건·shop 1건)과도 겹치는 기사 id가 없다.
- shop 4건은 제조사·브랜드 공식몰 또는 공식 제품 문서(제품 페이지·상품정보 고시·공식 사용설명서·공식 카탈로그)를, tip 4건은 국세청·국가법령정보센터·금융위원회·금융감독원·고용노동부의 공식 안내와 법령 조문을 사용했다.

## 기사별 출처 보강안

### 1. `dpick-coupang-20261220-05-bullsone-coolant-3l` — 영하 출근길 시동 전 10초 — 불스원 사계절 물없이 바로쓰는 부동액 3L, 1만 3천 원대

- URL: https://dpick.net/articles/dpick-coupang-20261220-05-bullsone-coolant-3l · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T11:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **불스원몰(주식회사 불스원)** — 사계절 물없이 바로쓰는 부동액 3L — 상품정보 제공 고시 · https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=11052 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 제품명 "사계절 물없이 바로쓰는 부동액 3L", 용도 차량용(에틸렌글리콜형·50부피% 희석형), 용량 3L, 주요물질 정제수·에틸렌글리콜, 안전기준 적합확인 신고번호 DA25-17-0010, 어린이 보호포장·타사 제품 혼합 금지 등 사용상 주의사항 확인
  2. **불스원몰(주식회사 불스원)** — 사계절 물없이 바로쓰는 부동액 1L — 상품정보 제공 고시 · https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=11053 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 기사에 적은 "1L 옵션" 확인 — 같은 제품군 1L 용량, 에틸렌글리콜형(50부피% 희석형), 안전기준 적합확인 신고번호 DA25-17-0010
  3. **불스원 공식 블로그** — 모든 차량에 고민없이 OK! 불스원 물 없이 바로쓰는 부동액! · https://blog.bullsone.com/338930 · 게시/기준 2024-11-27
     - 인용: 고순도 정제수와 부동액을 50:50으로 희석해 별도 희석 없이 바로 사용, 냉각수 보충 전 주행을 멈추고 엔진 열기를 충분히 식힌 뒤 장갑을 착용해야 하며 뜨거운 상태에서 캡을 열면 화상 위험이 있다는 주의 안내, MIN~MAX 적정량 보충 방법 확인

### 2. `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger` — 책상 위 6구 100W 충전소 — UGREEN GaN 6-in-1 데스크톱 충전기, 6만 원대

- URL: https://dpick.net/articles/dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T14:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **2건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **UGREEN US 공식 스토어** — UGREEN 100W 6-Port Desktop Charger · https://us.ugreen.com/products/100w-6port-desktop-charger · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 4 USB-C + 2 USB-A 6-in-1 데스크톱 충전기, 최대 100W 출력(단일 USB-C 최대 65W), 차세대 GaN 데스크톱 충전기 공식 제품 정보 확인
  2. **UGREEN 공식 글로벌 사이트(호주)** — UGREEN Zapix 100W 6-Port Desktop Charger · https://www.ugreen.com/en-au/products/au-65193 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 같은 100W 6포트 데스크톱 충전기 제품군의 공식 상세 스펙 — USB-C1/C2 최대 65W, USB-C3/C4 최대 35W, USB-A 최대 22.5W 스마트 전력 배분, GaN II, 4 USB-C+2 USB-A 포트 구성 확인(호주 플러그 번들 기준 페이지)

### 3. `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle` — 겨울 녹차·미숫가루엔 1.7L 무선 주전자 — 필립스 HD9318/00, 2만 3천 원대

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T03:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **필립스 코리아** — 시리즈 3000 플라스틱 주전자 HD9318/00 · https://www.philips.co.kr/c-p/HD9318_00/series-3000-plastic-kettle · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: HD9318/00 시리즈 3000 플라스틱 주전자 1.7L, 스프링 뚜껑·표시등, 평면 열판, 건조 상태 가열 방지·물이 끓으면 자동 전원 꺼짐 등 다중 안전 시스템 확인
  2. **필립스 코리아** — 시리즈 3000 플라스틱 주전자 HD9318/00 — 지원(매뉴얼·문서) · https://www.philips.co.kr/c-p/HD9318_00/series-3000-plastic-kettle/support · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: HD9318/00 공식 지원 페이지에서 사용 설명서·매뉴얼 문서를 제공하는 것 확인
  3. **Philips(필립스) 공식 제품 정보 시트 PDF** — Philips Series 3000 Plastic kettle HD9318/00 — Product information · https://www.documents.philips.com/assets/20240216/46325a27f9da46a68bb3b11800d6d35c.pdf · 게시/기준 2024-02-16
     - 인용: 용량 1.7L, 전원 1850-2200W, 전압 220-240V·주파수 50-60Hz, 분리형 세척 필터(Removable and washable filter), 자동 전원 차단(Automatic shut-off), 본체 소재 플라스틱, 360도 무선 베이스 확인
  4. **Philips(필립스) 공식 사용 설명서 PDF(DFU HD9318)** — Series 3000 kettle HD9318 — User manual (D000880739) · https://dam.versuni.com/m/143d23f7e0350a3f/original/D000880739-DFU-HD9318-EU9-online_V2.pdf · 게시/기준 2022-11-01
     - 인용: 물을 가열·끓이는 용도 전용, 건조 보호(물이 없거나 부족하면 자동 전원 차단), 최대 수위 초과 주입 주의, 세척 시 주전자·베이스를 물에 담그지 말 것 등 안전 안내 확인

### 4. `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater` — 사무실 책상 옆 보조난방, 800W 석영관히터 — 신일 SEH-W800S, 1만 9천 원대

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T04:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **신일전자** — 석영관 히터 SEH-G800 — 자매모델 SEH-W800S 표기 · https://www.shinil.co.kr/product/157 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: SEH-G800 제품 페이지의 자매모델로 SEH-W800S 표기, 정격전압 220V/60Hz·소비전력 800W·동작 2단계(강 800W, 약 400W), 석영관 발열체(무연·무취), 2중 안전장치, 이동 손잡이, 구성품 본체·사용설명서 확인(자매모델 SEH-G800 페이지 기준)
  2. **신일전자 고객지원** — 제품설명서(사용설명서) 목록 — SEH-G800·W800S 포함 · https://www.shinil.co.kr/ko/customer/manual.html?p=39 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: SEH-W800S가 포함된 "SEH-G800, T80K, LS160, B40S, W800S…" 공식 사용설명서 PDF가 고객지원 제품설명서 목록에 등록되어 있는 것 확인
  3. **신일전자 고객지원** — 자주 묻는 질문 — 석영관히터 사용 방법·점검·세척 · https://www.shinil.co.kr/support/faq · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 석영관히터 사용 방법과 주요 불량 증상·점검 방법, 세척 시 발열부·스위치부에 물기가 닿지 않게 하고 물에 담그지 말 것 등 공식 안내 확인
  4. **신일전자** — 2024 신일 겨울 카탈로그 — SEH-G800(자매모델 SEH-W800S) · https://www.shinil.co.kr/files/import/pds/catalog/11/_2024_-c3ff4d69.pdf · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: SEH-G800 스펙(석영관, 305x143x375mm, 약/강 800W·720kcal/h, 버튼식, 전도 안전장치)과 자매모델 SEH-W800S 표기 확인

### 5. `dpick-finance-tips-20261220-01-yearend-card-rent-medical` — 2026년 귀속 연말정산 카드·월세·의료비 세액공제 놓치기 쉬운 5가지

- URL: https://dpick.net/articles/dpick-finance-tips-20261220-01-yearend-card-rent-medical · kind `tip` · 분야 **경제·재테크** · 발행 `2026-12-20T14:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **국세청** — 2026년 귀속 연말정산 종합 안내 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=2304 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 2026년 귀속 연말정산 종합 안내(주요 정보·신고안내·월세액·주택자금 공제 등) 공식 창구 확인
  2. **국세청** — 연말정산 종합 안내 — 월세액 세액공제 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=239025&mi=2304 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 총급여 8,000만원(종합소득금액 7,000만원) 이하 무주택 세대주·배우자, 17%·15% 공제율, 월세액 연 1,000만원 한도, 국민주택규모(85㎡)·기준시가 4억원 이하, 자녀 3인 이상 100㎡, 2026년 세법 개정 배우자 공제 요건 확인
  3. **국세청** — 연말정산 종합 안내 — 특별세액공제(의료비) · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7874&mi=2304 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 총급여 3% 초과분 15% 의료비 세액공제, 일반 부양가족 연 700만원 한도, 본인·6세 이하·65세 이상·장애인 한도 없음, 미숙아·선천성이상아 20%, 난임시술비 30%, 산후조리원 출산 1회당 200만원, 실손보험금·본인부담상한제 사후환급금 등 보전액 제외 확인
  4. **국세청** — 연말정산 종합 안내 — 신용카드 등 사용금액 소득공제 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7794&mi=2304 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 신용카드 등 사용금액 소득공제의 공제율(신용카드 15%·직불카드·현금영수증 30%·전통시장·대중교통 40%, 문화체육 30%)과 총급여의 25% 최저사용금액 기준 확인
  5. **국가법령정보센터** — 조세특례제한법 제126조의2(신용카드 등 사용금액에 대한 소득공제) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029617915 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 2025년 12월 23일 개정 조문 — 2028년 12월 31일까지 적용, 자녀등 1명 350만원·2명 이상 400만원(총급여 7,000만원 초과 시 275만원·300만원), 한도 초과분 추가공제(전통시장·대중교통·문화체육 합산 연 300만원, 총급여 7,000만원 초과 시 200만원) 확인

### 6. `dpick-finance-tips-20261220-02-isa-2026-2027` — 2026~2027 ISA 계좌 비과세·9.9% 분리과세 실전 절세 가이드

- URL: https://dpick.net/articles/dpick-finance-tips-20261220-02-isa-2026-2027 · kind `tip` · 분야 **경제·재테크** · 발행 `2026-12-20T14:25:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **국가법령정보센터** — 조세특례제한법 제91조의18(개인종합자산관리계좌에 대한 과세특례) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 일반형 비과세 200만원·서민형·농어민형 400만원(직전 과세기간 총급여 5천만원·종합소득 3,800만원 이하), 비과세 한도 초과분 9% 분리과세·종합소득과세표준 합산 배제, 1인 1계좌·계약기간 3년 이상·총납입한도 1억원, 중도해지 추징 확인
  2. **국가법령정보센터** — 조세특례제한법 제91조의29(생산적금융 개인종합자산관리계좌에 대한 과세특례) · https://www.law.go.kr/lsLinkProc.do?efYd=20270101&joNo=009129&lsClsCd=L&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 2026-12-22
     - 인용: 2027년 1월 1일부터 가입·계약연장하는 생산적금융 ISA의 이자·배당 전액 비과세, 19세 이상(15세 이상 근로자) 가입, 계약기간 3년 이상, 총납입한도 2억원, 청년가입자 납입금 10% 연 200만원 한도 소득공제(총급여 7,500만원·종합소득 6,300만원 이하), 3년 내 중도해지 추징 확인
  3. **금융위원회** — 보도참고자료 — 개인종합자산관리계좌(ISA) 세제개편 및 기대효과 · https://fsc.go.kr/comm/getFile?fileNo=2&fileTy=ATTACH&srvcId=BBSTY1&upperNo=76304 · 게시/기준 2021-07-26
     - 인용: ISA가 예금·펀드·주식 등 다양한 금융상품을 한 계좌에 담아 손익통산 후 순이익 200만원(서민형·농어민형 400만원)까지 비과세, 초과분 9% 분리과세, 납입한도 연 2,000만원·총 1억원, 가입기간 3년 이상 구조임을 확인(2021년 보도참고자료 기준)
  4. **금융감독원 금융상품통합비교공시(금융상품한눈에)** — 절세금융상품 — ISA · https://finlife.fss.or.kr/finlife/main/contents.do?menuNo=700060 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: ISA 비과세(200만원, 초과분 9% 분리과세), 가입대상(만 19세 이상 거주자 또는 근로소득이 있는 만 15세 이상, 금융소득종합과세자 제외), 연간 2천만원·5년간 최대 1억원, 근거법령 조세특례제한법 제91조의18 확인
  5. **국가법령정보센터** — 소득세법 제59조의3(연금계좌세액공제) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=005903&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: ISA 계약기간 만료 후 연금계좌로 납입한 전환금액을 연금계좌 납입액에 포함하고 전환금액의 10% 또는 300만원 중 적은 금액을 세액공제 한도에 추가하는 규정 확인

### 7. `dpick-finance-tips-20261220-04-severance-irp` — 퇴직금 수령 전 IRP 계좌 활용으로 퇴직소득세 줄이는 법

- URL: https://dpick.net/articles/dpick-finance-tips-20261220-04-severance-irp · kind `tip` · 분야 **경제·재테크** · 발행 `2026-12-20T14:35:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **국세청** — 연말정산 종합 안내 — 연금계좌 세액공제 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 연금저축계좌·퇴직연금계좌(IRP 등) 세액공제 대상 납입한도 합산 연 900만원(연금저축 600만원), 공제율 15%·12%(지방소득세 포함 16.5%·13.2%), 과세이연 퇴직소득 제외, ISA 만기 전환금액 10%·300만원 한도 추가 확인
  2. **국세청** — 퇴직소득 — 퇴직소득세의 이연 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7882&mi=2304 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 퇴직일 현재 연금계좌에 있거나 연금계좌로 지급되는 경우, 퇴직하여 지급받은 날부터 60일 이내에 연금계좌에 입금되는 경우 퇴직소득세를 연금외수령 전까지 원천징수하지 않으며, 이미 원천징수된 세액은 환급 신청 가능, 과세이연계좌신고서 절차 확인
  3. **고용노동부** — 퇴직금 계산 · https://www.moel.go.kr/retirementpayCal.do · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 퇴직금 = 1일 평균임금 × 30일 × 재직일수 ÷ 365, 평균임금은 퇴직 전 3개월 임금총액 ÷ 총일수, 연간 상여금·연차수당 3/12 가산, 통상임금이 평균임금보다 크면 통상임금 기준 등 공식 계산 안내 확인
  4. **고용노동부** — 자주 하는 질문 — 퇴직금 및 평균임금 산정공식 · https://moel.go.kr/faq/faqView.do?seqRepeat=89 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 근로자퇴직급여보장법 제8조에 따라 계속근로기간 1년에 30일분 이상 평균임금을 퇴직금으로 지급, 평균임금은 산정사유 발생일 이전 3개월 임금총액 ÷ 총일수, 퇴직금 = 평균임금 × 30일분 × 계속근로일수 ÷ 365 공식 확인
  5. **국가법령정보센터** — 소득세법 제146조(퇴직소득에 대한 원천징수시기와 방법 및 원천징수영수증의 발급 등) · https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032958443 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 소득세법 제146조 제2항 — 퇴직일 현재 연금계좌에 있거나 연금계좌로 지급되는 경우, 퇴직하여 지급받은 날부터 60일 이내에 연금계좌에 입금되는 경우 연금외수령 전까지 원천징수하지 않고, 이미 원천징수된 세액은 환급 신청 가능 확인

### 8. `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed` — 2026 생애최초·신혼부부 주택 취득세 감면 요건 및 실수하기 쉬운 함정

- URL: https://dpick.net/articles/dpick-finance-tips-20261220-05-acqtax-first-home-newlywed · kind `tip` · 분야 **경제·재테크** · 발행 `2026-12-20T14:40:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 06:01 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200):
  1. **국가법령정보센터** — 지방세법 제11조(부동산 취득의 세율) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031539161 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 주택 유상거래 취득세 표준세율 — 6억원 이하 1천분의 10, 6억원 초과 9억원 이하 (취득가액 × 2 ÷ 3억원 − 3)%, 9억원 초과 1천분의 30 확인
  2. **국가법령정보센터** — 지방세특례제한법 제36조의3(생애최초 주택 구입에 대한 취득세 감면) · https://law.go.kr/LSW/lsLinkProc.do?joNo=003603&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 본인·배우자 주택 소유 사실이 없고 거주 목적·취득당시가액 12억원 이하 주택 유상거래, 2028년 12월 31일까지, 300만원 한도(전용 60㎡ 이하 공동주택·도시형생활주택·다가구·인구감소지역 주택)와 200만원 한도, 공동취득 합산 한도, 취득일부터 3년 이내 매각·증여·임대 시 추징 확인
  3. **국가법령정보센터** — 지방세특례제한법 제36조의5(출산·양육을 위한 주택 취득에 대한 취득세 감면) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029687989 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 2028년 12월 31일까지 자녀를 출산한 부모가 출산일부터 5년 이내(출산일 전 1년 이내 취득 포함) 12억원 이하 주택을 취득하고 1가구 1주택 요건을 충족하면 산출세액 500만원까지 감면(500만원 이하 면제), 3년 이내 매각·증여·임대 시 추징 확인
  4. **국가법령정보센터** — 지방세특례제한법 제36조의2(생애최초 주택 구입 신혼부부에 대한 취득세 경감) · https://law.go.kr/LSW/lsLinkProc.do?joNo=003602&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·제품 페이지)
     - 인용: 신혼부부 생애최초 주택 구입 취득세 50% 경감이 2020년 12월 31일까지로 종료된 조문임을 확인(기사에 적은 "신혼부부 취득세 50% 감면은 2020년 종료" 근거)

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | html | 일치 | 507,541B | 사계절 물없이 바로쓰는 부동액 3L / 불스원몰 | https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=11052 |
| 2 | 200 | html | 일치 | 400,901B | 사계절 물없이 바로쓰는 부동액 1L / 불스원몰 | https://www.bullsonemall.com/store/product.detail.oz?pdtIdx=11053 |
| 3 | 200 | html | 일치 | 75,595B | 모든 차량에 고민없이 OK! 불스원 물 없이 바로쓰는 부동액! | https://blog.bullsone.com/338930 |
| 4 | 200 | html | 일치 | 1,316,982B | UGREEN 100W 6-Port Desktop Charger / UGREEN US | https://us.ugreen.com/products/100w-6port-desktop-charger |
| 5 | 200 | html | 일치 | 1,449,052B | UGREEN Zapix 100W 6-Port Desktop Charger – UGREEN Official S | https://www.ugreen.com/en-au/products/au-65193 |
| 6 | 200 | html | 일치 | 648,739B | 시리즈 3000 플라스틱 주전자 HD9318/00 / 필립스 | https://www.philips.co.kr/c-p/HD9318_00/series-3000-plastic-kettle |
| 7 | 200 | html | 일치 | 463,425B | 시리즈 3000 플라스틱 주전자 플라스틱 주전자 HD9318/00 지원 / Philips | https://www.philips.co.kr/c-p/HD9318_00/series-3000-plastic-kettle/support |
| 8 | 200 | pdf | 일치 | 457,616B | PDF 3쪽 | https://www.documents.philips.com/assets/20240216/46325a27f9da46a68bb3b11800d6d35c.pdf |
| 9 | 200 | pdf | 일치 | 2,735,966B | PDF 6쪽 | https://dam.versuni.com/m/143d23f7e0350a3f/original/D000880739-DFU-HD9318-EU9-online_V2.pdf |
| 10 | 200 | html | 일치 | 11,262B | 석영관 히터 SEH-G800 / 겨울가전 / 신일전자 | https://www.shinil.co.kr/product/157 |
| 11 | 200 | html | 일치 | 443,740B | 제품설명서 / 신일전자 | https://www.shinil.co.kr/ko/customer/manual.html?p=39 |
| 12 | 200 | html | 일치 | 165,469B | 자주 묻는 질문 / 신일전자 | https://www.shinil.co.kr/support/faq |
| 13 | 200 | pdf | 일치 | 17,460,481B | PDF 32쪽 | https://www.shinil.co.kr/files/import/pds/catalog/11/_2024_-c3ff4d69.pdf |
| 14 | 200 | html | 일치 | 200,794B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=2304 |
| 15 | 200 | html | 일치 | 197,363B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=239025&mi=2304 |
| 16 | 200 | html | 일치 | 204,039B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7874&mi=2304 |
| 17 | 200 | html | 일치 | 200,305B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7794&mi=2304 |
| 18 | 200 | html | 일치 | 37,580B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029617915 |
| 19 | 200 | html | 일치 | 13,761B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |
| 20 | 200 | html | 일치 | 15,334B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/lsLinkProc.do?efYd=20270101&joNo=009129&lsClsCd=L&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |
| 21 | 200 | pdf | 일치 | 686,662B | PDF 7쪽 | https://fsc.go.kr/comm/getFile?fileNo=2&fileTy=ATTACH&srvcId=BBSTY1&upperNo=76304 |
| 22 | 200 | html | 일치 | 47,686B | 전체 / 절세금융상품 / 저축 / 금융감독원 금융상품통합비교공시 금융상품한눈에 | https://finlife.fss.or.kr/finlife/main/contents.do?menuNo=700060 |
| 23 | 200 | html | 일치 | 7,169B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=005903&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 |
| 24 | 200 | html | 일치 | 202,109B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7875&mi=2304 |
| 25 | 200 | html | 일치 | 199,194B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7882&mi=2304 |
| 26 | 200 | html | 일치 | 58,521B | 퇴직금 계산 < 고용노동부 | https://www.moel.go.kr/retirementpayCal.do |
| 27 | 200 | html | 일치 | 250,095B | 고용노동부 | https://moel.go.kr/faq/faqView.do?seqRepeat=89 |
| 28 | 200 | html | 일치 | 15,200B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032958443 |
| 29 | 200 | html | 일치 | 18,652B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031539161 |
| 30 | 200 | html | 일치 | 11,316B | 조문정보 / 국가법령정보센터 | https://law.go.kr/LSW/lsLinkProc.do?joNo=003603&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |
| 31 | 200 | html | 일치 | 17,063B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029687989 |
| 32 | 200 | html | 일치 | 7,699B | 조문정보 / 국가법령정보센터 | https://law.go.kr/LSW/lsLinkProc.do?joNo=003602&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |

검증 시각 2026-12-31 06:01 KST · 32/32 HTTP 200 · 32/32 키워드 일치 · PDF 4건은 문서 텍스트를 추출해 키워드를 확인했고, 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭(한글 7종·영문 3종) 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 공공기관 출처 호스트: `finlife.fss.or.kr`, `fsc.go.kr`, `law.go.kr`, `moel.go.kr`, `www.law.go.kr`, `www.moel.go.kr`, `www.nts.go.kr` — 전부 `.go.kr`/`.or.kr`.
- 제조사·브랜드 공식 호스트: `blog.bullsone.com`, `dam.versuni.com`, `us.ugreen.com`, `www.bullsonemall.com`, `www.documents.philips.com`, `www.philips.co.kr`, `www.shinil.co.kr`, `www.ugreen.com` — 공식몰·공식 문서 서버만 사용.
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 기존 기사에는 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

## 참고(판단 기록)

- **shop 4건 출처 성격**: 불스원몰은 (주)불스원 운영 공식몰의 상품정보 제공 고시(에틸렌글리콜형 50부피% 희석형·3L·DA25-17-0010)와 불스원 공식 블로그의 안전 사용 안내를 사용했다. UGREEN은 미국 공식 스토어와 글로벌 공식 사이트(호주 플러그 번들 페이지) 두 곳의 같은 100W 6포트 제품군 공식 페이지를 사용했고, 호주 페이지임을 `usedFor`에 명시했다. 필립스는 코리아 제품·지원 페이지와 Philips/Versuni 공식 제품 정보 PDF·사용 설명서 PDF를 사용했다. 신일은 SEH-W800S 단독 제품 페이지가 없어 공식 제품 페이지(SEH-G800)의 자매모델 표기, 공식 제품설명서 목록, 고객지원 FAQ, 2024 겨울 카탈로그를 사용했고 `usedFor`에 자매모델 페이지 기준임을 명시했다.
- **tip 4건 출처 성격**: 국세청 연말정산 종합 안내 5개 페이지(238938·239025·7874·7794·7875), 퇴직소득세 이연(7882), 국가법령정보센터 조문(조특법 제126조의2·제91조의18·제91조의29, 소득세법 제59조의3·제146조, 지방세법 제11조, 지방특례법 제36조의2·제36조의3·제36조의5), 금융위원회 2021 ISA 보도참고자료 PDF, 금융감독원 금융상품한눈에(절세금융상품), 고용노동부 퇴직금 계산·FAQ를 사용했다. 금융위원회 2016 카드뉴스(현행 제도와 다른 5년 유지 기준 포함)는 인용하지 않았다.
- **한계**: 읽기 전용 법령·안내·제품 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·요건·안전 안내를 뒷받침하는 1차 출처만 수록했다.

