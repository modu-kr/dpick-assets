# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 8차 (2026-12-31)

- **보강안 파일**: `data/dpick-adsense-thin-expand-batch8-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch8`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 06:18 KST)
- **검증 시각**: 2026-12-31 06:15 KST · 출처 URL **42/42 HTTP 200**
- **상태**: 스테이징 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **앞선 배치와의 관계**: 선행 보강 4편·1차~7차·9차 보강분과 겹치지 않는 5편(중복 0건). 푸시 전 GitHub `main`의 `data/dpick-adsense-thin-expand*-20261231.json` 8개(batch1~7·9)의 `articles[].id`와 교집합 0건을 확인했다.

## 한눈에 보기

| # | 기사 id | kind | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-travel-20261220-01-tokyo-disney-winter` | travel | 여행 | 941 | **1812** / 2406 | 2 | 4 | 3 | 9 |
| 2 | `dpick-travel-20261220-02-osaka-amazing-pass` | travel | 여행 | 978 | **1856** / 2407 | 2 | 4 | 3 | 9 |
| 3 | `dpick-travel-20261220-03-bangkok-chaophraya-cruise` | travel | 여행 | 931 | **1806** / 2379 | 2 | 4 | 3 | 8 |
| 4 | `dpick-issue-20261229-02` | original | 가전·라이프 | 977 | **1914** / 2524 | 2 | 4 | 3 | 10 |
| 5 | `dpick-coupang-20261220-04-morui-tl30t-powerbank` | shop | 쇼핑·추천템 | 930 | **1832** / 2357 | 2 | 4 | 3 | 7 |

## 선정 기준과 제외 목록

- 기준 목록: `data/dpick-adsense-readiness-audit-20261231.json`의 `articles.thinList` **68편** 중 미보강 레거시 **47편**(remaining_legacy 28 + other_1220_legacy 19).
- **제외(선행 보강 4편)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 5편)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(2차 5편)**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
- **제외(3차 5편)**: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
- **제외(4차 5편)**: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
- **제외(5차 5편)**: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
- **제외(6차 5편)**: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
- **제외(7차 5편)**: `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
- **제외(9차 5편)**: `dpick-issue-20261222-06`, `dpick-issue-20261221-04`, `dpick-recipe-20261230-16-yeongeunjorim`, `dpick-original-20261220-year-end-checklist`, `dpick-coupang-20261220-05-bullsone-coolant-3l`
- **제외(12-20 쇼핑 특가 12편, noindex)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08`)**: `dpick-issue-20261230-trend-08`
- **시의성·엔터테인먼트로 스킵**: `dpick-issue-20261222-09`(한강 크리스마스 마켓 기사로 행사 종료), `dpick-issue-20261222-10`(호두까기인형·송년 공연 기사로 행사 종료), `dpick-issue-20261228-fun3-03`(황연주 은퇴 경기 기사로 엔터테인먼트 계열), `dpick-issue-20261228-08`(12월 28~31일 경제 달력 기사로 주간 기한 경과), `dpick-original-20261220-morning-brief`(12월 20일 모닝 브리핑으로 시의성 경과)
- **1차 출처 검증 불가로 스킵**: `dpick-issue-20261224-10`(호텔스컴바인·카약 검색 데이터의 1차(자사) 공개 URL을 curl로 확인할 수 없어 제외), `dpick-issue-20261220-07`(Z세대 디지털 피로 기사로 1차 공식 출처 검증 불가), `dpick-issue-20261222-04`(오픈AI·조니 아이브 AI 기기 기사로 시의성·1차 출처 확인 불가), `dpick-ali-20261220-04-doco-high-speed-hairdryer`(판매처(알리익스프레스) 페이지가 curl 403, 공식 제조사 페이지 확인 불가), `dpick-coupang-20261220-02-homeplanet-humidifier-4l`(쿠팡 PB 상품으로 1차 공식 출처(제조사·기관) 확인 불가), `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`(쿠팡 판매 페이지가 curl 403, 1차 공식 출처 확인 불가)
- **선정 5편**: `dpick-travel-20261220-01-tokyo-disney-winter`, `dpick-travel-20261220-02-osaka-amazing-pass`, `dpick-travel-20261220-03-bangkok-chaophraya-cruise`, `dpick-issue-20261229-02`, `dpick-coupang-20261220-04-morui-tl30t-powerbank`
- **남은 레거시(차순위)**: 없음

## 기사별 보강 내용

### 1. `dpick-travel-20261220-01-tokyo-disney-winter` — 도쿄 겨울 여행의 하이라이트, 디즈니 리조트 하루를 알차게 쓰는 법

