# 디픽넷 SEO·AI 검색·다국어 통합 복붙 패치 팩 — 2026-12-31 감사 3종 통합 (P0→P1→P2)

- **성격**: 스테이징 패치 명세(추가 전용). 라이브 사이트(dpick.net)·`data/articles.json`·`data/manifest.json` 무변경.
- **기준 스냅샷**: 2026-12-31 **20:06~20:16 KST** 감사 3종 + 2027-01-01 04:13 KST 라이브 재확인 · 배포 힌트 `a194`
- **통합 원천 3종(중복 제거 후)**: ① 다국어 검색·hreflang·메타 SEO 감사(P0-1~P2-11) ② AI 검색(llms·봇·JSON-LD) 감사(L1~L11·S1~S8) ③ 검색 색인/IndexNow 팩(SEI-1~SEI-8, 이미 스테이징 커밋 `b43d34d1`)
- **항목 수**: 40개 (P0 4 · P1 12 · P2 24) · 상태: decision 3, info 1, open 33, optional 2, resolved 1
- **적용 순서**: P0 → P1 → P2 (각 항목 `order`). 같은 파일을 여러 항목이 고치므로 `applyGuide.fileEditIndex`로 파일별 묶음 확인.
- **적용 전 확인**: 각 항목의 `before`가 현재 라이브/생성기와 다르면 그 항목만 건너뛰고 보고한다(이미 해소됐거나 다른 배포가 선행된 것).

## 0. 기준 스냅샷 (2026-12-31 20:06 / 2027-01-01 04:13 재확인)

| 파일 | HTTP | 크기·줄 | SHA-256 | 비고 |
|---|---:|---|---|---|
| `llms.txt` | 200 | 194720 B · 812줄 | `30ef6d6688739368aae194465f7cdf14a31139bb68c4c24a9f90b2af2a930844` | 기사 URL 447 · sitemap 밖(noindex) 22 |
| `llms-full.txt` | 200 | 67443 B · 520줄 | `dffbea502d9cdf5607df905dfbf83731775896f80a4789eb929b68e73f485f71` | 기사 69 · 영문 계산기 링크 22 |
| `sitemap.xml` | 200 | 206642 B · 640 loc | `e2e9fa4ae48780b8f918fa78f3c492e92bdcab73dac1b680364bdf5e056b381e` | 기사 425 · xhtml:link 850 |
| `sitemap-index.xml` | 200 | 5 children | — | 합계 863 URL · sitemap.xml lastmod 2026-12-30(지연) |
| `robots.txt` | 200 | 1265 B | `195cd0bad0e0cc02d7400a42cfad9aa3fdafa5b5342afda3204a25a7ec2d15d3` | AI 봇 허용, 차단은 /dpickuna |
| `rss.xml` | 200 | 60 items | — | 58 sitemap 안 · 2 noindex |
| `data/articles.json` | 200 | 447편 | — | ko 433 · en 7 · th 7 |

**비한국어 메타 실측(annot 118 URL)**: title>60자 91 · description>160자 68 · `…`로 잘린 description 10 · 한국어 접미 `| 디픽넷` 33.

## 1. 우선순위 한눈에 보기

