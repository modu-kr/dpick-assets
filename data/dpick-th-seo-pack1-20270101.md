# 🇹🇭 태국어(/th/) SEO 정비·확장 1차 팩 — 스테이징 (2027-01-01)

- **팩 ID**: `dpick-th-seo-pack1-20270101` · schema `dpick-pack/th-seo-pack1-v1` · v1.0.0 · staging-only
- **성격**: 라이브 실측(읽기 전용 GET) + 바로 복붙 가능한 패치 스니펫. 라이브 사이트(dpick.net)와 data/manifest.json은 무변경. 이 팩은 modu-kr/dpick-assets main에 data/ 두 파일만 추가하는 커밋으로 올라간다. 읽기 전용 GET과 스테이징 편집만 했다.
- **감사 근거**: `tmpwork/dpick-i18n-seo-audit-20261231.md` — P0-2 (로컬라이즈 홈 내부링크 0 + footer 한국어 URL), P1-1 (가이드·계산기·아티클 footer·breadcrumb 한국어 잔존), P1-4 (비한국어 title>60·desc>160·… 말줄임), P2-1 (브랜드 접미 혼재), P2-3 (홈 언어 전환 UI 없음), P2-9 (inLanguage 혼재)
- **실측 스냅샷**: 2027-01-01 04:34~04:44 KST · 라이브 빌드 마커 `a193 (/th/ HTML 내 12회 확인)` · `/th/` 20 URL 전부 HTTP 200
- **증거**: `tmpwork/th-seo-pack1-20270101/pages/` (HTML 20개 원문 캐시) · `parsed.json` · `build_pack.py`

## 1. 한눈에 보기

| 항목 | 실측 전 | 이 팩 적용 후(시뮬레이션) |
|---|---:|---:|
| 감사한 /th/ URL | 20 (색인 17 + 피클 초대 3) | — |
| title>60자 | 17 | **0** |
| description>160자 | 9 | **0** |
| `…`로 잘린 description | 5 | **0** |
| 브랜드 접미 `\| 디픽넷`(한국어) | 16 (홈 제외) | 0 (`\| DPick.net`) |
| footer 한국어 토큰 남은 페이지 | 16 | **0** |
| Article JSON-LD image 404 URL | 10 (5페이지×2) | **0** (10/10 재확인 200) |
| /th/ 홈 내부 `/th/` 링크 | 0 | **19** (footer 9 + langbar 1 + 허브 9) |
| mp-langbar 없는 페이지 | 홈1 + 아티클7 (그랜드세일은 별도 lang-tabs) | 홈·아티클 7 모두 추가 |

## 2. 실측 인벤토리 (2027-01-01 04:34~04:44 KST, GET 20/20 = 200)

| URL | 역할 | title 전→후(자) | desc 전→후(자) | footer 한국어 | main 한국어 전→후 | `/th/` 링크 전→후 |
|---|---|---|---:|---:|---:|---:|
| `/th/` | home | 106→**52** | 373→**119** | 0→0 | 0→1 | 0→19 |
| `/th/esim-korea` | guide | 62→**53** | 173→**147** | 40→0 | 1→1 | 8→17 |
| `/th/korea-transport` | guide | 62→**56** | 199→**153** | 40→0 | 1→1 | 8→17 |
| `/th/korea-travel-insurance` | guide | 70→**60** | 153→**153** | 40→0 | 1→1 | 8→17 |
| `/th/start-korea` | guide | 66→**60** | 197→**138** | 40→0 | 1→1 | 10→19 |
| `/th/incheon-airport-to-seoul` | guide | 90→**53** | 267→**153** | 40→0 | 1→1 | 12→21 |
| `/th/korea-convenience-store-guide` | guide | 80→**53** | 277→**155** | 40→0 | 1→1 | 12→21 |
| `/th/korea-shopping-tax-refund` | guide | 88→**58** | 341→**154** | 40→0 | 1→1 | 12→21 |
| `/th/korea-grand-sale-2027` | guide-standalone | 107→**56** | 237→**143** | 8→0 | 8→0 | 8→8 |
| `/th/calc/living-cost` | calculator-guide | 70→**57** | 185→**154** | 40→0 | 1→1 | 10→19 |
| `/th/articles/korea-housing-acquisition-tax-calculator` | article | 78→**49** | 155→**154** | 67→0 | 82→17 | 2→15 |
| `/th/articles/korea-severance-pay-minimum-wage-calculator` | article | 83→**49** | 155→**155** | 67→0 | 119→54 | 2→15 |
| `/th/articles/osaka-amazing-pass-guide` | article | 63→**55** | 145→**145** | 67→0 | 86→22 | 2→15 |
| `/th/articles/bangkok-hotel-chaophraya-dinner-cruise` | article | 79→**59** | 149→**149** | 67→0 | 92→28 | 2→15 |
| `/th/articles/korea-online-shopping-foreigner-checklist` | article | 104→**51** | 155→**140** | 67→0 | 130→66 | 2→15 |
| `/th/articles/bangkok-trip-checklist-hotel-cruise-esim` | article | 93→**54** | 155→**152** | 67→0 | 148→84 | 1→14 |
| `/th/articles/korea-net-salary-severance-calculator-2026` | article | 90→**58** | 155→**151** | 67→0 | 258→194 | 0→13 |
| `/th/pickle/fcn9p2ht3qdn` | pickle-invite | 56 (유지) | 150 (유지) | 0→0 | 1→1 | 0→0 |
| `/th/pickle/wnf8f434xm4n` | pickle-invite | 51 (유지) | 142 (유지) | 0→0 | 1→1 | 0→0 |
| `/th/pickle/fztwtr6bv69n` | pickle-invite | 59 (유지) | 149 (유지) | 0→0 | 1→1 | 0→0 |

