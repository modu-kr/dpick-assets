# 🔎 디픽넷 검색엔진 색인 준비 실측 + 즉시 제출 팩 — 2026-12-31

- 사이트: https://dpick.net
- 생성: 2026-12-31 20:20 KST · 실측: 2026-12-31 20:06~20:12 KST · 상태: **스테이징 문서 전용(라이브·manifest.json 무변경)**
- 라이브 빌드: `a194` (/copyright 주석 "a194 P0-3" · /playground/onthisday 410 · 정적 자산 쿼리 v=20261230a193(a194 배포 때 자산 쿼리는 그대로))
- 짝 파일: `data/dpick-search-indexing-pack-20261231.json` (schema `dpick-pack/search-indexing-pack-v1`) — 863개 전체 URL 목록·IndexNow payload 본문·이슈 8건이 들어 있다.

> 읽기 전용 실측 + 제출 목록·payload 초안만 담았다. **콘솔 로그인·IndexNow POST 같은 실제 제출은 하지 않았다.** 라이브 `data/articles.json`·`data/manifest.json`도 건드리지 않았다.

## 1. 한눈에

| 항목 | 실측 | 판정 |
|---|---|---|
| `sitemap.xml` | 200 · 206,642B · **640 URL** (기사 425 + 비기사 215) | 정상 |
| `sitemap-index.xml` | 200 · 840B · 하위 5종(전부 200) | 정상, child lastmod 1건 하루 늦음(SEI-3) |
| 합계 | **863 URL** (중복 0) | 정상 |
| `robots.txt` | 200 · 1,265B · AI 검색봇 8종 허용 · `Sitemap:` 2줄 | 정상 |
| `rss.xml` | 200 · 52,689B · item 60개 | 58/60 sitemap 안 · noindex 2건 섞임(SEI-4) |
| `llms.txt` | 200 · 194,720B · 813줄 · URL 590개 | 기사 447개 중 22개가 noindex(기존 FP-4b 중복, SEI-5) |
| `ads.txt` | 200 · 139B | 정상 |
| IndexNow 키 파일 | `dpick.net/<key>.txt` **200** · dpick.pages.dev도 200 · 32B = 키 문자열 일치 | 사용 가능 |
| `feed.xml`·`indexnow.txt` | 404 | 정상(키 파일명은 32자리 hex) |
| 색인 호스트 | `http://`·`www.`·`pages.dev` 루트 → 301 `https://dpick.net/` | 정상 |
| Google·Naver 소유 확인 | 홈 HTML에 `google-site-verification`·`naver-site-verification` 메타 있음 | 콘솔 연결 가능 |

## 2. 사이트맵 구성

| 사이트맵 | URL | 비고 |
|---|---:|---|
| `sitemap.xml` | 640 | |
| `sitemap-detail-groceries.xml` | 73 | |
| `sitemap-detail-scholarship.xml` | 22 | |
| `sitemap-detail-realestate.xml` | 57 | |
| `sitemap-detail-culture.xml` | 71 | |
| **합계** | **863** | |

**sitemap.xml 섹션별**

| 구분 | URL |
|---|---:|
| articles | 425 |
| calculators(incl. hub) | 69 |
| pickle invites+hubs | 34 |
| hubs/corners/i18n landings | 102 |
| legal | 10 |

**언어별(sitemap.xml)**: `ko` 522 · `en` 66 · `ja` 4 · `zh` 4 · `vi` 4 · `lo` 4 · `fr` 4 · `ru` 4 · `km` 4 · `mn` 4 · `th` 20

**hreflang**: 161개 그룹 · alternate 850개 · 12개 언어 + x-default 161그룹 · 사이트맵 밖 alternate 0 · 비대칭 쌍 0

**기사 수 대조**: {"articlesJsonTotal": 447, "sitemapArticleUrls": 425, "localisedIdsMappedToEnThUrls": 14, "noindexArticlesAbsentFromSitemap": 22, "explain": "articles.json 447 = sitemap 기사 URL 425 + 12-20 영문·태국어 로컬 기사 ID 14개(/en·/th/articles URL로 사이트맵에 있음) + noindex 기사 22편(사이트맵 제외, HTML robots=noindex 확인)"}

**위생 점검**: {"badHost": 0, "queryOrHash": 0, "uppercase": 0, "lastmodMissing": 0, "trailingSlash": "11건 전부 허브(홈 + 10개 언어 허브)만 해당 — 정상", "lastmodRange": {"min": "1997-11-19(groceries 상세 1건 — 상품 출시일 추정)", "max": "2026-12-31"}}

