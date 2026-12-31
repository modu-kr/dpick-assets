# 디픽넷 애드센스 극대화 — E-E-A-T·허브·JSON-LD 실행 패치 명세 (2026-12-31)

- **패치 명세 파일**: `data/dpick-adsense-eeat-max-spec-20261231.json` (schema `dpick-patch/adsense-eeat-max-spec-v1`), 이 문서 `data/dpick-adsense-eeat-max-spec-20261231.md`
- **성격**: 스테이징 명세(추가 전용). **라이브 사이트·`data/articles.json`·`data/manifest.json` 무변경**. 운영 담당이 그대로 반영할 수 있도록 코드·카피·매핑을 담았습니다.
- **실측 시각**: 2026-12-31 19:05~19:45 KST · 라이브 빌드 마커 `v20261230a193`
- **기준 스냅샷**: `https://dpick.net/data/articles.json` 447편 · `updatedAt` `2026-12-31T08:31:39Z` · 10,267,358 B · SHA-256 `a98571689d5c1bb42d70f54cb9b410e2b307a0deca15a6b39b0c42828adfb1ba`
- **연관 스테이징**: `data/dpick-adsense-readiness-audit-20261231.json`(커밋 `f6e7e5ac`, 04:38~05:05 KST 444편 감사), `data/dpick-checked-at-kst-patch-20261231.json`(커밋 `0e8a8a01`, checkedAtKst 보정안 204편)
- **가드레일**: 허위 수치·과장·가짜 경력·전문가 감수 표현 0건 · 실명·전화·개인 이메일 0건 · 문의 이메일은 보안문자 유지.

## 0. 한눈에 보기

| 항목 | 실측값 |
|---|---|
| sitemap.xml | **651 URL 전부 HTTP 200** · 중복 0 · lastmod 누락 0 (KO 538 + 다국어 113) |
| articles.json | **447편** (indexable 435 · noindex 12) |
| 기사 페이지(한국어) | 421편 전수 200 · index,follow · self-canonical |
| 404 | 없는 URL → **HTTP 404 + noindex, follow** (soft-404 없음) |
| 정책 페이지 | about·privacy·terms·contact·copyright **5/5 200**, **/editorial 404** |
| JSON-LD | Article 421/421 · BreadcrumbList 421/421(정상 73) · FAQPage 129 · HowTo 2 · **Recipe 0/16 · Event 0/19** · Organization/WebSite 기사 0/421 |
| 내부링크 | 허브에서 닿는 글 **109/421** · 허브 미연결 **312편** · 고립 **2건** · 카테고리 허브 **0개** |
| 얇은 기사(<1,000자) | 38편 = noindex 12 + **indexable 26**(레시피 2편은 조리 단계 별도 블록 → 실질 24편) |
| 작성 주체 | author 누락 131편(indexable 119) · author 값 3종 · author URL 사이트 루트 · dateModified=datePublished 421/421 |
| 출처 | 공식 출처 상자 343/421 · sources 없음 indexable 92편 · citation 0/421 |
| 계산기 | 26종 기준일 26/26 · FAQ 26/26 · 계산 방식 25/26 · 참고 자료 22/26 |

> 글자 수 기준: `body`의 paragraphs·p·list 항목 텍스트(공백 제외) — 04:38 감사와 같은 기준입니다. 조리 단계(steps)·재료(ingredients)·FAQ 답변·팁·주의는 별도 블록이라 이 수치에 포함되지 않으며, 레시피 2편은 steps·재료를 더하면 1,500자 이상입니다.

## 1. 라이브 E-E-A-T 실측 결과

> 기술적 신뢰 장치(정책 페이지·robots·ads.txt·404·캐노니컬·중복 0)와 글 품질·출처 상자는 이미 높은 수준. 남은 격차는 ⓐ 편집·검수·정정 기준의 공개(편집 원칙 페이지) ⓑ 작성 주체·확인일의 구조화 ⓒ 카테고리 허브·내부링크 고립 ⓓ 브레드크럼·출처의 JSON-LD 정합성 ⓔ Recipe/Event 스키마.

### 1-1. 충족 (그대로 유지)

| 항목 | 근거 | 판정 |
|---|---|---|
| 정책·신뢰 페이지 5종(about·privacy·terms·contact·copyright) 모두 200 + 본문 충분 | /about 7,306자 · /privacy 4,619자(Google 광고 설정 링크 포함) · /terms 3,349자 · /contact 1,204자(보안문자 유지) · /copyright 5,558자 (편집 원칙 페이지는 없음 → 격차 1) | 충족 |
| 크롤링·색인 기본기 | sitemap 651 URL 전부 200·중복 0·lastmod 100% · 진짜 404+noindex · self-canonical 421/421 · robots.txt AI 크롤러 허용 · ads.txt 일치 · rss/llms.txt 존재 | 충족 |
| 기사 품질·투명성 표시 | 421편 전부 AI 연출 이미지 고지 · 제목·설명 중복 0 · 1인 미디어 대비 높은 본문 분량(중앙값 1,371자, <1,000자 indexable 26편) · FAQPage 129편은 화면 FAQ와 일치 | 충족 |
| 출처 검증 실행 | 공식 출처 상자 343/421편(81.5%) · sources에 기관·자료명·발행일·확인일·확인 항목 기록 | 충족(일부 레거시 누락) |
| 면책·제휴 고지·개인정보 보호 | 제휴 고지 문구 421/421 페이지 노출 · privacy 제4조 AdSense·쿠키·차단 링크 · 문의 이메일 캡차 뒤 은닉 · PII 0건 | 충족 |
| 계산기 근거·기준일 | 26/26 기준일 표시 · 26/26 FAQ · 25/26 계산 방식 · 22/26 참고 자료 | 충족(4종 보완) |

### 1-2. 보완 필요 Top 5

| # | 격차 | 실측 근거 | 왜 중요한가 | 고치는 작업 |
|---|---|---|---|---|
| 1 | 편집 원칙·검수 절차·정정 정책·작성팀 공개 페이지 없음 | /editorial 404, /disclaimer 404. /about은 수집·저작권·제휴·면책만 있고 '편집 원칙' 0회·'검수' 0회·'기준일' 0회. 최종 업데이트 2026-12-27. | E-E-A-T의 Expertise·Trust에서 '누가 어떤 기준으로 쓰는가'를 확인할 공식 문서가 없음. 애드센스 심사자의 '가치 없는 콘텐츠' 판단에 취약. | P0-1 (/editorial 신설 + Organization publishingPrinciples 연결) |
| 2 | 작성 주체·확인일이 화면과 구조화 데이터에서 약함 | byline '에디터 직접 작성'이 링크 없는 배지 · Article.author 421편 모두 사이트 루트 URL의 Organization · author 값 3종 혼재·누락 131편(indexable 119편) · 확인일 없음 104편 · dateModified=datePublished 421/421 | 책임 있는 작성 주체와 갱신 시점 신호가 약해 신뢰도·신선도 평가에서 불리. | P0-2, P0-6, P1-3, P1-5 |
| 3 | 허브·내부링크 고립 (카테고리 허브 8개 부재) | 421편 중 312편(74.1%)이 어떤 허브에서도 링크되지 않음 · /original SSR 20편·/gov 30편만 노출 · ?cat= 필터는 JS만·canonical /original · 허브에서 닿는 글 109/421 · 고립 2건 · in-degree 중앙값 4 | 크롤 깊이·평판 분배 저하. 이용자 탐색과 '유용한 사이트' 신호에 불리. | P0-4, P0-5, P1-4 |
| 4 | BreadcrumbList 348/421편 구조 오류 | 중간 단계 item URL이 글 자기 주소(315편) · 허브 단계 누락 33편(recipe 16·gov 6·hobby 11) · 정상 73편(17.3%) | 구조화 데이터 오류는 검색결과·신뢰 평가에서 감점 요인. | P0-3 |
| 5 | 콘텐츠 유형별 스키마 미적용 (Recipe·Event) + 출처의 구조화(citation) 없음 | 레시피 16편 Recipe 0 · 축제 19편 Event 0 · citation 0/421(공식 출처 상자 343편인데) · HowTo 2편만 · Organization에 publishingPrinciples/correctionsPolicy 없음 | 리치 결과와 '근거가 있는 글'이라는 기계 판독 신호 부족. | P1-1, P1-2, P0-6, P1-3 |

### 1-3. 영역별 스코어카드