- 모든 페이지 `<html lang="th">` · robots `index, follow` · canonical self · hreflang `"th"` 자기참조 20/20 · x-default 20/20 (`patches.hreflangTh`).
- 피클 초대 3편은 title 51~59자 · desc 142~150자로 이미 기준 이내 — **변경 없음**.

## 3. 발견 (findings)

### TH-F01 · P0 · /th/ 홈 /th/ 로컬라이즈 내부링크 0개 + footer-guides href 9개가 한국어 URL
- 감사 항목: P0-2
- 근거: GET /th/ 2027-01-01: 전체 href 294개 중 /th/ 링크 0개(감사와 동일). footer-guides 2묶음(내용 6 + 가이드 8) 링크 중 9개가 /calc/living-cost, /esim-korea, /korea-transport, /korea-travel-insurance, /start-korea, /incheon-airport-to-seoul, /korea-shopping-tax-refund, /korea-convenience-store-guide, /korea-grand-sale-2027 — 대응 /th/ 페이지 9개 모두 200. 나머지 5개(/playground /recipe /hobby /festival /pickle)는 /th/ 페이지 없음(/th/recipe 404 등). <main> 안에 가이드 섹션 없음. mp-langbar 없음.
- 수정: patches.footerGuides.homeFooterGuides (9 href 치환표) + patches.homeHubSection (카드 9) + patches.mpLangbar.home

### TH-F02 · P1 · 가이드 9개 footer-guides 한국어 파셜 + 아티클 7편 footer·breadcrumb 한국어
- 감사 항목: P1-1
- 근거: 가이드 8 + /th/calc/living-cost 9개: footer가 동일 1,461 B 파셜, footer-guides 2묶음이 한국어(디픽넷 콘텐츠/해외·한국생활 가이드)로 페이지당 한국어 토큰 40개. 아티클 7편: footer 1,367 B(한국어 67토큰) + main 한국어 82~258토큰(브레드크럼·kicker·byline·날짜 "2026년 12월 21일"·"6분 읽기"·공유 라벨·AI 캡션·핵심 요약 + articles.json ko 데이터 필드). 가이드·living-cost의 main 한국어는 langbar "한국어" 1개뿐(PASS).
- 수정: patches.footerGuides.guideCalcFooterGuides · articleFooter + patches.articleTemplateLocalization

### TH-F03 · P1 · th 색인 17 URL 전부 title>60자(62~107), 9개 desc>160자(최대 373), 말줄임(…) desc 5건, 브랜드 접미 "| 디픽넷" 16건(홈 제외)
- 감사 항목: P1-4·P2-1
- 근거: 실측: title>60 17/17(최소 62 /esim-korea·korea-transport, 최대 107 korea-grand-sale-2027, 홈 106). desc>160 9/17(홈 373, tax-refund 341, convenience 277, incheon 267, grandsale 237, transport 199, start-korea 197, living-cost 185, esim 173). …로 끝나는 desc 5건(bangkok-trip-checklist 155, korea-housing-acquisition-tax 155, korea-net-salary-severance 155, korea-online-shopping-foreigner 155, korea-severance-pay-minimum-wage 155 — 모두 155자에서 잘려 있음). 피클 초대 3편은 51~59자·142~150자로 PASS(접미 없음).
- 수정: patches.metaPatches — 17개 전부 title≤60(접미 " | DPick.net" 포함)·desc≤155 완결 문장으로 재작성, … 제거