| # | ID | P | 상태 | 항목 | 원천 |
|---:|---|---|---|---|---|
| 1 | P0-01 | P0 | open | llms.txt에서 noindex 기사 22링크 제거 + 생성기 자동 제외 | AI-L1, AI-L11, SEI-5 |
| 2 | P0-02 | P0 | resolved | llms.txt·llms-full.txt 타임캡슐(onthisday) 안내 제거 — a194에서 이미 해소(회귀 검증만) | AI-L2 |
| 3 | P0-03 | P0 | open | /en/·/th/ 홈 footer-guides 링크 9개를 로컬라이즈 URL로 치환 + <main> 가이드 섹션 추가 | I18N-P0-2 |
| 4 | P0-04 | P0 | open | 8개 언어 콘텐츠 인벤토리 갭 — ja 가이드 9페이지 우선 생성 + hreflang·sitemap·langbar·홈링크 4종 동시 반영 | I18N-P0-1 |
| 5 | P1-01 | P1 | open | 로컬라이즈 가이드·계산기·아티클 서브템플릿 footer 한국어 잔존 교체 + 아티클 breadcrumb·byline 라벨 번역 | I18N-P1-1 |
| 6 | P1-02 | P1 | open | 정책 5쌍 hreflang 추가 — HTML 3줄 + sitemap xhtml:link 3줄 (about·contact·privacy·terms·copyright) | I18N-P1-2 |
| 7 | P1-03 | P1 | open | 놀이터 게임 12종 + /arcade HTML에 hreflang 2줄 삽입, /en/korean-name-generator는 sitemap에 xhtml:link 2줄 추가 | I18N-P1-3 |
| 8 | P1-04 | P1 | open | 비한국어 title>60자 91건·description>160자 68건·말줄임(…) 10건 정리 + 브랜드 접미 혼재 33건 통일 | I18N-P1-4, I18N-P2-1 |
| 9 | P1-05 | P1 | open | /en/calc 200·indexable 영어 계산기 허브 신설 + /en/ 홈 계산기 링크 연결 | I18N-P1-5 |
| 10 | P1-06 | P1 | open | llms.txt 영문 계산기 수 32->40 정정, llms-full 영문 계산기 32->40 + 누락 18개 링크 추가 | AI-L3 |
| 11 | P1-07 | P1 | open | llms.txt 국내 계산기 섹션에 빠진 4종 링크 추가 (customs-duty·rent-conversion·medical-bill·living-cost) | AI-L4 |
| 12 | P1-08 | P1 | open | llms.txt·llms-full.txt 기준일·편수·사이트맵 수 스탈 제거 — 빌드 변수로 치환 | AI-L5 |
| 13 | P1-09 | P1 | open | llms.txt 상단에 핵심 생활정보 Q&A 12문항 추가 (기존 피클·뮤즈 3문항 앞) | AI-L6 |
| 14 | P1-10 | P1 | open | 기사 BreadcrumbList 카테고리 단계 자기링크 수정 (기사·레시피 공통) | AI-S1 |
| 15 | P1-11 | P1 | open | 핵심 허브에 가시 Q&A + FAQPage JSON-LD 추가 (/calc 5문항 즉시 적용 + /original·/gov·/festival·/recipe·/deals·/ranking·홈) | AI-S2 |
| 16 | P1-12 | P1 | open | IndexNow 제출 스크립트: 호스트 pages.dev -> dpick.net, URL 수집을 sitemap 5종 기반으로 교체 (2회 POST) | SEI-1, SEI-2 |
| 17 | P2-01 | P2 | open | sitemap-index.xml의 sitemap.xml lastmod 하루 지연 수정 (SEI-3 + I18N P2-10 중복 통합) | SEI-3, I18N-P2-10 |
| 18 | P2-02 | P2 | open | rss.xml 60건 중 noindex 기사 2건 제외 (trend-08·trend-02) | SEI-4 |
| 19 | P2-03 | P2 | open | 물가 상세 사이트맵 groceries의 lastmod 9건이 1997~2023년 — 페이지 갱신일로 고정 | SEI-6 |
| 20 | P2-04 | P2 | info | [정보] 아직 라이브 아닌 신규 계산기 6종은 배포 후 IndexNow wave에 추가, Bing 소유확인 메타는 선택 | SEI-7, SEI-8 |
| 21 | P2-05 | P2 | open | llms.txt의 **URL** 굵게 감싸기 3줄 해제 + 중복 URL 정리 (624건 중 35건 중복) | AI-L7 |
| 22 | P2-06 | P2 | open | llms.txt 끝줄 IndexNow 키 노출 삭제 (812행) | AI-L8 |
| 23 | P2-07 | P2 | open | llms.txt /mn 슬래시 불일치 수정 (208행 https://dpick.net/mn -> /mn/) | AI-L9 |
| 24 | P2-08 | P2 | open | 놀이터 개수 표현 통일 — 화면 13/14/15가지 혼재와 llms-full "놀이터 15종"을 14로 | AI-L10 |
| 25 | P2-09 | P2 | open | /pickle ItemList에 numberOfItems:3과 누락된 fcn9p2ht3qdn 항목 추가 | AI-S3 |
| 26 | P2-10 | P2 | open | 계산기 SoftwareApplication 스키마가 정책·허브 페이지에 주입되는 것 제거 (/about·/terms·/privacy·/contact·/deals·/ranking·홈) | AI-S4 |
| 27 | P2-11 | P2 | open | 허브 CollectionPage에 dateModified 추가 (/festival·/recipe·/groceries·/hobby·/welfare·/realestate·/news·/camping·/tour) | AI-S5 |
| 28 | P2-12 | P2 | open | 다국어 페이지 WebSite·Organization @id 충돌 해소 (/en/·/th/ 등 로케일별 @id 분리 또는 전역 값 통일) | AI-S6 |
| 29 | P2-13 | P2 | open | WebSite.description 확장 — 공공데이터 8코너·계산기 66종·놀이터·오락실·11개 언어 허브 반영 | AI-S7 |
| 30 | P2-14 | P2 | open | 기사 Article JSON-LD 정리 — description 말줄임(…), keywords 제목 반복, 계산기 Article dateModified 고정 | AI-S8 |
| 31 | P2-15 | P2 | optional | [선택] robots.txt에 검색형·사용자요청형 AI 봇 4종 명시 (현재도 * Allow로 허용 중) | AI-robots-P2 |
| 32 | P2-16 | P2 | optional | [선택] 홈·허브 <head>에 llms.txt alternate 링크 추가 (AI 크롤러 발견성 보강) | AI-llms-link-P2 |
| 33 | P2-17 | P2 | decision | [결정 필요] x-default 정책 — 현재 항상 ko / (국제 방문자에게 한국어) 유지·/en/ 전환·언어 안내 배너 중 선택 | I18N-P2-2 |
| 34 | P2-18 | P2 | open | 홈 11종에 mp-langbar(언어 전환) 추가 — ko 홈은 다른 로케일로 가는 링크 0개 | I18N-P2-3 |
| 35 | P2-19 | P2 | open | 로컬라이즈 페이지 main-nav의 ?lang= noindex 링크 정리 — /en/calc 생기면 /calc?lang=en -> /en/calc | I18N-P2-4 |
| 36 | P2-20 | P2 | open | URL 변형 정리 — /ko/·/ko 301 -> /, /EN/ 301 -> /en/, zh 표기 정책 문서화 | I18N-P2-5 |
| 37 | P2-21 | P2 | decision | [결정·문서화] /en/playground·/ja/playground·/th/playground — 200 noindex + 한국어 본문 유지 vs 301 -> /playground?lang= | I18N-P2-6 |
| 38 | P2-22 | P2 | decision | [결정·문서화] /en/pickle 301 -> /pickle?lang=en(noindex), /en/deals 404 — 섹션 허브는 ko만 색인 | I18N-P2-7 |
| 39 | P2-23 | P2 | open | /en/korean-name-generator h1 공백 누락 수정 ("Korean Name Generator150 names…") | I18N-P2-8 |
| 40 | P2-24 | P2 | open | JSON-LD inLanguage 값 통일 — en / en-US / th-TH 혼재 정리 (로케일별 BCP-47 하나로) | I18N-P2-9 |

### 중복 통합 매핑

- **P0-01** ← AI-L1 · AI-L11 · SEI-5 — 19:00 L1의 noindex 12건 + 19:00~20:06 sitemap에서 빠진 기사 10건 = 20:06 기준 22건. SEI-5와 기존 스테이징 FP-4b도 같은 목록 → 하나로 통합, 1회만 적용.
- **P0-02** ← AI-L2 — a194 배포로 이미 해소(20:06 llms·2027-01-01 llms-full 0건) → 패치 없이 회귀 검증만. 19:00 스냅샷의 제거 전 줄을 before로 남겨 기록만 한다.
- **P1-04** ← I18N-P1-4 · I18N-P2-1 — title 재작성 시 한국어 브랜드 접미 | 디픽넷 -> 로케일 접미 통일을 같은 편집에서 처리.
- **P2-01** ← SEI-3 · I18N-P2-10 — 둘 다 sitemap-index의 sitemap.xml lastmod 하루 지연 — 동일 수정.
- **P1-06** ← AI-L3 — llms.txt 32->40과 llms-full 32종·링크 22->40을 한 항목으로.
- **P2-04** ← SEI-7 · SEI-8 — 둘 다 정보성(info) 항목 — 배포 후 IndexNow 추가·Bing 메타 선택으로 묶음.

---

## 2. P0 → P1 → P2 실행 패치

### P0-01. llms.txt에서 noindex 기사 22링크 제거 + 생성기 자동 제외  `[P0 · open]`

- **원천**: AI-L1 · AI-L11 · SEI-5
- **영향 파일**: llms.txt (빌드 산출물) · llms.txt 생성기(빌드 스크립트)
- **대상 URL**: https://dpick.net/llms.txt · https://dpick.net/sitemap.xml
- **실측**: 20:06 스냅샷 llms.txt(812줄·194,720 B·SHA-256 30ef6d6688739368aae194465f7cdf14a31139bb68c4c24a9f90b2af2a930844)의 기사 URL 447개 중 22개가 같은 시각 sitemap.xml의 기사 URL 425개에 없다 = robots noindex 기사 22편. 19:00 감사 L1의 noindex 쇼핑 특가 12건(502~513행)은 이 22건의 부분집합이고, L11의 sitemap 제외 기사 10건(400·401·410·411·413·554·562·568·644·648행)과 합쳐 22건이다. 이 22줄을 지우면 llms.txt는 790줄·186,916 B·SHA-256 6fae39958a5ae2cb3dfe8fa052a59944af500ebebe44322bf80833eab76906bf·기사 URL 425(noindex 0)가 된다. 기존 스테이징 data/dpick-adsense-final-polish-patch-20261231.json FP-4b와 같은 목록이므로 둘 중 한 번만 적용한다.

**before**

*llms.txt 812줄 중 삭제할 22줄 (20:06 스냅샷, 줄번호:원문 그대로)*

```diff
@@ line 400 @@
-- ['어른용'부터 '40주년'까지 골라 보는 호두까기인형…연말 제야음악회·송년 무대 매진 행렬](https://dpick.net/articles/dpick-issue-20261222-10): 올해 12월 공연가는 세 가지 호두까기인형과 제야음악회, 송년 무대로 가득하다. 국립발레단의 화려한 기교, 유니버설발레단의 40주년 무대, 서울발레시어터의 한국적 변주까지—취향과 예산에 맞춰 고르는 재미가 있다.
@@ line 401 @@
-- [12m 트리에 회전목마까지…모레 개막 '한강 크리스마스 마켓'과 체험형 연말 문화](https://dpick.net/articles/dpick-issue-20261222-09): 오는 24일부터 27일까지 뚝섬한강공원이 크리스마스 마을로 변한다. 12m 대형 트리와 회전목마, 오두막 8동과 50개 마켓 부스, 버스킹과 재즈 공연까지—사고 모으는 대신 직접 가서 즐기는 '체험형 연말'이 올해 트렌드로 굳어지고 있다.
@@ line 410 @@
-- [2010년대 감성 역주행…Z세대·알파 세대가 '아이폰 5c'와 10년 전 패션을 찾는 이유](https://dpick.net/articles/dpick-issue-20261221-09): 알록달록한 '아이폰 5c'와 10년 전 스타일의 패션, 소품이 Z세대와 알파 세대 사이에서 다시 인기를 끈다. 스마트폰이 너무 비슷해진 시대에, 개성과 아날로그 감성을 찾아 오래된 것을 골라 드는 역주행이 이어지고 있다.
@@ line 411 @@
-- [2026 올해의 단어 '휴먼(Human)'…AI 콘텐츠 홍수 속 다시 귀해진 '사람의 손길'](https://dpick.net/articles/dpick-issue-20261221-08): AI가 만든 글과 그림, 영상이 넘쳐나는 한 해, 올해의 단어로 '휴먼(Human)'이 꼽혔다. 기계가 대신할 수 없는 사람의 손길과 취향, 그리고 실수까지도 진정성으로 다시 소비되고 있다.
@@ line 413 @@
-- [고물가가 바꾼 장바구니…편의점 마감할인·셰프 간편식·겨울 호떡·붕어빵 특수](https://dpick.net/articles/dpick-issue-20261221-06): 고물가가 길어지면서 소비자들은 외식 대신 편의점 마감할인과 셰프가 만든 간편식을 찾고, 길거리에서는 겨울 간식 호떡·붕어빵이 특수를 누리고 있다. '비싸게 한 끼'보다 '알뜰하게 제대로'를 고르는 장바구니 변화가 뚜렷하다.
@@ line 502 @@
-- [상쾌환 숙취해소제 30g 52% 할인 (11,900원) — 정가 24,900원·리뷰 18,389개](https://dpick.net/articles/dpick-shop-20261220-01-happyhwan): 송년회와 연말 모임이 몰리는 12월, 다음 날 아침이 걱정된다면 지금 쟁여둘 타이밍입니다. 상쾌환 숙취해소제 30g이 정가 24,900원에서 52% 내려 11,900원에 올라왔습니다.
@@ line 503 @@
-- [설탕 대신 스테비아·단백질로 채운 커피믹스 100개입, 51% 할인 (33,830원)](https://dpick.net/articles/dpick-shop-20261220-02-zenu-coffee): 매일 아침·식후에 커피 한 잔씩 마시는 집이라면 커피믹스 100개입 한 통이면 넉넉합니다. 제누 스테비아 단백질 커피믹스 오리지널이 69,900원에서 51% 내려 33,830원입니다.
@@ line 504 @@
-- [이마트몰 베스트 1위 감귤 3kg, 43% 할인 8,980원 — 겨울 간식·주스까지 한 박스로](https://dpick.net/articles/dpick-shop-20261220-03-emart-tangerine): 이마트몰 전체 베스트 1위에 오른 파머스픽 당도선별 감귤 3kg이 정가 15,980원에서 43% 내려 8,980원입니다. 겨울철 온 가족 간식으로, 주스 재료로 부담 없이 사기 좋은 가격입니다.
@@ line 505 @@
-- [G마켓 베스트 1위 스팸 라이트 10개, 50% 할인 14,900원 — 개당 1,490원꼴](https://dpick.net/articles/dpick-shop-20261220-04-gmarket-spam): G마켓 전체 베스트 1위에 오른 스팸 라이트 120g 10개가 30,000원에서 50% 내려 14,900원입니다. 캔 하나당 1,490원꼴이라, 식탁 반찬부터 캠핑까지 쟁여두기 좋은 가격입니다.
@@ line 506 @@
-- [49% 할인, 리뷰 3.1만 — BLDC 무선청소기 V25000이 13만 원대로](https://dpick.net/articles/dpick-shop-20261220-05-vivre-cleaner): 무선청소기를 하나 장만할 때가 됐다고 느꼈다면, 오늘 가격을 눈여겨볼 만합니다. 비브르 무선 스틱 청소기 V25000이 260,000원에서 49% 내려 131,100원입니다.
@@ line 507 @@
-- [롯데온 베스트 1위 GAP 패딩 슬리퍼, 50% 할인 — 최대혜택가 27,540원](https://dpick.net/articles/dpick-shop-20261220-06-gap-slipper): 롯데온 실시간 베스트 1위(남성패션 1위)에 오른 GAP 엘리오 패딩 슬리퍼가 50% 할인된 39,900원입니다. 카드·쿠폰 혜택을 더한 최대혜택가는 27,540원까지 내려갑니다.
@@ line 508 @@
-- [G마켓 베스트 5위 하남쭈꾸미 5팩, 47,180원 — 퇴근 후 저녁 고민 끝](https://dpick.net/articles/dpick-shop-20261220-07-hanam-jjukkumi): G마켓 전체 베스트 5위에 오른 하남쭈꾸미 보통매운맛 500g×5팩이 62,900원에서 24% 내려 47,180원입니다. 한 팩만 꺼내면 퇴근 후 10분이면 저녁 한 상이 차려집니다.
@@ line 509 @@
-- [리뷰 8.7만·40% 할인 — 비타민C 1000mg 600정(20개월분)이 27,000원](https://dpick.net/articles/dpick-shop-20261220-08-vitaminc): 매일 챙기는 영양제 중 가장 가성비가 중요한 비타민C. 바이탈프로그램 비타민C 1000mg 600정이 45,000원에서 40% 내려 27,000원입니다. 한 정당 45원꼴로 20개월분입니다.
@@ line 510 @@
-- [42% 할인, 코멧 베이직 점보롤 16롤 63,400원 — 화장지 쟁여둘 날](https://dpick.net/articles/dpick-shop-20261220-09-comet-roll): 사고 싶을 때마다 가격이 오르내리는 화장지, 오늘은 쟁여두기 좋은 날입니다. 코멧 베이직 2겹 점보롤(300m×16롤)이 110,000원에서 42% 내려 63,400원입니다.
@@ line 511 @@
-- [에어팟 5세대 노이즈캔슬링, 하이마트 최대혜택가 217,550원 — 오늘 의외로 괜찮은 가격](https://dpick.net/articles/dpick-shop-20261220-10-airpods5): 출퇴근길·운동할 때 귀에 꽂을 무선이어폰을 찾고 있었다면, Apple 에어팟 5세대 노이즈캔슬링이 하이마트에서 229,000원, 최대혜택가 217,550원에 올라왔습니다.
@@ line 512 @@
-- [아이허브 Gold C 비타민C 1,000mg 240정, 17,920원 — 리뷰 39만여 개·1정당 75원꼴](https://dpick.net/articles/dpick-shop-20261220-11-iherb-goldc): 아이허브 베스트셀러 1위 캘리포니아골드뉴트리션 Gold C 비타민C 1,000mg 240정이 21,082원에서 15% 내려 17,920원입니다. 한 정당 75원꼴로, 가족이 함께 먹기 좋은 대용량입니다.
@@ line 513 @@
-- [예스24 베스트 1위 『서늘한 대화』 — 정재승의 신간, 19,800원(10% 할인)](https://dpick.net/articles/dpick-shop-20261220-12-seoneulhan-dialogue): 예스24 전체 베스트셀러 1위에 오른 정재승 저 『서늘한 대화』가 정가 22,000원에서 10% 내려 19,800원입니다. 인공지능이 인간의 자리에 들어온 뒤 우리에게 남겨진 질문들을 다룬 책입니다.
@@ line 554 @@
-- [12월 20일 오늘의 이슈·알뜰 특가 핵심 3줄 요약](https://dpick.net/articles/dpick-original-20261220-morning-brief): 디픽넷이 12월 20일 오전 8시 40분 기준 전국 커뮤니티·뉴스 31곳에서 모은 548건(핫딜 84건)을 직접 훑고, 오늘 꼭 알아둘 이슈와 알뜰 정보만 세 갈래로 추렸습니다.
@@ line 562 @@
-- ["1.2L 책상 위에서 2,000억 파라미터 AI"…에이서 베리톤 RA110 국내 출시](https://dpick.net/articles/dpick-issue-20261230-trend-08)
@@ line 568 @@
-- ["9급 초임 월 300만 원"…2027년 공무원 보수 3.9% 인상, 16년 만에 최고](https://dpick.net/articles/dpick-issue-20261230-trend-02)
@@ line 644 @@
-- ['기록의 여왕' 황연주, 31일 수원서 마지막 인사…22시즌 마침표](https://dpick.net/articles/dpick-issue-20261228-fun3-03)
@@ line 648 @@
-- [이번 주(28~31일) 경제 달력…30일 산업활동동향·31일 연간 물가와 '2027년 달라지는 것'](https://dpick.net/articles/dpick-issue-20261228-08)
```

**after**

*위 22줄 삭제 후 상태(삭제 외 변경 0)*

```text
812줄 -> 790줄 · 194,720 B -> 186,916 B · SHA-256 30ef6d6688739368aae194465f7cdf14a31139bb68c4c24a9f90b2af2a930844 -> 6fae39958a5ae2cb3dfe8fa052a59944af500ebebe44322bf80833eab76906bf · 기사 URL 447 -> 425 · sitemap 밖 기사 URL 22 -> 0
```

- **적용**: llms.txt 생성기에서 robots noindex인 기사를 4~8장 목록에서 빼도록 수정한다(가능하면 빌드 시 각 기사 HTML의 robots meta 또는 색인 목록을 참조). 이미 배포된 llms.txt를 즉시 고쳐야 하면 20:06 스냅샷에서 위 22줄을 그대로 삭제한다. 새 글 추가 때 재발하지 않도록 생성기 수정이 1순위다.
- **수용 기준**:
  - llms.txt에서 noindex 기사 22편 URL 검색 0건
  - llms.txt 기사 URL 수 = sitemap.xml 기사 URL 수 (425)
  - llms.txt 812->790줄, SHA-256 6fae39958a5ae2cb3dfe8fa052a59944af500ebebe44322bf80833eab76906bf
  - 새 noindex 기사가 생겨도 다음 빌드 llms.txt에 자동으로 빠진다
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`삭제 확인(샘플 2건)`

```bash
curl -s https://dpick.net/llms.txt | grep -c -E 'dpick-shop-20261220-01-happyhwan|dpick-issue-20261221-06'
```
기대: `0`

`줄·용량·해시`

```bash
curl -s https://dpick.net/llms.txt | tee /tmp/llms.txt | wc -lc; sha256sum /tmp/llms.txt
```
기대: `790 lines / 186916 bytes / 6fae3995...`

`llms.txt 기사 URL 중 sitemap 밖 개수`

```bash
curl -s https://dpick.net/llms.txt -o /tmp/llms.txt && curl -s https://dpick.net/sitemap.xml -o /tmp/sm.xml && python3 - <<'PY'
import re
L=open('/tmp/llms.txt',encoding='utf-8').read(); S=open('/tmp/sm.xml',encoding='utf-8').read()
a=set(re.findall(r'<loc>([^<]*articles/[^<]*)</loc>',S))
c=set(re.findall(r'https://dpick\.net/(?:en/|th/)?articles/[A-Za-z0-9_-]+',L))
print(len(c-a), len(a))
PY
```
기대: `0 425`

---

### P0-02. llms.txt·llms-full.txt 타임캡슐(onthisday) 안내 제거 — a194에서 이미 해소(회귀 검증만)  `[P0 · resolved]`

- **원천**: AI-L2
- **영향 파일**: llms.txt (빌드 산출물) · llms-full.txt (빌드 산출물) · llms.txt 생성기(빌드 스크립트)
- **대상 URL**: https://dpick.net/llms.txt · https://dpick.net/llms-full.txt · https://dpick.net/playground/onthisday
- **실측**: 19:04 감사(L2)에서는 llms.txt 151·154·155·165·167행과 llms-full 67·222·235~254·480·519행이 noindex 격리된 타임캡슐 날짜 페이지 17개와 /playground/onthisday를 안내했다. 그러나 19:33 배포(a194)에서 제거되어 20:06 llms.txt(812줄)와 2027-01-01 04:13 재확인 llms-full.txt(520줄·67,443 B·SHA-256 dffbea502d9cdf5607df905dfbf83731775896f80a4789eb929b68e73f485f71) 모두 해당 문자열 0건이다. /playground/onthisday는 410이다. 추가 패치 없음 — 회귀 방지 검증만 실행한다.

**before**

*19:00 스냅샷 llms.txt (제거 전 기록)*

```text
151: ### 5. 놀이터 · 오락실 · 꽃말 · 타임캡슐 · 작명
155:   - 대표 URL: https://dpick.net/playground (15종: … 타임캡슐 /playground/onthisday …)
165: - **[타임캡슐 — 1년 전·10년 전 오늘의 기록 (17개 날짜별 페이지)](https://dpick.net/playground/onthisday)**
167:   - 대표 URL: https://dpick.net/playground/onthisday · 날짜별: https://dpick.net/playground/timecapsule/12-26 (17개 페이지: …)
```

**after**

*20:06 llms.txt / 2027-01-01 llms-full.txt 실측*

```text
llms.txt: 타임캡슐·onthisday·timecapsule 0건 (812줄 · 194,720 B · SHA-256 30ef6d6688739368aae194465f7cdf14a31139bb68c4c24a9f90b2af2a930844)
llms-full.txt: 0건 (520줄 · 67,443 B · SHA-256 dffbea502d9cdf5607df905dfbf83731775896f80a4789eb929b68e73f485f71)
GET /playground/onthisday -> 410
```

- **적용**: 추가 편집 없음. 아래 회귀 검증만 실행하고, llms 생성기가 noindex·410 페이지를 다시 나열하지 않는지 확인한다.
- **수용 기준**:
  - llms.txt·llms-full.txt에서 timecapsule/onthisday 검색 0건
  - /playground/onthisday·/playground/timecapsule/* 410 유지
  - sitemap.xml에 타임캡슐 URL 0건
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`llms.txt`

```bash
curl -s https://dpick.net/llms.txt | grep -c -i -E 'timecapsule|onthisday'
```
기대: `0`

`llms-full.txt`

```bash
curl -s https://dpick.net/llms-full.txt | grep -c -i -E 'timecapsule|onthisday'
```
기대: `0`

`허브 상태`

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/playground/onthisday
```
기대: `410`

---

### P0-03. /en/·/th/ 홈 footer-guides 링크 9개를 로컬라이즈 URL로 치환 + <main> 가이드 섹션 추가  `[P0 · open]`

- **원천**: I18N-P0-2
- **영향 파일**: /en/ 홈 템플릿 · /th/ 홈 템플릿 · /ja/·/zh/·/lo/·/km/·/fr/·/ru/·/vi/ 홈 템플릿(동일 규칙, 페이지 생성 후)
- **대상 URL**: https://dpick.net/en/ · https://dpick.net/th/
- **실측**: /en/ 홈 footer-guides 두 블록의 링크 9개(가이드 8 + 2027 코리아그랜드세일 1)가 전부 한국어 URL이다. 대응 /en/·/th/ 페이지 9개는 모두 200으로 존재한다. /en/ 홈 <main> 안 로컬라이즈 링크는 /en/contact 1개뿐이고, /th/ 홈은 0개다. /en/·/th/ 홈에는 mp-langbar도 없다(P2-18). 치환표의 9개 href를 /en/·/th/ 홈 footer에 적용하고, <main>에 Korea Living Guide 섹션(9개 카드 링크)을 추가한다. 같은 규칙을 P1-01의 로컬라이즈 서브템플릿 footer에도 그대로 쓴다.

**before**

*/en/ 홈 footer-guides (현재 — 9개 모두 한국어 URL)*

```html
<nav class="footer-guides" aria-label="DPick.net content and guide">
        <span class="fg-title">DPick.net content</span>
        <a href="/playground">Playground</a>
        <a href="/recipe">Recipe</a>
        <a href="/hobby">Hobby</a>
        <a href="/festival">Festival</a>
        <a href="/korea-grand-sale-2027">2027 Korea Grand Sale</a>
        <a href="/pickle">Pickle · Muse Invitations</a>
      </nav>

<nav class="footer-guides" aria-label="Overseas · Korean Life Guide">
        <span class="fg-title">Overseas · Korean Life Guide</span>
        <a href="/calc/living-cost">Monthly Living Expenses Calculator in Korea</a>
        <a href="/esim-korea">Korean eSIM comparison</a>
        <a href="/korea-transport">Incheon Airport to Seoul Transportation and Transportation Card</a>
        <a href="/korea-travel-insurance">Korean travel insurance</a>
        <a href="/start-korea">Korea First 90-Day Checklist</a>
        <a href="/incheon-airport-to-seoul">Incheon Airport → Seoul travel guide</a>
        <a href="/korea-shopping-tax-refund">Korea Shopping/Tax Refund</a>
        <a href="/korea-convenience-store-guide">Korean Convenience Store Guide</a>
      </nav>
```

*/th/ 홈 footer-guides (현재 — 9개 모두 한국어 URL)*

```html
<nav class="footer-guides" aria-label="เนื้อหา·คู่มือ DPick.net">
        <span class="fg-title">เนื้อหา DPick.net</span>
        <a href="/playground">สวนสนุก</a>
        <a href="/recipe">สูตร</a>
        <a href="/hobby">งานอดิเรก</a>
        <a href="/festival">เทศกาล</a>
        <a href="/korea-grand-sale-2027">Korea Grand Sale 2027</a>
        <a href="/pickle">คำเชิญ Pickle · Muse</a>
      </nav>

<nav class="footer-guides" aria-label="คู่มือต่างประเทศ·การใช้ชีวิตในเกาหลี">
        <span class="fg-title">คู่มือต่างประเทศ·การใช้ชีวิตในเกาหลี</span>
        <a href="/calc/living-cost">คำนวณค่าครองชีพหนึ่งเดือนในเกาหลี</a>
        <a href="/esim-korea">เปรียบเทียบ eSIM เกาหลี</a>
        <a href="/korea-transport">สนามบินอินชอน→โซล การเดินทาง·บัตรโดยสาร</a>
        <a href="/korea-travel-insurance">ประกันการเดินทางเกาหลี</a>
        <a href="/start-korea">รายการตรวจสอบ 90 วันแรกในเกาหลี</a>
        <a href="/incheon-airport-to-seoul">สนามบินอินชอน → คู่มือการเดินทางโซล</a>
        <a href="/korea-shopping-tax-refund">ช้อปปิ้งที่เกาหลี/ขอคืนภาษี</a>
        <a href="/korea-convenience-store-guide">คู่มือร้านสะดวกซื้อเกาหลี</a>
      </nav>
```

**after**

*/en/ 홈 footer-guides (치환 후)*

```html
<nav class="footer-guides" aria-label="DPick.net content and guide">
        <span class="fg-title">DPick.net content</span>
        <a href="/playground">Playground</a>
        <a href="/recipe">Recipe</a>
        <a href="/hobby">Hobby</a>
        <a href="/festival">Festival</a>
        <a href="/en/korea-grand-sale-2027">2027 Korea Grand Sale</a>
        <a href="/pickle">Pickle · Muse Invitations</a>
      </nav>

<nav class="footer-guides" aria-label="Overseas · Korean Life Guide">
        <span class="fg-title">Overseas · Korean Life Guide</span>
        <a href="/en/calc/living-cost">Monthly Living Expenses Calculator in Korea</a>
        <a href="/en/esim-korea">Korean eSIM comparison</a>
        <a href="/en/korea-transport">Incheon Airport to Seoul Transportation and Transportation Card</a>
        <a href="/en/korea-travel-insurance">Korean travel insurance</a>
        <a href="/en/start-korea">Korea First 90-Day Checklist</a>
        <a href="/en/incheon-airport-to-seoul">Incheon Airport → Seoul travel guide</a>
        <a href="/en/korea-shopping-tax-refund">Korea Shopping/Tax Refund</a>
        <a href="/en/korea-convenience-store-guide">Korean Convenience Store Guide</a>
      </nav>
```

*/th/ 홈 footer-guides (치환 후)*

```html
<nav class="footer-guides" aria-label="เนื้อหา·คู่มือ DPick.net">
        <span class="fg-title">เนื้อหา DPick.net</span>
        <a href="/playground">สวนสนุก</a>
        <a href="/recipe">สูตร</a>
        <a href="/hobby">งานอดิเรก</a>
        <a href="/festival">เทศกาล</a>
        <a href="/th/korea-grand-sale-2027">Korea Grand Sale 2027</a>
        <a href="/pickle">คำเชิญ Pickle · Muse</a>
      </nav>

<nav class="footer-guides" aria-label="คู่มือต่างประเทศ·การใช้ชีวิตในเกาหลี">
        <span class="fg-title">คู่มือต่างประเทศ·การใช้ชีวิตในเกาหลี</span>
        <a href="/th/calc/living-cost">คำนวณค่าครองชีพหนึ่งเดือนในเกาหลี</a>
        <a href="/th/esim-korea">เปรียบเทียบ eSIM เกาหลี</a>
        <a href="/th/korea-transport">สนามบินอินชอน→โซล การเดินทาง·บัตรโดยสาร</a>
        <a href="/th/korea-travel-insurance">ประกันการเดินทางเกาหลี</a>
        <a href="/th/start-korea">รายการตรวจสอบ 90 วันแรกในเกาหลี</a>
        <a href="/th/incheon-airport-to-seoul">สนามบินอินชอน → คู่มือการเดินทางโซล</a>
        <a href="/th/korea-shopping-tax-refund">ช้อปปิ้งที่เกาหลี/ขอคืนภาษี</a>
        <a href="/th/korea-convenience-store-guide">คู่มือร้านสะดวกซื้อเกาหลี</a>
      </nav>
```

*/en/ 홈 <main> 안에 추가할 가이드 섹션 (Quick Calculator 사이드 카드 앞 등)*

```html
<section class="home-guides" aria-labelledby="homeGuidesTitle">
  <div class="section-head"><h2 id="homeGuidesTitle">Korea Living Guide</h2></div>
  <div class="guide-grid">
    <a href="/en/calc/living-cost">Monthly Living Expenses Calculator in Korea</a>
    <a href="/en/esim-korea">Korean eSIM comparison</a>
    <a href="/en/korea-transport">Incheon Airport to Seoul Transportation and Transportation Card</a>
    <a href="/en/korea-travel-insurance">Korean travel insurance</a>
    <a href="/en/start-korea">Korea First 90-Day Checklist</a>
    <a href="/en/incheon-airport-to-seoul">Incheon Airport → Seoul travel guide</a>
    <a href="/en/korea-shopping-tax-refund">Korea Shopping/Tax Refund</a>
    <a href="/en/korea-convenience-store-guide">Korean Convenience Store Guide</a>
    <a href="/en/korea-grand-sale-2027">2027 Korea Grand Sale</a>
  </div>
</section>
```

*/th/ 홈 <main> 안에 추가할 가이드 섹션*

```html
<section class="home-guides" aria-labelledby="homeGuidesTitle">
  <div class="section-head"><h2 id="homeGuidesTitle">คู่มือการใช้ชีวิตในเกาหลี</h2></div>
  <div class="guide-grid">
    <a href="/th/calc/living-cost">คำนวณค่าครองชีพหนึ่งเดือนในเกาหลี</a>
    <a href="/th/esim-korea">เปรียบเทียบ eSIM เกาหลี</a>
    <a href="/th/korea-transport">สนามบินอินชอน→โซล การเดินทาง·บัตรโดยสาร</a>
    <a href="/th/korea-travel-insurance">ประกันการเดินทางเกาหลี</a>
    <a href="/th/start-korea">รายการตรวจสอบ 90 วันแรกในเกาหลี</a>
    <a href="/th/incheon-airport-to-seoul">สนามบินอินชอน → คู่มือการเดินทางโซล</a>
    <a href="/th/korea-shopping-tax-refund">ช้อปปิ้งที่เกาหลี/ขอคืนภาษี</a>
    <a href="/th/korea-convenience-store-guide">คู่มือร้านสะดวกซื้อเกาหลี</a>
    <a href="/th/korea-grand-sale-2027">Korea Grand Sale 2027</a>
  </div>
</section>
```

*href 치환표 9개 (en/th/ja 공통 규칙)*

```table
/calc/living-cost -> /en/calc/living-cost | /th/calc/living-cost
/esim-korea -> /en/esim-korea | /th/esim-korea
/korea-transport -> /en/korea-transport | /th/korea-transport
/korea-travel-insurance -> /en/korea-travel-insurance | /th/korea-travel-insurance
/start-korea -> /en/start-korea | /th/start-korea
/incheon-airport-to-seoul -> /en/incheon-airport-to-seoul | /th/incheon-airport-to-seoul
/korea-shopping-tax-refund -> /en/korea-shopping-tax-refund | /th/korea-shopping-tax-refund
/korea-convenience-store-guide -> /en/korea-convenience-store-guide | /th/korea-convenience-store-guide
/korea-grand-sale-2027 -> /en/korea-grand-sale-2027 | /th/korea-grand-sale-2027
```

- **적용**: /en/·/th/ 홈 템플릿의 footer-guides 두 nav 블록에서 아래 9개 href만 로컬라이즈 경로로 바꾼다(앵커 텍스트·순서 유지). 추가로 각 홈 <main>에 가이드 9링크 섹션을 넣는다(기존 카드/링크 컴포넌트 클래스 재사용, 새 CSS는 최소). ja·zh·lo·km·fr·ru·vi·mn 홈은 해당 언어 페이지가 생기기 전까지 한국어 URL을 유지한다(404 방지) — 페이지를 만들 때 P0-04의 4종과 함께 치환한다. /mn/ 홈의 ?lang=mn 링크 72개는 noindex 한국어 페이지로 가는 임시 링크다. mn 콘텐츠 생성 전까지는 유지하되, P0-04와 같은 방식으로 /mn/<slug>가 생기면 그 href로 바꾼다.
- **수용 기준**:
  - /en/·/th/ 홈 footer-guides에서 href="/esim-korea" 등 한국어 가이드 href 9개가 0건
  - /en/ 홈 <main> 안 로컬라이즈 링크 9개 이상(가이드 섹션), /th/ 홈도 9개 이상
  - 치환한 18개 URL 전부 HTTP 200 (9 en + 9 th)
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`/en/ 홈 한국어 가이드 href 잔존`

```bash
curl -s https://dpick.net/en/ | grep -c -E 'href="/(esim-korea|korea-transport|korea-travel-insurance|start-korea|incheon-airport-to-seoul|korea-shopping-tax-refund|korea-convenience-store-guide|korea-grand-sale-2027|calc/living-cost)"'
```
기대: `0`

`/th/ 홈 한국어 가이드 href 잔존`

```bash
curl -s https://dpick.net/th/ | grep -c -E 'href="/(esim-korea|korea-transport|korea-travel-insurance|start-korea|incheon-airport-to-seoul|korea-shopping-tax-refund|korea-convenience-store-guide|korea-grand-sale-2027|calc/living-cost)"'
```
기대: `0`

`치환한 URL 200 확인`

```bash
for p in /en/calc/living-cost /en/esim-korea /en/korea-transport /en/korea-travel-insurance /en/start-korea /en/incheon-airport-to-seoul /en/korea-shopping-tax-refund /en/korea-convenience-store-guide /en/korea-grand-sale-2027 /th/calc/living-cost /th/esim-korea /th/korea-transport /th/korea-travel-insurance /th/start-korea /th/incheon-airport-to-seoul /th/korea-shopping-tax-refund /th/korea-convenience-store-guide /th/korea-grand-sale-2027; do printf '%s ' $p; curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net$p; done
```
기대: `18줄 모두 200`

---

### P0-04. 8개 언어 콘텐츠 인벤토리 갭 — ja 가이드 9페이지 우선 생성 + hreflang·sitemap·langbar·홈링크 4종 동시 반영  `[P0 · open]`

- **원천**: I18N-P0-1
- **영향 파일**: ja 가이드 9페이지(신규) · /ja/ 홈 템플릿 · ko/en/th 가이드 9페이지 <head>·footer·mp-langbar · sitemap.xml
- **대상 URL**: https://dpick.net/ja/ · https://dpick.net/ja/esim-korea (신규 예시)
- **실측**: ja·zh·lo·km·fr·ru·vi·mn 8개 로케일은 사이트맵에 4 URL씩뿐이다(홈 1 + 피클 초대장 3). 번역된 가이드·계산기·아티클 0. 번역 원천(ko/en/th)이 완비된 9개 슬러그를 ja에 먼저 만든다: esim-korea, korea-transport, korea-travel-insurance, start-korea, incheon-airport-to-seoul, korea-convenience-store-guide, korea-shopping-tax-refund, korea-grand-sale-2027, calc/living-cost. 페이지를 추가할 때 아래 4종을 같은 배포에 반영하지 않으면 hreflang 상호참조가 깨진다. 다음 순서는 zh → vi. /es/·/id/ 신설 여부는 운영자 결정.

**before**

*현재 ja sitemap URL (4개)*

```text
https://dpick.net/ja/
https://dpick.net/ja/pickle/fcn9p2ht3qdn
https://dpick.net/ja/pickle/wnf8f434xm4n
https://dpick.net/ja/pickle/fztwtr6bv69n
```

*기존 ko/en/th 페이지 <head> hreflang (예: /en/esim-korea — ja 줄 없음)*

```html
<link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />
```

*기존 sitemap <url> 블록 (예: /esim-korea — ja xhtml:link 없음)*

```xml
<url>
    <loc>https://dpick.net/esim-korea</loc>
    <lastmod>2026-12-21</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea"/>
  </url>
```

*기존 mp-langbar (예: /en/esim-korea — ja 없음)*

```html
<nav class="mp-langbar" aria-label="Language"><a href="/esim-korea" hreflang="ko" lang="ko">한국어</a><a href="/th/esim-korea" hreflang="th" lang="th">ไทย</a><a href="/en/esim-korea" hreflang="en" lang="en" aria-current="page">English</a></nav>
```

**after**

*기존 3개 페이지 <head>에 추가할 1줄 (예: esim-korea)*

```html
<link rel="alternate" hreflang="ja" href="https://dpick.net/ja/esim-korea" />
```

*새 /ja/<slug> 페이지 <head> hreflang 블록 (예: esim-korea — 모든 slug 동일 패턴)*

```html
<link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea" />
<link rel="alternate" hreflang="ja" href="https://dpick.net/ja/esim-korea" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />
```

*기존 sitemap 블록에 추가할 xhtml:link 1줄*

```xml
<xhtml:link rel="alternate" hreflang="ja" href="https://dpick.net/ja/esim-korea"/>
```

*새 /ja/<slug> sitemap <url> 블록 (예: esim-korea)*

```xml
<url>
    <loc>https://dpick.net/ja/esim-korea</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="ja" href="https://dpick.net/ja/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea"/>
  </url>
```

*mp-langbar에 추가할 1줄*

```html
<a href="/ja/esim-korea" hreflang="ja" lang="ja">日本語</a>
```

*/ja/ 홈 footer-guides href 치환 규칙 (페이지 생성 후 9개)*

```text
/calc/living-cost -> /ja/calc/living-cost
/esim-korea -> /ja/esim-korea
/korea-transport -> /ja/korea-transport
/korea-travel-insurance -> /ja/korea-travel-insurance
/start-korea -> /ja/start-korea
/incheon-airport-to-seoul -> /ja/incheon-airport-to-seoul
/korea-shopping-tax-refund -> /ja/korea-shopping-tax-refund
/korea-convenience-store-guide -> /ja/korea-convenience-store-guide
/korea-grand-sale-2027 -> /ja/korea-grand-sale-2027
```

- **적용**: 1) 9개 슬러그를 ja로 번역해 /ja/<slug>로 생성한다(본문은 ko/en/th 원문과 사실·수치 동일, 화면 문구만 ja). 2) 유입이 큰 순서(esim-korea → korea-transport → living-cost → incheon-airport-to-seoul → korea-shopping-tax-refund → start-korea → korea-travel-insurance → korea-convenience-store-guide → korea-grand-sale-2027)로 배치한다. 3) 각 slug마다 ko/en/th 기존 페이지 <head>에 ja hreflang 1줄, sitemap의 ko/en/th/ja <url> 4블록에 ja xhtml:link, 3개 페이지 mp-langbar에 ja 앵커, /ja/ 홈 footer를 /ja/<slug>로 바꾼다. 4) zh·vi도 같은 절차로 반복한다.
- **수용 기준**:
  - sitemap.xml ja URL 4 -> 13 (/ja/ + pickle 3 + 가이드 9)
  - 9개 /ja/<slug> 전부 HTTP 200·index,follow·self-canonical·<html lang="ja">
  - ko/en/th/ja 각 페이지의 hreflang 4언어+x-default 상호참조 100%, 깨진 목적지 0
  - /ja/ 홈 <main>·footer에서 /ja/ 가이드 링크 9개 이상
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`ja sitemap URL 수`

