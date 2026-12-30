# 디픽넷 애드센스 승인 대비 — 라이브 읽기 전용 QA 감사 (2026-12-31)

- **납품 파일**: `data/dpick-adsense-readiness-audit-20261231.json` (schema `dpick-patch/adsense-readiness-audit-v1`), 이 문서
- **감사 성격**: 완전 **읽기 전용**. 라이브 사이트·`data/articles.json`·`data/manifest.json` 무변경.
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** · 라이브 빌드 마커 `v20261230a193` (조회 2026-12-31 04:38 KST)
- **검증 시각**: 2026-12-31 04:38~05:05 KST · sitemap 1,063 URL 전수 200 · 기사 페이지 444건 전수 확인 · 이미지 881건 200 · 출처 URL 2,482건 확인

## 한눈에 보기 (핵심 수치)

| 항목 | 값 |
|---|---|
| 총 기사 | **444편** (original 245 · shop 50 · issue 35 · travel 29 · tip 26 · festival 19 · recipe 16 · hobby 12 · gov 6 · pick 3 · briefing 3) |
| 본문 글자 수 분포(공백 제외) | **<500: 12 · 500~999: 56 · 1,000~1,799: 259 · 1,800+: 117** (중앙값 1,382 · 최소 357 · 최대 9,874) |
| **<1,000자 얇은 기사** | **68편** — 12-20 쇼핑 특가 12(noindex) · 유팀 보강 대기 4 · 모팀 1차 스테이징 5 · 12-20 레거시 19 · 그 외 레거시 28 |
| <1,000자 중 실제 미보강 | **47편** (issue 18 · shop 11 · original 10 · travel 5 · recipe 1 · tip 1 · briefing 1) |
| 중복·유사 title / metaDescription | **0건 / 0건** (최고 유사도 0.676) |
| 연예 · 타임머신/타임캡슐 · 최저가 · 금지 언론사 · 실명/개인Gmail | **0 · 0 · 0 · 0 · 0** (오탐만 존재) |
| `checkedAtKst` | 보유 296(표준 240 · 범위 서식 56) · **누락 148** |
| 정책 페이지 | `/about` `/privacy` `/terms` `/contact` `/robots.txt` `/ads.txt` `/sitemap.xml` **7/7 HTTP 200 · 실본문 확인** |
| 보안문자 | **유지** (문의 이메일 canvas 캡차, 이메일 XOR+base64 은닉·도메인 dpick.net) |
| sitemap.xml | **840 URL 전부 200** · 중복 0 · 그중 **타임캡슐 192 URL 잔존(index,follow)** ← P0 |
| 상세 sitemap 4종 | 223 URL 전부 200 |
| 기사 페이지 | 430개 200(index 418 · noindex 12[12-20 쇼핑 특가]) · en/th 언어판 14건은 `/en|/th/articles/…` 로 200 |
| soft-404 | 없음 (없는 기사·경로 → HTTP 404 + noindex) |
| 이미지 | 고유 경로 **881/881 HTTP 200** |
| 출처 링크 | 고유 2,482 URL — 200 2,310 · 리다이렉트 8 · 연결거부/타임아웃 151(정부 WAF 추정) · **사망 링크 확인 0** |
| `dpick.pages.dev` | `/`·각 페이지 **301 → dpick.net** (단 `/sitemap.xml`·`/robots.txt` 만 200) |

> **글자 수 기준 안내(중요)**: 이 감사의 "본문 글자 수"는 화면에 실제로 보이는 본문(제목 + 문단 + `list` 항목, 공백 제외, `heading`/`paragraphs` 중복 제외)이다. 종전 1·2차 보강안의 "<1,000자 162편"은 `h`+`p` 블록만 세어 나온 수치로, `list`(체크리스트·항목)를 포함하면 그중 94편은 이미 1,000자 이상이다. 따라서 실제 얇은 글은 **68편**이다. (2차 배치는 h+p 424~452자로 선정된 5편이 `list` 포함 1,077~1,428자여서 68편 목록에는 들어가지 않는다.)

## 1. 라이브 기사 전수 스캔 (`https://dpick.net/data/articles.json`, 444편)

### 1-1. 카테고리별 편수

| kind | 편수 |
|---|---|
| `original` | 245 |
| `shop` | 50 |
| `issue` | 35 |
| `travel` | 29 |
| `tip` | 26 |
| `festival` | 19 |
| `recipe` | 16 |
| `hobby` | 12 |
| `gov` | 6 |
| `pick` | 3 |
| `briefing` | 3 |

- 디픽매거진 원본 분야(origCatLabel, 383편): 경제·재테크 75 · 쇼핑·추천템 66 · IT·AI 57 · 정부혜택 53 · 생활꿀팁 50 · 여행 42 · 이슈·트렌드 31 · 브리핑 9