- URL: https://dpick.net/articles/dpick-travel-20261220-01-tokyo-disney-winter · kind `travel` · 분야 **여행**
- 본문: **941자 → 1812자**(공백 제외), 2406자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「도쿄 디즈니 리조트 1일 패스포트 예약 규칙(공식 안내)」 7행×2열 / 「시부야 스카이 요금·운영(공식)」 6행×3열
- 기준일: `2026-12-31 06:20 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-travel-20261220-01a.webp` 외 2장)
- 참고: 여행 기사는 기존 `actionLink`(제휴 링크)·`stayCta`(아고다)·`disclosure`를 그대로 두고, `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle`·`imageCaption`만 추가했다.
- 출처(전부 curl HTTP 200):
  - 도쿄 디즈니 리조트 공식 FAQ — [Park Tickets] Please tell me about the park ticket prices. · https://faq-en.tokyodisneyresort.jp/answer/6ad9b742963d9770aa66151b/
  - 도쿄 디즈니 리조트 공식 FAQ — [Park tickets] From what age do guests need a park ticket to enter the park? · https://faq-en.tokyodisneyresort.jp/answer/680ba03d71b483fd12254f3d/
  - 도쿄 디즈니 리조트 공식 FAQ — [Park Tickets] When can I purchase park tickets? · https://faq-en.tokyodisneyresort.jp/answer/6adecf6b963d9770aa239fe7/
  - 도쿄 디즈니 리조트 공식 FAQ — [Park ticket purchases (online)] Regarding the quantity and types of park tickets that can be purchased online at a time. · https://faq-en.tokyodisneyresort.jp/answer/680ba04d653107a250adda5b/
  - 도쿄 디즈니 리조트 공식 FAQ — [Park Tickets] Where can I purchase park tickets? · https://faq-en.tokyodisneyresort.jp/answer/680ba04d01fdf7431bafb5c8/
  - 도쿄 디즈니 리조트 공식 FAQ — [Park tickets] I wish to know the meaning of "the fixed admission date" and "the expiration date" of Park tickets. · https://faq-en.tokyodisneyresort.jp/answer/680ba053e1d0a08019a6a22e/
  - SHIBUYA SKY (도쿄 시부야 스크램블 스퀘어) — 展望施設「SHIBUYA SKY(渋谷スカイ)」について · https://www.shibuya-scramble-square.com/sky/
  - SHIBUYA SKY (도쿄 시부야 스크램블 스퀘어) — チケット購入 | SHIBUYA SKY · https://www.shibuya-scramble-square.com/sky/ticket/
  - Airalo — Japan eSIM · https://www.airalo.com/japan-esim

### 2. `dpick-travel-20261220-02-osaka-amazing-pass` — 오사카 주유패스 하나로 성과 전망대까지, 하루 동선 설계

- URL: https://dpick.net/articles/dpick-travel-20261220-02-osaka-amazing-pass · kind `travel` · 분야 **여행**
- 본문: **978자 → 1856자**(공백 제외), 2407자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「OSAKA AMAZING PASS 종류와 가격(공식)」 6행×3열 / 「오사카 하루 동선 명소 운영·요금(공식)」 5행×3열
- 기준일: `2026-12-31 06:20 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-travel-20261220-02a.webp` 외 2장)
- 참고: 여행 기사는 기존 `actionLink`(제휴 링크)·`stayCta`(아고다)·`disclosure`를 그대로 두고, `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle`·`imageCaption`만 추가했다.
- 출처(전부 curl HTTP 200):
  - OSAKA AMAZING PASS (슬럿토 간사이) — OSAKA AMAZING PASS — 약 40곳 관광시설 무료 입장·전철·버스 무제한 · https://osaka-amazing-pass.com/en/
  - OSAKA AMAZING PASS (슬럿토 간사이) — INFORMATION — 발매 기간·이용 기간 · https://osaka-amazing-pass.com/info.html
  - OSAKA AMAZING PASS (슬럿토 간사이) — 1day/2day — 이용 방법·대상 구간 · https://osaka-amazing-pass.com/howto_about_1day.html
  - OSAKA AMAZING PASS (슬럿토 간사이) — Participating attractions — 참여 시설 · https://osaka-amazing-pass.com/en/service_free.html
  - 오사카성 천수각 — ご利用案内(이용 안내) — 관람 시간·이용 요금 · https://www.osakacastle.net/guide/
  - ABENO HARUKAS OBSERVATORY (하루카스 300) — Operation information — 운영 시간·입장료 · https://www.abenoharukas-300.jp/en/observatory/information.html
  - 유니버설 스튜디오 재팬 — Universal Express Pass — 공식 판매 페이지 · https://www.usj.co.jp/web/en/us/tickets/express-pass
  - 오사카 메트로 — Osaka Metro — 공식 영문 안내 · https://www.osakametro.co.jp/en/
  - Airalo — Japan eSIM · https://www.airalo.com/japan-esim