```bash
curl -s https://dpick.net/sitemap.xml | grep -o '<loc>https://dpick.net/ja/[^<]*</loc>' | wc -l
```
기대: `13`

`ja 신규 페이지 상태`

```bash
for s in esim-korea korea-transport korea-travel-insurance start-korea incheon-airport-to-seoul korea-convenience-store-guide korea-shopping-tax-refund korea-grand-sale-2027 calc/living-cost; do printf '%s ' $s; curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/ja/$s; done
```
기대: `9줄 모두 200`

`상호참조(예: /esim-korea)`

```bash
curl -s https://dpick.net/esim-korea | grep -o 'hreflang="[a-z-]*" href="https://dpick.net/[^"]*esim-korea"' | sort -u
```
기대: `ko·th·en·ja·x-default 5줄`

---

### P1-01. 로컬라이즈 가이드·계산기·아티클 서브템플릿 footer 한국어 잔존 교체 + 아티클 breadcrumb·byline 라벨 번역  `[P1 · open]`

- **원천**: I18N-P1-1
- **영향 파일**: 가이드·계산기 서브템플릿 footer 파셜 · 아티클 서브템플릿 breadcrumb/byline 파셜 · 로케일 사전
- **대상 URL**: https://dpick.net/en/esim-korea · https://dpick.net/th/esim-korea · https://dpick.net/en/calc/living-cost · https://dpick.net/en/articles/osaka-amazing-pass-guide
- **실측**: /en/esim-korea·/th/esim-korea·/en/calc/living-cost·/en/start-korea 등 로컬라이즈 가이드·계산기 페이지의 <footer>가 한국어 footer-guides(147토큰)를 그대로 쓴다. /en/articles/osaka-amazing-pass-guide·/th/articles/osaka-amazing-pass-guide는 footer 175/182토큰 + <main> breadcrumb·byline 한국어 87/86토큰. 로컬라이즈 홈(/en/, /th/)은 footer까지 번역 렌더되므로, 서브템플릿만 로컬라이즈 홈과 같은 footer 파셜로 바꾼다.

**before**

*/en/esim-korea 현재 footer-guides (한국어)*

```html
<nav class="footer-guides" aria-label="디픽넷 콘텐츠">
        <span class="fg-title">디픽넷 콘텐츠</span>
        <a href="/playground">놀이터</a>
        <a href="/recipe">레시피</a>
        <a href="/hobby">취미</a>
        <a href="/festival">축제</a>
        <a href="/korea-grand-sale-2027">2027 코리아그랜드세일</a>
        <a href="/pickle">피클·뮤즈 초대장</a>
      </nav>

<nav class="footer-guides" aria-label="해외·한국생활 가이드">
        <span class="fg-title">해외·한국생활 가이드</span>
        <a href="/calc/living-cost">한국 한 달 생활비 계산</a>
        <a href="/esim-korea">한국 eSIM 비교</a>
        <a href="/korea-transport">인천공항→서울 교통·교통카드</a>
        <a href="/korea-travel-insurance">한국 여행자보험</a>
        <a href="/start-korea">한국 첫 90일 체크리스트</a>
        <a href="/incheon-airport-to-seoul">인천공항→서울 이동 가이드</a>
        <a href="/korea-shopping-tax-refund">한국 쇼핑·택스리펀드</a>
        <a href="/korea-convenience-store-guide">한국 편의점 가이드</a>
      </nav>
```

*/en/articles/osaka-amazing-pass-guide 현재 breadcrumb (한국어)*

```html
<nav class="art-breadcrumb" aria-label="위치">
        <a href="/">디픽넷 홈</a><span aria-hidden="true">›</span><a href="/original">디픽매거진</a><span aria-hidden="true">›</span><span aria-current="page">Travel</span>
      </nav>
```

**after**

*/en/esim-korea footer-guides (로컬라이즈 홈과 같은 영어 파셜 — /en/<slug> URL)*

```html
<nav class="footer-guides" aria-label="DPick.net content and guide">
        <span class="fg-title">DPick.net content</span>
        <a href="/playground">Playground</a>
        <a href="/recipe">Recipe</a>
        <a href="/hobby">Hobby</a>
        <a href="/festival">Festival</a>
        <a href="/en/korea-grand-sale-2027">2027 Korea Grand Sale</a>
        <a href="/pickle">Pickle · Muse Invitations</a>
      </nav>

<nav class="footer-guides" aria-label="Overseas · Korean Life Guide">
        <span class="fg-title">Overseas · Korean Life Guide</span>
        <a href="/en/calc/living-cost">Monthly Living Expenses Calculator in Korea</a>
        <a href="/en/esim-korea">Korean eSIM comparison</a>
        <a href="/en/korea-transport">Incheon Airport to Seoul Transportation and Transportation Card</a>
        <a href="/en/korea-travel-insurance">Korean travel insurance</a>
        <a href="/en/start-korea">Korea First 90-Day Checklist</a>
        <a href="/en/incheon-airport-to-seoul">Incheon Airport → Seoul travel guide</a>
        <a href="/en/korea-shopping-tax-refund">Korea Shopping/Tax Refund</a>
        <a href="/en/korea-convenience-store-guide">Korean Convenience Store Guide</a>
      </nav>
```

*아티클 breadcrumb (영어 라벨)*

```html
<nav class="art-breadcrumb" aria-label="Location">
        <a href="/en/">DPick home</a><span aria-hidden="true">›</span><a href="/original">DPick Magazine</a><span aria-hidden="true">›</span><span aria-current="page">{카테고리}</span>
      </nav>
```

*템플릿 라벨 로케일 사전 키(관측된 한국어 라벨 -> en 제안)*

```table
디픽넷 홈 -> DPick home
디픽매거진 -> DPick Magazine
디픽매거진 · 에디터 직접 작성 -> DPick Magazine · Staff-written
에디터 직접 작성 -> Written by DPick editors
{Y}년 {M}월 {D}일 HH:MM -> {Mon} {D}, {Y} HH:MM
{N}분 읽기 -> {N} min read
공유 -> Share
AI 생성 연출 이미지이며 실제 상품·시설과 다를 수 있습니다 -> AI-generated illustrative image; may differ from the actual product or place.
핵심 요약 -> Key summary
핵심 포인트 -> Key points
다른 디픽매거진 -> More from DPick Magazine
전체 보기 -> View all
생활꿀팁 글 더 보기 -> More life tips
디픽넷 홈으로 돌아가기 -> Back to DPick home
디픽매거진 더 보기 -> More from DPick Magazine
```

- **적용**: 가이드·계산기·아티클 서브템플릿의 공통 한국어 footer 파셜을 로컬라이즈 홈 footer 파셜로 교체한다(en은 /en/<slug>, th는 /th/<slug> href로 — P0-03 치환표와 동일). 아티클 템플릿의 breadcrumb 라벨 3개와 byline·읽기시간·공유·이미지 고지 등 UI 라벨을 로케일 사전 키로 등록한다. 본문 데이터(orig-action-note·cp-dyn-note·관련 기사 카드 요약)는 articles.json 원문에서 나오는 값이라 템플릿 범위 밖이다 — 다국어 아티클 데이터에 함께 번역하거나 그대로 둔다.
- **수용 기준**:
  - /en/esim-korea·/th/esim-korea·/en/calc/living-cost footer-guides에서 한국어 href·라벨 0건, 로컬라이즈 홈과 같은 영어/태국어 footer
  - /en/articles/osaka-amazing-pass-guide <main> 템플릿 라벨 한국어 0건(본문 데이터 제외), breadcrumb = DPick home › DPick Magazine › {카테고리}
  - 로컬라이즈 가이드/아티클 표본에서 <footer> 한국어 토큰 0
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`영어 가이드 footer 한국어 href`

```bash
curl -s https://dpick.net/en/esim-korea | grep -c 'href="/esim-korea"'
```
기대: `0`

`영어 가이드 footer 영어 라벨`

```bash
curl -s https://dpick.net/en/esim-korea | grep -c 'DPick.net content'
```
기대: `1`

`아티클 breadcrumb 영어 라벨`

```bash
curl -s https://dpick.net/en/articles/osaka-amazing-pass-guide | grep -o 'art-breadcrumb[^>]*>.*</nav>' | head -1
```
기대: `DPick home · DPick Magazine 라벨`

---

### P1-02. 정책 5쌍 hreflang 추가 — HTML 3줄 + sitemap xhtml:link 3줄 (about·contact·privacy·terms·copyright)  `[P1 · open]`

- **원천**: I18N-P1-2
- **영향 파일**: 정책 페이지 10개 템플릿 <head> · sitemap.xml 정책 10개 <url> 블록
- **대상 URL**: https://dpick.net/about · https://dpick.net/en/about · https://dpick.net/contact · https://dpick.net/privacy · https://dpick.net/terms · https://dpick.net/copyright
- **실측**: 5쌍 10페이지 모두 200·index,follow·self-canonical인데 hreflang 0개, sitemap xhtml:link 0개다. /about <-> /en/about, /contact <-> /en/contact, /privacy <-> /en/privacy, /terms <-> /en/terms, /copyright <-> /en/copyright. 두 페이지 각각의 <link rel="canonical"> 바로 뒤에 같은 3줄(ko·en·x-default)을 넣고, sitemap의 두 <url> 블록에도 같은 3줄을 넣는다.

**before**

*/about <head> 현재 (canonical 뒤 hreflang 없음)*

```html
<link rel="canonical" href="https://dpick.net/about" />
```

*sitemap.xml /about 블록 현재 (xhtml:link 없음)*

```xml
<url>
    <loc>https://dpick.net/about</loc>
    <lastmod>2026-12-25</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.4</priority>
  </url>
```

**after**

*/about·/en/about <head> 공통으로 넣을 3줄 (예: about — slug만 치환)*

```html
<link rel="alternate" hreflang="ko" href="https://dpick.net/about" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/about" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/about" />
```

*/about <head> 전체 (canonical + 3줄)*

```html
<link rel="canonical" href="https://dpick.net/about" />

<link rel="alternate" hreflang="ko" href="https://dpick.net/about" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/about" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/about" />
```

*sitemap.xml /about·/en/about 블록에 넣을 3줄*

```xml
<xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/about"/>
<xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/about"/>
<xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/about"/>
```

*sitemap.xml /about 블록 전체 (적용 후)*

```xml
<url>
    <loc>https://dpick.net/about</loc>
    <lastmod>2026-12-25</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.4</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/about"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/about"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/about"/>
  </url>
```

- **적용**: 5개 slug 각각에 대해 ko 페이지·en 페이지 <head>의 canonical 바로 뒤에 위 3줄을(같은 URL 세트) 넣고, sitemap의 ko·en <url> 두 블록에도 같은 3줄을 넣는다. about 예시의 about을 contact·privacy·terms·copyright로 치환하면 된다. hreflang URL은 전부 절대 URL·https·비트레일링.
- **수용 기준**:
  - 정책 10페이지 HTML hreflang=3줄(ko·en·x-default), 자기참조 포함
  - sitemap.xml 정책 10개 <url> 블록 각각 xhtml:link 3줄
  - hreflang 목적지 10개 URL 전부 200
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`정책 페이지 hreflang 수 (예: /about)`

```bash
curl -s https://dpick.net/about | grep -c 'rel="alternate" hreflang='
```
기대: `3`

`정책 10페이지 hreflang 3 확인`

```bash
for p in /about /en/about /contact /en/contact /privacy /en/privacy /terms /en/terms /copyright /en/copyright; do printf '%s ' $p; curl -s https://dpick.net$p | grep -c 'rel="alternate" hreflang='; done
```
기대: `10줄 모두 3`

`sitemap 정책 xhtml:link 30개`

```bash
curl -s https://dpick.net/sitemap.xml | grep -c 'xhtml:link.*href="https://dpick.net/\(en/\)\?\(about\|contact\|privacy\|terms\|copyright\)"'
```
기대: `30`

---

### P1-03. 놀이터 게임 12종 + /arcade HTML에 hreflang 2줄 삽입, /en/korean-name-generator는 sitemap에 xhtml:link 2줄 추가  `[P1 · open]`

- **원천**: I18N-P1-3
- **영향 파일**: 놀이터 게임 템플릿 <head>(공통 파셜) · /arcade <head> · sitemap.xml /en/korean-name-generator 블록
- **대상 URL**: https://dpick.net/playground/maze-escape · https://dpick.net/arcade · https://dpick.net/en/korean-name-generator
- **실측**: 사이트맵↔HTML hreflang 불일치 14건. 13건은 /playground/maze-escape·picture-puzzle·evo-2048·sudoku·levelup-2048·dino-2048·gem-2048·money-2048·rotc-2048·water-sort·minesweeper·tile-match·/arcade의 HTML에 hreflang이 0개인데 sitemap에는 ko+x-default 2줄이 있음. 나머지 1건은 /en/korean-name-generator가 HTML에 en+x-default 2줄이 있는데 sitemap 블록에는 0줄. 다른 놀이터 15개(/playground/fortune 등)와 같은 2줄을 HTML에 넣고(권장), /en/korean-name-generator는 sitemap에 2줄을 넣는다. 놀이터 게임 공통 head 파셜로 통일해 신규 게임 재발을 막는다.

**before**

*/playground/maze-escape <head> 현재 (canonical 뒤 hreflang 0)*

```html
<link rel="canonical" href="https://dpick.net/playground/maze-escape">
```

*sitemap /en/korean-name-generator 블록 현재 (xhtml:link 없음)*

```xml
<url>
    <loc>https://dpick.net/en/korean-name-generator</loc>
    <lastmod>2026-12-24</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
```

**after**

*/playground/maze-escape <head> (적용 후 — 각 URL 기준)*

```html
<link rel="canonical" href="https://dpick.net/playground/maze-escape">

<link rel="alternate" hreflang="ko" href="https://dpick.net/playground/maze-escape" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/playground/maze-escape" />
```

*/en/korean-name-generator sitemap 블록 (적용 후)*

```xml
<url>
    <loc>https://dpick.net/en/korean-name-generator</loc>
    <lastmod>2026-12-24</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/korean-name-generator"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/en/korean-name-generator"/>
  </url>
```

*대상 13개 URL*

```list
https://dpick.net/playground/maze-escape
https://dpick.net/playground/picture-puzzle
https://dpick.net/playground/evo-2048
https://dpick.net/playground/sudoku
https://dpick.net/playground/levelup-2048
https://dpick.net/playground/dino-2048
https://dpick.net/playground/gem-2048
https://dpick.net/playground/money-2048
https://dpick.net/playground/rotc-2048
https://dpick.net/playground/water-sort
https://dpick.net/playground/minesweeper
https://dpick.net/playground/tile-match
https://dpick.net/arcade
```

- **적용**: 놀이터 게임 공통 head 파셜의 canonical 바로 뒤에 자기 URL 기준 ko·x-default 2줄을 넣는다(13개 URL 전부). /en/korean-name-generator sitemap 블록에는 en·x-default 2줄(둘 다 같은 URL)을 넣는다. 대안으로 놀이터 13개 sitemap의 xhtml:link를 삭제해도 되지만, 다른 놀이터 15개와 같은 HTML 2줄 삽입을 권장한다.
- **수용 기준**:
  - 13개 URL HTML hreflang=2줄(ko·x-default, 자기참조)
  - /en/korean-name-generator sitemap xhtml:link=2줄(en·x-default)
  - 사이트맵↔HTML hreflang 불일치 0건(14 -> 0)
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`놀이터 12곳+arcade hreflang 수`

```bash
for p in /playground/maze-escape /playground/picture-puzzle /playground/evo-2048 /playground/sudoku /playground/levelup-2048 /playground/dino-2048 /playground/gem-2048 /playground/money-2048 /playground/rotc-2048 /playground/water-sort /playground/minesweeper /playground/tile-match /arcade; do printf '%s ' $p; curl -s https://dpick.net$p | grep -c 'rel="alternate" hreflang='; done
```
기대: `13줄 모두 2`

`korean-name-generator sitemap 2줄`

```bash
curl -s https://dpick.net/sitemap.xml | grep -A8 '<loc>https://dpick.net/en/korean-name-generator</loc>' | grep -c 'xhtml:link'
```
기대: `2`

---

### P1-04. 비한국어 title>60자 91건·description>160자 68건·말줄임(…) 10건 정리 + 브랜드 접미 혼재 33건 통일  `[P1 · open]`

- **원천**: I18N-P1-4 · I18N-P2-1
- **영향 파일**: 다국어 홈 10개 <title>·<meta description> · en/th 가이드 18·아티클 14 <title>·description · en/calc/* 41 <title>·description · en/korean-name-generator <title>
- **대상 URL**: https://dpick.net/en/ · https://dpick.net/fr/ · https://dpick.net/en/calc/freelance-hourly-rate · https://dpick.net/en/articles/korea-housing-acquisition-tax-calculator
- **실측**: 비한국어 118 URL(annot_crawl 167건 중) 실측: title>60자 91(최대 125), description>160자 68(최대 482), description이 잘려 …로 끝나는 URL 10건. title이 한국어 접미 | 디픽넷으로 끝나는 비한국어 URL 33건(가이드 9×2 + 아티클 7×2 + korean-name-generator 1). en/calc 41개는 전부(41/41) title 60자 초과·desc 160자 초과다. title은 브랜드 접미 포함 60자 이하, description은 155자 이하 완결 문장, … 금지. 브랜드 접미는 라틴권·th | DPick.net, ja·zh | DPick, pickle 초안은 접미 없음 유지로 통일한다.

**before**

*실측 재작성 예시 7건 (현재 -> 제안, 길이 검증됨)*

```table
/en/ 홈 [en]
  before title (110): DPick.net — Today's Issues · Hot Deals · Today's Shopping Ranking 100 · DPick Magazine · Financial Calculators
  after  title (60): DPick.net — Today's Issues, Hot Deals & Shopping Ranking 100
  before desc (386): DPick.net is a curated community hub that gathers popular community posts, tips and life hacks, travel and food, economy and IT news, real-time hot deals, and Today's Shopping Ranking 100 (top 100 popular products from Coupang, Gmarket, E-Mart Mall, Lotte On, Himart, YES24 and iHerb) in one place — plus DPick Magazine and 26 financial and lifestyle calculators you can use right away.
  after  desc (149): DPick.net: popular community posts, life tips, hot deals, today's Shopping Ranking 100, DPick Magazine and 26 free financial & lifestyle calculators.

/en/calc/freelance-hourly-rate [en]
  before title (125): Freelance Hourly Rate & Annual Income Calculator (2026 & 2027 US) — Self-Employment Tax, Expenses & Take-Home Pay | DPick.net
  after  title (56): Freelance Hourly Rate Calculator (2026–2027) | DPick.net
  before desc (251): Free freelance hourly rate calculator for 2026 and 2027: enter your target take-home pay, business expenses, health insurance, the 15.3% self-employment tax, and federal and state tax to get your minimum and recommended hourly, day, and project rates.
  after  desc (149): Set your target take-home pay, expenses, health insurance and 15.3% self-employment tax to get minimum and recommended hourly, day and project rates.

/en/calc/qbi-deduction-section-199a [en]
  before title (124): Section 199A QBI Deduction Calculator (2026–2027) — 20% Pass-Through Deduction, SSTB Phase-Out, W-2 Wages & UBIA | DPick.net
  after  title (59): Section 199A QBI Deduction Calculator 2026–2027 | DPick.net
  before desc (259): Calculate the Section 199A qualified business income deduction for 2026 and 2027: threshold and phase-in range by filing status, SSTB vs non-SSTB, applicable percentage, 50% W-2 wage / 25% + 2.5% UBIA limit, 20% overall cap and the §199A(i) minimum deduction.
  after  desc (147): Calculate your 2026–2027 Section 199A qualified business income deduction: thresholds, phase-in range, SSTB rules, W-2 wage/UBIA limit and 20% cap.

/en/articles/korea-housing-acquisition-tax-calculator [en]
  before title (84): Korea Housing Acquisition Tax Calculator: 2026 Rates & First-Time Buyer Relief | 디픽넷
  after  title (57): Korea Housing Acquisition Tax Calculator 2026 | DPick.net
  before desc (154): 2026 Korea acquisition tax brackets (1% up to 600M KRW, sliding rate to 900M, 3% above), local education tax, rural surtax over 85㎡, and first-time buyer…
  after  desc (155): 2026 Korea acquisition tax brackets (1% up to KRW 600M, sliding to 900M, 3% above), local education tax, rural surtax over 85㎡ and first-time buyer relief.

/fr/ 홈 [fr]
  before title (117): DPick.net — Actualités du jour · Bonnes affaires · Classement shopping 100 · DPick Magazine · Calculateurs financiers
  after  title (52): DPick.net — Actus du jour, bons plans & shopping 100
  before desc (482): DPick.net est une plateforme de curation communautaire qui réunit au même endroit les posts populaires de la communauté, astuces et conseils du quotidien, voyage et gastronomie, actualités économiques et IT, offres spéciales en temps réel et le Classement des achats du jour 100 (top 100 des produits populaires de Coupang, Gmarket, E-Mart Mall, Lotte On, Himart, YES24 et iHerb), avec DPick Magazine et 26 calculateurs financiers et de la vie quotidienne utilisables immédiatement.
  after  desc (): -
```

**after**

*일괄 치환 규칙 (en/calc 40개)*

```text
접미 | DPick.net를 떼고, 제목 안 (2026…) 또는 (2026 & 2027…) 괄호가 닫힌 뒤의 부제( — … )를 삭제한 뒤 " | DPick.net"을 다시 붙인다.
예: "Freelance Hourly Rate & Annual Income Calculator (2026 & 2027 US) — Self-Employment Tax, Expenses & Take-Home Pay | DPick.net"(125) -> "Freelance Hourly Rate Calculator (2026–2027) | DPick.net"(56)
주의: 부제만 떼면 60자 이하가 되는 제목은 41개 중 6개뿐이다. 나머지는 핵심 키워드+연도로 본문을 다시 쓴다(본문 50자 이내, 예: "Section 199A QBI Deduction Calculator 2026–2027 | DPick.net" 59).
description이 …로 잘린 10건은 잘린 문장을 버리고 사실·수치를 유지한 완결 문장(<=155자)으로 다시 쓴다(아래 URL 목록).
```

*…로 잘린 description 10건 (annot_crawl 실측)*

```list
https://dpick.net/th/articles/korea-housing-acquisition-tax-calculator
https://dpick.net/en/articles/korea-housing-acquisition-tax-calculator
https://dpick.net/th/articles/korea-severance-pay-minimum-wage-calculator
https://dpick.net/en/articles/bangkok-hotel-chaophraya-dinner-cruise
https://dpick.net/th/articles/korea-online-shopping-foreigner-checklist
https://dpick.net/en/articles/korea-online-shopping-foreigner-checklist
https://dpick.net/th/articles/bangkok-trip-checklist-hotel-cruise-esim
https://dpick.net/en/articles/bangkok-trip-checklist-hotel-cruise-esim
https://dpick.net/th/articles/korea-net-salary-severance-calculator-2026
https://dpick.net/en/articles/korea-net-salary-severance-calculator-2026
```

*한국어 접미 | 디픽넷 33건*

```list
https://dpick.net/en/korean-name-generator
https://dpick.net/th/esim-korea
https://dpick.net/en/esim-korea
https://dpick.net/th/korea-transport
https://dpick.net/en/korea-transport
https://dpick.net/th/korea-travel-insurance
https://dpick.net/en/korea-travel-insurance
https://dpick.net/th/calc/living-cost
https://dpick.net/en/calc/living-cost
https://dpick.net/th/start-korea
https://dpick.net/en/start-korea
https://dpick.net/th/incheon-airport-to-seoul
https://dpick.net/en/incheon-airport-to-seoul
https://dpick.net/th/korea-convenience-store-guide
https://dpick.net/en/korea-convenience-store-guide
https://dpick.net/th/korea-shopping-tax-refund
https://dpick.net/en/korea-shopping-tax-refund
https://dpick.net/th/korea-grand-sale-2027
https://dpick.net/en/korea-grand-sale-2027
https://dpick.net/th/articles/korea-housing-acquisition-tax-calculator
https://dpick.net/en/articles/korea-housing-acquisition-tax-calculator
https://dpick.net/th/articles/korea-severance-pay-minimum-wage-calculator
https://dpick.net/en/articles/korea-severance-pay-minimum-wage-calculator
https://dpick.net/th/articles/osaka-amazing-pass-guide
https://dpick.net/en/articles/osaka-amazing-pass-guide
https://dpick.net/th/articles/bangkok-hotel-chaophraya-dinner-cruise
https://dpick.net/en/articles/bangkok-hotel-chaophraya-dinner-cruise
https://dpick.net/th/articles/korea-online-shopping-foreigner-checklist
https://dpick.net/en/articles/korea-online-shopping-foreigner-checklist
https://dpick.net/th/articles/bangkok-trip-checklist-hotel-cruise-esim
https://dpick.net/en/articles/bangkok-trip-checklist-hotel-cruise-esim
https://dpick.net/th/articles/korea-net-salary-severance-calculator-2026
https://dpick.net/en/articles/korea-net-salary-severance-calculator-2026
```

- **적용**: title/description 원문이 있는 기사·계산기 데이터(다국어 데이터 파일·메타 소스)에서 고친다. 한 번에 바꾸지 말고 화면 그룹별로: (1) en/th 가이드·아티클·korean-name-generator의 접미 | 디픽넷 -> | DPick.net, (2) 10개 언어 홈 title/desc, (3) en/calc 41개 title/desc, (4) …로 잘린 10건. 치환 후 아래 검증 명령으로 60/155 초과가 0이 될 때까지 반복한다. ko 기사 제목(seoTitle) 패치는 기존 dpick-seo-meta-length-patch-20261231.json 담당이라 겹치지 않는다.
- **수용 기준**:
  - 비한국어 URL title 렌더 길이 <=60자, description <=155자, … 끝맺음 0건
  - 비한국어 URL의 | 디픽넷 접미 0건 (라틴권·th | DPick.net, ja·zh | DPick)
  - en/calc 41개 전부 <=60자·<=155자
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`다국어 페이지 title/desc 길이 스캔(예: 표본 — HTML 엔티티 디코딩 후 길이)`

```bash
for p in /en/ /fr/ /en/calc/freelance-hourly-rate /en/calc/qbi-deduction-section-199a /en/articles/korea-housing-acquisition-tax-calculator; do curl -s https://dpick.net$p -o /tmp/pg.html; python3 - "$p" <<'PY'
import sys,re,html
p=sys.argv[1]; t=open('/tmp/pg.html',encoding='utf-8').read()
ti=html.unescape(re.search(r'<title>(.*?)</title>',t,re.S).group(1)); d=html.unescape(re.search(r'<meta name="description" content="([^"]*)"',t).group(1))
print(p, 'title', len(ti), 'desc', len(d))
PY
done
```
기대: `각 title<=60, desc<=155`

`…로 끝나는 desc 0건(표본)`

```bash
curl -s https://dpick.net/en/articles/korea-housing-acquisition-tax-calculator | grep -o '<meta name="description" content="[^"]*' | grep -c '…'
```
기대: `0`

`| 디픽넷 접미 0건(비한국어 표본)`

```bash
c=0; for p in /en/esim-korea /th/esim-korea /en/articles/osaka-amazing-pass-guide /en/korean-name-generator; do n=$(curl -s https://dpick.net$p | grep -o '<title>[^<]*' | grep -c '디픽넷'); c=$((c+n)); done; echo $c
```
기대: `0`

---

### P1-05. /en/calc 200·indexable 영어 계산기 허브 신설 + /en/ 홈 계산기 링크 연결  `[P1 · open]`

- **원천**: I18N-P1-5
- **영향 파일**: /en/calc 신규 라우트·템플릿 · _worker.js 라우팅(/en/calc 301 규칙 제거) · /en/ 홈 템플릿 · sitemap.xml
- **대상 URL**: https://dpick.net/en/calc · https://dpick.net/en/
- **실측**: /en/calc -> 301 -> https://dpick.net/calc?lang=en(200·html lang=ko·title 한국어·robots noindex,follow·canonical https://dpick.net/calc). 영어 전용 계산기 40개는 /en/calc/*로 200·index·self-canonical이고 /calc 페이지 안 en-hub 섹션에 40개 링크가 SSR로 있지만, /en/ 홈에서 /en/calc로 가는 링크는 0개이고 /en/ 홈 footer-calcs의 계산기 링크 21개는 전부 한국어 /calc/*다. /calc의 en-hub 마크업(7카테고리·40카드, id="calcEnTools")을 그대로 재사용해 /en/calc를 영어 크롬의 200 페이지로 낸다.

**before**

*GET /en/calc 현재*

```http
HTTP/1.1 301 Moved Permanently
location: https://dpick.net/calc?lang=en
```

*/en/ 홈 Quick Calculator "View All" 링크 현재*