- 배지(badge) 기준: 디픽매거진 251 · 쇼핑추천 50 · 이슈 35 · 여행 23 · 축제 19 · 디픽레시피 16 · 취미 12 · 생활꿀팁 10 · 정부혜택 6 · 추천가이드 5 · คู่มือแนะนำ 4 · Guide 4 · 브리핑 3 · ท่องเที่ยว 3 · Travel 3

### 1-2. 본문 글자 수 분포(공백 제외, 가시 본문 전체)

| 구간 | 편수 | 비율 |
|---|---|---|
| ~499자 | 12 | 2.7% |
| 500~999자 | 56 | 12.6% |
| 1,000~1,799자 | 259 | 58.3% |
| 1,800자+ | 117 | 26.4% |

- 중앙값 1382자 · 최소 357자 · 최대 9874자
- kind별 중앙값: original 1,400(최소 589) · shop 1,036(최소 357) · issue 951(최소 544) · travel 1,380(최소 903) · tip 3,284 · festival 1,350 · recipe 1,560 · hobby 5,342 · gov 1,507 · briefing 1,715 · pick 6,097

### 1-3. <1,000자 얇은 기사 전수 목록 (68편)

| 그룹 | 편수 | 상태 |
|---|---|---|
| 12-20 쇼핑 특가 (noindex) | 12 | `dpick-shop-20261220-*` — **이미 `noindex, follow` + 사이트맵 제외** (승인 위험 낮음) |
| 유팀 보강 완료(스테이징) | 4 | `trend-02` · `20261221-06/08/09` — 보강안 완료, **라이브 미반영** |
| 모팀 1차 스테이징 | 5 | `trend-01/03/04/05/09` — `data/dpick-adsense-thin-expand-20261231.json` |
| 12-20 레거시(비쇼핑특가) | 19 | shop(ali·coupang) 10 · travel 5 · issue 2 · briefing 1 · tip 1 |
| 그 외 레거시 | 28 | issue 16 · original 10 · shop 1 · recipe 1 |

#### (a) 12-20 쇼핑 특가 12편 — noindex·사이트맵 제외 (별도 표기)

| # | id | 글자(공백 제외) | 제목 |
|---|---|---|---|
| 1 | `dpick-shop-20261220-06-gap-slipper` | 357 | 롯데온 베스트 1위 GAP 패딩 슬리퍼, 50% 할인 — 최대혜택가 27,540원 |
| 2 | `dpick-shop-20261220-07-hanam-jjukkumi` | 359 | G마켓 베스트 5위 하남쭈꾸미 5팩, 47,180원 — 퇴근 후 저녁 고민 끝 |
| 3 | `dpick-shop-20261220-09-comet-roll` | 375 | 42% 할인, 코멧 베이직 점보롤 16롤 63,400원 — 화장지 쟁여둘 날 |
| 4 | `dpick-shop-20261220-05-vivre-cleaner` | 380 | 49% 할인, 리뷰 3.1만 — BLDC 무선청소기 V25000이 13만 원대로 |
| 5 | `dpick-shop-20261220-08-vitaminc` | 381 | 리뷰 8.7만·40% 할인 — 비타민C 1000mg 600정(20개월분)이 27,000원 |
| 6 | `dpick-shop-20261220-12-seoneulhan-dialogue` | 381 | 예스24 베스트 1위 『서늘한 대화』 — 정재승의 신간, 19,800원(10% 할인) |
| 7 | `dpick-shop-20261220-04-gmarket-spam` | 386 | G마켓 베스트 1위 스팸 라이트 10개, 50% 할인 14,900원 — 개당 1,490원꼴 |
| 8 | `dpick-shop-20261220-10-airpods5` | 394 | 에어팟 5세대 노이즈캔슬링, 하이마트 최대혜택가 217,550원 — 오늘 의외로 괜찮은 가격 |
| 9 | `dpick-shop-20261220-03-emart-tangerine` | 395 | 이마트몰 베스트 1위 감귤 3kg, 43% 할인 8,980원 — 겨울 간식·주스까지 한 박스로 |
| 10 | `dpick-shop-20261220-11-iherb-goldc` | 417 | 아이허브 Gold C 비타민C 1,000mg 240정, 17,920원 — 리뷰 39만여 개·1정당 75원꼴 |
| 11 | `dpick-shop-20261220-01-happyhwan` | 419 | 상쾌환 숙취해소제 30g 52% 할인 (11,900원) — 정가 24,900원·리뷰 18,389개 |
| 12 | `dpick-shop-20261220-02-zenu-coffee` | 434 | 설탕 대신 스테비아·단백질로 채운 커피믹스 100개입, 51% 할인 (33,830원) |

#### (b) 유팀 보강 대기 4편 / 모팀 1차 스테이징 5편 (보강안은 있으나 라이브 미반영)