### TH-F04 · P1 · Article JSON-LD image 이중 경로 404 — /th/ 5개 페이지 × 2 = 10 URL
- 감사 항목: 신규(브리프 1)
- 근거: GET 2027-01-01: /th/calc/living-cost, /th/incheon-airport-to-seoul, /th/korea-convenience-store-guide, /th/korea-shopping-tax-refund, /th/start-korea의 Article.image가 https://dpick.net/assets/img/articles/assets/img/… 로 404(10/10). 같은 파일명의 단일 경로 /assets/img/articles/… 는 10/10 200, og:image도 이미 단일 경로. 같은 슬러그 ko·en 10개 페이지에도 같은 이중 경로(각 2개) 확인.
- 수정: patches.jsonLdImageFix — find→replace 1회로 2 URL 동시 수정

### TH-F05 · P2 · 홈·아티클 7편에 mp-langbar 없음 (가이드 9개·피클 3개에는 있음, 그랜드세일은 header.lang-tabs)
- 감사 항목: P2-3
- 근거: 실측: mp-langbar 있음 = 가이드 8 + living-cost 9(+피클 별도 pi-langs), 없음 = /th/ 홈, 아티클 7편. /th/korea-grand-sale-2027은 전용 header.lang-tabs(ko/th/en, hreflang 없음).
- 수정: patches.mpLangbar — 홈 11개 언어 langbar, 아티클별 hreflang과 같은 순서의 langbar, 그랜드세일은 lang-tabs에 hreflang·lang 보완

### TH-F06 · INFO · hreflang="th" 자기참조·x-default·canonical·robots 정상
- 감사 항목: PASS 확인
- 근거: 20/20 URL: hreflang="th" 자기참조 있음, x-default 있음, canonical self, robots index,follow, <html lang="th">. 홈은 12줄(ko~mn + x-default). 아티클 2편(korea-housing-acquisition-tax-calculator, korea-severance-pay-minimum-wage-calculator)은 ko 번역판이 없어 en·th·x-default(en URL) 3줄.
- 수정: 추가 편집 없음 — 회귀 감시만. patches.hreflangTh에 페이지별 현재 블록과 신규 페이지용 템플릿 기록.

### TH-F07 · P2 · 아티클 ko hreflang 대상이 슬러그형/원본 slug형 혼재
- 감사 항목: 신규
- 근거: 예: /th/articles/bangkok-hotel-chaophraya-dinner-cruise 의 ko → /articles/dpick-travel-20261220-03-bangkok-chaophraya-cruise(200), /th/articles/bangkok-trip-checklist-hotel-cruise-esim 의 ko → /articles/bangkok-trip-checklist-hotel-cruise-esim(200). 둘 다 200이라 규격 위반은 아니나 표기 혼재.
- 수정: openItems TH-6 — 정책 정리(강제 아님)

### TH-F08 · P1 · 그랜드세일 전용 템플릿: panel-footer 한국어 라벨 + 절대 URL, header 한국어 aria-label
- 감사 항목: P1-1
- 근거: /th/korea-grand-sale-2027 <footer class="panel-footer">에 디픽넷 홈·놀이터·레시피·취미·축제·금융 계산기 라벨과 https://dpick.net/... 절대 URL. header topbar aria-label="디픽넷 홈", 메뉴 열기 등 한국어 토큰 8개.
- 수정: patches.footerGuides.grandSaleFooter + openItems TH-5(header·aria-label)