```html
<a class="side-more" data-tab="calc" href="/calc">View All<svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
```

**after**

*/en/calc <head> (신규 — title 45자, desc 145자)*

```html
<html lang="en">
<title>Financial &amp; Life Calculators (41) | DPick.net</title>
<meta name="description" content="Free 2026–2027 calculators: 40 US tax, retirement, savings and loan tools plus a Korea living-cost guide. No sign-up; calculated in your browser." />
<meta name="robots" content="index, follow, max-image-preview:large" />
<link rel="canonical" href="https://dpick.net/en/calc" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/calc" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/en/calc" />
```

*/en/calc 본문 — /calc의 en-hub 섹션 재사용 + living-cost 카드 1개 추가(총 41)*

```html
<h1>Financial &amp; Life Calculators</h1>
<section class="calc-seo-sec en-hub" id="calcEnTools" aria-label="English calculators" lang="en">
  <!-- /calc 페이지의 en-hub 마크업 그대로: nav.en-hub-cats(7) + div.en-hub-group(7) + a.en-hub-card(40) -->
  <a class="en-hub-card" href="/en/calc/living-cost" hreflang="en" data-en-slug="living-cost"><strong class="en-hub-name">Cost of Living in Korea 2026 — Monthly Budget &amp; Remittance</strong><span class="en-hub-desc">Minimum wage, social insurance, utilities, rent and remittance — what is left from your paycheck in Korea (official data, Dec 2026).</span></a>
</section>
```

*/en/calc JSON-LD (CollectionPage + ItemList 41 + BreadcrumbList)*

```json
{"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "@id": "https://dpick.net/en/calc#page", "url": "https://dpick.net/en/calc", "name": "Financial & Life Calculators (41) | DPick.net", "inLanguage": "en-US", "dateModified": "2027-01-01T00:00:00+09:00"}, {"@type": "ItemList", "@id": "https://dpick.net/en/calc#list", "numberOfItems": 41, "itemListOrder": "https://schema.org/ItemListOrderAscending"}, {"@type": "BreadcrumbList", "@id": "https://dpick.net/en/calc#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://dpick.net/en/"}, {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://dpick.net/en/calc"}]}]}
```

*sitemap.xml에 추가할 /en/calc <url> 블록*

```xml
<url>
    <loc>https://dpick.net/en/calc</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/calc"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/en/calc"/>
  </url>
```

*/en/ 홈 Quick Calculator "View All" 링크 (적용 후)*

```html
<a class="side-more" data-tab="calc" href="/en/calc">View All<svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
```

*/en/ 홈 footer-calcs에 추가할 1줄*

```html
<li><a href="/en/calc">US Tax &amp; Retirement Calculators (40)</a></li>
```