| 그룹 | id | 현재 글자 | 상태 |
|---|---|---|---|
| 유팀 #122 | `dpick-issue-20261221-09` | 544 | 스테이징 완료 · 라이브 미반영 |
| 유팀 #122 | `dpick-issue-20261221-08` | 572 | 스테이징 완료 · 라이브 미반영 |
| 유팀 #122 | `dpick-issue-20261230-trend-02` | 589 | 스테이징 완료 · 라이브 미반영 |
| 유팀 #122 | `dpick-issue-20261221-06` | 599 | 스테이징 완료 · 라이브 미반영 |
| 모팀 1차 | `dpick-issue-20261230-trend-05` | 633 | 스테이징 완료 · 라이브 미반영 |
| 모팀 1차 | `dpick-issue-20261230-trend-03` | 637 | 스테이징 완료 · 라이브 미반영 |
| 모팀 1차 | `dpick-issue-20261230-trend-04` | 650 | 스테이징 완료 · 라이브 미반영 |
| 모팀 1차 | `dpick-issue-20261230-trend-01` | 659 | 스테이징 완료 · 라이브 미반영 |
| 모팀 1차 | `dpick-issue-20261230-trend-09` | 692 | 스테이징 완료 · 라이브 미반영 |

#### (c) 12-20 레거시 19편 (보강 필요)

| # | id | kind | 글자 | 출처 |
|---|---|---|---|---|
| 26 | `dpick-ali-20261220-05-timemore-basic3-coffee-scale` | shop | 682 | X |
| 29 | `dpick-ali-20261220-04-doco-high-speed-hairdryer` | shop | 696 | X |
| 31 | `dpick-ali-20261220-03-baseus-bowie-mc2-air` | shop | 739 | X |
| 34 | `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator` | shop | 774 | X |
| 35 | `dpick-original-20261220-morning-brief` | briefing | 807 | X |
| 39 | `dpick-issue-20261220-01` | issue | 864 | X |
| 42 | `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy` | shop | 892 | X |
| 44 | `dpick-travel-20261220-05-singapore-uss-night-safari` | travel | 903 | X |
| 46 | `dpick-ali-20261220-01-baseus-45w-powerbank` | shop | 907 | X |
| 48 | `dpick-coupang-20261220-05-bullsone-coolant-3l` | shop | 925 | X |
| 49 | `dpick-travel-20261220-04-taipei-101-maokong` | travel | 927 | X |
| 51 | `dpick-coupang-20261220-04-morui-tl30t-powerbank` | shop | 930 | X |
| 52 | `dpick-travel-20261220-03-bangkok-chaophraya-cruise` | travel | 931 | X |
| 53 | `dpick-coupang-20261220-02-homeplanet-humidifier-4l` | shop | 936 | X |
| 56 | `dpick-travel-20261220-01-tokyo-disney-winter` | travel | 941 | X |
| 58 | `dpick-coupang-20261220-06-philips-na220-airfryer` | shop | 943 | X |
| 60 | `dpick-original-20261220-year-end-checklist` | tip | 953 | X |
| 61 | `dpick-issue-20261220-07` | issue | 966 | X |
| 64 | `dpick-travel-20261220-02-osaka-amazing-pass` | travel | 978 | X |

#### (d) 그 외 레거시 28편 (보강 필요)