## 3. URL 상태 실측 (샘플 542개 전수 확인)

| 대상 | 확인 수 | 200 | sitemap 안 noindex | canonical 불일치 |
|---|---:|---:|---:|---:|
| sitemap.xml — 비기사 215 전수 + 최신 기사 + 옛 기사 무작위 35 | 319 | 319 | 0 | 0 |
| 상세 사이트맵 4종(물가·장학·청약·문화) 전수 | 223 | 223 | 0 | 0 |
| **합계** | **542** | **542** | **0** | **0** |

- 사이트맵에 있는데 404·noindex·canonical 불일치인 URL: **0건**.
- 사이트맵에 없는데 라이브에서 index인 페이지: **0건**. 라이브 noindex 42개(꽃말 37·오락실 4·`/playground/memory-match` 1)는 전부 `noindex`라 사이트맵 미등재가 맞다.
- `/community`는 200이지만 canonical이 `https://dpick.net/`(홈 통합)이라 사이트맵에 없는 게 맞다.
- `/en/calc`는 301 → `/calc?lang=en`. 사이트맵에 없는 게 맞다.

## 4. 즉시 제출 우선순위 (863 URL · 7계층)

| 계층 | 내용 | URL | 제출 방법 |
|---|---|---:|---|
| **T1** | Pickle 초대장 3종(11개 언어 33) + /pickle 허브 | 34 | GSC·네이버 색인 요청 + IndexNow wave1 |
| **T2** | 계산기 허브·신규·다국어(69) | 69 | GSC·네이버 색인 요청 + IndexNow wave1 |
| **T3** | 코너·허브·다국어 랜딩(102) | 102 | IndexNow wave1 |
| **T4** | 최신 매거진·오리지널·생활글(lastmod 12-29~12-31, 88) | 88 | IndexNow wave1 |
| **T5** | 그 밖의 기사(337) | 337 | IndexNow wave2 |
| **T6** | 법적 안내 10(ko·en) | 10 | IndexNow wave2 |
| **T7** | 공공데이터 상세 223(문화 71·청약 57·장학 22·물가 73) | 223 | IndexNow wave2 (상세 URL) + 사이트맵 재제출 |
| | **합계** | **863** | wave1 293 · wave2 570 |

### T1 — Pickle 초대장 3종 × 11개 언어(33) + `/pickle` 허브 (34)

- https://dpick.net/pickle/wnf8f434xm4n
- https://dpick.net/en/pickle/wnf8f434xm4n
- https://dpick.net/th/pickle/wnf8f434xm4n
- https://dpick.net/ja/pickle/wnf8f434xm4n
- https://dpick.net/zh/pickle/wnf8f434xm4n
- https://dpick.net/vi/pickle/wnf8f434xm4n
- https://dpick.net/lo/pickle/wnf8f434xm4n
- https://dpick.net/fr/pickle/wnf8f434xm4n
- https://dpick.net/ru/pickle/wnf8f434xm4n
- https://dpick.net/km/pickle/wnf8f434xm4n
- https://dpick.net/mn/pickle/wnf8f434xm4n
- https://dpick.net/pickle/fcn9p2ht3qdn
- https://dpick.net/en/pickle/fcn9p2ht3qdn
- https://dpick.net/th/pickle/fcn9p2ht3qdn
- https://dpick.net/ja/pickle/fcn9p2ht3qdn
- https://dpick.net/zh/pickle/fcn9p2ht3qdn
- https://dpick.net/vi/pickle/fcn9p2ht3qdn
- https://dpick.net/lo/pickle/fcn9p2ht3qdn
- https://dpick.net/fr/pickle/fcn9p2ht3qdn
- https://dpick.net/ru/pickle/fcn9p2ht3qdn
- https://dpick.net/km/pickle/fcn9p2ht3qdn
- https://dpick.net/mn/pickle/fcn9p2ht3qdn
- https://dpick.net/pickle/fztwtr6bv69n
- https://dpick.net/en/pickle/fztwtr6bv69n
- https://dpick.net/th/pickle/fztwtr6bv69n
- https://dpick.net/ja/pickle/fztwtr6bv69n
- https://dpick.net/zh/pickle/fztwtr6bv69n
- https://dpick.net/vi/pickle/fztwtr6bv69n
- https://dpick.net/lo/pickle/fztwtr6bv69n
- https://dpick.net/fr/pickle/fztwtr6bv69n
- https://dpick.net/ru/pickle/fztwtr6bv69n
- https://dpick.net/km/pickle/fztwtr6bv69n
- https://dpick.net/mn/pickle/fztwtr6bv69n
- https://dpick.net/pickle