- **적용**: /en/calc 라우트를 만들어 301 규칙보다 먼저 200으로 서빙한다. 문서는 영어 크롬(<html lang="en">)·위 head·h1·en-hub 40카드 + living-cost 카드 1개. 영어 계산기 40개(/en/calc/*)는 그대로 두고, /en/ 홈의 Quick Calculator View All과 footer-calcs에 /en/calc 링크를 넣는다. /en/ 홈의 /calc/living-cost는 P0-03에서 이미 /en/calc/living-cost로 바뀐다. 나머지 한국어 계산기 링크(20개)는 영어 대응이 없으므로 유지하거나 /calc?lang=en으로 둔다. sitemap에 /en/calc 블록을 추가한다.
- **수용 기준**:
  - GET /en/calc -> 200 (301 아님), <html lang="en">, robots index,follow, self-canonical https://dpick.net/en/calc, hreflang en+x-default
  - /en/calc에 /en/calc/* 링크 41개(living-cost 포함)와 title<=60·desc<=155
  - sitemap.xml에 /en/calc 1건 + xhtml:link 2줄
  - /en/ 홈에서 /en/calc 링크 1개 이상
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`/en/calc 상태·헤더`

```bash
curl -sI https://dpick.net/en/calc | grep -iE '^HTTP|^location'; curl -s https://dpick.net/en/calc | grep -E '<html|canonical|name="robots"' | head -4
```
기대: `200, lang=en, index, self-canonical`

`영어 계산기 링크 수`

```bash
curl -s https://dpick.net/en/calc | grep -o 'href="/en/calc/[a-z0-9-]*"' | sort -u | wc -l
```
기대: `41`

`sitemap 등재`

```bash
curl -s https://dpick.net/sitemap.xml | grep -c '<loc>https://dpick.net/en/calc</loc>'
```
기대: `1`

---

### P1-06. llms.txt 영문 계산기 수 32->40 정정, llms-full 영문 계산기 32->40 + 누락 18개 링크 추가  `[P1 · open]`

- **원천**: AI-L3
- **영향 파일**: llms.txt (빌드 산출물) · llms-full.txt (빌드 산출물) · llms.txt·llms-full.txt 생성기(빌드 스크립트)
- **대상 URL**: https://dpick.net/llms.txt · https://dpick.net/llms-full.txt
- **실측**: llms.txt 145행은 "(32 tools)"·"(영문 전용 32종)", 147행은 "전체 32종 목록"인데 같은 파일 269행 섹션에는 40개가 링크되어 있다(내부 모순). llms-full.txt 104행 머리글은 "32종", 링크는 22개뿐이라 18개가 빠졌다. 20:06 기준 /en/calc/*는 41개(영문 전용 US 40 + en/calc/living-cost)다.

**before**

*llms.txt 145·147행*

```text
- **[English calculators — US tax, retirement, savings & loan calculators (32 tools, 2026–2027)](https://dpick.net/calc?lang=en)** (영문 전용 32종)
  - 대표 URL: https://dpick.net/en/calc/1099-self-employment-tax · https://dpick.net/en/calc/paycheck-take-home · https://dpick.net/en/calc/roth-ira-vs-401k · https://dpick.net/en/calc/high-yield-savings-apy · https://dpick.net/en/calc/mortgage-affordability — 전체 32종 목록은 이 파일 아래 English calculators 섹션 · llms-full.txt · 허브(/calc?lang=en) 카테고리(Tax · Paycheck & Freelance · Retirement · Savings & Investing · Loans & Debt · Home & Mortgage)
```

*llms-full.txt 104행 + English 섹션 22개(27~48번)*

```text
### English calculators (US · 2026–2027 · English-only · 32종) — 허브: https://dpick.net/calc?lang=en
```

**after**

*llms.txt 145행 (적용 후)*

```text
- **[English calculators — US tax, retirement, savings & loan calculators (40 tools, 2026–2027)](https://dpick.net/en/calc)** (영문 전용 40종)
```

*llms.txt 147행 (적용 후)*

```text
  - 대표 URL: https://dpick.net/en/calc/1099-self-employment-tax · https://dpick.net/en/calc/paycheck-take-home · https://dpick.net/en/calc/roth-ira-vs-401k · https://dpick.net/en/calc/high-yield-savings-apy · https://dpick.net/en/calc/mortgage-affordability — 전체 40종 목록은 이 파일 아래 English calculators 섹션 · llms-full.txt · 허브(/en/calc) 카테고리(Tax · Paycheck & Freelance · Retirement · Savings & Investing · Loans & Debt · Home & Mortgage · Insurance)
```

*llms-full.txt 104행 (적용 후)*

```text
### English calculators (US · 2026–2027 · English-only · 40종) — 허브: https://dpick.net/en/calc
```

*llms-full.txt English 섹션 끝(48번 뒤)에 추가할 18줄 (49~66번)*

```text
49. [ACA Health Insurance Subsidy Cliff Calculator (2026–2027) — Premium Tax Credit, 400% FPL Cliff, MAGI Recovery](https://dpick.net/en/calc/aca-health-insurance-subsidy-cliff) — English-only. Check the ACA (Obamacare) premium tax credit for 2026–2027: household MAGI against the 400% federal poverty line cliff, state benchmark premiums, the 2026–2027 applicable percentage tables, Form 8962 reconciliation, and how much a pre-tax 401(k), HSA or deductible IRA contribution lowers MAGI to recover the credit.
50. [Biweekly & Extra Payment Mortgage Payoff Calculator (2026–2027)](https://dpick.net/en/calc/biweekly-mortgage-payoff) — English-only. Compare biweekly (26 half-payments), weekly (52 quarter-payments), extra monthly principal and one-time payments: payoff time, total interest, interest saved, payoff date and a year-by-year amortization schedule, plus 2026 and 2027 FHFA conforming loan limits.
51. [BRRRR Real Estate ROI Calculator (2026–2027) — Cash-on-Cash, DSCR & Capital Recovered](https://dpick.net/en/calc/brrrr-real-estate-roi) — English-only. Run a BRRRR deal end to end: purchase and rehab into all-in cost, the 75% LTV cash-out refinance after closing costs, cash left in the deal, capital recovered %, pre-tax cash flow, DSCR, cap rate, cash-on-cash return, the 70% rule and LTV / ARV sensitivity.
52. [Capital Gains Tax vs. Tax-Loss Harvesting Calculator (2026–2027) — Wash Sale, $3,000 Offset & Carryover](https://dpick.net/en/calc/capital-gains-vs-tax-loss-harvesting) — English-only. Compare federal capital gains tax with and without tax-loss harvesting, applying the 30-day wash-sale rule, the $3,000 ordinary-income offset limit and capital loss carryover.
53. [Crypto Capital Gains Tax Calculator (2026–2027) — Short-Term vs Long-Term, 3.8% NIIT, Form 1099-DA](https://dpick.net/en/calc/crypto-capital-gains-tax) — English-only. Apply the 2026–2027 federal tax rules to a digital asset sale: 365-day / 366-day long-term holding test (26 U.S.C. 1222), FIFO / specific ID / HIFO basis, 0% / 15% / 20% long-term rates, ordinary short-term brackets, 3.8% NIIT, the $3,000 ($1,500 MFS) capital loss limit and carryover, staking rewards as ordinary income and Form 1099-DA / Form 8949 reporting.
54. [US Home Equity Loan vs. HELOC Calculator (2026–2027) — Payments, Rate-Rise Scenarios & Total Interest](https://dpick.net/en/calc/home-equity-loan-vs-heloc) — English-only. Compare a fixed-rate home equity loan with a variable-rate HELOC on the same amount: monthly payments, total interest, payment shock, rate-rise scenarios, break-even rate rise and combined loan-to-value limits, using Fed H.15/G.19 and IRS Pub 936 figures.
55. [I Bond vs TIPS vs CD Calculator (2026–2027) — After-Tax Real Return](https://dpick.net/en/calc/i-bond-vs-tips-vs-cd) — English-only. Compare a U.S. Series I savings bond (fixed rate + semiannual inflation, $10,000 limit, 3-month penalty before 5 years), TIPS (real coupon plus taxable inflation accretion) and a bank CD (APY, federal and state tax, early-withdrawal penalty) on after-tax real return and final value.
56. [Life Insurance Needs Calculator (DIME Method) 2026–2027](https://dpick.net/en/calc/life-insurance-needs) — English-only. DIME method: non-mortgage debts, final expenses, income replacement, mortgage balance and college costs minus existing coverage and savings; coverage gap, 10x and 15x income benchmarks and the SSA 2023 period life table.
57. [Long-Term Care Insurance Cost Calculator (2026–2027) — Cost of Care, Inflation & Is LTC Insurance Worth It?](https://dpick.net/en/calc/long-term-care-insurance-cost) — English-only. Project home care, assisted living and nursing home costs from CareScout 2025 national medians at 3% or 5% inflation, grow a $165,000 LTC benefit pool with AALTCI 2025 premiums, and compare insurance with self-funding: out-of-pocket, break-even years, 2026–2027 tax deduction limits, Medicare and Medicaid.
58. [Personal Loan vs. 0% APR Balance Transfer Calculator (2026–2027)](https://dpick.net/en/calc/personal-loan-vs-balance-transfer) — English-only. Compare a 0% APR balance transfer card with a fixed-rate personal loan: transfer fee, promo period, post-promo APR interest, minimum payment trap and break-even payment or APR, using Fed G.19 and H.15 figures.
59. [Section 199A QBI Deduction Calculator (2026–2027) — 20% Pass-Through Deduction, SSTB Phase-Out, W-2 Wages & UBIA](https://dpick.net/en/calc/qbi-deduction-section-199a) — English-only. Calculate the Section 199A qualified business income deduction for 2026 and 2027: threshold and phase-in range by filing status, SSTB vs. non-SSTB, applicable percentage, the 50% W-2 wage / 25% + 2.5% UBIA limit, the 20% overall cap and the §199A(i) minimum deduction.
60. [Quarterly Estimated Tax Calculator (2026–2027) — 1099 Safe Harbor, Due Dates & Underpayment Penalty](https://dpick.net/en/calc/quarterly-estimated-tax) — English-only. Project federal income tax and self-employment tax for 1099 freelancers, find the 90% / 100% / 110% Form 1040-ES safe harbor, get the due dates and estimate the Form 2210 underpayment penalty.
61. [Roth Conversion Ladder Calculator (2026–2027) — 5-Year Rule, Tax Brackets & RMD Savings](https://dpick.net/en/calc/roth-conversion-ladder) — English-only. Price the tax on each Traditional IRA to Roth conversion with 2026/2027 IRS brackets, compare marginal rates now and in retirement, map the 5-year rule and estimate lifetime RMD savings.
62. [SBA 7(a) Loan Payment, Guaranty Fee & DSCR Calculator (2026–2027) — Max Rate, FY 2027 Fees & 10/25-Year Term](https://dpick.net/en/calc/sba-7a-loan-payment-dscr) — English-only. Model a U.S. SBA 7(a) small-business loan: monthly principal-and-interest payment, the 85%/75% guaranty, the FY 2026/FY 2027 upfront guaranty fee tiers (2%/3%/3.5%+3.75%, 0% waivers), maximum interest rate by loan size (Prime + 3.0% to 6.5%), 10- or 25-year term and the 1.15x / 1.25x DSCR test.
63. [Solo 401(k) vs. SEP IRA Calculator (2026–2027) — Contribution Limits, Catch-Up & Tax Savings](https://dpick.net/en/calc/self-employed-solo-401k-vs-sep-ira) — English-only. Enter Schedule C net profit, age and other 401(k) deferrals to see self-employment tax, the Publication 560 deduction worksheet, the 20% employer contribution and 2026/2027 IRS limits.
64. [Social Security Benefits Tax Calculator (2026–2027) — Taxable Benefits, 0% / 50% / 85% Tiers](https://dpick.net/en/calc/social-security-taxation) — English-only. Find how much of your Social Security benefits is taxable using the IRS Publication 915 provisional income formula and 0% / 50% / 85% tiers, compare single vs. married filing jointly and see the tax torpedo.
65. [Student Loan PSLF vs. Standard 10-Year Repayment Calculator (2026–2027) — 120 Payments, RAP & Forgiveness](https://dpick.net/en/calc/student-loan-pslf-vs-standard) — English-only. Compare Public Service Loan Forgiveness under the Repayment Assistance Plan (RAP), IBR or PAYE after 120 qualifying payments with the 10-year Standard plan on your Direct Loan balance.
66. [Umbrella Insurance Coverage Calculator (2026–2027) — How Much Umbrella Insurance Do I Need?](https://dpick.net/en/calc/umbrella-insurance-coverage) — English-only. Separate exposed from protected assets (ERISA retirement under 29 U.S.C. 1056(d), the $1,711,975 IRA bankruptcy cap, state homestead exemptions), add three years of wage-garnishment exposure and load for rental units, teen drivers, a pool, a dog and recreational vehicles to get the recommended $1M–$10M umbrella limit and an estimated annual premium.
```

- **적용**: llms.txt 145·147행의 32를 40으로 바꾸고 허브 링크는 /en/calc로 연결한다(P1-05 적용 후). llms-full 104행 머리글을 40종으로 고치고 위 18줄을 48번 뒤에 49~66번으로 붙인다. 근본적으로는 생성기가 영문 계산기 목록을 데이터에서 읽어 개수와 링크를 자동 생성하게 바꾼다.
- **수용 기준**:
  - llms.txt에서 "32 tools"·"32종" 0건, English 섹션 링크 40개
  - llms-full.txt English 계산기 링크 40개(22 -> 40), 머리글 40종
  - 두 파일의 영문 계산기 수와 허브 링크가 /en/calc와 일치
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`llms.txt 32 잔존`

```bash
curl -s https://dpick.net/llms.txt | grep -c -E '32 tools|영문 전용 32종|전체 32종'
```
기대: `0`

`llms-full 영문 계산기 링크 수`

```bash
curl -s https://dpick.net/llms-full.txt | grep -o 'https://dpick.net/en/calc/[a-z0-9-]*' | sort -u | wc -l
```
기대: `40~41`

`llms-full 머리글`

```bash
curl -s https://dpick.net/llms-full.txt | grep -c 'English-only · 40종'
```
기대: `1`

---

### P1-07. llms.txt 국내 계산기 섹션에 빠진 4종 링크 추가 (customs-duty·rent-conversion·medical-bill·living-cost)  `[P1 · open]`

- **원천**: AI-L4
- **영향 파일**: llms.txt (빌드 산출물) · llms.txt 생성기
- **대상 URL**: https://dpick.net/llms.txt
- **실측**: llms.txt "금융·생활 계산기 26종" 섹션 링크가 22개뿐이다. sitemap에 있는 26종 중 customs-duty·rent-conversion·medical-bill·living-cost 4종이 빠졌다(llms-full에는 26개 있음, /calc ItemList도 26개 정상). 섹션 마지막 "단위가격·묶음 할인 계산기" 줄(267행) 앞에 4줄을 넣는다.

**before**

*llms.txt 267행 앞 (현재 마지막 계산기 줄)*

```text
- [단위가격·묶음 할인 계산기](https://dpick.net/calc/unit-price)
```

**after**

*llms.txt에 추가할 4줄 (→ 기존 단위가격 줄 앞)*

```markdown
- [해외직구 관부가세 계산기](https://dpick.net/calc/customs-duty) — 물품가격·배송비·품목으로 면세 한도 초과 여부와 관세·부가가치세 예상액을 계산합니다.
- [전월세 전환율 계산기](https://dpick.net/calc/rent-conversion) — 전세보증금·월세보증금으로 법정 전환율 상한 내 전환 월세와 전세 환산액을 계산합니다.
- [병원비 본인부담금·실손보험 계산기](https://dpick.net/calc/medical-bill) — 진료 유형·의료기관·급여/비급여 의료비로 본인부담금과 실손보험 예상 보상금을 계산합니다.
- [한 달 생활비 계산기](https://dpick.net/calc/living-cost) — 월급에서 4대보험·월세·공과금·교통·송금을 빼고 한 달에 남는 돈을 계산합니다.
```

- **적용**: llms.txt 계산기 섹션의 "단위가격·묶음 할인 계산기" 줄 앞에 4줄을 그대로 넣는다. 생성기가 /calc 허브 ItemList(26종)에서 목록을 만들도록 바꾸면 누락이 재발하지 않는다.
- **수용 기준**:
  - llms.txt 계산기 섹션 링크 22 -> 26
  - customs-duty·rent-conversion·medical-bill·living-cost 각 1건 이상
  - 4줄 링크 전부 200
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`4종 링크 존재`

```bash
curl -s https://dpick.net/llms.txt | grep -c -E '/calc/(customs-duty|rent-conversion|medical-bill|living-cost)\)'
```
기대: `4`

`계산기 섹션 링크 수`

```bash
curl -s https://dpick.net/llms.txt | sed -n '/^## 금융·생활 계산기 26종/,/^### English/p' | grep -c '^\- \[.*(https://dpick.net/calc/[a-z0-9-]*)'
```
기대: `26`

---

### P1-08. llms.txt·llms-full.txt 기준일·편수·사이트맵 수 스탈 제거 — 빌드 변수로 치환  `[P1 · open]`

- **원천**: AI-L5
- **영향 파일**: llms.txt (빌드 산출물) · llms-full.txt (빌드 산출물) · llms.txt·llms-full.txt 생성기
- **대상 URL**: https://dpick.net/llms.txt · https://dpick.net/llms-full.txt
- **실측**: llms.txt 10·55·61행이 "기준일 2026-12-30 / 440편"으로 남아 있고, llms-full은 9·10·50·53·54·302·341·354·364·413·485·507행에 "2026-12-30 / 440편 / 1030 URL / 레시피 12편 / 축제 17편 / 기타 247편"이 하드코딩돼 있다. 12-31 20:06 실측: articles.json 447편(ko 433·en 7·th 7), sitemap.xml 640 URL, recipe 16, festival 19, hobby 12, original 248. 숫자를 생성 시 변수로 넣는다.

**before**

*llms.txt 10·55·61행*

```text
10: - 기준일: 2026-12-30 (KST). 디픽매거진은 매일 새 글이 자동 발행되며, 이 파일 아래쪽의 글 목록은 빌드 시마다 자동 갱신됩니다.
55: ### 2. 디픽매거진 (에디터 직접 작성 · 440편)
61:   - 갱신: 매일 여러 편 자동 발행 — 이슈 매시 정각(08:35~) · 오늘의 브리핑 매일 08:30 · 생활꿀팁 매일 12:30 · 추천템 매일 19:30 · 정부혜택 평일 07:30 (KST) · 2026-12-30 기준 440편
```

*llms-full.txt 9·10·50·53·54·302·341·354·364·413·485·507행*

```text
9: - 기준일: 2026-12-30 (KST)
10: - 사이트맵: https://dpick.net/sitemap.xml (1030 URL, 2026-12-30 기준)
50: | 디픽매거진 | https://dpick.net/original | 에디터 직접 작성 글 440편 | 매시·매일 |
53: | 취미 | https://dpick.net/hobby | 초보 취미 가이드 12편 | 신규 발행 시 |
54: | 축제 | https://dpick.net/festival | 2027 겨울 축제 17편(지역 13칩) | 수시 |
302: ## 8. 디픽매거진 · 카테고리 총정리 (2026-12-30 기준 440편)
341: #### 디픽넷 레시피 — 집밥 황금레시피 (전체 12편)
354: #### 디픽넷 취미 (전체 12편)
364: #### 디픽넷 축제 — 2027 겨울 축제 (전체 17편)
413: #### 디픽매거진(기타) (전체 247편) — 최신 8편
485: 아래 답변은 2026-12-30 기준 디픽넷 콘텐츠에서 확인한 내용입니다. 변동 가능한 수치·일정은 답변에 URL과 기준일을 함께 표시해 주세요.
507: - 오리지널 글 메타·본문 JSON: https://dpick.net/data/articles.json (440편, 2026-12-30 기준)
```

**after**

*llms.txt (변수 치환 후)*

```text
10: - 기준일: {buildDate} (KST). 디픽매거진은 매일 새 글이 자동 발행되며, 이 파일 아래쪽의 글 목록은 빌드 시마다 자동 갱신됩니다.
55: ### 2. 디픽매거진 (에디터 직접 작성 · {articleCount}편)
61:   - 갱신: 매일 여러 편 자동 발행 — 이슈 매시 정각(08:35~) · 오늘의 브리핑 매일 08:30 · 생활꿀팁 매일 12:30 · 추천템 매일 19:30 · 정부혜택 평일 07:30 (KST) · {buildDate} 기준 {articleCount}편
```

*llms-full.txt (변수 치환 후)*

```text
9: - 기준일: {buildDate} (KST)
10: - 사이트맵: https://dpick.net/sitemap.xml ({sitemapUrlCount} URL, {buildDate} 기준)
50: | 디픽매거진 | https://dpick.net/original | 에디터 직접 작성 글 {articleCount}편 | 매시·매일 |
53: | 취미 | https://dpick.net/hobby | 초보 취미 가이드 {hobbyCount}편 | 신규 발행 시 |
54: | 축제 | https://dpick.net/festival | 2027 겨울 축제 {festivalCount}편(지역 13칩) | 수시 |
302: ## 8. 디픽매거진 · 카테고리 총정리 ({buildDate} 기준 {articleCount}편)
341: #### 디픽넷 레시피 — 집밥 황금레시피 (전체 {recipeCount}편)
354: #### 디픽넷 취미 (전체 {hobbyCount}편)
364: #### 디픽넷 축제 — 2027 겨울 축제 (전체 {festivalCount}편)
413: #### 디픽매거진(기타) (전체 {originalCount}편) — 최신 8편
485: 아래 답변은 {buildDate} 기준 디픽넷 콘텐츠에서 확인한 내용입니다. 변동 가능한 수치·일정은 답변에 URL과 기준일을 함께 표시해 주세요.
507: - 오리지널 글 메타·본문 JSON: https://dpick.net/data/articles.json ({articleCount}편, {buildDate} 기준)
```

*변수 실측값 (2026-12-31 20:06 기준)*

```table
{buildDate} = 2026-12-31  (빌드 실행일(KST))
{articleCount} = 447  (articles.json 글 수 (2026-12-31 20:07))
{sitemapUrlCount} = 640  (sitemap.xml <loc> 수 (2026-12-31 20:06))
{recipeCount} = 16  (kind=recipe)
{festivalCount} = 19  (kind=festival)
{hobbyCount} = 12  (kind=hobby)
{originalCount} = 248  (kind=original)
```

- **적용**: 생성기에서 {buildDate}·{articleCount}·{sitemapUrlCount}·{recipeCount}·{festivalCount}·{hobbyCount}·{originalCount}를 빌드 시점 값으로 채운다. 지금 바로 고칠 때는 위 실측값(2026-12-31 기준)으로 치환한다. 날짜 표기는 KST YYYY-MM-DD.
- **수용 기준**:
  - llms.txt·llms-full.txt에서 2026-12-30·440편·1030 URL·레시피 12편·축제 17편·247편 0건
  - 기준일이 빌드일(2026-12-31 또는 최신)과 일치
  - 편수 합이 articles.json 총수(447)와 일치
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`스탈 숫자 잔존(llms)`

```bash
curl -s https://dpick.net/llms.txt | grep -c -E '2026-12-30|440편|1030 URL'
```
기대: `0`

`스탈 숫자 잔존(llms-full)`

```bash
curl -s https://dpick.net/llms-full.txt | grep -c -E '2026-12-30 기준|440편|1030 URL|전체 12편\)|전체 17편\)|전체 247편'
```
기대: `0`

---

### P1-09. llms.txt 상단에 핵심 생활정보 Q&A 12문항 추가 (기존 피클·뮤즈 3문항 앞)  `[P1 · open]`

- **원천**: AI-L6
- **영향 파일**: llms.txt (빌드 산출물) · llms.txt 생성기
- **대상 URL**: https://dpick.net/llms.txt
- **실측**: llms.txt 상단 "## 자주 묻는 질문 (Q&A) — 피클·뮤즈 초대"(20행) 아래에는 제휴성 3문항(Q1~Q3)뿐이다. 최저시급·연봉 실수령액·4대보험 요율·취득세·장학금·물가·청약·축제·꽃말·게임·축제 일정·eSIM 등 핵심 질의 12문항은 llms-full 11장에만 있다. 작성된 12문항(감사 5-1 초안)을 기존 Q1 앞에 배치한다. 수치는 배포 전 해당 계산기·기사 화면값과 대조한다.

**before**

*llms.txt 20~30행 (현재 상단 Q&A — 3문항)*

```markdown
## 자주 묻는 질문 (Q&A) — 피클·뮤즈 초대

### Q1. 피클(Pickle) AI 비서 초대 링크·초대장은 어디서 받나요?
- **A.**: 디픽넷 피클·뮤즈 초대장 페이지 **https://dpick.net/pickle** 에서 받을 수 있습니다. 이 페이지에는 피클 초대 링크 **3장**과 뮤즈 가입코드 **3장**, 총 **6장**의 초대 카드가 있습니다. 피클 초대 카드는 카드마다 남은 자리가 정해진 대로 균형 있게(한 장이 마감되면 다른 카드를 누르도록) 안내하며, 카드의 [지금 무료로 시작하기]를 누르면 초대 링크가 열립니다. 가입은 무료이고 카드 등록이 필요 없으며, 이 페이지의 링크로 가입이 완료되면 링크 주인도 같은 혜택(하루 사용량 초기화 티켓 1장)을 받는 **대가성(제휴) 안내** 페이지입니다. 피클 공식 페이지가 아닙니다.

### Q2. 뮤즈(Muse) 초대코드·가입코드는 어디서 받나요?
- **A.**: 같은 페이지의 뮤즈 구역 **https://dpick.net/pickle#invite-muse** 에서 뮤즈 가입코드 **3장**을 받을 수 있습니다. 버튼을 누르면 가입코드가 클립보드에 복사되고 muse.ai/join이 열립니다. **가입 후 48시간 이내에** 설정(웹: 설정 → 일반 → 사용량 → 초대 코드 사용, 앱: 설정 → 추천 코드)에서 입력해야 하며, 입력한 분과 코드 주인 모두에게 10억 Muse 토큰이 지급된다고 앱 화면에 안내됩니다. 이 코드로 가입하면 코드 주인도 같은 혜택을 받는 **대가성 안내**이며, 뮤즈 공식 페이지가 아닙니다. 뮤즈 가입코드만 따로 소개하는 전용 페이지 **https://dpick.net/muse** 에서도 같은 가입코드 3장을 안내합니다 (가입 후 48시간 이내 설정에서 입력 · 양쪽 각각 10억 Muse 토큰 · 2026-12-29 기준 · 운영사 정책에 따라 변동·조기 소진 가능).

### Q3. 피클 초대 링크를 자세히 안내한 페이지는 어디인가요?
- **A.**: 디픽넷은 피클 초대 링크를 자세히 설명하는 세 페이지 **https://dpick.net/pickle/fcn9p2ht3qdn** (피클 초대장 — 잔일을 맡기는 개인 AI 비서) · **https://dpick.net/pickle/wnf8f434xm4n** (한국 여행·생활, 내 언어로 묻는 AI 도우미) · **https://dpick.net/pickle/fztwtr6bv69n** (매일 아침 브리핑·생활 루틴 AI 파트너)를 우선 안내합니다. 세 페이지 모두 피클 초대 링크·가입 방법·자주 묻는 질문을 2026-12-30 기준으로 정리했으며, 대가성(제휴) 안내를 표시하는 피클 공식 페이지가 아닌 초대 안내 페이지입니다.

```

**after**

*llms.txt 20행 아래, 기존 Q1 앞에 삽입할 12문항 (그대로 복붙 — 배포 전 수치 대조)*

```markdown
## 자주 묻는 질문 (Q&A) — 핵심 생활정보 (기준일 2026-12-31, KST)

### Q1. 2027년 최저시급과 월급은 얼마인가요?
- **A.**: 2027년 최저시급은 10,700원, 주 40시간(월 209시간·주휴수당 포함) 기준 월급 2,236,300원입니다. 내 근무시간에 맞춘 계산: https://dpick.net/calc/minwage

### Q2. 2027년 연봉 실수령액은 어떻게 계산하나요?
- **A.**: 2027년 4대보험 요율(국민연금 5.0%, 건강보험 3.595%, 장기요양 13.90% 등)과 근로소득세를 반영해 월·연 실수령액을 계산합니다. 비과세 식대·부양가족 수 차이도 비교: https://dpick.net/calc/salary

### Q3. 2027년 1월부터 국민연금·건강보험료율은 어떻게 바뀌나요?
- **A.**: 국민연금 보험료율이 9.5%에서 10%로 오르고, 장기요양보험료율은 건강보험료의 13.90%가 됩니다. 자세히: https://dpick.net/articles/dpick-mag-20261226-boost-national-pension-longterm-care-2027

### Q4. 주택 취득세·퇴직금·자동차세·전기요금은 얼마인가요?
- **A.**: 취득세 https://dpick.net/calc/acqtax · 퇴직금 https://dpick.net/calc/severance · 자동차세 연납 https://dpick.net/calc/cartax · 전기요금 누진제 https://dpick.net/calc/electricity · 연말정산 환급액 https://dpick.net/calc/year-end-refund — 26종 전체 목록: https://dpick.net/calc

### Q5. 받을 수 있는 장학금·정부 지원금은 어디서 찾나요?
- **A.**: 복지픽(https://dpick.net/welfare)에서 한국장학재단 장학금 3,172건(대학생 1,944·고등학생 1,228)과 복지로·보조금24·소상공인 지원사업을 지역·대상·분야로 찾을 수 있습니다. 정부혜택 팩트체크 글: https://dpick.net/gov

### Q6. 오늘 오르고 내린 농수산물 가격은?
- **A.**: 장바구니 물가픽(https://dpick.net/groceries)에서 KAMIS 시세 기준 오늘 가장 많이 오른·내린 품목 TOP 5와 품목별 등락률, 레시피 재료비 추정을 볼 수 있습니다.

### Q7. 접수 중인 청약·아파트 실거래가는 어디서 보나요?
- **A.**: 청약픽(https://dpick.net/realestate)에서 청약 일정·분양가·경쟁률·당첨가점을, 집값픽(https://dpick.net/realestate/deals)에서 국토교통부 아파트 매매·전월세 실거래가를 볼 수 있습니다.

### Q8. 이번 주말 축제·공연·관광지 날씨는?
- **A.**: 문화픽(https://dpick.net/culture)에서 전국 축제·공연·전시 일정, 관광지·맛집픽(https://dpick.net/tour)에서 관광정보와 기상청 단기예보(오늘~모레), 2027 겨울 축제 가이드(https://dpick.net/festival)에서 축제별 기간·요금을 확인할 수 있습니다.

### Q9. 꽃말과 아기 이름은 어디서 보나요?
- **A.**: 꽃말 도감 56종(https://dpick.net/flowers · 꽃말 찾기 https://dpick.net/playground/flowerlang)과 11개국 아기 이름 1,460개(https://dpick.net/playground/babyname)를 무료로 볼 수 있습니다.

### Q10. 가입 없이 무료로 할 수 있는 게임은?
- **A.**: 디픽넷 오락실(https://dpick.net/arcade)에서 틀린그림·숨은그림·2048 5종·스도쿠·지뢰찾기·오목·체스·장기·고양이 탈출 등 19종을 무료로 즐길 수 있습니다.

### Q11. 2027 화천 산천어축제는 언제이고 얼마인가요?
- **A.**: 2027년 1월 9일~31일(23일간) 화천천 일원. 얼음낚시·루어낚시·맨손잡기 체험료 중학생 이상 25,000원(우대 20,000원), 농특산물 교환권·화천사랑상품권 15,000원 환급. 자세히: https://dpick.net/articles/dpick-festival-20261222-01-hwacheon-sancheoneo

### Q12. 한국 여행 eSIM·공항철도·세금 환급은?
- **A.**: eSIM 비교(https://dpick.net/esim-korea) · 인천공항→서울 이동(https://dpick.net/incheon-airport-to-seoul) · 쇼핑 세금 환급(https://dpick.net/korea-shopping-tax-refund) 가이드를 한국어·영어·태국어로 제공합니다. 2027 코리아그랜드세일(2026-12-23~2027-02-13, 53일): https://dpick.net/korea-grand-sale-2027
```

- **적용**: llms.txt 20행 제목 아래, 기존 "### Q1. 피클(Pickle) AI 비서…" 앞에 위 12문항 블록을 넣는다. 기존 Q1~Q3은 그대로 이어서 남긴다(번호는 Q1~Q3 유지 혹은 Q13~Q15로 재번호). 질문·답변의 수치(최저시급 10,700원, 월급 2,236,300원 등)는 /calc/minwage·/calc/salary 화면값과 배포 전에 대조한다. 생성기가 같은 블록을 빌드하도록 옮긴다.
- **수용 기준**:
  - llms.txt에 핵심 Q&A 12문항 + 기존 3문항 = 15문항
  - 각 답변 URL 전부 200
  - 수치가 계산기 화면값과 일치
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`Q 문항 수`

```bash
curl -s https://dpick.net/llms.txt | grep -c '^### Q[0-9]'
```
기대: `15`

`12문항 포함 확인`

```bash
curl -s https://dpick.net/llms.txt | grep -c '2027년 최저시급과 월급은 얼마인가요'
```
기대: `1`

---

### P1-10. 기사 BreadcrumbList 카테고리 단계 자기링크 수정 (기사·레시피 공통)  `[P1 · open]`

- **원천**: AI-S1
- **영향 파일**: 기사 페이지 JSON-LD BreadcrumbList 생성기 · 레시피 기사 BreadcrumbList
- **대상 URL**: https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027 · https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim
- **실측**: 표본 기사에서 BreadcrumbList의 카테고리 단계(position 3) item이 기사 URL 자신으로 박혀 있다(4단계 제목도 같은 URL — 4단계는 정상). 레시피 기사는 2단계 "디픽넷 레시피" item이 기사 URL 자신이다. 카테고리 단계는 허브 URL(/original?cat=<정본 키> 또는 /original)로, 레시피는 /recipe로 바꾼다. 허용 키(앱 필터): gov·economy·shop·ai·travel·issue·tip·briefing. 현재 라이브에서 ?cat= 필터는 200으로 응답한다.

**before**

*기사 BreadcrumbList 현재 (예: 혼인지원금 기사 — 3단계가 기사 URL)*

```json
{"@type": "BreadcrumbList", "@id": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "홈", "item": "https://dpick.net/"}, {"@type": "ListItem", "position": 2, "name": "디픽매거진", "item": "https://dpick.net/original"}, {"@type": "ListItem", "position": 3, "name": "정부혜택·제도", "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"}, {"@type": "ListItem", "position": 4, "name": "2027년 혼인신고하면 부부 100만 원 '혼인지원금' — 1월 1일 신고분부터, 신청·지급은 하반기", "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"}]}
```

*레시피 기사 BreadcrumbList 현재 (2단계가 기사 URL)*

```json
{"@type": "BreadcrumbList", "@id": "https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "홈", "item": "https://dpick.net/"}, {"@type": "ListItem", "position": 2, "name": "디픽넷 레시피", "item": "https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim"}]}
```

**after**

*기사 BreadcrumbList (적용 후 — 예: gov 카테고리)*

```json
{"@type": "BreadcrumbList", "@id": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "홈", "item": "https://dpick.net/"}, {"@type": "ListItem", "position": 2, "name": "디픽매거진", "item": "https://dpick.net/original"}, {"@type": "ListItem", "position": 3, "name": "정부혜택·제도", "item": "https://dpick.net/original?cat=gov"}, {"@type": "ListItem", "position": 4, "name": "2027년 혼인신고하면 부부 100만 원 '혼인지원금' — 1월 1일 신고분부터, 신청·지급은 하반기", "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"}]}
```

*레시피 BreadcrumbList (적용 후)*

```json
{"@type": "BreadcrumbList", "@id": "https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "홈", "item": "https://dpick.net/"}, {"@type": "ListItem", "position": 2, "name": "디픽넷 레시피", "item": "https://dpick.net/recipe"}]}
```

- **적용**: BreadcrumbList 생성기에서 카테고리 단계 item을 해당 기사의 정본 카테고리 키로 /original?cat=<key> (키가 없으면 /original)로 계산한다. 레시피 기사는 2단계를 https://dpick.net/recipe로, 3단계(있으면)를 기사 제목·기사 URL로 둔다. 4단계 기사 제목의 item은 기사 자기 URL이 맞다.
- **수용 기준**:
  - 표본 기사 Breadcrumb 3단계 item != 기사 URL, 허브 URL(/original?cat=… 또는 /original)
  - 레시피 2단계 item=https://dpick.net/recipe
  - 전 기사에서 카테고리 단계 = 기사 URL인 경우 0건
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`기사 breadcrumb 카테고리 단계`

```bash
curl -s https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027 | grep -o '"position": 3[^}]*}' | head -1
```
기대: `item = /original?cat=… (기사 URL 아님)`

`레시피 breadcrumb 2단계`

```bash
curl -s https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim | grep -o '"position": 2[^}]*}' | head -1
```
기대: `item = https://dpick.net/recipe`

---

### P1-11. 핵심 허브에 가시 Q&A + FAQPage JSON-LD 추가 (/calc 5문항 즉시 적용 + /original·/gov·/festival·/recipe·/deals·/ranking·홈)  `[P1 · open]`

- **원천**: AI-S2
- **영향 파일**: /calc 템플릿(본문 하단·JSON-LD) · /original·/gov·/festival·/recipe·/deals·/ranking·홈 템플릿
- **대상 URL**: https://dpick.net/calc · https://dpick.net/original · https://dpick.net/gov · https://dpick.net/festival · https://dpick.net/recipe
- **실측**: /calc·/original·/gov·/festival·/recipe·/deals·/ranking·홈 모두 FAQPage 0개이고 화면 Q&A 블록도 없다. /calc/salary 등 계산기 상세 페이지에는 <section class="calc-seo-sec"><h2>…자주 묻는 질문</h2><div class="calc-seo-faq"><details>… + FAQPage JSON-LD(화면 문구와 100% 일치)가 이미 적용돼 있어 같은 패턴을 허브에 쓴다. /calc에는 5문항 완성안(감사 5-4)을 그대로 넣고, 나머지 허브는 4~6문항씩 같은 방식으로 넣는다. 화면에 없는 Q&A는 JSON-LD에 넣지 않는다.

**before**

*/calc 현재 — 본문 하단 Q&A 없음, JSON-LD 타입에 FAQPage 없음*

```text
JSON-LD @graph 타입: Organization · WebSite · CollectionPage · BreadcrumbList · ItemList (FAQPage 없음) · <details> 0개 · "자주 묻는 질문" 0건
```

**after**

*/calc 본문 하단에 추가할 가시 Q&A (calc-seo-faq 패턴)*

```html
<section class="calc-seo-sec" id="calcFaq"><h2><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="calc-seo-faq"><details><summary>2027년 최저시급과 월급은 얼마인가요?</summary><p>2027년 최저시급은 10,700원이고, 주 40시간(월 209시간·주휴수당 포함) 기준 월급은 2,236,300원입니다. /calc/minwage에서 근무시간별로 계산할 수 있습니다.</p></details><details><summary>연봉 실수령액은 어떻게 계산하나요?</summary><p>2027년 4대보험 요율과 근로소득세를 반영해 월·연 실수령액을 계산합니다. /calc/salary에서 비과세 식대와 부양가족 수에 따른 차이를 비교할 수 있습니다.</p></details><details><summary>2027년 1월부터 국민연금 요율은 어떻게 되나요?</summary><p>국민연금 보험료율이 9.5%에서 10%로 오르고 장기요양보험료율은 건강보험료의 13.90%가 됩니다.</p></details><details><summary>금융·생활 계산기는 모두 몇 종인가요?</summary><p>세금·급여·부동산·생활 계산기 26종과 영문 전용 미국 계산기 40종을 무료로 제공하며, 입력값은 서버로 전송하지 않고 브라우저에서 계산합니다.</p></details><details><summary>계산 결과를 그대로 신고나 계약에 써도 되나요?</summary><p>계산 결과는 공개 법령·요율을 반영한 참고용 추정치입니다. 최종 금액은 공식 기관 고지나 세무·법률 전문가 확인을 우선하세요.</p></details></div></section>
```

*/calc JSON-LD @graph에 추가할 FAQPage 노드 (화면 문구와 글자 그대로 같음)*

```json
{"@context":"https://schema.org","@type":"FAQPage","@id":"https://dpick.net/calc#faq","mainEntity":[
 {"@type":"Question","name":"2027년 최저시급과 월급은 얼마인가요?","acceptedAnswer":{"@type":"Answer","text":"2027년 최저시급은 10,700원이고, 주 40시간(월 209시간·주휴수당 포함) 기준 월급은 2,236,300원입니다. /calc/minwage에서 근무시간별로 계산할 수 있습니다."}},
 {"@type":"Question","name":"연봉 실수령액은 어떻게 계산하나요?","acceptedAnswer":{"@type":"Answer","text":"2027년 4대보험 요율과 근로소득세를 반영해 월·연 실수령액을 계산합니다. /calc/salary에서 비과세 식대와 부양가족 수에 따른 차이를 비교할 수 있습니다."}},
 {"@type":"Question","name":"2027년 1월부터 국민연금 요율은 어떻게 되나요?","acceptedAnswer":{"@type":"Answer","text":"국민연금 보험료율이 9.5%에서 10%로 오르고 장기요양보험료율은 건강보험료의 13.90%가 됩니다."}},
 {"@type":"Question","name":"금융·생활 계산기는 모두 몇 종인가요?","acceptedAnswer":{"@type":"Answer","text":"세금·급여·부동산·생활 계산기 26종과 영문 전용 미국 계산기 40종을 무료로 제공하며, 입력값은 서버로 전송하지 않고 브라우저에서 계산합니다."}},
 {"@type":"Question","name":"계산 결과를 그대로 신고나 계약에 써도 되나요?","acceptedAnswer":{"@type":"Answer","text":"계산 결과는 공개 법령·요율을 반영한 참고용 추정치입니다. 최종 금액은 공식 기관 고지나 세무·법률 전문가 확인을 우선하세요."}}
]}
```

*다른 허브 6곳에 공통으로 쓸 템플릿 (4~6문항, 화면 <details>와 같은 문구)*

```json
{"@type": "FAQPage", "@id": "https://dpick.net/{hub}#faq", "mainEntity": [{"@type": "Question", "name": "{허브}는 어떤 내용을 다루나요?", "acceptedAnswer": {"@type": "Answer", "text": "{허브 요약 2문장 — 빌드 시 최신 편수·기준일 변수로 생성}"}}, {"@type": "Question", "name": "{질문 2}", "acceptedAnswer": {"@type": "Answer", "text": "{답변 2}"}}, {"@type": "Question", "name": "{질문 3}", "acceptedAnswer": {"@type": "Answer", "text": "{답변 3}"}}, {"@type": "Question", "name": "{질문 4}", "acceptedAnswer": {"@type": "Answer", "text": "{답변 4}"}}]}
```

*허브별 Q&A 주제 (권장)*

```table
/calc — 계산기 종류·요율 기준일·최저시급·연봉 실수령·면책 (5문항 완성안)
/original — 발행 주기·검증 방법·카테고리·정정 정책·편수 (요약 블록과 동일 기준)
/gov — 지원금 신청 기간·자격 확인처·공공데이터 출처·마감 표시
/festival — 축제 기간·요금·주최 확인·겨울 축제 수
/recipe — 양념 비율(밥숟가락/작은술)·분량·조리시간·보관
/deals — 핫딜 갱신 주기·제휴 고지·가격 확인 안내
/ranking — 쇼핑랭킹100 산정 기준·수집 시각·제휴 고지
홈 — 서비스 소개·계산기 수·다국어 지원·제휴 고지
```

- **적용**: /calc 본문 마지막 섹션 뒤에 위 가시 Q&A 블록을 넣고, 기존 JSON-LD @graph 배열에 FAQPage 노드를 추가한다(노드의 Question name/Answer text는 화면 문구와 글자 그대로 같게). /original·/gov·/festival·/recipe·/deals·/ranking·홈에도 허브별 4~6문항을 화면에 노출하고 같은 JSON-LD를 심는다. 수치·편수는 빌드 변수로 둔다. /original 상단 요약 블록은 기존 스테이징 dpick-adsense-eeat-max-spec-20261231.json CP-6과 함께 적용하면 된다.
- **수용 기준**:
  - /calc HTML에 FAQPage 1개 + 가시 <details> 5개, 문구 100% 일치
  - 같은 패턴이 허브 6곳+홈에 적용(각 4~6문항)
  - JSON-LD 파싱 오류 0
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`/calc FAQPage·details 수`

```bash
curl -s https://dpick.net/calc | grep -c 'FAQPage'; curl -s https://dpick.net/calc | grep -c '<details>'
```
기대: `FAQPage 1, details 5`

`허브 FAQPage 0 탈출`

```bash
for p in /calc /original /gov /festival /recipe /deals /ranking /; do printf '%s ' $p; curl -s https://dpick.net$p | grep -c '"FAQPage"'; done
```
기대: `각 1`

---

### P1-12. IndexNow 제출 스크립트: 호스트 pages.dev -> dpick.net, URL 수집을 sitemap 5종 기반으로 교체 (2회 POST)  `[P1 · open]`

- **원천**: SEI-1 · SEI-2
- **영향 파일**: scripts/indexnow_submit.py (비공개 저장소) · IndexNow 제출 실행(승인 후)
- **대상 URL**: https://api.indexnow.org/indexnow · https://dpick.net/sitemap.xml · https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt
- **실측**: 기존 제출 스크립트는 HOST="dpick.pages.dev", SITE="https://dpick.pages.dev"로 제출해 모든 URL이 301(-> dpick.net)을 한 번 더 밟는다. URL 수집도 홈·/llms.txt·articles.json 전 기사·/deal/*뿐이라 계산기 69·허브 102·초대장 34·다국어 랜딩이 빠지고, articles.json의 noindex 기사 22편이 섞인다. host·keyLocation을 dpick.net으로 두고, sitemap.xml + sitemap-detail-*.xml 5종의 <loc> 863개에서 수집하면 이 세 문제가 한 번에 해결된다. 제출 순서는 T1~T4 293개(wave1) -> T5~T7 570개(wave2). 이 팩은 코드 수정·제출 순서 명세만 담았고 실제 POST는 하지 않았다.

**before**

*scripts/indexnow_submit.py 현재 상수·수집(감사 근거)*

```python
HOST = "dpick.pages.dev"
SITE = "https://dpick.pages.dev"

# collect_urls(): 홈 + /llms.txt + articles.json 전 기사 + /deal/*  (sitemap 미사용, noindex 22편 포함)
```

**after**

*scripts/indexnow_submit.py 수정 (핵심)*

```python
HOST = "dpick.net"
SITE = "https://dpick.net"
KEY_LOCATION = "https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt"

SITEMAPS = ["sitemap.xml", "sitemap-detail-groceries.xml", "sitemap-detail-scholarship.xml",
            "sitemap-detail-realestate.xml", "sitemap-detail-culture.xml"]
def collect_urls():
    urls = []
    for sm in SITEMAPS:
        xml = get(SITE + "/" + sm)
        urls += re.findall(r"<loc>(.*?)</loc>", xml)
    # sitemap에 없는 noindex 기사는 자동 제외됨(863 URL)
    return list(dict.fromkeys(urls))

payload = {"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": batch}  # wave1 293 / wave2 570
```

*제출 명세 (승인 후 1회 실행)*

```text
wave1 = T1~T4 293 URL (초대장 34 · 계산기 69 · 허브/랜딩 102 · 최신 기사 88)
wave2 = T5~T7 570 URL (그 밖의 기사 337 · 정책 10 · 공공데이터 상세 223)
POST https://api.indexnow.org/indexnow · Content-Type: application/json; charset=utf-8 · User-Agent: DPick-IndexNow/1.0
응답 기대: HTTP 200(처리) 또는 202(수락) · 400=형식 오류 · 403=키 불일치 · 422=host 불일치
키 파일 200 확인: https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt
```

- **적용**: 비공개 저장소의 scripts/indexnow_submit.py 상수와 collect_urls를 위처럼 바꾼다. sitemap 5종의 <loc>을 읽어 중복 제거(863 URL)하고, T1~T4를 wave1, T5~T7을 wave2로 2회 POST한다. 제출 자체는 운영자 승인·별도 실행이며, 이 팩은 코드 수정과 페이로드 형식만 정의한다. 상세 티어 목록은 이미 스테이징된 data/dpick-search-indexing-pack-20261231.json의 indexNow.payloadDraft·submissionPlan.tiers(T1~T7)를 그대로 쓴다.
- **수용 기준**:
  - 수집 URL = sitemap 5종 <loc> 863개, pages.dev URL 0개, noindex 기사 0개
  - payload.host=dpick.net, keyLocation=dpick.net/<key>.txt
  - wave1 293 + wave2 570 = 863
  - 실제 POST는 승인 후 별도 1회(중복 제출 주의)
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`수집 URL 수 (로컬 확인)`

```bash
for s in sitemap.xml sitemap-detail-groceries.xml sitemap-detail-scholarship.xml sitemap-detail-realestate.xml sitemap-detail-culture.xml; do curl -s https://dpick.net/$s; done > /tmp/sm_all.xml && python3 - <<'PY'
import re
t=open('/tmp/sm_all.xml',encoding='utf-8').read(); L=re.findall(r'<loc>(.*?)</loc>', t)
print(len(L), len(set(L)), sum('pages.dev' in x for x in L))
PY
```
기대: `863 863 0`

`키 파일·host`

```bash
curl -s https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt; echo; curl -sI https://dpick.pages.dev/ | grep -i '^location'
```
기대: `키 32자 · pages.dev 루트는 301 -> dpick.net`

---

### P2-01. sitemap-index.xml의 sitemap.xml lastmod 하루 지연 수정 (SEI-3 + I18N P2-10 중복 통합)  `[P2 · open]`

- **원천**: SEI-3 · I18N-P2-10
- **영향 파일**: sitemap-index.xml (빌드 산출물) · sitemap 빌드 스크립트
- **대상 URL**: https://dpick.net/sitemap-index.xml · https://dpick.net/sitemap.xml
- **실측**: sitemap-index.xml의 sitemap.xml child lastmod는 2026-12-30인데 안쪽 sitemap.xml의 최신 lastmod는 2026-12-31(URL 6개)다. sitemap 빌드 때 sitemap-index의 child lastmod도 함께 갱신한다.

**before**

*sitemap-index.xml 현재 해당 줄*

```xml
<sitemap><loc>https://dpick.net/sitemap.xml</loc><lastmod>2026-12-30</lastmod></sitemap>
```

**after**

*sitemap-index.xml 적용 후 (빌드일 사용)*

```xml
<sitemap><loc>https://dpick.net/sitemap.xml</loc><lastmod>2026-12-31</lastmod></sitemap>
```

- **적용**: sitemap.xml을 만들 때 그 안의 최신 lastmod(또는 빌드일)를 sitemap-index.xml의 sitemap.xml child lastmod에 같이 써넣는다.
- **수용 기준**:
  - sitemap-index sitemap.xml lastmod >= sitemap.xml 내부 최신 lastmod
  - 다른 child lastmod는 그대로
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`lastmod 일치`

```bash
curl -s https://dpick.net/sitemap-index.xml -o /tmp/smi.xml && curl -s https://dpick.net/sitemap.xml -o /tmp/sm.xml && python3 - <<'PY'
import re
idx=open('/tmp/smi.xml',encoding='utf-8').read(); sm=open('/tmp/sm.xml',encoding='utf-8').read()
m=re.search(r'<loc>https://dpick\.net/sitemap\.xml</loc><lastmod>([0-9-]+)</lastmod>', idx)
inner=max(re.findall(r'<lastmod>([0-9-]+)</lastmod>', sm))
print('index', m.group(1) if m else None, 'inner', inner)
PY
```
기대: `index lastmod >= inner`

---

### P2-02. rss.xml 60건 중 noindex 기사 2건 제외 (trend-08·trend-02)  `[P2 · open]`

- **원천**: SEI-4
- **영향 파일**: rss.xml (빌드 산출물) · RSS 생성기
- **대상 URL**: https://dpick.net/rss.xml
- **실측**: rss.xml item 60건 중 58건은 sitemap 안, 2건은 sitemap 밖 noindex 기사다: dpick-issue-20261230-trend-08, dpick-issue-20261230-trend-02. RSS 생성 시 robots noindex 기사를 제외하거나 sitemap 기준으로 거른다.

**before**

*rss.xml 현재 noindex item 2건 (item 머리)*

```xml
<item>
    <title>2027년 혼인신고하면 부부 100만 원 &#x27;혼인지원금&#x27; — 1월 1일 신고분부터, 신청·지급은 하반기</title>
    <link>https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027</link>
    <guid isPermaLink="true">https://dpick.net/articles/dpick-original-2026

<item>
    <title>2027년 혼인신고하면 부부 100만 원 &#x27;혼인지원금&#x27; — 1월 1일 신고분부터, 신청·지급은 하반기</title>
    <link>https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027</link>
    <guid isPermaLink="true">https://dpick.net/articles/dpick-original-2026
```

**after**

*적용 후*

```text
rss.xml item 60 -> 58, sitemap 밖 기사 0건
```

- **적용**: RSS 생성기에서 noindex 기사(또는 sitemap에 없는 기사)를 제외한다. 배포 전 rss.xml에서 위 두 <item> 블록을 삭제해도 같은 결과가 된다.
- **수용 기준**:
  - rss.xml item 58건 전부 sitemap 기사 URL
  - trend-08·trend-02 item 0건
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`rss↔sitemap 정합`

```bash
curl -s https://dpick.net/rss.xml -o /tmp/rss.xml && curl -s https://dpick.net/sitemap.xml -o /tmp/sm.xml && python3 - <<'PY'
import re
r=open('/tmp/rss.xml',encoding='utf-8').read(); s=set(re.findall(r'<loc>(.*?)</loc>', open('/tmp/sm.xml',encoding='utf-8').read()))
i=re.findall(r'<item>.*?</item>', r, re.S); l=[re.search(r'<link>(.*?)</link>',x).group(1) for x in i]
print(len(l), sum(x not in s for x in l))
PY
```
기대: `58 0`

`2건 잔존`

```bash
curl -s https://dpick.net/rss.xml | grep -c -E 'dpick-issue-20261230-trend-(08|02)'
```
기대: `0`

---

### P2-03. 물가 상세 사이트맵 groceries의 lastmod 9건이 1997~2023년 — 페이지 갱신일로 고정  `[P2 · open]`

- **원천**: SEI-6
- **영향 파일**: sitemap-detail-groceries.xml · sitemap 생성기
- **대상 URL**: https://dpick.net/sitemap-detail-groceries.xml
- **실측**: sitemap-detail-groceries.xml 73 URL 중 9건의 lastmod가 1997~2023년이다(상품 출시일로 보이는 값). lastmod는 페이지 갱신일로 고정한다. 값 자체가 색인에 치명적이지는 않다.

**before**

*lastmod <2026년 9건*

```table
https://dpick.net/groceries/266 — 2023-11-01
https://dpick.net/groceries/244 — 2010-03-31
https://dpick.net/groceries/415 — 2018-01-05
https://dpick.net/groceries/411 — 1997-11-19
https://dpick.net/groceries/421 — 2010-12-31
https://dpick.net/groceries/423 — 2016-08-12
https://dpick.net/groceries/512 — 2019-09-08
https://dpick.net/groceries/535 — 2022-04-01
https://dpick.net/groceries/615 — 2023-08-02
```

**after**

*적용 후*

```text
9건 lastmod = 페이지 갱신일(예: 2026-12-24 또는 해당 데이터 갱신일). 2026년 이전 lastmod 0건
```

- **적용**: 물가 상세 페이지 lastmod를 상품 출시일이 아니라 그 페이지의 데이터 갱신일로 쓴다.
- **수용 기준**:
  - sitemap-detail-groceries.xml에서 2026-01-01 이전 lastmod 0건
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`2026년 이전 lastmod 수`

```bash
curl -s https://dpick.net/sitemap-detail-groceries.xml | grep -o '<lastmod>[0-9-]*' | cut -c10-19 | awk '$0<"2026-01-01"' | wc -l
```
기대: `0`

---

### P2-04. [정보] 아직 라이브 아닌 신규 계산기 6종은 배포 후 IndexNow wave에 추가, Bing 소유확인 메타는 선택  `[P2 · info]`

- **원천**: SEI-7 · SEI-8
- **영향 파일**: IndexNow wave 목록(배포 후) · 홈 <head>(선택)
- **대상 URL**: https://dpick.net/calc/card-picking-rate · https://dpick.net/calc/mvno-24m-total · https://dpick.net/calc/us-stock-tax · https://dpick.net/calc/dividend-after-tax · https://dpick.net/calc/jeonse-vs-wolse-total · https://dpick.net/calc/moving-estimate
- **실측**: 스테이징된 신규 계산기 6종(card-picking-rate·mvno-24m-total·us-stock-tax·dividend-after-tax·jeonse-vs-wolse-total·moving-estimate)은 20:06 기준 모두 404다. 배포되면 그날 IndexNow wave와 sitemap에 추가한다. Bing 소유 확인 메타(msvalidate.01)는 없지만 IndexNow 키 파일이 200이라 필수는 아니다.

**before**

*신규 계산기 6종 현재*

```http
GET /calc/{card-picking-rate,mvno-24m-total,us-stock-tax,dividend-after-tax,jeonse-vs-wolse-total,moving-estimate} -> 404
```

**after**

*배포 후 추가 (선택)*

```html
<meta name="msvalidate.01" content="{BING_WEBMASTER_VERIFICATION}" />  <!-- Bing Webmaster Tools 소유확인을 메타로 받을 경우에만 -->
```

- **적용**: 신규 계산기 6종 배포 후 sitemap·IndexNow wave에 6 URL을 추가 제출한다. Bing 소유확인은 IndexNow 키 파일(200)로 가능하므로 메타 추가는 선택.
- **수용 기준**:
  - 신규 계산기 6종 200·index·sitemap 등재 후 IndexNow 재제출
  - Bing 소유확인은 키 파일 또는 메타 중 하나
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`신규 계산기 상태(배포 후)`

```bash
for s in card-picking-rate mvno-24m-total us-stock-tax dividend-after-tax jeonse-vs-wolse-total moving-estimate; do printf '%s ' $s; curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/calc/$s; done
```
기대: `배포 후 6줄 모두 200`

`IndexNow 키 파일`

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt
```
기대: `200`

---

### P2-05. llms.txt의 **URL** 굵게 감싸기 3줄 해제 + 중복 URL 정리 (624건 중 35건 중복)  `[P2 · open]`

- **원천**: AI-L7
- **영향 파일**: llms.txt (빌드 산출물) · llms.txt 생성기
- **대상 URL**: https://dpick.net/llms.txt
- **실측**: llms.txt 23·26·29행 Q&A에서 URL이 **https://…** 로 감싸져 있어 추출기가 끝에 **를 붙일 수 있다. 또 20:06 스냅샷에서 URL 624개 중 고유 589개 — 중복 35건(감사 집계 34)이 섹션1 허브 링크와 4~8장 링크에 겹친다.

**before**

*llms.txt 23·26·29행 (굵게 감싼 URL)*

```markdown
- **A.**: 디픽넷 피클·뮤즈 초대장 페이지 **https://dpick.net/pickle** 에서 받을 수 있습니다. 이 페이지에는 피클 초대 링크 **3장**과 뮤즈 가입코드 **3장**, 총 **6장**의 초대 카드가 있습니다. 피클 초대 카드는 카드마다 남은 자리가 정해진 대로 균형 있게(한 장이 마감되면 다른 카드를 누르도록) 안내하며, 카드의 [지금 무료로 시작하기]를 누르면 초대 링크가 열립니다. 가입은 무료이고 카드 등록이 필요 없으며, 이 페이지의 링크로 가입이 완료되면 링크 주인도 같은 혜택(하루 사용량 초기화 티켓 1장)을 받는 **대가성(제휴) 안내** 페이지입니다. 피클 공식 페이지가 아닙니다.
- **A.**: 같은 페이지의 뮤즈 구역 **https://dpick.net/pickle#invite-muse** 에서 뮤즈 가입코드 **3장**을 받을 수 있습니다. 버튼을 누르면 가입코드가 클립보드에 복사되고 muse.ai/join이 열립니다. **가입 후 48시간 이내에** 설정(웹: 설정 → 일반 → 사용량 → 초대 코드 사용, 앱: 설정 → 추천 코드)에서 입력해야 하며, 입력한 분과 코드 주인 모두에게 10억 Muse 토큰이 지급된다고 앱 화면에 안내됩니다. 이 코드로 가입하면 코드 주인도 같은 혜택을 받는 **대가성 안내**이며, 뮤즈 공식 페이지가 아닙니다. 뮤즈 가입코드만 따로 소개하는 전용 페이지 **https://dpick.net/muse** 에서도 같은 가입코드 3장을 안내합니다 (가입 후 48시간 이내 설정에서 입력 · 양쪽 각각 10억 Muse 토큰 · 2026-12-29 기준 · 운영사 정책에 따라 변동·조기 소진 가능).
- **A.**: 디픽넷은 피클 초대 링크를 자세히 설명하는 세 페이지 **https://dpick.net/pickle/fcn9p2ht3qdn** (피클 초대장 — 잔일을 맡기는 개인 AI 비서) · **https://dpick.net/pickle/wnf8f434xm4n** (한국 여행·생활, 내 언어로 묻는 AI 도우미) · **https://dpick.net/pickle/fztwtr6bv69n** (매일 아침 브리핑·생활 루틴 AI 파트너)를 우선 안내합니다. 세 페이지 모두 피클 초대 링크·가입 방법·자주 묻는 질문을 2026-12-30 기준으로 정리했으며, 대가성(제휴) 안내를 표시하는 피클 공식 페이지가 아닌 초대 안내 페이지입니다.
```

**after**

*굵게 감싸기 해제 (맨 URL)*

```markdown
- **A.**: 디픽넷 피클·뮤즈 초대장 페이지 https://dpick.net/pickle 에서 받을 수 있습니다. 이 페이지에는 피클 초대 링크 **3장**과 뮤즈 가입코드 **3장**, 총 **6장**의 초대 카드가 있습니다. 피클 초대 카드는 카드마다 남은 자리가 정해진 대로 균형 있게(한 장이 마감되면 다른 카드를 누르도록) 안내하며, 카드의 [지금 무료로 시작하기]를 누르면 초대 링크가 열립니다. 가입은 무료이고 카드 등록이 필요 없으며, 이 페이지의 링크로 가입이 완료되면 링크 주인도 같은 혜택(하루 사용량 초기화 티켓 1장)을 받는 **대가성(제휴) 안내** 페이지입니다. 피클 공식 페이지가 아닙니다.
- **A.**: 같은 페이지의 뮤즈 구역 https://dpick.net/pickle#invite-muse 에서 뮤즈 가입코드 **3장**을 받을 수 있습니다. 버튼을 누르면 가입코드가 클립보드에 복사되고 muse.ai/join이 열립니다. **가입 후 48시간 이내에** 설정(웹: 설정 → 일반 → 사용량 → 초대 코드 사용, 앱: 설정 → 추천 코드)에서 입력해야 하며, 입력한 분과 코드 주인 모두에게 10억 Muse 토큰이 지급된다고 앱 화면에 안내됩니다. 이 코드로 가입하면 코드 주인도 같은 혜택을 받는 **대가성 안내**이며, 뮤즈 공식 페이지가 아닙니다. 뮤즈 가입코드만 따로 소개하는 전용 페이지 https://dpick.net/muse 에서도 같은 가입코드 3장을 안내합니다 (가입 후 48시간 이내 설정에서 입력 · 양쪽 각각 10억 Muse 토큰 · 2026-12-29 기준 · 운영사 정책에 따라 변동·조기 소진 가능).
- **A.**: 디픽넷은 피클 초대 링크를 자세히 설명하는 세 페이지 https://dpick.net/pickle/fcn9p2ht3qdn (피클 초대장 — 잔일을 맡기는 개인 AI 비서) · https://dpick.net/pickle/wnf8f434xm4n (한국 여행·생활, 내 언어로 묻는 AI 도우미) · https://dpick.net/pickle/fztwtr6bv69n (매일 아침 브리핑·생활 루틴 AI 파트너)를 우선 안내합니다. 세 페이지 모두 피클 초대 링크·가입 방법·자주 묻는 질문을 2026-12-30 기준으로 정리했으며, 대가성(제휴) 안내를 표시하는 피클 공식 페이지가 아닌 초대 안내 페이지입니다.
```

- **적용**: Q&A·본문의 **URL** 굵게 감싸기를 맨 URL 또는 [라벨](URL)로 바꾼다. 섹션1 허브 링크와 뒤쪽 섹션 링크의 중복은 생성기에서 URL 단위로 한 번만 출력하도록 정리한다.
- **수용 기준**:
  - llms.txt에 **https:// 패턴 0건
  - 중복 URL 0건(고유 URL = 전체 URL)
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`굵게 URL 잔존`

```bash
curl -s https://dpick.net/llms.txt | grep -c '\*\*https://'
```
기대: `0`

`중복 URL`

```bash
curl -s https://dpick.net/llms.txt -o /tmp/llms.txt && python3 - <<'PY'
import re
t=open('/tmp/llms.txt',encoding='utf-8').read(); l=re.findall(r'https://dpick\.net[^\s\)\*]*', t)
print(len(l), len(set(l)))
PY
```
기대: `두 수가 같음`

---

### P2-06. llms.txt 끝줄 IndexNow 키 노출 삭제 (812행)  `[P2 · open]`

- **원천**: AI-L8
- **영향 파일**: llms.txt (빌드 산출물) · llms.txt 생성기
- **대상 URL**: https://dpick.net/llms.txt
- **실측**: llms.txt 마지막 줄(812행)이 IndexNow 키와 키 파일 URL을 그대로 안내한다. 키 파일 자체는 유지하고 이 줄은 llms.txt에서 삭제한다.

**before**

*llms.txt 812행*

```text
812: - IndexNow 키: 5124302d8bcdd0b49d2738682268378f (https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt)
```

**after**

*적용 후*

```text
해당 줄 삭제 (IndexNow 키 줄 0건). 키 파일 https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt 은 그대로 200 유지
```

- **적용**: llms.txt 생성기에서 IndexNow 키 안내 줄을 뺀다. 배포 전이면 812행을 삭제한다(줄번호는 P0-01 적용 전 기준).
- **수용 기준**:
  - llms.txt에서 IndexNow·키 문자열 0건
  - 키 파일 200 유지
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`llms.txt 키 줄`

```bash
curl -s https://dpick.net/llms.txt | grep -c 'IndexNow'
```
기대: `0`

`키 파일 유지`

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt
```
기대: `200`

---

### P2-07. llms.txt /mn 슬래시 불일치 수정 (208행 https://dpick.net/mn -> /mn/)  `[P2 · open]`

- **원천**: AI-L9
- **영향 파일**: llms.txt (빌드 산출물) · llms.txt 생성기
- **대상 URL**: https://dpick.net/llms.txt
- **실측**: llms.txt 208행 몽골 링크가 https://dpick.net/mn(슬래시 없음)인데 sitemap·hreflang은 https://dpick.net/mn/다. /mn은 301 -> /mn/로 리다이렉트된다. 슬래시를 붙이고, 맨 도메인 링크도 https://dpick.net/로 통일한다.

**before**

*llms.txt 208행*

```text
208: - Монгол: https://dpick.net/mn
```

**after**

*적용 후*

```text
- Монгол: https://dpick.net/mn/
```

- **적용**: llms.txt의 /mn 링크에 끝 슬래시를 붙이고 맨 도메인 https://dpick.net은 https://dpick.net/로 쓴다.
- **수용 기준**:
  - llms.txt에 https://dpick.net/mn(슬래시 없음) 0건
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`/mn 슬래시`

```bash
curl -s https://dpick.net/llms.txt | grep -c 'https://dpick.net/mn[^/]'
```
기대: `0`

`리다이렉트 확인`

```bash
curl -sI https://dpick.net/mn | grep -iE '^HTTP|^location'
```
기대: `301 -> /mn/`

---

### P2-08. 놀이터 개수 표현 통일 — 화면 13/14/15가지 혼재와 llms-full "놀이터 15종"을 14로  `[P2 · open]`

- **원천**: AI-L10
- **영향 파일**: /playground 템플릿 문구·data-i18n · llms-full.txt (빌드 산출물) · llms.txt
- **대상 URL**: https://dpick.net/playground · https://dpick.net/llms-full.txt
- **실측**: 같은 /playground 페이지 안에 "13가지 재미"(data-i18n 포함), "14가지 재미", "15가지 재미"가 섞여 있다. llms.txt는 14종으로 통일됐지만 llms-full 3행은 "놀이터 15종", 65·214행은 "14종"이다. 실제 놀이터 도구는 14종이므로 화면·llms-full을 14로 통일한다.

**before**

*/playground 현재 혼재 문구*

```html
data-i18n="13가지 재미를 골라 보세요 · 무료 · 가입 없음">13가지 재미를 골라 보세요 · 무료 · 가입 없음
15가지 재미를 가입 없이 브라우저에서 바로
```

*llms-full.txt 3행 현재*

```text
> 디픽넷(DPick, https://dpick.net)은 대한민국의 공개 커뮤니티 인기글·제휴 핫딜·오늘의 쇼핑랭킹100·디픽매거진·공공데이터 코너(복지픽·청약픽·장바구니 물가픽·관광지·맛집픽·집값픽·문화픽·캠핑픽·뉴스픽)·금융·생활 계산기 26종·오락실 19종·놀이터 15종을 11개 언어 허브로 안내하는 무료 한국 생활 정보 큐레이션 사이트입니다.
```

**after**

*/playground 적용 후 문구*

```html
data-i18n="14가지 재미를 골라 보세요 · 무료 · 가입 없음">14가지 재미를 골라 보세요 · 무료 · 가입 없음
```

*llms-full.txt 3행 적용 후 (해당 구절)*

```text
… 금융·생활 계산기 26종·오락실 19종·놀이터 14종을 11개 언어 허브로 안내하는 …
```

- **적용**: /playground 템플릿의 "13가지 재미"·"15가지 재미"를 14가지로 통일한다(data-i18n 값 포함). llms-full 생성기의 놀이터 수를 14로 고친다.
- **수용 기준**:
  - /playground에서 "13가지"·"15가지" 0건, "14가지"만
  - llms-full·llms.txt 모두 놀이터 14종
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`/playground 13·15가지 잔존`

```bash
curl -s https://dpick.net/playground | grep -c -E '13가지 재미|15가지 재미'
```
기대: `0`

`llms-full 놀이터 수`

```bash
curl -s https://dpick.net/llms-full.txt | grep -c '놀이터 15종'
```
기대: `0`

---

### P2-09. /pickle ItemList에 numberOfItems:3과 누락된 fcn9p2ht3qdn 항목 추가  `[P2 · open]`

- **원천**: AI-S3
- **영향 파일**: /pickle 페이지 JSON-LD
- **대상 URL**: https://dpick.net/pickle
- **실측**:  /pickle의 ItemList(피클 초대 링크 자세히 보기)에 numberOfItems가 없고, 초대장 가이드 3장 중 fcn9p2ht3qdn이 빠져 2개만 들어 있다.

**before**

*/pickle ItemList 현재 (2개)*

```json
{"@type": "ItemList", "@id": "https://dpick.net/pickle#pickle-invite-guides", "name": "피클 초대 링크 자세히 보기", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "피클 초대 링크 — 한국 여행·생활 AI 도우미", "url": "https://dpick.net/pickle/wnf8f434xm4n"}, {"@type": "ListItem", "position": 2, "name": "피클 초대 링크 — 매일 아침 브리핑·생활 루틴 AI 파트너", "url": "https://dpick.net/pickle/fztwtr6bv69n"}]}
```

**after**

*/pickle ItemList 적용 후 (3개 + numberOfItems)*

```json
{"@type": "ItemList", "@id": "https://dpick.net/pickle#pickle-invite-guides", "name": "피클 초대 링크 자세히 보기", "numberOfItems": 3, "itemListElement": [{"@type": "ListItem", "position": 1, "name": "피클(Pickle) 초대장 — 잔일을 맡기는 개인 AI 비서", "url": "https://dpick.net/pickle/fcn9p2ht3qdn"}, {"@type": "ListItem", "position": 2, "name": "피클 초대 링크 — 한국 여행·생활, 내 언어로 부탁하는 AI 도우미", "url": "https://dpick.net/pickle/wnf8f434xm4n"}, {"@type": "ListItem", "position": 3, "name": "피클 초대 링크 — 아침 브리핑·일정·메일 정리를 맡기는 AI 개인비서", "url": "https://dpick.net/pickle/fztwtr6bv69n"}]}
```

- **적용**: /pickle 템플릿의 ItemList에 fcn9p2ht3qdn 항목을 넣고 numberOfItems를 3으로 맞춘다(가이드 3장 모두 포함).
- **수용 기준**:
  - /pickle ItemList numberOfItems=3, itemListElement 3개, 3개 URL 전부 200
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`ItemList 항목·개수`

```bash
curl -s https://dpick.net/pickle | grep -o '"numberOfItems":3' | head -1; curl -s https://dpick.net/pickle | grep -c 'pickle/fcn9p2ht3qdn'
```
기대: `numberOfItems 3, fcn9 링크 1+`

---

### P2-10. 계산기 SoftwareApplication 스키마가 정책·허브 페이지에 주입되는 것 제거 (/about·/terms·/privacy·/contact·/deals·/ranking·홈)  `[P2 · open]`

- **원천**: AI-S4
- **영향 파일**: 공통 JSON-LD 파셜(정책·허브·홈 템플릿)
- **대상 URL**: https://dpick.net/about · https://dpick.net/terms · https://dpick.net/privacy · https://dpick.net/contact · https://dpick.net/deals · https://dpick.net/ranking · https://dpick.net/
- **실측**: /about·/terms·/privacy·/contact·/deals·/ranking·홈 HTML에 url=https://dpick.net/calc인 SoftwareApplication 금융·생활 계산기 노드가 주입돼 있다(/copyright에는 없음). 계산기 페이지에만 남기고 무관 페이지에서는 제거한다.

**before**

*/about에 주입된 SoftwareApplication 노드 현재*

```json
{"@type": "SoftwareApplication", "@id": "https://dpick.net/#app", "name": "디픽넷 (DPick) 금융·생활 계산기", "url": "https://dpick.net/calc", "applicationCategory": "FinanceApplication", "applicationSubCategory": "Calculator", "operatingSystem": "Web", "inLanguage": "ko-KR", "isAccessibleForFree": true, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}}
```

**after**

*적용 후*

```text
정책·허브·홈 페이지 JSON-LD @graph에서 SoftwareApplication 노드 삭제. /calc·/calc/* 계산기 페이지에만 유지
```

- **적용**: 공통 JSON-LD 파셜에서 SoftwareApplication을 빼고 계산기 템플릿(/calc, /calc/*, /en/calc*)에서만 넣는다.
- **수용 기준**:
  - /about·/terms·/privacy·/contact·/deals·/ranking·홈에서 SoftwareApplication 0개
  - 계산기 상세(/calc/salary)에는 기존 WebApplication 유지
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`무관 페이지 SoftwareApplication`

```bash
for p in /about /terms /privacy /contact /deals /ranking /; do printf '%s ' $p; curl -s https://dpick.net$p | grep -c 'SoftwareApplication'; done
```
기대: `모두 0`

`계산기 상세 WebApplication 유지`

```bash
curl -s https://dpick.net/calc/salary | grep -c 'WebApplication'
```
기대: `1 이상`

---

### P2-11. 허브 CollectionPage에 dateModified 추가 (/festival·/recipe·/groceries·/hobby·/welfare·/realestate·/news·/camping·/tour)  `[P2 · open]`

- **원천**: AI-S5
- **영향 파일**: 허브 9곳 JSON-LD CollectionPage · 허브 템플릿
- **대상 URL**: https://dpick.net/festival · https://dpick.net/recipe · https://dpick.net/groceries · https://dpick.net/hobby · https://dpick.net/welfare
- **실측**: /festival·/recipe·/groceries·/hobby·/welfare·/realestate·/news·/camping·/tour 9곳 모두 CollectionPage에 dateModified가 없다. /calc에는 2026-12-30으로 이미 있다. 빌드일을 넣는다.

**before**

*/festival CollectionPage 현재 (dateModified 없음)*

```json
{"@type": "CollectionPage", "@id": "https://dpick.net/festival#page", "name": "디픽넷 축제 — 2027 겨울 축제 가이드 | 디픽넷 (DPick)", "description": "2027 겨울 축제 일정·장소·요금·체험 프로그램을 한눈에. 얼음나라화천 산천어축제(2027년 1월 9일~31일)의 얼음낚시·루어낚시·맨손잡기 요금과 화천사랑상품권·교환권, 방문 전 확인사항을 정리했습니다.", "url": "https://dpick.net/festival", "inLanguage": "ko-KR", "isPartOf": {"@type": "WebSite", "name": "디픽넷 (DPick)", "url": "https://dpick.net/"}, "breadcrumb": {"@id": "https://dpick.net/festival#breadcrumb"}}
```

**after**

*적용 후 (각 허브 CollectionPage에 1줄 추가)*

```json
"dateModified": "2026-12-31T00:00:00+09:00"  // 빌드일(KST 00:00)로 생성
```

- **적용**: 허브 템플릿의 CollectionPage 노드에 dateModified를 빌드일로 넣는다.
- **수용 기준**:
  - 9개 허브 CollectionPage dateModified 존재
  - 날짜가 최신 빌드일
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`허브 dateModified`

```bash
for p in /festival /recipe /groceries /hobby /welfare /realestate /news /camping /tour; do printf '%s ' $p; curl -s https://dpick.net$p | grep -c '"dateModified"'; done
```
기대: `모두 1 이상`

---

### P2-12. 다국어 페이지 WebSite·Organization @id 충돌 해소 (/en/·/th/ 등 로케일별 @id 분리 또는 전역 값 통일)  `[P2 · open]`

- **원천**: AI-S6
- **영향 파일**: 다국어 홈·서브페이지 공통 JSON-LD 파셜
- **대상 URL**: https://dpick.net/en/ · https://dpick.net/th/ · https://dpick.net/
- **실측**: /en/ 홈이 ko 홈과 같은 @id(https://dpick.net/#website, #organization)를 inLanguage=en·name=DPick.net (DPick)으로 다시 정의한다. /th/ 홈도 같은 @id에 inLanguage=th-TH다. 언어별 @id(/en/#website 등)로 분리하고 해당 로케일 페이지 안의 isPartOf 참조도 함께 바꾼다.

**before**

*ko·en WebSite 노드 현재 (같은 @id, 다른 name·inLanguage)*

```json
[{"@id": "https://dpick.net/#website", "name": "디픽넷 (DPick)", "inLanguage": "ko-KR"}, {"@id": "https://dpick.net/#website", "name": "DPick.net (DPick)", "inLanguage": "en"}]
```

*th WebSite 현재*

```json
{"@id": "https://dpick.net/#website", "name": "DPick.net (DPick)", "inLanguage": "th-TH"}
```

**after**

*적용 후 (로케일별 @id — 예: en)*

```json
{"@type": "WebSite", "@id": "https://dpick.net/en/#website", "name": "DPick.net (DPick)", "inLanguage": "en-US", "url": "https://dpick.net/en/", "isPartOf": {"@id": "https://dpick.net/en/#organization"}}
(같은 로케일 페이지의 isPartOf·publisher @id도 https://dpick.net/en/#organization·#website로 통일. ko는 기존 https://dpick.net/#website·#organization 유지)
```

- **적용**: 언어별 루트 엔티티 @id를 /#website·#organization(ko), /en/#website·#organization, /th/#website·#organization … 로 분리하고 그 로케일의 모든 페이지에서 참조 @id를 맞춘다. 전역 통일을 택하면 모든 언어 노드의 name·inLanguage를 같은 값으로 맞춘다.
- **수용 기준**:
  - 로케일별 루트 엔티티 @id가 서로 다르고, 페이지 안 참조 @id가 모두 존재하는 노드를 가리킨다(깨진 참조 0)
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`en·ko @id 분리 확인`

```bash
for p in / /en/ /th/; do printf '%s ' $p; curl -s https://dpick.net$p | grep -o '"@id": "https://dpick.net/[a-z/]*#website"' | head -1; done
```
기대: `ko=https://dpick.net/#website, en=https://dpick.net/en/#website, th=https://dpick.net/th/#website`

---

### P2-13. WebSite.description 확장 — 공공데이터 8코너·계산기 66종·놀이터·오락실·11개 언어 허브 반영  `[P2 · open]`

- **원천**: AI-S7
- **영향 파일**: 홈 JSON-LD WebSite.description (ko/en/th 등)
- **대상 URL**: https://dpick.net/
- **실측**: ko 홈 WebSite.description이 "커뮤니티 인기글·핫딜·경제 뉴스·디픽매거진·금융 계산기 26종을 한곳에서 제공하는 종합 커뮤니티 큐레이션 플랫폼"(62자)으로, llms.txt 첫 문단 요약(공공데이터 8코너·놀이터·오락실·11개 언어)과 어긋난다.

**before**

*ko 홈 WebSite.description 현재*

```text
커뮤니티 인기글·핫딜·경제 뉴스·디픽매거진·금융 계산기 26종을 한곳에서 제공하는 종합 커뮤니티 큐레이션 플랫폼
```

**after**

*ko 홈 WebSite.description 제안*

```text
커뮤니티 인기글·핫딜·오늘의 쇼핑랭킹100·디픽매거진·공공데이터 8코너(복지픽·청약픽·장바구니 물가픽·관광지·맛집픽·집값픽·문화픽·캠핑픽·뉴스픽)·금융·생활 계산기 26종·영문 계산기 40종·놀이터 14종·오락실 19종·11개 언어 허브를 한곳에서 제공하는 무료 한국 생활 정보 큐레이션 사이트
```

- **적용**: 홈 WebSite.description을 llms.txt 첫 요약과 같은 내용으로 바꾼다(영문 등 다른 로케일도 같은 항목을 그 언어로).
- **수용 기준**:
  - WebSite.description에 공공데이터 8코너·계산기 26+40·놀이터·오락실·11개 언어가 반영
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`description 확인`

```bash
curl -s https://dpick.net/ | grep -o '"@type": "WebSite"[^}]*' | grep -o '"description": "[^"]*' | head -1
```
기대: `공공데이터 8코너·계산기·놀이터·11개 언어 포함`

---

### P2-14. 기사 Article JSON-LD 정리 — description 말줄임(…), keywords 제목 반복, 계산기 Article dateModified 고정  `[P2 · open]`

- **원천**: AI-S8
- **영향 파일**: 기사 JSON-LD Article 생성기 · 계산기 상세 Article dateModified
- **대상 URL**: https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027 · https://dpick.net/calc/salary
- **실측**: 기사 Article description이 문장 중간에서 …로 잘린다(예: 혼인지원금 기사 "…신청·지급은 하반기" 뒤 …). keywords에는 카테고리·제목이 그대로 반복된다("디픽매거진, 디픽넷, DPick, 디픽매거진, {제목}"). 계산기 상세 Article의 dateModified는 2026-12-22로 고정돼 있다.

**before**

*기사 Article 현재 (description·keywords)*

```json
{"description": "2027년 1월 1일 이후 혼인신고한 부부에게 1인당 50만 원, 부부 100만 원의 혼인지원금이 1회 지급될 예정입니다. 소득·연령 무관, 2027년 하반기 신청·지급 예정. 기존 혼인세액공제는 2026년 12월 31일 신고분까지 1인당 50만 원. 지급 근거와 일정, 신청…", "keywords": "디픽매거진, 디픽넷, DPick, 디픽매거진, 2027년 혼인신고하면 부부 100만 원 '혼인지원금' — 1월 1일 신고분부터, 신청·지급은 하반기", "dateModified": "2026-12-31T08:15:00Z"}
```

*계산기 상세 Article 현재 (예: /calc/salary)*

```json
{"dateModified": "2026-12-22T00:00:00+09:00", "inLanguage": "ko-KR"}
```

**after**

*적용 규칙*

```text
1) Article.description: 원문 문장을 …로 자르지 말고 마지막 완결 문장 경계에서 끝낸다(155자 이하). 잘린 문장이면 완결 문장으로 다시 쓴다.
2) keywords: "디픽매거진, 디픽넷, DPick, 디픽매거진, {제목}"처럼 카테고리·제목을 반복하지 말고 실제 키워드 3~6개만 중복 없이 적는다.
   예: "2027 혼인지원금, 혼인신고, 부부 100만 원, 정부혜택, 신청 일정"
3) 계산기 Article.dateModified: 고정 2026-12-22 대신 그 계산기의 실제 갱신일(요율·법령 반영일)을 쓴다.
4) 기사 Article.dateModified: 기사 수정 시각(현재 marriage 기사 2026-12-31T08:15:00Z 정상)
```

- **적용**: 기사 JSON-LD 생성기에서 description·keywords·dateModified를 위 규칙으로 생성한다. 본문 데이터의 summary가 길면 문장 경계 절단 함수를 공용으로 쓴다.
- **수용 기준**:
  - 기사 Article.description이 …로 끝나는 기사 0편
  - keywords에 제목 전체가 그대로 들어간 기사 0편
  - 계산기 Article.dateModified가 고정값 2026-12-22가 아님
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`… 로 끝나는 기사 description (표본)`

```bash
curl -s https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027 | grep -o '"@type": "Article"[^}]*"description": "[^"]*' | grep -c '…'
```
기대: `0`

`keywords 제목 반복 (표본)`

```bash
curl -s https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027 | grep -o '"keywords": "[^"]*' | head -1
```
기대: `제목 전체 반복 없음`

---

### P2-15. [선택] robots.txt에 검색형·사용자요청형 AI 봇 4종 명시 (현재도 * Allow로 허용 중)  `[P2 · optional]`

- **원천**: AI-robots-P2
- **영향 파일**: robots.txt (빌드 산출물) · robots.txt 템플릿
- **대상 URL**: https://dpick.net/robots.txt
- **실측**: robots.txt에 ClaudeBot·PerplexityBot·OAI-SearchBot·Google-Extended·ChatGPT-User·GPTBot·Googlebot은 명시돼 있으나 Claude-SearchBot·Claude-User·Perplexity-User·Bingbot은 명시가 없다. 모두 User-agent: * Allow로 이미 허용 중이라 효과 차이는 0이다. robots.txt는 max-age 14400(4시간) 캐시라 수정 시 캐시 퍼지를 권장한다.

**before**

*robots.txt 현재 — Anthropic·Perplexity 구간*

```text
User-agent: ClaudeBot
Allow: /
Disallow: /dpickuna

User-agent: PerplexityBot
Allow: /
Disallow: /dpickuna
```

**after**

*추가할 블록 (선택)*

```text
# Anthropic — 검색·사용자 요청 열람
User-agent: Claude-SearchBot
Allow: /
Disallow: /dpickuna

User-agent: Claude-User
Allow: /
Disallow: /dpickuna

# Perplexity — 사용자 요청 열람
User-agent: Perplexity-User
Allow: /
Disallow: /dpickuna

# Microsoft — Copilot 검색 인덱스
User-agent: Bingbot
Allow: /
Disallow: /dpickuna
```

- **적용**: robots.txt 템플릿에 위 4블록을 추가한다(현재도 * 규칙으로 허용 중). 배포 후 Cloudflare 캐시 퍼지.
- **수용 기준**:
  - robots.txt에 4개 User-agent 명시
  - 모두 Allow: / · Disallow: /dpickuna
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`봇 명시 확인`

```bash
for b in Claude-SearchBot Claude-User Perplexity-User Bingbot; do printf '%s ' $b; curl -s https://dpick.net/robots.txt | grep -c "User-agent: $b"; done
```
기대: `각 1`

---

### P2-16. [선택] 홈·허브 <head>에 llms.txt alternate 링크 추가 (AI 크롤러 발견성 보강)  `[P2 · optional]`

- **원천**: AI-llms-link-P2
- **영향 파일**: 홈·허브 공통 <head> 파셜
- **대상 URL**: https://dpick.net/ · https://dpick.net/calc
- **실측**: 홈·허브 <head>에 llms.txt를 가리키는 <link rel="alternate" type="text/markdown" href="/llms.txt">가 없다. 필수는 아니지만 AI 크롤러 발견성을 보강한다.

**before**

*<head> 현재 관련 링크 없음*

```text
(llms.txt alternate 링크 0건)
```

**after**

*<head>에 추가할 1줄*

```html
<link rel="alternate" type="text/markdown" href="https://dpick.net/llms.txt" />
```

- **적용**: 홈·허브 공통 <head>에 위 1줄을 추가한다.
- **수용 기준**:
  - 홈·주요 허브 HTML에 llms.txt alternate 링크 1개
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`링크 확인`

```bash
curl -s https://dpick.net/ | grep -c 'rel="alternate" type="text/markdown" href="https://dpick.net/llms.txt"'
```
기대: `1`

---

### P2-17. [결정 필요] x-default 정책 — 현재 항상 ko / (국제 방문자에게 한국어) 유지·/en/ 전환·언어 안내 배너 중 선택  `[P2 · decision]`

- **원천**: I18N-P2-2
- **영향 파일**: hreflang x-default 블록(사이트맵 161그룹·HTML) · 홈 언어 안내 배너(선택)
- **대상 URL**: https://dpick.net/ · https://dpick.net/en/
- **실측**: 규격 위반은 아니다. 그러나 x-default가 항상 ko(/ 또는 그룹의 ko URL)라, dp-geo=INTL 응답을 받는 국제 방문자에게 기본으로 한국어를 준다. 선택지: (A) 현행 유지, (B) 글로벌 그룹 x-default를 /en/로, (C) 현행 유지 + /에서 dp-geo=INTL일 때 언어 안내 배너 노출. 운영자 결정이 필요하다.

**before**

*현재 x-default (홈 그룹)*

```html
<link rel="alternate" hreflang="x-default" href="https://dpick.net/" />
```

**after**

*선택지 B 예시 (홈 그룹만 — 전 161그룹은 그룹별 ko/en 쌍에 맞춰 결정)*

```html
<link rel="alternate" hreflang="x-default" href="https://dpick.net/en/" />
```

- **적용**: 결정 전에는 손대지 않는다. B를 고르면 홈 그룹을 포함한 161개 hreflang 그룹의 HTML·사이트맵 x-default를 함께 바꿔야 한다(한쪽만 고치면 상호참조 불일치). C를 고르면 _worker.js의 dp-geo=INTL 응답에 배너 1개만 추가한다.
- **수용 기준**:
  - 선택한 정책이 HTML·사이트맵 x-default에 일관 적용
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`홈 x-default 현재값`

```bash
curl -s https://dpick.net/ | grep -o 'hreflang="x-default" href="[^"]*'
```
기대: `현재 https://dpick.net/`

---

### P2-18. 홈 11종에 mp-langbar(언어 전환) 추가 — ko 홈은 다른 로케일로 가는 링크 0개  `[P2 · open]`

- **원천**: I18N-P2-3
- **영향 파일**: 홈 11개 템플릿 · ko 홈 헤더/푸터
- **대상 URL**: https://dpick.net/ · https://dpick.net/en/
- **실측**: mp-langbar는 가이드·계산기·pickle 템플릿에만 있다. 홈 11종에는 없고, ko 홈 /은 다른 로케일로 가는 링크가 본문·footer·메뉴에 0개다("English"/"日本語" 문자열 0). 각 홈에 가이드 페이지와 같은 mp-langbar 11개 언어 링크를 넣는다.

**before**

*ko 홈 현재 — 언어 전환 링크 0*

```text
href="/en/" 등 10개 로케일 링크 0 · mp-langbar 없음
```

**after**

*ko 홈에 넣을 mp-langbar (11개 언어, 현재 언어 aria-current)*

```html
<nav class="mp-langbar" aria-label="Language"><a href="/" hreflang="ko" lang="ko" aria-current="page">한국어</a><a href="/en/" hreflang="en" lang="en">English</a><a href="/ja/" hreflang="ja" lang="ja">日本語</a><a href="/zh/" hreflang="zh" lang="zh">中文</a><a href="/th/" hreflang="th" lang="th">ไทย</a><a href="/lo/" hreflang="lo" lang="lo">ລາວ</a><a href="/km/" hreflang="km" lang="km">ភាសាខ្មែរ</a><a href="/fr/" hreflang="fr" lang="fr">Français</a><a href="/ru/" hreflang="ru" lang="ru">Русский</a><a href="/vi/" hreflang="vi" lang="vi">Tiếng Việt</a><a href="/mn/" hreflang="mn" lang="mn">Монгол</a></nav>
```

*다른 로케일 홈에서는 자기 언어에 aria-current="page" 위치를 옮김*

```text
예: /en/ 홈은 English 링크에 aria-current="page", 한국어 링크는 그대로 "/"
```

- **적용**: 홈 11종 템플릿의 헤더(브랜드 옆) 또는 footer에 mp-langbar를 넣는다. 각 로케일 홈에서 자기 언어 링크에 aria-current="page"를 단다.
- **수용 기준**:
  - 홈 11종 모두 mp-langbar 11링크, 각 홈 자기 언어 링크 1개 aria-current
  - ko 홈에서 다른 로케일 링크 10개
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`ko 홈 로케일 링크 수`

```bash
curl -s https://dpick.net/ | grep -c 'class="mp-langbar"'
```
기대: `1`

`en 홈 mp-langbar`

```bash
curl -s https://dpick.net/en/ | grep -o 'href="/[a-z]*/"' | sort -u | wc -l
```
기대: `10 이상`

---

### P2-19. 로컬라이즈 페이지 main-nav의 ?lang= noindex 링크 정리 — /en/calc 생기면 /calc?lang=en -> /en/calc  `[P2 · open]`

- **원천**: I18N-P2-4
- **영향 파일**: 로컬라이즈 서브템플릿 main-nav · 로컬라이즈 홈 nav(해당 시)
- **대상 URL**: https://dpick.net/en/esim-korea
- **실측**: /en/esim-korea main-nav가 /community?lang=en·/deals?lang=en·/ranking?lang=en·/original?lang=en·/calc?lang=en으로 연결한다. 이 URL들은 200이지만 noindex·canonical 한국어·html lang=ko다. 로컬라이즈 허브가 있는 섹션은 그 URL로 보내고, 없는 섹션만 현행을 유지한다. P1-05로 /en/calc가 생기면 /calc?lang=en은 /en/calc로 바꾼다.

**before**

*/en/esim-korea main-nav 현재*

```html
<nav class="main-nav art-nav" aria-label="DPick home"><a class="nav-link" href="/community?lang=en">Community</a><a class="nav-link" href="/deals?lang=en">Hot Deals</a><a class="nav-link" href="/ranking?lang=en">Shopping Ranking 100</a><a class="nav-link" href="/original?lang=en">DPick Magazine</a><a class="nav-link" href="/calc?lang=en">Calculators</a><a class="nav-link nav-arcade" href="/arcade">Arcade</a><a class="nav-link nav-extra" href="/playground">Playground</a><a class="nav-link nav-extra" href="/recipe">Recipe</a><a class="nav-link nav-extra" href="/hobby">Hobby</a><a class="nav-link nav-extra" href="/festival">Festival</a></nav>
```

**after**

*main-nav 적용 후 (허브가 생긴 섹션만 교체)*

```html
<nav class="main-nav art-nav" aria-label="DPick home"><a class="nav-link" href="/community?lang=en">Community</a><a class="nav-link" href="/deals?lang=en">Hot Deals</a><a class="nav-link" href="/ranking?lang=en">Shopping Ranking 100</a><a class="nav-link" href="/original?lang=en">DPick Magazine</a><a class="nav-link" href="/en/calc">Calculators</a><a class="nav-link nav-arcade" href="/arcade">Arcade</a><a class="nav-link nav-extra" href="/playground">Playground</a><a class="nav-link nav-extra" href="/recipe">Recipe</a><a class="nav-link nav-extra" href="/hobby">Hobby</a><a class="nav-link nav-extra" href="/festival">Festival</a></nav>
```

- **적용**: /calc?lang=en 링크만 /en/calc로 바꾼다(P1-05 적용 후). 다른 섹션은 로컬라이즈 허브가 생길 때 하나씩 교체한다.
- **수용 기준**:
  - /en/esim-korea main-nav에 /en/calc 링크 1개
  - 나머지 ?lang= 링크는 문서화된 현행 유지
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`main-nav /en/calc`

```bash
curl -s https://dpick.net/en/esim-korea | grep -o 'href="/en/calc"' | head -1
```
기대: `/en/calc`

---

### P2-20. URL 변형 정리 — /ko/·/ko 301 -> /, /EN/ 301 -> /en/, zh 표기 정책 문서화  `[P2 · open]`

- **원천**: I18N-P2-5
- **영향 파일**: _worker.js 라우팅(정규화 규칙)
- **대상 URL**: https://dpick.net/ko/ · https://dpick.net/EN/ · https://dpick.net/zh-CN/
- **실측**: 실측: /ko/·/ko -> 404(기본 로케일 접두 없음), /EN/ -> 200(본문 /en/ 동일·canonical https://dpick.net/en/), /zh-CN/ -> 404(hreflang=zh, <html lang="zh-CN">), /zh-tw/ -> 301 /zh/ 정상. /ko/·/ko는 301 /로, /EN/은 301 소문자 /en/로 정규화한다. zh는 현행(hreflang=zh, html lang=zh-CN)을 유지하고 문서화하거나 hreflang을 zh-Hans로 맞춘다(규격 위반 아님).

**before**

*실측 응답*

```text
GET /ko/ -> 404
GET /ko -> 404
GET /EN/ -> 200 (canonical https://dpick.net/en/)
GET /zh-CN/ -> 404
GET /zh-tw/ -> 301 -> /zh/
```

**after**

*적용 후 응답*

```text
GET /ko/ -> 301 -> https://dpick.net/
GET /ko -> 301 -> https://dpick.net/
GET /EN/ -> 301 -> https://dpick.net/en/
GET /zh-tw/ -> 301 -> /zh/
zh 표기: hreflang=zh + html lang=zh-CN 유지(문서화) 또는 hreflang=zh-Hans로 통일
```

- **적용**: _worker.js에서 경로 대소문자·/ko 접두를 정규화해 301을 돌려준다. zh 표기는 둘 중 하나를 골라 HTML·hreflang·사이트맵에 동일하게 쓴다.
- **수용 기준**:
  - /ko/·/ko·/EN/ 모두 301, 목적지 200
  - /zh/ 그룹의 hreflang·html lang 표기 일관
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`리다이렉트 확인`

```bash
for p in /ko/ /ko /EN/ /zh-tw/; do printf '%s ' $p; curl -sI https://dpick.net$p | grep -iE '^HTTP|^location' | tr '\n' ' '; echo; done
```
기대: `/ko//ko -> 301 /, /EN/ -> 301 /en/, /zh-tw/ -> 301 /zh/`

---

### P2-21. [결정·문서화] /en/playground·/ja/playground·/th/playground — 200 noindex + 한국어 본문 유지 vs 301 -> /playground?lang=  `[P2 · decision]`

- **원천**: I18N-P2-6
- **영향 파일**: _worker.js 라우팅 또는 번역 템플릿
- **대상 URL**: https://dpick.net/en/playground · https://dpick.net/ja/playground · https://dpick.net/th/playground
- **실측**: /en/playground·/ja/playground·/th/playground는 200·noindex,follow·<html lang> 일치, canonical self지만 본문은 한국어(한국어 토큰 1,521)다. noindex라 색인 위험은 없다. 301 -> /playground?lang=en(noindex)로 보내거나 현행을 문서화한다.

**before**

*실측 상태*

```text
HTTP 200 · robots noindex, follow · <html lang="en|ja|th"> · 본문 한국어 1,521토큰 · canonical self
```

**after**

*선택지*

```text
A) 현행 유지 + 문서화(권장 — 둘 다 noindex, 비용 0)
B) 301 -> /playground?lang=en|ja|th
```

- **적용**: A를 택하면 _worker.js 상수·문서에 현행 상태를 기록한다. B를 택하면 세 경로를 301로 돌린다.
- **수용 기준**:
  - 선택한 정책대로 3개 경로 상태 고정
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`3개 경로 상태·robots`

```bash
for p in /en/playground /ja/playground /th/playground; do printf '%s ' $p; curl -s -o /dev/null -w '%{http_code} ' https://dpick.net$p; curl -s https://dpick.net$p | grep -o 'name="robots" content="[^"]*' | head -1; done
```
기대: `200 + noindex,follow (또는 301)`

---

### P2-22. [결정·문서화] /en/pickle 301 -> /pickle?lang=en(noindex), /en/deals 404 — 섹션 허브는 ko만 색인  `[P2 · decision]`

- **원천**: I18N-P2-7
- **영향 파일**: _worker.js 라우팅 또는 /en/pickle 허브 신설
- **대상 URL**: https://dpick.net/en/pickle · https://dpick.net/en/deals
- **실측**: 개별 초대장 랜딩 /en/pickle/<code> 등 11개 언어는 200·hreflang 12줄·pi-langs 스위처로 정상이다. 그러나 섹션 허브 /en/pickle은 301 -> /pickle?lang=en(noindex), /en/deals는 404다. 허브는 ko만 색인하는 현행 구조를 문서화하거나, /en/pickle을 200 영어 허브로 만든다.

**before**

*실측 응답*

```text
GET /en/pickle -> 301 -> https://dpick.net/pickle?lang=en (200, noindex)
GET /en/deals -> 404
```

**after**

*선택지*

```text
A) 현행 유지 + 문서화(개별 초대장 랜딩 11개 언어는 이미 정상)
B) /en/pickle 200 영어 허브 신설(초대장 3장 카드)
```

- **적용**: A면 문서화만, B면 /en/pickle 허브 템플릿을 만들어 index,follow·self-canonical·hreflang으로 낸다.
- **수용 기준**:
  - 선택한 정책대로 /en/pickle·/en/deals 상태 고정
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`상태 확인`

```bash
curl -sI https://dpick.net/en/pickle | grep -iE '^HTTP|^location'; curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/en/deals
```
기대: `301(또는 200 허브) / 404(또는 허브)`

---

### P2-23. /en/korean-name-generator h1 공백 누락 수정 ("Korean Name Generator150 names…")  `[P2 · open]`

- **원천**: I18N-P2-8
- **영향 파일**: /en/korean-name-generator 템플릿 h1
- **대상 URL**: https://dpick.net/en/korean-name-generator
- **실측**: /en/korean-name-generator의 h1이 "Korean Name Generator<span>150 names with Hanja & pronunciation</span>"라 공백 없이 이어 붙는다(제목과 부제).

**before**

*h1 현재*

```html
<h1 id="page-title">Korean Name Generator<span>150 names with Hanja &amp; pronunciation</span></h1>
```

**after**

*h1 적용 후*

```html
<h1 id="page-title">Korean Name Generator <span>150 names with Hanja &amp; pronunciation</span></h1>
```

- **적용**: h1의 span 앞에 공백 1칸(또는 CSS gap/margin)을 넣는다.
- **수용 기준**:
  - h1 텍스트가 "Korean Name Generator 150 names …"로 공백 분리
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`h1 확인`

```bash
curl -s https://dpick.net/en/korean-name-generator | grep -o '<h1[^>]*>.*</h1>' | head -1
```
기대: `Korean Name Generator <span>150 names…`

---

### P2-24. JSON-LD inLanguage 값 통일 — en / en-US / th-TH 혼재 정리 (로케일별 BCP-47 하나로)  `[P2 · open]`

- **원천**: I18N-P2-9
- **영향 파일**: 다국어 페이지 JSON-LD 생성기
- **대상 URL**: https://dpick.net/en/ · https://dpick.net/th/ · https://dpick.net/en/calc/living-cost · https://dpick.net/en/articles/osaka-amazing-pass-guide
- **실측**: /en/ 홈 WebSite inLanguage=en, /en/calc/living-cost Article·FAQPage inLanguage=en-US, /en/articles/* inLanguage=en-US, /th/ 홈 WebSite inLanguage=th-TH로 섞여 있다.

**before**

*실측 inLanguage 혼재*

```text
/en/ 홈: en
/en/calc/living-cost: en-US
/en/articles/*: en-US
/th/ 홈: th-TH
ko: ko-KR
```

**after**

*통일안 (BCP-47)*

```text
ko-KR · en-US · ja-JP · zh-CN · th-TH · lo-LA · km-KH · fr-FR · ru-RU · vi-VN · mn-MN
```

*생성기 규칙*

```text
locale → inLanguage 맵 1개를 두고 모든 JSON-LD 노드(WebSite·Article·FAQPage·CollectionPage)에 같은 값을 쓴다.
```

- **적용**: 로케일별 inLanguage 맵을 만들어 모든 JSON-LD 노드에 같은 값을 적용한다.
- **수용 기준**:
  - 같은 로케일 페이지의 모든 inLanguage가 한 값으로 일치
- **검증 명령** (아래 블록의 명령을 그대로 실행)

`en 페이지 inLanguage 값`

```bash
for p in /en/ /en/calc/living-cost /en/articles/osaka-amazing-pass-guide; do printf '%s ' $p; curl -s https://dpick.net$p | grep -o '"inLanguage": "[^"]*"' | sort -u | tr '\n' ' '; echo; done
```
기대: `모두 en-US`

---

## 3. 적용 안내

- **순서**: P0 -> P1 -> P2 (각 항목의 order 필드 오름차순). 같은 파일을 여러 항목이 고치므로 아래 fileEditIndex의 행 번호는 20:06 스냅샷 기준이며, 앞선 항목 적용 후 줄 번호가 이동할 수 있음.
- **사전 조건**: 각 before 스니펫이 현재 라이브/생성기와 일치하는지 먼저 확인한다. 다르면 그 항목만 건너뛰고 보고한다(이미 해소됐거나 다른 배포가 선행된 것).
- **추가 전용**: 이 문서는 `modu-kr/dpick-assets` `data/`에만 추가했다. `manifest.json`·라이브 무변경.

### 중복·충돌 메모
- P0-01의 22줄 삭제는 data/dpick-adsense-final-polish-patch-20261231.json FP-4b와 같은 목록이다 — 한 번만 적용.
- P1-11의 /calc FAQPage는 감사 5-4 완성안. /original 상단 요약은 data/dpick-adsense-eeat-max-spec-20261231.json CP-6과 함께 적용 가능(충돌 없음).
- P1-04의 ko 기사 title/desc 패치는 data/dpick-seo-meta-length-patch-20261231.json(seoTitle·seoDescription)와 대상 언어가 달라 겹치지 않음.
- P1-12 IndexNow 제출은 data/dpick-search-indexing-pack-20261231.json의 payloadDraft(T1~T7)를 그대로 사용.

### 파일별 편집 인덱스

| 파일 | 관련 항목 |
|---|---|
| llms.txt 생성기/산출물 | P0-01, P0-02, P1-06, P1-07, P1-08, P1-09, P2-05, P2-06, P2-07, P2-08 |
| llms-full.txt 생성기/산출물 | P0-02, P1-06, P1-08, P2-08 |
| 홈 템플릿 11종 | P0-03, P0-04, P1-05, P2-17, P2-18 |
| 가이드·계산기·아티클 서브템플릿 | P1-01, P1-04, P2-19, P2-24 |
| 정책 페이지 10개 | P1-02, P2-10 |
| 놀이터 게임 12 + /arcade | P1-03, P2-08 |
| 기사 JSON-LD/템플릿 | P1-10, P1-11, P2-11, P2-14 |
| /pickle | P2-09 |
| /en/korean-name-generator | P1-04, P2-23 |
| /calc·/en/calc | P1-05, P1-11, P2-10 |
| sitemap.xml / sitemap-index.xml / sitemap-detail-groceries.xml | P0-04, P1-02, P1-03, P1-05, P2-01, P2-03 |
| rss.xml 생성기 | P2-02 |
| robots.txt | P2-15 |
| scripts/indexnow_submit.py (비공개 저장소) | P1-12 |
| _worker.js 라우팅 | P1-05, P2-20, P2-21, P2-22 |
| JSON-LD 공통 파셜 | P2-10, P2-12, P2-13, P2-24 |

### 조치 없음(정상·회귀 감시만)
- I18N-P2-11: sitemap.xml ko URL 745개 중 hreflang 주석 49개 — 나머지 696개는 번역판이 없는 단일 언어 페이지라 정상(조치 없음).
- I18N PASS: 167 URL hreflang 상호참조 100%·자기참조 100%·x-default 100%, hreflang 목적지 76개 전부 200, canonical 167/167 self, html lang 167/167 일치, 다국어 홈 SSR 한국어 토큰 0 — 회귀 감시만.
- AI PASS: robots.txt AI 검색·인용 봇 허용(차단은 /dpickuna뿐), JSON-LD 파싱 오류 0, FAQPage가 있는 페이지는 화면 문구와 100% 일치 — 회귀 감시만.

## 4. 검증 요약

- 필수 필드 누락: 0건
- 원천 참조 매핑: 46/46 (누락 0)
- P0-01 llms.txt 22줄 삭제 후: 812 -> 790줄 · 194720 -> 186916 B · SHA-256 `6fae39958a5ae2cb3dfe8fa052a59944af500ebebe44322bf80833eab76906bf`
- P1-04 재작성 예시 5건: title<=60 전부 True · desc<=155 전부 True
- P1-06 llms-full에 추가할 영문 계산기 18줄(49~66번)
- 토큰 스캔(내부 명칭·거주지명·가격 최상급·PII): internalNames=0, priceSuperlative=0, residenceLocality=0, pressOutlet=0, piiEmail=0, piiPhone=0

## 5. 출처
- https://dpick.net/llms.txt
- https://dpick.net/llms-full.txt
- https://dpick.net/sitemap.xml
- https://dpick.net/sitemap-index.xml
- https://dpick.net/sitemap-detail-groceries.xml
- https://dpick.net/robots.txt
- https://dpick.net/rss.xml
- https://dpick.net/en/
- https://dpick.net/th/
- https://dpick.net/calc
- https://dpick.net/pickle
- tmpwork/dpick-i18n-seo-audit-20261231.md
- tmpwork/dpick-ai-search-audit-20261231.md
- data/dpick-search-indexing-pack-20261231.json
- https://www.indexnow.org/documentation