### 3. `dpick-travel-20261220-03-bangkok-chaophraya-cruise` — 방콕 첫 여행, 왕궁의 낮과 짜오프라야 디너 크루즈의 밤

- URL: https://dpick.net/articles/dpick-travel-20261220-03-bangkok-chaophraya-cruise · kind `travel` · 분야 **여행**
- 본문: **931자 → 1806자**(공백 제외), 2379자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「방콕 왕궁·짜오프라야 크루즈·스파 운영(공식)」 5행×3열 / 「방콕 하루 동선과 이동 팁」 5행×3열
- 기준일: `2026-12-31 06:20 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-travel-20261220-03a.webp` 외 2장)
- 참고: 여행 기사는 기존 `actionLink`(제휴 링크)·`stayCta`(아고다)·`disclosure`를 그대로 두고, `faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle`·`imageCaption`만 추가했다.
- 출처(전부 curl HTTP 200):
  - The Grand Palace (태국 왕실사무국) — Practical Information — 입장료·복장 규정·오시는 길 · https://www.royalgrandpalace.th/en/visit/practical-information
  - The Grand Palace (태국 왕실사무국) — Buy Ticket — 티켓 안내 · https://www.royalgrandpalace.th/en/buy-ticket
  - The Grand Palace (태국 왕실사무국) — FAQ — 자주 묻는 질문 · https://www.royalgrandpalace.th/en/visit/faq
  - Chao Phraya Princess (트라이스타 플로팅 레스토랑) — Chao Phraya Princess Dinner Cruise — 공식 홈페이지 · https://www.chaophrayaprincess.com/
  - Chao Phraya Princess (트라이스타 플로팅 레스토랑) — Reservations — 예약 안내 · https://www.chaophrayaprincess.com/reservations.php
  - Chao Phraya Princess (트라이스타 플로팅 레스토랑) — About Us — 운영사 소개 · https://www.chaophrayaprincess.com/aboutus.php
  - Let's Relax Spa — Bangkok Central World (Leisure Space) — 지점 안내 · https://letsrelaxspa.com/branches/bangkok-leisure-space-centralworld/
  - Let's Relax Spa — Let's Relax Spa — 공식 홈페이지 · https://www.letsrelaxspa.com/

### 4. `dpick-issue-20261229-02` — "동파 위험, 스마트싱스로 먼저 알린다"…삼성 '비스포크 AI' 의류케어 가전

- URL: https://dpick.net/articles/dpick-issue-20261229-02 · kind `original` · 분야 **가전·라이프**
- 본문: **977자 → 1914자**(공백 제외), 2524자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「비스포크 AI 의류케어 가전 결빙 대응(삼성전자서비스)」 4행×3열 / 「한파에 도움이 되는 기능과 공식 수치」 6행×3열
- 기준일: `2026-12-31 06:20 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261229-02-1.webp` 외 1장)
- 참고: 기존 라이브 `original` 기사에는 `faq`·`cautions`·`compareTables`·`disclosure`·`subtitle`·`byline`·`categoryLabel`·`checkedAt`가 없어 이번 보강안에서 새로 추가했다(개발 반영 시 `kind`와 무관하게 해당 필드를 렌더링하는지 확인 필요).
- 출처(전부 curl HTTP 200):
  - 삼성전자서비스 — [삼성 세탁기] 2026 비스포크 AI 콤보 결빙 방지 설정 방법 · https://www.samsungsvc.co.kr/solution/5087500
  - 삼성전자서비스 — [삼성 세탁기] 2026 비스포크 AI 세탁기 결빙 방지 설정 방법 · https://www.samsungsvc.co.kr/solution/5087516
  - 삼성전자서비스 — [삼성 건조기] 2026 비스포크 AI 건조기 결빙 방지 설정 및 결빙 제거 설정 방법 · https://www.samsungsvc.co.kr/solution/5087525
  - 삼성전자서비스 — [삼성 세탁기] 겨울철 세탁기, 건조기 결빙 예방, 해동 방법 · https://www.samsungsvc.co.kr/solution/1734177
  - 삼성전자서비스 — [삼성 세탁기] BESPOKE AI 콤보 결빙 시 해동 방법이 궁금해요 · https://www.samsungsvc.co.kr/solution/2948625
  - 삼성전자서비스 — 삼성전자서비스, 'AI 가전' 시대 맞아 '원격 상담 서비스' 본격화 · https://www.samsungsvc.co.kr/intro/news/3031046
  - 삼성전자서비스 — 삼성전자서비스 AI 사전 케어 알림 — 기사 · https://www.samsungsvc.co.kr/intro/news/3034006
  - 삼성전자 뉴스룸 — 삼성전자, 2026년형 일체형 세탁건조기 '비스포크 AI 콤보' 출시 · https://news.samsung.com/kr/삼성전자-2026년형-일체형-세탁건조기-비스포크-ai-콤보
  - 삼성전자 뉴스룸 — 삼성전자, 2026년형 에어드레서 신제품 공개 · https://news.samsung.com/kr/삼성전자-2026년형-에어드레서-신제품-공개
  - 삼성전자 뉴스룸 — 매서운 한파에도 쾌적하고 안락하게! 똑똑한 겨울나기: 비스포크 가전 활용법 · https://news.samsung.com/kr/매서운-한파에도-쾌적하고-안락하게-똑똑한-겨울나