> 순서: WNF8(12-30 사용자 지시) → FCN9(대표 1순위 카드) → FZTW, 코드마다 ko→en→th→ja→zh→vi→lo→fr→ru→km→mn.

### T2 — 계산기 (69)

**신규·허브·다국어(44)**: `/calc` 허브 · `/calc/unit-price`(12-28 신규) · `/en/calc/*` 41(12-30 신규 세트, 미국 세금·은퇴·대출 40종 + living-cost) · `/th/calc/living-cost`

**기존 한국어 계산기(25)** — `/calc/` 아래 25종 (전체 URL은 짝 JSON `submissionPlan.tiers[T2]`):

- /calc/living-cost · /calc/deposit · /calc/minwage · /calc/salary · /calc/averaging · /calc/compound · /calc/loan · /calc/acqtax · /calc/isa · /calc/card · /calc/severance · /calc/pension-credit · /calc/unemployment · /calc/cartax · /calc/esim-data · /calc/parental-leave · /calc/electricity · /calc/year-end-refund · /calc/gift-tax · /calc/housing-score · /calc/annual-leave · /calc/dday · /calc/customs-duty · /calc/rent-conversion · /calc/medical-bill

### T3 — 코너·허브·다국어 랜딩 (102)

- 첫 40개(사이트맵 순서: 홈 → /original → /deals → /ranking → /gov → /playground…):
  - https://dpick.net/
  - https://dpick.net/original
  - https://dpick.net/deals
  - https://dpick.net/ranking
  - https://dpick.net/gov
  - https://dpick.net/playground
  - https://dpick.net/muse
  - https://dpick.net/arcade
  - https://dpick.net/arcade/hiddenobject
  - https://dpick.net/arcade/spotdiff
  - https://dpick.net/arcade/spotthediff
  - https://dpick.net/camping
  - https://dpick.net/en/
  - https://dpick.net/en/esim-korea
  - https://dpick.net/en/incheon-airport-to-seoul
  - https://dpick.net/en/korea-convenience-store-guide
  - https://dpick.net/en/korea-grand-sale-2027
  - https://dpick.net/en/korea-shopping-tax-refund
  - https://dpick.net/en/korea-transport
  - https://dpick.net/en/korea-travel-insurance
  - https://dpick.net/en/korean-name-generator
  - https://dpick.net/en/start-korea
  - https://dpick.net/esim-korea
  - https://dpick.net/festival
  - https://dpick.net/flowers
  - https://dpick.net/flowers/azalea
  - https://dpick.net/flowers/babys-breath
  - https://dpick.net/flowers/camellia
  - https://dpick.net/flowers/carnation
  - https://dpick.net/flowers/cherry-blossom
  - https://dpick.net/flowers/chrysanthemum
  - https://dpick.net/flowers/cosmos
  - https://dpick.net/flowers/forget-me-not
  - https://dpick.net/flowers/freesia
  - https://dpick.net/flowers/hyacinth
  - https://dpick.net/flowers/hydrangea
  - https://dpick.net/flowers/lavender
  - https://dpick.net/flowers/lilac
  - https://dpick.net/flowers/lily
  - https://dpick.net/flowers/narcissus
- 나머지 62개는 짝 JSON `submissionPlan.tiers[T3]` (플레이그라운드 27 · 꽃말 21 · `/en` 10 · `/th` 9 · 오락실 4 · 기타 코너·법적 제외 허브).

### T4 — 최신 매거진·오리지널·생활글 (lastmod 2026-12-29~12-31, 88)

- lastmod 12-31: 3편 · 12-30: 66편 · 12-29: 19편
  - https://dpick.net/articles/dpick-original-20261231-morning-briefing
  - https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027
  - https://dpick.net/articles/dpick-original-20261228-city-gas-january-2027-cashback
  - https://dpick.net/articles/dpick-recipe-20261230-16-yeongeunjorim
  - https://dpick.net/articles/dpick-recipe-20261230-15-dongtaejjigae
  - https://dpick.net/articles/dpick-recipe-20261230-14-baechujeon
  - https://dpick.net/articles/dpick-recipe-20261230-13-sogogimuguk
  - https://dpick.net/articles/dpick-recipe-20261230-12-gulgukbap
  - https://dpick.net/articles/dpick-recipe-20261230-11-tteokguk
  - https://dpick.net/articles/dpick-original-20261230-regional-love-voucher-2027-discount
  - https://dpick.net/articles/dpick-original-20261230-morning-briefing
  - https://dpick.net/articles/dpick-original-20261229-productive-finance-isa-2027