| # | id | kind | 글자 | 출처 | 제목 |
|---|---|---|---|---|---|
| 17 | `dpick-issue-20261221-07` | issue | 624 | X | 코딩 없이 AI로 내 기기 광고 지우고 개조한다…'AI 역설계(디컴파일링)' 열풍 |
| 22 | `dpick-issue-20261230-trend-08` | original | 663 | O | "1.2L 책상 위에서 2,000억 파라미터 AI"…에이서 베리톤 RA110 국내 출시 |
| 23 | `dpick-issue-20261221-02` | issue | 664 | X | "이 적 어떻게 잡아?"…게임 화면 보고 공략법 알려주는 AI 모니터·TV의 시대 |
| 24 | `dpick-issue-20261221-03` | issue | 675 | X | 1,000원대 PB 우유·마감 세일 vs 백화점 2만 원대 디저트…한국 식탁의 'K자형 |
| 25 | `dpick-issue-20261221-01` | issue | 679 | X | 대화형 AI 검색·유튜브 바로 결제·개인형 AI 비서 춘추전국…2026 연말 플랫폼 지 |
| 27 | `dpick-issue-20261221-05` | issue | 689 | X | "12월 말 들고 있으면 배당?"…상장사 68%가 바꾼 배당기준일·분리과세 체크포인트 |
| 30 | `dpick-issue-20261230-trend-06` | original | 727 | O | "예금 최고금리 역전"…SC제일은행 4.25%, 저축은행 최고 4.22% 제쳤다 |
| 32 | `dpick-issue-20261221-04` | issue | 745 | X | 12월 30일 폐장·31일 마감! 연말정산 최대 148만 5,000원 챙기는 ISA·연 |
| 33 | `dpick-issue-20261230-trend-07` | original | 757 | O | 삼성전기 3분기 영업이익 6,910억 '역대 최대'…엔비디아 루빈 기판·AI MLCC가 |
| 36 | `dpick-issue-20261222-01` | issue | 823 | X | 갤럭시폰서 "헤이 챗GPT" 부른다…삼성 기본 앱 5종 연동으로 넓어지는 모바일 AI  |
| 37 | `dpick-issue-20261222-03` | issue | 849 | X | 세탁소 갈 일 줄이는 '홈 웨트 클리닝'부터 휴머노이드 '클로이드'까지…CES 2027 |
| 38 | `dpick-issue-20261222-05` | issue | 862 | X | 12월 31일 지나면 놓친다! 초2 예체능 학원비·고향사랑 44%·주말부부 월세까지 2 |
| 40 | `dpick-issue-20261222-02` | issue | 873 | X | "AI 최전선은 주머니 속"…무료 AI 비서 푼 구글 vs 온디바이스·보안 키우는 애플 |
| 41 | `dpick-issue-20261222-09` | issue | 882 | X | 12m 트리에 회전목마까지…모레 개막 '한강 크리스마스 마켓'과 체험형 연말 문화 |
| 43 | `dpick-issue-20261228-fun3-03` | original | 895 | O | '기록의 여왕' 황연주, 31일 수원서 마지막 인사…22시즌 마침표 |
| 45 | `dpick-issue-20261226-07` | original | 906 | O | "내년 대학 등록금 최대 2.84% 인상"…5년 만에 3% 아래로 |
| 47 | `dpick-issue-20261222-04` | issue | 908 | X | 오픈AI·조니 아이브의 첫 AI 기기, 내년으로 연기…중국 공급망 자회사 설립 뒷이야기 |
| 50 | `dpick-issue-20261224-10` | original | 928 | O | 일본·동남아 근거리 81% 몰렸지만 경비는 상승…연말 연차 여행 지형도 |
| 54 | `dpick-issue-20261226-02` | original | 939 | O | "세관신고 웹도 AI 해킹 뚫렸다"…86만 명 성명·생년월일·여권번호 앞 3자리 유출  |
| 55 | `dpick-issue-20261222-08` | issue | 939 | X | "12월인데 아이스 아메리카노·빙수가 불티"…포근한 겨울 엘니뇨가 바꾼 유통가·장바구니 |
| 57 | `dpick-issue-20261229-04` | original | 942 | O | "가전·HVAC·IoT 한 판에서"…LG전자 '씽큐 프로' 북미 2,500가구 돌파,  |
| 59 | `dpick-issue-20261222-06` | issue | 951 | X | "대중교통 40% 공제 올해가 마지막"…내년 세제개편 전 연내 결제 체크리스트 |
| 62 | `dpick-issue-20261229-02` | original | 977 | O | "동파 위험, 스마트싱스로 먼저 알린다"…삼성 '비스포크 AI' 의류케어 가전 |
| 63 | `dpick-issue-20261222-10` | issue | 977 | X | '어른용'부터 '40주년'까지 골라 보는 호두까기인형…연말 제야음악회·송년 무대 매진  |
| 65 | `dpick-issue-20261228-08` | original | 981 | O | 이번 주(28~31일) 경제 달력…30일 산업활동동향·31일 연간 물가와 '2027년  |
| 66 | `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama` | shop | 982 | X | 보일러 켜기 전 몸을 데우는 잠옷 — 어나더디 피치기모 커플 잠옷 세트, 1만 5천 원 |
| 67 | `dpick-recipe-20261230-16-yeongeunjorim` | recipe | 997 | O | 연근조림 황금레시피 — 연근 300g·간장 2.5T·물엿 1.5T로 20분, 아삭하고  |
| 68 | `dpick-issue-20261223-01` | issue | 997 | X | "AI 코딩도구 도입했더니 신입 개발자 채용 40% 줄었다"…MIT·MS 연구가 드러낸 |

> 미보강 47편 = (c) 19 + (d) 28. 68편 중 12편(쇼핑 특가)은 noindex로 격리, 9편은 스테이징 완료, 47편은 원고·보강 대기.

### 1-4. 중복·유사 title / metaDescription

