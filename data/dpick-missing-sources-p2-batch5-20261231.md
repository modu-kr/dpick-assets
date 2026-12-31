# 디픽넷 출처(sources) 없는 P2 기사 5차 완결편(잔여 shop 18건) 공식 출처 보강 팩 (2026-12-31)

- **패치 파일**: `data/dpick-missing-sources-p2-batch5-20261231.json` (schema `dpick-patch/missing-sources-p2-pack-v1`, kind `missing-sources-p2-batch5`), 이 문서(`data/dpick-missing-sources-p2-batch5-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-31T10:33:40Z` · 기사 **447편** · SHA-256 `e46b4677485d1a04…`
- **검증 시각**: 2026-12-31 19:48 KST · 고유 출처 URL **33/33 HTTP 200** · 페이지 키워드 **33/33 일치**
- **상태**: 스테이징 산출물 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: P2 83건 모집단에서 P2 1~4차 팩(40건) 이후 남은 **18건(shop 18) 전수**가 이번 완결편 대상이다. 이 가운데 **15편에 공식 1차 출처 41건**을 부착(고유 URL 33개, 전 URL HTTP 200·키워드 일치)하고, 공식 출처를 끝내 확보하지 못한 **3편은 `excludedUnverifiable`**로 분리했다. P1 팩 1~4차·P2 1~4차 팩·thin-expand 1~11차와 **중복 0건**.

## 한눈에 보기 (전수 18건)

| # | 기사 id | kind | 발행 | 본문(공백 제외) | 처리 | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|
| 1 | `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket` | shop | 2026-12-20 | 1,088자 | **부착** | **5** | 5/5 |
| 2 | `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` | shop | 2026-12-20 | 1,151자 | **부착** | **2** | 2/2 |
| 3 | `dpick-adpick-20261220-03-gmarket-bulk-essentials` | shop | 2026-12-20 | 1,352자 | **부착** | **3** | 3/3 |
| 4 | `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump` | shop | 2026-12-20 | 1,162자 | **부착** | **2** | 2/2 |
| 5 | `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` | shop | 2026-12-20 | 1,564자 | **부착** | **3** | 3/3 |
| 6 | `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift` | shop | 2026-12-20 | 1,479자 | **부착** | **3** | 3/3 |
| 7 | `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` | shop | 2026-12-21 | 1,093자 | **부착** | **4** | 4/4 |
| 8 | `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` | shop | 2026-12-21 | 1,975자 | **부착** | **3** | 3/3 |
| 9 | `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery` | shop | 2026-12-21 | 1,683자 | **부착** | **3** | 3/3 |
| 10 | `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets` | shop | 2026-12-21 | 1,757자 | **부착** | **4** | 4/4 |
| 11 | `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` | shop | 2026-12-21 | 2,022자 | **부착** | **2** | 2/2 |
| 12 | `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books` | shop | 2026-12-21 | 1,944자 | **부착** | **3** | 3/3 |
| 13 | `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` | shop | 2026-12-21 | 1,129자 | **부착** | **1** | 1/1 |
| 14 | `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` | shop | 2026-12-21 | 1,088자 | **부착** | **2** | 2/2 |
| 15 | `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` | shop | 2026-12-21 | 1,126자 | **부착** | **1** | 1/1 |
| 16 | `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster` | shop | 2026-12-20 | 1,036자 | **제외(excludedUnverifiable)** | 0 | — |
| 17 | `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern` | shop | 2026-12-20 | 1,025자 | **제외(excludedUnverifiable)** | 0 | — |
| 18 | `dpick-coupang-winter-20261221-06-hululu-heated-car-seat` | shop | 2026-12-21 | 1,012자 | **제외(excludedUnverifiable)** | 0 | — |

합계: 전수 18편(shop 18, ko 18) · 부착 **15편 / 1차 출처 41건(고유 URL 33개)** · 검증 불가 제외 **3편** · 전 URL HTTP 200 · 키워드 일치 33/33.

## 선정 기준과 마감 현황

- 모집단: `data/dpick-missing-sources-triage-20261231.json`(commit `6ab7c9f3`) P2-공식 판매처·기관 확인 필요 83건(issue 23 · shop 31 · travel 29).
- 이미 라이브에 sources 가 채워진 P2 25건(thin-expand 11차가 다룬 `dpick-issue-20261220-07` 포함), P2 1차 팩(`e6a23740`, 10건)·2차(`c1c651bb`, 10건)·3차(`f158d750`, 10건)·4차(`c22d89ca`, 10건)를 빼면 남는 P2 후보는 **18건, 전부 shop**이다.
- 이번 5차(완결편)가 그 18건 전수를 처리했다: 부착 15편 + 검증 불가 3편 = 18/18. **P2 83건 분류 모집단 마감**(라이브 기채움 25 · P2 1~4차 40 · 5차 부착 15 · 5차 검증 불가 3 = 83).
- 선정 18건 모두 라이브 `sources` 0건·`checkedAtKst` 없음, P2, index 상태임을 확인했다.
- P1 팩 1~4차(31편)·P2 1~4차 팩(40편)·thin-expand 1~11차(51편) 기사 id 와 기계 대조해 **겹침 0건**.
- 다음 배치 후보: **없음(0건)** — P1 36/36·P2 83/83 분류 모집단 전량 마감.

## 검증 불가 제외(excludedUnverifiable) 3편

### `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster` — 책상 위 커피가 식지 않게 — HOMEFISH 3단 55℃ USB 온열 코스터, 3천 원대

- 후보 기관: HOMEFISH 제조사·브랜드 공식 페이지 / 알리익스프레스 상품 페이지
- 사유: 알리익스프레스 상품 페이지(s.click.aliexpress.com 제휴 링크 및 판매 페이지)는 봇 차단·리다이렉트로 본문 확인이 불가능했고(HTTP 403/비정상), HOMEFISH 브랜드의 제조사 공식 사이트·공식 규격서도 확인되지 않았다. 기사 수치(55℃·3단·리뷰 539개·₩3,560 등)는 판매처 표시 기준이며 공식 1차 출처로 대조할 수 없어 출처를 넣지 않고 검증 불가로 분리한다.
- 처리: 출처를 넣지 않는다(라이브 sources 변경 없음). 판매처 표시 기준 문구만 유지한다.

### `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern` — 캠핑·차박의 작은 해 — MOSLIGHTING 9900mAh 충전식 캠핑 랜턴, 1만 3천 원대

- 후보 기관: MOSLIGHTING 제조사 공식 페이지 / KC 전기용품안전 확인등록(YU101310-20001A) 조회
- 사유: MOSLIGHTING은 제조사 공식 사이트·공식 규격서가 확인되지 않았고 알리익스프레스 판매 페이지도 본문 확인이 불가능했다. KC 전기용품안전 확인등록 번호(YU101310-20001A)는 제품안전정보센터(safetykorea.kr) 검색이 자바스크립트 기반으로만 동작해 서버 응답 본문에서 인증 상세를 검증하지 못했다. 기사 수치(9900mAh·12시간·리뷰 4,176개 등)는 판매처 표시 기준이므로 검증 불가로 분리한다.
- 처리: 출처를 넣지 않는다(라이브 sources 변경 없음). 판매처 표시 기준 문구만 유지한다.

### `dpick-coupang-winter-20261221-06-hululu-heated-car-seat` — 출근길 차가운 시트엔 12V 온열시트 — HULULU 등받이 일체형, 2만 5천 원대

- 후보 기관: HULULU 제조사 공식 페이지 / 쿠팡 상품 페이지
- 사유: HULULU는 제조사 공식 사이트·공식 규격서가 없고 쿠팡 상품 페이지(제3자 판매자)도 봇 차단으로 본문 확인이 불가능했다. 기사의 12V 시거잭·등받이 일체형·후기 188개·평점 5.0·25,800원은 모두 쿠팡 판매 페이지 표시 값이며 이를 대조할 1차 공공·공식 출처가 없다. 억지로 일반 안전 자료를 끼워 넣지 않고 검증 불가로 분리한다.
- 처리: 출처를 넣지 않는다(라이브 sources 변경 없음). 판매처 표시 기준 문구만 유지한다.

## curl HTTP 200·키워드 검증에서 빠진 후보(참고)

- `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` · 알리익스프레스 판매 페이지 / Magcubic 제조사 PDF — 알리익스프레스 판매 페이지는 봇 차단으로 본문 확인이 불가능했고, 제조사 공식 페이지(Magcubic)의 밝기 표기는 150 ANSI(제품 페이지)·170 ANSI(제조사 PDF)로 기사 판매처 표기 290 ANSI와 차이가 있다. 제조사 공식 페이지·공식 블로그로 720P 네이티브·Android 14·180° 회전·WiFi 6·BT 5.4·5W 스피커를 검증했다.
- `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` · 11번가 슈팅배송 안내 / 아마존 글로벌 스토어 종료 공지 — 11번가 슈팅배송 안내·아마존 글로벌 스토어 종료 공지는 11번가 공식 페이지가 HTTP 403/520으로 열리지 않아 직접 검증하지 못했다. 관세·목록통관·개인통관고유부호는 관세청·찾기 쉬운 생활법령으로, 11번가 해외직구 배송 안내는 11번가 TIP 페이지로 검증했다.
- `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` · 하이마트 12월 행사 페이지(연말 총결산 세일)·e하이마트 배송 안내 — 하이마트 공식 행사 페이지·e하이마트 배송 안내는 HTTP 403 또는 동적 렌더링으로 본문 확인이 불가능해 개별 행사가·배송 시간표를 대조하지 못했다. 하이워런티(보증기간 연장) 공식 안내와 공정거래위원회·한국소비자원 난방용품 안전 주의보로 제도·안전 기준을 검증했다.
- `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` · 롯데온 2026 뷰티어워즈·브랜드데이·내일ON다 배송 안내 페이지 — 롯데온 공개 공지 페이지가 HTTP 403/미확인으로 뷰티어워즈 수상 목록·L.POINT 브랜드데이 조건·내일ON다 3만 원 무료배송 기준을 공식 출처로 대조하지 못했다. 내일ON다 서비스는 롯데e커머스 공식 블로그로, 건조한 피부 보습 원리는 영국 NHS 보습제 안내로 검증했다.
- `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` · 유파코리아 제조사 공식 페이지 / KC 전기용품 안전인증 HU07425-9029G 상세 — 유파코리아 제조사 공식 페이지가 확인되지 않았고, KC 전기용품 안전인증(HU07425-9029G)은 제품안전정보센터 검색이 자바스크립트 기반으로만 동작해 서버 응답에서 상세를 검증하지 못했다. 국립전파연구원 RRA 인증현황으로 EKW-915WS가 TSK-2126BW의 파생모델임을 검증해 1건만 부착했다.
- `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` · 제조사 공식 페이지 / 쿠팡 상품 페이지 — 쿠팡 상품 페이지는 봇 차단으로, 제조사 공식 페이지는 확인되지 않아 8곡 오르골·AA 건전지 3개·가격·후기 수를 대조하지 못했다. 국립전파연구원 RRA 인증현황(모델 1978-2B, 상호 크로바, 기기명칭 스노우 글로브)으로 인증 사실만 검증해 1건만 부착했다.
- `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` · KC 전기용품 안전확인 YU101769-23001 상세 / 쿠팡 상품 페이지 — KC 전기용품 안전확인(YU101769-23001)은 제품안전정보센터 자바스크립트 검색으로만 조회돼 서버 응답 검증이 불가능했고, 쿠팡 상품 페이지도 봇 차단이었다. 국립전파연구원 RRA 인증현황(R-R-YSk-KR-AM-J230)과 G마켓 공식 판매자 스토어로 모델·브랜드를 검증했다.
- `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` · Magcubic 제조사 PDF 사양서 (magcubicbiz.com) — 제조사 PDF는 HTTP 200으로 내려왔으나 텍스트 추출 키워드가 일치하지 않아(이미지·압축 구조) 출처로 쓰지 않고 제조사 제품 페이지·공식 블로그를 사용했다.

## 기사별 출처 보강안 (부착 15편)

### 1. `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket` — 겨울밤 침대를 데우는 2만 원대 — 한일의료기 탄소열선 고급 전기요 HL-D205(25)

- URL: https://dpick.net/articles/dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T10:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 가격·상품평 수·할인율은 쿠팡 판매 페이지 표시 값(2026-12-20 기준)이며, 제조사·인증·안전 기준만 공식·공공 출처로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한일의료기(주)** — 한일의료기(주) — 의료기·전기온열매트 전문기업 공식 홈페이지 · http://hanilmedical.co.kr/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 제조사 한일의료기(주) 공식 확인 — 국내용 전기온열매트·온열매트·마사지기 제조·판매 기업
  2. **한일의료기(주) 공식몰** — 한일의료기(주) 공식몰 — 카본매트·탄소매트·전기요 전문 · http://www.hanilmall.net/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 본사 직영 공식몰에서 온열전기요·카본매트·탄소매트 취급 확인
  3. **국립전파연구원(RRA) 적합성평가 인증현황** — (주) 한일의료기 — 전기요 HL-D205(25) 인증현황 (R-R-46A-HL-D205_25) · https://www.rra.go.kr/ko/license/A_b_popup_keyno.do?key_no=R-R-46A-HL-D205_25 · 게시/기준 2024-10-31
     - 인용: 제조자 (주)한일의료기, 기기명칭 전기요, 모델명 HL-D205(25), 인증번호 R-R-46A-HL-D205_25, 인증연월일 2024-10-31 확인
  4. **한국소비자원** — [소비자안전주의보] 겨울철 전기장판 사용 시 저온화상 주의 · https://www.kca.go.kr/home/sub.do?menukey=4006&mode=view&no=1003052349 · 게시/기준 2020-12-14
     - 인용: 전기장판(전기요) 장시간 피부 접촉 시 저온화상 위험, 수면 중 시간 예약 기능 사용·얇은 이불 덧깔기 등 안전 사용 권고
  5. **공정거래위원회·한국소비자원** — 겨울철 난방용품 화재 안전사고 주의보 발령 · https://www.ftc.go.kr/www/selectBbsNttView.do?bordCd=3&key=12&nttSn=46724 · 게시/기준 2025-12-04
     - 인용: 전기장판·전기요·전기히터·충전식 손난로 등 겨울철 난방용품 화재·과열 주의보, KC 인증제품 구입 및 장시간 고온 노출 주의 권고

### 2. `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` — 천장에 겨울 산을 띄우는 작은 영화관 — MAGCUBIC HY300 Pro 미니 빔프로젝터, 5만 원대

- URL: https://dpick.net/articles/dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **2건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 제조사 공식 페이지(Magcubic)의 표기 밝기는 150 ANSI(제품 페이지)·170 ANSI(제조사 PDF)로, 기사에 적힌 판매처 표기 290 ANSI와 차이가 있다. 알리익스프레스 판매 페이지는 봇 차단으로 대조하지 못했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **Magcubic 공식** — Magcubic HY300Pro Smart Portable Projector — Native 720P HD, 150 ANSI · https://www.magcubic.com/products/miniprojector-hy300pro · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 제조사 공식 제품 페이지 — 네이티브 1280×720(720P), Android 14, 180° 회전 설계, 5W 스피커, 리모컨·어댑터 포함 확인(제조사 표기 밝기 150 ANSI)
  2. **Magcubic 공식 블로그** — Magcubic HY300 Pro Projector: Everything You Need to Know · https://www.magcubic.com/blogs/about-projector/magcubic-hy300-pro-projector-comprehensive-guide · 게시/기준 2025-09-17
     - 인용: 제조사 공식 가이드 — 네이티브 720P, Android 14, WiFi 6, Bluetooth 5.4, 180° 회전, 자동 키스톤 보정 확인

### 3. `dpick-adpick-20261220-03-gmarket-bulk-essentials` — 화장지·세제·생수 한 번에 — G마켓에서 대용량 생필품 저렴하게 사는 법

- URL: https://dpick.net/articles/dpick-adpick-20261220-03-gmarket-bulk-essentials · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:55:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 실시간 BEST 상품 가격 예시와 쿠폰 조건은 2026-12-20 판매 페이지 표시 값이며, 스타배송·스마일배송 제도는 G마켓 공식 페이지로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **G마켓·옥션 스타배송** — [활용tip] 15,000원 이상 무료배송 혜택, 내 상품으로 매출 기회 만들기 · https://stardelivery.gmarket.com/newsupdate/?bmode=view&idx=169664313 · 게시/기준 2026-01-26
     - 인용: 스타배송 15,000원 이상 구매 시 무료배송 기준 확인
  2. **G마켓·옥션 스타배송** — G마켓·옥션 스타배송 — 오늘 주문, 내일 도착보장 · https://stardelivery.gmarket.com/home · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 스타배송 오늘 주문·내일 도착보장 서비스 안내 확인
  3. **G마켓 모바일 고객센터** — 자주묻는질문 — 스마일배송 상품을 구매하고 싶어요 · https://mobile.gmarket.co.kr/customercenter/FaqDetail?seq=11479 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 스마일배송 평일 오후 8시 전 결제 완료 시 당일 발송, 스마일배송 장바구니 합배송 안내 확인

### 4. `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump` — 영하의 아침, 시동과 공기압을 한 번에 — UTRAI 1500A 점프스타터·150PSI 공기주입기

- URL: https://dpick.net/articles/dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T13:55:00Z`
- 패치: `sourcesPatch` — `sources[]` **2건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 가격·리뷰 수·판매량은 알리익스프레스 판매 페이지 표시 값이며, 제품 사양(1500A·150PSI·12V·크기)은 UTRAI 공식 스토어 페이지로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **UTRAI 공식 스토어 (utrai.nl)** — UTRAI JS-9 starthulp met bandenpomp 150 PSI, 1500A · https://www.utrai.nl/product/utrai-js-9-jumpstarter/ · 게시/기준 2026-03-19
     - 인용: UTRAI JS-9 — 피크전류 1500A, 컴프레서 150 PSI(10.3 bar), 12V, 크기 105×48×202mm, 배터리 15,000mAh 확인
  2. **UTRAI Türkiye (utrai.com.tr)** — Jstar9 – UTRAI · https://www.utrai.com.tr/jstar9/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: UTRAI JS-9(Jstar9) — 1500A 피크 전류, 150 PSI 컴프레서, 12V 차량용, 15,000mAh 확인

### 5. `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` — 겨울 가전·디지털, 11번가 슈팅배송과 해외직구로 챙기는 법

- URL: https://dpick.net/articles/dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T14:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 11번가 슈팅배송 마감시간·아마존 글로벌 스토어 종료 공지는 11번가 공식 페이지가 HTTP 403/520으로 열리지 않아 직접 검증하지 못했고, 관세·개인통관고유부호는 관세청·생활법령, 11번가 해외직구 배송 안내는 11번가 TIP 페이지로 검증했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **관세청** — 특송물품 통관 — 목록통관·간이수입신고·면세제도 · https://www.customs.go.kr/kcs/cm/cntnts/cntntsView.do?cntntsId=819&mi=2821 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 목록통관 미화 150달러(미국 200달러) 이하, 수하인 개인통관고유부호 제출, 기준 초과 시 총과세가격 전체 과세 확인
  2. **찾기 쉬운 생활법령 정보(법제처)** — 해외직구 — 통관절차 개관·개인통관고유부호 · https://www.easylaw.go.kr/CSP/csp1/lifeLawDetail/getLifeLawDetail.do?csmfldClsfSeq=8&csmfldSeq=1504&itrfldNo=2&itritmNo=4&itrrlNo=1 · 게시/기준 2026-12-15
     - 인용: 목록통관 150달러(미국 200달러) 기준과 목록통관 시 개인통관고유부호 제출 의무 확인
  3. **11번가** — 해외직구 TIP · http://www.11st.co.kr/html/abrddlv/popAbrdDlvTip.html · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 11번가 해외직구 상품의 배송비·배송기간(배송보장일) 안내 확인

### 6. `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift` — 연말·명절 프리미엄 식품부터 새벽배송까지 — SSG닷컴 신세계 식탁 잘 쓰는 법

- URL: https://dpick.net/articles/dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T14:05:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 선물세트 구성·가격과 신세계상품권 사용처는 판매 시점에 따라 달라지며, 배송·신선보장 제도는 SSG닷컴 공식 안내서·FAQ로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **SSG닷컴** — 쓱배송 안내서 (쓱 주간·쓱 새벽·쓱 트레이더스배송) · https://event.ssg.com/eventDetail.ssg?domainSiteNo=6005&nevntId=1000000018895 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 쓱 새벽배송 당일 23시까지 주문 시 다음 날 아침 7시 전 도착, 쓱 주간/새벽배송 3,000원·4만 원 이상 무료, 트레이더스배송 4,000원·9만 원 이상 무료, 신선보장제도 안내 확인
  2. **SSG닷컴 고객센터** — 고객센터 FAQ — 쓱 새벽배송·배송비 안내 · https://www.ssg.com/customer/main.ssg · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 배송비 표 — 이마트 쓱 주간/새벽 4만 원 이상 무료, 이마트 택배배송 3만 원 이상 무료, 트레이더스배송 9만 원 이상 무료 확인
  3. **SSG닷컴 고객센터** — FAQ — 신선보장제도는 무엇인가요? · https://www.ssg.com/customer/faqKeywordList.ssg?keyword=%EC%8B%A0%EC%84%A0%EB%B3%B4%EC%9E%A5 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 신선보장제도 — 쓱 주간·새벽배송으로 받은 신선식품(과일·채소·정육·수산 등) 품질 불만족 시 교환·환불 안내 확인

### 7. `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` — 한겨울 외출 필수템, 2만 원대 — 알로코리아 알밤 충전식 손난로 보조배터리 WM503

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **알로코리아 공식몰** — 알로코리아 알밤 손난로 보조배터리 5000mAh WM503 · https://www.allokorea.com/119/?idx=562 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 제조사 공식몰의 WM503 알밤 손난로 보조배터리 5,000mAh 판매 페이지 확인
  2. **국립전파연구원(RRA) 적합성평가 인증현황** — 알로코리아 주식회사 — 손난로 보조배터리 WM503 인증현황 (R-R-OLA-WM503) · https://www.rra.go.kr/ko/license/A_b_popup_keyno.do?key_no=R-R-OLA-WM503 · 게시/기준 2024-09-25
     - 인용: 상호 알로코리아 주식회사, 기기명칭 손난로 보조배터리, 모델명 WM503, 인증번호 R-R-OLA-WM503, 인증연월일 2024-09-25 확인
  3. **공정거래위원회·한국소비자원** — 겨울철 난방용품 화재 안전사고 주의보 발령 · https://www.ftc.go.kr/www/selectBbsNttView.do?bordCd=3&key=12&nttSn=46724 · 게시/기준 2025-12-04
     - 인용: 전기장판·전기요·전기히터·충전식 손난로 등 겨울철 난방용품 화재·과열 주의보, KC 인증제품 구입 및 장시간 고온 노출 주의 권고
  4. **대한민국 정책브리핑(질병관리청 자료)** — 핫팩 붙였는데 화상?… ‘저온화상’ 예방법 · https://www.korea.kr/news/healthView.do?newsId=148881289 · 게시/기준 2020-12-17
     - 인용: 손난로·핫팩 장시간 피부 접촉 시 저온화상 위험, 피부에 바로 닿지 않도록 옷 위에 사용 권고 확인

### 8. `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` — 겨울 난방비 아끼는 가전 3종 — 하이마트에서 난방가전·가습기·건조기 고르는 기준

- URL: https://dpick.net/articles/dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:15:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 하이마트 12월 '연말 총결산 세일'의 개별 행사가(신일 전기난로 92,900원 등)는 하이마트 공식 행사 페이지가 동적으로 열려 대조하지 못했다. 하이워런티(보증기간 연장)와 난방용품 안전 기준만 공식·공공 출처로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **하이워런티(롯데하이마트)** — 하이워런티 — 상품 및 절차 안내 · https://www.hiwarranty.co.kr/product · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 롯데하이마트 하이워런티(보증기간 연장형) 안내 — 보증 대상 품목에 가습기·건조기·전기레인지·에어프라이어 등 포함, 제조사 무상보증 유형 고장 대상 확인
  2. **하이워런티(롯데하이마트)** — 하이워런티 자주 묻는 질문 · https://hiwarranty.co.kr/help/faq · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 하이마트 하이워런티 가입·서비스 기간·수리비 지원 절차 FAQ 확인
  3. **공정거래위원회·한국소비자원** — 겨울철 난방용품 화재 안전사고 주의보 발령 · https://www.ftc.go.kr/www/selectBbsNttView.do?bordCd=3&key=12&nttSn=46724 · 게시/기준 2025-12-04
     - 인용: 전기장판·전기요·전기히터·충전식 손난로 등 겨울철 난방용품 화재·과열 주의보, KC 인증제품 구입 및 장시간 고온 노출 주의 권고

### 9. `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery` — 연말 홈파티 한 상, 이마트몰 밀키트와 장보기로 준비하는 순서

- URL: https://dpick.net/articles/dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 밀키트 가격·구성과 신세계포인트 적립률은 판매 페이지 표시 값이며, 쓱배송·택배배송·신선보장 제도는 SSG닷컴 공식 안내서·FAQ로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **SSG닷컴** — 쓱배송 안내서 (쓱 주간·쓱 새벽·쓱 트레이더스배송) · https://event.ssg.com/eventDetail.ssg?domainSiteNo=6005&nevntId=1000000018895 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 쓱 새벽배송 당일 23시까지 주문 시 다음 날 아침 7시 전 도착, 쓱 주간/새벽배송 3,000원·4만 원 이상 무료, 트레이더스배송 4,000원·9만 원 이상 무료, 신선보장제도 안내 확인
  2. **SSG닷컴 고객센터** — 고객센터 FAQ — 쓱 새벽배송·배송비 안내 · https://www.ssg.com/customer/main.ssg · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 배송비 표 — 이마트 쓱 주간/새벽 4만 원 이상 무료, 이마트 택배배송 3만 원 이상 무료, 트레이더스배송 9만 원 이상 무료 확인
  3. **SSG닷컴 고객센터** — FAQ — 신선보장제도는 무엇인가요? · https://www.ssg.com/customer/faqKeywordList.ssg?keyword=%EC%8B%A0%EC%84%A0%EB%B3%B4%EC%9E%A5 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 신선보장제도 — 쓱 주간·새벽배송으로 받은 신선식품(과일·채소·정육·수산 등) 품질 불만족 시 교환·환불 안내 확인

### 10. `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets` — 새해 책상부터 바꾼다 — G마켓에서 데스크셋업·디지털·생활꿀템 고르는 법

- URL: https://dpick.net/articles/dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:25:00Z`
- 패치: `sourcesPatch` — `sources[]` **4건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 모니터암·허브 규격 등 상품별 사양은 판매 페이지 표시 값이며, 스타배송·스마일배송·꼭 멤버십 무료반품 제도는 G마켓 공식 페이지로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **G마켓·옥션 스타배송** — G마켓·옥션 스타배송 — 오늘 주문, 내일 도착보장 · https://stardelivery.gmarket.com/home · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 스타배송 오늘 주문·내일 도착보장 서비스 안내 확인
  2. **G마켓·옥션 스타배송** — [활용tip] 15,000원 이상 무료배송 혜택, 내 상품으로 매출 기회 만들기 · https://stardelivery.gmarket.com/newsupdate/?bmode=view&idx=169664313 · 게시/기준 2026-01-26
     - 인용: 스타배송 15,000원 이상 구매 시 무료배송 기준 확인
  3. **G마켓·옥션 스타배송** — [꼭 멤버십 회원 대상] 스타배송 상품 무료반품 혜택 시행 안내 (8/3부터 적용) · https://stardelivery.gmarket.com/newsupdate/?bmode=view&idx=172152779 · 게시/기준 2026-07-02
     - 인용: 꼭 멤버십 회원 스타배송 상품 무료반품 — 구매자 ID당 월 3회(반품 신청 건, 교환 제외), 가구/DIY·신선식품 카테고리 제외, 2026년 8월 3일 시행
  4. **G마켓 모바일 고객센터** — 자주묻는질문 — 스마일배송 상품을 구매하고 싶어요 · https://mobile.gmarket.co.kr/customercenter/FaqDetail?seq=11479 · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 스마일배송 평일 오후 8시 전 결제 완료 시 당일 발송, 스마일배송 장바구니 합배송 안내 확인

### 11. `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` — 건조한 겨울 피부, 롯데온 보습·스킨케어와 연말 선물세트로 챙기는 법

- URL: https://dpick.net/articles/dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:30:00Z`
- 패치: `sourcesPatch` — `sources[]` **2건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 롯데온 2026 뷰티어워즈 수상 목록·브랜드데이(L.POINT 15,000P 등)·내일ON다 3만 원 무료배송 조건은 롯데온 공개 공지가 403/미확인이라 공식 출처로 대조하지 못했다. 내일ON다 서비스 존재는 롯데e커머스 공식 블로그, 건조한 피부 보습 원리는 NHS로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **롯데e커머스 공식 블로그** — 오늘 주문하면, 내일 도착!! ‘내일온(ON)다’ 론칭! · https://story.lotteon.com/%EC%98%A4%EB%8A%98-%EC%A3%BC%EB%AC%B8%ED%95%98%EB%A9%B4-%EB%82%B4%EC%9D%BC-%EB%8F%84%EC%B0%A9-%EB%82%B4%EC%9D%BC%EC%98%A8on%EB%8B%A4-%EB%A1%A0%EC%B9%AD/ · 게시/기준 2024-04-25
     - 인용: 롯데온 익일배송 '내일온(ON)다' 전용관 운영 — 상온 상품을 주문 마감 내 결제하면 다음 날 배송 안내 확인
  2. **영국 국민보건서비스(NHS)** — Emollients — NHS · https://www.nhs.uk/tests-and-treatments/emollients/ · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 보습제(emollient)가 피부 표면에 보호막을 만들어 수분을 붙잡아 건조한 피부를 완화하며, 씻은 직후 발라주도록 권고 확인

### 12. `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books` — 2027년을 설계하는 책 — 예스24에서 새해 다이어리·자기계발·재테크 도서 고르기

- URL: https://dpick.net/articles/dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:35:00Z`
- 패치: `sourcesPatch` — `sources[]` **3건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 도서 가격·순위·다이어리 품절 상태는 2026-12-21 예스24 화면 표시 값이며, 배송비·YES포인트·YES마니아·크레마클럽 제도는 예스24 공식 안내 페이지로 확인했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **예스24** — YES마니아 — 서비스/혜택 (등급 기준·혜택) · https://www.yes24.com/notice/firstclass/infoyesmania.aspx · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: YES마니아 최근 3개월 순수 주문금액 기준(로얄 10만 원·골드 20만 원·플래티넘 30만 원 이상), 등급별 추가 적립·무료배송쿠폰·크레마클럽 무료 이용권 혜택 확인
  2. **예스24** — 영원한 YES포인트 — 서비스/혜택 · https://www.yes24.com/notice/FirstClass/infoYESPoint.aspx · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: YES포인트 유효기간 없음, 5천 원 이상 모이면 YES머니로 전환, 도서·음반·문구 5만 원 이상 주문 시 추가 적립(국내도서·eBook 제외) 확인
  3. **예스24** — 예스24 배송비 안내 (팝업) · https://m.yes24.com/Goods/Popup?viewName=DeliveryFee_Popup · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 도서·외서·직배송 중고 15,000원 이상 무료(미만 2,500원), CD/LP·DVD·문구/GIFT 20,000원 이상 무료(도서와 함께 15,000원 이상 무료) 확인

### 13. `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` — 크리스마스 홈파티는 2만 원대 와플메이커부터 — 유파 EKW-915WS

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T02:40:00Z`
- 패치: `sourcesPatch` — `sources[]` **1건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 유파코리아 와플기기 인증현황(RRA)으로 모델 EKW-915WS가 TSK-2126BW의 파생모델임을 확인했다. 소비전력 900W·가격·상품평 수는 판매처 표시 값이며 제조사·공공 1차 출처로는 대조하지 못했다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국립전파연구원(RRA) 적합성평가 인증현황** — 유파코리아(주) — 와플기기 TSK-2126BW 인증현황 (파생모델 EKW-915WS) · https://www.rra.go.kr/ko/license/A_b_popup_keyno.do?key_no=R-R-AKE-TSK-2126BW · 게시/기준 2020-06-12
     - 인용: 상호 유파코리아(주), 기기명칭 와플기기, 모델명 TSK-2126BW, 파생모델 EKW-518NK·EKW-915WS·ENW-A900, 인증번호 R-R-AKE-TSK-2126BW, 인증연월일 2020-06-12 확인

### 14. `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` — 어깨 뭉친 겨울 밤엔 무선 온열 안마 — 릴렉스파 3D텐션 목어깨 마사지기 J230, 3만 8천 원대

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T03:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **2건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: KC 적합성평가(R-R-YSk-KR-AM-J230)와 브랜드 공식 판매자 스토어로 모델·브랜드를 확인했고, 충전 규격·사용 후기·가격은 판매처 표시 값이다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국립전파연구원(RRA) 적합성평가 인증현황** — 예스카모 주식회사(YESKAMO) — 릴렉스파 마사지 기기 KR-AM-J230 인증현황 · https://www.rra.go.kr/ko/license/A_b_popup_keyno.do?key_no=R-R-YSk-KR-AM-J230 · 게시/기준 2023-11-14
     - 인용: 상호 예스카모 주식회사(YESKAMO), 기기명칭 릴렉스파 마사지 기기, 모델명 KR-AM-J230, 인증번호 R-R-YSk-KR-AM-J230, 인증연월일 2023-11-14 확인
  2. **G마켓 공식 판매자 애스파주식회사** — 애스파주식회사 — 릴렉스파 브랜드 공식 판매자 · https://minishop.gmarket.co.kr/aispaofficial · 게시/기준 기준일 없음(상시 안내·공식 페이지)
     - 인용: 릴렉스파 브랜드 공식 판매자 스토어에서 목어깨 마사지기 3D텐션 목어깨 안마기 판매 확인

### 15. `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` — 크리스마스 분위기 한 번에 — 아날로그 TV 오르골 무드등 1978-2B, 2만 9천 원대

- URL: https://dpick.net/articles/dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp · kind `shop` · 분야 **쇼핑·추천템** · 발행 `2026-12-21T04:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **1건** 추가, `checkedAtKst` `2026-12-31 19:48 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 확인 한계: 국립전파연구원 인증현황으로 모델 1978-2B(상호 크로바, 기기명칭 스노우 글로브)의 적합성평가 등록을 확인했다. 8곡·AA 건전지 3개·가격·후기 수는 판매처 표시 값이며, 이를 대조할 제조사 공식 페이지는 확인되지 않았다.
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국립전파연구원(RRA) 적합성평가 인증현황** — 크로바 — 스노우 글로브 1978-2B 인증현황 (R-R-QKV-1978-2B) · https://www.rra.go.kr/ko/license/A_b_popup_keyno.do?key_no=R-R-QKV-1978-2B · 게시/기준 2021-05-13
     - 인용: 상호 크로바, 기기명칭 스노우 글로브, 모델명 1978-2B, 인증번호 R-R-QKV-1978-2B, 제조자 Yiwu Weijiule Crafts Co.,Ltd, 인증연월일 2021-05-13 확인

## 부착 성공 vs 검증 불가 제외 (전수 18건 표)

| # | 기사 id | 처리 | 출처 수 | 사유/비고 |
|---|---|---|---|---|
| 1 | `dpick-coupang-20261220-01-hanil-hl-d205-electric-blanket` | 부착 | 5 | 공식 1차 출처 검증 완료 |
| 2 | `dpick-ali-batch2-20261220-01-magcubic-hy300-pro-projector` | 부착 | 2 | 공식 1차 출처 검증 완료 |
| 3 | `dpick-adpick-20261220-03-gmarket-bulk-essentials` | 부착 | 3 | 공식 1차 출처 검증 완료 |
| 4 | `dpick-ali-batch2-20261220-02-utrai-1500a-jump-starter-air-pump` | 부착 | 2 | 공식 1차 출처 검증 완료 |
| 5 | `dpick-adpick-20261220-04-11st-winter-appliances-overseas-shopping` | 부착 | 3 | 공식 1차 출처 검증 완료 |
| 6 | `dpick-adpick-20261220-05-ssg-shinsegae-premium-food-gift` | 부착 | 3 | 공식 1차 출처 검증 완료 |
| 7 | `dpick-ali-batch2-20261220-04-homefish-usb-mug-warmer-coaster` | 검증 불가 제외 | 0 | 공식 페이지 부재·봇 차단으로 대조 불가 |
| 8 | `dpick-ali-batch2-20261220-05-moslighting-9900-camping-lantern` | 검증 불가 제외 | 0 | 공식 페이지 부재·봇 차단으로 대조 불가 |
| 9 | `dpick-coupang-winter-20261221-01-alorikorea-wm503-handwarmer` | 부착 | 4 | 공식 1차 출처 검증 완료 |
| 10 | `dpick-adpick-batch2-20261221-01-himart-winter-heating-appliances` | 부착 | 3 | 공식 1차 출처 검증 완료 |
| 11 | `dpick-adpick-batch2-20261221-02-emart-homeparty-mealkit-grocery` | 부착 | 3 | 공식 1차 출처 검증 완료 |
| 12 | `dpick-adpick-batch2-20261221-03-gmarket-desk-setup-digital-life-gadgets` | 부착 | 4 | 공식 1차 출처 검증 완료 |
| 13 | `dpick-adpick-batch2-20261221-04-lotteon-winter-skincare-gift-sets` | 부착 | 2 | 공식 1차 출처 검증 완료 |
| 14 | `dpick-adpick-batch2-20261221-05-yes24-2027-diary-selfhelp-finance-books` | 부착 | 3 | 공식 1차 출처 검증 완료 |
| 15 | `dpick-coupang-winter-20261221-03-ufa-ekw915ws-waffle-maker` | 부착 | 1 | 공식 1차 출처 검증 완료 |
| 16 | `dpick-coupang-winter-20261221-05-relaxspa-j230-neck-massager` | 부착 | 2 | 공식 1차 출처 검증 완료 |
| 17 | `dpick-coupang-winter-20261221-06-hululu-heated-car-seat` | 검증 불가 제외 | 0 | 공식 페이지 부재·봇 차단으로 대조 불가 |
| 18 | `dpick-coupang-winter-20261221-08-analog-tv-christmas-ornament-lamp` | 부착 | 1 | 공식 1차 출처 검증 완료 |