| 영역 | 상태 | 실측 근거 |
|---|---|---|
| 정책 페이지(about/privacy/terms/contact/copyright) | 충족 | 5/5 HTTP 200, 각 1,204~7,306자 |
| 편집 원칙·검수·정정 정책 | 미충족 | /editorial 404, /about에 편집 정책 없음 |
| 작성 주체 표시 | 부분 충족 | 배지 있음·링크 없음·author 값 3종·누락 131편 |
| 출처 검증 | 부분 충족 | 상자 343/421, sources 없음 indexable 92편, citation 0 |
| 기준일·수정일 | 부분 충족 | checkedAtKst 누락 104편(indexable), dateModified=datePublished 100% |
| AI 활용 고지 | 충족 | 421/421 AI 연출 안내 문구, 원칙 문서는 P0-1에 포함 |
| 광고·제휴 고지 | 충족 | 제휴 고지 421/421 페이지, disclosure 필드 305/447, 잔여 1건 |
| 개인정보·PII | 충족 | PII 0건, 이메일 캡차 은닉 |
| 크롤링·색인(robots/sitemap/404/canonical) | 충족 | 651/651 200, 404 정상, self-canonical 421/421 |
| 내부링크·허브 | 미충족 | 312/421 허브 미연결, 카테고리 허브 0개, 고립 2건 |
| BreadcrumbList | 부분 충족 | 정상 73/421, 자기 주소 315, 허브 단계 누락 33 |
| Article JSON-LD | 부분 충족 | 421/421 존재. citation·about·author 통일·dateModified 보완 |
| FAQPage/HowTo | 충족 | FAQ 129편 화면 일치, HowTo 2편 |
| Recipe/Event 스키마 | 미충족 | Recipe 0/16, Event 0/19 |
| Organization/WebSite 스키마 | 부분 충족 | 기사 페이지 0/421, misc 46/117, 속성 부족 |
| 계산기 기준일·근거 | 부분 충족 | 기준일 26/26, 참고 자료 22/26, living-cost WebApplication 누락 |
| 중복·얇은 콘텐츠 | 부분 충족 | 중복 0, noindex 12, indexable <1,000자 26, 허브 셸 유사도 0.933, 게임 껍데기 4 |
| 도메인 연식·유입 | 통제 불가 | 2026-12-23 개설. 색인·수집 채널로 보완 |

## 2. 애드센스 거절 사유 Top 5 — 현재 충족도와 즉시 체크리스트

### R1. 가치 없는 콘텐츠 (Low value content / thin content)

- **무엇인가**: 애드센스 승인 거절에서 가장 흔한 사유. 글자 수가 적거나, 출처·작성 주체·검수 기준이 보이지 않는 글이 섞이면 '가치 없는 콘텐츠'로 묶입니다.
- **현재 상태**: 부분 충족 — 얇은 글 대폭 정리됨, 편집 기준 공개 페이지 없음
- **판정**: **보완 필요**
- **실측**: `articlesTotal`=447 · `thinUnder1000Chars`=38 · `thinNoindex`=12 · `thinIndexable`=26 · `indexableTotal`=435 · `sourceBoxPresent`=343 · `sourceBoxMissing`=78 · `aiNoticeOnAllArticles`=True · `medianBodyChars`=1371
- **지금 할 일**:
  - [ ] indexable 얇은 글 26편 보강 — 이미 보강 배치가 진행 중인 편은 반영 확인만(레시피 14·15호는 조리 단계 포함 시 1,500자 이상이라 실질 24편)
  - [ ] 작성 주체(디픽넷 편집팀)와 확인일을 모든 기사 바이라인에 표시
  - [ ] /editorial 편집 원칙 페이지로 '누가 어떤 기준으로 어떻게 검수하는지' 공개
  - [ ] 출처 없는 indexable 기사 92편(shop 26·travel 24·issue 20·tip 19·briefing 2·original 1)에 공식 출처 또는 '참고용·출처 없음' 표시 정리

### R2. 탐색 오류 (Site behavior / navigation: broken links, soft 404, crawler traps)

- **무엇인가**: 깨진 링크, 404·리다이렉트 남발, 크롤러가 갇히는 구조는 '사이트 탐색 문제'로 거절됩니다.
- **현재 상태**: 대체로 충족 — 651 URL 전부 200, 진짜 404, self-canonical. 정보구조(허브·브레드크럼)에 결함
- **판정**: **부분 충족 (구조 보완 필요)**
- **실측**: `sitemapUrls`=651 · `sitemapUrlsHttp200`=651 · `duplicateLocs`=0 · `soft404Found`=0 · `nonexistentUrlStatus`=404 · `nonexistentUrlRobots`=noindex, follow · `canonicalMismatch`=0 · `breadcrumbSelfCategory`=315 · `breadcrumbMissingHubLevel`=33 · `breadcrumbClean`=73 · `orphanPages`=2 · `articlesNotLinkedFromAnyHub`=312
- **지금 할 일**:
  - [ ] BreadcrumbList 348편 수정 (자기 주소 단계 315편 + 허브 단계 누락 33편)
  - [ ] 카테고리 허브 8개 신설(/magazine/{key}) + sitemap 8 URL 등재
  - [ ] 고립 페이지 2건 해소: 기사 1편(설 선물세트) + /playground/levelup-2048
  - [ ] 허브 312편 미연결 해소 — 허브 목록에 전체 글 노출(페이지네이션 포함)

### R3. 정책 위반 (Policy violations: 저작권·성인·과장·대가성 미고지·개인정보)

- **무엇인가**: 저작권 침해, 미표시 제휴·광고, 과장·허위 표현, 개인정보 노출은 승인 자체가 막힙니다.
- **현재 상태**: 충족 — 금지 표현·PII 0건, 제휴 고지·AI 고지·수집 제외 창구 정상. 잔여 1건(제휴 링크 있는데 disclosure 필드 누락 기사)
- **판정**: **충족 (잔여 1건)**
- **실측**: `bannedPriceTermCount`=0 · `celebrityArticles`=0 · `piiCount`=0 · `affiliateDisclosureFieldPresent`=305 · `articlesWithAffiliateLinksInData`=96 · `aiImageNoticePages`=421 · `privacyHasGoogleAdSettingsLink`=True · `contactEmailBehindCaptcha`=True · `copyrightTakedownPage`=https://dpick.net/copyright (HTTP 200)
- **지금 할 일**:
  - [ ] dpick-issue-20261225-09 에 제휴 고지(disclosure) 추가 또는 제휴 링크 제거
  - [ ] 신규 기사에 제휴 링크를 넣을 때 disclosure·제휴 고지 문구가 본문 앞에 있는지 배포 전 자동 점검
  - [ ] 개인정보처리방침의 Google 광고 설정 안내 링크 유지(이미 있음)

### R4. 얇은·중복 페이지 (Thin / duplicate / doorway pages)

- **무엇인가**: 같은 내용을 조금 바꿔 여러 URL로 보여 주거나, 껍데기 페이지만 있는 경우입니다.
- **현재 상태**: 대체로 충족 — 제목·캐노니컬 중복 0, noindex 격리 12편. 허브 HTML 5-view 셸 중복·게임 껍데기 4개는 보완 필요
- **판정**: **부분 충족**
- **실측**: `duplicateTitles`=0 · `duplicateCanonicals`=0 · `noindexShopArticles`=12 · `hubHtmlSimilarityOriginalVsGov`=0.933 · `enThLocalizedArticles`=14 · `enHomeKoreanChars`=0
- **지금 할 일**:
  - [ ] 허브(/original·/gov·/deals·/ranking)가 같은 5-view SPA 셸을 함께 내보내고 있음 → 비활성 view는 SSR에서 빼거나 허브 고유 본문 비중을 높임
  - [ ] /arcade/gomoku·chess·janggi·cat-escape 4개는 서버 응답 텍스트 650자 안팎 → 게임 소개·규칙·FAQ 추가
  - [ ] /playground/memory-match FAQPage 없음 → 다른 게임처럼 FAQ 추가
  - [ ] 12-20 쇼핑 특가 12편은 noindex 유지(승인 전 삭제·갱신 여부는 별도 결정)

### R5. 도메인 연식·유입 부족 (Domain age / traffic / low authority)

- **무엇인가**: 사이트가 오래됐거나 신뢰 신호(외부 언급·검색 유입·색인)가 적으면 '유용한 콘텐츠가 없다'로 판단될 수 있습니다. 도메인 연식은 바꿀 수 없지만 색인·유입·신뢰 신호는 통제할 수 있습니다.
- **현재 상태**: 통제 불가 항목 — 간접 보완만 가능
- **판정**: **통제 불가 (간접 보완)**
- **실측**: `domainLaunched`=2026-12-23 (de facto launch) · `indexableUrlsInSitemap`=651 · `robotsAllowsAiCrawlers`=True · `llmsTxtBytes`=195638 · `rssFeedBytes`=52689 · `sitemapIndexDetailMaps`=4
- **지금 할 일**:
  - [ ] Google Search Console·네이버 서치어드바이저·다음 검색에 sitemap 재제출(현재 651 URL)
  - [ ] IndexNow(빙) 제출 — 신규·수정 글마다 URL 통지
  - [ ] RSS·llms.txt·공식 SNS 4곳 링크를 글마다 연결 유지(AI 검색 인용 대비)
  - [ ] 허브·관련 글 내부 링크로 크롤 깊이를 3클릭 이내로 낮춤(P0-4 선행)

## 3. JSON-LD 점검표와 코드 스펙

### 3-1. 현재 커버리지

| 타입 | 현재 | 비고 |
|---|---|---|
| Organization | misc 46/117 · 기사 0/421 | 속성 부족(publishingPrinciples 등 없음) |
| WebSite | misc 46/117 · 기사 0/421 | 기사 페이지 @graph에 노드 없음 |
| Article | 421/421 | author Organization 고정·citation 0·dateModified=datePublished 421 |
| BreadcrumbList | 421/421 | 정상 73 · 자기 주소 315 · 허브 단계 누락 33 |
| FAQPage | 129/421 | 화면 FAQ와 일치 |
| HowTo | 2/421 | 정상 |
| Recipe | 0/16 | 신규 추가 |
| Event | 0/19 | 신규 추가(일정 확인분만) |

### 3-2. Organization (+ 편집팀 Organization 신규)

모든 페이지 `@graph` 첫머리에 아래 세 노드를 둡니다. 속성 중 `foundingDate`는 2026-12-23 정식 오픈 기준이며, `contactPoint`는 이메일 값 없이 **URL(`/contact`)** 만 넣습니다(개인 메일·전화 노출 0).