- title 완전 중복 **0** · 유사도 ≥0.80 **0** (정규화 문자열 기준). 최고 유사 쌍 0.676: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket` ↔ `dpick-gov-20261221-01-kosaf-2027-1st` (내용 다른 별개 기사)
- metaDescription(없으면 summary) 완전 중복 **0** · 유사도 ≥0.80 **0**; summary 완전 중복 0
- `metaDescription` 필드를 가진 기사 79편, 나머지는 `summary`를 메타 설명으로 사용
- title 길이: 60자 초과 169편(38%) · 70자 초과 64편 · 최대 107자 / description 160자 초과 30편 · 70자 미만 14편 · 최대 178자 (P1)

### 1-5. 금지·위험 키워드 잔존 스캔 (전 필드)

| 항목 | 결과 | 비고 |
|---|---|---|
| `연예` | **0건** | — |
| `타임머신` / `타임캡슐` | **0건 / 0건** | 기사 본문·메타 0 (단, `/playground` 메타 설명·FAQ 스키마에는 잔존 — P1) |
| `최저가` / `역대 최저` / `완판 임박` | **0건** | `최저` 239건은 전부 `최저기온`·`최저임금` 등 정상 용어 |
| 금지 언론사명 | **0건** (기계 매칭 18건은 전부 오탐) | KBS교향악단(공식 오케스트라) · SBS스포츠 해설위원(직함) · 인벤트파트너스 · SbS 패키징 · kbstar URL. 금지 도메인 출처 **0** |
| 거주지역명 `해남` | 6건 — **전부 공공 정보** | 식약처 회수 공고(다미식품·해남군) 4건, 일출 명소(해남 땅끝마을) 2건. 개인 거주지 노출 0 |
| 실명·전화번호·주민번호·개인 Gmail | **0건** | 정규식 매칭은 law.go.kr/kca.go.kr 문서번호·국세청 예시번호(010-000-1234)·`40lux@0.6m`(조도) 뿐 |
| 내부 경로(`tmpwork`, `handoffs`, `downloads/`) | **0건** | — |

### 1-6. `checkedAtKst` 누락·서식

| 구분 | 편수 |
|---|---|
| 표준 서식 `YYYY-MM-DD HH:MM KST` | 240 |
| 범위 서식 `YYYY-MM-DD HH:MM~HH:MM KST` (비표준) | 56 |
| **누락** | **148** — shop 49 · issue 35 · travel 29 · tip 26 · original 5 · briefing 3 · pick 1 |

- 누락 148편 전부 2026-12 발행분(레거시 위주). `checkedAt` 필드(날짜만)를 가진 것은 6편.
- 누락 original 5편: `dpick-original-20261227-winter-electricity-bill-calculator` · `dpick-original-20261227-2027-holidays-annual-leave` · `dpick-original-20261225-pickle-assistant-usage-guide` · `dpick-original-20261225-pickle-agent-invite-guide` · `dpick-original-20261221-lunch-tip`
- 전체 ID 목록은 JSON `articles.checkedAtKst.missingIds` / `rangeFormatIds` 참조

### 1-7. 출처(sources)와 링크 점검

- 출처 보유 308편 / **출처 없음 136편** (shop 49 · issue 35 · travel 29 · tip 20 · briefing 2 · original 1[`dpick-original-20261221-lunch-tip`])
- 출처 엔트리 2,874개 · 고유 URL **2,482개**(539개 도메인). 상위: korea.kr 364 · law.go.kr 340 · consumer.go.kr 71 · nts.go.kr 56 · kca.go.kr 51 · eiec.kdi.re.kr 46 · gov.kr 45 · fsc.go.kr 39 · mohw.go.kr 39 · nhis.or.kr 38 · nongsaro.go.kr 34
- **링크 응답**: HTTP 200 **2,310** · 3xx 8(정상 리다이렉트) · 연결거부/타임아웃 **151**(6.1%, 정부 사이트 WAF·봇 차단 추정 — kca.go.kr 48 · narafestival.com 22 · mois.go.kr 25 · e-gen 7 등; 동일 주소 curl 재시도 시 200 다수) · 403×3(mybusan 2·coupang 1 봇 차단) · 400×5(foodvoucher.go.kr) · 416×1 · **404 표시 4건은 curl 2회 재검증 모두 200**
- **확인된 깨진 링크 0건**. 금지 언론사 도메인 출처 0건.

### 1-8. 메타데이터 커버리지

| kind | 편수 | sources | checkedAtKst | author | imageNotice |
|---|---|---|---|---|---|
| `original` | 245 | 244 | 240 | 244 | 245 |
| `shop` | 50 | 1 | 1 | 1 | 1 |
| `issue` | 35 | 0 | 0 | 0 | 0 |
| `travel` | 29 | 0 | 0 | 7 | 6 |
| `tip` | 26 | 6 | 0 | 11 | 6 |
| `festival` | 19 | 19 | 19 | 19 | 19 |
| `recipe` | 16 | 16 | 16 | 16 | 16 |
| `hobby` | 12 | 12 | 12 | 12 | 12 |
| `gov` | 6 | 6 | 6 | 0 | 6 |
| `briefing` | 3 | 1 | 0 | 0 | 0 |
| `pick` | 3 | 3 | 2 | 3 | 3 |

- 전체: author 313/444 · imageNotice 314/444 · disclosure 302/444 · cautions 160 · faq 78
- 쇼핑 50편: 제휴 고지(`disclosure`) 50/50 · `priceNotice` 39 · 제목·본문 "최저가" 0건

## 2. 필수 AdSense 신뢰·정책 페이지 (curl 실측, 2026-12-31 04:38 KST)

| 경로 | HTTP | 크기 | 본문(공백 포함 가시 글자) | 확인 내용 |
|---|---|---|---|---|
| `/about` | 200 | 58,511 | 7,306자 | 서비스 소개·수집 출처(#sources)·저작권(#copyright)·AI 고지. 최종 업데이트 2026-12-27 |
| `/privacy` | 200 | 45,199 | 4,619자 | 시행 2026-12-22 · 최종 업데이트 2026-12-27. **Google AdSense 제3자 쿠키·맞춤형 광고·Google 광고 설정 거부·GA4/Cloudflare** 안내 포함. 보호책임자: 디픽넷 운영책임자(대표) |
| `/terms` | 200 | 42,134 | 3,349자 | 시행 2026-12-01 · 최종 업데이트 2026-12-27. 제5조 오리지널 콘텐츠·이미지 5원칙 |
| `/contact` | 200 | 36,485 | 1,204자 | **이메일 보기 (보안문자 확인)** — canvas 캡차(`/assets/js/email-guard.js` 200, 16,951 bytes). 이메일은 `config.js`의 `contactEmailObf`(XOR+base64), 도메인 **dpick.net** |
| `/robots.txt` | 200 | 1,321 | — | `Allow: /` · `Disallow: /dpickuna` · AI 크롤러 허용 · Sitemap 3개(`sitemap.xml`, `sitemap-index.xml`, `sitemap-timecapsule-intl.xml`) |
| `/ads.txt` | 200 | 139 | — | `google.com, pub-5722243248301893, DIRECT, f08c47fec0942fa0` — 페이지 `ca-pub-5722243248301893`·AdSense 스크립트와 **일치** |
| `/sitemap.xml` | 200 | 286,717 | — | 840 URL · 중복 0 · 전부 200 |
| `/copyright` | 200 | 5,553자 | — | 푸터 링크 · 저작권·게시 중단 안내 |
| `/sitemap-index.xml` | 200 | 840 | — | `sitemap.xml` + 상세 4종. 해외 타임캡슐 지도는 주석 처리(a175) |
| `/sitemap-timecapsule-intl.xml` | 200 | 223 | — | **빈 urlset(URL 0)** 인데 robots.txt 가 참조 |

### 푸터 링크 전수

- 홈 푸터 링크 **61개**(고유 55) — 내부 링크 전부 HTTP 200, 외부 공식 채널 4곳(Instagram·Threads·Facebook·Naver Blog) 전부 200
- 홈·정책 4페이지·`/playground` 에서 추출한 내부 링크 고유 **95개** 전부 HTTP 200
- **개인정보 노출 0건**: 실명 0 · 전화번호 0 · 개인 Gmail 0 (연락 이메일은 캡차 뒤 은닉된 dpick.net 도메인 주소)
- **보안문자 유지 확인** (`/contact`, `/privacy`, `/terms` — "이메일 보기 (보안문자 확인)")
- 참고(문구 정합성, P1): 푸터는 "공개 피드에서 제목·출처·원문 링크만 표시하며 본문·이미지를 복제하지 않습니다"만 적고 오리지널 디픽매거진·AI 연출 이미지 문구가 없음(약관 제5조에는 있음)

## 3. 기술·크롤링 점검

### 3-1. sitemap.xml — 840 URL 전수 HTTP 200 (중복 0)

| 구분 | URL 수 |
|---|---|
| `articles(ko)` | 418 |
| `playground/timecapsule` | 192 |
| `en/*` | 54 |
| `playground-other` | 29 |
| `root-page` | 27 |
| `calc` | 27 |
| `flowers` | 21 |
| `th/*` | 13 |
| `arcade` | 8 |
| `articles/th` | 7 |
| `articles/en` | 7 |
| `pickle` | 4 |
| `ja/*` | 4 |
| `zh/*` | 4 |
| `vi/*` | 4 |
| `lo/*` | 4 |
| `fr/*` | 4 |
| `ru/*` | 4 |
| `km/*` | 4 |
| `mn/*` | 4 |
| `(home)` | 1 |
| **합계** | **840** |

- 상세 사이트맵 4종(groceries 73 · scholarship 22 · realestate 57 · culture 71 = **223 URL**) 전부 HTTP 200
- 기사 URL: ko 418(색인 가능 기사 418과 일치) + en 7 + th 7 = 432. 사이트맵 제외: 12-20 쇼핑 특가 12편(noindex) + en/th 언어판 14편(로컬 경로로 등재)
- `lastmod` 분포: 2026-12-27 224 · 2026-12-30 148 · 2026-12-26 115 …

### 3-2. ⚠ 타임캡슐 — P0 발견

- `sitemap.xml` 에 **한국어 타임캡슐 192 URL**(`/playground/timecapsule/12-22`~`01-07` 17개 + `2016-01-07`~`2025-12-22` 등 연도별 175개)이 **그대로 남아 있고 전부 HTTP 200 · `index, follow` · self-canonical** 이다.
- 허브 `/playground/timecapsule` 은 **404**. 즉 "허브는 사라졌는데 192개 잎 페이지가 사이트맵으로 색인 유도"되는 모순 상태.
- 국제 타임캡슐(`/en|/th|/ja/playground/timecapsule/12-22`)은 `noindex, follow` 확인 — 격리 적용됨. 한국어 192개만 미적용.
- `sitemap-timecapsule-intl.xml` 은 빈 urlset(0 URL)인데 robots.txt 가 참조.
- 이는 12-30 "타임캡슐 0% 완전 중단·격리" 및 a183 "한국어 사이트맵 192 URL 제거" 기록과 **라이브 상태가 불일치**(fetch 2026-12-31 04:38 KST, cache-busting 동일 결과).

### 3-3. noindex · canonical · 페이지 상태

- 기사 페이지 430개 200 중 **index,follow 418** · **noindex,follow 12** = 12-20 쇼핑 특가 12편(`dpick-shop-20261220-01~12`)만 noindex (사이트맵 제외와 일치). 의도치 않은 noindex 0.
- canonical: 430개 기사 전부 self-canonical 일치. 허브·홈·정책·다국어 홈 canonical 정상, 다국어 홈 hreflang 12개(ko/en/ja/zh/th/lo/km/fr/ru/vi/mn + x-default) 정상.
- 404 페이지: HTTP 404 + `noindex, follow`. 존재하지 않는 기사 `/articles/nonexistent-article-xyz`, 경로 `/this-page-does-not-exist-xyz`, `/articles`, `/playground/timecapsule` 모두 진짜 404 — **soft-404 없음**.
- 444 레코드 중 14건(en/th 언어판)은 `/articles/<id>` 로는 404지만 `/en/articles/<slug>`·`/th/articles/<slug>` 로 200 서빙(정상).
- 다국어 홈 10개 언어(en·ja·zh·th·vi·lo·fr·ru·km·mn) 한국어 잔존 글자 **0** (a183 지적 해소 확인).
- `dpick.pages.dev`: `/` 및 모든 페이지 **301 → https://dpick.net/…** (중복 호스트 색인 없음). 단 `/sitemap.xml`·`/robots.txt` 만 200 (P1).
- AdSense 스크립트: 모든 기사 페이지에 `pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5722243248301893` 존재, ads.txt 일치.
- 이미지: 고유 881 경로 전부 HTTP 200.
- 허브 페이지 가시 글자(최소): /contact 1,204 · /camping 2,223 · /news 2,117 · /tour 2,925 — 빈 껍데기 허브 없음.

## 4. 우선순위 개선 액션 플랜

### P0 — 승인 심사 리스크 직결 (승인 전 반영 권장)

| ID | 항목 | 내용·근거 | 담당 |
|---|---|---|---|
| P0-1 | **한국어 타임캡슐 192 URL 완전 격리** | sitemap.xml 에서 192 URL 제거 + 해당 192 페이지 noindex(또는 410). 현재 200·index,follow·sitemap 등재, 허브 404. sitemap의 22.9% | 지니(배포) |
| P0-2 | **얇은 기사 47편 보강** | 68편 중 9편(유팀 4·모팀 1차 5)은 스테이징 완료(반영 대기), 12편은 noindex 격리. 남은 **47편**: issue 18 · shop 11 · original 10 · travel 5 · recipe 1 · tip 1 · briefing 1. 우선 issue(출처·작성자·checkedAtKst 전부 0) → travel → 나머지 | 모팀/유팀 원고 → 지니 배포 |
| P0-3 | **`checkedAtKst` 누락 148편 보정** | shop 49 · issue 35 · travel 29 · tip 26 · original 5 · briefing 3 · pick 1. 범위 서식 56편도 표준 서식 통일 | 지니(일괄 보정) |
| P0-4 | **robots.txt 빈 사이트맵 참조 제거** | `sitemap-timecapsule-intl.xml`(0 URL) 참조 삭제 또는 파일 정리 | 지니 |

### P1 — 승인 후 반영 / 병행 (품질·신뢰)

| ID | 항목 | 내용 |
|---|---|---|
| P1-1 | 출처·메타 공백 레거시 보강 | sources 없음 136편(shop 49·issue 35·travel 29·tip 20·briefing 2·original 1). author 313/444 · imageNotice 314/444 |
| P1-2 | title/description 길이 정리 | title 60자 초과 169편(70자 초과 64, 최대 107자) · description 160자 초과 30 · 70자 미만 14 |
| P1-3 | 푸터·약관 문구 정합성 | 푸터에 오리지널 디픽매거진·AI 연출 이미지 고지 문구 보강(약관 제5조에는 있음) |
| P1-4 | `/playground` 메타·FAQ 스키마의 "타임캡슐" 잔존 문구 정리 | 허브 404 인데 메타 설명·FAQ JSON-LD 에 타임캡슐 언급 |
| P1-5 | dpick.pages.dev 중복 호스트 정리 | `/sitemap.xml`·`/robots.txt` 만 200 → 301 리다이렉트 또는 `X-Robots-Tag: noindex` |
| P1-6 | 12-20 쇼핑 특가 12편 정책 확정 | 현재 noindex·사이트맵 제외 — 승인 후 삭제/갱신 여부 결정 |

### P2 — 장기

| ID | 항목 | 내용 |
|---|---|---|
| P2-1 | 메타데이터 커버리지 | author 313/444 · imageNotice 314/444 · disclosure 302/444 · cautions 160 · faq 78 |
| P2-2 | 쇼핑 50편 가격 표현 점검 | priceNotice·제휴 고지 50/50, "최저가" 0. 제목 "최대혜택가" 등은 판매처 확인 문구와 유지 |
| P2-3 | 레거시 issue 35·travel 29 현행화 | 12-20~22 작성분의 연도·수치 낡은 기사 갱신 또는 정리 |
| P2-4 | 제휴 링크 도메인 정기 점검 | link.coupang.com 70 · agoda 47 · tp.media 27 · click.linkprice.com 26 · affiliate.klook.com 15 · s.click.aliexpress.com 10 · bitl.bz 9 |

### 라이브 승인 심사 중 "건드리지 않고 바로 처리 가능한 것" vs "승인 후 반영" 구분

| 구분 | 항목 |
|---|---|
| **라이브 무변경으로 지금 바로 (스테이징만)** | ① 스테이징된 9편(유팀 4 + 모팀 1차 5)의 라이브 반영본 점검 ② 남은 얇은 기사 47편 원고 보강안 작성·출처 검증(스테이징 JSON) ③ checkedAtKst 148편 보정안·56편 서식 통일안 스테이징 ④ P1 문구 수정안(푸터·/playground 메타) 초안 ⑤ sitemap 타임캡슐 제거안·robots.txt 수정안 diff 준비 |
| **지니가 승인 심사 중 바로 반영 가능(위험 낮은 순)** | ① robots.txt 빈 sitemap 참조 제거 ② sitemap.xml 타임캡슐 192 제거 + 192 페이지 noindex/410 ③ 스테이징 9편 반영(1·2차 보강안 id 대조) ④ checkedAtKst 일괄 보정 ⑤ 47편 보강분 순차 반영 |
| **승인 후 반영** | ① 레거시 issue·travel 세트 현행화·출처 소급 보강 ② title/description 길이 전면 정리 ③ 푸터·약관·/playground 문구 수정 ④ pages.dev 헤더 정리 ⑤ 12-20 쇼핑 특가 12편 삭제/갱신 결정 |

## 5. 이미 진행·완료된 건 (중복 방지를 위해 구분)

- **유나 팀 선보강 4편(#122)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06/08/09` — 보강안 완료(스테이징, 라이브는 아직 544~599자)
- **모팀 thin-expand 1차 5편**: `trend-01/03/04/05/09` — `data/dpick-adsense-thin-expand-20261231.json` (커밋 `63f72b67` / `cfc22724`)
- **모팀 thin-expand 2차 5편**: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket` 외 4편 — `data/dpick-adsense-thin-expand-batch2-20261231.json` (커밋 `4880ae38` / `b7709eef`). ※ h+p 기준 424~452자로 뽑혔으나 `list` 포함 1,077~1,428자 — 68편 목록에는 해당 없음
- **`8ca26b1e` 감사 패치**: 라이브에서 `최저가` 0건 · 금지 언론사 출처 0건 확인
- **a183·a193**: 다국어 홈 한국어 잔존 0 · 국제 타임캡슐 noindex · 타임캡슐 허브 404 확인 (단 한국어 TC 192 URL 은 sitemap·indexable 잔존 = P0-1)

## 6. 검증·한계

- 모든 수치는 2026-12-31 04:38~05:05 KST 라이브 실측. 라이브·`manifest.json` 무변경(푸시 후 `data/manifest.json` SHA-256 전후 동일 확인).
- 출처 URL 151건은 연결 거부·타임아웃(정부 사이트 WAF/봇 차단 추정)으로 최종 응답을 확정하지 못했다. 404 로 표시된 4건은 curl 재검증 결과 200.
- 글자 수는 메타·표(compareTable·benefitTable) 제외, 본문 가시 텍스트(h/heading·p·list) 기준.