- 나머지 76개는 짝 JSON `submissionPlan.tiers[T4]`.

### T5~T7 — 나머지 (570)

- T5 그 밖의 기사 337 · T6 법적 안내 10(ko·en about/contact/privacy/terms/copyright) · T7 공공데이터 상세 223(문화 71·청약 57·장학 22·물가 73)

## 5. IndexNow — 키·payload 초안

- 엔드포인트: `https://api.indexnow.org/indexnow` · 키: `5124302d8bcdd0b49d2738682268378f`
- 키 파일(라이브 200): `https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt` (32B, 내용 = 키 문자열) · pages.dev 키 파일도 200
- **host은 `dpick.net`**, keyLocation은 `dpick.net/<key>.txt`. pages.dev 루트는 301이라 host로 쓰지 않는다.

**payload 초안(wave1, 293 URL)** — 짝 JSON `indexNow.payloadDraft.body` 또는 `indexNow.payloadDraft.body.urlList` 그대로 사용:

```json
{
  "host": "dpick.net",
  "key": "5124302d8bcdd0b49d2738682268378f",
  "keyLocation": "https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt",
  "urlList": [ "https://dpick.net/pickle/wnf8f434xm4n", "… T1~T4 293개 …" ]
}
```

- 1회차 POST: 위 wave1 293 URL(T1~T4) → 200/202 확인
- 2회차 POST: 같은 형식에 `urlList`만 T5~T7 570 URL로 바꿔 한 번 더
- 단건 GET 예: `https://api.indexnow.org/indexnow?url=https://dpick.net/pickle/wnf8f434xm4n&key=5124302d8bcdd0b49d2738682268378f&keyLocation=https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt`
- 응답 코드: 200 처리 · 202 수락 · 400 형식 오류 · 403 키 불일치 · 422 host 불일치
- IndexNow 규칙: urlList는 host=dpick.net 도메인만(요청당 최대 10,000) · 새 글/바뀐 페이지는 다시 제출

```bash
# 예시(wave1 본문을 indexnow-wave1.json 파일로 저장한 뒤)
curl -sS -o /dev/null -w '%{http_code}\n' -X POST 'https://api.indexnow.org/indexnow' -H 'Content-Type: application/json; charset=utf-8' --data-binary @indexnow-wave1.json
```

### 기존 제출 스크립트(비공개 저장소 `scripts/indexnow_submit.py`) 문제