```json
{
 "@type": "Organization",
 "@id": "https://dpick.net/#organization",
 "name": "디픽넷 (DPick)",
 "alternateName": [
  "디픽",
  "디픽넷",
  "DPick",
  "DPick.net"
 ],
 "url": "https://dpick.net/",
 "logo": {
  "@type": "ImageObject",
  "url": "https://dpick.net/assets/icon-512.png",
  "width": 512,
  "height": 512
 },
 "description": "커뮤니티 인기글·핫딜·쇼핑랭킹·디픽매거진·금융·생활 계산기를 한곳에서 제공하는 한국 생활 정보 큐레이션 사이트",
 "foundingDate": "2026-12-23",
 "inLanguage": "ko-KR",
 "publishingPrinciples": "https://dpick.net/editorial",
 "correctionsPolicy": "https://dpick.net/editorial#corrections",
 "actionableFeedbackPolicy": "https://dpick.net/contact",
 "ownershipFundingInfo": "https://dpick.net/about#ads",
 "contactPoint": {
  "@type": "ContactPoint",
  "contactType": "customer support",
  "url": "https://dpick.net/contact",
  "availableLanguage": [
   "ko"
  ]
 },
 "sameAs": [
  "https://www.instagram.com/dpick_today",
  "https://www.threads.com/@dpick_today",
  "https://www.facebook.com/profile.php?id=61598162940744",
  "https://blog.naver.com/dpick-net"
 ]
}
```

```json
{
 "@type": "Organization",
 "@id": "https://dpick.net/#editorial-team",
 "name": "디픽넷 편집팀",
 "url": "https://dpick.net/editorial#who",
 "parentOrganization": {
  "@id": "https://dpick.net/#organization"
 },
 "description": "디픽넷의 기사·계산기 안내를 작성하고 검수하는 편집 주체"
}
```

현재 Organization은 `@id·name·alternateName·url·logo.url·sameAs` 뿐입니다. 추가할 것: `description·foundingDate·publishingPrinciples·correctionsPolicy·actionableFeedbackPolicy·ownershipFundingInfo·contactPoint·logo.width/height`. `ownershipFundingInfo`는 `/about`에 `id="ads"` 앵커를 만들고(CP-1) 연결합니다.

### 3-3. WebSite

```json
{
 "@type": "WebSite",
 "@id": "https://dpick.net/#website",
 "name": "디픽넷 (DPick)",
 "alternateName": [
  "디픽",
  "디픽넷",
  "DPick",
  "DPick.net"
 ],
 "url": "https://dpick.net/",
 "description": "커뮤니티 인기글·핫딜·경제 뉴스·디픽매거진·금융 계산기 26종을 한곳에서 제공하는 종합 커뮤니티 큐레이션 플랫폼",
 "inLanguage": "ko-KR",
 "publisher": {
  "@id": "https://dpick.net/#organization"
 },
 "license": "https://dpick.net/terms",
 "copyrightHolder": {
  "@id": "https://dpick.net/#organization"
 },
 "potentialAction": {
  "@type": "SearchAction",
  "target": "https://dpick.net/?q={search_term_string}",
  "query-input": "required name=search_term_string"
 }
}
```

추가: `license`(/terms) · `copyrightHolder`. 기사 페이지 `isPartOf`는 `{ "@id": "https://dpick.net/#website" }` 참조로.

### 3-4. Article — 템플릿과 필드 규칙

```json
{
 "@type": "Article",
 "@id": "{articleUrl}#article",
 "headline": "{title}",
 "description": "{metaDescription}",
 "datePublished": "{publishedAt (ISO 8601)}",
 "dateModified": "{dateModified — 최초 발행 뒤 내용을 고친 경우 그 수정 시각, 없으면 datePublished와 같은 값}",
 "inLanguage": "ko-KR",
 "articleSection": "{badge}",
 "author": {
  "@id": "https://dpick.net/#editorial-team"
 },
 "publisher": {
  "@type": "Organization",
  "@id": "https://dpick.net/#organization",
  "name": "디픽넷 (DPick)",
  "url": "https://dpick.net/",
  "logo": {
   "@type": "ImageObject",
   "url": "https://dpick.net/assets/icon-512.png",
   "width": 512,
   "height": 512
  }
 },
 "mainEntityOfPage": {
  "@type": "WebPage",
  "@id": "{articleUrl}"
 },
 "image": [
  "{images[0]}",
  "{images[1]}",
  "..."
 ],
 "citation": [
  {
   "@type": "CreativeWork",
   "name": "{organization} — {title 앞부분}",
   "url": "{sources[].url}",
   "datePublished": "{sources[].publishedDate}"
  }
 ],
 "isBasedOn": [
  "{sources[].url}"
 ],
 "about": {
  "@type": "Thing",
  "name": "{origCatLabel 또는 badge}"
 },
 "isAccessibleForFree": true,
 "isPartOf": {
  "@id": "https://dpick.net/#website"
 }
}
```

**필드 규칙**

