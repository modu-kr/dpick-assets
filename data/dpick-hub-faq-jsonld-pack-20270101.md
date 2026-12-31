# 디픽넷 핵심 허브 7곳·홈 — 상단 요약 블록·가시 Q&A·FAQPage JSON-LD 완성 패치 팩 (2027-01-01)

- **사이트**: https://dpick.net
- **생성**: 2027-01-01 04:39 KST (라이브 스냅샷 2027-01-01 04:25~04:28 KST)
- **상태**: `staged_add_only` — 라이브·`data/manifest.json` 무변경, `modu-kr/dpick-assets` `main` 추가 전용
- **스테이징 파일**: `data/dpick-hub-faq-jsonld-pack-20270101.json` · `data/dpick-hub-faq-jsonld-pack-20270101.md`
- **연결**: 2026-12-31 AI 검색 노출 감사 **S2(P1)** — 통합 패치 팩(`data/dpick-seo-ai-i18n-patch-20270101.json`) **P1-11의 상세 실행본**. P1-11과 중복 적용하지 말고 이 팩으로 대체 적용한다.

## 0. 한 줄 결론

핵심 허브 7곳(`/calc`·`/original`·`/gov`·`/festival`·`/recipe`·`/deals`·`/ranking`)과 홈(`/`)의 2027-01-01 04:25 KST 라이브를 다시 확인한 결과 **FAQPage 0건·가시 Q&A 0건**이다. 각 허브에 **상단 2줄 요약 블록 1개 + 가시 Q&A 5문항 + FAQPage JSON-LD 1개**, 홈에 **요약 블록 1개**를 그대로 복붙할 수 있는 완성 스니펫으로 담았다. 허브 8곳의 기존 `BreadcrumbList`는 **오류 0건**(수정 불필요, P3 이름 통일만 선택).

## 1. 라이브 실측 (2027-01-01 04:25~04:28 KST)

| 경로 | HTTP | H1 | FAQPage | details | 요약(항목 수) | JSON-LD 구성 |
|---|---|---|---|---|---|---|
| `/calc` | 200 | 금융·생활 계산기 26종 | 0 | 0 | 한국 계산기 26종 · 영문 40종 | Organization+WebSite+CollectionPage+BreadcrumbList+ItemList |
| `/original` | 200 | 디픽매거진 | 0 | 0 | 디픽매거진 386편 (8분류) | Organization+WebSite / SoftwareApplication / BreadcrumbList |
| `/gov` | 200 | 정부혜택 — 놓치기 쉬운 지원금·보조금·환급 총정리 | 0 | 0 | 정부혜택 54편 | Organization+WebSite / SoftwareApplication / BreadcrumbList |
| `/festival` | 200 | 디픽넷 축제 — 2027 겨울 축제 가이드 | 0 | 0 | 축제 19편 | CollectionPage+BreadcrumbList+ItemList |
| `/recipe` | 200 | 디픽넷 레시피 — 집밥 황금레시피 1~16호 | 0 | 0 | 레시피 16편 | CollectionPage+BreadcrumbList+ItemList |
| `/deals` | 200 | 지금 가장 뜨거운 핫딜 | 0 | 0 | 핫딜 30건 · 7판매처 | Organization+WebSite / SoftwareApplication / BreadcrumbList |
| `/ranking` | 200 | 오늘의 쇼핑랭킹100 | 0 | 0 | 랭킹 100선 · 7판매처 | Organization+WebSite / SoftwareApplication / BreadcrumbList |
| `/` | 200 | 디픽넷 오늘의 커뮤니티 베스트 — 공개 게시판 실시간 인기글 | 0 | 0 | 매거진 386편 · 계산기 26+40종 · 랭킹 100 · 핫딜 30 | Organization+WebSite / SoftwareApplication / BreadcrumbList |

**데이터 스냅샷**
- `articles.json`: 전체 **447편** (ko 433 · en/th 14) · kind — original 248, shop 50, issue 35, travel 29, tip 26, festival 19, recipe 16, hobby 12, gov 6, pick 3, briefing 3
- **디픽매거진 386편** = ko 433 − (recipe 16 + hobby 12 + festival 19) · 분류: 정부혜택 54, 경제·재테크 76, 쇼핑·추천템 66, IT·AI 57, 여행 42, 이슈·트렌드 31, 생활꿀팁 50, 브리핑 10
- **deals-curated**: 핫딜 30건 · 7판매처(쿠팡 7, G마켓 6, 롯데온 4, 하이마트 4, 이마트몰 3, 예스24 3, 아이허브 3) · 가격 재확인 2026-12-30 14:38 KST (20건 실측: 16 동일·4 변동, 부분 3, 쿠팡 7 미확인)
- **ranking100**: 100선 · 7판매처(쿠팡 29, G마켓 23, 이마트몰 12, 롯데온 10, 하이마트 10, 아이허브 8, 예스24 8) · updatedAt 2026-12-31 21:00 KST · 링크 100/100 정상 · 가격 40건 재확인(30 동일·10 변동), 60건 12-30 값 유지
- 링크 확인: `/calc/minwage`·`/calc/salary`·`/about`·`/contact`·`/original?cat=gov`·`/original?cat=economy` 모두 200 · `/editorial`·`/magazine/economy`는 **404**라 어디에도 링크하지 않음

## 2. 적용 공통 규칙

1. `cssAdditions.css`를 `/assets/css/app.css` 끝에 **1회** 추가한다(허브 템플릿 inline style에 넣어도 동일).
2. 8개 경로의 서버 렌더 지점에 각 허브의 **요약 블록 HTML**을 `summary.anchor` 위치에 넣는다(`id="hubSummary"` 페이지당 1개).
3. 7개 허브의 서버 렌더 지점에 **가시 Q&A HTML**을 `faq.anchor` 위치에 넣는다(`id="hubFaq"` 페이지당 1개). `<details>` 문구는 `faq.items`와 **글자 그대로 같아야** 한다.
4. **FAQPage JSON-LD**: `/calc`·`/festival`·`/recipe`는 기존 `@graph` 배열 끝에 `jsonLdNode`를 추가(별도 script 새로 만들지 않음). `/original`·`/gov`·`/deals`·`/ranking`은 라우트별 BreadcrumbList 스크립트 뒤에 `scriptTag`(별도 `<script type="application/ld+json">`)를 추가한다.
5. 적용 후 각 허브의 `verify` 명령으로 **FAQPage=1 · details=N · hubSummary=1 · 다른 경로 질문 미노출=0**을 확인한다.

> ⚠️ **SPA 셸 주의** — `/original`·`/gov`·`/deals`·`/ranking`·`/`는 한 HTML 안에 여러 뷰(숨김 포함)가 들어 있다. 요약 블록·FAQ·FAQPage JSON-LD는 **현재 경로의 뷰에서만 서버 렌더**해야 한다. 공통 셸이나 `<body>` 끝에 한 번에 넣으면 `/original`과 `/gov`에 같은 Q&A가 동시에 보여 FAQPage 오류가 된다. 기존 `data-route-hero`·`data-ssr-key`와 같은 경로 분기에서 처리한다.

> 📌 **숫자는 빌드 변수로** — 편수·갱신 시각·가격 검증 수치·요율은 각 아이템의 `dynamicVariables`대로 빌드 시 데이터에서 산출한다(아래 값은 2027-01-01 기준).

### 공통 CSS (`cssAdditions.css`)

```css
/* 디픽넷 허브 요약 블록·FAQ (2027-01-01) — /assets/css/app.css 끝에 1회 추가 */
.hub-summary{margin:12px 0 0;padding:12px 14px;border:1px solid var(--border);border-radius:12px;background:var(--surface-2);font-size:14px;line-height:1.7;color:var(--text-2);word-break:keep-all;max-width:780px}
.hub-faq{margin-top:30px}
.hub-faq>h2{font-size:19px;font-weight:800;letter-spacing:-.03em;margin:0 0 10px;display:flex;align-items:center;gap:7px}
.hub-faq>h2 svg{width:18px;height:18px;color:var(--brand-500)}
.hub-faq .faq-list details{border:1px solid var(--border);border-radius:12px;padding:11px 14px;background:var(--surface)}
.hub-faq .faq-list details+details{margin-top:8px}
.hub-faq .faq-list summary{font-size:14px;font-weight:800;cursor:pointer;color:var(--text)}
.hub-faq .faq-list details p{margin:8px 0 2px;font-size:14px;line-height:1.75;color:var(--text-2);word-break:keep-all}
@media (max-width:640px){.hub-faq{margin-top:24px}.hub-faq>h2{font-size:17px}}

```

## 3. 허브별 완성 스니펫

### 3-1. `/calc` — 금융·생활 계산기 26종