1. HOST/SITE 상수가 https://dpick.pages.dev — 제출 URL이 전부 pages.dev 주소다. pages.dev 루트는 301 → dpick.net 이라 검색엔진이 301을 한 번 더 밟는다. host·keyLocation은 dpick.net으로 두는 편이 맞다(키 파일은 dpick.net/<key>.txt 200 확인).
2. URL 수집 범위가 홈·/llms.txt·articles.json 전 기사·/deal/* 뿐 — 계산기 69·허브 102·초대장 34·다국어 랜딩이 빠졌다.
3. articles.json 전 기사를 넣어 noindex 기사 22편 URL도 함께 제출된다(사이트맵에는 없음).
4. 이 스크립트는 사이트맵(sitemap.xml)을 읽지 않는다 — sitemap.xml을 1차 소스로 쓰면 위 3가지가 한 번에 해결된다.

→ sitemap.xml + sitemap-detail-*.xml 5종(<loc> 863 URL)에서 읽고, 이 팩 indexNow.payloadDraft의 T1~T4 293 URL을 먼저, 나머지 T5~T7 570 URL을 다음 POST로 보낸다.

## 6. 검색엔진 콘솔 제출 절차 (로그인 후 그대로 실행)

### google_search_console
- 속성: https://dpick.net/ (meta google-site-verification 태그가 홈 HTML에 있음)
- Sitemaps → https://dpick.net/sitemap-index.xml 제출(하위 5종 자동)
- URL Inspection → T1 초대장 페이지 3개(한국어) "색인 요청"
- URL Inspection → T2 신규 계산기(/calc/unit-price, /en/calc/*) 주요 10개 "색인 요청"
- Page Indexing 보고서에서 "Discovered – currently not indexed"가 많은지 다음 주 확인
- 참고: 콘솔 로그인은 자동화하지 않았다(계정 세션 필요).

### naver_searchadvisor
- 속성: https://dpick.net/ (meta naver-site-verification 태그가 홈 HTML에 있음)
- 요청 → 사이트맵 제출 → https://dpick.net/sitemap-index.xml
- 요청 → RSS 제출 → https://dpick.net/rss.xml
- 요청 → 웹페이지 수집 → T1(초대장 33+허브)과 T2(계산기)의 주요 URL부터
- 참고: 네이버는 RSS 제출을 지원한다. 수집 요청은 하루 처리 한도가 있다.

### bing_webmaster_tools
- 속성: https://dpick.net/
- 소유 확인: IndexNow 키 파일 https://dpick.net/5124302d8bcdd0b49d2738682268378f.txt 200 — 또는 GSC 가져오기
- Sitemaps → https://dpick.net/sitemap-index.xml
- IndexNow → 키 상태·제출 이력 확인(자동 제출 연결 권장)

## 7. 실측에서 나온 정리 항목 (SEI 8건)

| ID | 심각도 | 내용 | 근거 | 조치 | 담당 |
|---|---|---|---|---|---|
| SEI-1 | medium | IndexNow 제출 스크립트가 pages.dev 호스트로 보낸다 | 비공개 저장소 scripts/indexnow_submit.py: HOST="dpick.pages.dev", SITE="https://dpick.pages.dev". 라이브 pages.dev 루트는 301 → dpick.net. | host=dpick.net, keyLocation=https://dpick.net/<key>.txt, urlList는 sitemap.xml 기반. 이 팩 indexNow.payloadDraft 사용. | 비공개 저장소 측(개발) |
| SEI-2 | medium | IndexNow 제출 범위에 계산기·허브·초대장·다국어가 빠지고 noindex 기사 22편이 섞인다 | 스크립트 collect_urls(): 홈·/llms.txt·articles 전 기사·/deal/*. articles.json 447편에는 noindex 22편 포함. | sitemap.xml 기반 수집으로 교체(863 URL), 우선순위 T1~T4 → T5~T7 2회 POST. | 비공개 저장소 측(개발) |
| SEI-3 | low | sitemap-index.xml의 sitemap.xml lastmod가 하루 늦다 | sitemap-index.xml: sitemap.xml lastmod=2026-12-30. 안쪽 sitemap.xml에는 lastmod=2026-12-31 URL 6개(홈·/original·/deals·기사 3). | sitemap 빌드 때 sitemap-index.xml의 child lastmod도 함께 갱신. | 비공개 저장소 측(개발) |
| SEI-4 | low | rss.xml 60건 중 2건이 noindex 기사 | noindex 기사 2편 URL이 rss item에 포함(58/60은 sitemap 안). | RSS 생성 시 noindex 제외 또는 sitemap 기준 필터. | 비공개 저장소 측(개발) |
| SEI-5 | low | llms.txt가 noindex 기사 22편 URL을 나열(기존 스테이징 FP-4b와 동일 건) | llms.txt 기사 URL 447개 중 22개가 sitemap 밖 noindex. | 이미 data/dpick-adsense-final-polish-patch-20261231.json FP-4b에 22줄 삭제 diff가 있음 — 새 패치 없이 그 항목 적용만 하면 됨. | 비공개 저장소 측(개발) |
| SEI-6 | low | 상세 사이트맵 groceries 9건 lastmod가 2026년 이전(1997~2023) | sitemap-detail-groceries.xml: 1997-11-19·2010-03-31 등 9건 — 상품 출시일로 보이는 값이 lastmod에 들어감. | lastmod는 페이지 갱신일로 고정(값 자체는 색인에 치명적이지 않음). | 비공개 저장소 측(개발) |
| SEI-7 | info | 계산기 스펙(오늘 스테이징) 6종은 아직 라이브 아님 | omni-pack2·3 슬러그(/calc/card-picking-rate, mvno-24m-total, us-stock-tax, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate) 모두 404. 라이브 계산기 URL: ko 26+허브, en 41, th 1. | 배포되면 그날 IndexNow wave에 그 6 URL을 추가 제출. | 배포 후 IndexNow 재제출 |
| SEI-8 | info | Bing 소유 확인 메타(msvalidate.01) 없음 | 홈 HTML에 google·naver 확인 메타만 있음. | Bing Webmaster Tools는 IndexNow 키 파일(200)로 확인 가능하므로 필수 아님. 필요 시 메타 1줄 추가. | 비공개 저장소 측(개발) |

## 8. 가드레일

- 스테이징 문서만 추가했다. 라이브 사이트·`data/articles.json`·`data/manifest.json` 무변경. 외부 제출(콘솔·IndexNow POST) 0건.
- 문서·JSON에는 URL·수치·해시·관측 사실만 담았다(내부 인명·팀명·거주지명·PII·가격 최상급 표현·금지 언론사 없음).
- 기사 제목·본문 문장은 싣지 않았다(URL 슬러그만 사용).

