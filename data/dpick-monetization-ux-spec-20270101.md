# 디픽넷 수익화 전환 UX 스펙 — 고의도 계산기 26종·영문 40종·새해 가이드·허브 7곳 복붙 패치 (2027-01-01 · v1.2.0)

- **버전**: `v1.2.0` (초판 `v1.0.0` → `v1.1.0` → `v1.2.0` 수정 반영 · 기준 커밋 `e85bb6bfcf1af527941fb6e49bb8bd4a1c178c8f`)
- **수정 시각**: 2027-01-01 14:25 KST · **수정 근거**: 독립 교차검수(재검수) (2027-01-01 13:56~14:05 KST (읽기 전용 공개 HTTP GET) · R-19 본문 문장 라이브 재확인 14:15~14:25 KST)
- **성격**: 스테이징 스펙(추가·수정 전용). 라이브 사이트(dpick.net)·`data/articles.json`·`data/manifest.json` 무변경.
- **기준 스냅샷**: 2027-01-01 05:03~05:12 KST 라이브 읽기 전용 실측 · 자산 버전 `v=20261230a193`
- **항목 수**: 20개 (P0 5 · P1 8 · P2 7) · 상태: open 13, decision 1, info 6
- **적용 순서**: P0 → P1 → P2 (각 항목 `order`). 파일별 편집 묶음은 `applyGuide.fileEditIndex`.
- **적용 전 확인**: 각 항목 `before`가 현재 라이브/생성기와 다르면 그 항목만 건너뛰고 보고한다.
- **수익 누수**: 15건(LEAK-01~LEAK-15) → 항목 매핑은 1장 표.

## 0-A. v1.2.0 수정 반영 내역 — 독립 교차검수 재검수 7건 반영 (누적 R-01~R-25)