- **페이지 유형**: standalone hub (art-page-body, 서버 렌더 1페이지)
- **실측**: HTTP 200 · 95,163 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/calc`
- **title**: 금융·생활 계산기 26종 — 연봉 실수령액·최저임금·퇴직금·전기요금·증여세·청약가점 | 디픽넷
- **동적 변수**: krCalcCount=26; enCalcCount=40; calcBasisDate="2026-12-30"; minWage2027=10700; monthlyHours209Wage=2236300

#### ① 상단 2줄 요약 블록

- **위치**: <header class="art-head calc-hub-hero">…</header> 바로 아래, 기존 <p class="calc-hub-intro"> 앞에 삽입(요약 콜아웃 박스라 기존 도입부와 역할이 다름).
- **앵커(insertBefore)**: `<p class="calc-hub-intro">` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="calc">디픽넷 금융·생활 계산기 26종은 2026·2027년 공개 법령·요율(기준일 2026-12-30)을 반영해 연봉 실수령액·최저시급·주휴수당·퇴직금·취득세·전기요금·증여세·청약가점 등을 계산하는 무료 도구입니다.<br>모든 입력값은 서버로 전송하지 않고 브라우저에서 계산되며, 영문 전용 미국 세금·은퇴·저축·대출 계산기 40종도 함께 제공합니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: English calculators 섹션까지 끝난 뒤, <div class="art-foot"> 바로 앞(본문 마지막 섹션 뒤).
- **앵커(insertBefore)**: `<div class="art-foot">` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=calc` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>2027년 최저시급과 월급은 얼마인가요?</summary><p>2027년 최저시급은 10,700원이고, 주 40시간(주휴 8시간 포함 월 209시간) 기준 월 환산액은 세전 2,236,300원입니다. /calc/minwage에서 근무시간별 주휴수당·주급·월급을 계산할 수 있습니다.</p></details><details><summary>연봉 실수령액은 어떻게 계산하나요?</summary><p>2027년 4대보험 요율(국민연금 근로자 5.0%, 건강보험 3.595%, 장기요양 13.90% 등)과 근로소득세를 반영해 월·연 실수령액을 계산합니다. /calc/salary에서 비과세 식대와 부양가족 수에 따른 차이를 비교할 수 있습니다.</p></details><details><summary>2027년 1월부터 국민연금·건강보험료율은 어떻게 되나요?</summary><p>2027년 국민연금 보험료율은 총 10.0%(근로자 5.0%)로 2026년 9.5%에서 인상됐고, 건강보험료율은 7.19%(근로자 3.595%), 장기요양보험료는 건강보험료의 13.90%입니다.</p></details><details><summary>금융·생활 계산기는 모두 몇 종인가요?</summary><p>세금·급여·부동산·생활 계산기 26종과 영문 전용 미국 세금·은퇴·저축·대출 계산기 40종을 무료로 제공합니다. 모든 입력값은 서버로 전송하지 않고 브라우저에서 바로 계산합니다.</p></details><details><summary>계산 결과를 그대로 신고나 계약에 써도 되나요?</summary><p>모든 계산 결과는 공개 법령·요율을 기준으로 한 참고용 추정치입니다. 실제 금액은 금융기관·행정기관 고지나 세무·법률 전문가 확인을 우선하세요.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 기존 JSON-LD @graph 배열의 끝(ItemList 뒤)에 faqJsonLdNode(@context 없는 노드)를 추가한다. 별도 <script>를 새로 만들지 않는다(페이지에 ld+json 스크립트 1개 유지).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/calc#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "2027년 최저시급과 월급은 얼마인가요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2027년 최저시급은 10,700원이고, 주 40시간(주휴 8시간 포함 월 209시간) 기준 월 환산액은 세전 2,236,300원입니다. /calc/minwage에서 근무시간별 주휴수당·주급·월급을 계산할 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "연봉 실수령액은 어떻게 계산하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2027년 4대보험 요율(국민연금 근로자 5.0%, 건강보험 3.595%, 장기요양 13.90% 등)과 근로소득세를 반영해 월·연 실수령액을 계산합니다. /calc/salary에서 비과세 식대와 부양가족 수에 따른 차이를 비교할 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "2027년 1월부터 국민연금·건강보험료율은 어떻게 되나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2027년 국민연금 보험료율은 총 10.0%(근로자 5.0%)로 2026년 9.5%에서 인상됐고, 건강보험료율은 7.19%(근로자 3.595%), 장기요양보험료는 건강보험료의 13.90%입니다."
      }
    },
    {
      "@type": "Question",
      "name": "금융·생활 계산기는 모두 몇 종인가요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "세금·급여·부동산·생활 계산기 26종과 영문 전용 미국 세금·은퇴·저축·대출 계산기 40종을 무료로 제공합니다. 모든 입력값은 서버로 전송하지 않고 브라우저에서 바로 계산합니다."
      }
    },
    {
      "@type": "Question",
      "name": "계산 결과를 그대로 신고나 계약에 써도 되나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "모든 계산 결과는 공개 법령·요율을 기준으로 한 참고용 추정치입니다. 실제 금액은 금융기관·행정기관 고지나 세무·법률 전문가 확인을 우선하세요."
      }
    }
  ]
}
```

#### ④ 적용 후 확인

- **/calc FAQPage 수**: `curl -s https://dpick.net/calc | grep -c '"FAQPage"'` → 기대 `1`
- **/calc 가시 <details> 수**: `curl -s https://dpick.net/calc | grep -c '<details'` → 기대 `5`
- **/calc 요약 블록**: `curl -s https://dpick.net/calc | grep -c 'id="hubSummary"'` → 기대 `1`
- **/calc 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/calc | grep -o '2027년 최저시급과 월급은 얼마인가요?' | wc -l` → 기대 `2`

#### 메모
- 기존 <p class="calc-hub-intro"> 도입부는 그대로 두어도 되고, 문단 중복이 싫으면 요약 블록으로 교체해도 된다(둘 다 내용은 사실과 일치).
- 기존 @graph의 CollectionPage.dateModified(2026-12-30T00:00:00+09:00)는 유지한다.

### 3-2. `/original` — 디픽매거진

- **페이지 유형**: SPA view (#view-original) — /gov와 같은 뷰를 공유하므로 경로별 SSR 필수
- **실측**: HTTP 200 · 103,759 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/original`
- **title**: 디픽매거진 — 오늘의 이슈·정부혜택·추천템 | 디픽넷
- **동적 변수**: magazineCount=386; categoryCounts={"gov": 54, "economy": 76, "shop": 66, "ai": 57, "travel": 42, "issue": 31, "tip": 50, "briefing": 10}; buildDate="2027-01-01"

#### ① 상단 2줄 요약 블록

- **위치**: <div class="section-heading" id="origHeadingBrief">…<h1>디픽매거진</h1>…</div> 바로 아래(H1 아래), <div class="orig-chips-bar" id="origChipsBar"> 앞. /original에만 렌더(경로별 SSR).
- **앵커(insertBefore)**: `<div class="orig-chips-bar" id="origChipsBar">` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="original">디픽매거진은 정부24·홈택스·공공기관·기업이 공개한 공식 자료를 확인해 디픽넷 편집팀이 직접 작성한 생활 정보 글 386편(2027-01-01 기준)을 모은 곳입니다.<br>정부혜택, 경제·재테크, 쇼핑·추천템, IT·AI, 여행, 이슈·트렌드, 생활꿀팁, 브리핑 8개 분류로 나뉘며, 공식 1차 자료를 확인한 글에는 공식 출처와 확인 시각을 표시합니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: <p class="disclaimer">…</p>(디픽매거진 안내 문단) 바로 뒤, <div style="height:36px"></div> 앞. /original에만 렌더(경로별 SSR).
- **앵커(insertAfter)**: `외부 매체·커뮤니티 본문을 복제하지 않습니다.</p>` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=original` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>디픽매거진은 어떤 글을 모은 곳인가요?</summary><p>디픽넷 편집팀이 정부24·홈택스·공공기관·기업이 공개한 공식 자료를 확인해 직접 작성한 생활 정보 글 386편(2027-01-01 기준)을 모은 곳입니다. 정부혜택, 경제·재테크, 쇼핑·추천템, IT·AI, 여행, 이슈·트렌드, 생활꿀팁, 브리핑 8개 분류로 볼 수 있습니다.</p></details><details><summary>새 글은 얼마나 자주 올라오나요?</summary><p>디픽매거진은 2026년 12월 19일부터 12월 31일까지 매일 새 글을 올렸고, 2027년 1월 1일 기준 386편이 쌓였습니다. 최신 글은 목록 상단과 분류 칩에서 볼 수 있습니다.</p></details><details><summary>글의 출처는 어디서 확인하나요?</summary><p>공식 1차 자료를 확인한 글은 본문 아래 공식 출처 상자에 기관명·자료명·원문 링크와 발행일·확인 시각을 표시합니다. 출처 상자가 없는 글은 참고용 정보로 봐 주세요.</p></details><details><summary>기사 이미지는 실제 촬영 사진인가요?</summary><p>일부 이미지는 생성형 AI로 만든 연출 이미지이며, ‘AI 생성 연출 이미지이며 실제 상품·시설과 다를 수 있습니다’라는 고지가 붙습니다. 고지 문구로 실제 사진과 구분할 수 있습니다.</p></details><details><summary>잘못된 내용을 발견하면 어떻게 정정하나요?</summary><p>문의하기(/contact)로 오류를 알려 주시면 원문 기관 자료를 확인한 뒤 정정합니다.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 라우트별로 렌더되는 BreadcrumbList JSON-LD 스크립트 바로 뒤에 faqScriptTag(별도 <script type="application/ld+json">)를 추가한다. 공유 셸이나 다른 경로에까지 렌더되면 안 된다(경로별 SSR 필수).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/original#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "디픽매거진은 어떤 글을 모은 곳인가요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "디픽넷 편집팀이 정부24·홈택스·공공기관·기업이 공개한 공식 자료를 확인해 직접 작성한 생활 정보 글 386편(2027-01-01 기준)을 모은 곳입니다. 정부혜택, 경제·재테크, 쇼핑·추천템, IT·AI, 여행, 이슈·트렌드, 생활꿀팁, 브리핑 8개 분류로 볼 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "새 글은 얼마나 자주 올라오나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "디픽매거진은 2026년 12월 19일부터 12월 31일까지 매일 새 글을 올렸고, 2027년 1월 1일 기준 386편이 쌓였습니다. 최신 글은 목록 상단과 분류 칩에서 볼 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "글의 출처는 어디서 확인하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "공식 1차 자료를 확인한 글은 본문 아래 공식 출처 상자에 기관명·자료명·원문 링크와 발행일·확인 시각을 표시합니다. 출처 상자가 없는 글은 참고용 정보로 봐 주세요."
      }
    },
    {
      "@type": "Question",
      "name": "기사 이미지는 실제 촬영 사진인가요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "일부 이미지는 생성형 AI로 만든 연출 이미지이며, ‘AI 생성 연출 이미지이며 실제 상품·시설과 다를 수 있습니다’라는 고지가 붙습니다. 고지 문구로 실제 사진과 구분할 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "잘못된 내용을 발견하면 어떻게 정정하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "문의하기(/contact)로 오류를 알려 주시면 원문 기관 자료를 확인한 뒤 정정합니다."
      }
    }
  ]
}
```