### 5. `dpick-coupang-20261220-04-morui-tl30t-powerbank` — 노트북도 채우는 65W·30000mAh — 모루이 PD 보조배터리 TL30T, 4만 2천 원대

- URL: https://dpick.net/articles/dpick-coupang-20261220-04-morui-tl30t-powerbank · kind `shop` · 분야 **쇼핑·추천템**
- 본문: **930자 → 1832자**(공백 제외), 2357자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「모루이 TL30T 기본 사양(판매 페이지 기준)」 7행×2열 / 「항공기 보조배터리 기내 반입 기준(2026년 4월 20일부터)」 6행×3열
- 기준일: `2026-12-31 06:20 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-coupang-20261220-04a.webp` 외 2장)
- 참고: 쇼핑 기사는 기존 `actionLink`(쿠팡 파트너스)·`disclosure`를 유지(고지 문구에 확인 기준일·AI 이미지 안내 추가)하고, `imageAlt`·`imageCaption`·`imageNotice`·`faq`·`cautions`·`compareTables`·`sources`·`checkedAtKst`·`subtitle`·`category`·`categoryLabel`·`author`·`byline`을 새로 넣었다.
- 출처(전부 curl HTTP 200):
  - 대한민국 정책브리핑(국토교통부) — 우리 기준이 세계 표준으로 … 보조배터리 2개 제한, 기내 사용·충전 전면 금지 · https://www.korea.kr/briefing/pressReleaseView.do?newsId=156753374
  - 대한민국 정책브리핑 — 보조배터리 여객기 반입, 20일부터 1인당 2개까지만 허용 · https://www.korea.kr/news/policyNewsView.do?newsId=148962298
  - 대한민국 정책브리핑 — 국민안전의 날, 보조배터리부터 해외안전경보까지! 해외여행 떠날 때 안전 수칙! · https://www.korea.kr/news/reporterView.do?newsId=148962296
  - 인천국제공항 — 제한물품 — 보조배터리 등 · https://iasc.airport.kr/ap_ko/905/subview.do
  - 인천국제공항 — 보조배터리 기내반입 기준 안내(26. 4. 20.~) · https://www.airport.kr/ap_ko/1011/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGYXBfa28lMkYxNzUlMkYxMzkzNzYlMkZhcnRjbFZpZXcuZG8lM0Y%3D
  - 인천국제공항 — 제한물품 FAQ — 배터리를 기내 반입할 수 있나요? · https://www.airport.kr/ap_ko/907/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGYXBfa28lMkY5NDYlMkYxMzg0MjclMkZhcnRjbFZpZXcuZG8lM0Y%3D
  - USB-IF — USB Charger (USB Power Delivery) · https://www.usb.org/usb-charger-pd

## 참고 메모

- **`sourceNotVerifiableSkipped`는 시점 기준 보류**: 8차 선정 시점(06:15 KST)에 1차 출처를 확인하지 못해 제외한 후보이며, 이후 1차 출처가 확인되면 다음 차수에서 재검토한다(10차에서 이 중 일부가 선정됨).

## 검증

- **1차 출처 URL**: 42개 고유 URL 전부 **HTTP 200** (2026-12-31 06:15 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,806~1,914자, 공백 포함 2,357~2,524자 (목표 1,800~2,100 / 2,300~2,550)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 8개 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **출처 도메인**: `.go.kr`/`.or.kr`/`.kr` 공공기관(korea.kr, airport.kr, samsungsvc.co.kr)과 공식 기관·기업·시설 채널(도쿄 디즈니 리조트 공식 FAQ, SHIBUYA SKY, Airalo, OSAKA AMAZING PASS·오사카성·하루카스 300·USJ·오사카 메트로, 태국 왕궁·짜오프라야 프린세스·렛츠 릴렉스, 삼성전자 뉴스룸, USB-IF).
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 보강안에서는 건드리지 않음).