| ID | 심각도 | 관련 항목 | 반영 내용 |
|---|---|---|---|
| R-01 | P0 | P0-01, P0-04 | P0-01③·P0-04③ 인라인 렌더 스크립트를 DOMContentLoaded 이후 실행으로 변경(config.js가 defer라 파싱 중에는 window.DPICK_CONFIG가 없음). 승인 시뮬레이션 검증 절차 추가. |
| R-02 | P0 | P0-05, P1-05, P2-04 | P0-05 ④·P1-05 ③에 4페이지(incheon ko/en·korea-travel-insurance ko/en) #artDisclosure 문구 교체 단계 추가 — '제휴 마케팅 링크가 포함되어 있지 않습니다/no affiliate marketing links' 고지 제거(자기모순 해소). |
| R-03 | P1 | P0-01, P0-02, P0-05 | 레거시 rent-conversion·dday 2종의 초대 카드+고지를 P0-01 ⑤ 정적 블록으로 추가(P0-02 calc-next.js 미탑재 대응) — 초대 7/7 배달로 수용기준·문구 정정. |
| R-04 | P1 | P1-04 | calculator 슬롯 박스를 고유 클래스 calc-adwrap(+ .ad-slot.calc-adslot)만 사용하도록 분리 — art-ad·deal-modal-ad 제거로 dedupeAliArt()·initGlobalAds()와 충돌 방지. |
| R-05 | P2 | P0-02, P1-01 | P1-01 신 템플릿 6종 링크를 calc-next(NEXT)와 겹치지 않는 다른 라이브 글로 교체(전부 HTTP 200) — 같은 글 두 번 링크 0. |
| R-06 | P2 | P0-01, P0-02, P0-05, P1-05, P1-06 | 대가성 고지 문단에 '제휴 링크' 배지 + 13px 본문 색 + '디픽넷(링크 주인)' 명시 적용. 가이드·허브는 페이지 클래스 의존 없이 인라인 스타일로 표시. |
| R-07 | P2 | P1-04, P0-02 | P1-04 위치 서술을 실제 DOM 순서에 맞게 '결과 바로 아래(다음 단계 #calcNext 블록 위)'로 정정. |
| R-08 | P3 | P0-02 | 'CALC_NEXT 매핑 25종' → 24종 정정. |
| R-09 | P3 | P0-05 | 'SPA 셸 5곳' → 6곳(/·/en/·/original·/gov·/deals·/ranking) 정정. |
| R-10 | P3 | P0-05 | 본문 밖 전역 링크 사실 반영: 푸터 /pickle 1 + 드로어 초대 2(a.dp-tl-invite·a.dp-tl-atile, rel=sponsored, 고지는 링크 뒤 — 기존 패턴 정리 권장). 제목·진단·증거 정정. |
| R-11 | P3 | P0-03 | 함수명을 artIsGlobal()(window.dpickIsGlobal() 호출)로 정정. CSS 패치에 hr.deal-modal-divider 규칙을 :not(.ads-active)로 한정하는 교체 추가. |
| R-12 | P3 | P0-04 | 수치 정정: 실측 바이트 237,048·235,344 B / 문자 수 227,371·233,293자 / <main> 문자 수 173,193·172,580자. 초판은 문자 수를 바이트로 표기. |
| R-13 | P3 | P1-05, compliance | 제휴 앵커 수를 셀렉터별로 재측정: 전체 문서 a[rel~=sponsored] esim 7·transport 3·start 4·insurance 2·incheon 2 / main 한정 esim 5·transport 1·start 2·insurance 0·incheon 0. insurance data-placement 3(insure-nhis 포함). |
| R-14 | P3 | P1-02 | eSIM 가이드 스니펫을 페이지에 실제로 있는 mp-related·art-section-title·mp-related-list·mp-related-card 클래스와 #i-doc·#i-arrow-right 아이콘으로 교체(#i-chart·calc-seo-* 미존재 대응). |
| R-15 | P3 | P1-07 | /festival·/recipe 스니펫에 인라인 스타일 적용(calc-seo-chip(s) 스타일 미정의 대응). |
| R-16 | P3 | P1-05 | 국문 CTA '온라인 할인가 보기' → '온라인 요금 보기'(중립 표현). 기존 korea-transport·start-korea 라벨 통일은 별건 권장으로 기록. |
| R-17 | P3 | P0-01 | '하단 내비 없다' → 레거시 8종에도 bottom-nav 5탭은 있고, 없는 것은 art-foot(계산기 전체 보기/홈으로 버튼) 블록으로 정정. |
| R-18 | P3 | P2-03, P2-05, baseline | 보충 확인 반영: /muse 200, /en/calc/living-cost 200(109,908 B), 라이브 articles.json 448편(스냅샷 447 + 2027-01-01 08:52 KST 신규 1편). |
| R-19 | P1 | P0-05, P1-05, P2-04 | 4페이지 본문에 남은 '제휴 링크 없음' 문장 6개를 2027-01-01 14:15~14:19 KST 라이브 HTML에서 직접 확인·인용하고 P0-05 ④·P1-05 ③에 변경 전→후 교체 문장으로 추가(상단 #artDisclosure 교체와 같은 배포). 실측 위치: incheon ko/en 각 1=section.art-cautions 마지막 li, korea-travel-insurance ko/en 각 2=div.orig-points 마지막 li 1 + section.art-cautions 마지막 li 1(검수 리포트는 6문장을 모두 art-cautions로 적었으나 insurance 2문장은 orig-points 쪽). 검증 grep을 #artDisclosure 스코프·문장 단위로 한정. P2-04에도 본문 2곳 교체 명시. |
| R-20 | P3 | P0-02 | 스크립트 17페이지(표준 15+mp 2) 중 #calcNext 실제 렌더는 16페이지(esim-data는 CALC_NEXT 미등재) — after② 라벨·apply·acceptance를 '16/17(esim-data 제외)'로 정정, evidence에 scriptPages·calcNextRenderPages 추가. |
| R-21 | P3 | P1-01 | 교체 링크 7개 중 축약·의역 4개(minwage·unit-price·year-end-refund 2편)의 라벨을 라이브 h1 제목 그대로 교체(2027-01-01 14:19 KST 7/7 일치 재확인). acceptance 근거 보강. |
| R-22 | P3 | P0-01 | '같은 링크 표' 표현을 '같은 링크 집합'으로 정정하고 실측을 붙임 — 링크·라벨은 8/8 동일, 순서는 7/8종에서 NEXT와 다름(gift-tax만 동일 순서. 검수 리포트의 6/8·dday 일치 표기보다 1종 많음). 링크·스니펫 변경 없음. |
| R-23 | P3 | P1-03 | P1-03 after① 스니펫에 기존 Related calculators와 같은 h2.art-section-title(아이콘 #i-doc) + div.mp-related-list 래퍼 추가(라이브 /en/calc/paycheck-take-home 구조·아이콘 실재 확인). |
| R-24 | P3 | P0-05 | 초대 링크만 새로 붙는 6페이지(esim-korea·korea-transport·start-korea ko/en)의 #artDisclosure는 현행 '제휴 마케팅 링크' 문구 유지 — 초대 고지는 aside 안 링크 앞 배지+티켓 문장으로 별도 고지됨을 compliance·P0-05 apply·policyCheck에 명시(표현 통일은 다음 배포 선택). |
| R-25 | P3 | P1-05 | P1-05 before①의 /en/incheon-airport-to-seoul 인용을 라이브 영문 h2(class=art-h 'AREX Express vs all-stop train — differences and tickets')와 영문 문단으로 교체(국문 h2 인용 제거). |

> 교차검수 요약: v1.1.0 반영 18건(R-01~R-18)은 전량 해소 판정 · v1.2.0 재검수 반영 P0 0 · P1 1 · P2 0 · P3 6 = 7건. 공개 문서 표기는 "독립 교차검수"로 통일.

## 0. 기준 스냅샷

| 구분 | 실측 요약 |
|---|---|
| AdSense | enabled=true · client `ca-pub-5722243248301893` · slots 전부 빈 문자열(승인 전) → ins 렌더 0. article.js의 dedupeAliArt가 승인 전 `#articleAdSlot` 박스를 제거 |
| 국문 계산기 26종 | 템플릿 F1 표준 15 · F2 mp계산기 2 · F3 레거시 8 · F4 living-cost 1 · articleAdSlot 18 / 없음 8 · 관련 글 있음 11 / 없음 14 |
| 영문 계산기 40종 | articleAdSlot 마크업 40/40 · 제휴 0 · 내부 링크는 관련 계산기 3 + /en/ + /calc?lang=en |
| 가이드 8종(ko/en 각) | 제휴 있음: esim-korea(본문 5·전체 7)·korea-transport(본문 1·전체 3)·start-korea(본문 2·전체 4) / 0: travel-insurance(본문 제휴 아님 표기·data-placement 3)·incheon-airport-to-seoul·convenience-store·tax-refund·grand-sale (전체 문서 값은 드로어 초대 2 포함) |
| 허브 7곳 | articleAdSlot 있음: /calc 1개 / 없음: original·gov·festival·recipe·deals·ranking |
| 새해 가이드 3편 | `data/dpick-newyear-guides-20270101.json` 스테이징만 존재 · 라이브 404 |
| 초대 랜딩 | 랜딩 4개(코드 문자열 노출 0) · 본문(/main) 링크 보유 11페이지(랜딩+SPA 셸 6곳) · 계산기·가이드 0 · 본문 밖 전역 링크: 푸터 /pickle 1 + 드로어 초대 2 · 기사 2편 코드 노출 위반 |
| 교차검수 보충 확인 | /muse 200 · /en/calc/living-cost 200(109,908 B) · 라이브 articles.json 448편(스냅샷 447 + 08:52 KST 신규 1편) |
| v1.2.0 재검수 확인(14:15~14:25 KST) | 본문 '제휴 링크 없음' 문장 6개 확인(incheon ko/en 각 1 · insurance ko/en 각 2, 위치 見 compliance) · 링크 글 제목 h1 7/7 일치 · /en/incheon h2 영문 · /en/calc/paycheck-take-home mp-related 래퍼(h2+div.mp-related-list) · /en/* noindex 등 라이브 드리프트 메모 |

### 계산기 26종 실측 매트릭스

| 계산기 | 템플릿 | 광고슬롯 | article.js | 관련 계산기 | 함께 보면 좋은 글 | 가이드 |
|---|---|---:|---:|---:|---:|---:|
| `/calc/acqtax` | F1 표준 | 1 | O | 3 | 0 | 0 |
| `/calc/annual-leave` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/averaging` | F1 표준 | 1 | O | 3 | 0 | 0 |
| `/calc/card` | F1 표준 | 1 | O | 3 | 2 | 0 |
| `/calc/cartax` | F1 표준 | 1 | O | 3 | 2 | 0 |
| `/calc/compound` | F1 표준 | 1 | O | 3 | 1 | 0 |
| `/calc/customs-duty` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/dday` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/deposit` | F1 표준 | 1 | O | 3 | 1 | 0 |
| `/calc/electricity` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/esim-data` | F1 표준 | 1 | O | 3 | 3 | 0 |
| `/calc/gift-tax` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/housing-score` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/isa` | F1 표준 | 1 | O | 3 | 1 | 0 |
| `/calc/living-cost` | F4 가이드형 | 1 | O | 3 | 0 | 4 |
| `/calc/loan` | F1 표준 | 1 | O | 3 | 2 | 0 |
| `/calc/medical-bill` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/minwage` | F1 표준 | 1 | O | 3 | 0 | 0 |
| `/calc/parental-leave` | F1 표준 | 1 | O | 3 | 2 | 0 |
| `/calc/pension-credit` | F1 표준 | 1 | O | 3 | 4 | 0 |
| `/calc/rent-conversion` | F3 레거시 | 0 | X | 3 | 0 | 0 |
| `/calc/salary` | F1 표준 | 1 | O | 3 | 1 | 0 |
| `/calc/severance` | F1 표준 | 1 | O | 3 | 0 | 0 |
| `/calc/unemployment` | F1 표준 | 1 | O | 3 | 3 | 0 |
| `/calc/unit-price` | F2 mp계산기 | 1 | O | 3 | 0 | 0 |
| `/calc/year-end-refund` | F2 mp계산기 | 1 | O | 3 | 0 | 0 |

### 영문 가이드 8종 실측

| 페이지 | 광고슬롯(마크업) | 제휴 앵커 | 본문 내부 링크 | 계산기 링크 |
|---|---:|---:|---:|---|
| `/en/esim-korea` | 1 | 8 | 7 | — |
| `/en/korea-transport` | 1 | 3 | 7 | — |
| `/en/korea-travel-insurance` | 1 | 6 | 7 | — |
| `/en/start-korea` | 1 | 3 | 9 | /en/calc/living-cost |
| `/en/incheon-airport-to-seoul` | 1 | 0 | 11 | — |
| `/en/korea-convenience-store-guide` | 1 | 0 | 11 | /en/calc/living-cost |
| `/en/korea-shopping-tax-refund` | 1 | 0 | 11 | /en/calc/living-cost |
| `/en/korea-grand-sale-2027` | 0 | 0 | 9 | /en/calc/living-cost |

## 1. 수익 누수 진단 (LEAK)

| ID | 심각도 | 영역 | 누수 | 관련 항목 |
|---|---|---|---|---|
| LEAK-01 | P0 | ad-slot | 레거시 계산기 8종(31%)은 광고 슬롯·article.js가 없어 승인 후에도 광고 0 | P0-01 |
| LEAK-02 | P0 | result-cta | 계산 결과 컨테이너 안 링크 0 (26종 중 esim-data 1종만 3링크) | P0-02 |
| LEAK-03 | P1 | internal-link | '함께 보면 좋은 글' 0인 계산기 14종(54%) | P1-01 |
| LEAK-04 | P1 | ad-slot | 정적 계산기 결과 영역에 calculator 슬롯 0 · article 슬롯은 본문 최하단 1개 | P1-04 |
| LEAK-05 | P0 | parity | SPA 모달 계산기의 calcMonetize(쿠팡·아고다·calc 슬롯·알리)가 정적 /calc/* 페이지에는 없음 | P0-02 |
| LEAK-06 | P0 | global-ad | 영문/해외 방문자에게 .art-ad 치환 + CSS display:none → 애드센스 슬롯 이중 차단 | P0-03 |
| LEAK-07 | P0 | ad-slot | korea-grand-sale-2027 ko/en(23만 B 최대급) 광고 슬롯 0·article.js 0·제휴 0 | P0-04 |
| LEAK-08 | P1 | en-calc | 영문 계산기 40종 제휴 0 · 영문 가이드·기사로의 내부 링크 0 | P1-03 |
| LEAK-09 | P1 | funnel | esim-korea(ko·en) → /calc/esim-data 링크 0 (제휴 CTA 있는 유일 계산기) | P1-02 |
| LEAK-10 | P0 | invite | 초대 랜딩으로 가는 본문 링크 0 (계산기 26·영문 40·가이드 16·festival·recipe) — 푸터 /pickle 1개가 유일 | P0-05 |
| LEAK-11 | P1 | invite-code | 초대 코드 문자열 직접 노출 규칙 위반 2편(라이브 기사) | P1-08 |
| LEAK-12 | P1 | hub | /festival·/recipe 허브 광고 슬롯 0·계산기 연결 0 | P1-07 |
| LEAK-13 | P1 | affiliate | 영문 가이드 4종 제휴 0 — /en/incheon-airport-to-seoul Klook AREX 미연결 | P1-05 |
| LEAK-14 | P2 | affiliate | 영문 기사 7편 중 3편만 제휴 3개(Klook·Agoda·Travelpayouts), 4편 0 | P1-03 |
| LEAK-15 | P1 | hub | /calc 허브: 초대 랜딩·가이드 링크 0, 슬롯은 하단 1개 | P1-06 |

## 2. 우선순위 한눈에 보기

| # | ID | P | 상태 | 분류 | 항목 |
|---:|---|---|---|---|---|
| 1 | P0-01 | P0 | open | ad-slot / template-parity | 레거시 계산기 8종에 광고 슬롯·article.js·하단 '계산기 전체 보기/홈으로'(art-foot) 버튼·관련 글 블록이 없다 — AdSense 승인 후에도 광고 0이 되는 계산기 8/26 |
| 2 | P0-02 | P0 | open | result-cta / internal-link | 계산 결과 바로 아래 '다음 단계' CTA가 없다 — 결과 컨테이너에 링크가 있는 계산기는 26종 중 1종(esim-data)뿐 |
| 3 | P0-03 | P0 | decision | ad-slot / global-visitor | [결정 필요] 영문(en) 고RPM 페이지는 해외 방문자에게 애드센스 슬롯이 이중 차단된다 — .art-ad 치환 + CSS display:none |
| 4 | P0-04 | P0 | open | ad-slot / mega-page | /korea-grand-sale-2027 · /en/korea-grand-sale-2027 — 사이트 최대급 페이지(237,048·235,344 B)에 광고 슬롯 0·article.js 없음·제휴 링크 0 |
| 5 | P0-05 | P0 | open | invite-landing / internal-link | 초대장 랜딩(FCN9·WNF8·FZTW)으로 가는 본문 유입 링크가 계산기·가이드·영문 페이지에 0 — 본문 밖 전역 링크(푸터 /pickle 1·드로어 초대 2)뿐 |
| 6 | P1-01 | P1 | open | internal-link / related-articles | '함께 보면 좋은 글'이 없는 계산기 14종 — 주제가 맞는 라이브 글로 연결 |
| 7 | P1-02 | P1 | open | internal-link / funnel | eSIM 가이드(ko·en)에서 eSIM 데이터 계산기(/calc/esim-data)로 가는 링크가 0 — 결과 안에 Airalo 제휴 CTA가 있는 유일한 계산기인데 유입 경로가 없다 |
| 8 | P1-03 | P1 | open | internal-link / en-calc | 영문 계산기 40종 내부 링크가 '관련 계산기 3 + /en/ + /calc?lang=en'뿐 — 영문 가이드·영문 기사로의 연결 0, 토픽 일치 영문 아티클 3편과 상호 링크 없음 |
| 9 | P1-04 | P1 | open | ad-slot / calculator | config.slots.calculator 는 존재하지만 SPA 모달에서만 사용 — 정적 계산기 페이지에는 결과 영역 광고 슬롯이 0(단일 article 슬롯은 본문 최하단) |
| 10 | P1-05 | P1 | open | affiliate-cta / en-guides | 영문 가이드 4종 제휴 CTA 0 — /en/incheon-airport-to-seoul 은 Klook AREX 제휴 미연결(같은 주제 /en/korea-transport 에만 3링크) |
| 11 | P1-06 | P1 | open | hub / internal-link | /calc 허브: 계산기 카드 26+40 이후에 초대 랜딩·가이드·제휴 CTA 0 — 광고 슬롯은 하단 1개뿐 |
| 12 | P1-07 | P1 | open | hub / ad-slot | /festival(19편)·/recipe(16편) 허브 — 광고 슬롯 0·계산기 연결 0·모네타이징 블록 0 |
| 13 | P1-08 | P1 | open | invite-code / compliance | 초대 코드 문자열 직접 노출 규칙 위반 2편(라이브) — 제목·요약·본문에 코드가 그대로 보인다 |
| 14 | P2-01 | P2 | info | new-year-guides / staged | 2027 새해 핵심 생활 가이드 3편(스테이징 데이터만 존재, 라이브 404) — 발행 후 양방향 링크·계산기 착지 점검 |
| 15 | P2-02 | P2 | info | hub / SPA | SPA 허브(/original·/gov·/deals·/ranking·홈)는 기사형 광고 슬롯이 없다 — feed/modal 슬롯(app.js)만 존재, 허브 FAQ 스펙과 함께 per-route SSR 필요 |
| 16 | P2-03 | P2 | info | ad-slot / info | /en/ 홈·/en/korean-name-generator·초대 랜딩·/muse 등: 광고 슬롯 0 (랜딩·도구 페이지는 광고 없음 유지 권장) |
| 17 | P2-04 | P2 | info | affiliate / dependency | korea-travel-insurance(ko·en)는 제휴 링크 0(의도된 상태) — SafetyWing·EKTA 등 제휴 승인 전까지 유지, 승인 시 교체 지점만 정리 |
| 18 | P2-05 | P2 | info | affiliate / pass | /calc/living-cost·/th/calc/living-cost 광고·제휴 상태 점검 PASS — 제휴 링크 고지 앞 배치·rel=sponsored 확인(변경 없음) |
| 19 | P2-06 | P2 | open | engagement / retention | 정적 계산기 페이지에는 '결과 복사·공유·저장해 비교' 도구가 없다 — SPA 모달에는 있는데 정적 페이지만 빠짐 |
| 20 | P2-07 | P2 | info | comparison-table | 계산 결과 비교표 — 표준 계산기 15종 결과 안에는 <table> 1~2개(비교표), 남은 계산기(레거시 8·mp계산기 2 등)는 결과 비교표 없음 |

## 3. 항목 상세 (복붙 스펙)

### P0-01 · 레거시 계산기 8종에 광고 슬롯·article.js·하단 '계산기 전체 보기/홈으로'(art-foot) 버튼·관련 글 블록이 없다 — AdSense 승인 후에도 광고 0이 되는 계산기 8/26 (P0 · open)

- **분류**: ad-slot / template-parity
- **대상**: `/calc/rent-conversion`, `/calc/gift-tax`, `/calc/medical-bill`, `/calc/electricity`, `/calc/annual-leave`, `/calc/housing-score`, `/calc/customs-duty`, `/calc/dday`
- **영향 파일**: 레거시 계산기 페이지 템플릿 8종(정적 HTML 생성기) / 각 페이지 <head> 인라인 스타일 / 각 페이지 </body> 앞 스크립트
- **실측 증거**: `{"pages": 8, "articleAdSlot": 0, "articleJs": 0, "artFoot": 0, "calcSeoSec": 0, "relatedArticles": 0, "hubBanner": 8, "fallbackRelatedCalcChips": 3, "compare": "표준 템플릿 15종: articleAdSlot 1 · article.js 1 · art-foot 2 · 관련 글 1~4개", "relativeFiles": ["assets/js/article.js", "assets/js/config.js", "assets/js/calculators.js"], "bottomNav": 8, "bottomNavNote": "레거시 8종에도 bottom-nav art-bottom-nav(5탭)는 존재. 없는 것은 art-foot(계산기 전체 보기/홈으로 버튼)."}`

**진단**

계산기 26종 중 8종(31%)이 옛 템플릿(inline <script id="calc-engine">)이다. 라이브 실측: id="articleAdSlot" 0회, /assets/js/article.js 미로드, art-foot 0회(레거시 8종에도 하단 5탭 bottom-nav는 있다 — 없는 것은 계산기 전체 보기·홈으로 버튼이 있는 art-foot 블록이다), calc-seo-sec 0회, app.css·money.css 미로드. 페이지 끝은 .disclaimer 뒤 <div class="hub-banner" data-dpick-banner="bottom">(놀이터 배너)로 끝난다. 표준 템플릿 15종은 모두 id="articleAdSlot" 1 + article.js 로드 상태다. 즉 config.adsense.slots.article 을 채워 승인 후 광고를 켜도 이 8종에는 광고 요소 자체가 없고, '함께 보면 좋은 글' 링크도 없다. 대상에 전월세 전환율·증여세·병원비·전기요금 같은 고의도 계산기가 포함된다.

**before (라이브 현재)**

1. 레거시 계산기 페이지 끝(예: /calc/rent-conversion, data-game 값만 페이지별로 다름)

```html
    </div>
    <div class="hub-banner" data-dpick-banner="bottom" data-game="calc-rent-conversion" style="margin:22px auto 2px"></div>
  </div>
</main>
```

**after (적용안 — 복붙)**

1. ① <head> 끝(</head> 앞)에 1회 추가 — app.css가 없는 레거시 페이지용 최소 광고 CSS

```html
<!-- ▼ 각 레거시 페이지 <head> 끝(</head> 앞)에 1회 추가 -->
<style id="dp-adslot-css">
.ad-slot{display:none}
body.ads-active .ad-slot{display:block}
.ad-slot ins{display:block;width:100%}
.ad-slot .ad-label{display:block;font-size:11px;letter-spacing:.04em;color:#8b93a1;margin:0 0 4px}
</style>
```

2. ② 페이지 끝: disclaimer 뒤, hub-banner 앞에 '함께 보면 좋은 글' + 광고 슬롯 삽입. 아래 '다음 단계' 블록은 P0-02의 CALC_NEXT와 같은 링크 집합(링크·라벨 8/8 동일, 순서는 7/8종에서 NEXT와 다름 — gift-tax만 동일 순서, R-22)

```html
    </div>

    <section class="sec calc-next" aria-label="함께 보면 좋은 글">
      <h2>함께 보면 좋은 글</h2>
      <div class="chips">
        <a class="chip" href="/calc/living-cost">한 달 생활비 계산기</a>
        <a class="chip" href="/articles/dpick-jan2027-10-moving-checklist-2027">2027년 1월 이사 체크리스트</a>
        <a class="chip" href="/calc/loan">대출 월 상환액 계산기</a>
      </div>
    </section>

        <div class="deal-modal-ad art-ad">
          <div class="ad-slot art-adslot" id="articleAdSlot" data-ad-slot="article" data-ad-client="ca-pub-5722243248301893"><span class="ad-label">Sponsored</span></div>
        </div>

    <div class="hub-banner" data-dpick-banner="bottom" data-game="calc-rent-conversion" style="margin:22px auto 2px"></div>
  </div>
</main>
```

3. ③ </body> 앞에 추가 — config.adsense.slots.article 이 채워진 승인 후에만 ins를 렌더(승인 전 빈 박스 0). config.js가 defer라 파싱 중 실행하면 window.DPICK_CONFIG가 없으므로 DOMContentLoaded 이후에 실행한다

```html
<script>
/* 2027-01-01 (v1.1.0): 레거시 템플릿용 articleAdSlot 렌더 (config.adsense.slots.article 이 채워진 승인 후에만 표시)
   - 이 페이지들의 config.js 는 defer 로 로드된다 → 파싱 중 실행하면 window.DPICK_CONFIG 가 아직 없다.
   - 반드시 DOMContentLoaded 이후(defer 스크립트 실행 후)에 실행한다. */
(function(){
  function init(){
    var c=(window.DPICK_CONFIG||{}).adsense||{};
    var s=c.slots&&c.slots.article;
    if(!c.enabled||!s)return;
    var b=document.getElementById('articleAdSlot');
    if(!b)return;
    document.body.classList.add('ads-active');
    if(b.querySelector('ins.adsbygoogle'))return;
    var i=document.createElement('ins');
    i.className='adsbygoogle';i.style.display='block';
    i.setAttribute('data-ad-client',c.clientId);
    i.setAttribute('data-ad-slot',s);
    i.setAttribute('data-ad-format','auto');
    i.setAttribute('data-full-width-responsive','true');
    b.appendChild(i);
    try{(window.adsbygoogle=window.adsbygoogle||[]).push({});}catch(e){}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);
  else init();
})();
</script>
```

4. ④ 페이지별 '함께 보면 좋은 글' 링크(8종 전부) — 기존 .sec/.chips/.chip 클래스 재사용, 새 CSS 불필요. /calc/rent-conversion·/calc/dday 2종은 아래 ⑤ 초대 카드+고지도 함께 넣는다(초대 7/7 배달) — 링크 집합·라벨은 P0-02 NEXT와 8/8 동일하고 순서만 7/8종에서 다르다(기능 영향 없음, R-22)

```json
{
 "/calc/rent-conversion": [
  {
   "href": "/calc/living-cost",
   "label": "한 달 생활비 계산기"
  },
  {
   "href": "/articles/dpick-jan2027-10-moving-checklist-2027",
   "label": "2027년 1월 이사 체크리스트"
  },
  {
   "href": "/calc/loan",
   "label": "대출 월 상환액 계산기"
  }
 ],
 "/calc/gift-tax": [
  {
   "href": "/calc/acqtax",
   "label": "주택 취득세 계산기"
  },
  {
   "href": "/calc/housing-score",
   "label": "주택청약 가점 계산기"
  },
  {
   "href": "/calc/cartax",
   "label": "자동차세 연납 계산기"
  }
 ],
 "/calc/medical-bill": [
  {
   "href": "/calc/year-end-refund",
   "label": "연말정산 환급액 계산기"
  },
  {
   "href": "/articles/dpick-mag-20261224-1000-2027-hospital-bill-changes",
   "label": "2027 병원비 달라지는 점"
  },
  {
   "href": "/calc/parental-leave",
   "label": "육아휴직 급여 계산기"
  }
 ],
 "/calc/electricity": [
  {
   "href": "/articles/dpick-original-20261227-winter-electricity-bill-calculator",
   "label": "겨울 전기요금 고지서 읽는 법"
  },
  {
   "href": "/calc/living-cost",
   "label": "한 달 생활비 계산기"
  },
  {
   "href": "/calc/cartax",
   "label": "자동차세 연납 계산기"
  }
 ],
 "/calc/annual-leave": [
  {
   "href": "/articles/dpick-original-20261227-2027-holidays-annual-leave",
   "label": "2027 공휴일·연차 달력"
  },
  {
   "href": "/calc/minwage",
   "label": "최저시급·주휴수당 계산기"
  },
  {
   "href": "/calc/severance",
   "label": "퇴직금 계산기"
  }
 ],
 "/calc/housing-score": [
  {
   "href": "/articles/dpick-batch-20261226-02-01-youth-savings-compare",
   "label": "청년주택드림청약통장 비교"
  },
  {
   "href": "/calc/acqtax",
   "label": "주택 취득세 계산기"
  },
  {
   "href": "/calc/loan",
   "label": "대출 월 상환액 계산기"
  }
 ],
 "/calc/customs-duty": [
  {
   "href": "/articles/dpick-mag-20270122-1300-customs-ecommerce-clearance-2027-one-time-code",
   "label": "2027 해외직구 통관 변경"
  },
  {
   "href": "/calc/unit-price",
   "label": "단위가격·묶음할인 계산기"
  },
  {
   "href": "/calc/esim-data",
   "label": "여행 eSIM 데이터 추천기"
  }
 ],
 "/calc/dday": [
  {
   "href": "/articles/dpick-original-20261227-2027-holidays-annual-leave",
   "label": "2027 공휴일·연차 달력"
  },
  {
   "href": "/calc/annual-leave",
   "label": "연차수당 계산기"
  },
  {
   "href": "/calc/parental-leave",
   "label": "육아휴직 급여 계산기"
  }
 ]
}
```

5. ⑤ /calc/rent-conversion · /calc/dday 2종만: '함께 보면 좋은 글' 섹션 뒤·hub-banner 앞에 초대 카드+고지 삽입 — calc-next.js를 붙이지 않는 레거시라 정적 블록으로 배달(P0-02 invite 블록과 같은 문구·순서, 링크는 경로만)

```html
    <!-- ▼ /calc/rent-conversion · /calc/dday 에만: '함께 보면 좋은 글' 섹션 뒤, hub-banner 앞에 삽입 -->
    <p class="calc-next-disc" style="margin:14px 0 6px;font-size:13px;line-height:1.55;color:inherit"><span style="display:inline-block;margin-right:6px;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;line-height:1.6;background:#eef2ff;color:#3730a3">제휴 링크</span>링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다.</p>
    <div class="chips"><a class="chip" href="/pickle/fcn9p2ht3qdn">피클 초대 카드 보기</a></div>
```

- **적용**: 8개 레거시 계산기 템플릿 생성기에 ①~⑤를 반영해 재빌드. 페이지별 data-game 값(calc-rent-conversion … calc-dday)과 ④의 링크 표만 치환한다. ⑤ 초대 카드+대가성 고지는 /calc/rent-conversion·/calc/dday 2종에만 넣는다(calc-next.js를 붙이지 않는 레거시라 정적 블록으로 배달 — P0-02 calc-next.js의 invite 블록과 같은 문구·순서, 초대 7/7). ③ 렌더 스크립트는 이 페이지들의 config.js가 defer라 파싱 중 실행하면 window.DPICK_CONFIG가 없으므로 반드시 DOMContentLoaded 이후에 실행한다. article.js는 이 8종에 추가하지 않는다(article.js는 app.css의 .ali-block 등 스타일과 전역 동작을 전제하므로 인라인 CSS·스크립트가 부작용이 적다).
- **검증**: `for c in rent-conversion gift-tax medical-bill electricity annual-leave housing-score customs-duty dday; do curl -s https://dpick.net/calc/$c | grep -c 'id="articleAdSlot"'; done  # 8/8 각 1` / `curl -s https://dpick.net/calc/rent-conversion | grep -c 'dp-adslot-css'  # 1` / `curl -s https://dpick.net/calc/rent-conversion | grep -c '함께 보면 좋은 글'  # >=1` / `for c in rent-conversion dday; do curl -s https://dpick.net/calc/$c | grep -c '/pickle/fcn9p2ht3qdn'; done  # 각 1 (⑤ 초대 카드)` / `for c in rent-conversion dday; do curl -s https://dpick.net/calc/$c | grep -c 'calc-next-disc'; done  # 각 1 (⑤ 고지 문단)` / `# 승인 시뮬레이션(브라우저 콘솔·10페이지 공통): DPICK_CONFIG.adsense.slots.article 에 값을 채워 새로고침 → 이 8종 각각` / `#   document.querySelectorAll('#articleAdSlot ins.adsbygoogle').length === 1 && document.body.classList.contains('ads-active')  (DOMContentLoaded 이후 렌더 확인)`
- **수용 기준**: 8/8 페이지 200 · articleAdSlot 1 · 광고 CSS 1 · 함께 보면 좋은 글 1 · hub-banner 유지 · 승인 시뮬레이션(slots.article 값 주입)에서 8/8 ins.adsbygoogle 1 · 초대 카드 rent-conversion·dday 각 1(고지 문단이 링크 앞) · 모바일 360px에서 레이아웃 깨짐 0(스크린샷 확인). 링크 집합·라벨은 P0-02 NEXT와 동일(세 링크의 순서는 페이지별로 다를 수 있음).
- **정책 체크**: 광고 박스에 'Sponsored' 라벨 유지 · 광고 클릭을 유도하는 문구 없음 · '최저…' 가격 최상급 표현 0 · 초대(제휴) 링크는 경로만 사용 · '제휴 링크' 배지+고지 문장이 링크 앞(rent-conversion·dday)
- **연관 항목**: P1-01, P1-04

---

### P0-02 · 계산 결과 바로 아래 '다음 단계' CTA가 없다 — 결과 컨테이너에 링크가 있는 계산기는 26종 중 1종(esim-data)뿐 (P0 · open)

- **분류**: result-cta / internal-link
- **대상**: `/calc/salary`, `/calc/minwage`, `/calc/unemployment`, `/calc/severance`, `/calc/rent-conversion`, `/calc/card`, `/calc/year-end-refund`, `/calc/unit-price`
- **영향 파일**: assets/js/calc-next.js (신규) / assets/css/app.css (선택: .calc-next 2줄) / 계산기 페이지 26종 공통 템플릿(<script defer>)
- **실측 증거**: `{"resultLinksAnyCalc": {"esim-data": 3, "others": 0}, "browserCheck": {"url": "/calc/salary", "resultId": "sl-result", "resultLinks": 0, "calcMonetize": 0}, "spaModalHasCalcMonetize": true, "sampleRelated": {"salary": [["/calc/minwage", "최저시급·주휴수당 계산기"], ["/calc/card", "연말정산 카드 공제 계산기"], ["/calc/year-end-refund", "연말정산 환급액 계산기"]]}, "scriptPages": 17, "calcNextRenderPages": 16, "calcNextNotRendered": ["esim-data"]}`

**진단**

계산 결과는 calculators.js가 #<접두>-result(예: #sl-result)에 innerHTML로 렌더한다. 브라우저 렌더 DOM 실측: /calc/salary 결과 컨테이너 #sl-result 안 <a> 0개(resultLinks=0). calculators.js 전체에서 결과 렌더에 들어간 앵커는 esim-data 1종의 3개(Airalo 제휴 + /esim-korea + /korea-transport)뿐이다. 결과를 본 직후 이동할 내부 링크가 없고, '관련 계산기 3개·함께 보면 좋은 글'은 FAQ·참고 자료 아래 페이지 최하단에만 있어 스크롤을 지나야 보인다. SPA 모달(홈 위젯)에는 #calcMonetize(쿠팡 배너·아고다 CTA·calc 슬롯·알리)가 결과 아래에 있지만 정적 /calc/* 페이지에는 그 블록이 없다(LEAK-05).

**before (라이브 현재)**

1. 표준 계산기 페이지 템플릿의 결과 컬럼 구조 (/calc/salary 실측)

```html
            <div class="calc-result-col">
              <div class="calc-result-tools"><span class="calc-result-tools-label"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>계산 결과</span></div>
              <div id="sl-result"><!-- calculators.js가 innerHTML로 결과 렌더 --></div>
            </div>
```

**after (적용안 — 복붙)**

1. ① 신규 파일 /assets/js/calc-next.js — URL의 /calc/{id}로 계산기 판별, 결과 컬럼(.calc-result-col) 끝 / #unit-price-calc·#year-end-refund 뒤에 삽입. 기존 calc-seo-sec·calc-seo-chips·calc-seo-chip 클래스 재사용(새 스타일 불필요, 아이콘 #i-compass·#i-arrow-right·#i-sparkles는 계산기 페이지 스프라이트에 존재 확인). 대가성 고지 문단은 인라인 스타일(13px·본문 색·'제휴 링크' 배지, '디픽넷(링크 주인)' 명시). 초대 배달은 표준 5종(레거시 2종은 P0-01 ⑤)

```js
/* ==========================================================================
   /assets/js/calc-next.js — 계산 결과 바로 아래 '다음 단계' CTA (2027-01-01)
   - 정적 계산기 페이지(/calc/*)에서만 동작. 인라인 링크만 넣는다(광고 아님·광고 클릭 유도 문구 없음).
   - 초대 링크는 경로만 사용한다(코드 문자열을 본문에 표시하지 않음) + 고지 문장을 링크 앞에 둔다.
   - 스타일은 기존 calc-seo-sec / calc-seo-chips / calc-seo-chip 클래스를 재사용하고, 대가성 고지 문단은 페이지 CSS와 무관하게 보이도록
     인라인 스타일(13px·본문 색·'제휴 링크' 배지)을 쓴다.
   - 초대 카드 7종 중 이 스크립트가 배달하는 것은 표준 템플릿 5종(salary·minwage·unemployment·severance·year-end-refund).
     레거시 2종(rent-conversion·dday)은 이 스크립트를 로드하지 않으므로 P0-01 ④⑤ 정적 블록이 같은 문구로 배달한다.
   ========================================================================== */
(function () {
  "use strict";
  var DISC = '<span style="display:inline-block;margin-right:6px;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;line-height:1.6;background:#eef2ff;color:#3730a3">제휴 링크</span>링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다.';
  var INVITE = "/pickle/fcn9p2ht3qdn";
  var NEXT = {
    "salary": {
      "invite": true,
      "links": [
        [
          "/calc/year-end-refund",
          "연말정산 환급액 계산기"
        ],
        [
          "/calc/card",
          "연말정산 카드 공제 계산기"
        ],
        [
          "/articles/dpick-original-20261220-year-end-checklist",
          "연말~새해 절약 체크리스트"
        ]
      ]
    },
    "minwage": {
      "invite": true,
      "links": [
        [
          "/calc/salary",
          "연봉 실수령액 계산기"
        ],
        [
          "/calc/severance",
          "퇴직금 계산기"
        ],
        [
          "/articles/dpick-mag-20261225-0700-2027-minimum-wage-10700",
          "2027 최저임금 10,700원 정리"
        ]
      ]
    },
    "unemployment": {
      "invite": true,
      "links": [
        [
          "/calc/severance",
          "퇴직금 계산기"
        ],
        [
          "/calc/annual-leave",
          "연차수당 계산기"
        ],
        [
          "/articles/dpick-jan2027-15-unemployment-benefit-2027-rates",
          "2027 실업급여 하한·상한"
        ]
      ]
    },
    "severance": {
      "invite": true,
      "links": [
        [
          "/calc/unemployment",
          "실업급여 모의계산기"
        ],
        [
          "/calc/annual-leave",
          "연차수당 계산기"
        ],
        [
          "/articles/dpick-finance-tips-20261220-04-severance-irp",
          "퇴직금 IRP 절세법"
        ]
      ]
    },
    "rent-conversion": {
      "invite": true,
      "links": [
        [
          "/calc/living-cost",
          "한 달 생활비 계산기"
        ],
        [
          "/calc/loan",
          "대출 월 상환액 계산기"
        ],
        [
          "/articles/dpick-jan2027-10-moving-checklist-2027",
          "2027년 1월 이사 체크리스트"
        ]
      ]
    },
    "year-end-refund": {
      "invite": true,
      "links": [
        [
          "/calc/card",
          "연말정산 카드 공제 계산기"
        ],
        [
          "/calc/pension-credit",
          "연금저축·IRP 세액공제 계산기"
        ],
        [
          "/articles/dpick-jan2027-01-yearend-simplified-0115",
          "연말정산 간소화 1월 15일 개통"
        ]
      ]
    },
    "dday": {
      "invite": true,
      "links": [
        [
          "/calc/annual-leave",
          "연차수당 계산기"
        ],
        [
          "/calc/parental-leave",
          "육아휴직 급여 계산기"
        ],
        [
          "/articles/dpick-original-20261227-2027-holidays-annual-leave",
          "2027 공휴일·연차 달력"
        ]
      ]
    },
    "annual-leave": {
      "invite": false,
      "links": [
        [
          "/calc/minwage",
          "최저시급·주휴수당 계산기"
        ],
        [
          "/calc/severance",
          "퇴직금 계산기"
        ],
        [
          "/articles/dpick-original-20261227-2027-holidays-annual-leave",
          "2027 공휴일·연차 달력"
        ]
      ]
    },
    "electricity": {
      "invite": false,
      "links": [
        [
          "/calc/living-cost",
          "한 달 생활비 계산기"
        ],
        [
          "/calc/cartax",
          "자동차세 연납 계산기"
        ],
        [
          "/articles/dpick-original-20261227-winter-electricity-bill-calculator",
          "겨울 전기요금 고지서 읽는 법"
        ]
      ]
    },
    "gift-tax": {
      "invite": false,
      "links": [
        [
          "/calc/acqtax",
          "주택 취득세 계산기"
        ],
        [
          "/calc/housing-score",
          "주택청약 가점 계산기"
        ],
        [
          "/calc/cartax",
          "자동차세 연납 계산기"
        ]
      ]
    },
    "medical-bill": {
      "invite": false,
      "links": [
        [
          "/calc/year-end-refund",
          "연말정산 환급액 계산기"
        ],
        [
          "/calc/parental-leave",
          "육아휴직 급여 계산기"
        ],
        [
          "/articles/dpick-mag-20261224-1000-2027-hospital-bill-changes",
          "2027 병원비 달라지는 점"
        ]
      ]
    },
    "acqtax": {
      "invite": false,
      "links": [
        [
          "/calc/gift-tax",
          "증여세 계산기"
        ],
        [
          "/calc/housing-score",
          "주택청약 가점 계산기"
        ],
        [
          "/articles/dpick-finance-tips-20261220-05-acqtax-first-home-newlywed",
          "생애최초·신혼부부 취득세 감면"
        ]
      ]
    },
    "housing-score": {
      "invite": false,
      "links": [
        [
          "/calc/acqtax",
          "주택 취득세 계산기"
        ],
        [
          "/calc/loan",
          "대출 월 상환액 계산기"
        ],
        [
          "/articles/dpick-batch-20261226-02-01-youth-savings-compare",
          "청년주택드림청약통장 비교"
        ]
      ]
    },
    "customs-duty": {
      "invite": false,
      "links": [
        [
          "/calc/unit-price",
          "단위가격·묶음할인 계산기"
        ],
        [
          "/calc/esim-data",
          "여행 eSIM 데이터 추천기"
        ],
        [
          "/articles/dpick-mag-20270122-1300-customs-ecommerce-clearance-2027-one-time-code",
          "2027 해외직구 통관 변경"
        ]
      ]
    },
    "unit-price": {
      "invite": false,
      "links": [
        [
          "/calc/living-cost",
          "한 달 생활비 계산기"
        ],
        [
          "/calc/customs-duty",
          "해외직구 관부가세 계산기"
        ],
        [
          "/articles/dpick-jan2027-14-january-seasonal-produce-prices",
          "1월 제철 과일·채소 시세"
        ]
      ]
    },
    "averaging": {
      "invite": false,
      "links": [
        [
          "/calc/compound",
          "월배당·복리 시뮬레이터"
        ],
        [
          "/calc/isa",
          "ISA 절세 비교 계산기"
        ],
        [
          "/articles/dpick-original-20261225-parking-cma-isa-2027",
          "파킹통장·CMA·ISA 비교"
        ]
      ]
    },
    "compound": {
      "invite": false,
      "links": [
        [
          "/calc/deposit",
          "예·적금 이자 계산기"
        ],
        [
          "/calc/isa",
          "ISA 절세 비교 계산기"
        ],
        [
          "/articles/dpick-original-20261225-parking-cma-isa-2027",
          "파킹통장·CMA·ISA 비교"
        ]
      ]
    },
    "deposit": {
      "invite": false,
      "links": [
        [
          "/calc/compound",
          "월배당·복리 시뮬레이터"
        ],
        [
          "/calc/isa",
          "ISA 절세 비교 계산기"
        ],
        [
          "/articles/dpick-original-20261225-parking-cma-isa-2027",
          "파킹통장·CMA·ISA 비교"
        ]
      ]
    },
    "isa": {
      "invite": false,
      "links": [
        [
          "/calc/pension-credit",
          "연금저축·IRP 세액공제 계산기"
        ],
        [
          "/calc/deposit",
          "예·적금 이자 계산기"
        ],
        [
          "/articles/dpick-original-20261229-productive-finance-isa-2027",
          "생산적금융 ISA 2027"
        ]
      ]
    },
    "pension-credit": {
      "invite": false,
      "links": [
        [
          "/calc/year-end-refund",
          "연말정산 환급액 계산기"
        ],
        [
          "/calc/isa",
          "ISA 절세 비교 계산기"
        ],
        [
          "/articles/dpick-original-20261229-productive-finance-isa-2027",
          "생산적금융 ISA 2027"
        ]
      ]
    },
    "card": {
      "invite": false,
      "links": [
        [
          "/calc/year-end-refund",
          "연말정산 환급액 계산기"
        ],
        [
          "/calc/salary",
          "연봉 실수령액 계산기"
        ],
        [
          "/articles/dpick-original-20261220-year-end-checklist",
          "연말~새해 절약 체크리스트"
        ]
      ]
    },
    "cartax": {
      "invite": false,
      "links": [
        [
          "/calc/electricity",
          "전기요금 누진제 계산기"
        ],
        [
          "/calc/deposit",
          "예·적금 이자 계산기"
        ],
        [
          "/articles/dpick-original-20261223-lunch-tip",
          "2027 자동차세 연납 절약"
        ]
      ]
    },
    "parental-leave": {
      "invite": false,
      "links": [
        [
          "/calc/dday",
          "D-day·기념일 계산기"
        ],
        [
          "/calc/medical-bill",
          "병원비·실손보험 계산기"
        ],
        [
          "/articles/dpick-finance-tips-20261220-01-yearend-card-rent-medical",
          "연말정산 의료비·월세 공제"
        ]
      ]
    },
    "loan": {
      "invite": false,
      "links": [
        [
          "/calc/rent-conversion",
          "전월세 전환율 계산기"
        ],
        [
          "/calc/acqtax",
          "주택 취득세 계산기"
        ],
        [
          "/articles/dpick-original-20261221-lunch-tip",
          "새해 대출 이자 줄이는 5가지"
        ]
      ]
    }
  };

  function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
  function chip(href,label){return '<a class="calc-seo-chip" href="'+esc(href)+'"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>'+esc(label)+'</a>';}

  function html(id){
    var d = NEXT[id]; if(!d) return "";
    var chips = d.links.map(function(l){return chip(l[0], l[1]);}).join("");
    var inv = d.invite ? ('<p class="calc-next-disc" style="margin:10px 0 6px;font-size:13px;line-height:1.55;color:inherit">'+DISC+'</p><div class="calc-seo-chips"><a class="calc-seo-chip" href="'+INVITE+'"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>피클 초대 카드 보기</a></div>') : "";
    return '<section class="calc-seo-sec calc-next" id="calcNext" aria-label="다음 단계">' +
      '<h2><svg aria-hidden="true"><use href="#i-compass"/></svg>이 결과, 다음에 확인할 것</h2>' +
      '<div class="calc-seo-chips">'+chips+'</div>'+ inv + '</section>';
  }

  function mount(){
    if(document.getElementById("calcNext")) return;
    var m = (location.pathname||"").match(/^\/calc\/([a-z0-9-]+)\/?$/);
    if(!m) return;
    var id = m[1];
    var box = html(id); if(!box) return;
    var col = document.querySelector(".calc-result-col");
    if(col){ col.insertAdjacentHTML("beforeend", box); return; }
    var mp = document.getElementById("unit-price-calc") || document.getElementById("year-end-refund");
    if(mp && mp.parentNode){ mp.insertAdjacentHTML("afterend", box); return; }
  }
  if(document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
})();
```

2. ② 생성되는 블록 예시(/calc/salary — invite:true 계산기)

```html
<section class="calc-seo-sec calc-next" id="calcNext" aria-label="다음 단계">
  <h2><svg aria-hidden="true"><use href="#i-compass"/></svg>이 결과, 다음에 확인할 것</h2>
  <div class="calc-seo-chips">
    <a class="calc-seo-chip" href="/calc/year-end-refund"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>연말정산 환급액 계산기</a>
    <a class="calc-seo-chip" href="/calc/card"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>연말정산 카드 공제 계산기</a>
    <a class="calc-seo-chip" href="/articles/dpick-original-20261220-year-end-checklist"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>연말~새해 절약 체크리스트</a>
  </div>
  <p class="calc-next-disc" style="margin:10px 0 6px;font-size:13px;line-height:1.55;color:inherit"><span style="display:inline-block;margin-right:6px;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;line-height:1.6;background:#eef2ff;color:#3730a3">제휴 링크</span>링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다.</p>
  <div class="calc-seo-chips"><a class="calc-seo-chip" href="/pickle/fcn9p2ht3qdn"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>피클 초대 카드 보기</a></div>
</section>
```

3. ③ 공통 템플릿에 <script defer> 1줄 추가 (표준 15종 + mp계산기 2종 = 17페이지. 이 중 #calcNext 블록이 실제로 렌더되는 것은 16페이지 — esim-data는 CALC_NEXT 미등재라 스크립트는 붙어도 블록이 생성되지 않는다. living-cost 제외. 레거시 8종은 P0-01의 정적 블록으로 처리)

```html
<script defer src="/assets/js/calc-next.js?v=20270101a"></script>
```

4. ④ (선택) app.css 끝에 3줄 — 고지 문단은 인라인 스타일만으로도 표시된다

```css
.calc-next{margin-top:16px}
.calc-next .calc-next-disc{margin:10px 0 6px;font-size:13px;line-height:1.55}
.calc-next .calc-seo-chips{margin-top:0}
```

- **적용**: ① 파일 추가 → ②(생성 예시 확인) → ③ 템플릿 <script defer>(config.js·article.js 뒤, calculators.js 앞뒤 무관) → 재빌드. CALC_NEXT 매핑 24종은 부록 A와 같고, esim-data는 결과 안에 이미 제휴 CTA+가이드 2링크가 있어 제외한다. invite:true 7종 중 표준 템플릿 5종(salary·minwage·unemployment·severance·year-end-refund)에만 초대 카드 링크와 고지 문장을 붙인다. 레거시 2종(rent-conversion·dday)은 이 스크립트를 로드하지 않으므로 P0-01 ④⑤의 정적 블록이 같은 문구·순서로 배달한다(초대 7/7). 대가성 고지 문단은 '제휴 링크' 배지 + 13px 본문 색 + '디픽넷(링크 주인)' 명시 문구를 쓴다. 링크는 모두 라이브 200 확인(2027-01-01 05:15 KST, 교체 링크는 v1.1.0에서 재확인). 스크립트는 17페이지(표준 15+mp 2)에 붙지만 esim-data는 CALC_NEXT에 없어 블록이 생성되지 않으므로 실제 렌더는 16페이지다(R-20).
- **검증**: `curl -s https://dpick.net/calc/salary | grep -c 'calc-next.js'  # 1` / `curl -sI https://dpick.net/assets/js/calc-next.js?v=20270101a | head -1  # 200` / `# 브라우저에서 /calc/salary 열고: document.querySelectorAll('#calcNext a').length  # 4 (링크3+초대1)` / `# /calc/salary 결과 직후 블록 노출·모바일 1열 확인` / `for c in rent-conversion dday; do curl -s https://dpick.net/calc/$c | grep -c '/pickle/fcn9p2ht3qdn'; done  # 각 1 (P0-01 ⑤ 정적 블록)`
- **수용 기준**: 스크립트 17페이지(표준 15+mp 2) 중 16페이지(표준 14 + mp 2, esim-data 제외)에서 #calcNext 1회 렌더, 결과 컨테이너 바로 아래 위치, 링크 200, 초대 카드 7종(표준 5종 #calcNext + 레거시 2종 P0-01 ⑤)에 랜딩 링크 1개씩, 고지 배지·문장이 링크 앞에 존재, 콘솔 오류 0.
- **정책 체크**: 광고 아님(내부 링크 블록) · 광고 클릭 유도 문구 0 · 초대 링크는 경로(/pickle/fcn9p2ht3qdn)만 사용 — 코드 문자열 본문 표시 0 · 대가성 고지: '제휴 링크' 배지 + 13px 본문 색 문단 + '디픽넷(링크 주인)' 명시, 링크 앞에 배치 · '최저…' 가격 최상급 표현 0
- **연관 항목**: P0-05, P0-01, P1-04

---

### P0-03 · [결정 필요] 영문(en) 고RPM 페이지는 해외 방문자에게 애드센스 슬롯이 이중 차단된다 — .art-ad 치환 + CSS display:none (P0 · decision)

- **분류**: ad-slot / global-visitor
- **대상**: `/en/calc/roth-ira-vs-401k`, `/en/esim-korea`, `/en/korea-transport`, `/en/korea-travel-insurance`, `/en/start-korea`, `/en/incheon-airport-to-seoul`, `/en/korea-convenience-store-guide`, `/en/korea-shopping-tax-refund`
- **영향 파일**: assets/js/article.js (initGlobalAds) / assets/css/app.css (is-global-visitor 규칙) / assets/js/config.js (adsense.slots.article)
- **실측 증거**: `{"renderedCheck": {"url": "/en/calc/roth-ira-vs-401k", "bodyClass": "art-page-body calc-page-body is-global-visitor", "adSlots": 0, "artAd": 0, "aliBlocks": 1, "aliCards": 4}, "staticMarkup": {"enCalcWithAdSlot": 40, "enCalcWithAff": 0}, "note": "승인 전에는 slots 가 전부 빈 문자열이라 국내 방문자에게도 #articleAdSlot 박스는 dedupeAliArt가 제거(브라우저 실측 /calc/salary: artAdExists=false)."}`

**진단**

article.js의 initGlobalAds()는 artIsGlobal()(내부에서 window.dpickIsGlobal() 호출 · 해외 IP 또는 화면 언어≠ko)이면 body에 is-global-visitor를 붙이고 (a) '.cp-dyn-banner, .art-ad'의 innerHTML을 알리익스프레스 4카드 블록으로 덮어쓰고(→ #articleAdSlot 요소가 사라져 initAdSlot이 중단), (b) css의 'body.is-global-visitor .deal-modal-ad.art-ad{display:none!important}'가 박스를 숨긴다. /en/ 페이지는 data-lang=en이라 한국 IP에서도 항상 global이다. 브라우저 렌더 DOM 실측(/en/calc/roth-ira-vs-401k): body class 'art-page-body calc-page-body is-global-visitor', .ad-slot 0, .deal-modal-ad.art-ad 0, .ali-block 1(4카드, #aliArticlePicks). 결론: 지금 구조로는 AdSense 승인 후 slots.article을 채워도 영문 40계산기·영문 가이드 7종·영문 기사에 애드센스가 뜨지 않고 알리 카드만 뜬다(고RPM 영문 트래픽에서 애드센스 수익 0). 12-23 '해외 유입 알리 노출' 지시는 유지하면서 두 블록을 분리(애드센스 1 + 알리 1)할 수 있다.

**before (라이브 현재)**

1. assets/js/article.js — initGlobalAds() (라이브 v=20261230a193)

```js
    if (!artIsGlobal()) return;
    document.body.classList.add("is-global-visitor");
    // 2) 쿠팡 배너(.cp-dyn-banner) → 알리 4카드 그리드
    var slot = "article-" + articleId;
    var block = artAliBlockHtml(slot) || artAliBlockHtml("article-default");
    var banners = document.querySelectorAll(".cp-dyn-banner, .art-ad");
    Array.prototype.forEach.call(banners, function (b) {
      if (b.querySelector(".ali-block")) return;
      b.innerHTML = block;
      b.setAttribute("data-ali-slot", slot);
    });
```

2. assets/css/app.css — is-global-visitor / ads-active 규칙

```css
body.is-global-visitor .deal-modal-ad.art-ad { display: none !important; }
body.is-global-visitor .deal-rank-list > section.ali-block { display: none !important; }
body.ads-active:not(.is-global-visitor) .deal-modal-ad.art-ad { display: block !important; margin-top: 22px; }
body.ads-active:not(.is-global-visitor) .deal-modal-ad.art-ad .art-adslot { margin-top: 0; }
```

**after (적용안 — 복붙)**

1. article.js — 승인 후(.slots.article 설정 시)에는 .art-ad를 덮지 않고 쿠팡 배너만 알리로 교체

```js
    if (!artIsGlobal()) return;
    document.body.classList.add("is-global-visitor");
    // 2027-01-01: 애드센스 기사 슬롯이 설정된 승인 후에는 .art-ad(애드센스 박스)를 덮어쓰지 않고,
    //             쿠팡 배너(.cp-dyn-banner)만 알리 4카드로 바꾼다. 알리 블록은 아래 3)의 #aliArticlePicks 1곳에만 유지.
    var adsOn = !!(window.DPICK_CONFIG && window.DPICK_CONFIG.adsense && window.DPICK_CONFIG.adsense.enabled &&
      window.DPICK_CONFIG.adsense.slots && window.DPICK_CONFIG.adsense.slots.article);
    var slot = "article-" + articleId;
    var block = artAliBlockHtml(slot) || artAliBlockHtml("article-default");
    var banners = document.querySelectorAll(adsOn ? ".cp-dyn-banner" : ".cp-dyn-banner, .art-ad");
    Array.prototype.forEach.call(banners, function (b) {
      if (b.querySelector(".ali-block")) return;
      b.innerHTML = block;
      b.setAttribute("data-ali-slot", slot);
    });
```

2. app.css — 두 규칙 교체: ads-active 이면 global 에서도 .art-ad 와 앞 구분선(hr.deal-modal-divider)을 표시

```css
body.is-global-visitor:not(.ads-active) .deal-modal-ad.art-ad { display: none !important; }
body.is-global-visitor:not(.ads-active) hr.deal-modal-divider:has(+ .deal-modal-ad.art-ad) { display: none !important; }
body.is-global-visitor .deal-rank-list > section.ali-block { display: none !important; }
body.ads-active .deal-modal-ad.art-ad { display: block !important; margin-top: 22px; }
body.ads-active .deal-modal-ad.art-ad .art-adslot { margin-top: 0; }
```

- **적용**: 권장안(승인 후 적용): 위 두 패치로 영문/해외 방문자에게 애드센스 슬롯 1 + 알리 카드 1(#aliArticlePicks)을 함께 노출한다. CSS는 기존 두 규칙을 교체한다 — ① body.is-global-visitor .deal-modal-ad.art-ad → body.is-global-visitor:not(.ads-active) .deal-modal-ad.art-ad, ② body.is-global-visitor hr.deal-modal-divider:has(+ .deal-modal-ad.art-ad) → 같은 :not(.ads-active) 조건(구분선만 남아 숨는 코스메틱 문제 방지). 슬롯이 비어 있는 동안(승인 전)에는 adsOn=false이므로 현행 동작(알리 카드만) 그대로다. 반대안: 해외는 알리만 유지(현행) — 이 경우 영문 트래픽에서 애드센스 수익 0임을 감수. 결정권자 확인 후 적용.
- **검증**: `승인 후: 브라우저에서 https://dpick.net/en/calc/roth-ira-vs-401k 열고 document.body.className.includes('is-global-visitor') && document.querySelectorAll('.ad-slot ins.adsbygoogle').length === 1 && document.querySelectorAll('.ali-block').length === 1 && getComputedStyle(document.querySelector('hr.deal-modal-divider')).display !== 'none' 확인.` / `curl -s https://dpick.net/assets/css/app.css | grep -c 'body.ads-active .deal-modal-ad.art-ad'  # 1` / `curl -s https://dpick.net/assets/css/app.css | grep -c 'is-global-visitor:not(.ads-active) hr.deal-modal-divider'  # 1`
- **수용 기준**: 승인 후 영문 페이지에서 .art-ad 표시 + ins 1개 + 알리 블록 1개가 공존, 국내 방문자 동작 회귀 0.
- **정책 체크**: 애드센스: 콘텐츠와 광고 라벨(Sponsored) 분리 유지 · 클릭 유도 0 · 광고 밀도(기사·계산기 1슬롯 + 알리 1블록) 정상 · 알리 제휴 고지(ali-disclosure)와 애드센스 라벨이 같은 블록에 섞이지 않게 분리 · 고지 문구는 확정형 유지
- **연관 항목**: P0-04, P1-03

---

### P0-04 · /korea-grand-sale-2027 · /en/korea-grand-sale-2027 — 사이트 최대급 페이지(237,048·235,344 B)에 광고 슬롯 0·article.js 없음·제휴 링크 0 (P0 · open)

- **분류**: ad-slot / mega-page
- **대상**: `/korea-grand-sale-2027`, `/en/korea-grand-sale-2027`
- **영향 파일**: korea-grand-sale-2027 정적 템플릿(ko/en)
- **실측 증거**: `{"bytes": {"ko": 237048, "en": 235344}, "chars": {"ko": 227371, "en": 233293}, "mainChars": {"ko": 173193, "en": 172580}, "supersedes": "초판 bytes 227738/233660 · mainBytes 167808/172466 은 문자 수 기준 오표기", "adSlots": 0, "articleJs": 0, "affAnchors": 0, "relatedGuideLinks": {"ko": 9, "en": 8}}`

**진단**

두 페이지는 라이브 실측 각각 237,048 B·235,344 B(문자 수 227,371·233,293자, <main> 문자 수 173,193·172,580자)로 라이브 최대급 콘텐츠다. (초판의 227,738·233,660 B·본문 167,808·172,466 B는 문자 수 기준 값을 바이트로 잘못 표기한 것 — "약 23만 B" 결론은 유효) 실측: articleAdSlot 0, article.js 0, art-foot 0, 제휴 앵커(rel=sponsored·data-aff) 0, mp-related 0. 레거시 계산기처럼 자체 템플릿(.panel-footer + hub-banner)으로 끝난다. 광고도 제휴도 없이 방한 외국인·국문 검색 유입을 그대로 보내는 페이지다. '함께 보면 좋은 가이드'/'Related guides' 링크 8~9개는 정상.

**before (라이브 현재)**

1. 페이지 끝(ko·en 동일 구조, 공통 삽입 지점)

```html
    </article>
    <!-- a152 -->
    <div class="hub-banner" data-dpick-banner="bottom" data-game="korea-grand-sale" style="margin:22px auto 2px"></div>
  </main>
```

**after (적용안 — 복붙)**

1. ① </head> 앞 광고 CSS(P0-01 ①과 동일)

```html
<!-- ▼ 각 레거시 페이지 <head> 끝(</head> 앞)에 1회 추가 -->
<style id="dp-adslot-css">
.ad-slot{display:none}
body.ads-active .ad-slot{display:block}
.ad-slot ins{display:block;width:100%}
.ad-slot .ad-label{display:block;font-size:11px;letter-spacing:.04em;color:#8b93a1;margin:0 0 4px}
</style>
```

2. ② </article> 뒤·hub-banner 앞에 광고 슬롯 삽입

```html
    </article>

    <!-- 2027-01-01: 광고 슬롯 추가 (그랜드세일 메가 페이지) -->
    <div class="deal-modal-ad art-ad" style="max-width:1080px;margin:18px auto 4px;padding:0 16px">
      <div class="ad-slot art-adslot" id="articleAdSlot" data-ad-slot="article" data-ad-client="ca-pub-5722243248301893"><span class="ad-label">Sponsored</span></div>
    </div>

    <!-- a152 -->
    <div class="hub-banner" data-dpick-banner="bottom" data-game="korea-grand-sale" style="margin:22px auto 2px"></div>
  </main>
```

3. ③ </body> 앞 렌더 스크립트(P0-01 ③과 동일) — config.js가 defer라 DOMContentLoaded 이후에 실행해야 승인 후 ins가 렌더된다

```html
<script>
/* 2027-01-01 (v1.1.0): 레거시 템플릿용 articleAdSlot 렌더 (config.adsense.slots.article 이 채워진 승인 후에만 표시)
   - 이 페이지들의 config.js 는 defer 로 로드된다 → 파싱 중 실행하면 window.DPICK_CONFIG 가 아직 없다.
   - 반드시 DOMContentLoaded 이후(defer 스크립트 실행 후)에 실행한다. */
(function(){
  function init(){
    var c=(window.DPICK_CONFIG||{}).adsense||{};
    var s=c.slots&&c.slots.article;
    if(!c.enabled||!s)return;
    var b=document.getElementById('articleAdSlot');
    if(!b)return;
    document.body.classList.add('ads-active');
    if(b.querySelector('ins.adsbygoogle'))return;
    var i=document.createElement('ins');
    i.className='adsbygoogle';i.style.display='block';
    i.setAttribute('data-ad-client',c.clientId);
    i.setAttribute('data-ad-slot',s);
    i.setAttribute('data-ad-format','auto');
    i.setAttribute('data-full-width-responsive','true');
    b.appendChild(i);
    try{(window.adsbygoogle=window.adsbygoogle||[]).push({});}catch(e){}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);
  else init();
})();
</script>
```

- **적용**: ko·en 두 템플릿에 ①②③ 반영 후 재빌드. ③ 렌더 스크립트는 config.js가 defer이므로 DOMContentLoaded 이후에 실행한다(파싱 중 실행하면 window.DPICK_CONFIG가 없어 광고가 영원히 안 뜬다). 제휴 링크는 이 항목에서 새로 넣지 않는다(방한 쇼핑·교통 제휴는 이미 /en/korea-transport의 Klook AREX·/esim-korea의 Airalo로 연결됨 — 관련 가이드 링크는 이미 존재).
- **검증**: `curl -s https://dpick.net/korea-grand-sale-2027 | grep -c 'id="articleAdSlot"'  # 1` / `curl -s https://dpick.net/en/korea-grand-sale-2027 | grep -c 'id="articleAdSlot"'  # 1` / `curl -s https://dpick.net/korea-grand-sale-2027 | grep -c 'dp-adslot-css'  # 1` / `# 승인 시뮬레이션(브라우저 콘솔): DPICK_CONFIG.adsense.slots.article 에 값을 채워 새로고침 → ko/en 각각` / `#   document.querySelectorAll('#articleAdSlot ins.adsbygoogle').length === 1 && document.body.classList.contains('ads-active')`
- **수용 기준**: ko/en 각각 articleAdSlot 1 · CSS 1 · 스크립트 1 · 200 · 승인 시뮬레이션(slots.article 값 주입)에서 ins.adsbygoogle 1 · 모바일 레이아웃 유지.
- **정책 체크**: 광고 라벨 Sponsored 유지 · 클릭 유도 문구 0 · '최저…' 표현 0
- **연관 항목**: P0-01

---

### P0-05 · 초대장 랜딩(FCN9·WNF8·FZTW)으로 가는 본문 유입 링크가 계산기·가이드·영문 페이지에 0 — 본문 밖 전역 링크(푸터 /pickle 1·드로어 초대 2)뿐 (P0 · open)

- **분류**: invite-landing / internal-link
- **대상**: `/pickle/fcn9p2ht3qdn`, `/pickle/wnf8f434xm4n`, `/pickle/fztwtr6bv69n`, `/pickle`, `/esim-korea`, `/en/esim-korea`, `/incheon-airport-to-seoul`, `/en/incheon-airport-to-seoul`, `/korea-travel-insurance`, `/en/korea-travel-insurance`
- **영향 파일**: 계산기 결과 '다음 단계' 블록(P0-02) / 여행 가이드 5종 ko/en (<nav class="mp-related"> 뒤) / 허브 /calc(P1-06)
- **실측 증거**: `{"mainInviteLinkPages": 11, "spaShellPages": ["/", "/en/", "/original", "/gov", "/deals", "/ranking"], "spaShellCount": 6, "calcPages": 0, "enCalcPages": 0, "guides": 0, "footerLink": "/pickle (모든 기사·계산기·가이드 푸터, 1개)", "drawerInviteLinks": {"count": 2, "selectors": ["a.dp-tl-invite", "a.dp-tl-atile"], "placements": ["drawer-invite", "drawer-allmenu-invite"], "rel": "sponsored noopener noreferrer", "note": "본문 밖 전역 존재. 드로어 고지 p.dp-tl-inv-disc는 링크 뒤에 있음(기존 패턴 — 링크 앞으로 정리 권장)."}, "visibleCodeTextOnLandings": 0, "landingH1": {"/pickle/fcn9p2ht3qdn": "피클 초대장으로 시작하는 개인 비서 — 잔일은 맡기고 시간은 되찾기", "/pickle/wnf8f434xm4n": "피클 초대 링크 — 한국 여행·생활, 내 언어로 부탁하는 AI 도우미", "/pickle/fztwtr6bv69n": "피클 초대 링크 — 아침 브리핑·일정·메일 정리를 맡기는 AI 개인비서"}}`

**진단**

106개 라이브 페이지 본문(<main>) 안에서 /pickle* 경로로 가는 링크를 가진 페이지는 11개뿐: 초대 랜딩 4·/pickle 허브, 그리고 SPA 셸 6곳(/·/en/·/original·/gov·/deals·/ranking)의 공통 셸 1개. 계산기 26종·영문 계산기 40종·가이드 16종(ko/en)·/festival·/recipe에는 0개다. 본문 밖 전역 링크는 두 종류다 — (a) 모든 기사·계산기·가이드 푸터의 <a href="/pickle">피클·뮤즈 초대장</a> 1개, (b) 모든 페이지 드로어(전체 메뉴)의 초대 링크 2개(a.dp-tl-invite → pickle.com/i/…, data-placement="drawer-invite" / a.dp-tl-atile → pickle.com/i/…, data-placement="drawer-allmenu-invite", 둘 다 rel="sponsored noopener noreferrer"). 즉 "전역 푸터 링크 1개가 유일"은 부정확하며, 정확히는 "본문 밖 전역 링크(푸터 /pickle 1 + 드로어 초대 2)뿐, 본문(/pickle 경로) 링크는 0"이다. 참고: 라이브 드로어 고지 p.dp-tl-inv-disc는 링크 뒤에 있다(스펙 규칙은 링크 앞) — 기존 패턴도 다음 정리 때 링크 앞으로 맞춘다. 12-23 지시대로 코드 문자열은 랜딩 3종·허브 모두 본문에 0건(경로 링크만) — 이 규칙을 지키며 유입 링크를 늘린다. 랜딩별 메시지: /pickle/fcn9p2ht3qdn = 1순위 초대장(잔일을 맡기는 개인 AI 비서), /pickle/wnf8f434xm4n = 한국 여행·생활 AI 도우미(여행 가이드와 일치), /pickle/fztwtr6bv69n = 아침 브리핑·일정·메일 정리.

**before (라이브 현재)**

1. 여행 가이드 ko 공통 구조 — <nav class="mp-related">…</nav> 다음이 <hr class="deal-modal-divider" />

```html
…</nav>
        <hr class="deal-modal-divider" />
        <div class="deal-modal-ad art-ad">
          <div class="ad-slot art-adslot" id="articleAdSlot" data-ad-slot="article" data-ad-client="ca-pub-5722243248301893"><span class="ad-label">Sponsored</span></div>
        </div>
```

**after (적용안 — 복붙)**

1. ① 국문 여행 가이드 5종(esim-korea·korea-transport·korea-travel-insurance·start-korea·incheon-airport-to-seoul): <nav class="mp-related"> 뒤에 삽입. 대가성 고지(제휴 링크 배지 + 13px 본문 색 문장 + '디픽넷(링크 주인)' 명시)가 링크보다 먼저, 코드 문자열 없음(경로만)

```html
        <!-- ▼ <nav class="mp-related">…</nav> 바로 뒤, <hr class="deal-modal-divider" /> 앞에 삽입. 고지(배지+문장)가 링크보다 먼저, 코드 문자열 없음(경로만) -->
        <aside class="mp-invite" aria-label="피클 초대 카드" style="margin:14px 0 4px;padding:12px 14px;border:1px solid var(--border,#d7dce5);border-radius:12px">
          <div class="mp-cta-top" style="margin-bottom:6px"><span class="mp-cta-badge"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>제휴 링크</span></div>
          <p style="margin:0 0 8px;font-size:13px;line-height:1.55;color:inherit">링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다.</p>
          <a class="mp-related-card" href="/pickle/wnf8f434xm4n"><span>한국 여행·생활, 내 언어로 부탁하는 AI 도우미 피클 초대 카드</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
        </aside>
```

2. ② 영문 여행 가이드 5종(/en/esim-korea·/en/korea-transport·/en/korea-travel-insurance·/en/start-korea·/en/incheon-airport-to-seoul): 영문 고지(Affiliate link 배지 + 13px 문장 + DPick 명시) + /en/pickle/wnf8f434xm4n

```html
        <!-- ▼ after <nav class="mp-related">…</nav>, before <hr class="deal-modal-divider" /> -->
        <aside class="mp-invite" aria-label="Pickle invite card" style="margin:14px 0 4px;padding:12px 14px;border:1px solid var(--border,#d7dce5);border-radius:12px">
          <div class="mp-cta-top" style="margin-bottom:6px"><span class="mp-cta-badge"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>Affiliate link</span></div>
          <p style="margin:0 0 8px;font-size:13px;line-height:1.55;color:inherit">When a sign-up is completed through this link (including SMS verification), both DPick (the link owner) and the new member receive one full-reset ticket.</p>
          <a class="mp-related-card" href="/en/pickle/wnf8f434xm4n"><span>Pickle Invite Card &mdash; an AI assistant for travel and daily life in Korea</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
        </aside>
```

3. ③ 계산기 초대 7종(7/7): 표준 템플릿 5종(salary·minwage·unemployment·severance·year-end-refund)은 P0-02 calc-next.js(invite:true)가 삽입, 레거시 2종(rent-conversion·dday)은 calc-next.js를 로드하지 않으므로 P0-01 ④⑤ 정적 블록이 같은 문구·순서로 삽입(링크 /pickle/fcn9p2ht3qdn + 고지 앞)

```js
// CALC_NEXT[id].invite === true → calc-next.js가 결과 아래에 삽입(표준 5종: salary·minwage·unemployment·severance·year-end-refund)
// <p class="calc-next-disc" style="margin:10px 0 6px;font-size:13px;line-height:1.55;color:inherit"><span style="display:inline-block;margin-right:6px;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;line-height:1.6;background:#eef2ff;color:#3730a3">제휴 링크</span>링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다.</p>
// <div class="calc-seo-chips"><a class="calc-seo-chip" href="/pickle/fcn9p2ht3qdn"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>피클 초대 카드 보기</a></div>
// 레거시 2종(rent-conversion·dday)은 calc-next.js 미탑재 → P0-01 ⑤ 정적 블록(.chips/.chip)으로 같은 고지 문장·순서로 삽입
```

4. ④ 기존 #artDisclosure가 '제휴 마케팅 링크가 포함되어 있지 않습니다'인 4페이지(incheon-airport-to-seoul ko/en·korea-travel-insurance ko/en)는 같은 배포에서 상단 고지 4문장을 교체하고, 같은 4페이지 본문에 남은 '제휴 링크 없음' 문장 6개(R-19 · 라이브 실측: incheon ko/en 각 1=section.art-cautions 마지막 li, korea-travel-insurance ko/en 각 2=div.orig-points 마지막 li 1 + section.art-cautions 마지막 li 1)도 아래 교체 문장으로 바꾼다 — 본문에 제휴/초대 링크를 넣으면서 '없습니다' 고지가 남는 자기모순 제거(표시광고법·공정위 추천보증 심사지침)

```html
<!-- ▼ /incheon-airport-to-seoul : <p class="deal-modal-disclosure art-disclosure art-disclosure-top" id="artDisclosure"> 텍스트를 아래 문장으로 교체 -->
이 페이지에는 제휴·초대 링크가 포함되어 있으며, 디픽넷은 독자가 해당 링크를 통해 구매·가입을 완료할 경우 제휴 수수료를 제공받습니다. 디픽넷은 교통·숙박 예약을 대행하지 않으며, 요금과 운행 정보는 공식 안내를 확인하세요.

<!-- ▼ /en/incheon-airport-to-seoul : 같은 p#artDisclosure 텍스트 교체 -->
This page contains affiliate and invite links. DPick receives a commission when a reader completes a purchase or sign-up through these links. DPick does not make transport or accommodation bookings; check official notices for fares and schedules.

<!-- ▼ /korea-travel-insurance : 같은 p#artDisclosure 텍스트 교체 -->
이 글은 공개된 공식 자료를 바탕으로 디픽넷이 정리한 정보 안내이며, 보험 상품의 가입·보상 여부는 각 보험사 약관과 심사에 따릅니다. 이 페이지에는 제휴·초대 링크가 포함되어 있으며, 디픽넷은 독자가 해당 링크를 통해 가입을 완료할 경우 제휴 수수료를 제공받습니다.

<!-- ▼ /en/korea-travel-insurance : 같은 p#artDisclosure 텍스트 교체 -->
DPick prepared this guide from public official sources; eligibility and claims depend on each insurer's policy terms and review. This page contains affiliate and invite links; DPick receives a commission when a reader completes a sign-up through these links.

<!-- ── (R-19) 아래 6개는 4페이지 '본문'에 남아 있는 '제휴 링크 없음' 문장이다. 위 #artDisclosure 교체와 같은 배포에서 반드시 함께 교체한다. ── -->
<!-- ▼ /incheon-airport-to-seoul : <section class="art-cautions"> 목록의 마지막 <li> 교체 -->
[변경 전] <li>이 페이지에는 제휴 마케팅 링크가 없으며, 예약을 대행하지 않습니다.</li>
[변경 후] <li>이 페이지에는 제휴 링크와 초대 링크가 포함되어 있으며, 예약을 대행하지 않습니다.</li>

<!-- ▼ /en/incheon-airport-to-seoul : <section class="art-cautions"> 목록의 마지막 <li> 교체 -->
[변경 전] <li>This page has no affiliate marketing links and does not make bookings on your behalf.</li>
[변경 후] <li>This page includes affiliate and invite links and does not make bookings on your behalf.</li>

<!-- ▼ /korea-travel-insurance : <div class="orig-points"> 핵심 포인트 목록의 마지막 <li> 교체 -->
[변경 전] <li>이 페이지에는 현재 제휴 링크가 없습니다. 제휴 승인 전까지 각 보험사 공식 링크로만 연결하며, 보험료·담보·면책은 가입 시점의 약관과 개인 조건에 따라 달라집니다.</li>
[변경 후] <li>이 페이지에는 초대 링크(제휴 링크)가 포함되어 있습니다. 보험 제휴 승인 전까지 각 보험사 공식 링크로만 연결하며, 보험료·담보·면책은 가입 시점의 약관과 개인 조건에 따라 달라집니다.</li>

<!-- ▼ /korea-travel-insurance : <section class="art-cautions"> 목록의 마지막 <li> 교체 -->
[변경 전] <li>이 페이지에는 현재 제휴 링크가 없습니다. 제휴 링크가 생기면 제휴 수수료 수취 사실을 확정형으로 고지합니다.</li>
[변경 후] <li>이 페이지에는 초대 링크(제휴 링크)가 포함되어 있습니다. 보험 제휴 링크가 생기면 제휴 수수료 수취 사실을 확정형으로 고지합니다.</li>

<!-- ▼ /en/korea-travel-insurance : <div class="orig-points"> Key points 목록의 마지막 <li> 교체 -->
[변경 전] <li>This page has no affiliate links at present and links only to each insurer's official page until partner approval. Premiums, cover and exclusions depend on the policy terms and your personal details at sign-up.</li>
[변경 후] <li>This page includes an invite (affiliate) link. Until insurance partner approval, it links only to each insurer's official page. Premiums, cover and exclusions depend on the policy terms and your personal details at sign-up.</li>

<!-- ▼ /en/korea-travel-insurance : <section class="art-cautions"> 목록의 마지막 <li> 교체 -->
[변경 전] <li>This page has no affiliate links at present. If affiliate links are added later, the commission arrangement will be disclosed in definitive terms.</li>
[변경 후] <li>This page includes an invite (affiliate) link. If insurance affiliate links are added later, the commission arrangement will be disclosed in definitive terms.</li>
```

- **적용**: ①②를 각 템플릿(ko/en)에 반영하고 ③은 P0-02·P0-01과 함께, ④는 ①②와 같은 배포에서 반드시 함께 한다(4페이지 #artDisclosure 교체). 링크는 경로만 쓰고 코드 문자열(대문자 코드·pickle.com/i/… 직접 링크)을 본문에 쓰지 않는다. 링크 텍스트에는 '초대 카드'·'초대 링크'만 쓰고 코드를 적지 않는다. 랜딩 페이지에는 광고 스크립트를 넣지 않는다(현행 유지). 대가성 고지는 '제휴 링크' 배지 + 13px 본문 색 문단 + '디픽넷(링크 주인)' 명시로 통일한다. ④는 상단 #artDisclosure 4문장과 본문 '제휴 링크 없음' 문장 6개(R-19)를 모두 같은 배포에서 교체한다(상단만 바꾸고 본문을 두면 페이지 안에서 고지가 서로 반대말이 된다). 초대 링크만 새로 붙는 나머지 6페이지(esim-korea·korea-transport·start-korea ko/en)의 #artDisclosure는 현행 '제휴 마케팅 링크' 문구를 유지한다 — 초대 링크에는 aside 안에 '제휴 링크' 배지 + 티켓 고지 문장이 링크 앞에 따로 있고 거짓 문장이 아니므로 위법 소지는 낮다(R-24). 4페이지 문장('제휴·초대 링크')과 표현을 통일하는 것은 다음 배포에서 선택 적용한다.
- **검증**: `curl -s https://dpick.net/esim-korea | grep -c '/pickle/wnf8f434xm4n'  # 1` / `curl -s https://dpick.net/en/esim-korea | grep -c '/en/pickle/wnf8f434xm4n'  # 1` / `curl -s https://dpick.net/calc/salary | grep -c '/pickle/fcn9p2ht3qdn'  # 1 (P0-02 배포 후)` / `for c in rent-conversion dday; do curl -s https://dpick.net/calc/$c | grep -c '/pickle/fcn9p2ht3qdn'; done  # 각 1 (P0-01 ⑤ 배포 후)` / `# (R-19) 상단 고지(#artDisclosure)만 스코프로 확인 — 페이지 전체 grep -c 는 본문 문장 때문에 실패한다(교체 전 en/incheon 은 2)` / `for u in /incheon-airport-to-seoul /korea-travel-insurance; do curl -s https://dpick.net$u | grep -o 'id="artDisclosure"[^<]*' | grep -c '포함되어 있지 않습니다'; done  # 각 0` / `for u in /en/incheon-airport-to-seoul /en/korea-travel-insurance; do curl -s https://dpick.net$u | grep -o 'id="artDisclosure"[^<]*' | grep -c 'no affiliate marketing links'; done  # 각 0` / `# (R-19) 본문에 남은 '제휴 링크 없음' 문장 6개 교체 확인 — 교체 전 실측: incheon ko 1·en 1 / insurance ko 2·en 2` / `for u in /incheon-airport-to-seoul /korea-travel-insurance; do curl -s https://dpick.net$u | grep -oE '제휴 링크가 없습니다|제휴 마케팅 링크가 없으며' | wc -l; done  # 각 0` / `for u in /en/incheon-airport-to-seoul /en/korea-travel-insurance; do curl -s https://dpick.net$u | grep -oE 'no affiliate links at present|has no affiliate marketing links and does not make bookings' | wc -l; done  # 각 0` / `# 코드 문자열 노출 0 확인(대문자 코드 3종이 <main> 텍스트에 없어야 함)`
- **수용 기준**: 여행 가이드 10(ko+en) + 계산기 7종(표준 5 + 레거시 2)에 랜딩 링크 1개씩, 고지 배지·문장이 링크 앞에 존재, 코드 문자열 표시 0건, 랜딩 200, 4페이지(#artDisclosure)의 '제휴 마케팅 링크가 포함되어 있지 않습니다/no affiliate marketing links' 문구 0건 · 같은 4페이지 본문의 '제휴 링크 없음' 문장 6곳(incheon ko/en 각 1, insurance ko/en 각 2) 0건(R-19).
- **정책 체크**: 공정위 제휴 고지: 링크 앞 '제휴 링크' 배지 + 13px 본문 색 문장(확정형) 배치, '디픽넷(링크 주인)' 명시 · 기존 '제휴 링크 없음' 고지 4페이지는 같은 배포에서 문구 교체(자기모순 고지 0) — 상단 #artDisclosure 4문장 + 본문 6문장 · 코드 문자열 본문 표시 0 — 경로 링크·버튼만 · 초대 랜딩에 광고(AdSense) 삽입하지 않음(현행 유지) · 초대 링크만 새로 붙는 6페이지(esim-korea·korea-transport·start-korea ko/en)는 상단 고지 유지 + aside 안 링크 앞 배지·티켓 고지로 별도 고지(R-24)
- **연관 항목**: P0-02, P1-08

---

### P1-01 · '함께 보면 좋은 글'이 없는 계산기 14종 — 주제가 맞는 라이브 글로 연결 (P1 · open)

- **분류**: internal-link / related-articles
- **대상**: `/calc/acqtax`, `/calc/averaging`, `/calc/minwage`, `/calc/severance`, `/calc/unit-price`, `/calc/year-end-refund`, `/calc/rent-conversion`, `/calc/gift-tax`, `/calc/housing-score`, `/calc/customs-duty`, `/calc/medical-bill`, `/calc/electricity`, `/calc/annual-leave`, `/calc/dday`
- **영향 파일**: 계산기 페이지 템플릿(calc-seo-sec '함께 보면 좋은 글' 섹션)
- **실측 증거**: `{"withRelatedArticles": 11, "missing": 14, "candidatesCheckedHttp200": true, "linkTitlesMatchLiveH1": "7/7 (2027-01-01 14:19 KST 라이브 h1 대조)", "titlesCorrectedInV120": ["minwage", "unit-price", "year-end-refund(2편)"]}`

**진단**

라이브 실측: '함께 보면 좋은 글' 섹션이 있는 계산기는 11종(card·cartax·compound·deposit·esim-data·isa·loan·parental-leave·pension-credit·salary·unemployment)뿐. 없는 14종 = 신 템플릿 6종(acqtax·averaging·minwage·severance·unit-price·year-end-refund) + 레거시 8종(P0-01). living-cost는 가이드 4링크가 있어 제외. 라이브 articles.json(447편)에서 주제가 맞는 글을 골라 연결한다(전부 HTTP 200 확인).

**before (라이브 현재)**

1. 표준 템플릿의 섹션 구조(예: /calc/salary)

```html
        <section class="calc-seo-sec"><h2><svg aria-hidden="true"><use href="#i-doc"/></svg>함께 보면 좋은 글</h2><div class="calc-seo-chips"><a class="calc-seo-chip" href="/articles/dpick-original-20261220-year-end-checklist"><svg aria-hidden="true"><use href="#i-doc"/></svg>연말~내년 초 놓치기 쉬운 생활비·세금 체크리스트 4가지</a></div></section>
```

**after (적용안 — 복붙)**

1. 신 템플릿 6종에 넣을 링크(참고 자료 섹션 앞, 위 구조 그대로. 링크 텍스트는 라이브 글 h1 제목 그대로 — 2027-01-01 14:19 KST 재확인 7/7 일치). P0-02 calc-next(NEXT)에 이미 있는 글은 제외하고 6종 모두 다른 라이브 글로 교체(중복 링크 0)

```json
{
 "/calc/acqtax": [
  {
   "href": "/articles/dpick-batch-20261226-07-01-housing-finance-bogumjari-newborn-bueteumok-dsr-refinance",
   "title": "2026~2027 보금자리론·신생아특례·버팀목 전세대출 — 금리·한도·DSR·대환 조건 비교"
  }
 ],
 "/calc/averaging": [
  {
   "href": "/articles/dpick-finance-tips-20261220-02-isa-2026-2027",
   "title": "2026~2027 ISA 계좌 비과세·9.9% 분리과세 실전 절세 가이드"
  }
 ],
 "/calc/minwage": [
  {
   "href": "/articles/dpick-jan2027-15-unemployment-benefit-2027-rates",
   "title": "2027년 실업급여 하한액·상한액 총정리 — 1월 1일 이후 이직 하루 68,480원, 상한 70,568원은 공포 전"
  }
 ],
 "/calc/severance": [
  {
   "href": "/articles/dpick-mag-20270117-1100-youth-irp-dc-tax-credit-15-2027",
   "title": "청년 퇴직연금 세액공제 12%→15%…1월 1일 납입분부터 최대 27만 원 더"
  }
 ],
 "/calc/unit-price": [
  {
   "href": "/articles/dpick-issue-20261227-07",
   "title": "\"호떡·핫도그·고구마까지 줄줄이 뛰었다\"…한국소비자원 참가격이 보여준 올겨울 간식 물가 상승과 장보기 팁"
  }
 ],
 "/calc/year-end-refund": [
  {
   "href": "/articles/dpick-jan2027-02-yearend-refund-payment-checklist",
   "title": "2026년 귀속 연말정산 환급금 언제 들어오나 — 2월 급여·3월 10일 지급명세서·4월 9일 법정 기한·더 돌려받는 체크리스트"
  },
  {
   "href": "/articles/dpick-mag-20270105-0700-national-growth-fund-income-deduction-2027",
   "title": "국민성장펀드 소득공제 40%…1월 15일 연말정산 간소화 개통, 납입액 자료 포함"
  }
 ]
}
```

2. 레거시 8종은 P0-01 ④의 링크 표와 동일(gift-tax는 주제 일치 라이브 글이 없어 계산기 칩 3개만 유지)

```json
{
 "/calc/rent-conversion": [
  {
   "href": "/calc/living-cost",
   "label": "한 달 생활비 계산기"
  },
  {
   "href": "/articles/dpick-jan2027-10-moving-checklist-2027",
   "label": "2027년 1월 이사 체크리스트"
  },
  {
   "href": "/calc/loan",
   "label": "대출 월 상환액 계산기"
  }
 ],
 "/calc/gift-tax": [
  {
   "href": "/calc/acqtax",
   "label": "주택 취득세 계산기"
  },
  {
   "href": "/calc/housing-score",
   "label": "주택청약 가점 계산기"
  },
  {
   "href": "/calc/cartax",
   "label": "자동차세 연납 계산기"
  }
 ],
 "/calc/medical-bill": [
  {
   "href": "/calc/year-end-refund",
   "label": "연말정산 환급액 계산기"
  },
  {
   "href": "/articles/dpick-mag-20261224-1000-2027-hospital-bill-changes",
   "label": "2027 병원비 달라지는 점"
  },
  {
   "href": "/calc/parental-leave",
   "label": "육아휴직 급여 계산기"
  }
 ],
 "/calc/electricity": [
  {
   "href": "/articles/dpick-original-20261227-winter-electricity-bill-calculator",
   "label": "겨울 전기요금 고지서 읽는 법"
  },
  {
   "href": "/calc/living-cost",
   "label": "한 달 생활비 계산기"
  },
  {
   "href": "/calc/cartax",
   "label": "자동차세 연납 계산기"
  }
 ],
 "/calc/annual-leave": [
  {
   "href": "/articles/dpick-original-20261227-2027-holidays-annual-leave",
   "label": "2027 공휴일·연차 달력"
  },
  {
   "href": "/calc/minwage",
   "label": "최저시급·주휴수당 계산기"
  },
  {
   "href": "/calc/severance",
   "label": "퇴직금 계산기"
  }
 ],
 "/calc/housing-score": [
  {
   "href": "/articles/dpick-batch-20261226-02-01-youth-savings-compare",
   "label": "청년주택드림청약통장 비교"
  },
  {
   "href": "/calc/acqtax",
   "label": "주택 취득세 계산기"
  },
  {
   "href": "/calc/loan",
   "label": "대출 월 상환액 계산기"
  }
 ],
 "/calc/customs-duty": [
  {
   "href": "/articles/dpick-mag-20270122-1300-customs-ecommerce-clearance-2027-one-time-code",
   "label": "2027 해외직구 통관 변경"
  },
  {
   "href": "/calc/unit-price",
   "label": "단위가격·묶음할인 계산기"
  },
  {
   "href": "/calc/esim-data",
   "label": "여행 eSIM 데이터 추천기"
  }
 ],
 "/calc/dday": [
  {
   "href": "/articles/dpick-original-20261227-2027-holidays-annual-leave",
   "label": "2027 공휴일·연차 달력"
  },
  {
   "href": "/calc/annual-leave",
   "label": "연차수당 계산기"
  },
  {
   "href": "/calc/parental-leave",
   "label": "육아휴직 급여 계산기"
  }
 ]
}
```

- **적용**: 신 템플릿 6종 생성기의 '함께 보면 좋은 글' 목록에 위 링크를 추가. 레거시 8종은 P0-01에서 함께 처리. P0-02 calc-next(NEXT)와 같은 글을 두 번 링크하지 않는다 — 6종 링크를 서로 겹치지 않는 다른 라이브 글로 교체했다. 제목은 글이 바뀌면 같이 갱신(하드코딩보다 articles.json 참조 권장).
- **검증**: `for c in acqtax averaging minwage severance unit-price year-end-refund; do curl -s https://dpick.net/calc/$c | grep -c '함께 보면 좋은 글'; done  # 각 1` / `for u in /articles/dpick-batch-20261226-07-01-housing-finance-bogumjari-newborn-bueteumok-dsr-refinance /articles/dpick-finance-tips-20261220-02-isa-2026-2027 /articles/dpick-jan2027-15-unemployment-benefit-2027-rates /articles/dpick-mag-20270117-1100-youth-irp-dc-tax-credit-15-2027 /articles/dpick-issue-20261227-07 /articles/dpick-jan2027-02-yearend-refund-payment-checklist /articles/dpick-mag-20270105-0700-national-growth-fund-income-deduction-2027; do curl -so /dev/null -w '%{http_code}' https://dpick.net$u; done  # 전부 200` / `# 같은 페이지의 #calcNext 링크와 '함께 보면 좋은 글' 링크에 같은 href가 없어야 한다(6종 중복 0)`
- **수용 기준**: 14종 모두 '함께 보면 좋은 글' ≥1 · 링크 200 · 같은 페이지의 calc-next(NEXT) 링크와 중복 0 · 문구는 글 제목 그대로(신 템플릿 6종 링크 7개 = 라이브 h1 7/7 일치, 2027-01-01 재확인).
- **정책 체크**: 내부 링크만 · 가격 최상급 표현 0 · 광고 아님
- **연관 항목**: P0-01, P0-02

---

### P1-02 · eSIM 가이드(ko·en)에서 eSIM 데이터 계산기(/calc/esim-data)로 가는 링크가 0 — 결과 안에 Airalo 제휴 CTA가 있는 유일한 계산기인데 유입 경로가 없다 (P1 · open)

- **분류**: internal-link / funnel
- **대상**: `/esim-korea`, `/en/esim-korea`, `/calc/esim-data`
- **영향 파일**: esim-korea·en/esim-korea 템플릿(<nav class="mp-related"> 앞/뒤) / korea-grand-sale-2027 en(대응 링크)
- **실측 증거**: `{"esimGuideLinksToEsimData": 0, "esimDataInboundInMain": {"korea-grand-sale-2027": 1, "calc chips": ["unit-price", "customs-duty", "dday"]}, "esimDataResultLinks": ["Airalo(제휴)", "/esim-korea", "/korea-transport"]}`

**진단**

라이브 실측: /calc/esim-data 결과에는 '제휴 안내'(링크 앞) + Airalo 제휴 버튼(rel=sponsored, data-aff) + /esim-korea + /korea-transport 링크가 있다(26종 중 유일한 결과 내 제휴 CTA). 그런데 정작 본체인 /esim-korea(ko·en)는 /calc/esim-data로 링크 0개다(본문 internal targets: 가이드 2개 + 언어 링크 + / 뿐). /calc/esim-data로 가는 본문 링크는 ko 그랜드세일 1개와 일부 계산기 칩(unit-price·customs-duty·dday)뿐. 가이드→계산기 역방향 링크가 없어 제휴 CTA가 있는 계산기가 검색 유입으로만 도달한다.

**before (라이브 현재)**

1. esim-korea ko — '함께 보면 좋은 가이드' 바로 위(참고 자료 뒤)에 관련 계산기 블록이 없다

```html
</ol></section>
        <nav class="mp-related" aria-label="함께 보면 좋은 가이드">
…
```

**after (적용안 — 복붙)**

1. esim-korea ko — <nav class="mp-related"> 앞에 계산기 안내 블록 추가. 이 페이지에 이미 있는 mp-related·art-section-title·mp-related-list·mp-related-card 클래스와 스프라이트에 있는 #i-doc·#i-arrow-right 아이콘만 사용(#i-chart 아이콘·calc-seo-* 클래스는 이 페이지에 없다)

```html
        <nav class="mp-related" aria-label="여행 eSIM 데이터 계산기">
          <h2 class="art-section-title"><svg aria-hidden="true"><use href="#i-doc"/></svg>내 여행에 필요한 eSIM 용량 계산하기</h2>
          <div class="mp-related-list"><a class="mp-related-card" href="/calc/esim-data"><span>여행 eSIM 데이터 용량 추천기</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a></div>
        </nav>

```

2. en/esim-korea — 같은 위치·같은 기존 클래스·아이콘(영문 문구)

```html
        <nav class="mp-related" aria-label="Travel eSIM data calculator">
          <h2 class="art-section-title"><svg aria-hidden="true"><use href="#i-doc"/></svg>How much eSIM data do you need?</h2>
          <div class="mp-related-list"><a class="mp-related-card" href="/calc/esim-data?lang=en"><span>Travel eSIM data plan calculator</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a></div>
        </nav>

```

- **적용**: esim-korea ko/en 각 1곳. 링크는 /calc/esim-data(ko)·/calc/esim-data?lang=en(en, 클라이언트 번역). 이 가이드 페이지에는 calc-seo-sec·calc-seo-chip(s) 스타일과 #i-chart 아이콘이 없으므로(app.css·money.css 미정의, 스프라이트에 i-chart 없음) 페이지에 이미 있는 mp-related·art-section-title·mp-related-list·mp-related-card 클래스와 #i-doc·#i-arrow-right 아이콘을 재사용한다. esim-data 계산기 결과의 제휴 고지·Airalo 링크는 현행 그대로(수정 없음).
- **검증**: `curl -s https://dpick.net/esim-korea | grep -c '/calc/esim-data'  # >=1` / `curl -s https://dpick.net/en/esim-korea | grep -c '/calc/esim-data'  # >=1` / `curl -sI 'https://dpick.net/calc/esim-data?lang=en' | head -1  # 200`
- **수용 기준**: 두 가이드에 계산기 링크 노출(기존 스타일 그대로) · 클릭 시 200 · 제휴 고지 위치 변화 없음.
- **정책 체크**: 내부 링크만 · 제휴 CTA는 계산기 결과의 기존 고지 블록 그대로 · '최저…' 표현 0
- **연관 항목**: P0-02

---

### P1-03 · 영문 계산기 40종 내부 링크가 '관련 계산기 3 + /en/ + /calc?lang=en'뿐 — 영문 가이드·영문 기사로의 연결 0, 토픽 일치 영문 아티클 3편과 상호 링크 없음 (P1 · open)

- **분류**: internal-link / en-calc
- **대상**: `/en/calc`, `/en/calc/1099-self-employment-tax`, `/en/calc/mortgage-affordability`, `/en/articles/korea-net-salary-severance-calculator-2026`
- **영향 파일**: en/calc/* 40종 템플릿(Related calculators 아래) / en/articles 3편의 관련 계산기 링크(현재 국문 /calc/*로 연결)
- **실측 증거**: `{"enCalcCount": 40, "withAdSlot": 40, "withAff": 0, "internalLinksPerPage": ["/en/ ×2", "/calc?lang=en ×1", "관련 계산기 ×3"], "enArticlesWithAff": 3, "enArticlesWithoutAff": 4}`

**진단**

라이브 실측: en/calc 40종은 각각 articleAdSlot 1(마크업) + 관련 계산기 3개 + /en/ + /calc?lang=en 뿐이고 제휴 링크 0(전부). 영문 가이드(/en/esim-korea 등)·영문 기사 7편으로 가는 링크는 0이다. 반대로 영문 기사 7편 중 3편(한국 취득세·퇴직금·실수령액 안내)은 국문 계산기(/calc/acqtax·/calc/salary 등)로 링크한다. 또한 /en/calc 허브는 canonical이 https://dpick.net/calc이고 제목도 국문(클라이언트 번역 의존)이다. 영문 계산기 토픽은 미국 세금·은퇴·모기지라 한국 여행 가이드와 직접 맞는 것은 소수(한국 취득세·연봉/퇴직금·생활비·쇼핑)뿐이다.

**before (라이브 현재)**

1. en/calc/* 표준 끝부분 — Related calculators 뒤에 곧바로(승인 전) 아무 연결 없음

```html
      <nav class="mp-related" aria-label="Related calculators">…3 links…</nav>
```

**after (적용안 — 복붙)**

1. 토픽이 맞는 6종에 'More from DPick' 2링크 블록 추가(예: /en/calc/paycheck-take-home). 기존 Related calculators와 같은 mp-related 구조(h2.art-section-title + div.mp-related-list 래퍼, 아이콘 #i-doc)로 카드 간 8px 간격을 유지한다(R-23). 영문 기사 3편은 국문 /calc/* 대신 ?lang=en 링크 병기

```html
<nav class="mp-related" aria-label="Related guides">
  <h2 class="art-section-title"><svg aria-hidden="true"><use href="#i-doc"/></svg>More from DPick</h2>
  <div class="mp-related-list">
    <a class="mp-related-card" href="/en/articles/korea-net-salary-severance-calculator-2026"><span>Korea net salary &amp; severance pay guide (2026)</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
    <a class="mp-related-card" href="/en/calc/living-cost"><span>Cost of Living in Korea 2026 &mdash; monthly budget</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
  </div>
</nav>
```

2. 연결 후보(토픽 일치)

```json
{
 "/en/calc/paycheck-take-home": [
  "/en/articles/korea-net-salary-severance-calculator-2026",
  "/en/calc/living-cost"
 ],
 "/en/calc/emergency-fund": [
  "/en/calc/living-cost",
  "/en/calc/paycheck-take-home"
 ],
 "/en/calc/retirement-4percent-rule": [
  "/en/calc/roth-ira-vs-401k",
  "/en/calc/401k-employer-match"
 ],
 "/en/calc/rent-vs-buy": [
  "/en/articles/korea-housing-acquisition-tax-calculator",
  "/en/calc/mortgage-affordability"
 ],
 "/en/calc/mortgage-affordability": [
  "/en/articles/korea-housing-acquisition-tax-calculator",
  "/en/calc/rent-vs-buy"
 ],
 "/en/calc/college-529-savings": [
  "/en/calc/compound-interest-drip",
  "/en/calc/high-yield-savings-apy"
 ]
}
```

- **적용**: 우선 6종에만 More-from-DPick 2링크를 추가한다(무리한 링크 확장 금지 — 관련성 없는 계산기→가이드 링크는 품질·애드센스 심사에 불리). 영문 기사 relatedCalculator 링크가 국문 /calc/*를 가리키는 건 언어 전환 여부 확인 후 ?lang=en 병기(선택).
- **검증**: `curl -s https://dpick.net/en/calc/paycheck-take-home | grep -c '/en/articles/korea-net-salary-severance-calculator-2026'  # >=1` / `curl -s https://dpick.net/en/calc/living-cost | grep -c 'articleAdSlot'  # 1`
- **수용 기준**: 선정 6종에 링크 2개 · 200 · 기존 Related calculators 유지 · 새 블록은 기존과 같은 h2.art-section-title + div.mp-related-list 래퍼 사용(money.css .mp-related-list gap 8px 적용, 2027-01-01 라이브 /en/calc/paycheck-take-home 구조 대조).
- **정책 체크**: 내부 링크만 · 광고 아님 · 클릭 유도 문구 0
- **연관 항목**: P0-03, P1-02

---

### P1-04 · config.slots.calculator 는 존재하지만 SPA 모달에서만 사용 — 정적 계산기 페이지에는 결과 영역 광고 슬롯이 0(단일 article 슬롯은 본문 최하단) (P1 · open)

- **분류**: ad-slot / calculator
- **대상**: `/calc/salary`, `/calc/unemployment`, `/calc/severance`, `/calc/rent-conversion`
- **영향 파일**: assets/js/app.js (calcAdSlotHtml — SPA 모달 전용) / assets/js/calc-next.js 또는 article.js (정적 페이지용 슬롯 렌더) / 계산기 템플릿 결과 컬럼
- **실측 증거**: `{"configSlots": {"top": "", "article": "", "feed": "", "modal": "", "calculator": "", "gameover": ""}, "calcAdSlotUsedIn": "app.js openCalc → calcMonetizeHtml (SPA 모달 finance 버킷만)", "staticCalcPagesAdSlots": "article 1 (본문 최하단) · calculator 0"}`

**진단**

config.js adsense.slots = {top:'', article:'', feed:'', modal:'', calculator:'', gameover:''}(전부 빈 문자열 — 승인 전). app.js의 calcAdSlotHtml()은 slots.calculator를 읽어 .ad-slot.calc-adslot(data-ad-slot="calculator")을 만들지만, 호출처는 SPA 모달 계산기의 calcMonetize(finance 버킷)뿐이다. 정적 /calc/*(F1 15·F2 2·F4 1)에는 결과 영역 광고 슬롯이 없고 article 슬롯 1개가 참고 자료 아래(본문 93% 지점)에만 있다. 즉 승인 후 정적 계산기 페이지는 '본문 끝 1슬롯'만 보이고, 결과 화면 근처(스크롤 없이 보이는 영역)의 광고 기회를 못 쓴다. 트래픽이 가장 큰 고의도 표면이 정적 /calc/* 이므로 승인 후 calculator 슬롯을 여기서도 쓴다.

**before (라이브 현재)**

1. 표준 계산기 페이지 결과 컬럼(현재 광고 슬롯 없음)

```html
            <div class="calc-result-col">
              <div class="calc-result-tools"><span class="calc-result-tools-label">계산 결과</span></div>
              <div id="sl-result">…</div>
            </div>
```

**after (적용안 — 복붙)**

1. 결과 컬럼에서 결과 바로 아래(다음 단계 #calcNext 블록 위)에 calculator 슬롯 박스 추가 — 기사 광고(.deal-modal-ad.art-ad)와 겹치지 않는 고유 클래스 calc-adwrap만 사용. slots.calculator가 채워진 승인 후에만 표시

```html
<div class="calc-adwrap" style="margin-top:14px">
  <div class="ad-slot calc-adslot" id="calcAdSlot" data-ad-slot="calculator"><span class="ad-label">Sponsored</span></div>
</div>
```

2. calc-next.js mount()에서 호출할 렌더 코드(이미 DOMContentLoaded 이후 실행) — slots.calculator 값이 있을 때만 삽입, 페이지당 1회

```js
(function(){var c=(window.DPICK_CONFIG||{}).adsense||{};var s=c.slots&&c.slots.calculator;if(!c.enabled||!s)return;
var b=document.getElementById('calcAdSlot');if(!b||b.querySelector('ins'))return;document.body.classList.add('ads-active');
var i=document.createElement('ins');i.className='adsbygoogle';i.style.display='block';i.setAttribute('data-ad-client',c.clientId);
i.setAttribute('data-ad-slot',s);i.setAttribute('data-ad-format','auto');i.setAttribute('data-full-width-responsive','true');b.appendChild(i);
try{(window.adsbygoogle=window.adsbygoogle||[]).push({});}catch(e){}})();
```

- **적용**: 슬롯 배치: 결과 컬럼에서 결과 바로 아래·다음 단계 #calcNext 블록 위. calc-next.js는 결과 컬럼 끝에 beforeend로 #calcNext를 붙이므로 템플릿에 정적으로 넣는 이 박스가 #calcNext보다 먼저 온다. 새 박스에는 art-ad·deal-modal-ad 클래스를 쓰지 않고 고유 클래스 calc-adwrap(+ .ad-slot.calc-adslot)만 쓴다 — article.js dedupeAliArt()의 document.querySelector('.deal-modal-ad.art-ad') 단일 선택자와 initGlobalAds()의 '.art-ad' 치환이 이 박스를 기사 광고로 오인하지 않게 하기 위함. 승인 전 숨김은 app.css의 .ad-slot{display:none}이 처리한다. 페이지당 광고 슬롯은 article(하단) 1 + calculator(결과 아래) 1 = 2개로 제한(과도한 밀도 금지). 승인 후 config.slots.calculator에 실제 광고 단위 ID를 넣을 때만 표시된다.
- **검증**: `승인 후: 브라우저 /calc/salary → document.querySelectorAll('.ad-slot ins.adsbygoogle').length === 2 (article+calculator) && computedStyle display block.` / `승인 전: document.querySelectorAll('.calc-adwrap .ad-slot ins').length === 0 && document.querySelectorAll('.deal-modal-ad.art-ad').length === 1 (빈 박스 0·기사 광고 박스 회귀 0).` / `# DOM 순서: 결과(#sl-result) → 이 박스(.calc-adwrap) → 다음 단계(#calcNext)`
- **수용 기준**: 승인 전 빈 슬롯 0 · 승인 후 calculator 슬롯 1 렌더 · 기사 광고 박스(.deal-modal-ad.art-ad) 1개 유지(회귀 0) · 결과 가림 0 · 모바일 문의 0.
- **정책 체크**: 광고 라벨 Sponsored · 입력 버튼·결과 표 오인 배치 금지(결과 아래 별도 박스) · 광고 클릭 유도 문구 0 · 페이지 광고 밀도 2슬롯 이하
- **연관 항목**: P0-02, P0-03

---

### P1-05 · 영문 가이드 4종 제휴 CTA 0 — /en/incheon-airport-to-seoul 은 Klook AREX 제휴 미연결(같은 주제 /en/korea-transport 에만 3링크) (P1 · open)

- **분류**: affiliate-cta / en-guides
- **대상**: `/en/incheon-airport-to-seoul`, `/incheon-airport-to-seoul`, `/en/korea-shopping-tax-refund`, `/en/korea-convenience-store-guide`
- **영향 파일**: en/incheon-airport-to-seoul·incheon-airport-to-seoul 템플릿 / en/korea-shopping-tax-refund·en/korea-convenience-store-guide (내부 링크만)
- **실측 증거**: `{"selectorNote": "전체 문서 = a[rel~=\"sponsored\"], 본문 = main a[rel~=\"sponsored\"]. 전체 문서 값에는 모든 페이지 공통 드로어 초대 링크 2개가 포함된다.", "affByGuideAllDoc": {"esim-korea": 7, "korea-transport": 3, "start-korea": 4, "korea-travel-insurance": 2, "incheon-airport-to-seoul": 2, "korea-convenience-store-guide": 0, "korea-shopping-tax-refund": 0, "korea-grand-sale-2027": 0}, "affByGuideMain": {"esim-korea": 5, "korea-transport": 1, "start-korea": 2, "korea-travel-insurance": 0, "incheon-airport-to-seoul": 0}, "travelInsurance": {"sponsoredAll": 2, "sponsoredMain": 0, "dataPlacement": ["insure-safetywing", "insure-ekta", "insure-nhis"], "noAffiliateStatement": true}}`

**진단**

라이브 실측(가이드 8종 ko/en, 셀렉터 명시): 전체 문서 a[rel~="sponsored"] 기준 — esim-korea 7(본문 5 + 드로어 초대 2), korea-transport 3(본문 1 + 드로어 2), start-korea 4(본문 2 + 드로어 2), korea-travel-insurance 2(전부 드로어 초대, 본문 0 · data-placement 3개: insure-safetywing·insure-ekta·insure-nhis · "제휴 링크 없음" 고지), incheon-airport-to-seoul 2(드로어 초대만, 본문 0), korea-convenience-store-guide 0, korea-shopping-tax-refund 0, korea-grand-sale-2027 0. 본문(<main>) a[rel~="sponsored"] 기준 — esim-korea 5, korea-transport 1, start-korea 2, korea-travel-insurance 0, incheon 0. /en/korea-transport의 Klook AREX 제휴 CTA(rel=sponsored, 고지 앞)와 같은 승인 파트너·같은 상품인데 /en/incheon-airport-to-seoul(같은 AREX 주제의 별도 페이지)에는 0이다. 나머지 3종은 승인된 쇼핑 제휴사가 없어 제휴 링크를 억지로 넣지 않는다(대신 내부 링크만).

**before (라이브 현재)**

1. /en/incheon-airport-to-seoul — AREX 섹션에 제휴 CTA 없음(본문 링크는 공항철도 공식 등만). 2027-01-01 14:19 KST 라이브 영문 h2·문단 인용(R-25)

```html
<h2 class="art-h">AREX Express vs all-stop train &mdash; differences and tickets</h2>
<p class="art-para">The Express train stops only at Seoul Station and Incheon Airport Terminals 1 and 2. It costs KRW 13,000 for adults and KRW 9,500 for children, taking 43 minutes to Terminal 1 and 51 minutes to Terminal 2. …</p>
```

**after (적용안 — 복붙)**

1. /en/incheon-airport-to-seoul 에 Klook AREX 제휴 CTA — 페이지에 이미 있는 mp-cta 패턴(제휴 링크 배지 → 링크 → 안내), rel=sponsored·data-aff, placement=incheon-klook. 문구는 중립 표현(세일·할인 주장 없음)

```html
        <!-- ▼ /en/incheon-airport-to-seoul : 헤더 아래(첫 문단 앞 또는 AREX 섹션 첫머리)에 삽입. 상단 #artDisclosure 교체(③) + 링크 위 'Affiliate link' 배지 → 링크 순서 -->
        <aside class="mp-cta" aria-label="See online AREX Express fares on Klook">
          <div class="mp-cta-top"><span class="mp-cta-badge"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>Affiliate link</span></div>
          <a class="orig-action-btn" href="https://affiliate.klook.com/redirect?aid=148742&amp;_currency=USD&amp;k_site=https%3A%2F%2Fwww.klook.com%2Fen-US%2Factivity%2F1163-airport-to-seoul-city-center-arex-train-incheon%2F&amp;aff_label1=dpick-incheon-klook-arex-en" target="_blank" rel="sponsored noopener noreferrer" data-placement="incheon-klook" data-aff-partner="klook" data-aff-merchant="klook" data-aff-subid="dpick-incheon-klook-arex-en" data-aff-locale="en-US" data-item-id="arex-1163"><svg aria-hidden="true"><use href="#i-sparkles"/></svg><span>See online AREX Express fares on Klook</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
          <p class="mp-cta-note">Prices and availability may change. Check the final price on the official page before paying.</p>
        </aside>
```

2. 국문 /incheon-airport-to-seoul 도 같은 mp-cta 규격(국문 배지·placement=incheon-klook, CTA는 중립 표현 '온라인 요금 보기')

```html
        <!-- ▼ 국문 /incheon-airport-to-seoul 동일 위치. 상단 #artDisclosure 교체(③) + '제휴 링크' 배지 → 링크 순서 -->
        <aside class="mp-cta" aria-label="클룩에서 AREX 직통열차 온라인 요금 보기">
          <div class="mp-cta-top"><span class="mp-cta-badge"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>제휴 링크</span></div>
          <a class="orig-action-btn" href="https://affiliate.klook.com/redirect?aid=148742&amp;_currency=USD&amp;k_site=https%3A%2F%2Fwww.klook.com%2Fko%2Factivity%2F1163-airport-to-seoul-city-center-arex-train-incheon%2F&amp;aff_label1=dpick-incheon-klook-arex-ko" target="_blank" rel="sponsored noopener noreferrer" data-placement="incheon-klook" data-aff-partner="klook" data-aff-merchant="klook" data-aff-subid="dpick-incheon-klook-arex-ko" data-aff-locale="ko" data-item-id="arex-1163"><svg aria-hidden="true"><use href="#i-sparkles"/></svg><span>클룩에서 AREX 직통열차 온라인 요금 보기</span><svg aria-hidden="true"><use href="#i-arrow-right"/></svg></a>
          <p class="mp-cta-note">가격·재고는 판매처 사정에 따라 달라질 수 있습니다. 결제 전 공식 페이지에서 최종 금액을 확인하세요.</p>
        </aside>
```

3. ③ (선행 필수) incheon ko/en 상단 #artDisclosure 교체 + 본문 art-cautions의 '제휴 링크 없음' 문장 2개 교체(R-19) — 지금은 '제휴 마케팅 링크가 포함되어 있지 않습니다 / no affiliate marketing links'라서 이 CTA·P0-05 초대 링크와 자기모순. P0-05 ④와 같은 문장으로 교체

```html
<!-- ▼ /incheon-airport-to-seoul : <p class="deal-modal-disclosure art-disclosure art-disclosure-top" id="artDisclosure"> 텍스트 교체 -->
이 페이지에는 제휴·초대 링크가 포함되어 있으며, 디픽넷은 독자가 해당 링크를 통해 구매·가입을 완료할 경우 제휴 수수료를 제공받습니다. 디픽넷은 교통·숙박 예약을 대행하지 않으며, 요금과 운행 정보는 공식 안내를 확인하세요.

<!-- ▼ /en/incheon-airport-to-seoul : 같은 p#artDisclosure 텍스트 교체 -->
This page contains affiliate and invite links. DPick receives a commission when a reader completes a purchase or sign-up through these links. DPick does not make transport or accommodation bookings; check official notices for fares and schedules.

<!-- ── (R-19) incheon ko/en 본문 art-cautions에 남아 있는 '제휴 링크 없음' 문장 2개. 위 #artDisclosure 교체·P0-05 ④의 부분집합이므로 같은 배포에서 함께 교체한다. ── -->
<!-- ▼ /incheon-airport-to-seoul : <section class="art-cautions"> 목록의 마지막 <li> 교체 -->
[변경 전] <li>이 페이지에는 제휴 마케팅 링크가 없으며, 예약을 대행하지 않습니다.</li>
[변경 후] <li>이 페이지에는 제휴 링크와 초대 링크가 포함되어 있으며, 예약을 대행하지 않습니다.</li>

<!-- ▼ /en/incheon-airport-to-seoul : <section class="art-cautions"> 목록의 마지막 <li> 교체 -->
[변경 전] <li>This page has no affiliate marketing links and does not make bookings on your behalf.</li>
[변경 후] <li>This page includes affiliate and invite links and does not make bookings on your behalf.</li>
```

4. ④ 제휴 없는 3종(en)은 내부 링크만: 관련 계산기·가이드 1개씩 추가

```json
{
 "/en/korea-shopping-tax-refund": [
  "/en/korea-grand-sale-2027",
  "/en/calc/living-cost"
 ],
 "/en/korea-convenience-store-guide": [
  "/en/korea-shopping-tax-refund",
  "/en/calc/living-cost"
 ],
 "/en/korea-grand-sale-2027": [
  "/en/korea-shopping-tax-refund",
  "/en/calc/living-cost"
 ]
}
```

- **적용**: Klook AREX는 이미 /en/korea-transport·en/start-korea에서 쓰는 승인 링크 규격 그대로(같은 aid=148742, aff_label1만 incheon-klook-…). CTA는 페이지에 이미 있는 mp-cta 패턴(배지 → 링크 → 안내)으로 넣고, ③ 상단 #artDisclosure 교체를 같은 배포에서 반드시 함께 한다(P0-05 ④와 동일 문장 — P0-05를 먼저 적용했으면 중복 교체는 생략). ③에는 incheon ko/en 본문 art-cautions의 '제휴 링크 없음' 문장 2개 교체(R-19)도 포함되며 P0-05 ④의 부분집합이다 — 상단만 바꾸고 본문을 두면 페이지 안에서 고지가 서로 반대말이 된다. 국문 CTA는 '온라인 할인가 보기' 대신 중립 표현 '클룩에서 AREX 직통열차 온라인 요금 보기'를 쓴다(할인·가격 비교 주장 없음). 기존 라이브 /korea-transport·/start-korea의 같은 국문 CTA 라벨도 다음 카피 정리에서 '온라인 요금 보기'로 맞추면 일관된다(별건). 나머지 3종은 승인 쇼핑 제휴사가 생기기 전까지 제휴 링크를 넣지 않는다(현재 문구 'no affiliate links at present' 유지).
- **검증**: `curl -s https://dpick.net/en/incheon-airport-to-seoul | grep -c 'affiliate.klook.com'  # 1` / `curl -s https://dpick.net/en/incheon-airport-to-seoul | grep -c 'aff_label1=dpick-incheon-klook-arex-en'  # 1` / `curl -s https://dpick.net/incheon-airport-to-seoul | grep -c '온라인 할인가'  # 0` / `# (R-19) 상단 고지(#artDisclosure)만 스코프로 확인 — 교체 전 실측: incheon ko 1 / en 2줄(상단+본문)` / `for u in /incheon-airport-to-seoul /en/incheon-airport-to-seoul; do curl -s https://dpick.net$u | grep -oE 'id="artDisclosure"[^<]*' | grep -c '포함되어 있지 않습니다|no affiliate marketing links'; done  # 각 0 (③ 교체 후)` / `# (R-19) 본문 art-cautions의 '제휴 링크 없음' 문장 2개 교체 확인` / `for u in /incheon-airport-to-seoul /en/incheon-airport-to-seoul; do curl -s https://dpick.net$u | grep -oE '제휴 마케팅 링크가 없으며|has no affiliate marketing links and does not make bookings' | wc -l; done  # 각 0 (③ 교체 후)` / `# 고지 문단·배지가 링크보다 앞(index 비교)`
- **수용 기준**: incheon ko/en 각각 제휴 링크 1(main a[rel~=sponsored]) · rel=sponsored · 배지·고지가 링크 앞 · 200 · incheon ko/en #artDisclosure '포함되어 있지 않습니다/no affiliate marketing links' 0건 · 본문 art-cautions '제휴 링크 없음' 문장 0건(R-19) · 다른 가이드의 제휴 링크 수 변동 0.
- **정책 체크**: 표시광고법: 링크 앞 '제휴 링크' 배지 + 상단 #artDisclosure 확정형 고지(수수료 제공받음) · 추적 파라미터는 파트너 공식 링크(aff_label1)만 · 자체 추적 도입 없음 · '최저…'·'할인' 가격 주장 0 — 중립 표현('온라인 요금 보기')만 사용
- **연관 항목**: P0-05, P1-02

---

### P1-06 · /calc 허브: 계산기 카드 26+40 이후에 초대 랜딩·가이드·제휴 CTA 0 — 광고 슬롯은 하단 1개뿐 (P1 · open)

- **분류**: hub / internal-link
- **대상**: `/calc`, `/en/calc`
- **영향 파일**: /calc 정적 허브 템플릿(calc-hub-guide 아래)
- **실측 증거**: `{"calcHubCards": 68, "adSlots": 1, "inviteLinks": 0, "guideLinks": 0, "enCalcHubCanonical": "https://dpick.net/calc"}`

**진단**

라이브 실측: /calc 는 계산기 카드 26개 + 'English calculators' 40개 + 안내 카드 2개(calc-hub-guide) + articleAdSlot 1개(최하단) 구조. 본문 내 /pickle 링크 0, /esim-korea 등 가이드 링크 0(living-cost 등 일부만), 제휴 CTA 0. English 계산기 카드 40개는 /en/calc/*로 연결. /en/calc는 canonical이 /calc이고 제목·본문이 국문 HTML(클라이언트 번역 의존).

**before (라이브 현재)**

1. /calc 허브 — calc-hub-guide 섹션 뒤에 곧바로 하단 광고·art-foot

```html
  <section class="calc-hub-guide" aria-label="계산기 활용 안내">
    <div class="calc-seo-card"><strong>2026·2027 최신 기준</strong>…</div>
    <div class="calc-seo-card"><strong>입력 즉시 계산</strong>…</div>
  </section>
  <p class="calc-page-note">모든 계산 결과는…</p>
```

**after (적용안 — 복붙)**

1. calc-hub-guide 뒤에 '함께 보면 좋은 것' 블록 — 가이드 3개 + 초대 카드(대가성 고지: '제휴 링크' 배지 + 13px 본문 색 문장 + 디픽넷 명시, 링크 앞·경로만)

```html
  <section class="calc-seo-sec" aria-label="함께 보면 좋은 것">
    <h2><svg aria-hidden="true"><use href="#i-compass"/></svg>계산 뒤에 이어 보면 좋은 것</h2>
    <div class="calc-seo-chips">
      <a class="calc-seo-chip" href="/calc/living-cost"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>한국 한 달 생활비 가이드</a>
      <a class="calc-seo-chip" href="/korea-grand-sale-2027"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>2027 코리아그랜드세일</a>
      <a class="calc-seo-chip" href="/esim-korea"><svg aria-hidden="true"><use href="#i-arrow-right"/></svg>한국 eSIM 비교</a>
    </div>
    <p style="margin:10px 0 6px;font-size:13px;line-height:1.55;color:inherit"><span style="display:inline-block;margin-right:6px;padding:1px 8px;border-radius:999px;font-size:12px;font-weight:700;line-height:1.6;background:#eef2ff;color:#3730a3">제휴 링크</span>링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다.</p>
    <div class="calc-seo-chips"><a class="calc-seo-chip" href="/pickle/fcn9p2ht3qdn"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>피클 초대 카드 보기</a></div>
  </section>
```

- **적용**: 허브 생성기에 블록 1개 추가. /en/calc는 canonical·제목 이슈가 별도(SEO 패치 소관) — 여기서는 블록만 동일 적용(영문판 문구는 /en/ 경로).
- **검증**: `curl -s https://dpick.net/calc | grep -c '/pickle/fcn9p2ht3qdn'  # 1` / `curl -s https://dpick.net/calc | grep -c '계산 뒤에 이어 보면 좋은 것'  # 1`
- **수용 기준**: /calc 1블록 추가 · 링크 200 · 카드 그리드 변동 0.
- **정책 체크**: 초대 고지('제휴 링크' 배지 + 13px 본문 색 문장) 링크 앞 배치 · 코드 문자열 없음 · 내부 링크만(제휴 아님) · '최저…' 표현 0
- **연관 항목**: P0-05, P1-01

---

### P1-07 · /festival(19편)·/recipe(16편) 허브 — 광고 슬롯 0·계산기 연결 0·모네타이징 블록 0 (P1 · open)

- **분류**: hub / ad-slot
- **대상**: `/festival`, `/recipe`
- **영향 파일**: /festival·/recipe 정적 허브 템플릿
- **실측 증거**: `{"festival": {"articles": 19, "adSlots": 0, "calcLinks": 0}, "recipe": {"articles": 16, "adSlots": 0, "calcLinks": 0}}`

**진단**

라이브 실측: 두 허브는 article.js를 로드하지만 articleAdSlot 마크업이 없어 광고 0(승인 후에도 0). 본문 링크는 각 글 카드 + /original 뿐이고 계산기·가이드 링크 0. /festival에는 D-day 계산기(/calc/dday)·주제 맞는 공휴일 글, /recipe에는 단위가격 계산기(/calc/unit-price)가 맞는데 연결이 없다. dp-game-banner.js(놀이터 배너)만 하단에 있다.

**before (라이브 현재)**

1. 허브 본문 끝(카드 그리드 뒤) 구조 — 두 허브 공통

```html
…</ul> 또는 카드 그리드 뒤 바로 footer(articleAdSlot 없음)
```

**after (적용안 — 복붙)**

1. /festival — 카드 목록 뒤(.art-foot 앞)에 계산기+가이드 블록(인라인 스타일)과 광고 슬롯 추가. festival·recipe에는 calc-seo-chip(s) 스타일이 없어 인라인 스타일을 직접 준다

```html
<section aria-label="축제 일정 세기" style="margin:22px 0 4px">
  <h2 style="font-size:15px;font-weight:800;margin:0 0 8px;color:inherit">축제 일정 세기</h2>
  <div style="display:flex;flex-wrap:wrap;gap:8px">
    <a href="/calc/dday" style="display:inline-flex;align-items:center;gap:5px;padding:8px 13px;border:1px solid var(--border,#d7dce5);border-radius:999px;font-size:12.5px;font-weight:700;color:inherit;text-decoration:none">D-day·기념일 계산기</a>
    <a href="/articles/dpick-original-20261227-2027-holidays-annual-leave" style="display:inline-flex;align-items:center;gap:5px;padding:8px 13px;border:1px solid var(--border,#d7dce5);border-radius:999px;font-size:12.5px;font-weight:700;color:inherit;text-decoration:none">2027 공휴일·연차 달력</a>
  </div>
</section>
<hr class="deal-modal-divider" />
<div class="deal-modal-ad art-ad">
  <div class="ad-slot art-adslot" id="articleAdSlot" data-ad-slot="article" data-ad-client="ca-pub-5722243248301893"><span class="ad-label">Sponsored</span></div>
</div>
```

2. /recipe — 같은 위치에 단위가격 계산기·생활비 가이드(인라인 스타일) + 광고 슬롯

```html
<section aria-label="장보기 가격 비교" style="margin:22px 0 4px">
  <h2 style="font-size:15px;font-weight:800;margin:0 0 8px;color:inherit">장보기 가격 비교</h2>
  <div style="display:flex;flex-wrap:wrap;gap:8px">
    <a href="/calc/unit-price" style="display:inline-flex;align-items:center;gap:5px;padding:8px 13px;border:1px solid var(--border,#d7dce5);border-radius:999px;font-size:12.5px;font-weight:700;color:inherit;text-decoration:none">단위가격·묶음할인 계산기</a>
    <a href="/calc/living-cost" style="display:inline-flex;align-items:center;gap:5px;padding:8px 13px;border:1px solid var(--border,#d7dce5);border-radius:999px;font-size:12.5px;font-weight:700;color:inherit;text-decoration:none">한 달 생활비 계산기</a>
  </div>
</section>
<hr class="deal-modal-divider" />
<div class="deal-modal-ad art-ad">
  <div class="ad-slot art-adslot" id="articleAdSlot" data-ad-slot="article" data-ad-client="ca-pub-5722243248301893"><span class="ad-label">Sponsored</span></div>
</div>
```

- **적용**: 두 허브 템플릿(이미 article.js 로드)에 블록+슬롯 마크업 추가. /festival·/recipe에는 calc-seo-sec/calc-seo-chip(s) 스타일이 정의돼 있지 않아(인라인 스타일 0, app.css엔 .calc-seo-sec만, money.css 미로드) 링크·제목에 인라인 스타일을 직접 준다. article.js의 initAdSlot이 #articleAdSlot을 찾아 승인 후 렌더한다.
- **검증**: `curl -s https://dpick.net/festival | grep -c 'id="articleAdSlot"'  # 1` / `curl -s https://dpick.net/recipe | grep -c 'id="articleAdSlot"'  # 1` / `curl -s https://dpick.net/festival | grep -c '/calc/dday'  # 1`
- **수용 기준**: 두 허브 각각 슬롯 1·연결 2링크(스타일 적용 확인)·200·카드 레이아웃 유지.
- **정책 체크**: 광고 라벨 유지 · 클릭 유도 0 · 내부 링크만
- **연관 항목**: P0-01, P1-06

---

### P1-08 · 초대 코드 문자열 직접 노출 규칙 위반 2편(라이브) — 제목·요약·본문에 코드가 그대로 보인다 (P1 · open)

- **분류**: invite-code / compliance
- **대상**: `/articles/dpick-original-20261222-pickle-invite-2`, `/articles/dpick-original-20261220-pickle-invite`
- **영향 파일**: data/articles.json 해당 2편(title·summary·metaDescription·points·body·actionLink.label/note)
- **실측 증거**: `{"visibleCodeCount": {"dpick-original-20261222-pickle-invite-2": 12, "dpick-original-20261220-pickle-invite": 2, "dpick-original-20261225-pickle-assistant-usage-guide": 0}, "landingsVisibleCode": 0}`

**진단**

12-23 규칙(코드는 링크 버튼 주소에만, 본문 노출 금지)은 초대 랜딩 3종·/pickle 허브에서 0건 준수(라이브 랜딩 3종 <main> 텍스트 대문자 코드 0 확인). 그러나 라이브 기사 2편은 본문 텍스트에 코드 문자열이 그대로 보인다: dpick-original-20261222-pickle-invite-2 → <main> 가시 텍스트 12회 + <title>·요약·metaDescription·points·actionLink.label; dpick-original-20261220-pickle-invite → 2회(note·본문 문장). 12-25 이후 기사 2편은 0건(링크 URL에만).

**before (라이브 현재)**

1. 해당 기사 title/summary/points/body 문장 예 (코드 문자열 제거 대상)

```text
… AI 비서 피클 … (초대 코드 ████████) …
… 초대 코드 ████████ 링크로 가입하면 양쪽 모두 전체 초기화 티켓 …
… 초대 링크(https://pickle.com/i/████████, 초대 코드 ████████) — …
```

**after (적용안 — 복붙)**

1. 코드 문자열을 뺀 문장으로 치환(링크는 actionLink.url 버튼에만 유지, 라벨에도 코드 금지)

```text
… AI 비서 피클 실사용 입문 가이드 — 처음 설정·활용 팁과 자주 묻는 질문 12
… 초대 링크 버튼으로 가입하면 양쪽 모두 전체 초기화 티켓 …
… 아래 초대장 버튼의 링크로 친구가 가입을 마치면 …
```

- **적용**: 해당 2편의 title·summary·metaDescription·points·body·actionLink.label·actionLink.note에서 코드 문자열을 지우고 '초대 링크 버튼'으로 표현. actionLink.url(버튼 href)은 그대로 두고, subUrl은 /pickle/wnf8f434xm4n 랜딩으로. 배포 후 URL 슬러그·색인은 유지(제목만 변경).
- **검증**: `curl -s https://dpick.net/articles/dpick-original-20261222-pickle-invite-2 | grep -o '<title>[^<]*' | grep -cE '[A-Z0-9]{12}'  # 0 (대문자 12자리 코드 패턴 0)` / `# <main> 가시 텍스트에서도 대문자 12자리 코드 패턴 0회 확인`
- **수용 기준**: 두 기사 본문 텍스트·제목·메타에 코드 문자열 0 · 버튼 링크 정상(200 랜딩) · 검색 색인 유지.
- **정책 체크**: 코드 노출 0 규칙(12-23) 준수 · 제휴 고지('초대 링크로 가입 시 양쪽 티켓') 유지
- **연관 항목**: P0-05

---

### P2-01 · 2027 새해 핵심 생활 가이드 3편(스테이징 데이터만 존재, 라이브 404) — 발행 후 양방향 링크·계산기 착지 점검 (P2 · info)

- **분류**: new-year-guides / staged
- **대상**: `/articles/dpick-original-20270101-yearend-simplified-checklist-2026`, `/articles/dpick-original-20270101-unemployment-benefit-guide-2027`, `/articles/dpick-original-20270101-seollal-train-ticket-guide-2027`
- **영향 파일**: data/dpick-newyear-guides-20270101.json (dpick-assets 스테이징 커밋 7b342d07) / 발행 후 계산기 결과 블록 링크(P0-02)
- **실측 증거**: `{"liveStatus": 404, "stagedCount": 3, "actionLink": ["/calc/year-end-refund", "/calc/unemployment", "/calc/dday"], "relatedCalculator": [["year-end-refund", "living-cost"], ["unemployment", "severance"], ["dday", "annual-leave"]]}`

**진단**

3편은 dpick-assets main(data/dpick-newyear-guides-20270101.json, count 3)에만 있고 라이브는 404다. 각 글의 actionLink는 계산기로 연결(①/calc/year-end-refund ②/calc/unemployment ③/calc/dday), relatedCalculator는 ① year-end-refund·living-cost ② unemployment·severance ③ dday·annual-leave. 문제: ③의 두 계산기(dday·annual-leave)는 레거시 템플릿(광고 슬롯·관련 글 0, P0-01 대상). 본문 내 내부 링크 0(반대 방향: 계산기→가이드 링크 없음). 각 글 disclosure에 '제휴 링크 미포함' 명시.

**after (적용안 — 복붙)**

1. 발행 후: P0-02 CALC_NEXT에 3편 역방향 링크 추가(예: dday·year-end-refund·unemployment 항목에 각 가이드 링크)

```json
{
 "dday": "/articles/dpick-original-20270101-seollal-train-ticket-guide-2027",
 "year-end-refund": "/articles/dpick-original-20270101-yearend-simplified-checklist-2026",
 "unemployment": "/articles/dpick-original-20270101-unemployment-benefit-guide-2027"
}
```

- **적용**: 발행(운영자 병합) 후: 1) 3편 200 확인 2) P0-01(dday·annual-leave 슬롯) 선행 확인 3) CALC_NEXT에 역링크 추가. 발행 전에는 아무것도 하지 않는다.
- **검증**: `for u in the 3 ids: curl -so /dev/null -w '%{http_code}' https://dpick.net/articles/$id  # 200` / `# 각 글의 actionLink 계산기 링크 클릭 → 200`
- **수용 기준**: 발행 후 3편 200 · guide→calc 링크 3/3 200 · calc→guide 역링크 3/3.
- **정책 체크**: 가이드·계산기 모두 '제휴 링크 없음' 고지 유지 · 코드 문자열 0
- **연관 항목**: P0-01, P0-02

---

### P2-02 · SPA 허브(/original·/gov·/deals·/ranking·홈)는 기사형 광고 슬롯이 없다 — feed/modal 슬롯(app.js)만 존재, 허브 FAQ 스펙과 함께 per-route SSR 필요 (P2 · info)

- **분류**: hub / SPA
- **대상**: `/`, `/original`, `/gov`, `/deals`, `/ranking`
- **영향 파일**: assets/js/app.js (adSlotHtml=slots.feed·dealModalAdSlotHtml=slots.modal) / 허브 SPA 셸
- **실측 증거**: `{"adSlotsInShell": 0, "appJsSlots": ["feed", "modal", "calculator"]}`

**진단**

라이브 정적 HTML 실측: 5개 경로 모두 articleAdSlot 0(공통 SPA 셸). app.js에는 feed(10개 글마다 1개)·modal 슬롯이 있고 승인 전에는 쿠팡 파트너스 배너 + 고지가 대신 뜬다(코드 확인). 즉 이 표면은 승인 후 slots.feed/modal을 채우면 자동으로 광고가 붙는 구조이고, 지금은 '기사형 슬롯'만 없는 상태. 허브 요약 블록·FAQ는 data/dpick-hub-faq-jsonld-pack-20270101.json에서 스테이징됨(SSR 필요).

- **적용**: 추가 작업 없음(현행 유지). 허브 FAQ pack 적용 시 같은 SSR 지점에 허브용 '관련 계산기·가이드' 링크 블록을 함께 배치하는 것을 권장(별도 지시 시).
- **검증**: `승인 후 /deals에서 .ad-slot( data-ad-slot="feed" ) 렌더 확인.`
- **수용 기준**: 정보 항목 — 조치 불요.
- **정책 체크**: 기존 쿠팡 대가성 고지 유지
- **연관 항목**: P0-03

---

### P2-03 · /en/ 홈·/en/korean-name-generator·초대 랜딩·/muse 등: 광고 슬롯 0 (랜딩·도구 페이지는 광고 없음 유지 권장) (P2 · info)

- **분류**: ad-slot / info
- **대상**: `/en/`, `/en/korean-name-generator`, `/pickle`, `/muse`
- **영향 파일**: -
- **실측 증거**: `{"enHome": {"adSlots": 0}, "koreanNameGenerator": {"adSlots": 0}, "pickleLandings": {"adsenseScript": false}, "muse": {"http": 200}}`

**진단**

실측: /en/ 홈(SPA 셸, articleAdSlot 0), /en/korean-name-generator(ad 0·article.js 없음), 초대 랜딩 4종은 AdSense 스크립트 자체 미로드, /muse 200 확인(광고 슬롯 0). 랜딩에 광고를 넣지 않는 것은 초대 전환·정책상 타당(현행 유지). /en/korean-name-generator는 도구 페이지로 광고 슬롯이 없으나 우선순위 낮음.

- **적용**: 조치 없음 — 랜딩·초대 페이지는 광고 없음 유지. /en/korean-name-generator는 트래픽 확인 후 후속 검토.
- **검증**: —
- **수용 기준**: 정보 항목 — 조치 불요.
- **정책 체크**: 초대 랜딩 광고 0 유지(정책·전환 모두 유리)

---

### P2-04 · korea-travel-insurance(ko·en)는 제휴 링크 0(의도된 상태) — SafetyWing·EKTA 등 제휴 승인 전까지 유지, 승인 시 교체 지점만 정리 (P2 · info)

- **분류**: affiliate / dependency
- **대상**: `/korea-travel-insurance`, `/en/korea-travel-insurance`
- **영향 파일**: korea-travel-insurance 템플릿(2개 링크의 data-placement=insure-safetywing·insure-ekta)
- **실측 증거**: `{"affAnchors": "본문 a[rel~=sponsored] 0(전체 문서 2 = 드로어 초대 링크 2)", "dataPlacement": ["insure-safetywing", "insure-ekta", "insure-nhis"], "bodyStatements": {"ko": {"origPoints": "이 페이지에는 현재 제휴 링크가 없습니다. 제휴 승인 전까지 각 보험사 공식 링크로만 연결하며, …", "artCautions": "이 페이지에는 현재 제휴 링크가 없습니다. 제휴 링크가 생기면 제휴 수수료 수취 사실을 확정형으로 고지합니다."}, "en": {"origPoints": "This page has no affiliate links at present and links only to each insurer's official page until partner approval. …", "artCautions": "This page has no affiliate links at present. If affiliate links are added later, the commission arrangement will be disclosed in definitive terms."}, "fix": "P0-05 ④(R-19)에서 새 문장으로 교체 — 보험 제휴 링크 0은 그대로(각 보험사 공식 링크만), 초대 링크(제휴 링크)만 포함 문장으로."}}`

**진단**

실측: 두 페이지에 '이 페이지에는 현재 제휴 링크가 없습니다 / This page has no affiliate links at present' 문구가 있고, SafetyWing·EKTA·NHIS 링크는 rel=sponsored 없이 공식 페이지 링크(data-placement=insure-safetywing·insure-ekta·insure-nhis, data-outbound)로만 연결된다. 보험 제휴 파트너 미승인 상태이므로 보험 제휴 링크는 현행 유지가 맞다. 단 P0-05가 이 2페이지에 피클 초대(WNF8) aside를 넣으므로 같은 배포에서 #artDisclosure 문구를 P0-05 ④(제휴·초대 링크 포함)로 교체하고, 본문의 '제휴 링크 없음' 문장 2곳(div.orig-points 1 + section.art-cautions 1, ko/en 각각)도 P0-05 ④의 교체 문장으로 바꿔야 한다(R-19) — 보험 제휴 링크 0과 초대 링크 1은 별개다. 보험 제휴 승인 시: 링크 rel=sponsored + data-aff + 고지 문장(링크 앞)으로 바꾼다.

- **적용**: 보험 제휴 링크는 승인 전까지 현행 유지. P0-05 적용 시 이 페이지의 #artDisclosure는 P0-05 ④ 문구로 함께 교체(필수). 본문 '제휴 링크 없음' 문장 2곳(ko/en 각각 — div.orig-points 1·section.art-cautions 1)도 P0-05 ④에서 함께 교체(필수). 보험 제휴 승인 알림 시 P1-05와 같은 규격으로 링크 속성·고지만 교체.
- **검증**: —
- **수용 기준**: 정보 항목 — 조치 불요.
- **정책 체크**: 승인 전 보험 제휴 링크 무표시 유지(잘못된 대가성 고지 0) · P0-05 초대 링크 추가 시 #artDisclosure + 본문 '제휴 링크 없음' 문장 2곳을 함께 교체(자기모순 고지 0)
- **연관 항목**: P1-05

---

### P2-05 · /calc/living-cost·/th/calc/living-cost 광고·제휴 상태 점검 PASS — 제휴 링크 고지 앞 배치·rel=sponsored 확인(변경 없음) (P2 · info)

- **분류**: affiliate / pass
- **대상**: `/calc/living-cost`, `/th/calc/living-cost`, `/en/calc/living-cost`
- **영향 파일**: -
- **실측 증거**: `{"ko": {"adSlots": 1, "aff": 1, "disclosureBeforeLink": true}, "th": {"adSlots": 1, "aff": 1}, "en": {"http": 200, "bytes": 109908}, "articlesJsonLive": 448}`

**진단**

실측: ko/th living-cost는 articleAdSlot 1 + 관련 가이드 4 + 제휴 링크 1(Airalo·tp.media, rel=sponsored, data-aff) + 안내 링크 2(한패스·E9pay 공식, 제휴 아님). 제휴 고지('이 페이지에는 제휴 마케팅 링크가 포함되어 있으며…')가 링크보다 앞에 있고 '제휴 링크' 라벨도 앞에 노출. 금지 표현 0. 변경 없음. en 버전(/en/calc/living-cost)은 200(109,908 B) 확인 — 같은 3항목은 다음 점검 때 대조. 참고: 라이브 articles.json은 448편(스냅샷 447편 + 2027-01-01 08:52 KST 신규 1편 — 스냅샷 이후 정상 증가).

- **적용**: 조치 없음 — 참고 기록. en/living-cost는 다음 점검 때 같은 3항목(슬롯·제휴·고지 앞)만 확인.
- **검증**: —
- **수용 기준**: 정보 항목 — 변경 없음.
- **정책 체크**: 현행 고지·라벨 규격 준수 확인
- **연관 항목**: P1-04

---

### P2-06 · 정적 계산기 페이지에는 '결과 복사·공유·저장해 비교' 도구가 없다 — SPA 모달에는 있는데 정적 페이지만 빠짐 (P2 · open)

- **분류**: engagement / retention
- **대상**: `/calc/salary`, `/calc/esim-data`
- **영향 파일**: 계산기 공통 템플릿(calc-result-tools)
- **실측 증거**: `{"staticResultTools": "label only (buttons 0)", "spaModalTools": ["결과 복사", "공유", "결과 저장해 비교하기", "계산 결과 링크 복사"]}`

**진단**

브라우저 렌더 DOM 실측: /calc/salary의 .calc-result-tools 안에는 라벨(계산 결과)만 있고 버튼이 없다. app.js의 SPA 모달 openCalc에는 결과 복사·공유·결과 저장해 비교하기·링크 복사 버튼이 있다(소스 확인). 정적 페이지에 재방문·체류 유인(저장·여러 입력 비교)이 부족하다.

**before (라이브 현재)**

1. 정적 계산기 .calc-result-tools (실측)

```html
<div class="calc-result-tools"><span class="calc-result-tools-label"><svg aria-hidden="true"><use href="#i-sparkles"/></svg>계산 결과</span></div>
```

- **적용**: 선택 항목 — P0~P1 안정화 후 도입. 우선 '결과 복사·링크 복사'(외부 라이브러리 없이 구현 가능) 2개만.
- **검증**: —
- **수용 기준**: 선택 항목 — 후속.
- **정책 체크**: 광고 오인 버튼 금지(툴 버튼은 광고 영역 밖 유지)
- **연관 항목**: P0-02

---

### P2-07 · 계산 결과 비교표 — 표준 계산기 15종 결과 안에는 <table> 1~2개(비교표), 남은 계산기(레거시 8·mp계산기 2 등)는 결과 비교표 없음 (P2 · info)

- **분류**: comparison-table
- **대상**: `/calc/salary`, `/calc/cartax`, `/calc/rent-conversion`
- **영향 파일**: 계산기 결과 템플릿(레거시·mp계산기)
- **실측 증거**: `{"calcResultsWithTable": 15, "legacyResultTables": 0}`

**진단**

calculators.js 결과 렌더 안 <table> 보유 15종(deposit·minwage·salary·averaging·compound·loan·acqtax·isa·card·severance·pension-credit·unemployment·cartax(2)·esim-data·parental-leave(2)). 레거시 8종은 inline calc-engine이 표를 생성하지 않고(결과 박스 카드형), mp계산기 2종(unit-price·year-end-refund)은 별도 JS라 이번 스캔 범위 밖. 모든 계산기 본문에는 '입력 항목' 표 1개는 있음. 레거시 결과에 비교표가 없어 '숫자만 보여주고 끝'이 되는 약점.

- **적용**: P0-01 템플릿 통일 이후, 레거시 8종 중 우선 4종(rent-conversion·gift-tax·electricity·annual-leave) 결과에 2~3개 비교행 표(가정별 결과)를 추가 후보로 둔다 — 별도 지시 시 착수(수치는 기존 공식 그대로).
- **검증**: —
- **수용 기준**: 정보 항목 — 후속 후보.
- **정책 체크**: 수치·공식은 현행 그대로, '최저…' 표현 금지
- **연관 항목**: P0-01

---

## 4. 계산기 26종 결과 하단 "다음 단계" 매핑 (P0-02 calc-next.js / P0-01 레거시 공용)

| 계산기 | 초대 카드 | 링크 1 | 링크 2 | 링크 3 |
|---|---|---|---|---|
| `salary` | O (`/pickle/fcn9p2ht3qdn`) | [연말정산 환급액 계산기](/calc/year-end-refund) | [연말정산 카드 공제 계산기](/calc/card) | [연말~새해 절약 체크리스트](/articles/dpick-original-20261220-year-end-checklist) |
| `minwage` | O (`/pickle/fcn9p2ht3qdn`) | [연봉 실수령액 계산기](/calc/salary) | [퇴직금 계산기](/calc/severance) | [2027 최저임금 10,700원 정리](/articles/dpick-mag-20261225-0700-2027-minimum-wage-10700) |
| `unemployment` | O (`/pickle/fcn9p2ht3qdn`) | [퇴직금 계산기](/calc/severance) | [연차수당 계산기](/calc/annual-leave) | [2027 실업급여 하한·상한](/articles/dpick-jan2027-15-unemployment-benefit-2027-rates) |
| `severance` | O (`/pickle/fcn9p2ht3qdn`) | [실업급여 모의계산기](/calc/unemployment) | [연차수당 계산기](/calc/annual-leave) | [퇴직금 IRP 절세법](/articles/dpick-finance-tips-20261220-04-severance-irp) |
| `rent-conversion` | O (`/pickle/fcn9p2ht3qdn`) | [한 달 생활비 계산기](/calc/living-cost) | [대출 월 상환액 계산기](/calc/loan) | [2027년 1월 이사 체크리스트](/articles/dpick-jan2027-10-moving-checklist-2027) |
| `year-end-refund` | O (`/pickle/fcn9p2ht3qdn`) | [연말정산 카드 공제 계산기](/calc/card) | [연금저축·IRP 세액공제 계산기](/calc/pension-credit) | [연말정산 간소화 1월 15일 개통](/articles/dpick-jan2027-01-yearend-simplified-0115) |
| `dday` | O (`/pickle/fcn9p2ht3qdn`) | [연차수당 계산기](/calc/annual-leave) | [육아휴직 급여 계산기](/calc/parental-leave) | [2027 공휴일·연차 달력](/articles/dpick-original-20261227-2027-holidays-annual-leave) |
| `annual-leave` | — | [최저시급·주휴수당 계산기](/calc/minwage) | [퇴직금 계산기](/calc/severance) | [2027 공휴일·연차 달력](/articles/dpick-original-20261227-2027-holidays-annual-leave) |
| `electricity` | — | [한 달 생활비 계산기](/calc/living-cost) | [자동차세 연납 계산기](/calc/cartax) | [겨울 전기요금 고지서 읽는 법](/articles/dpick-original-20261227-winter-electricity-bill-calculator) |
| `gift-tax` | — | [주택 취득세 계산기](/calc/acqtax) | [주택청약 가점 계산기](/calc/housing-score) | [자동차세 연납 계산기](/calc/cartax) |
| `medical-bill` | — | [연말정산 환급액 계산기](/calc/year-end-refund) | [육아휴직 급여 계산기](/calc/parental-leave) | [2027 병원비 달라지는 점](/articles/dpick-mag-20261224-1000-2027-hospital-bill-changes) |
| `acqtax` | — | [증여세 계산기](/calc/gift-tax) | [주택청약 가점 계산기](/calc/housing-score) | [생애최초·신혼부부 취득세 감면](/articles/dpick-finance-tips-20261220-05-acqtax-first-home-newlywed) |
| `housing-score` | — | [주택 취득세 계산기](/calc/acqtax) | [대출 월 상환액 계산기](/calc/loan) | [청년주택드림청약통장 비교](/articles/dpick-batch-20261226-02-01-youth-savings-compare) |
| `customs-duty` | — | [단위가격·묶음할인 계산기](/calc/unit-price) | [여행 eSIM 데이터 추천기](/calc/esim-data) | [2027 해외직구 통관 변경](/articles/dpick-mag-20270122-1300-customs-ecommerce-clearance-2027-one-time-code) |
| `unit-price` | — | [한 달 생활비 계산기](/calc/living-cost) | [해외직구 관부가세 계산기](/calc/customs-duty) | [1월 제철 과일·채소 시세](/articles/dpick-jan2027-14-january-seasonal-produce-prices) |
| `averaging` | — | [월배당·복리 시뮬레이터](/calc/compound) | [ISA 절세 비교 계산기](/calc/isa) | [파킹통장·CMA·ISA 비교](/articles/dpick-original-20261225-parking-cma-isa-2027) |
| `compound` | — | [예·적금 이자 계산기](/calc/deposit) | [ISA 절세 비교 계산기](/calc/isa) | [파킹통장·CMA·ISA 비교](/articles/dpick-original-20261225-parking-cma-isa-2027) |
| `deposit` | — | [월배당·복리 시뮬레이터](/calc/compound) | [ISA 절세 비교 계산기](/calc/isa) | [파킹통장·CMA·ISA 비교](/articles/dpick-original-20261225-parking-cma-isa-2027) |
| `isa` | — | [연금저축·IRP 세액공제 계산기](/calc/pension-credit) | [예·적금 이자 계산기](/calc/deposit) | [생산적금융 ISA 2027](/articles/dpick-original-20261229-productive-finance-isa-2027) |
| `pension-credit` | — | [연말정산 환급액 계산기](/calc/year-end-refund) | [ISA 절세 비교 계산기](/calc/isa) | [생산적금융 ISA 2027](/articles/dpick-original-20261229-productive-finance-isa-2027) |
| `card` | — | [연말정산 환급액 계산기](/calc/year-end-refund) | [연봉 실수령액 계산기](/calc/salary) | [연말~새해 절약 체크리스트](/articles/dpick-original-20261220-year-end-checklist) |
| `cartax` | — | [전기요금 누진제 계산기](/calc/electricity) | [예·적금 이자 계산기](/calc/deposit) | [2027 자동차세 연납 절약](/articles/dpick-original-20261223-lunch-tip) |
| `parental-leave` | — | [D-day·기념일 계산기](/calc/dday) | [병원비·실손보험 계산기](/calc/medical-bill) | [연말정산 의료비·월세 공제](/articles/dpick-finance-tips-20261220-01-yearend-card-rent-medical) |
| `loan` | — | [전월세 전환율 계산기](/calc/rent-conversion) | [주택 취득세 계산기](/calc/acqtax) | [새해 대출 이자 줄이는 5가지](/articles/dpick-original-20261221-lunch-tip) |
| `esim-data` | — | 결과 안 기존 CTA 유지(Airalo·/esim-korea·/korea-transport) | — | — |
| `living-cost` | — | 가이드형 페이지(관련 가이드 4링크·제휴 1링크 유지) | — | — |

> 초대 카드 7종(초대 O)의 배달 경로: 표준 템플릿 5종(salary·minwage·unemployment·severance·year-end-refund)은 P0-02 `calc-next.js`, 레거시 2종(rent-conversion·dday)은 P0-01 ④⑤ 정적 블록(calc-next.js 미탑재).

## 5. 적용 가이드

- **순서**: P0 -> P1 -> P2 (order 1..20). P0 5개는 서로 독립적으로 적용 가능하나 P0-02와 P0-05의 계산기 초대 링크는 한 파일(calc-next.js)이므로 함께 배포한다.
- **사전 확인**: 각 항목의 before 스니펫이 현재 라이브/생성기와 일치하는지 먼저 확인한다. 다르면 그 항목만 건너뛰고 보고한다(이미 해소됐거나 다른 배포가 선행된 것).
- **결정 필요**: P0-03 — 영문/해외 방문자에게 애드센스 슬롯을 알리 블록과 함께 노출할지(권장) 결정 필요. 현행은 알리만 노출.
- **스테이징 전용**: liveTouched=false · manifestJsonTouched=false (이 문서는 dpick-assets `main` 스테이징 파일)

| 파일 | 항목 |
|---|---|
| 레거시 계산기 8종 템플릿 | P0-01, P1-01 |
| assets/js/calc-next.js (신규) + 계산기 공통 템플릿 | P0-02, P0-05 |
| assets/js/article.js · assets/css/app.css (글로벌 광고) | P0-03 |
| korea-grand-sale-2027 ko/en 템플릿 | P0-04 |
| 여행 가이드 5종 ko/en (<nav class="mp-related"> 뒤) | P0-05 |
| 계산기 '함께 보면 좋은 글' 목록 6종 | P1-01 |
| esim-korea·en/esim-korea 템플릿 | P1-02 |
| en/calc/* 40종 템플릿(6종 우선) | P1-03 |
| 계산기 결과 컬럼(calculator 슬롯) | P1-04 |
| incheon-airport-to-seoul ko/en 템플릿 | P1-05 |
| /calc 허브 템플릿 | P1-06 |
| /festival·/recipe 허브 템플릿 | P1-07 |
| data/articles.json 2편 | P1-08 |
| 여행 가이드 5종 ko/en의 #artDisclosure + 본문 '제휴 링크 없음' 문장(4페이지·6곳 교체, R-19) | P0-05, P1-05 |

**중복·선후 주의**

- P0-02의 calc-next 블록과 P0-01의 레거시 정적 블록은 같은 링크 집합(CALC_NEXT 해당 항목과 LEGACY_RELATED — 링크·라벨 8/8 동일, 순서는 7/8종에서 NEXT와 다름, R-22)을 쓰므로 라벨·문구를 통일한다. 레거시 8종에는 calc-next.js를 붙이지 않는다(중복 방지).
- P0-03(글로벌 광고 해제)은 P1-04(calculator 슬롯)와 별개 표면 — 둘 다 적용해도 페이지당 슬롯은 article+calculator 2개로 제한된다.
- data/dpick-hub-faq-jsonld-pack-20270101.json의 허브 SSR 작업과 P1-06/P1-07 허브 블록은 같은 SSR 지점을 쓰므로 함께 배치하면 편하다(충돌 없음).
- data/dpick-seo-ai-i18n-patch-20270101.json P1-05(/en/calc 허브 영어화)와 P1-03은 같은 파일(en/calc 허브)을 고치지만 링크 추가만 하므로 충돌 없음.
- P2-01(새해 가이드)은 발행 후에만 적용한다 — 지금 라이브 404.
- P0-01 ⑤(레거시 rent-conversion·dday 초대 카드)와 P0-02 calc-next.js(invite:true)는 같은 고지 문구·순서를 쓴다. 레거시 8종에는 calc-next.js를 붙이지 않으므로 두 레거시의 초대는 P0-01 ⑤가 유일한 배달 경로다(초대 7/7).
- P0-05 ④(4페이지)와 P1-05 ③(incheon ko/en 2페이지)은 같은 #artDisclosure 교체의 부분집합이다 — 상단 문장뿐 아니라 본문에 남은 '제휴 링크 없음' 문장(R-19)도 함께 교체한다(상단만 바꾸면 해당 페이지 안에서 고지가 서로 반대말이 된다). P0-05를 먼저 적용하면 P1-05 ③은 중복 교체를 생략한다.
- P1-04 calculator 슬롯은 고유 클래스 calc-adwrap만 사용한다 — .deal-modal-ad.art-ad/.art-ad 클래스를 붙이면 article.js dedupeAliArt()·initGlobalAds()와 충돌한다.

## 6. 규정·정책 가드레일 (0건 기준)

- **제휴 고지**: 제휴(초대 포함) 링크·배너는 고지 문장이 링크보다 먼저 나와야 한다(공정위 확정형 문구).
- **사이트 고지 문구**: 기존 라이브 문구 예: "이 페이지에는 제휴 마케팅 링크가 포함되어 있으며, 디픽넷은 독자가 해당 링크를 통해 구매를 완료할 경우 제휴 수수료를 제공받습니다." / 초대: '제휴 링크' 배지 + "링크로 가입(문자 인증까지) 완료하면 디픽넷(링크 주인)과 가입자 모두 전체 초기화 티켓 1장을 받습니다." — 고지 문단은 13px 본문 색 인라인 스타일(페이지 CSS 미정의 페이지에서도 동일하게 보이도록).
- **감사 결과**: 라이브 제휴 앵커를 셀렉터별로 재측정: main a[rel~="sponsored"] 기준 esim-korea 5·korea-transport 1·start-korea 2·korea-travel-insurance 0·incheon 0·living-cost 1·en articles 3편×3, 전체 문서 a[rel~="sponsored"] 기준(모든 페이지 공통 드로어 초대 링크 2개 포함) esim-korea 7·korea-transport 3·start-korea 4·korea-travel-insurance 2·incheon 2 — 모두 rel=sponsored·data-aff + 앞선 고지 확인. 스펙이 새로 넣는 제휴 링크는 P1-05 Klook AREX(incheon ko/en) 1건과 초대 경로 링크(P0-01·P0-02·P0-05)뿐이며 모두 고지(배지+문장)를 링크 앞에 둔다. incheon ko/en·korea-travel-insurance ko/en 4페이지는 기존 #artDisclosure("제휴 마케팅 링크가 포함되어 있지 않습니다")를 같은 배포에서 교체한다(P0-05 ④·P1-05 ③). 참고: 라이브 드로어 고지 p.dp-tl-inv-disc는 링크 뒤에 있음 — 기존 패턴도 링크 앞으로 정리 권장. [v1.2.0 재검수 반영] 4페이지 본문에 남아 있던 '제휴 링크 없음' 문장 6개(2027-01-01 14:15~14:19 KST 라이브 실측 — incheon ko/en 각 1: section.art-cautions 마지막 li, korea-travel-insurance ko/en 각 2: div.orig-points 마지막 li 1 + section.art-cautions 마지막 li 1)를 P0-05 ④·P1-05 ③의 교체 문장(초대/제휴 링크 포함, 보험 제휴는 승인 전까지 공식 링크만)으로 함께 바꾼다 — 상단 #artDisclosure만 바꾸면 페이지 안에서 고지가 서로 반대말이 된다.
- **고지 교체 대상 4페이지**: `/incheon-airport-to-seoul`, `/en/incheon-airport-to-seoul`, `/korea-travel-insurance`, `/en/korea-travel-insurance` — P0-05 ④(상단 4문장 + 본문 6문장) · P1-05 ③(상단 2문장 + 본문 2문장)에서 같은 배포로 교체
- **초대 고지 문구 메모(6페이지)**: 초대 링크만 새로 붙는 6페이지(esim-korea·korea-transport·start-korea ko/en)의 상단 #artDisclosure는 현행 '제휴 마케팅 링크가 포함되어 있으며 … 구매를 완료할 경우 제휴 수수료를 제공받습니다' 문구를 유지한다(R-24) — 거짓 문장이 아니고, 초대 링크에는 aside 안에 '제휴 링크' 배지 + 티켓 고지 문장이 링크 앞에 따로 있어 별도 고지된다. 4페이지 교체 문장('제휴·초대 링크')과 표현을 통일하려면 다음 배포에서 위 6페이지도 '제휴·초대 링크' 표현으로 맞춘다(선택 — 이 스펙에서는 문구 변경 없음).
- **가격 최상급 표현**: 모든 제안 문구에서 가격 최상급 표현을 쓰지 않는다. 판매처 가격은 "판매처에서 확인"·"공식 페이지에서 확인"만 쓴다.
- **애드센스 정책**
  - 클릭 유도: 0 — 광고를 누르라는 문구, 광고 영역을 가리키는 화살표·버튼 없음. calc-next 블록은 <a> 내부 링크(콘텐츠)이며 Sponsored 라벨·광고 스타일을 쓰지 않는다.
  - 광고 밀도: 기사·계산기 페이지 광고 슬롯 최대 2개(article 1 + calculator 1). feed/modal은 기존 feedEvery(10개 글마다 1개) 유지.
  - 오인 유도: 광고 박스를 결과 버튼·다운로드 버튼처럼 꾸미지 않는다. 애드센스 박스는 Sponsored 라벨 + 구분선(deal-modal-divider) 유지, calc-next 블록과 분리(다른 박스·다른 위치).
  - Auto ads: AdSense 스크립트는 전 페이지에 이미 로드(pagead2 googlesyndication, client ca-pub-5722243248301893). 슬롯 값은 승인 후 운영자가 입력.
- **초대 코드 규칙**: 초대 코드 문자열은 버튼/링크 URL에만 두고 본문·제목·요약에 표시하지 않는다. 경로 링크(/pickle/fcn9p2ht3qdn·/pickle/wnf8f434xm4n)만 사용. 라이브 랜딩 3종은 0건이나 오래된 기사 2편이 위반(P1-08).
- **개인정보**: 스펙 문서에 이메일·전화번호·개인정보 없음. 내부 인명·팀명·거주지명 없음(자동 스캔 0건).

## 7. 검증 결과

- 버전: `v1.2.0` · 수정 이력 25건(R-01~R-25) 전량 반영
- 최신 라운드 v1.2.0: 7건 (P0 0 · P1 1 · P2 0 · P3 6)
- 필수 필드: 20개 항목 점검 · 누락 0
- 우선순위 정렬: PASS
- 내부 링크 확인: 58개 중 HTTP 200 58개 · 비200 없음
- 초대 코드 문자열: 스펙 문서 대문자 코드 0건(경로 슬러그만 사용) · 라이브 랜딩 노출 0건 · 라이브 기사 2편 노출(위반, P1-08)
- 라이브 무변경: site/articles/manifest 수정 0

### 내부명·금지어·PII 스캔 (JSON+MD 전체 재스캔)

| 범주 | 토큰 수 | 적중 |
|---|---:|---:|
| 내부 인명·팀명 | 10 | 0 |
| 가격 최상급 | 6 | 0 |
| 거주지명 | 3 | 0 |
| 금지 언론사 | 0 | 0 |
| 이메일(PII) | 0 | 0 |
| 전화(PII) | 0 | 0 |

> 검사 토큰 문자열은 문서에 남기지 않는다. 내부 인명·팀명·거주지명·가격 최상급·PII 0건.

## 8. 출처 · 관련 스테이징 팩

**실측 출처**
- https://dpick.net/calc (허브 202 · 스냅샷 05:03 KST)
- https://dpick.net/calc/{salary,minwage,unemployment,severance,rent-conversion,living-cost,…} 26종 (2027-01-01 05:03~05:04 KST 스냅샷)
- https://dpick.net/en/calc/roth-ira-vs-401k 외 en/calc 40종 (05:04 KST)
- https://dpick.net/esim-korea · /korea-transport · /korea-travel-insurance · /start-korea · /incheon-airport-to-seoul · /korea-convenience-store-guide · /korea-shopping-tax-refund · /korea-grand-sale-2027 (ko·en)
- https://dpick.net/calc/living-cost · /th/calc/living-cost
- https://dpick.net/pickle · /pickle/fcn9p2ht3qdn · /pickle/wnf8f434xm4n · /pickle/fztwtr6bv69n · /en/pickle/wnf8f434xm4n · /en/pickle/fcn9p2ht3qdn
- https://dpick.net/assets/js/article.js?v=20261230a193
- https://dpick.net/assets/js/app.js?v=20261230a193
- https://dpick.net/assets/js/config.js?v=20261230a193
- https://dpick.net/assets/css/app.css?v=20261230a193
- https://dpick.net/assets/js/calculators.js?v=20261230a193
- https://dpick.net/assets/playground/dp-game-banner.js?v=20261230a193
- https://dpick.net/data/articles.json (447편, 05:10 KST)
- https://cdn.jsdelivr.net/gh/modu-kr/dpick-assets@main/data/dpick-newyear-guides-20270101.json (스테이징 3편)
- https://dpick.net/articles/dpick-original-20261222-pickle-invite-2 · dpick-original-20261220-pickle-invite · dpick-original-20261225-pickle-assistant-usage-guide (코드 노출 점검)
- https://dpick.net/calc/living-cost의 en 버전(/en/calc/living-cost) · /muse (2027-01-01 08:59~09:30 KST 교차검수 확인: 각 200)
- 독립 교차검수(2027-01-01 08:59~09:30 KST, 읽기 전용 공개 HTTP GET · 라이브·저장소 무변경)
- 독립 교차검수 재검수(2027-01-01 13:56~14:05 KST, 읽기 전용 공개 HTTP GET · 라이브·저장소 무변경) — R-19~R-25
- 2027-01-01 14:15~14:19 KST 라이브 재확인(공개 HTTP GET): /incheon-airport-to-seoul · /en/incheon-airport-to-seoul · /korea-travel-insurance · /en/korea-travel-insurance 본문 '제휴 링크 없음' 문장 6개 · /en/calc/paycheck-take-home mp-related 구조 · 링크 글 제목 h1 7/7

**관련 스테이징 팩**
- `data/dpick-seo-ai-i18n-patch-20270101.json (P1-05 /en/calc 허브, P1-11 허브 FAQ)`
- `data/dpick-hub-faq-jsonld-pack-20270101.json (허브 7곳 FAQ·요약)`
- `data/dpick-newyear-guides-20270101.json (새해 가이드 3편)`
- `data/dpick-adsense-eeat-max-spec-20261231.json`
- `data/dpick-adsense-final-polish-patch-20261231.json`

**가드레일**: 조회만 했다(브라우저 DOM 점검 2회 포함, 로그인·폼 제출·외부 제출 없음). 브라우저 세션은 종료했다. 이 문서에는 내부 인명·팀명, 거주지명, 가격 최상급 표현, 금지 언론사, PII가 없다. v1.1.0 수정은 독립 교차검수 18건 반영이며, 새로 넣은 대체 링크 7개의 HTTP 200만 공개 GET으로 재확인했다(그 외 라이브 재수집 없음). v1.2.0 수정은 독립 교차검수 재검수 7건(R-19~R-25) 반영이며, 라이브는 4페이지·en 계산기 1페이지·글 7편 공개 GET 재확인만 했다(쓰기 없음).