- 별도 script 태그로 넣을 때:

```html
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","@id":"https://dpick.net/original#faq","mainEntity":[{"@type":"Question","name":"디픽매거진은 어떤 글을 모은 곳인가요?","acceptedAnswer":{"@type":"Answer","text":"디픽넷 편집팀이 정부24·홈택스·공공기관·기업이 공개한 공식 자료를 확인해 직접 작성한 생활 정보 글 386편(2027-01-01 기준)을 모은 곳입니다. 정부혜택, 경제·재테크, 쇼핑·추천템, IT·AI, 여행, 이슈·트렌드, 생활꿀팁, 브리핑 8개 분류로 볼 수 있습니다."}},{"@type":"Question","name":"새 글은 얼마나 자주 올라오나요?","acceptedAnswer":{"@type":"Answer","text":"디픽매거진은 2026년 12월 19일부터 12월 31일까지 매일 새 글을 올렸고, 2027년 1월 1일 기준 386편이 쌓였습니다. 최신 글은 목록 상단과 분류 칩에서 볼 수 있습니다."}},{"@type":"Question","name":"글의 출처는 어디서 확인하나요?","acceptedAnswer":{"@type":"Answer","text":"공식 1차 자료를 확인한 글은 본문 아래 공식 출처 상자에 기관명·자료명·원문 링크와 발행일·확인 시각을 표시합니다. 출처 상자가 없는 글은 참고용 정보로 봐 주세요."}},{"@type":"Question","name":"기사 이미지는 실제 촬영 사진인가요?","acceptedAnswer":{"@type":"Answer","text":"일부 이미지는 생성형 AI로 만든 연출 이미지이며, ‘AI 생성 연출 이미지이며 실제 상품·시설과 다를 수 있습니다’라는 고지가 붙습니다. 고지 문구로 실제 사진과 구분할 수 있습니다."}},{"@type":"Question","name":"잘못된 내용을 발견하면 어떻게 정정하나요?","acceptedAnswer":{"@type":"Answer","text":"문의하기(/contact)로 오류를 알려 주시면 원문 기관 자료를 확인한 뒤 정정합니다."}}]}</script>
```

#### ④ 적용 후 확인

- **/original FAQPage 수**: `curl -s https://dpick.net/original | grep -c '"FAQPage"'` → 기대 `1`
- **/original 가시 <details> 수**: `curl -s https://dpick.net/original | grep -c '<details'` → 기대 `5`
- **/original 요약 블록**: `curl -s https://dpick.net/original | grep -c 'id="hubSummary"'` → 기대 `1`
- **/original 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/original | grep -o '디픽매거진은 어떤 글을 모은 곳인가요?' | wc -l` → 기대 `2`
- **/original에 다른 허브 질문 미노출**: `curl -s https://dpick.net/original | grep -c '신청을 대행하거나 수수료를 받나요'` → 기대 `0`

#### 메모
- /original에는 별도 hero가 없고 origHeadingBrief의 <h1>이 H1 역할을 한다(라이브 구조 확인).
- /gov와 같은 #view-original을 공유한다. 요약 블록과 FAQ 모두 /original 경로에서만 SSR로 출력해야 /gov와 문구가 섞이지 않는다.
- 분류 이동 URL은 /original?cat=<key>(200 확인: gov·economy). /magazine/<key>는 404라 링크하지 않는다.

### 3-3. `/gov` — 정부혜택 — 놓치기 쉬운 지원금·보조금·환급 총정리