### TH-F09 · INFO · 홈 footer 다른 컬럼 링크는 /th/ 페이지가 없어 유지
- 감사 항목: 범위 기록
- 근거: /th/community /th/ranking /th/deals /th/original /th/gov /th/calc /th/about /th/privacy /th/terms /th/contact /th/copyright 전부 404. /th/playground는 200이지만 html lang=th·noindex·본문 한국어(감사 P2-6). footer-calcs 22개 계산기 링크도 한국어 /calc/*.
- 수정: 유지(404 방지). patches.footerGuides.homeFooterGuides.pendingKoreanUrls에 목록 기록.

### TH-F10 · P2 · inLanguage 혼재: 홈 th-TH, 가이드·living-cost th, 아티클 th-TH
- 감사 항목: P2-9
- 근거: GET한 JSON-LD: /th/ 홈@graph WebSite inLanguage th-TH, /th/esim-korea Article inLanguage th, /th/articles/* Article inLanguage th-TH.
- 수정: openItems TH-7 — th-TH로 통일 권장(x-default와 함께 결정 사항).

## 4. 패치 스니펫 (`patches`)

적용 순서: footerGuides → metaPatches → jsonLdImageFix → mpLangbar → homeHubSection → articleTemplateLocalization → hreflangTh(검증만)

### 4-1. /th/ 홈 footer-guides href 치환 (P0-2)

| 현재 href | 수정 href | 라벨 | 대상 상태 |
|---|---|---|---|
| `/calc/living-cost` | `/th/calc/living-cost` | คำนวณค่าครองชีพหนึ่งเดือนในเกาหลี | 200 |
| `/esim-korea` | `/th/esim-korea` | เปรียบเทียบ eSIM เกาหลี | 200 |
| `/korea-transport` | `/th/korea-transport` | สนามบินอินชอน→โซล การเดินทาง·บัตรโดยสาร | 200 |
| `/korea-travel-insurance` | `/th/korea-travel-insurance` | ประกันการเดินทางเกาหลี | 200 |
| `/start-korea` | `/th/start-korea` | รายการตรวจสอบ 90 วันแรกในเกาหลี | 200 |
| `/incheon-airport-to-seoul` | `/th/incheon-airport-to-seoul` | สนามบินอินชอน → คู่มือการเดินทางโซล | 200 |
| `/korea-shopping-tax-refund` | `/th/korea-shopping-tax-refund` | ช้อปปิ้งที่เกาหลี/ขอคืนภาษี | 200 |
| `/korea-convenience-store-guide` | `/th/korea-convenience-store-guide` | คู่มือร้านสะดวกซื้อเกาหลี | 200 |
| `/korea-grand-sale-2027` | `/th/korea-grand-sale-2027` | Korea Grand Sale 2027 | 200 |

유지(대응 /th/ 페이지 없음): `/playground`(200 (html lang=th, noindex, 본문 한국어 — 감사 P2-6)), `/recipe`(/th/recipe 404), `/hobby`(/th/hobby 404), `/festival`(/th/festival 404), `/pickle`(/th/pickle 404 (개별 초대장 /th/pickle/<code> 3개는 200))

`/th/` 홈 footer-guides 블록 before→after 스니펫은 JSON `patches.footerGuides.homeFooterGuides.beforeHtml/afterHtml`에 원문 그대로 들어 있다(1166자 → 같은 길이, href 9개만 `/th/…`로).

### 4-2. 가이드 8 + living-cost 9개 footer-guides 태국어 교체 (P1-1)

- 9개 페이지 footer가 **바이트 단위로 동일**함을 확인(`footerIdenticalAcrossPages: True`). beforeHtml(한국어 2묶음, 914자) → afterHtml(태국어 2묶음, 1193자).
- before: `<nav class="footer-guides" aria-label="디픽넷 콘텐츠">…놀이터…피클·뮤즈 초대장</nav>` + `<nav class="footer-guides" aria-label="해외·한국생활 가이드">…한국 eSIM 비교…</nav>`
- after: `aria-label="เนื้อหา·คู่มือ DPick.net"` + `aria-label="คู่มือต่างประเทศ·การใช้ชีวิตในเกาหลี"`, href 전부 `/th/…`(그랜드세일 포함). footer-bottom은 이미 태국어라 유지.
- 결과: 페이지당 footer 한국어 토큰 40 → **0**.

### 4-3. 아티클 7편 footer 교체 + 템플릿 태국어화 (P1-1)

- 7편 footer 동일(`True`): beforeHtml 1,367자(한국어 67토큰) → afterHtml 1,752자(태국어, footer 한국어 67→0).
- 템플릿 문자열 치환 22개 + 날짜·읽는시간 정규식 3개: breadcrumb(`디픽넷 홈`→`หน้าแรก DPick`, href `/th/`), kicker, byline(`บรรณาธิการ DPick`), 공유 버튼(가이드와 같은 문구 `คัดลอกลิงก์แล้ว`/`แชร์หน้านี้`), AI 캡션, `핵심 요약`→`สรุปสั้น`, `핵심 포인트`→`จุดสำคัญ`, 관련 글 제목·버튼, 쿠팡 파트너스 고지.
- 아티클별 발행 일시: `korea-housing-acquisition-ta` `2026년 12월 21일 00:25</time>`→`21 ธันวาคม 2026 00:25</time>`; `korea-severance-pay-minimum-` `2026년 12월 21일 00:20</time>`→`21 ธันวาคม 2026 00:20</time>`; `osaka-amazing-pass-guide` `2026년 12월 21일 00:10</time>`→`21 ธันวาคม 2026 00:10</time>` … (전체 7개는 JSON `datePerArticle`)
- 템플릿 치환 후 main 한국어 토큰: korea-housing-acquisition- 82→17, korea-severance-pay-minimu 119→54, osaka-amazing-pass-guide 86→22, bangkok-hotel-chaophraya-d 92→28, korea-online-shopping-fore 130→66, bangkok-trip-checklist-hot 148→84, korea-net-salary-severance 258→194. 남은 것은 articles.json ko 데이터 필드(CTA 메모·계산기 라벨·관련 카드 제목·용어 병기) — `openItems TH-1`.

### 4-4. title / description 길이 최적화 (P1-4·P2-1)

- 규칙: title ≤ 60자(브랜드 접미 ` | DPick.net` 포함, 본문 ≤ 48자) · description ≤ 155자 완결 문장 · `…` 금지 · 한국어 접미 `| 디픽넷` → `| DPick.net` · 아티클 og:title·twitter:title은 기존 패턴대로 접미를 뺀 제목.
- 페이지별 `htmlReplacements`(find→replace 원문 3~6줄: `<title>`, `meta description`, `og:title`, `og:description`, `twitter:title`, `twitter:description`)가 JSON `patches.metaPatches[]`에 있다.

| URL | 새 title (자) | 새 description (자) |
|---|---|---|
| `/th/` | DPick.net — ประเด็นวันนี้ ดีลเด็ด อันดับช้อปปิ้ง 100 (52) | DPick.net รวมโพสต์ยอดนิยม ดีลเด็ด อันดับช้อปปิ้ง 100 วันนี้ DPick Magazine และเครื่องคิดเลขการเงินและชีวิต 26 รายการฟรี (119) |
| `/th/esim-korea` | eSIM เกาหลี 2026 — เทียบราคา Airalo·Ubigi | DPick.net (53) | เทียบราคา eSIM เกาหลี ณ 21 ธ.ค. 2026: Airalo 5GB/7 วัน 10 ดอลลาร์ Ubigi 10GB 12 ดอลลาร์ ซิมค่ายเกาหลี 7 วัน 35,000 วอน FUP เบอร์ 010 และวิธีติดตั้ง (147) |
| `/th/korea-transport` | สนามบินอินชอน→โซล การเดินทาง·บัตรโดยสาร 2026 | DPick.net (56) | จากสนามบินอินชอนเข้าโซล: AREX ด่วน 13,000 วอน 43 นาที ขบวนธรรมดา 4,750 วอน T-money WOWPASS Climate Card รายวัน และใบขับขี่นานาชาติเช่ารถ (ณ 21 ธ.ค. 2026) (153) |
| `/th/korea-travel-insurance` | ประกันเดินทางเกาหลี 2026 — เทียบ SafetyWing·EKTA | DPick.net (60) | สรุปค่าเบี้ย SafetyWing Nomad Insurance และ EKTA พร้อมเงื่อนไข NHIS สำหรับชาวต่างชาติ ณ 21 ธันวาคม 2026 ทั้งคนต่างชาติที่พักในเกาหลีและผู้มาเยือนระยะสั้น (153) |
| `/th/start-korea` | 90 วันแรกในเกาหลี — ขึ้นทะเบียน เปิดบัญชี มือถือ | DPick.net (60) | รายการใน 90 วันแรกหลังเข้าเกาหลี (ณ 21 ธ.ค. 2026): ขึ้นทะเบียนคนต่างด้าว (35,000 วอน) แจ้งย้ายที่พัก 15 วัน เปิดบัญชี มือถือ NHIS และบำนาญ (138) |
| `/th/incheon-airport-to-seoul` | สนามบินอินชอน→โซล AREX รถบัส แท็กซี่ 2026 | DPick.net (53) | สนามบินอินชอนเข้าโซลตามเวลาที่ถึง: AREX ด่วน 13,000 วอน 43 นาที ขบวนธรรมดา 4,750 วอน รถบัส 17,000 วอน รถเมล์กลางคืน แท็กซี่เริ่ม 4,800 วอน (22 ธ.ค. 2026) (153) |
| `/th/korea-convenience-store-guide` | ร้านสะดวกซื้อเกาหลี CU·GS25·7-Eleven 2026 | DPick.net (53) | ของที่นักท่องเที่ยวซื้อบ่อยในร้านสะดวกซื้อเกาหลี CU·GS25·7-Eleven: ขนม อาหารพร้อมทาน K-beauty เติม T-money และคืนภาษีทันทีตั้งแต่ 15,000 วอน (22 ธ.ค. 2026) (155) |
| `/th/korea-shopping-tax-refund` | ช้อปปิ้งเกาหลี 2026 — Olive Young·คืนภาษีทันที | DPick.net (58) | คืนภาษีทันที (15,000–1,000,000 วอน รวมทริป 5,000,000 วอน) หรือคืนภายหลังในเมือง (6,000,000 วอน) สิทธิปลอดภาษี 800 ดอลลาร์ ขั้นตอนที่สนามบิน (22 ธ.ค. 2026) (154) |
| `/th/korea-grand-sale-2027` | Korea Grand Sale 2027 — 53 วัน สิทธิประโยชน์ | DPick.net (56) | Korea Grand Sale 2027 จัด 23 ธ.ค. 2026–13 ก.พ. 2027 รวม 53 วัน: สิทธิประโยชน์เที่ยวบิน ที่พัก ช้อปปิ้ง อาหาร ความงาม และ Welcome Center เมียงดง (143) |
| `/th/calc/living-cost` | ค่าครองชีพเกาหลี 2026 — เงินเดือน ค่าเช่า โอน | DPick.net (57) | คำนวณค่าครองชีพต่อเดือนในเกาหลี (ณ 21 ธ.ค. 2026): ค่าแรงขั้นต่ำ 2,156,880 วอน ประกันสังคม 4 ประเภท ค่าไฟ แก๊ส น้ำ ค่าเช่าโซล และค่าธรรมเนียมโอนเงินกลับไทย (154) |
| `/th/articles/korea-housing-acquisition-tax-calculator` | คำนวณภาษีโอนกรรมสิทธิ์บ้านเกาหลี 2569 | DPick.net (49) | ภาษีโอนกรรมสิทธิ์ที่อยู่อาศัยเกาหลี 2569: ไม่เกิน 600 ล้านวอน 1%, 600–900 ล้านวอน ขั้นบันได, เกิน 900 ล้านวอน 3%+ภาษีการศึกษาท้องถิ่นและลดหย่อนบ้านหลังแรก (154) |
| `/th/articles/korea-severance-pay-minimum-wage-calculator` | เงินชดเชย + ค่าจ้างขั้นต่ำเกาหลี 2569 | DPick.net (49) | ค่าจ้างขั้นต่ำเกาหลี 2569 = 10,320 วอน/ชั่วโมง (209 ชั่วโมง = 2,156,880 วอน) ค่าจ้างวันหยุดรายสัปดาห์ เงินชดเชย = ค่าจ้างเฉลี่ย × 30 วัน × (วันทำงาน ÷ 365) (155) |
| `/th/articles/osaka-amazing-pass-guide` | บัตร Osaka Amazing Pass วิธีใช้ + แผน 1 วัน | DPick.net (55) | บัตร Osaka Amazing Pass คืออะไร ใช้ยังไง ราคาอ้างอิง USD 20.30 และแพลน 1 วัน: ปราสาทโอซาก้า → โดทงโบริ → Harukas 300 (ราคาอ้างอิง ณ 20 ธ.ค. 2569) (145) |
| `/th/articles/bangkok-hotel-chaophraya-dinner-cruise` | โรงแรมกรุงเทพ + ล่องเรือดินเนอร์เจ้าพระยา 1 วัน | DPick.net (59) | เปรียบเทียบทำเลโรงแรมกรุงเทพ ราคาอ้างอิงล่องเรือดินเนอร์เจ้าพระยา และแพลน 1 วัน: พระบรมมหาราชวัง–วัดพระแก้ว–สปา–ล่องเรือ (ราคาอ้างอิง ณ 20 ธ.ค. 2569) (149) |
| `/th/articles/korea-online-shopping-foreigner-checklist` | ช้อป Coupang·Lotte On ในเกาหลี: 220V KC | DPick.net (51) | ช้อป Coupang และ Lotte On ในเกาหลี: ปลั๊ก 220V 60Hz แบบ C/F เครื่องหมาย KC การยืนยันตัวตน วิธีชำระเงิน การจัดส่ง และวิธีอ่านราคาส่วนลดสูงสุด (140) |
| `/th/articles/bangkok-trip-checklist-hotel-cruise-esim` | เช็กอีกรอบก่อนไปกรุงเทพฯ: โรงแรม เรือ eSIM | DPick.net (54) | เช็กอีกรอบก่อนไปกรุงเทพฯ: โรงแรม (Agoda) ล่องเรือดินเนอร์เจ้าพระยา ทัวร์พระบรมมหาราชวัง (Klook) eSIM ไทย 5GB/7 วัน (Airalo) รวม USD 66.84 (20 ธ.ค. 2569) (152) |
| `/th/articles/korea-net-salary-severance-calculator-2026` | เงินเดือนสุทธิเกาหลี 2569 + เงินชดเชยออกจากงาน | DPick.net (58) | เงินเดือนสุทธิเกาหลี 2569 และเงินชดเชยออกจากงาน: ประกันสังคม 4 ประเภท NPS 4.75% สุขภาพ 3.595% ภาษีเงินได้ เงินเดือน 50 ล้านวอนเหลือประมาณ 3,533,169 วอน (151) |

### 4-5. Article JSON-LD image 단일 경로 수정 (신규 P1)

| URL | 수정 전(404) | 수정 후(200) |
|---|---|---|
| `/th/start-korea` | `/assets/img/articles/assets/img/dpick-money-20261221-startkorea-01a.webp"` | `/assets/img/articles/dpick-money-20261221-startkorea-01a.webp"` |
| `/th/incheon-airport-to-seoul` | `/assets/img/articles/assets/img/dpick-inbound-20261223-airportseoul-01a.webp"` | `/assets/img/articles/dpick-inbound-20261223-airportseoul-01a.webp"` |
| `/th/korea-convenience-store-guide` | `/assets/img/articles/assets/img/dpick-inbound-20261223-convenience-01a.webp"` | `/assets/img/articles/dpick-inbound-20261223-convenience-01a.webp"` |
| `/th/korea-shopping-tax-refund` | `/assets/img/articles/assets/img/dpick-inbound-20261223-taxrefund-01a.webp"` | `/assets/img/articles/dpick-inbound-20261223-taxrefund-01a.webp"` |
| `/th/calc/living-cost` | `/assets/img/articles/assets/img/dpick-money-20261221-livingcost-01a.webp"` | `/assets/img/articles/dpick-money-20261221-livingcost-01a.webp"` |

- 치환: 문자열 `"image": ["https://dpick.net/assets/img/articles/assets/img/…` → `"image": ["https://dpick.net/assets/img/articles/…` 1회(2 URL 동시 수정). 수정 후 10/10 GET 200 재확인.
- 브리프 1의 "Article JSON-LD image 이중 경로 404" 실측. /th/ 5개 페이지(가이드 4 + living-cost)에서 Article.image 2개씩 총 10 URL이 404다. 같은 슬러그의 ko·en 10개 페이지에도 같은 이중 경로가 있어 합계 15개 페이지·30 URL이 같은 버그다(ko/en 패치는 이 팩 범위 밖, 생성기 수정 권장).
- 원인 추정: JSON-LD image 조립 시 base("/assets/img/articles/") + article.image("assets/img/…")를 결합하는데 image 필드가 이미 "assets/img/…"로 시작해 경로가 중복됨. HTML <img>·og:image는 단일 경로.

### 4-6. mp-langbar (P2-3) + hreflang="th" (검증)

- 홈: `<nav class="mp-langbar" aria-label="เลือกภาษา"><a href="/" hreflang="ko" lang="ko">한국어</a><a href="/en/" hreflang="en" lang="en">English</a><a href="/ja/" hreflang="ja" lang="ja">日本語</a><a href="/zh/" hreflang="zh" lang="zh-CN">中文</a><a href="/th/" hreflang="th" lang="th" aria-current="page">ไทย</a><a href="/lo/" hreflang="lo" lang="lo">ລາວ</a><a href="/km/" hreflang="km" lang="km">ខ្មែរ</a><a href="/fr/" hreflang="fr" lang="fr">Français</a><a href="/ru/" hreflang="ru" lang="ru">Русский</a><a href="/vi/" hreflang="vi" lang="vi">Tiếng Việt</a><a href="/mn/" hreflang="mn" lang="mn">Монгол</a></nav>` — `<main id="main">` 바로 뒤 삽입(11개 언어, th `aria-current="page"`).
- 가이드 8 + living-cost 9개: 이미 있음(3링크 ko·th·en). 변경 없음.
- 아티클 7편: `<div class="container art-container">` 바로 뒤에 각 글의 hreflang과 같은 언어셋으로 삽입(있으면 ko→th→en, 없으면 th→en). 예: `<nav class="mp-langbar" aria-label="เลือกภาษา"><a href="/articles/dpick-travel-20261220-02-osaka-amazing-pass" hreflang="ko" lang="ko">한국어</a><a href="/th/articles/osaka-amazing-pass-guide" hreflang="th" lang="th" aria-current="page">ไทย</a><a href="/en/articles/osaka-amazing-pass-guide" hreflang="en" lang="en">English</a></nav>`
- 그랜드세일: 전용 header.lang-tabs가 이미 언어 전환(ko/th/en) 제공 → mp-langbar 중복 삽입 대신 lang-tabs 링크에 hreflang·lang 추가 권장: `<nav class="lang-tabs" aria-label="เลือกภาษา"><a href="https://dpick.net/korea-grand-sale-2027" hreflang="ko" lang="ko">한국어</a><a href="https://dpick.net/th/korea-grand-sale-2027" hreflang="th" lang="th" class="is-active" aria-current="page">ไทย</a><a href="https://dpick.net/en/korea-grand-sale-2027" hreflang="en" lang="en">English</a></nav>`
- hreflang="th": 20/20 자기참조·x-default 20/20·총 110줄 확인. 신규 /th/ 페이지용 4줄 템플릿은 JSON `patches.hreflangTh.template`.

### 4-7. /th/ 홈 허브 카드 9개 (P0-2)

- 위치: /th/ 홈 — <main id="main"> 안, 마지막 </section>(view-calc) 뒤 · </main> 앞에 삽입
  - `/th/incheon-airport-to-seoul` — **สนามบินอินชอน → โซล** · AREX รถบัส แท็กซี่ รถเมล์กลางคืน ตามเวลาที่ถึง
  - `/th/esim-korea` — **เทียบราคา eSIM เกาหลี** · Airalo·Ubigi·ซิมสนามบิน ราคา FUP และวิธีติดตั้ง
  - `/th/korea-convenience-store-guide` — **ร้านสะดวกซื้อเกาหลี** · CU·GS25·7-Eleven ของที่ซื้อบ่อย T-money คืนภาษีทันที
  - `/th/korea-shopping-tax-refund` — **ช้อปปิ้ง·ขอคืนภาษีเกาหลี** · Olive Young ร้านปลอดภาษี เงื่อนไขและวงเงินคืนภาษี
  - `/th/korea-transport` — **การเดินทาง·บัตรโดยสาร** · T-money WOWPASS Climate Card และเช่ารถ
  - `/th/korea-travel-insurance` — **ประกันเดินทางเกาหลี** · SafetyWing·EKTA และเงื่อนไข NHIS
  - `/th/start-korea` — **90 วันแรกในเกาหลี** · ขึ้นทะเบียน เปิดบัญชี มือถือ ประกันสุขภาพ
  - `/th/korea-grand-sale-2027` — **Korea Grand Sale 2027** · 23 ธ.ค. 2026–13 ก.พ. 2027 รวม 53 วัน
  - `/th/calc/living-cost` — **คำนวณค่าครองชีพเกาหลี** · ค่าแรงขั้นต่ำ ประกันสังคม ค่าเช่า ค่าส่งเงิน
- 기존 CSS 변수(--card·--line·--muted)를 쓰고 #thGuideHub로 범위를 한정한 <style>을 섹션 안에 포함 — 별도 CSS 배포 없이 붙여넣기만 하면 되는 형태. 사이트 공통 클래스로 옮길 경우 <style> 블록은 제거 가능.

## 5. 검증 (시뮬레이션: 패치를 라이브 HTML 캐시에 실제 적용 후 재파싱)

- `simulationAllGreen`: **True** — 20 URL 전부 title≤60(최대 60자), desc≤155(최대 155자), footer 한국어 0, JSON-LD 파싱 정상.
- 금지어·금지 주제·거주지명·내부 명칭 스캔: **0건** (검사 48개 — 새로 쓰는 문안 111078자)
- PII(이메일·휴대전화·주민번호): **0건** {'email': 0, 'phone_kr': 0, 'rrc': 0}
- 라이브 원문(before 스니펫)에 남은 표현: {'TH_cheap_price_phrase(live title only)': 5} — 전체 팩(before 원문 포함)에서 잡힌 표현은 라이브 원문 인용뿐이다: /th/articles/bangkok-hotel-chaophraya-dinner-cruise 현재 제목의 "싼 가격" 계열 태국어 표현(5회, before 스니펫 5곳)이며 이 팩의 재작성 제목에서 제거된다. 새로 쓰는 문안에는 0건.
- JSON-LD image: 수정 후 URL 10개 상태 재확인 = 전부 200.

## 6. 열린 것

- **TH-1** 아티클 7편 main 잔여 한국어 — articles.json ko 데이터 필드가 th 렌더에 그대로 노출 — 발행 담당
- **TH-2** 홈 footer 서비스·계산기 링크는 /th/ 페이지 부재로 한국어 URL 유지 — 다음 팩
- **TH-3** 가이드 footer-bottom의 /about·/privacy·/terms·/contact 링크 — 다음 팩
- **TH-4** 같은 JSON-LD image 이중 경로가 ko·en 10개 페이지에도 있음 — 생성기 수정
- **TH-5** 그랜드세일 전용 템플릿의 한국어 header 라벨·lang-tabs hreflang — 발행 담당
- **TH-6** 아티클 ko hreflang 대상 표기 혼재 + x-default=en(ko 없는 글) — 운영 판단
- **TH-7** JSON-LD inLanguage 혼재(th vs th-TH) — 발행 담당
- **TH-8** 배포 후 sitemap.xml lastmod 갱신 — 발행 담당

## 7. 푸시 파일

- `data/dpick-th-seo-pack1-20270101.json`
- `data/dpick-th-seo-pack1-20270101.md`
- 라이브 `dpick.net/*`·`data/manifest.json` 무변경. CDN 일치(sha256) 결과는 작업 보고에 첨부.