- dateModified: 내용을 고쳐 발행할 때만 datePublished와 다른 값을 넣는다. 고치지 않았으면 datePublished와 같은 값.
- citation: articles.json의 sources[] 각 항목을 CreativeWork로. name = '{organization} — {title에서 첫 " — " 앞부분, 최대 90자}', url = sources[].url, datePublished = sources[].publishedDate(없으면 필드 생략). 최대 6개.
- isBasedOn: sources[].url 배열.
- about: origCatLabel이 있으면 그 값, 없으면 badge.
- author: {@id: https://dpick.net/#editorial-team} — 인라인 Organization 대신 @graph의 TEAM_NODE 참조로 통일.
- image: 절대 URL(https://dpick.net/assets/img/articles/...). 2~3장 유지.
- articleSection: 기존 badge 값 유지(디픽매거진/디픽레시피/축제/...).
- keywords: 기존 keywords에서 중복 접두('디픽매거진, 디픽넷, DPick' 반복) 제거하고 본문 핵심 키워드 5~8개로 정리(현재 제목이 키워드에 그대로 들어가는 경우 많음).

**적용 예시(실제 라이브 기사 데이터로 렌더)** — `dpick-original-20261230-marriage-grant-100-2027`

```json
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "Organization",
   "@id": "https://dpick.net/#organization",
   "name": "디픽넷 (DPick)",
   "alternateName": [
    "디픽",
    "디픽넷",
    "DPick",
    "DPick.net"
   ],
   "url": "https://dpick.net/",
   "logo": {
    "@type": "ImageObject",
    "url": "https://dpick.net/assets/icon-512.png",
    "width": 512,
    "height": 512
   },
   "description": "커뮤니티 인기글·핫딜·쇼핑랭킹·디픽매거진·금융·생활 계산기를 한곳에서 제공하는 한국 생활 정보 큐레이션 사이트",
   "foundingDate": "2026-12-23",
   "inLanguage": "ko-KR",
   "publishingPrinciples": "https://dpick.net/editorial",
   "correctionsPolicy": "https://dpick.net/editorial#corrections",
   "actionableFeedbackPolicy": "https://dpick.net/contact",
   "ownershipFundingInfo": "https://dpick.net/about#ads",
   "contactPoint": {
    "@type": "ContactPoint",
    "contactType": "customer support",
    "url": "https://dpick.net/contact",
    "availableLanguage": [
     "ko"
    ]
   },
   "sameAs": [
    "https://www.instagram.com/dpick_today",
    "https://www.threads.com/@dpick_today",
    "https://www.facebook.com/profile.php?id=61598162940744",
    "https://blog.naver.com/dpick-net"
   ]
  },
  {
   "@type": "Organization",
   "@id": "https://dpick.net/#editorial-team",
   "name": "디픽넷 편집팀",
   "url": "https://dpick.net/editorial#who",
   "parentOrganization": {
    "@id": "https://dpick.net/#organization"
   },
   "description": "디픽넷의 기사·계산기 안내를 작성하고 검수하는 편집 주체"
  },
  {
   "@type": "WebSite",
   "@id": "https://dpick.net/#website",
   "name": "디픽넷 (DPick)",
   "url": "https://dpick.net/",
   "publisher": {
    "@id": "https://dpick.net/#organization"
   },
   "inLanguage": "ko-KR"
  },
  {
   "@type": "Article",
   "@id": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027#article",
   "headline": "2027년 혼인신고하면 부부 100만 원 '혼인지원금' — 1월 1일 신고분부터, 신청·지급은 하반기",
   "description": "2027년 1월 1일 이후 혼인신고한 부부에게 1인당 50만 원, 부부 100만 원의 혼인지원금이 1회 지급될 예정입니다. 소득·연령 무관, 2027년 하반기 신청·지급 예정. 기존 혼인세액공제는 2026년 12월 31일 신고분까지 1인당 50만 원. 지급 근거와 일정, 신청 전 확인할 점을 정리했습니다.",
   "datePublished": "2026-12-31T08:15:00Z",
   "dateModified": "2026-12-31T08:15:00Z",
   "inLanguage": "ko-KR",
   "articleSection": "디픽매거진",
   "author": {
    "@id": "https://dpick.net/#editorial-team"
   },
   "publisher": {
    "@id": "https://dpick.net/#organization"
   },
   "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"
   },
   "image": [
    "https://dpick.net/assets/img/articles/dpick-original-20261230-marriage-grant-100-2027-2.webp",
    "https://dpick.net/assets/img/articles/dpick-original-20261230-marriage-grant-100-2027-3.webp"
   ],
   "citation": [
    {
     "@type": "CreativeWork",
     "name": "성평등가족부 — 보도설명자료 「“혼인지원금은 혼인세액공제의 한계를 보완하는 보편적 지원입니다.”」 (2026-11-11)",
     "url": "https://www.mogef.go.kr/nw/rpd/nw_rpd_s001d.do?bbtSn=711521&mid=news406",
     "datePublished": "2026-11-11"
    },
    {
     "@type": "CreativeWork",
     "name": "대통령 직속 인구전략위원회 — 보도자료 「2027년 꼭 챙겨야 할 인구정책 22선」 (2026-12-22)",
     "url": "https://www.betterfuture.go.kr/home/kor/M922695586/board.do?act=detail&idx=cb00d1a0008a85e71a41b8741facbffe1db4697ad440aa5c81ca5bae5a3cabd9",
     "datePublished": "2026-12-22"
    },
    {
     "@type": "CreativeWork",
     "name": "대통령 직속 인구전략위원회 — 정책참고자료 「혜택의 판이 커진다! 2027년 꼭 챙겨야 할 인구정책」 (2026-12-22)",
     "url": "https://www.betterfuture.go.kr/home/kor/M916047858/board.do?act=detail&deleteAt=N&idx=cb00d1a0008a85e71a41b8741facbffe746e461bb96b02567d32150f7511f472&pageIndex=1",
     "datePublished": "2026-12-22"
    },
    {
     "@type": "CreativeWork",
     "name": "국가법령정보센터 — 조문정보",
     "url": "https://law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=009200&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11",
     "datePublished": "2026-12-22"
    }
   ],
   "isBasedOn": [
    "https://www.mogef.go.kr/nw/rpd/nw_rpd_s001d.do?bbtSn=711521&mid=news406",
    "https://www.betterfuture.go.kr/home/kor/M922695586/board.do?act=detail&idx=cb00d1a0008a85e71a41b8741facbffe1db4697ad440aa5c81ca5bae5a3cabd9",
    "https://www.betterfuture.go.kr/home/kor/M916047858/board.do?act=detail&deleteAt=N&idx=cb00d1a0008a85e71a41b8741facbffe746e461bb96b02567d32150f7511f472&pageIndex=1",
    "https://law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=009200&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11"
   ],
   "about": {
    "@type": "Thing",
    "name": "정부혜택"
   },
   "isAccessibleForFree": true,
   "isPartOf": {
    "@id": "https://dpick.net/#website"
   }
  },
  {
   "@type": "BreadcrumbList",
   "@id": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027#breadcrumb",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "홈",
     "item": "https://dpick.net/"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "디픽매거진",
     "item": "https://dpick.net/original"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "정부혜택",
     "item": "https://dpick.net/magazine/gov"
    },
    {
     "@type": "ListItem",
     "position": 4,
     "name": "2027년 혼인신고하면 부부 100만 원 '혼인지원금' — 1월 1일 신고분부터, 신청·지급은 하반기",
     "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"
    }
   ]
  }
 ]
}
```

### 3-5. BreadcrumbList — 348편 수정 매핑

현재: 정상 73편(17.3%) · 자기 주소 중간 단계 315편 · 허브 단계 누락 33편(recipe 16·gov 6·hobby 11·기타 6).

| 조건 | itemListElement (position 순) | 메모 |
|---|---|---|
| kind == 'shop' | 홈 https://dpick.net/ › 오늘의 쇼핑랭킹100 https://dpick.net/ranking › {title} {articleUrl} | 현재도 정상(73편). 그대로 둡니다. |
| kind == 'recipe' | 홈 › 디픽넷 레시피 https://dpick.net/recipe › {title} self | 현재 2단계(자기 링크만) → /recipe 단계 추가(16편). |
| kind == 'festival' | 홈 › 디픽넷 축제 https://dpick.net/festival › 축제·{계절} (링크 없는 라벨은 JSON-LD에서 제외) › {title} self | 3단계 라벨 URL이 자기 주소로 되어 있음 → /festival 허브로 고정(19편). |
| kind == 'hobby' | 홈 › 디픽넷 취미 https://dpick.net/hobby › {title} self | 현재 4단계 중 3단계가 자기 주소(12편 중 5편은 2단계) → /hobby로 고정. |
| kind == 'gov' | 홈 › 정부혜택 https://dpick.net/gov › {title} self | 현재 2단계 → /gov 단계 추가(6편). |
| origCat ∈ {economy,shop,ai,gov,tip,travel,issue,briefing} (위 kind 제외) | 홈 › 디픽매거진 https://dpick.net/original › {origCatLabel} https://dpick.net/magazine/{origCat} › {title} self | 현재 3단계 item이 글 URL과 같은 자기 주소(315편) → 카테고리 허브 URL로 교체. |
| 그 외(origCat 없음) | 홈 › 디픽매거진 https://dpick.net/original › {title} self | 자기 주소인 중간 단계를 빼고 3단계로. |

변경 전(3·4단계가 같은 URL):

```json
[
 {
  "@type": "ListItem",
  "position": 3,
  "name": "정부혜택·제도",
  "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"
 },
 {
  "@type": "ListItem",
  "position": 4,
  "name": "2027년 혼인신고하면 …",
  "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"
 }
]
```

변경 후(3단계 = 카테고리 허브):

```json
[
 {
  "@type": "ListItem",
  "position": 3,
  "name": "정부혜택",
  "item": "https://dpick.net/magazine/gov"
 },
 {
  "@type": "ListItem",
  "position": 4,
  "name": "2027년 혼인신고하면 …",
  "item": "https://dpick.net/articles/dpick-original-20261230-marriage-grant-100-2027"
 }
]
```

### 3-6. FAQPage

- 현재 129/421편, 화면 FAQ와 일치. **없는 기사에 FAQ를 새로 만들지 않습니다.** Question.name·acceptedAnswer.text는 화면 문구와 글자 그대로 같아야 합니다.

### 3-7. Recipe (신규 16편)

```json
{
 "@type": "Recipe",
 "@id": "{articleUrl}#recipe",
 "name": "{title}",
 "image": [
  "{images[]}"
 ],
 "author": {
  "@id": "https://dpick.net/#editorial-team"
 },
 "datePublished": "{publishedAt}",
 "description": "{summary}",
 "recipeCategory": "{recipeCategory — 국·찌개/반찬/간편식 등 기존 분류}",
 "recipeCuisine": "한식",
 "keywords": "{keywords}",
 "recipeYield": "{recipeMeta.servings}",
 "prepTime": "PT{recipeMeta.prepTimeMinutes}M",
 "cookTime": "PT{recipeMeta.cookTimeMinutes}M",
 "totalTime": "PT{recipeMeta.totalTimeMinutes}M",
 "recipeIngredient": [
  "{ingredients.main[].name} {ingredients.main[].amount}",
  "..."
 ],
 "recipeInstructions": [
  {
   "@type": "HowToStep",
   "position": 1,
   "name": "{steps[0].title}",
   "text": "{steps[0].text}"
  }
 ],
 "isPartOf": {
  "@id": "https://dpick.net/#website"
 }
}
```

- ingredients: main+sub의 각 항목을 '{name} {amount}' 문자열로(예: '배추잎 6장'). note는 넣지 않는다(과한 설명 방지).
- recipeInstructions: steps[] 순서대로 HowToStep(position, name=title, text=text). tip은 text에 이어 붙이지 말고 생략.
- prepTime/cookTime/totalTime: 값이 숫자일 때만 PT{n}M. estimatedKcalPerServing는 문자열 추정치이므로 nutrition에 넣지 않는다.
- 이미 Recipe·FAQPage·Article·BreadcrumbList 4개가 함께 @graph에 들어감.

### 3-8. Event (신규 — 공식 일정 확인 축제만)

```json
{
 "@type": "Event",
 "@id": "{articleUrl}#event",
 "name": "{축제 이름}",
 "startDate": "{YYYY-MM-DD — 기사 본문·공식 출처에서 확인된 개최 시작일}",
 "endDate": "{YYYY-MM-DD — 공식 출처에서 확인된 종료일}",
 "eventStatus": "https://schema.org/EventScheduled",
 "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
 "location": {
  "@type": "Place",
  "name": "{장소}",
  "address": {
   "@type": "PostalAddress",
   "addressRegion": "{regionTag}",
   "addressCountry": "KR"
  }
 },
 "offers": {
  "@type": "Offer",
  "price": "0",
  "priceCurrency": "KRW",
  "availability": "https://schema.org/InStock",
  "url": "{articleUrl}"
 },
 "image": [
  "{images[]}"
 ],
 "description": "{summary}",
 "isPartOf": {
  "@id": "https://dpick.net/#website"
 }
}
```

- startDate·endDate가 본문 또는 공식 출처에서 확인된 축제만 Event를 넣는다. 확인되지 않은 날짜를 만들지 않는다.
- 무료 입장이 공식 자료에 있을 때만 offers.price '0'. 유료·혼합이면 offers 생략.
- 이미 끝난 축제(festivalStatus=ended)에는 Event를 넣지 않거나 화면에 종료 표시를 먼저 한다.
- location.name·address.addressRegion은 기사 본문의 장소·regionTag 그대로.

### 3-9. 허브 CollectionPage + ItemList

```json
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "CollectionPage",
   "@id": "https://dpick.net/magazine/economy#webpage",
   "url": "https://dpick.net/magazine/economy",
   "name": "경제·재테크 — 디픽매거진",
   "description": "…",
   "inLanguage": "ko-KR",
   "isPartOf": {
    "@id": "https://dpick.net/#website"
   },
   "publisher": {
    "@id": "https://dpick.net/#organization"
   },
   "breadcrumb": {
    "@id": "https://dpick.net/magazine/economy#breadcrumb"
   },
   "mainEntity": {
    "@id": "https://dpick.net/magazine/economy#itemlist"
   }
  },
  {
   "@type": "ItemList",
   "@id": "https://dpick.net/magazine/economy#itemlist",
   "numberOfItems": 30,
   "itemListOrder": "https://schema.org/ItemListOrderDescending",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "url": "https://dpick.net/articles/{id}",
     "name": "{title}"
    }
   ]
  },
  {
   "@type": "BreadcrumbList",
   "@id": "https://dpick.net/magazine/economy#breadcrumb",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "홈",
     "item": "https://dpick.net/"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "디픽매거진",
     "item": "https://dpick.net/original"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "경제·재테크",
     "item": "https://dpick.net/magazine/economy"
    }
   ]
  }
 ]
}
```

## 4. 내부링크·카테고리 허브 스펙

### 4-1. 현재 상태

- 허브에서 기사로 가는 SSR 링크: `/original` 20편 · `/gov` 30편 · `/recipe` 16편 · `/hobby` 12편 · `/festival` 19편
- 어떤 비(非)기사 페이지에서도 링크되지 않는 기사: **312편 / 421**
- 고립(들어오는 링크 0): `dpick-jan2027-04-seollal-gift-sets-budget`, `levelup-2048`
- 카테고리 허브 0개: `/original?cat={key}` 는 JS 필터만 돌고 8개 URL 모두 같은 HTML·canonical `/original`
- `/original` vs `/gov` `<main>` 유사도 0.933 (5-view SPA 셸을 함께 내보냄)

### 4-2. 카테고리 허브 8개 (그대로 구현)

| key | 라벨 | URL | 편수 | titleTag | h1 | metaDescription |
|---|---|---|---:|---|---|---|
| `economy` | 경제·재테크 | `/magazine/economy` | 76 | 경제·재테크 — 금리·세금·연금·청약 가이드 \| 디픽넷 | 경제·재테크 — 디픽매거진 | 디픽넷 경제·재테크 카테고리. 금리·세금·연금·청약·환급처럼 생활에 바로 닿는 제도를 공개 법령과 공공기관 자료로 정리한 기사 목록입니다. |
| `shop` | 쇼핑·추천템 | `/magazine/shop` | 66 | 쇼핑·추천템 — 사기 전에 보는 고르는 기준 \| 디픽넷 | 쇼핑·추천템 — 디픽매거진 | 디픽넷 쇼핑·추천템 카테고리. 계절 가전·생활용품·선물세트를 공개 스펙과 판매 정보로 비교한 기사 목록입니다. 제휴 링크에는 대가성 고지를 먼저 표시합니다. |
| `ai` | IT·AI | `/magazine/ai` | 57 | IT·AI — 스마트폰·PC·AI 서비스·보안 가이드 \| 디픽넷 | IT·AI — 디픽매거진 | 디픽넷 IT·AI 카테고리. 스마트폰·PC·가전과 생성형 AI 서비스, 보안 이슈를 공개 발표 자료와 공식 안내로 정리한 기사 목록입니다. |
| `gov` | 정부혜택 | `/magazine/gov` | 54 | 정부혜택 — 지원금·환급·바우처 총정리 \| 디픽넷 | 정부혜택 — 디픽매거진 | 디픽넷 정부혜택 카테고리. 정부·지자체 지원금, 환급, 바우처를 공식 보도자료와 공고, 법령 기준으로 정리한 기사 목록입니다. |
| `tip` | 생활꿀팁 | `/magazine/tip` | 50 | 생활꿀팁 — 청소·세탁·냉난방·소비자 권리 \| 디픽넷 | 생활꿀팁 — 디픽매거진 | 디픽넷 생활꿀팁 카테고리. 청소·세탁·냉난방·안전·소비자 권리처럼 매일 쓰는 생활 지식을 공공 안내와 공식 자료로 정리한 기사 목록입니다. |
| `travel` | 여행 | `/magazine/travel` | 42 | 여행 — 국내·해외 여행 준비 가이드 \| 디픽넷 | 여행 — 디픽매거진 | 디픽넷 여행 카테고리. 국내·해외 여행에 필요한 교통·숙박·입국 절차·보험·요금 정보를 공식 안내와 확인 자료로 정리한 기사 목록입니다. |
| `issue` | 이슈·트렌드 | `/magazine/issue` | 31 | 이슈·트렌드 — 오늘의 날씨·물가·정책·산업 \| 디픽넷 | 이슈·트렌드 — 디픽매거진 | 디픽넷 이슈·트렌드 카테고리. 그날의 날씨·물가·정책·산업 뉴스 중 생활에 영향을 주는 이슈를 공개 자료와 공식 발표로 정리한 기사 목록입니다. |
| `briefing` | 브리핑 | `/magazine/briefing` | 10 | 브리핑 — 매일 아침 3줄 요약 \| 디픽넷 | 브리핑 — 디픽매거진 | 디픽넷 브리핑 카테고리. 매일 아침 오늘의 날씨와 특가, 전날 물가·부동산 지표를 3줄 요약으로 정리한 기사 목록입니다. |

**경제·재테크** (`/magazine/economy`) — 76편
- 소개 카피(그대로): 금리·세금·연금·청약처럼 생활에 바로 닿는 경제 제도를 공개 법령과 공공기관 자료로 풀어 씁니다. 2026·2027년에 바뀌는 제도와 지원금, 계산으로 확인할 수 있는 금액을 함께 정리합니다.
- 하위 주제: 금리·예적금, 연말정산·세금, 연금·IRP, 청약·부동산, 환급·지원금
- 함께 보기: `/calc/salary` · `/calc/isa` · `/calc/year-end-refund` · `/calc/acqtax` · `/calc/pension-credit`
**쇼핑·추천템** (`/magazine/shop`) — 66편
- 소개 카피(그대로): 계절 가전·생활용품·선물세트를 공개된 제품 정보와 스펙을 보고 고르는 기준을 정리합니다. 제휴 링크가 있는 글은 대가성 고지를 먼저 표시하고, 가격은 판매처에서 확인하도록 안내합니다.
- 하위 주제: 계절 가전, 생활용품, 선물세트, 디지털 기기
- 함께 보기: `/ranking` · `/deals` · `/calc/unit-price`
**IT·AI** (`/magazine/ai`) — 57편
- 소개 카피(그대로): 스마트폰·PC·가전부터 생성형 AI 서비스와 보안 이슈까지, 공개된 발표 자료와 공식 안내를 확인해 정리합니다. 새 기능·요금제·정책 변경을 날짜와 출처와 함께 다룹니다.
- 하위 주제: 생성형 AI, 스마트폰·PC, 가전·디지털, 보안·계정
- 함께 보기: `/news` · `/calc/esim-data` · `/playground`
**정부혜택** (`/magazine/gov`) — 54편
- 소개 카피(그대로): 정부와 지자체의 지원금·환급·바우처를 공식 보도자료·공고와 법령 기준으로 정리합니다. 신청 기간·대상·금액을 확인하고, 디픽넷은 신청을 대행하지 않는다는 점을 분명히 적습니다.
- 하위 주제: 청년·주거, 출산·육아, 소상공인, 감면·환급, 바우처
- 함께 보기: `/gov` · `/welfare` · `/calc/minwage` · `/calc/parental-leave` · `/calc/unemployment`
**생활꿀팁** (`/magazine/tip`) — 50편
- 소개 카피(그대로): 청소·세탁·냉난방·안전·소비자 권리처럼 매일 쓰는 생활 지식을 공공 안내와 공식 기관 자료로 확인해 정리합니다. 바로 따라 할 수 있는 순서와 체크리스트를 함께 담습니다.
- 하위 주제: 청소·세탁, 냉난방·에너지, 안전·화재, 소비자 권리
- 함께 보기: `/calc/living-cost` · `/calc/electricity` · `/calc/unit-price` · `/recipe`
**여행** (`/magazine/travel`) — 42편
- 소개 카피(그대로): 국내·해외 여행 준비에 필요한 교통·숙박·입국 절차·보험·요금 정보를 공식 안내와 확인 자료로 정리합니다. 출발 전에 다시 확인해야 할 항목을 기준일과 함께 적습니다.
- 하위 주제: 국내 여행, 해외 여행, 항공·교통, eSIM·보험
- 함께 보기: `/festival` · `/esim-korea` · `/korea-transport` · `/korea-travel-insurance` · `/calc/esim-data`
**이슈·트렌드** (`/magazine/issue`) — 31편
- 소개 카피(그대로): 그날의 날씨·물가·정책·산업 뉴스 중 생활에 영향을 주는 이슈를 공개 자료와 공식 발표로 정리합니다. 보도 시점과 확인 시점을 함께 표시합니다.
- 하위 주제: 날씨·재난, 물가·생활경제, 정책·제도, 산업·기업
- 함께 보기: `/news` · `/ranking` · `/deals`
**브리핑** (`/magazine/briefing`) — 10편
- 소개 카피(그대로): 매일 아침 오늘의 날씨와 특가, 전날 물가·부동산 지표를 3줄 요약으로 정리합니다. 원문 출처와 기준 시각을 함께 표시합니다.
- 하위 주제: 아침 브리핑, 오늘의 날씨, 특가·물가
- 함께 보기: `/original` · `/deals` · `/ranking` · `/gov`

### 4-3. 허브 페이지 템플릿

- **라우트**: 신규 정적 경로 /magazine/{key} 권장 (_worker.js 라우트 1개 추가). 라우팅 변경이 어렵다면 대체안: /original?cat={key} 를 SSR에서 실제 필터링하고 canonical을 자기 주소로 두며 사이트맵에 등재.
- **SSR**: 목록은 서버 응답 HTML에 전체 글 링크(페이지당 30편 + /magazine/{key}/page/{n} 페이지네이션)로 담습니다. 현재 /original?cat= 은 JS 필터만 있어 크롤러가 카테고리 목록을 따라갈 수 없습니다.
- **구성 순서**:
  breadcrumb: 디픽넷 홈 › 디픽매거진(/original) › {label}
  h1: {h1} + 한 줄 설명 {intro}
  최신 글 목록 (SSR, 카드마다 제목·요약 1~2줄·발행일·읽는 시간)
  이 카테고리에서 많이 본 글 5편 (내부 링크)
  함께 보면 좋은 계산기·가이드 {related}
  다른 카테고리 7개 + 디픽매거진 전체(/original)
  편집 원칙 안내 한 줄: '디픽넷 편집팀이 공식 자료를 확인해 작성합니다. 편집 원칙 보기 → /editorial'
- **ItemList**: JSON-LD ItemList의 itemListElement는 현재 페이지에 실제로 링크된 글만 담습니다(최대 30개, position 1..n, url = https://dpick.net/articles/{id}).
- **lastmod**: sitemap lastmod는 목록에 걸린 가장 최근 글의 발행일(또는 허브 내용 수정일)로 둡니다.

### 4-4. 고립 페이지 2건 해소

- `https://dpick.net/articles/dpick-jan2027-04-seollal-gift-sets-budget` — 2027 설 선물세트 예산별 추천 — 3만·5만·10만 원대 스팸·굴비·과일·한우·홍삼 고르는 법
  - /magazine/shop 허브 목록에 노출(카테고리 shop 확인)
  - 같은 설·명절 주제 기사 2~3편의 '관련 글'에 추가
  - sitemap lastmod는 발행일 그대로
- `https://dpick.net/playground/levelup-2048` — 레벨업 2048 — 4대 테마 2048 퍼즐 게임
  - /playground 게임 목록 카드에 추가
  - 다른 2048·퍼즐 게임 페이지의 '다른 게임' 링크에 추가

### 4-5. 관련 글 링크 규칙

- 모든 기사 '다른 디픽매거진 / 더 보기'는 같은 카테고리 허브(/magazine/{key}) 링크를 포함한다.
- 관련 글 4편 중 최소 1편은 같은 origCat(또는 같은 kind)에서 고른다.
- 카테고리 허브에서 닿지 않는 글은 허브 목록에 반드시 포함(전체 페이지네이션).
- 기사 → 계산기 관련 링크(relatedCalculator)는 이미 있는 구조를 유지하고, 계산기 → 기사 링크(함께 보면 좋은 글)도 유지.

**사이트맵 추가 URL**: `/magazine/economy` · `/magazine/shop` · `/magazine/ai` · `/magazine/gov` · `/magazine/tip` · `/magazine/travel` · `/magazine/issue` · `/magazine/briefing` · `/editorial`

## 5. 신설 페이지·카피 패치

### 5-1. `/editorial` — 편집 원칙과 검수 기준 (전체 카피)

- **경로**: `/editorial` (현재 404) · **titleTag**: `편집 원칙과 검수 기준 | 디픽넷`
- **metaDescription**: 디픽넷이 기사와 계산기를 누가 어떤 자료로 쓰고 검수하는지 안내합니다. 작성 주체, 공식 1차 자료 확인 절차, AI 활용 고지, 광고·제휴와 콘텐츠의 분리, 오류 정정과 업데이트 정책입니다.
- **H1**: 디픽넷 편집 원칙과 검수 기준
- **리드**: 디픽넷(DPick)의 기사와 계산기를 누가, 어떤 자료로, 어떻게 확인해 발행하는지 공개합니다. · 최종 검토 2026년 12월 31일

#### `#who` 누가 쓰나요 — 작성 주체

디픽넷의 기사와 계산기 안내는 디픽넷 편집팀이 씁니다. 모든 기사 상단과 하단에 작성 주체를 표시하고, 기사 구조화 데이터의 작성자(author)도 같은 이름으로 통일합니다.

- 기사 작성·사실 확인 — 공개 자료를 찾아 읽고 근거를 붙여 기사를 씁니다.
- 계산기 검증 — 법령·고시·공식 기관 안내의 요율과 계산식을 확인합니다.
- 교차 검수 — 작성한 글은 발행 전 다른 에디터가 숫자·날짜·명칭과 출처 링크를 다시 확인합니다.

특정 분야 전문가의 감수나 자문을 받지 않은 글은 '감수' 또는 '전문가 검토'라고 표시하지 않습니다.

#### `#sources` 어떤 자료를 근거로 쓰나요 — 출처 검증

- 공식 1차 자료를 우선합니다 — 정부·공공기관 보도자료, 법령(국가법령정보센터), 고시·공고, 공식 기관 안내.
- 기사 하단 '공식 출처' 상자에 기관·자료명·발행일·확인일과 '무엇을 확인했는지'를 적습니다.
- 1차 자료를 확인할 수 없어 언론 보도로만 확인한 내용은 보도 시점을 밝히고 '보도 기준'이라고 표시합니다.
- 숫자·날짜·금액·요율은 발행 전 원문과 다시 대조하고, 기사에 확인일(기준일)을 적습니다.
- 확정되지 않은 계획이나 추정은 추정이라고 밝히고, 확정된 사실처럼 쓰지 않습니다.
- 출처 링크가 닫혔더라도 기관명·자료명·확인일을 남기고, 기준일을 밝혀 다시 확인합니다.

#### `#review` 어떻게 확인하고 발행하나요 — 검수 절차

제목과 요약은 본문이 확인한 내용을 넘어서지 않게 씁니다. 단정적·과장된 표현을 쓰지 않고, 판매·제휴 글에서는 '판매처에서 가격 확인'처럼 구매 시점에 확인할 수 있는 안내를 씁니다.

- 1단계 작성 — 공개 1차 자료를 읽고 근거를 붙여 씁니다.
- 2단계 대조 — 숫자·날짜·금액·명칭을 원문과 하나씩 대조합니다.
- 3단계 발행 점검 — 제목·요약과 본문의 일치, 기준일·출처 링크, 제휴 고지와 AI 이미지 고지의 위치를 확인합니다.

#### `#ai` AI는 어디에 쓰나요

- 기사 본문은 편집팀이 자료를 확인해 직접 작성합니다.
- 기사 이미지는 장면 연출을 위해 AI로 만든 이미지를 사용할 수 있으며, 그 이미지에는 'AI 생성 연출 이미지이며 실제 상품·시설과 다를 수 있습니다'라는 고지를 붙입니다.
- AI 이미지는 실제 촬영 사진으로 표시하지 않으며, 고지 없이 쓰지 않습니다.
- 다국어 페이지에는 AI 번역이 포함될 수 있으며, 내용이 다를 때는 한국어 원문을 기준으로 합니다.
- 다른 커뮤니티의 글을 모아 보여 줄 때는 제목·출처·원문 링크만 표시하고, AI가 만든 요약을 붙이지 않습니다.

#### `#ads` 광고·제휴와 콘텐츠는 분리합니다

- 제휴 링크에는 그 앞에 '쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다' 등 대가성 고지를 먼저 표시합니다.
- 광고주와 제휴사가 기사의 취재 방향이나 평가를 정하지 않습니다.
- 제휴 링크가 없는 기사에는 '이 글에는 제휴 링크가 포함되지 않습니다'라고 밝힙니다.
- 광고·제휴 영역에는 표시를 붙여 편집 콘텐츠와 구분합니다.

#### `#calculators` 계산기 검수 기준

- 26종 계산기는 공개된 법령·고시·공식 기관 안내를 근거로 하며, 각 화면에 기준일과 계산 방식을 표시합니다.
- 요율·법령이 바뀌면 기준일과 계산식, 참고 자료를 함께 갱신합니다.
- 결과는 참고용 추정치이며 투자·법률·세무·의료 자문이 아닙니다. 중요한 결정 전에는 공식 기관과 전문가의 확인을 안내합니다.

#### `#corrections` 정정·업데이트 정책

- 오류 신고 — 문의하기(/contact)에서 '오류 제보'로 알려 주시면 확인 후 정정합니다. 기사 제목·주소와 확인한 공식 자료를 함께 보내 주시면 더 빠릅니다.
- 정정 — 잘못된 내용은 본문에서 바로 고치고, 기사 하단에 정정한 날짜와 내용을 표시하며, 구조화 데이터의 수정일(dateModified)을 그 날짜로 바꿉니다.
- 기준일 갱신 — 제도·요금·일정이 바뀐 기사는 다시 확인해 기준일을 갱신합니다. 끝난 행사나 지난 제도는 글 상단에 종료 사실을 표시합니다.
- 삭제·비공개 — 더 이상 맞지 않거나 바로잡을 수 없는 기사는 비공개 또는 삭제로 처리하고 사이트맵에서 뺍니다.
- 정정 이력 — 여러 차례 고친 기사는 하단에 날짜별 정정 기록을 남깁니다.

#### `#feedback` 연락처와 의견

기사 오류, 출처 요청, 수집 제외, 광고·제휴 문의는 문의하기(/contact)에서 받습니다. 스팸을 막기 위해 이메일 주소는 보안문자를 확인한 뒤 표시되며, 평일 기준 1~2일 안에 답변드립니다.

저작권·게시 중단 요청은 저작권·게시 중단 안내(/copyright)에서 로그인 없이 접수할 수 있습니다.


**JSON-LD**

```json
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "WebPage",
   "@id": "https://dpick.net/editorial#webpage",
   "url": "https://dpick.net/editorial",
   "name": "디픽넷 편집 원칙과 검수 기준",
   "description": "디픽넷이 기사와 계산기를 누가 어떤 자료로 쓰고 검수하는지 안내합니다.",
   "inLanguage": "ko-KR",
   "isPartOf": {
    "@id": "https://dpick.net/#website"
   },
   "about": {
    "@id": "https://dpick.net/#organization"
   },
   "publisher": {
    "@id": "https://dpick.net/#organization"
   },
   "dateModified": "2026-12-31"
  },
  {
   "@type": "BreadcrumbList",
   "@id": "https://dpick.net/editorial#breadcrumb",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "홈",
     "item": "https://dpick.net/"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "편집 원칙",
     "item": "https://dpick.net/editorial"
    }
   ]
  }
 ]
}
```

**링크·등재**: 내부 링크 `/about` `/contact` `/copyright` `/privacy` `/terms` `/original` · 푸터 `편집 원칙` → `/editorial` · sitemap에 `https://dpick.net/editorial` 추가(changefreq monthly, priority 0.7)

### 5-2. 카피·마크업 패치 목록

| ID | 대상 | 우선순위 | 이전 | 이후 | 이유 |
|---|---|---|---|---|---|
| CP-1 | /about (서비스 소개) | P0 | 최종 업데이트 2026년 12월 27일 / (편집 원칙 링크 없음) | 최종 업데이트 2026년 12월 31일 + 첫 문단 아래에 안내 문단 추가: "기사와 계산기를 누가 어떤 기준으로 쓰고 검수하는지는 <a href=\"/editorial\">편집 원칙과 검수 기준</a>에서 확인할 수 있습니다." + h2 '광고 및 제휴 안내'에 id=\"ads\", h2 '면책 안내'에 id=\"disclaimer\" 부여. | Organization.ownershipFundingInfo(https://dpick.net/about#ads)가 가리킬 앵커를 만들고, E-E-A-T 핵심 페이지(/editorial)로 내부 링크를 연결합니다. |
| CP-2 | 전 페이지 푸터 정책 링크 | P0 | <a href="/about">서비스 소개</a> · <a href="/privacy">개인정보처리방침</a> · <a href="/terms">이용약관</a> · <a href="/contact">문의하기</a> | <a href="/editorial">편집 원칙</a> · <a href="/about">서비스 소개</a> · <a href="/privacy">개인정보처리방침</a> · <a href="/terms">이용약관</a> · <a href="/contact">문의하기</a> | 편집 원칙 페이지를 모든 페이지에서 1클릭으로 연결합니다. (푸터 링크는 크롤러가 사이트 전체에서 따라가는 신뢰 신호) |
| CP-3 | 기사 상단 바이라인 (art-head) | P0 | <span class="art-kicker">에디터 직접 작성</span> … <div class="art-meta"><span>에디터 직접 작성</span>…<time datetime="…">2026년 12월 31일 17:15</time>…<span>7분 읽기</span> | <a class="art-kicker" href="/editorial#who">디픽넷 편집팀</a> … <div class="art-meta"><a class="art-byline" href="/editorial#who" rel="author">디픽넷 편집팀</a>…<time datetime="…">2026년 12월 31일 17:15</time>…<span>7분 읽기</span><span class="post-meta-dot"></span><span class="art-checked">확인 {checkedAtKst 날짜}</span> | 작성 주체를 사람이 읽는 글에서도 편집 원칙 페이지로 연결하고, 확인일을 바이라인에 표시합니다. (checkedAtKst 누락 기사는 보정 후 표시) |
| CP-4 | 기사 하단(본문 뒤·다른 기사 목록 앞) | P0 | (없음) | <p class="art-editorial-note">이 기사는 <a href="/editorial#who">디픽넷 편집팀</a>이 공개 1차 자료를 확인해 작성했습니다. <a href="/editorial">작성·검수·정정 기준 보기</a></p> | 기사마다 편집 원칙·정정 정책으로 내부 링크를 연결해 E-E-A-T 신뢰 신호를 만듭니다. |
| CP-5 | 정정한 기사 (해당 기사만) | P1 | (없음) | <aside class="art-correction" role="note"><strong>정정 안내</strong><span>2026-12-31: ○○을 △△로 바로잡았습니다.</span></aside> (본문 상단, 기사 헤더 아래) | 정정 사실과 시점을 본문에 남기고 dateModified와 같은 날짜를 씁니다. 정정 기록이 없는 기사에는 만들지 않습니다. |
| CP-6 | /original 허브 상단 | P1 | ssr-hub-list 20편 + JS 분류 칩(?cat=) | 분류 칩을 <a href="/magazine/{key}"> 링크 8개로 바꾸거나 함께 두고, 허브 상단에 '분류별 글 보기: 경제·재테크 · 쇼핑·추천템 · IT·AI · 정부혜택 · 생활꿀팁 · 여행 · 이슈·트렌드 · 브리핑' 링크 줄 추가. | 카테고리 허브 8개로 들어가는 한 줄 내부 링크(크롤 경로 확보). |
| CP-7 | calcs without 참고 자료 4종 (/calc/dday, /calc/living-cost, /calc/unit-price, /calc/year-end-refund) | P1 | 참고 자료 블록 없음 | '참고 자료' 블록 추가: /calc/year-end-refund → 국세청 연말정산 안내, /calc/unit-price → 공정거래위원회 단위가격 표시 기준, /calc/living-cost → 통계청 가계동향조사·공공요금 고시, /calc/dday → 없음(계산 도우미, 면책 문구만). | 26종 중 22종만 참고 자료가 있습니다. 법령·요율 기반 계산기인데 출처가 비어 있는 곳을 채웁니다. |
| CP-8 | /calc/living-cost JSON-LD | P1 | Article + FAQPage + BreadcrumbList (WebApplication 없음) | 다른 25종과 같이 WebApplication 노드 추가(+Article 유지 가능) | 계산기 26종 중 유일하게 WebApplication 타입이 빠져 있습니다. |
| CP-9 | robots meta 표기 통일 | P2 | 501개 페이지 'index, follow, max-image-preview:large' / 37개 페이지 'index,follow,max-image-preview:large' | 'index, follow, max-image-preview:large' 한 가지로 통일 | 의미는 같으나 템플릿이 두 가지로 갈려 있습니다. |
| CP-10 | 푸터 하단 문구 | P2 | '© 2026 디픽넷 (DPick). All rights reserved.' (기사·허브별 문구가 조금씩 다름) | 기사 하단 푸터에 '디픽매거진은 공개 1차 자료를 바탕으로 디픽넷 편집팀이 작성하며, AI 연출 이미지에는 고지를 표시합니다.'를 공통 문구로 둡니다. | 오리지널 콘텐츠·AI 이미지 고지가 푸터에 일관되게 보이도록 정리합니다. |

## 6. 실행 체크리스트 (P0 → P1 → P2)

### P0 — 승인 전·즉시 (위험 낮고 효과 큼)

| ID | 작업 | 왜 | 어떻게 | 수용 기준 |
|---|---|---|---|---|
| P0-1 | /editorial '편집 원칙과 검수 기준' 페이지 신설 + Organization 연결 + 푸터·sitemap 등재 | E-E-A-T 중 Expertise·Trust의 핵심 근거. 현재 /editorial 404, /about에 편집·검수·정정 정책 없음(편집 원칙 0·검수 0·기준일 0건). | 아래 editorialPage 카피·스키마 그대로 구현 → Organization 노드에 publishingPrinciples·correctionsPolicy·actionableFeedbackPolicy 추가 → 푸터 CP-2 → sitemap.xml에 https://dpick.net/editorial 추가 → /about CP-1 링크·앵커. | https://dpick.net/editorial HTTP 200, index,follow, self-canonical / 홈 Organization JSON-LD에 publishingPrinciples=https://dpick.net/editorial / 모든 페이지 푸터에 /editorial 링크 / sitemap.xml에 /editorial 1건 포함 |
| P0-2 | 기사 작성 주체·확인일 표시 + author 구조화 통일 | byline '에디터 직접 작성'이 링크 없는 배지, Article.author는 사이트 루트 URL만 가진 Organization(421/421), author 값 3종 혼재, author 누락 131편(그중 indexable 119편). | CP-3·CP-4 HTML 적용(디픽넷 편집팀 → /editorial#who, 확인일) → Article.author를 {@id:https://dpick.net/#editorial-team}로 교체하고 @graph에 TEAM_NODE 추가 → author 누락 기사 기본값 '디픽넷 편집팀' → articles.json의 author·byline을 '디픽넷 편집팀' 한 가지로 정규화. | 기사 421편 전부 byline 링크 2곳 상단·하단 / Article JSON-LD author 421/421 #editorial-team / author 누락 0편 / author 값 종류 1개 |
| P0-3 | BreadcrumbList 정상화 (348편) | 자기 주소를 가리키는 중간 단계 315편 + 허브 단계 누락 33편 = 348/421(82.7%)이 잘못된 구조화. Google은 URL이 같은 브레드크럼 단계를 버립니다. | breadcrumbMap 규칙으로 JSON-LD만 수정(화면 브레드크럼은 그대로). 가시 브레드크럼의 '정부혜택·제도' 같은 라벨은 링크 없는 span으로 유지. | BreadcrumbList 중간 item URL이 /articles/ 인 기사 0편 / recipe 16편에 /recipe 단계 / gov 6·hobby 12·festival 19편 허브 단계 존재 |
| P0-4 | 카테고리 허브 8개 신설(/magazine/{key}) + sitemap 등재 | 421편 중 312편이 어떤 허브 페이지에서도 링크되지 않음. 디픽매거진 분류 8개는 JS 필터(/original?cat=)뿐이며 8개 URL 모두 같은 HTML·canonical /original. | hubs 8개 카피·템플릿대로 SSR 목록 + 페이지네이션 + ItemList + Breadcrumb + 다른 허브 링크. 라우팅이 어려우면 /original?cat={key} SSR 필터 + self-canonical 대체안. | 8개 URL HTTP 200·index·self-canonical / 각 허브 HTML에 해당 카테고리 전체 글 링크(페이지 합계 = 카테고리 편수) / sitemap에 8 URL / 기사 421편 중 허브 도달 불가 0편 |
| P0-5 | 고립 페이지 2건 해소 | 들어오는 내부 링크 0개. /articles/dpick-jan2027-04-seollal-gift-sets-budget, /playground/levelup-2048. | 설 선물세트 기사 → /magazine/shop 허브 + 같은 주제(설·명절) 기사 '관련 글'에 링크. levelup-2048 → /playground 게임 목록에 카드 추가. | 두 URL 모두 내부 링크 1개 이상 / 재크롤 시 in-degree ≥ 1 |
| P0-6 | Article JSON-LD에 citation·isBasedOn 추가 + dateModified 규칙 | 공식 출처 상자가 있는 기사 343편인데 citation 0/421. dateModified = datePublished 421/421(100%)라 수정 이력 신호가 없음. | articles.json sources[] → citation(CreativeWork)·isBasedOn(URL). dateModified: 내용을 고치면 그 시각, 아니면 datePublished. 수정 시 checkedAtKst와 함께 갱신. | sources 보유 기사 citation 개수 = sources 개수(최대 6) / 수정 기사 dateModified > datePublished / 보정 계획: data/dpick-checked-at-kst-patch-20261231.json 반영 |
| P0-7 | indexable 얇은 기사 26편 보강 | 1,000자 미만 indexable 26편(noindex 12편 별도). 진행 중인 보강 배치 반영분 확인 후 남은 것 마감. | thinIndexable 목록(본 명세) 순서대로 보강. 보강 시 출처·작성자·checkedAtKst 함께 채움. | indexable 기사 중 1,000자 미만 0편(레시피는 조리 단계 포함 기준) — 실질 24편 / noindex 12편은 그대로 noindex 유지 |

### P1 — 이어서 반영

| ID | 작업 | 왜 | 어떻게 | 수용 기준 |
|---|---|---|---|---|
| P1-1 | Recipe JSON-LD 16편 추가 | 레시피 16편 모두 recipeMeta·ingredients·steps가 이미 있어 새 원고 없이 Recipe 스키마 생성 가능. 현재 0편. | recipeTemplate + 규칙(재료는 main+sub를 '이름 수량'으로, 조리순서는 steps 순서대로 HowToStep, 시간은 PT{분}M). | 16편 모두 Recipe+Article+FAQPage+BreadcrumbList 유효 |
| P1-2 | Event JSON-LD 19편 추가(공식 일정 확인분만) | 축제 19편 중 festivalEndDate 입력 6편뿐. 시작·종료일이 본문·출처에서 확인된 축제만 Event로. | startDate·endDate 둘 다 확인된 편만 Event. 무료가 공식 확인일 때만 price 0, 아니면 offers 생략. 이미 끝난 축제에는 Event를 넣지 않고 화면 문구로 종료를 표시. | 일정 확인 축제 Event 유효 / 확인 안 된 날짜를 만들어 넣은 편 0 |
| P1-3 | Organization·WebSite 노드 보강 및 기사 페이지에 포함 | 기사 421편 @graph에 Organization·WebSite 노드 없음(@id 참조만). misc 117페이지 중 46개만 보유. | ORG_NODE·WEBSITE_NODE·TEAM_NODE를 전 페이지 @graph 앞에 공통 삽입. | 421/421 기사에 세 노드 / Organization 필드 publishingPrinciples 등 4개 링크 포함 |
| P1-4 | 허브 5-view 셸 중복 완화 | /original 과 /gov의 <main> 유사도 0.933, /deals·/ranking도 같은 셸. 고유 본문 비중이 낮아 보임. | SSR 시 활성 view만 출력하거나 hidden 처리하고, 허브 고유 h1·소개·SSR 목록을 <main> 최상단에. | 허브 간 HTML 본문 유사도 0.5 이하 / 각 허브 HTTP 200·canonical 유지 |
| P1-5 | 출처·확인일 누락 indexable 기사 보강 | sources 없음 92편, checkedAtKst 없음 104편(indexable 기준). | data/dpick-checked-at-kst-patch-20261231.json 반영 + sources 없는 기사 공식 출처 조사 또는 '보도 기준' 표시. | indexable sources 없음 0편 목표(우선순위 travel→issue→tip→shop) / checkedAtKst 누락 0 |
| P1-6 | 제휴 링크 있는데 disclosure 없는 기사 1편 보완 | dpick-issue-20261225-09. | 제휴 고지 문구 추가 또는 제휴 링크 제거. | 제휴 링크 보유 기사 disclosure 100% |
| P1-7 | 게임 껍데기 4개·FAQ 1개 보완 | /arcade/gomoku·chess·janggi·cat-escape 서버 응답 ~650자, /playground/memory-match FAQPage 없음. | 게임 소개 2~3문단 + 조작법·규칙 + FAQ 3개. | 4개 게임 텍스트 1,500자 이상·FAQPage / memory-match FAQPage 추가 |
| P1-8 | 검색·수집 채널 등록 점검(sitemap 재제출·IndexNow·RSS) | 도메인 연식·유입은 통제 불가 → 색인 속도로 보완. | GSC·네이버·다음을 확인하고 IndexNow 제출 스크립트를 배포 루틴에 추가. | 651 URL 제출 기록 / 신규 글 배포 시 IndexNow 통지 |

### P2 — 장기

| ID | 작업 | 왜 | 어떻게 | 수용 기준 |
|---|---|---|---|---|
| P2-1 | 계산기 기준일 갱신 주기 문서화 | 26종 기준일 2026-12-21~12-28(19종 12-22). 기준일이 9일 이상 지난 계산기 다수. | 요율 변동 시 갱신, 분기별 재검토일 표시(/editorial #calculators). | 최근 검토일 표시 / 갱신 절차 문서화 |
| P2-2 | 다국어 페이지 정비 | en/th 번역 기사 14편은 본문 번역 정상(한국어 잔존 0)·홈도 정상이나 상단 내비게이션이 한국어(약 740자). | 공통 내비 i18n 적용 또는 다국어 페이지의 내비를 언어별로. | en/th 페이지 한국어 내비 0 |
| P2-3 | robots meta 표기 통일·푸터 공통 문구 통일 | CP-9·CP-10. | 템플릿 1곳 수정. | robots meta 1종 / 푸터 문구 1종 |
| P2-4 | 정정 이력 표시 고도화 | 정정 시 dateModified·정정 박스(CP-5)만으로 부족한 장기 신뢰 자산. | 기사별 수정 이력 배열(revisions[])을 articles.json에 두고 정정 박스에 날짜 목록 표시. | 정정 기사에 날짜별 이력 |

## 7. 가드레일·검증

- **pii**: 실명·전화번호·개인 이메일·계정 0건. 연락은 /contact(보안문자 뒤 dpick.net 도메인 주소)만 사용.
- **fabrication**: 새 수치·경력·수상·인증·전문가 감수 문구를 만들지 않는다. editorial 페이지 문구는 현재 운영 방식(공식 1차 자료 확인·디픽넷 편집팀 작성·AI 연출 이미지 고지·제휴 고지)과 일치하는 사실만 담았다.
- **bannedWording**: 단정적 가격 표현(판매처 확인 안내로 대체) · 보장·단정형 표현 · 확인 안 된 날짜·금액
- **privacy**: 문의 이메일은 계속 보안문자 뒤에 둔다(변경 없음).

**반영 후 라이브 확인 명령**

- `curl -s https://dpick.net/editorial | grep -c '편집 원칙'`
- `curl -s https://dpick.net/ | grep -c publishingPrinciples`
- `curl -s https://dpick.net/articles/<id> | grep -c '#editorial-team'`
- `curl -s https://dpick.net/magazine/economy | grep -c '/articles/'`
- `https://search.google.com/test/rich-results 에서 Article/BreadcrumbList/Recipe 검사`

---
생성 2026-12-31 19:05~19:45 KST · 파일 `data/dpick-adsense-eeat-max-spec-20261231.json`·`data/dpick-adsense-eeat-max-spec-20261231.md` · 라이브·manifest.json 무변경