- **페이지 유형**: SPA view (#view-original, data-route-hero="/gov") — /original과 같은 뷰를 공유하므로 경로별 SSR 필수
- **실측**: HTTP 200 · 110,778 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/gov`
- **title**: 정부혜택 — 놓치기 쉬운 지원금·보조금·환급 총정리 | 디픽넷
- **동적 변수**: govCount=54; buildDate="2027-01-01"

#### ① 상단 2줄 요약 블록

- **위치**: <div class="hero route-hero" id="routeHero"> 안, <p class="route-criteria" id="routeHeroCriteria">…</p> 바로 뒤. /gov에만 렌더(경로별 SSR).
- **앵커(insertAfter)**: `신청을 대행하지 않으며 수수료를 받지 않습니다.</p>` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="gov">디픽넷 정부혜택은 정부24·홈택스·지자체·공공기관 공고를 원문으로 확인해 신청 자격·기간·금액을 정리한 지원금·보조금·환급 글 54편(2027-01-01 기준)을 모은 곳입니다.<br>신청을 대행하지 않고 수수료를 받지 않으며, 모든 글에 공식 출처와 확인 시각을 표시하고 원문 공고로 바로 이동할 수 있습니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: <p class="disclaimer">…</p>(디픽매거진 안내 문단) 바로 뒤, <div style="height:36px"></div> 앞. /gov에만 렌더(경로별 SSR).
- **앵커(insertAfter)**: `외부 매체·커뮤니티 본문을 복제하지 않습니다.</p>` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=gov` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>디픽넷 정부혜택에는 어떤 글이 올라오나요?</summary><p>정부24·홈택스·지자체·공공기관 공고를 원문으로 확인해 신청 자격·기간·금액을 정리한 지원금·보조금·환급 글 54편(2027-01-01 기준)을 모았습니다. 2027년 1월부터 시행되거나 신청이 시작되는 제도를 중심으로 정리합니다.</p></details><details><summary>신청을 대행하거나 수수료를 받나요?</summary><p>아니요. 디픽넷은 정부혜택 신청을 대행하지 않으며 수수료를 받지 않습니다. 각 글에서 안내하는 공식 기관이나 신청 사이트로 직접 신청하면 됩니다.</p></details><details><summary>신청 기간과 자격, 출처는 어디서 확인하나요?</summary><p>각 글 본문에 신청 기간·자격·지원 금액을 정리하고, 본문 아래 공식 출처 상자에 기관명·자료명·원문 링크와 확인 시각을 표시합니다. 방문 전에는 공식 공고에서 최신 일정을 다시 확인하세요.</p></details><details><summary>아직 국회에 계류 중인 제도도 있나요?</summary><p>네. 기초연금 개편과 아이맞이지원금처럼 법안이 국회에 계류 중이거나 시행일이 예정된 제도는 본문에 현재 상태를 함께 적습니다. 시행 전 계획은 바뀔 수 있으니 확정 공고를 확인하세요.</p></details><details><summary>글은 얼마나 자주 새로 올라오나요?</summary><p>새 공고가 나오면 정부혜택 글로 정리해 올립니다. 2026년 12월 26일부터 12월 29일 사이에도 여러 글이 새로 올라왔고, 12월 31일에는 2027년 혼인지원금 글이 추가됐습니다.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 라우트별로 렌더되는 BreadcrumbList JSON-LD 스크립트 바로 뒤에 faqScriptTag(별도 <script type="application/ld+json">)를 추가한다. 공유 셸에 넣으면 /original에도 같은 FAQ가 노출되므로 금지(경로별 SSR 필수).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/gov#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "디픽넷 정부혜택에는 어떤 글이 올라오나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "정부24·홈택스·지자체·공공기관 공고를 원문으로 확인해 신청 자격·기간·금액을 정리한 지원금·보조금·환급 글 54편(2027-01-01 기준)을 모았습니다. 2027년 1월부터 시행되거나 신청이 시작되는 제도를 중심으로 정리합니다."
      }
    },
    {
      "@type": "Question",
      "name": "신청을 대행하거나 수수료를 받나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "아니요. 디픽넷은 정부혜택 신청을 대행하지 않으며 수수료를 받지 않습니다. 각 글에서 안내하는 공식 기관이나 신청 사이트로 직접 신청하면 됩니다."
      }
    },
    {
      "@type": "Question",
      "name": "신청 기간과 자격, 출처는 어디서 확인하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "각 글 본문에 신청 기간·자격·지원 금액을 정리하고, 본문 아래 공식 출처 상자에 기관명·자료명·원문 링크와 확인 시각을 표시합니다. 방문 전에는 공식 공고에서 최신 일정을 다시 확인하세요."
      }
    },
    {
      "@type": "Question",
      "name": "아직 국회에 계류 중인 제도도 있나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "네. 기초연금 개편과 아이맞이지원금처럼 법안이 국회에 계류 중이거나 시행일이 예정된 제도는 본문에 현재 상태를 함께 적습니다. 시행 전 계획은 바뀔 수 있으니 확정 공고를 확인하세요."
      }
    },
    {
      "@type": "Question",
      "name": "글은 얼마나 자주 새로 올라오나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "새 공고가 나오면 정부혜택 글로 정리해 올립니다. 2026년 12월 26일부터 12월 29일 사이에도 여러 글이 새로 올라왔고, 12월 31일에는 2027년 혼인지원금 글이 추가됐습니다."
      }
    }
  ]
}
```

- 별도 script 태그로 넣을 때:

```html
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","@id":"https://dpick.net/gov#faq","mainEntity":[{"@type":"Question","name":"디픽넷 정부혜택에는 어떤 글이 올라오나요?","acceptedAnswer":{"@type":"Answer","text":"정부24·홈택스·지자체·공공기관 공고를 원문으로 확인해 신청 자격·기간·금액을 정리한 지원금·보조금·환급 글 54편(2027-01-01 기준)을 모았습니다. 2027년 1월부터 시행되거나 신청이 시작되는 제도를 중심으로 정리합니다."}},{"@type":"Question","name":"신청을 대행하거나 수수료를 받나요?","acceptedAnswer":{"@type":"Answer","text":"아니요. 디픽넷은 정부혜택 신청을 대행하지 않으며 수수료를 받지 않습니다. 각 글에서 안내하는 공식 기관이나 신청 사이트로 직접 신청하면 됩니다."}},{"@type":"Question","name":"신청 기간과 자격, 출처는 어디서 확인하나요?","acceptedAnswer":{"@type":"Answer","text":"각 글 본문에 신청 기간·자격·지원 금액을 정리하고, 본문 아래 공식 출처 상자에 기관명·자료명·원문 링크와 확인 시각을 표시합니다. 방문 전에는 공식 공고에서 최신 일정을 다시 확인하세요."}},{"@type":"Question","name":"아직 국회에 계류 중인 제도도 있나요?","acceptedAnswer":{"@type":"Answer","text":"네. 기초연금 개편과 아이맞이지원금처럼 법안이 국회에 계류 중이거나 시행일이 예정된 제도는 본문에 현재 상태를 함께 적습니다. 시행 전 계획은 바뀔 수 있으니 확정 공고를 확인하세요."}},{"@type":"Question","name":"글은 얼마나 자주 새로 올라오나요?","acceptedAnswer":{"@type":"Answer","text":"새 공고가 나오면 정부혜택 글로 정리해 올립니다. 2026년 12월 26일부터 12월 29일 사이에도 여러 글이 새로 올라왔고, 12월 31일에는 2027년 혼인지원금 글이 추가됐습니다."}}]}</script>
```

#### ④ 적용 후 확인

- **/gov FAQPage 수**: `curl -s https://dpick.net/gov | grep -c '"FAQPage"'` → 기대 `1`
- **/gov 가시 <details> 수**: `curl -s https://dpick.net/gov | grep -c '<details'` → 기대 `5`
- **/gov 요약 블록**: `curl -s https://dpick.net/gov | grep -c 'id="hubSummary"'` → 기대 `1`
- **/gov 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/gov | grep -o '디픽넷 정부혜택에는 어떤 글이 올라오나요?' | wc -l` → 기대 `2`
- **/gov에 다른 허브 질문 미노출**: `curl -s https://dpick.net/gov | grep -c '디픽매거진은 어떤 글을 모은 곳인가요'` → 기대 `0`

#### 메모
- /gov와 /original은 같은 #view-original을 공유한다. 요약 블록·FAQ 모두 /gov 경로에서만 SSR로 출력해야 한다.
- 정부혜택 54편 전부 sources·checkedAtKst 필드를 갖는다(2027-01-01 스냅샷). 나중에 새 글 중 출처 없는 글이 생기면 요약 문구의 "모든 글" 표현을 빌드 검증으로 확인할 것.

### 3-4. `/festival` — 디픽넷 축제 — 2027 겨울 축제 가이드

- **페이지 유형**: standalone hub (art-page-body, 서버 렌더 1페이지)
- **실측**: HTTP 200 · 84,776 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/festival`
- **title**: 디픽넷 축제 — 2027 겨울 축제 가이드 | 디픽넷 (DPick)
- **동적 변수**: festivalCount=19; buildDate="2027-01-01"

#### ① 상단 2줄 요약 블록

- **위치**: <header class="art-head hub-hero">…</header> 바로 아래, 기존 <p class="hub-intro"> 앞에 삽입(요약 콜아웃 박스).
- **앵커(insertBefore)**: `<p class="hub-intro">` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="festival">디픽넷 축제는 2027년 겨울 전국 축제 19편의 기간·장소·요금·체험 프로그램과 방문 전 확인사항을 공식 자료 기준으로 정리한 허브입니다(2027-01-01 기준).<br>축제별로 지역·무료 여부·종료 여부를 표시하며, 일정과 요금은 날씨와 주최 측 사정에 따라 바뀔 수 있어 방문 직전 공식 안내로 확인하도록 안내합니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: 축제 목록·빈 상태 안내 뒤, <div class="art-foot"> 바로 앞.
- **앵커(insertBefore)**: `<div class="art-foot">` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=festival` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>디픽넷 축제에는 어떤 축제가 정리돼 있나요?</summary><p>2027년 겨울에 열리는 전국 축제 19편을 기간·장소·요금·체험 프로그램과 함께 정리했습니다(2027-01-01 기준). 서울·경기·강원·부산·제주 등 지역별 칩으로 찾아볼 수 있습니다.</p></details><details><summary>2027년 대표 겨울 축제의 기간과 요금은?</summary><p>2027 얼음나라화천 산천어축제는 2027년 1월 9일부터 31일까지 23일간 강원 화천천 일원에서 열리고, 얼음낚시·루어낚시·맨손잡기 체험료는 중학생 이상 25,000원(우대 20,000원)입니다. 15,000원 상당의 농특산물 교환권 또는 화천사랑상품권이 격일로 지급됩니다.</p></details><details><summary>무료로 볼 수 있는 축제도 있나요?</summary><p>네. 온천천 빛 축제(부산·2월 10일까지), 해운대 빛축제(부산·1월 10일까지), 봉화 분천산타마을(경북·2월 14일까지)은 입장료가 무료입니다. 봉화 분천산타마을은 체험·놀이시설 이용료만 따로 받습니다.</p></details><details><summary>이미 끝난 축제 글은 어떻게 표시되나요?</summary><p>종료일이 지난 축제는 목록에 축제 종료 또는 축제 일부 종료로 표시하며, 글은 기록으로 남겨 둡니다. 방문 전에는 축제 기간과 운영 시간을 공식 안내에서 다시 확인하세요.</p></details><details><summary>축제 일정과 요금은 바뀔 수 있나요?</summary><p>네. 행사 일정과 요금은 날씨와 주최 측 사정에 따라 바뀔 수 있습니다. 각 글은 공식 자료를 기준으로 정리했으니 방문 직전에 공식 안내를 확인하세요.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 기존 JSON-LD @graph 배열의 끝(ItemList 뒤)에 faqJsonLdNode(@context 없는 노드)를 추가한다. 별도 <script>를 새로 만들지 않는다.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/festival#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "디픽넷 축제에는 어떤 축제가 정리돼 있나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2027년 겨울에 열리는 전국 축제 19편을 기간·장소·요금·체험 프로그램과 함께 정리했습니다(2027-01-01 기준). 서울·경기·강원·부산·제주 등 지역별 칩으로 찾아볼 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "2027년 대표 겨울 축제의 기간과 요금은?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2027 얼음나라화천 산천어축제는 2027년 1월 9일부터 31일까지 23일간 강원 화천천 일원에서 열리고, 얼음낚시·루어낚시·맨손잡기 체험료는 중학생 이상 25,000원(우대 20,000원)입니다. 15,000원 상당의 농특산물 교환권 또는 화천사랑상품권이 격일로 지급됩니다."
      }
    },
    {
      "@type": "Question",
      "name": "무료로 볼 수 있는 축제도 있나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "네. 온천천 빛 축제(부산·2월 10일까지), 해운대 빛축제(부산·1월 10일까지), 봉화 분천산타마을(경북·2월 14일까지)은 입장료가 무료입니다. 봉화 분천산타마을은 체험·놀이시설 이용료만 따로 받습니다."
      }
    },
    {
      "@type": "Question",
      "name": "이미 끝난 축제 글은 어떻게 표시되나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "종료일이 지난 축제는 목록에 축제 종료 또는 축제 일부 종료로 표시하며, 글은 기록으로 남겨 둡니다. 방문 전에는 축제 기간과 운영 시간을 공식 안내에서 다시 확인하세요."
      }
    },
    {
      "@type": "Question",
      "name": "축제 일정과 요금은 바뀔 수 있나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "네. 행사 일정과 요금은 날씨와 주최 측 사정에 따라 바뀔 수 있습니다. 각 글은 공식 자료를 기준으로 정리했으니 방문 직전에 공식 안내를 확인하세요."
      }
    }
  ]
}
```

#### ④ 적용 후 확인

- **/festival FAQPage 수**: `curl -s https://dpick.net/festival | grep -c '"FAQPage"'` → 기대 `1`
- **/festival 가시 <details> 수**: `curl -s https://dpick.net/festival | grep -c '<details'` → 기대 `5`
- **/festival 요약 블록**: `curl -s https://dpick.net/festival | grep -c 'id="hubSummary"'` → 기대 `1`
- **/festival 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/festival | grep -o '디픽넷 축제에는 어떤 축제가 정리돼 있나요?' | wc -l` → 기대 `2`

#### 메모
- 지역 칩 개수 합계(16)가 전체(19)보다 3편 적다 — 다지역·전국 묶음 글이 어느 지역 칩에도 안 걸리는 구조인지 확인 필요(별건, 비차단). Q&A 문구는 지역명 나열만 사용해 이 수치에 의존하지 않는다.
- 종료된 축제(12/31 등)가 많아지는 시점이므로 요약의 "2027년 겨울 전국 축제 19편"은 빌드 시 kind=festival 개수를 변수로 넣는 것을 권장.

### 3-5. `/recipe` — 디픽넷 레시피 — 집밥 황금레시피 1~16호

- **페이지 유형**: standalone hub (art-page-body, 서버 렌더 1페이지)
- **실측**: HTTP 200 · 80,162 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/recipe`
- **title**: 디픽넷 레시피 — 집밥 황금레시피 1~16호 | 디픽넷 (DPick)
- **동적 변수**: recipeCount=16; buildDate="2027-01-01"

#### ① 상단 2줄 요약 블록

- **위치**: <header class="art-head hub-hero">…</header> 바로 아래, 기존 <p class="hub-intro"> 앞에 삽입(요약 콜아웃 박스).
- **앵커(insertBefore)**: `<p class="hub-intro">` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="recipe">디픽넷 레시피는 밥숟가락(T)·작은술(t) 양념 비율로 누구나 같은 맛을 낼 수 있게 정리한 집밥 황금레시피 16편(2027-01-01 기준)입니다.<br>닭볶음탕·김치찌개·제육볶음부터 떡국·굴국밥·동태찌개까지 재료·양념 비율·조리 순서·보관법과 자주 묻는 질문 4개를 담았습니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: 레시피 목록·빈 상태 안내 뒤, <div class="art-foot"> 바로 앞.
- **앵커(insertBefore)**: `<div class="art-foot">` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=recipe` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>디픽넷 레시피는 어떤 내용을 다루나요?</summary><p>닭볶음탕·김치찌개·제육볶음·된장찌개·계란말이·김치볶음밥·미역국·감자조림·어묵볶음·순두부찌개·떡국·굴국밥·소고기무국·우리밀 배추전·동태찌개·연근조림까지 집밥 황금레시피 16편(2027-01-01 기준)을 재료·양념 비율·조리 순서와 함께 정리했습니다.</p></details><details><summary>양념 비율은 어떻게 계량하나요?</summary><p>모든 레시피를 밥숟가락(T)과 작은술(t) 기준으로 계량했습니다. 예를 들어 닭볶음탕 양념장은 고추장 2 : 고춧가루 3 : 진간장 3 : 설탕 2 : 올리고당 2 비율입니다.</p></details><details><summary>레시피는 몇 인분 기준인가요?</summary><p>레시피마다 2~3인분 또는 3~4인분 기준으로 적어 두었습니다. 대표적으로 닭볶음탕은 3~4인분, 굴국밥은 2인분 기준입니다.</p></details><details><summary>조리 시간은 얼마나 걸리나요?</summary><p>레시피마다 준비 시간과 조리 시간을 따로 적었습니다. 계란말이는 준비 10분·조리 10~12분, 소고기 미역국은 총 50~55분이면 완성됩니다.</p></details><details><summary>자주 묻는 질문과 보관법도 있나요?</summary><p>레시피 16편 모두 조리 팁·보관법·활용법과 자주 묻는 질문 4개를 함께 담았습니다.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 기존 JSON-LD @graph 배열의 끝(ItemList 뒤)에 faqJsonLdNode(@context 없는 노드)를 추가한다. 별도 <script>를 새로 만들지 않는다. (기존 레시피 기사 16편의 Recipe·Article·FAQPage·BreadcrumbList 스키마와는 별개 페이지다.)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/recipe#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "디픽넷 레시피는 어떤 내용을 다루나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "닭볶음탕·김치찌개·제육볶음·된장찌개·계란말이·김치볶음밥·미역국·감자조림·어묵볶음·순두부찌개·떡국·굴국밥·소고기무국·우리밀 배추전·동태찌개·연근조림까지 집밥 황금레시피 16편(2027-01-01 기준)을 재료·양념 비율·조리 순서와 함께 정리했습니다."
      }
    },
    {
      "@type": "Question",
      "name": "양념 비율은 어떻게 계량하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "모든 레시피를 밥숟가락(T)과 작은술(t) 기준으로 계량했습니다. 예를 들어 닭볶음탕 양념장은 고추장 2 : 고춧가루 3 : 진간장 3 : 설탕 2 : 올리고당 2 비율입니다."
      }
    },
    {
      "@type": "Question",
      "name": "레시피는 몇 인분 기준인가요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "레시피마다 2~3인분 또는 3~4인분 기준으로 적어 두었습니다. 대표적으로 닭볶음탕은 3~4인분, 굴국밥은 2인분 기준입니다."
      }
    },
    {
      "@type": "Question",
      "name": "조리 시간은 얼마나 걸리나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "레시피마다 준비 시간과 조리 시간을 따로 적었습니다. 계란말이는 준비 10분·조리 10~12분, 소고기 미역국은 총 50~55분이면 완성됩니다."
      }
    },
    {
      "@type": "Question",
      "name": "자주 묻는 질문과 보관법도 있나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "레시피 16편 모두 조리 팁·보관법·활용법과 자주 묻는 질문 4개를 함께 담았습니다."
      }
    }
  ]
}
```

#### ④ 적용 후 확인

- **/recipe FAQPage 수**: `curl -s https://dpick.net/recipe | grep -c '"FAQPage"'` → 기대 `1`
- **/recipe 가시 <details> 수**: `curl -s https://dpick.net/recipe | grep -c '<details'` → 기대 `5`
- **/recipe 요약 블록**: `curl -s https://dpick.net/recipe | grep -c 'id="hubSummary"'` → 기대 `1`
- **/recipe 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/recipe | grep -o '디픽넷 레시피는 어떤 내용을 다루나요?' | wc -l` → 기대 `2`

#### 메모
- 레시피 허브 도입부에 이미 "자주 묻는 질문"이라는 문구가 있어(1회) HTML 문자열 검사 시 "자주 묻는 질문" 개수는 2가 된다. 검증은 FAQPage 수·<details> 수로 한다.
- "디저트 0" 칩이 노출된다(레시피 0편). 별건 정리 후보.

### 3-6. `/deals` — 지금 가장 뜨거운 핫딜

- **페이지 유형**: SPA view (#view-deals, is-active) — 경로별 SSR 필수
- **실측**: HTTP 200 · 109,422 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/deals`
- **title**: 핫딜 레이더 — 실시간 특가·할인 정보 | 디픽넷
- **동적 변수**: dealCount=30; priceRefreshedAtKst="2026-12-30 14:38 KST"; byStore={"쿠팡": 7, "G마켓": 6, "롯데온": 4, "하이마트": 4, "이마트몰": 3, "예스24": 3, "아이허브": 3}

#### ① 상단 2줄 요약 블록

- **위치**: <div class="hero"> 안, <p class="disclosure cp-disclosure" id="dealDisclosure">…</p> 바로 뒤(랭킹 CTA 앞). /deals에만 렌더(경로별 SSR).
- **앵커(insertAfter)**: `가격·재고는 변동될 수 있습니다.</p>` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="deals">디픽넷 핫딜 레이더는 쿠팡·G마켓·이마트몰·롯데온·하이마트·예스24·아이허브 7개 판매처의 핫딜 30건을 단위당 가격·구매 전 체크포인트와 함께 정리한 페이지입니다(가격 재확인 2026-12-30 기준).<br>구매 링크는 쿠팡 파트너스·링크프라이스 제휴를 포함하며, 가격과 재고는 결제 시점에 달라질 수 있어 판매처에서 확인해야 합니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: 핫딜 목록(<div class="feed-sentinel" id="dealSentinel">) 뒤, 하단 추천 배너 <section class="cp-dyn-banner cp-dyn-deals"> 앞. /deals에만 렌더(경로별 SSR).
- **앵커(insertBefore)**: `<section class="cp-dyn-banner cp-dyn-deals"` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=deals` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>핫딜 레이더에는 어떤 상품이 올라오나요?</summary><p>쿠팡·G마켓·이마트몰·롯데온·하이마트·예스24·아이허브 7개 판매처의 핫딜 30건을 단위당 가격과 구매 전 체크포인트와 함께 정리했습니다(가격 재확인 2026-12-30 기준).</p></details><details><summary>가격은 얼마나 자주 다시 확인하나요?</summary><p>30건 중 20건은 2026년 12월 30일 판매처 페이지에서 가격을 다시 확인했고(16건 동일·4건 변동), 3건은 부분 확인, 쿠팡 7건은 자동 확인이 막혀 12월 24일 수집 가격을 그대로 표시합니다. 가격과 재고는 결제 시점에 달라질 수 있습니다.</p></details><details><summary>제휴 수수료가 붙나요?</summary><p>이 페이지의 구매 링크는 쿠팡 파트너스·링크프라이스 제휴 활동의 일환으로, 구매가 이뤄지면 디픽넷이 일정액의 수수료를 받습니다. 가격과 재고는 변동될 수 있으니 결제 화면에서 확인하세요.</p></details><details><summary>단위당 가격은 어떻게 비교하나요?</summary><p>100개입 33,830원이면 스틱당 약 338원처럼 용량·개수로 나눈 단위당 가격을 함께 적었습니다. 같은 제품이라도 묶음 구성이 다르면 단위당 가격으로 비교해야 실제 유리한지 알 수 있습니다.</p></details><details><summary>품절되었거나 끝난 행사는 어떻게 표시되나요?</summary><p>시즌 한정·라스트찬스·순차출고 상품에는 별도 표시와 주의 문구를 붙였고, 종료일이 있는 행사는 본문에 기간을 적었습니다. 주문 전 판매처 페이지에서 재고와 발송일을 확인하세요.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 라우트별로 렌더되는 BreadcrumbList JSON-LD 스크립트 바로 뒤에 faqScriptTag(별도 <script type="application/ld+json">)를 추가한다. 공유 셸에 넣으면 다른 경로에도 노출되므로 금지(경로별 SSR 필수).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/deals#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "핫딜 레이더에는 어떤 상품이 올라오나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "쿠팡·G마켓·이마트몰·롯데온·하이마트·예스24·아이허브 7개 판매처의 핫딜 30건을 단위당 가격과 구매 전 체크포인트와 함께 정리했습니다(가격 재확인 2026-12-30 기준)."
      }
    },
    {
      "@type": "Question",
      "name": "가격은 얼마나 자주 다시 확인하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "30건 중 20건은 2026년 12월 30일 판매처 페이지에서 가격을 다시 확인했고(16건 동일·4건 변동), 3건은 부분 확인, 쿠팡 7건은 자동 확인이 막혀 12월 24일 수집 가격을 그대로 표시합니다. 가격과 재고는 결제 시점에 달라질 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "제휴 수수료가 붙나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "이 페이지의 구매 링크는 쿠팡 파트너스·링크프라이스 제휴 활동의 일환으로, 구매가 이뤄지면 디픽넷이 일정액의 수수료를 받습니다. 가격과 재고는 변동될 수 있으니 결제 화면에서 확인하세요."
      }
    },
    {
      "@type": "Question",
      "name": "단위당 가격은 어떻게 비교하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "100개입 33,830원이면 스틱당 약 338원처럼 용량·개수로 나눈 단위당 가격을 함께 적었습니다. 같은 제품이라도 묶음 구성이 다르면 단위당 가격으로 비교해야 실제 유리한지 알 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "품절되었거나 끝난 행사는 어떻게 표시되나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "시즌 한정·라스트찬스·순차출고 상품에는 별도 표시와 주의 문구를 붙였고, 종료일이 있는 행사는 본문에 기간을 적었습니다. 주문 전 판매처 페이지에서 재고와 발송일을 확인하세요."
      }
    }
  ]
}
```

- 별도 script 태그로 넣을 때:

```html
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","@id":"https://dpick.net/deals#faq","mainEntity":[{"@type":"Question","name":"핫딜 레이더에는 어떤 상품이 올라오나요?","acceptedAnswer":{"@type":"Answer","text":"쿠팡·G마켓·이마트몰·롯데온·하이마트·예스24·아이허브 7개 판매처의 핫딜 30건을 단위당 가격과 구매 전 체크포인트와 함께 정리했습니다(가격 재확인 2026-12-30 기준)."}},{"@type":"Question","name":"가격은 얼마나 자주 다시 확인하나요?","acceptedAnswer":{"@type":"Answer","text":"30건 중 20건은 2026년 12월 30일 판매처 페이지에서 가격을 다시 확인했고(16건 동일·4건 변동), 3건은 부분 확인, 쿠팡 7건은 자동 확인이 막혀 12월 24일 수집 가격을 그대로 표시합니다. 가격과 재고는 결제 시점에 달라질 수 있습니다."}},{"@type":"Question","name":"제휴 수수료가 붙나요?","acceptedAnswer":{"@type":"Answer","text":"이 페이지의 구매 링크는 쿠팡 파트너스·링크프라이스 제휴 활동의 일환으로, 구매가 이뤄지면 디픽넷이 일정액의 수수료를 받습니다. 가격과 재고는 변동될 수 있으니 결제 화면에서 확인하세요."}},{"@type":"Question","name":"단위당 가격은 어떻게 비교하나요?","acceptedAnswer":{"@type":"Answer","text":"100개입 33,830원이면 스틱당 약 338원처럼 용량·개수로 나눈 단위당 가격을 함께 적었습니다. 같은 제품이라도 묶음 구성이 다르면 단위당 가격으로 비교해야 실제 유리한지 알 수 있습니다."}},{"@type":"Question","name":"품절되었거나 끝난 행사는 어떻게 표시되나요?","acceptedAnswer":{"@type":"Answer","text":"시즌 한정·라스트찬스·순차출고 상품에는 별도 표시와 주의 문구를 붙였고, 종료일이 있는 행사는 본문에 기간을 적었습니다. 주문 전 판매처 페이지에서 재고와 발송일을 확인하세요."}}]}</script>
```

#### ④ 적용 후 확인

- **/deals FAQPage 수**: `curl -s https://dpick.net/deals | grep -c '"FAQPage"'` → 기대 `1`
- **/deals 가시 <details> 수**: `curl -s https://dpick.net/deals | grep -c '<details'` → 기대 `5`
- **/deals 요약 블록**: `curl -s https://dpick.net/deals | grep -c 'id="hubSummary"'` → 기대 `1`
- **/deals 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/deals | grep -o '핫딜 레이더에는 어떤 상품이 올라오나요?' | wc -l` → 기대 `2`
- **/deals에 다른 허브 질문 미노출**: `curl -s https://dpick.net/deals | grep -c '오늘의 쇼핑랭킹100은 어떻게 정하나요'` → 기대 `0`

#### 메모
- 가격 재확인 시각(2026-12-30 14:38 KST)과 할인·변동 건수(16 동일·4 변동·3 부분·7 미확인)는 데이터가 갱신되면 함께 바뀐다 — 빌드 변수 필수.
- 핫딜 데이터 날짜(2026-12-25)와 가격 재확인일(2026-12-30)이 다르므로 요약에는 "가격 재확인 2026-12-30 기준"으로 표기했다.

### 3-7. `/ranking` — 오늘의 쇼핑랭킹100

- **페이지 유형**: SPA view (#view-ranking, is-active) — 경로별 SSR 필수
- **실측**: HTTP 200 · 97,742 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/ranking`
- **title**: 오늘의 쇼핑랭킹100 — 카테고리별 인기 상품과 가격 | 디픽넷
- **동적 변수**: rankCount=100; rankUpdatedAtKst="2026-12-31 21:00 KST"; byStore={"쿠팡": 29, "G마켓": 23, "이마트몰": 12, "롯데온": 10, "하이마트": 10, "아이허브": 8, "예스24": 8}; priceVerification={"verified": 40, "same": 30, "changed": 10, "unverified": 60}

#### ① 상단 2줄 요약 블록

- **위치**: <div class="ranking-hero-text"> 안, <p class="disclosure rank-disclosure" id="rankDisclosure">…</p> 바로 뒤. /ranking에만 렌더(경로별 SSR).
- **앵커(insertAfter)**: `가격·재고는 실시간 변동될 수 있습니다.</p>` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="ranking">오늘의 쇼핑랭킹100은 쿠팡·G마켓·이마트몰·롯데온·하이마트·예스24·아이허브 7개 판매처의 베스트셀러 100선을 순위·가격·갱신 시각과 함께 정리한 목록입니다(2026-12-31 21:00 KST 기준).<br>구매 링크는 쿠팡 파트너스·링크프라이스 제휴를 포함하며, 가격은 판매처 결제 화면에서 최종 확인해야 합니다.</p>
```

#### ② 가시 Q&A (5문항)

- **위치**: "100위까지 더 보기"(<div class="rank-more-wrap">) 뒤, 하단 추천 배너 <section class="cp-dyn-banner cp-dyn-rank"> 앞. /ranking에만 렌더(경로별 SSR).
- **앵커(insertBefore)**: `<section class="cp-dyn-banner cp-dyn-rank"` (라이브 1회)
- 문항·답변 목록은 `data/dpick-hub-faq-jsonld-pack-20270101.json`의 `items` 중 `hub=ranking` 항목의 `faq.items`와 같고, 아래 HTML·JSON-LD와도 같은 문자열이다.

```html
<section class="hub-faq" id="hubFaq" aria-labelledby="hubFaqTitle"><h2 id="hubFaqTitle"><svg aria-hidden="true"><use href="#i-info"/></svg>자주 묻는 질문</h2><div class="faq-list"><details><summary>오늘의 쇼핑랭킹100은 어떻게 정하나요?</summary><p>쿠팡 판매량 베스트·홈 인기 상품과 G마켓·이마트몰·롯데온·하이마트·예스24·아이허브의 오늘 베스트셀러를 모아 100선으로 정리합니다. 각 판매처가 공개한 베스트 순위를 기준으로 합니다.</p></details><details><summary>판매처별로 상품이 몇 개씩인가요?</summary><p>2026년 12월 31일 21시 기준 100선은 쿠팡 29개, G마켓 23개, 이마트몰 12개, 롯데온 10개, 하이마트 10개, 아이허브 8개, 예스24 8개입니다.</p></details><details><summary>가격과 링크는 언제 확인하나요?</summary><p>2026년 12월 31일 21시 기준으로 구매 링크 100개의 연결을 확인했고, 가격은 40건을 판매처 페이지에서 재확인했습니다(30건 동일·10건 변동). 나머지 60건은 2026년 12월 30일 실측값을 유지하므로 결제 화면에서 최종 가격을 확인하세요.</p></details><details><summary>제휴 수수료가 붙나요?</summary><p>이 페이지의 구매 링크는 쿠팡 파트너스·링크프라이스 제휴 활동의 일환으로, 구매가 이뤄지면 디픽넷이 일정액의 수수료를 받을 수 있습니다.</p></details><details><summary>순위는 언제 바뀌나요?</summary><p>순위와 가격은 판매처 집계 시점에 따라 달라지며, 페이지에 업데이트 시각을 표시합니다. 2026년 12월 31일 21시 기준 데이터이고, 가격·재고·할인은 실시간으로 달라질 수 있습니다.</p></details></div></section>
```

#### ③ FAQPage JSON-LD

- **삽입 방법**: 라우트별로 렌더되는 BreadcrumbList JSON-LD 스크립트 바로 뒤에 faqScriptTag(별도 <script type="application/ld+json">)를 추가한다. 공유 셸에 넣으면 다른 경로에도 노출되므로 금지(경로별 SSR 필수).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://dpick.net/ranking#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "오늘의 쇼핑랭킹100은 어떻게 정하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "쿠팡 판매량 베스트·홈 인기 상품과 G마켓·이마트몰·롯데온·하이마트·예스24·아이허브의 오늘 베스트셀러를 모아 100선으로 정리합니다. 각 판매처가 공개한 베스트 순위를 기준으로 합니다."
      }
    },
    {
      "@type": "Question",
      "name": "판매처별로 상품이 몇 개씩인가요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2026년 12월 31일 21시 기준 100선은 쿠팡 29개, G마켓 23개, 이마트몰 12개, 롯데온 10개, 하이마트 10개, 아이허브 8개, 예스24 8개입니다."
      }
    },
    {
      "@type": "Question",
      "name": "가격과 링크는 언제 확인하나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2026년 12월 31일 21시 기준으로 구매 링크 100개의 연결을 확인했고, 가격은 40건을 판매처 페이지에서 재확인했습니다(30건 동일·10건 변동). 나머지 60건은 2026년 12월 30일 실측값을 유지하므로 결제 화면에서 최종 가격을 확인하세요."
      }
    },
    {
      "@type": "Question",
      "name": "제휴 수수료가 붙나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "이 페이지의 구매 링크는 쿠팡 파트너스·링크프라이스 제휴 활동의 일환으로, 구매가 이뤄지면 디픽넷이 일정액의 수수료를 받을 수 있습니다."
      }
    },
    {
      "@type": "Question",
      "name": "순위는 언제 바뀌나요?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "순위와 가격은 판매처 집계 시점에 따라 달라지며, 페이지에 업데이트 시각을 표시합니다. 2026년 12월 31일 21시 기준 데이터이고, 가격·재고·할인은 실시간으로 달라질 수 있습니다."
      }
    }
  ]
}
```

- 별도 script 태그로 넣을 때:

```html
<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","@id":"https://dpick.net/ranking#faq","mainEntity":[{"@type":"Question","name":"오늘의 쇼핑랭킹100은 어떻게 정하나요?","acceptedAnswer":{"@type":"Answer","text":"쿠팡 판매량 베스트·홈 인기 상품과 G마켓·이마트몰·롯데온·하이마트·예스24·아이허브의 오늘 베스트셀러를 모아 100선으로 정리합니다. 각 판매처가 공개한 베스트 순위를 기준으로 합니다."}},{"@type":"Question","name":"판매처별로 상품이 몇 개씩인가요?","acceptedAnswer":{"@type":"Answer","text":"2026년 12월 31일 21시 기준 100선은 쿠팡 29개, G마켓 23개, 이마트몰 12개, 롯데온 10개, 하이마트 10개, 아이허브 8개, 예스24 8개입니다."}},{"@type":"Question","name":"가격과 링크는 언제 확인하나요?","acceptedAnswer":{"@type":"Answer","text":"2026년 12월 31일 21시 기준으로 구매 링크 100개의 연결을 확인했고, 가격은 40건을 판매처 페이지에서 재확인했습니다(30건 동일·10건 변동). 나머지 60건은 2026년 12월 30일 실측값을 유지하므로 결제 화면에서 최종 가격을 확인하세요."}},{"@type":"Question","name":"제휴 수수료가 붙나요?","acceptedAnswer":{"@type":"Answer","text":"이 페이지의 구매 링크는 쿠팡 파트너스·링크프라이스 제휴 활동의 일환으로, 구매가 이뤄지면 디픽넷이 일정액의 수수료를 받을 수 있습니다."}},{"@type":"Question","name":"순위는 언제 바뀌나요?","acceptedAnswer":{"@type":"Answer","text":"순위와 가격은 판매처 집계 시점에 따라 달라지며, 페이지에 업데이트 시각을 표시합니다. 2026년 12월 31일 21시 기준 데이터이고, 가격·재고·할인은 실시간으로 달라질 수 있습니다."}}]}</script>
```

#### ④ 적용 후 확인

- **/ranking FAQPage 수**: `curl -s https://dpick.net/ranking | grep -c '"FAQPage"'` → 기대 `1`
- **/ranking 가시 <details> 수**: `curl -s https://dpick.net/ranking | grep -c '<details'` → 기대 `5`
- **/ranking 요약 블록**: `curl -s https://dpick.net/ranking | grep -c 'id="hubSummary"'` → 기대 `1`
- **/ranking 첫 질문 화면+JSON-LD 2회 노출**: `curl -s https://dpick.net/ranking | grep -o '오늘의 쇼핑랭킹100은 어떻게 정하나요?' | wc -l` → 기대 `2`
- **/ranking에 다른 허브 질문 미노출**: `curl -s https://dpick.net/ranking | grep -c '핫딜 레이더에는 어떤 상품이 올라오나요'` → 기대 `0`

#### 메모
- ranking100.json은 2026-12-31 21:00 KST 기준 데이터다(2027-01-01 04:27 조회 시점). 다음 수집이 돌면 갱신 시각·판매처별 개수·가격 검증 수치를 빌드 변수로 다시 뽑아야 한다.
- /deals의 상단 랭킹 CTA와는 별개 뷰다. /deals와 /ranking이 같은 HTML 셸을 공유하므로 경로별 SSR이 아니면 FAQ가 서로 섞인다.

## 4. 홈(`/`) — 핵심 요약 블록 1개

- **실측**: HTTP 200 · 125,982 bytes · FAQPage 0 · details 0 · canonical `https://dpick.net/`
- **H1(sr-only)**: 디픽넷 오늘의 커뮤니티 베스트 — 공개 게시판 실시간 인기글
- **위치**: <div class="container section-block"> 안, <div class="feed-layout"> 바로 앞(피드 위). 홈(/)에만 렌더(경로별 SSR).
- **앵커(insertBefore)**: `<div class="feed-layout">` (라이브 1회)

```html
<p class="hub-summary" id="hubSummary" data-hub-summary="home">디픽넷(DPick)은 커뮤니티 인기글·실시간 핫딜·오늘의 쇼핑랭킹100·디픽매거진 386편·금융·생활 계산기 26종(영문 40종)을 한곳에서 보는 무료 생활 정보 큐레이션 사이트입니다.<br>정부혜택·축제·레시피·취미·복지픽·청약픽·물가픽·관광·맛집픽과 오락실·놀이터까지 무료로 제공하며, 2027년 1월 1일 기준 최신 정보로 업데이트합니다.</p>
```

- **확인**: `curl -s https://dpick.net/ | grep -c 'id="hubSummary"'` → 기대 `1` / `curl -s https://dpick.net/ | grep -c '디픽넷(DPick)은 커뮤니티 인기글'` → 기대 `1`
- 홈은 요약 블록만 넣는다(브리프 범위). 홈 FAQPage를 넣으려면 별도 Q&A 원고가 필요하다.

## 5. BreadcrumbList 점검·수정 메모

**결론: 허브 7곳·홈의 BreadcrumbList 8개 모두 오류 0건 — 수정 패치 불필요.**

| 경로 | BreadcrumbList @id | 단계 | 중간 자기링크 오류 |
|---|---|---|---|
| `/calc` | `https://dpick.net/calc#breadcrumb` | 1. 홈 (https://dpick.net/) › 2. 금융·생활 계산기 (https://dpick.net/calc) | 0 |
| `/original` | `https://dpick.net/original#breadcrumb` | 1. 디픽넷 홈 (https://dpick.net/) › 2. 디픽매거진 (https://dpick.net/original) | 0 |
| `/gov` | `https://dpick.net/gov#breadcrumb` | 1. 디픽넷 홈 (https://dpick.net/) › 2. 정부혜택 (https://dpick.net/gov) | 0 |
| `/festival` | `https://dpick.net/festival#breadcrumb` | 1. 홈 (https://dpick.net/) › 2. 디픽넷 축제 (https://dpick.net/festival) | 0 |
| `/recipe` | `https://dpick.net/recipe#breadcrumb` | 1. 홈 (https://dpick.net/) › 2. 디픽넷 레시피 (https://dpick.net/recipe) | 0 |
| `/deals` | `https://dpick.net/deals#breadcrumb` | 1. 디픽넷 홈 (https://dpick.net/) › 2. 핫딜 (https://dpick.net/deals) | 0 |
| `/ranking` | `https://dpick.net/ranking#breadcrumb` | 1. 디픽넷 홈 (https://dpick.net/) › 2. 오늘의 쇼핑랭킹100 (https://dpick.net/ranking) | 0 |
| `/` | `https://dpick.net/#breadcrumb` | 1. 디픽넷 홈 (https://dpick.net/) | 0 |

- **BC-1 (P3)**: 이름 표기 혼재 — /calc·/festival·/recipe는 1단계 name이 "홈", /original·/gov·/deals·/ranking·/는 "디픽넷 홈". → SEO·일관성 차원에서 8곳 모두 "디픽넷 홈"으로 통일(선택). 기능·규격 오류는 아님.
- **BC-2 (P3)**: 홈(/) BreadcrumbList는 position 1 "디픽넷 홈" 1개뿐이다. → 단일 항목 BreadcrumbList는 오류는 아니지만, 홈에서는 BreadcrumbList 노드를 빼거나 현행을 유지해도 무방. 홈에 새 요약 블록·FAQPage를 넣을 때 BreadcrumbList는 건드리지 않는다.
- **BC-3 (P2)**: /original·/gov·/deals·/ranking·/ 5개 페이지 JSON-LD에 url=https://dpick.net/calc인 SoftwareApplication(금융·생활 계산기) 노드가 주입돼 있다. → BreadcrumbList 오류는 아니지만 JSON-LD를 편집할 때 함께 정리: 통합 패치 팩 P2-10(공통 JSON-LD 파셜에서 SoftwareApplication 제거, 계산기 템플릿에만 유지). 이 팩의 FAQPage 추가는 그와 별개로 적용 가능.
- **BC-4 (참고)**: 기사 BreadcrumbList 카테고리 단계 자기링크(S1)는 허브가 아니라 기사 페이지 문제이며, 통합 패치 팩 P1-10에서 카테고리 단계 item을 /original?cat=<key>로 바꾸도록 이미 다룸. → 이 팩에서 허브 BreadcrumbList는 그대로 두고, 기사 수정 시 유효 키(gov·economy·shop·ai·travel·issue·tip·briefing)와 200 확인된 /original?cat= URL만 사용한다. /magazine/<key>·/editorial은 라이브 404이므로 링크하지 않는다.

- **선택(P3) 이름 통일**: `/calc`·`/festival`·`/recipe` 1단계 `name` "홈"만 "디픽넷 홈"으로 바꾸면 8곳 표기가 같아진다. 예: `{"@type":"ListItem","position":1,"name":"홈","item":"https://dpick.net/"}` → `{"@type":"ListItem","position":1,"name":"디픽넷 홈","item":"https://dpick.net/"}`

## 6. 교차 참조(중복 적용 방지)

| 파일 | 항목 | 관계 |
|---|---|---|
| `data/dpick-seo-ai-i18n-patch-20270101.json` | P1-11 | 이 팩이 P1-11의 상세 실행본이다(허브 7곳+홈의 요약 블록·가시 Q&A·FAQPage 완성 스니펫). 두 파일을 모두 적용하지 말고 이 팩 본문으로 P1-11을 대체 적용. |
| `data/dpick-seo-ai-i18n-patch-20270101.json` | P1-10 | 기사 BreadcrumbList 자기링크 수정. 이 팩의 허브 BreadcrumbList와는 별개(허브는 오류 0). |
| `data/dpick-seo-ai-i18n-patch-20270101.json` | P2-10 | 5개 SPA 허브 JSON-LD에 주입된 SoftwareApplication 제거. JSON-LD 편집 시 동반 정리 권장(별개 항목). |
| `data/dpick-seo-ai-i18n-patch-20270101.json` | P2-11 | 허브 CollectionPage.dateModified 추가. /calc엔 이미 있고 /festival·/recipe엔 없다(별개 항목). |
| `data/dpick-adsense-eeat-max-spec-20261231.json` | CP-6 | /original 상단 분류 링크 줄과 함께 적용 가능(충돌 없음). |
| `data/dpick-adsense-eeat-max-spec-20261231.json` | jsonLdSpec.FAQPage.rule | 화면에 보이는 Q&A에만 FAQPage를 두고 Question.name·acceptedAnswer.text를 화면 문구와 글자 그대로 맞춘다 — 이 팩은 그 규칙대로 생성·검증함. |

## 7. 검증 결과

- 라이브 실측: 8페이지 FAQPage **0** · `<details>` **0** (2027-01-01 04:25 KST)
- 제안: 요약 블록 **8**개 · FAQPage **7**개 · 가시 Q&A **35**문항 (허브별 calc 5, original 5, gov 5, festival 5, recipe 5, deals 5, ranking 5, home 0)
- 화면 HTML ↔ JSON-LD 문구 **글자 그대로 일치**: 통과 (불일치 0)
- JSON-LD 구조: FAQPage @context/@type/@id/mainEntity 구조 파싱 통과 — 각 @id = {url}#faq, Question/Answer 필드 완비
- 앵커 문자열 라이브 스냅샷에서 각 1회 확인: 통과
- 허브 BreadcrumbList 중간 자기링크 오류: **0건**
- 금지어 스캔(신규 작성 공개 문구 전체): residenceName **0** · bannedWords **0** · priceSuperlative **0** · entertainment **0** · timeCapsule **0** · internalNames **0** · pii **0** — 전부 0. (`최저`는 공식 제도 용어인 최저시급에만 사용)
- 문구에 쓴 내부 링크: `/calc/minwage`(200), `/calc/salary`(200), `/contact`(200), `/original?cat=gov`(200), `/original?cat=economy`(200)
- 404라 제외한 링크: `/editorial`, `/magazine/economy`

## 8. 가드레일

- 스테이징 전용: 라이브 `https://dpick.net/*`·`data/articles.json`·`data/manifest.json` 무변경. 외부 제출·로그인·결제 0건.
- 개인정보(PII) 0 · 거주지명 0 · 내부 명칭 0 · 가격 최상급 표현 0 · 금지 매체·특정 주제어 0.
- 새 수치·날짜·요금을 지어내지 않았다 — 모든 값은 2027-01-01 라이브 화면·데이터에서 읽은 값이며, 바뀌는 값은 빌드 변수로 표시했다.
- 제휴(대가성) 고지·면책 문구는 라이브 표기를 그대로 유지했다.

## 9. 출처(라이브 스냅샷)

- https://dpick.net/calc
- https://dpick.net/original
- https://dpick.net/gov
- https://dpick.net/festival
- https://dpick.net/recipe
- https://dpick.net/deals
- https://dpick.net/ranking
- https://dpick.net/
- https://dpick.net/data/articles.json
- https://dpick.net/data/deals-curated.json
- https://dpick.net/data/ranking100.json
- https://dpick.net/calc/minwage
- https://dpick.net/calc/salary
- https://dpick.net/about
- https://dpick.net/contact
