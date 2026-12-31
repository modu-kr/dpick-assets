# 🇷🇺 dpick.net 러시아어 /ru/ 검색 확장 1차 팩 — 스테이징

- **packId**: `dpick-ru-expansion-pack1-20270101` · **schema**: `dpick-pack/ru-expansion-pack1-v1` · **version** 1.1.0
- **생성**: 2027-01-01 08:52 KST · **기준일**: 2027-01-01 · **상태**: staging-only
- **근거**: 다국어 SEO 실측 감사(tmpwork/dpick-i18n-seo-audit-20261231.md) P0-1(다국어 검색 확장) — 러시아어(/ru/) 검색 확장 1차 팩 스테이징(한국 여행·생활 고의도 검색 유입)
- **개정**: 교차 검수 수정요청 반영 개정 v1.1.0 (2027-01-01) — P2-1 livingCost.relatedCalcs의 그랜드세일 가이드를 relatedGuides(5)로 이동·relatedCalcs 비움 · P2-2 /ru/esim-korea SKT Royal Palace Pass의 이미 지난 만료일 문구를 공식 페이지 확인 안내로 중립화 · P2-3 livingCost.cautions[5] 편집용 게이트 문구 삭제(cautions 6→5, corridorNote에만 유지) · P3-1 그랜드세일 1330 응대 안내를 러시아어 독자 기준(KTO 고객서비스 이행표준: 24시간·전화 8개 언어·채팅 4개 언어, 러시아어 등은 전화 08:00–19:00)으로 교체 · P3-2 그랜드세일 출처 7건 checkedAtKst를 “YYYY-MM-DD HH:MM KST” 형식으로 통일(7건 URL 2027-01-01 08:50 KST 재확인 HTTP 200) · P3-3 livingCost Article JSON-LD description = meta description 통일 · P3-4 livingCost.sources[8] 공개 항목의 한국어 메모·중립화 표시 필드 제거, compliance.residenceException에 gjcity URL 예외 명시 · P3-5 Olive Young ‘950 пхёнов’ → ‘около 3 141 м² (около 950 пхёнов)’ 병기(본문·표 2곳) · P3-6 택시 구역 D 성동 로마자 표기(Сондон)·설날 명칭(Соллаль) 표기 통일(그랜드세일 5곳) · P3-7 livingCost FAQ Q6의 WireBarley 목적지 나열(Китай, Таиланд, Индия) 삭제(노선 재확인 RU-1에서 함께 정리)
- **라이브**: 무변경. `dpick.net`·`data/manifest.json` 무변경, `modu-kr/dpick-assets` main에 두 파일만 추가하는 스테이징 커밋.
- **짝 파일**: `data/dpick-ru-expansion-pack1-20270101.json` (schema `dpick-pack/ru-expansion-pack1-v1`)
- **스냅샷**: 라이브 빌드 마커 `v20261230a193`, 2027-01-01 04:49~04:53 KST GET 확인

## 1. 한눈에

| 항목 | 수 |
|---|---:|
| newRuPages | 6 |
| guideDrafts | 5 |
| livingCostSpec | 1 |
| existingPagesToPatch | 18 |
| sitemapNewBlocks | 6 |
| sitemapPatchedBlocks | 18 |
| footerLinksSwitched | 6 |
| footerLinksPending | 3 |
| homeHubCards | 6 |

| 신규 ru URL | title(자) | ≤60 | description(자) | ≤155 | 본문 글자 | 표 | FAQ | 출처 |
|---|---:|---|---:|---|---:|---:|---:|---:|
| `/ru/esim-korea` | 47 | OK | 152 | OK | 12870 | 2 | 7 | 28 |
| `/ru/incheon-airport-to-seoul` | 51 | OK | 145 | OK | 16602 | 3 | 7 | 13 |
| `/ru/korea-convenience-store-guide` | 58 | OK | 139 | OK | 13021 | 3 | 7 | 12 |
| `/ru/korea-shopping-tax-refund` | 56 | OK | 147 | OK | 14762 | 4 | 7 | 12 |
| `/ru/korea-grand-sale-2027` | 48 | OK | 141 | OK | 8402 | 3 | 8 | 7 |
| `/ru/calc/living-cost` (스펙) | 52 | OK | 143 | OK | — | — | 8 | 45 |

## 2. 규격과 주의

- **hreflang**: 기존 규격 그대로 `ru`. `<html lang="ru">` · `og:locale` `ru_RU` · `og:locale:alternate` `ko_KR`, `th_TH`, `en_US` · JSON-LD `inLanguage` `ru-RU`
- **title 접미**: 신규 ru 페이지는 `| DPick.net` (감사 P2-1 라틴권 규칙). 기존 `/ru/` 홈 제목(107자)은 이번에 손대지 않는다.
- **x-default**: ko URL 유지(감사 P2-2 결정 대기와 무관).
- **날짜**: 신규 ru 페이지 `datePublished`·`dateModified` = `2027-01-01T00:00:00+09:00`, `isBasedOn`에 ko 원본 URL.
- **이미지**: 기존 실사 WebP 재사용(신규 이미지 0), 12개 URL 전수 HEAD 200 확인(2027-01-01). Article JSON-LD 이미지는 200이 확인된 단일 경로로 넣었다.
- **내부링크**: 이 팩에서 ru 페이지가 생기는 6개 URL과 `/ru/`만 연결한다. ru가 없는 `korea-transport`·`korea-travel-insurance`·`start-korea`는 404를 막기 위해 한국어 URL 유지.
- **컴플라이언스**: 가격 단정 표현(최상급)·금지 주제 계열·거주지명(ko·ru·en)·PII·내부 명칭 0건(검사어 목록은 JSON `verification.compliance`). 지자체 출처 1건은 이름을 중립 러시아어 표기로 바꿔 공개 문안 거주지명 0건(URL은 유지, `verification.compliance.residenceException`에 gjcity URL 예외 명시). 제휴 고지(eSIM·생활비 페이지만 제휴 링크) 문구 유지, 그랜드세일·공항·편의점·세금환급은 "제휴 링크 없음" 명시.
- **언어 품질**: 러시아어 문안은 en·ko 원문 사실을 그대로 옮겼고 금액은 러시아식 표기(공백 천 단위 `35 000 вон`, 소수 쉼표 `1,5 ГБ`, `Мбит/с`, `кВт·ч` 유지)를 썼다. 인칭은 독자에게 말을 거는 `вы`로 통일했다.

## 3. 가이드 5종 초안 (ru)

### 3-1. `/ru/esim-korea` — Гид по eSIM для Кореи

- **원본**: `https://dpick.net/esim-korea` · `https://dpick.net/en/esim-korea` · `https://dpick.net/th/esim-korea` (ko·en·th)
- **meta title** (47자): eSIM Корея 2026: цены и подключение | DPick.net
- **meta description** (152자): Сравнение eSIM для Кореи: Airalo 5 ГБ/7 дн. за 10 USD, Ubigi 10 ГБ/7 дн. за 12 USD и SIM в аэропорту 7 дн. за 35 000 вон. Лимиты, номер 010 и установка.
- **keywords**: eSIM Корея, SIM Корея, интернет в Корее, Airalo Корея, Ubigi Корея, SIM в аэропорту Инчхон, цена eSIM Корея, MVNO Корея
- **H1**: eSIM для Кореи 2026 — цены 5 ГБ/7 дней и подключение
- **요약(art-summary)**: Мы сравнили способы подключения к интернету в Корее по данным официальных сайтов на 21 декабря 2026 года: eSIM Airalo и Ubigi, предоплаченные SIM в аэропорту от SKT, KT, LG U+ и месячные тарифы MVNO для иностранцев. Если нужен только интернет — выбирайте eSIM; если нужен корейский номер 010 — тариф оператора в аэропорту.
- **핵심 포인트 6개** / **섹션 5개** / **표 2개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 28개**
- **본문 구조**:
  - `sec-choose` — Что выбрать? (문단, 문단, 문단, 표, 안내, 안내)
  - `sec-esim` — Airalo и Ubigi — цены и ограничения скорости (문단, 문단, 문단)
  - `sec-airport` — Три оператора в аэропорту — когда нужен номер 010 (문단, 문단, 문단)
  - `sec-install` — Чек-лист установки и активации (체크리스트)
  - `sec-mvno` — Месячные тарифы MVNO для длительного пребывания — нужна карта иностранного резидента (ARC) (표, 문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/ru/esim-korea#faq`, `inLanguage` `ru-RU`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, ru 페이지 한글 토큰 0 목표).
- **관련 ru 가이드**: [Аэропорт Инчхон → Сеул — как выбрать транспорт по времени прибытия](/ru/incheon-airport-to-seoul) / [Круглосуточные магазины Кореи — T-money и возврат налога на кассе](/ru/korea-convenience-store-guide) / [Гид по возврату НДС в Корее — Olive Young и duty-free](/ru/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 дня скидок для иностранных туристов](/ru/korea-grand-sale-2027)
- **관련 ru 계산기**: [Калькулятор месячных расходов в Корее](/ru/calc/living-cost)
- **공식 출처**: 28개 — JSON `guides[0].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-2. `/ru/incheon-airport-to-seoul` — Гид: аэропорт Инчхон → Сеул

- **원본**: `https://dpick.net/incheon-airport-to-seoul` · `https://dpick.net/en/incheon-airport-to-seoul` · `https://dpick.net/th/incheon-airport-to-seoul` (ko·en·th)
- **meta title** (51자): Аэропорт Инчхон в Сеул: какой транспорт | DPick.net
- **meta description** (145자): AREX Express — 13 000 вон (43–51 мин), омнибус — 4 750 вон, автобус — 17 000 вон, такси и ночные N6000. Как выбрать транспорт по времени прилёта.
- **keywords**: аэропорт Инчхон в Сеул, AREX, поезд из аэропорта Инчхон, автобус из аэропорта Инчхон, такси из аэропорта Инчхон, ночной автобус Инчхон, тариф AREX, транспорт Инчхон
- **H1**: Аэропорт Инчхон → Сеул — какой транспорт выбрать по времени прилёта (AREX, автобус, такси, ночные автобусы)
- **요약(art-summary)**: Лучший способ добраться до Сеула зависит от времени прилёта, багажа и места проживания. AREX Express стоит 13 000 вон за взрослого и идёт 43 минуты до терминала T1 и 51 минуту до T2; омнибус — 4 750 вон от станции Сеул до T1 с транспортной картой. Аэропортовый автобус стоит 17 000 вон до центра Сеула, а ночные автобусы N6000, N6002, N6701 и N6703 ходят с 23:40 до 4:50. Такси стартует с 4 800 вон, ночной коэффициент 20–40 % с 22:00 до 4:00, фиксированный тариф до Сеула — от 70 000 до 95 000 вон. По официальным данным AREX и аэропорта Инчхон, проверенным 22 декабря 2026 года.
- **핵심 포인트 6개** / **섹션 7개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 13개**
- **본문 구조**:
  - `sec-overview` — Коротко (문단, 문단, 표, 안내)
  - `sec-by-time` — Как выбрать по времени прилёта (목록)
  - `sec-arex` — AREX Express и омнибус — разница и покупка билетов (문단, 문단, 문단)
  - `sec-bus` — Аэропортовый автобус — маршруты, тарифы, оплата (문단, 문단, 문단)
  - `sec-taxi` — Такси — счётчик, ночной коэффициент, фиксированный тариф по зонам (문단, 문단, 문단, 표, 안내)
  - `sec-night` — Поздний прилёт — ночные автобусы и расчёт последнего поезда (문단, 문단, 표, 안내)
  - `sec-after-landing` — Три дела сразу после прилёта (목록, 안내)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/ru/incheon-airport-to-seoul#faq`, `inLanguage` `ru-RU`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, ru 페이지 한글 토큰 0 목표).
- **관련 ru 가이드**: [Сравнение eSIM для Кореи — цены и подключение](/ru/esim-korea) / [Круглосуточные магазины Кореи — покупка и пополнение T-money, возврат налога на кассе](/ru/korea-convenience-store-guide) / [Гид по возврату НДС в Корее — Olive Young и duty-free](/ru/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 дня скидок для иностранных туристов](/ru/korea-grand-sale-2027)
- **관련 ru 계산기**: [Калькулятор месячных расходов в Корее](/ru/calc/living-cost)
- **공식 출처**: 13개 — JSON `guides[1].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-3. `/ru/korea-convenience-store-guide` — Гид по круглосуточным магазинам Кореи и T-money

- **원본**: `https://dpick.net/korea-convenience-store-guide` · `https://dpick.net/en/korea-convenience-store-guide` · `https://dpick.net/th/korea-convenience-store-guide` (ko·en·th)
- **meta title** (58자): Круглосуточные магазины Кореи: T-money и налог | DPick.net
- **meta description** (139자): Что купить в CU, GS25, 7-Eleven: онигири, банановое молоко, T-money за 3 000 вон и возврат налога от 15 000 вон. Пополнение карты и лимиты.
- **keywords**: круглосуточные магазины Кореи, CU GS25 7-Eleven, где купить T-money, пополнить T-money, возврат налога в магазине, T-money Travel Card, снэки Корея, советы туристу в Корее
- **H1**: Круглосуточные магазины Кореи — что купить в CU, GS25, 7-Eleven, карта T-money и возврат налога прямо на кассе
- **요약(art-summary)**: Большинство корейских круглосуточных магазинов работают 24 часа: даже при позднем прилёте за один визит можно купить воду, снэки, средства гигиены и транспортную карту. В стране более 50 000 таких магазинов, а три крупные сети CU, GS25 и 7-Eleven ведут около 2 000 точек с возвратом налога прямо на кассе (Tax Refund), в основном в туристических районах — Сеул, Чеджу, Пусан. В этом гиде нет партнёрства с брендами и партнёрских ссылок; он опирается на официальные и отраслевые источники, проверенные до 22 декабря 2026 года.
- **핵심 포인트 6개** / **섹션 5개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-first-day` — Пять дел в круглосуточном магазине в первый день (문단, 목록)
  - `sec-tmoney` — Как купить и пополнить T-money (문단, 문단, 표, 안내, 표, 안내, 표, 안내)
  - `sec-refund` — Возврат налога на кассе — от 15 000 вон в круглосуточном магазине (문단, 문단, 문단)
  - `sec-payment` — Оплата, практические советы и магазины без персонала (문단, 문단)
  - `sec-brands` — О брендах и сетях (문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/ru/korea-convenience-store-guide#faq`, `inLanguage` `ru-RU`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, ru 페이지 한글 토큰 0 목표).
- **관련 ru 가이드**: [Гид по возврату НДС в Корее — Olive Young и duty-free](/ru/korea-shopping-tax-refund) / [Аэропорт Инчхон → Сеул — как выбрать транспорт по времени прибытия](/ru/incheon-airport-to-seoul) / [Korea Grand Sale 2027 — 53 дня скидок для иностранных туристов](/ru/korea-grand-sale-2027) / [Сравнение eSIM для Кореи — цены и подключение](/ru/esim-korea)
- **관련 ru 계산기**: [Калькулятор месячных расходов в Корее](/ru/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[2].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-4. `/ru/korea-shopping-tax-refund` — Гид по шопингу и возврату НДС в Корее

- **원본**: `https://dpick.net/korea-shopping-tax-refund` · `https://dpick.net/en/korea-shopping-tax-refund` · `https://dpick.net/th/korea-shopping-tax-refund` (ko·en·th)
- **meta title** (56자): Возврат НДС в Корее: Olive Young и duty-free | DPick.net
- **meta description** (147자): Возврат налога в Корее: сразу на кассе от 15 000 вон, максимум 1 000 000 вон за покупку, 5 000 000 вон за поездку. Olive Young, duty-free и лимиты.
- **keywords**: возврат НДС Корея, возврат налога Корея, такс-фри Корея, возврат налога Olive Young, магазины duty-free Корея, лимит возврата налога, шопинг в Корее, Tax Refund Корея
- **H1**: Гид по возврату НДС в Корее — Olive Young, магазины duty-free и лимиты возврата налога на кассе
- **요약(art-summary)**: В Корее вернуть НДС с покупок можно тремя основными способами: возврат налога сразу на кассе, обычный возврат в центре города или в аэропорту перед отъездом и магазины duty-free, где налог не взимается с самого начала. Возврат на кассе действует при покупке от 15 000 вон и менее 1 000 000 вон за раз, в пределах 5 000 000 вон за пребывание, а товары из duty-free к возврату не принимаются. По данным Корейской организации туризма, Таможенной службы Кореи, национальной правовой информации и объявлений CJ Olive Young, проверенным до 22 декабря 2026 года.
- **핵심 포인트 6개** / **섹션 6개** / **표 4개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-eligible` — Кто может получить возврат и в какие сроки (문단, 문단)
  - `sec-immediate` — Возврат на кассе — вычет прямо при оплате (문단, 문단, 문단, 표, 안내)
  - `sec-general` — Обычный возврат — центр города, аэропорт, почтовый ящик, телефон (문단, 문단, 표, 안내)
  - `sec-dutyfree` — Duty-free и возврат налога — в чём разница? (표, 안내, 문단, 문단, 문단)
  - `sec-oliveyoung` — Шопинг в Olive Young — что нужно знать (문단, 문단, 문단, 표, 안내)
  - `sec-checklist` — Чек-лист перед покупками (체크리스트)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/ru/korea-shopping-tax-refund#faq`, `inLanguage` `ru-RU`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, ru 페이지 한글 토큰 0 목표).
- **관련 ru 가이드**: [Круглосуточные магазины Кореи — покупка и пополнение T-money, возврат налога на кассе](/ru/korea-convenience-store-guide) / [Аэропорт Инчхон → Сеул — как выбрать транспорт по времени прибытия](/ru/incheon-airport-to-seoul) / [Korea Grand Sale 2027 — 53 дня скидок для иностранных туристов](/ru/korea-grand-sale-2027) / [Сравнение eSIM для Кореи — цены и подключение](/ru/esim-korea)
- **관련 ru 계산기**: [Калькулятор месячных расходов в Корее](/ru/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[3].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-5. `/ru/korea-grand-sale-2027` — Korea Grand Sale 2027

- **원본**: `https://dpick.net/korea-grand-sale-2027` · `https://dpick.net/en/korea-grand-sale-2027` · `https://dpick.net/th/korea-grand-sale-2027` (ko·en·th)
- **meta title** (48자): Korea Grand Sale 2027: 53 дня скидок | DPick.net
- **meta description** (141자): Korea Grand Sale 2027 с 23.12.2026 по 13.02.2027 — 53 дня для иностранных туристов. Авиабилеты, отели, шопинг, гастрономия и центр в Мёндоне.
- **keywords**: Korea Grand Sale 2027, Korea Grand Sale, скидки на поездку в Корею, центр в Мёндоне, шопинг Корея 2027, Соллаль Корея, туристическое событие Корея, скидки иностранным туристам Корея
- **H1**: Korea Grand Sale 2027 — гид по 53 дням скидок для иностранных туристов (23.12.2026 – 13.02.2027)
- **요약(art-summary)**: Korea Grand Sale 2027 проходит со среды 23 декабря 2026 года по субботу 13 февраля 2027 года — 53 дня. Это фестиваль шопинга, культуры и туризма для иностранных туристов со скидками на авиабилеты и транспорт, проживание, шопинг, рестораны, красоту и здоровье, впечатления и практические услуги. Особенная тема 2027 года — гастрономия.
- **핵심 포인트 6개** / **섹션 3개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 8개** / **주의 8개** / **공식 출처 7개**
- **본문 구조**:
  - `sec-facts` — Информация о событии (проверено 2026-12-22) (표)
  - `sec-benefits` — Категории предложений и где их проверять (표, 안내)
  - `sec-welcome` — Сравнение welcome-центров — главный центр в Мёндоне и выездные центры (표)
- **FAQPage JSON-LD**: 8문항, `@id` `https://dpick.net/ru/korea-grand-sale-2027#faq`, `inLanguage` `ru-RU`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, ru 페이지 한글 토큰 0 목표).
- **관련 ru 가이드**: [Аэропорт Инчхон → Сеул — как выбрать транспорт по времени прибытия](/ru/incheon-airport-to-seoul) / [Сравнение eSIM для Кореи — цены и подключение](/ru/esim-korea) / [Гид по возврату НДС в Корее — Olive Young и duty-free](/ru/korea-shopping-tax-refund) / [Круглосуточные магазины Кореи — покупка и пополнение T-money, возврат налога на кассе](/ru/korea-convenience-store-guide)
- **관련 ru 계산기**: [Калькулятор месячных расходов в Корее](/ru/calc/living-cost)
- **공식 출처**: 7개 — JSON `guides[4].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

## 4. `/ru/calc/living-cost` 로컬라이즈 스펙

- **페이지 유형**: `guide-article template (/calc/<slug> SSR article, same template as /en/calc/living-cost and /th/calc/living-cost; no interactive input widget in SSR — verified 2027-01-01 KST)`
- **meta title** (52자): Расходы на жизнь в Корее 2026 и переводы | DPick.net
- **meta description** (143자): Расходы на жизнь в Корее на 21.12.2026: минимальная зарплата 2 156 880 вон в месяц, 4 страховки, электричество·газ·вода, аренда студии в Сеуле.
- **keywords**: расходы на жизнь в Корее, месячные расходы в Корее, минимальная зарплата Корея 2026, аренда студии Сеул, 4 страховки Корея, перевод из Кореи в Россию, калькулятор расходов в Корее
- **H1**: Гид по расходам на жизнь и переводам в Корее 2026 — сколько остаётся от зарплаты
- **요약**: Для иностранцев, которые работают и живут в Корее, — обзор структуры месячных расходов по официальным источникам на 21 декабря 2026 года: минимальная зарплата 2026 года 2 156 880 вон в месяц, доля работника в 4 страховках, электричество·газ·вода·транспорт, аренда студии в Сеуле, а также комиссии и лимиты переводов из Кореи.
- **JSON-LD**(`jsonLd`): `articleFaqGraph` = Article(`#article`, `inLanguage` `ru-RU`, `isBasedOn` ko 원본) + FAQPage(`#faq`, 8문항) + 별도 `breadcrumbList`(`#breadcrumb`)
- **UI 문자열(ru) 34개** — 템플릿 크롬: langbar 라벨(`Язык` / `Русский`), breadcrumb(`Главная DPick`), 배지, kicker, `Обновлено`, `Редакция DPick`, `8 мин чтения`, `Поделиться`·`Ссылка скопирована`·복사 실패 문구, `Главное`, 제휴 링크 라벨·CTA·안내, `Обязательно проверьте`, `Частые вопросы`, `Официальные источники`, `Полезные гиды`, `Связанный калькулятор`, `Вернуться на главную DPick`, footer 제목, 이미지 alt·AI 고지, 오류 문구, 새 창 문구. JSON `livingCost.uiStrings`.
- **본문 번역 재사용**: Русский перевод тела статьи (заголовки, введение, главное, таблицы, абзацы, ответы FAQ, источники) уже есть в ru-словаре (ключ ko → значение ru). Чтобы опубликовать SSR-страницу /ru/calc/living-cost, возьмите эти значения как есть и постройте секции по заголовкам bodySectionKeys.
  - 원문 키 목록: `tmpwork/pages-i18n-20261225/live/i18n/ru.calculators.json + ru.ui.json (ko key → ru value)`
  - 커버리지: Из 514 видимых текстовых узлов страницы ko living-cost 461 (89,7 %) совпадает с ключом ru-словаря (проверено 2027-01-01). Расхождения: названия языков (ไทย/English), процентные числа, имена сервисов (WireBarley·Hanpass·E9pay·SentBe), элементы оформления (오락실, Sponsored, © 2026…, ссылки футера) и непереведённые заголовки ссылок.
  - 섹션 제목(ko→ru, 12개): 한 달 생활비 계산 순서→Порядок расчёта месячных расходов / 2026년 최저임금과 급여 공제→Минимальная зарплата 2026 и вычеты из зарплаты / 주거비 — 월세·관리비·보증금→Жильё — аренда, содержание, залог / 전기·가스·수도·휴대폰·교통→Электричество · газ · вода · телефон · транспорт / 해외송금 — 수수료보다 최종 수취액→Переводы за рубеж — важнее итоговая сумма, а не комиссия / 월급 250만원·서울 원룸 가정 예시→Пример: зарплата 2,5 млн вон, студия в Сеуле / 공식 확인처→Официальный источник проверки / 꼭 확인하세요→Обязательно проверьте / 자주 묻는 질문→Частые вопросы / 공식 출처→Официальные источники / 관련 계산기→Связанные калькуляторы / 함께 보면 좋은 가이드→Полезные гиды
- **FAQPage JSON-LD 8문항**: Q1~Q5·Q8은 기존 ru 사전 값(맞춤법 정리). Q6은 러시아/CIS 노선 질문으로 교체하고 WireBarley 목적지 나열(Китай, Таиланд, Индия)을 덜어 냈다(노선 재확인 RU-1에서 함께 정리). Q7은 태국 국적 기준 문장을 제거해 국적 특정 없는 일반 안내로 수정(아래 주의).
- **⚠ 러시아/CIS 노선 주의**: Раздел о международных переводах в теле статей ko·en·th построен на цифрах только для маршрута Корея→Таиланд (E9pay — 5 000 вон за перевод на тайский счёт, перевод 100 батов Shinhan Bank, курс тайского бата KB 764-й сессии…). Русскоязычному читателю нужен маршрут Корея→Россия/СНГ. В ru-словаре (ru.calculators.json) эти тайские абзацы уже переведены дословно (с батом и THB) — публиковать их для /ru/ нельзя.
  - 재사용 가능한 확인 사실: Hanpass: комиссия от 0 до максимум 5 000 вон за операцию (зависит от страны и способа получения, смотрите в приложении), в среднем около 3 минут, без посреднической комиссии и комиссии за получение / WireBarley: по публикации от 08.09.2026 перевод из Кореи без комиссии от 500 000 вон, до 5 000 вон ниже этой суммы; переводы из Кореи в Китай, Таиланд и Индию обрабатываются в реальном времени (сообщение) / SentBe: лимит для иностранцев и нерезидентов — 5 000 USD за операцию · 50 000 USD в год / Wise: нельзя напрямую перевести с корейского счёта в вонах в иностранную валюту / Стоимость перевода состоит из трёх частей: комиссия + курсовая разница (спред) + комиссия за получение → сравнивайте итоговую сумму к получению и эффективный курс
  - 발행 전 재확인: Перед публикацией заново проверить официальные страницы комиссий·лимитов·курсов каждого сервиса (Hanpass·WireBarley·E9pay·SentBe·банки) для маршрута Корея→Россия/СНГ и заменить таблицу тайского маршрута в теле ru цифрами маршрута Россия/СНГ / Данные комиссий/лимитов E9pay по маршруту Россия/СНГ не получены / Данные комиссий/курсов банков по маршруту Россия/СНГ не получены (764-я сессия KB относится к тайскому бату и должна быть удалена) / Исключённые источники только для тайского маршрута (WireBarley Thailand·Hanpass Thailand·курс тайского бата KB·Shinhan 100 батов) заменить официальными страницами маршрута Россия/СНГ вместе с таблицей и разделом sources
  - 상태: FAQ Q6 и meta description ru составлены только из проверенных общих фактов. Пока нет цифр маршрута Россия/СНГ, не публикуйте таблицу международных переводов в теле ru и не переводите дословно тарифные таблицы ko/en/th.
- **관련 ru 가이드 5개**: [Сравнение eSIM для Кореи — цены и подключение](/ru/esim-korea) / [Аэропорт Инчхон → Сеул — как выбрать транспорт по времени прибытия](/ru/incheon-airport-to-seoul) / [Круглосуточные магазины Кореи — покупка и пополнение T-money, возврат налога на кассе](/ru/korea-convenience-store-guide) / [Гид по возврату НДС в Корее — Olive Young и duty-free](/ru/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 дня скидок для иностранных туристов](/ru/korea-grand-sale-2027)
- **관련 ru 계산기 0개**: 없음(ru 계산기 페이지 신설 전까지 비움 — 그랜드세일 가이드는 relatedGuides 5번째로 이동)
- **주의 문구 5개**·**공식 출처 45개**(원문 상속, 러시아/CIS 노선 수치 아님). 태국 노선 전용 출처 4건은 `excludedThailandSources`로 분리(러시아/CIS 노선 발행 전 RU-1 재확인 필요).

## 5. 반영 스니펫

### 5-1. 신규 ru 페이지 `<head>` (canonical + hreflang)

```html
<!-- /ru/esim-korea -->
<link rel="canonical" href="https://dpick.net/ru/esim-korea" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea" />
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/esim-korea" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />
<!-- /ru/incheon-airport-to-seoul -->
<link rel="canonical" href="https://dpick.net/ru/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/incheon-airport-to-seoul" />
<!-- /ru/korea-convenience-store-guide -->
<link rel="canonical" href="https://dpick.net/ru/korea-convenience-store-guide" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-convenience-store-guide" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-convenience-store-guide" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-convenience-store-guide" />
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/korea-convenience-store-guide" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-convenience-store-guide" />
<!-- /ru/korea-shopping-tax-refund -->
<link rel="canonical" href="https://dpick.net/ru/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-shopping-tax-refund" />
<!-- /ru/korea-grand-sale-2027 -->
<link rel="canonical" href="https://dpick.net/ru/korea-grand-sale-2027" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-grand-sale-2027" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-grand-sale-2027" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-grand-sale-2027" />
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/korea-grand-sale-2027" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-grand-sale-2027" />
<!-- /ru/calc/living-cost -->
<link rel="canonical" href="https://dpick.net/ru/calc/living-cost" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/calc/living-cost" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/calc/living-cost" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/calc/living-cost" />
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/calc/living-cost" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/calc/living-cost" />
```

### 5-2. 기존 ko·en·th 18개 페이지에 추가할 줄

- 각 페이지 `<head>`의 `x-default` 줄 **바로 앞**에 1줄 삽입 (`headExistingPagesAddRuLine`, 18건):

```html
<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/<slug>" />
```

- 예시(`https://dpick.net/esim-korea`):
  - 앞: `<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />`
  - 추가: `<link rel="alternate" hreflang="ru" href="https://dpick.net/ru/esim-korea" />`

### 5-3. sitemap.xml — 신규 ru 블록 6개

```xml
<url>
    <loc>https://dpick.net/ru/esim-korea</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="ru" href="https://dpick.net/ru/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea"/>
  </url>
<!-- 나머지 5개는 JSON snippets.sitemapNewRuBlocks.blocks -->
```

- 블록 목록: `https://dpick.net/ru/esim-korea`, `https://dpick.net/ru/incheon-airport-to-seoul`, `https://dpick.net/ru/korea-convenience-store-guide`, `https://dpick.net/ru/korea-shopping-tax-refund`, `https://dpick.net/ru/korea-grand-sale-2027`, `https://dpick.net/ru/calc/living-cost`
- 기존 ko·th·en 18개 블록에는 `x-default` 줄 앞에 `<xhtml:link rel="alternate" hreflang="ru" href="https://dpick.net/ru/<slug>"/>` 1줄 추가 + lastmod `2027-01-01` 권장. sitemap.xml 및 sitemap-index.xml의 sitemap.xml lastmod를 2027-01-01로 갱신.

### 5-4. 언어 전환 바 (`mp-langbar`)

- 신규 ru 페이지(예: esim-korea):

```html
<nav class="mp-langbar" aria-label="Язык"><a href="/esim-korea" hreflang="ko" lang="ko">한국어</a><a href="/th/esim-korea" hreflang="th" lang="th">ไทย</a><a href="/en/esim-korea" hreflang="en" lang="en">English</a><a href="/ru/esim-korea" hreflang="ru" lang="ru" aria-current="page">Русский</a></nav>
```

- 기존 페이지에는 `</nav>` 앞에 `<a href="/ru/<slug>" hreflang="ru" lang="ru">Русский</a>` 1줄 추가. ja·zh·vi·fr 팩이 함께 들어오면 그 링크를 ru 앞에 둔다.
- ⚠ 그랜드세일 페이지는 전용 템플릿이라 `mp-langbar`가 없다(2027-01-01 확인). ru 그랜드세일 페이지에 신설하고 기존 3개 언어 페이지에도 함께 넣어야 한다.

### 5-5. `/ru/` footer-guides (로컬라이즈 href)

```html
<nav class="footer-guides" aria-label="Материалы и гиды DPick.net">
        <span class="fg-title">Материалы DPick.net</span>
        <a href="/playground">Игровая</a>
        <a href="/recipe">Рецепт</a>
        <a href="/hobby">Хобби</a>
        <a href="/festival">Фестивали</a>
        <a href="/ru/korea-grand-sale-2027">2027 Korea Grand Sale</a>
        <a href="/pickle">Приглашение Pickle · Muse</a>
      </nav>
      <nav class="footer-guides" aria-label="Гиды по жизни за рубежом и в Корее">
        <span class="fg-title">Гиды по жизни за рубежом и в Корее</span>
        <a href="/ru/calc/living-cost">Расчёт месячных расходов в Корее</a>
        <a href="/ru/esim-korea">Сравнение eSIM для Кореи</a>
        <a href="/korea-transport">Транспорт и транспортные карты Инчхон → Сеул</a>
        <a href="/korea-travel-insurance">Страховка для путешественников в Корее</a>
        <a href="/start-korea">Чек-лист первых 90 дней в Корее</a>
        <a href="/ru/incheon-airport-to-seoul">Гид по перемещению из аэропорта Инчхон в Сеул</a>
        <a href="/ru/korea-shopping-tax-refund">Шопинг в Корее и возврат налогов</a>
        <a href="/ru/korea-convenience-store-guide">Гайд по корейским круглосуточным магазинам</a>
      </nav>
```

- `fg-title` 섹션 제목 2줄(`Материалы DPick.net`·`Гиды по жизни за рубежом и в Корее`)을 포함해 라이브 `/ru/` footer와 같은 구조다(2027-01-01 확인). 통째 교체용으로 써도 제목이 사라지지 않는다.
- 치환 6건: `/calc/living-cost`→`/ru/calc/living-cost` / `/esim-korea`→`/ru/esim-korea` / `/incheon-airport-to-seoul`→`/ru/incheon-airport-to-seoul` / `/korea-shopping-tax-refund`→`/ru/korea-shopping-tax-refund` / `/korea-convenience-store-guide`→`/ru/korea-convenience-store-guide` / `/korea-grand-sale-2027`→`/ru/korea-grand-sale-2027`
- 유지(2차 팩 대기) 3건: `/korea-transport`(Транспорт и транспортные карты Инчхон → Сеул) / `/korea-travel-insurance`(Страховка для путешественников в Корее) / `/start-korea`(Чек-лист первых 90 дней в Корее)

### 5-6. `/ru/` 홈 "Гиды по путешествиям и жизни в Корее" 허브 섹션

```html
<section class="container section-block ru-guide-hub" id="ruGuideHub" aria-labelledby="ruGuideHubTitle">
      <div class="section-head">
        <h2 class="section-title" id="ruGuideHubTitle">Гиды по путешествиям и жизни в Корее</h2>
        <p class="section-desc">Гиды на русском языке о прибытии, транспорте, интернете, шопинге, возврате налога и расходах на жизнь в Корее.</p>
      </div>
      <div class="ru-guide-grid">
        <a class="ru-guide-card" href="/ru/incheon-airport-to-seoul"><strong>Аэропорт Инчхон → Сеул</strong><span>Выбор AREX, аэропортового автобуса, такси и ночного автобуса по времени прилёта</span></a>
        <a class="ru-guide-card" href="/ru/esim-korea"><strong>Сравнение eSIM для Кореи</strong><span>Цены, лимиты скорости и подключение Airalo, Ubigi и SIM в аэропорту</span></a>
        <a class="ru-guide-card" href="/ru/korea-convenience-store-guide"><strong>Круглосуточные магазины Кореи</strong><span>Что купить в CU·GS25·7-Eleven, покупка и пополнение T-money, возврат налога на кассе</span></a>
        <a class="ru-guide-card" href="/ru/korea-shopping-tax-refund"><strong>Шопинг и возврат налога в Корее</strong><span>Olive Young, магазины duty-free, возврат налога на кассе и лимиты</span></a>
        <a class="ru-guide-card" href="/ru/korea-grand-sale-2027"><strong>Korea Grand Sale 2027</strong><span>53 дня скидок (до 13.02.2027) и welcome-центр в Мёндоне</span></a>
        <a class="ru-guide-card" href="/ru/calc/living-cost"><strong>Рассчитать месячные расходы в Корее</strong><span>Минимальная зарплата, 4 страховки, аренда, ЖКХ и переводы</span></a>
      </div>
    </section>
```

- 위치: `/ru/ home — inside <main>, after the feed and before <footer class="site-footer">`
- CSS: `.ru-guide-hub .ru-guide-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px} .ru-guide-card{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:16px;background:var(--card,#fff);border:1px solid var(--line,#e5e7eb);text-decoration:none} .ru-guide-card strong{font-size:16px} .ru-guide-card span{font-size:13px;color:var(--muted,#6b7280)} (기존 홈 카드 토큰에 맞춰 조정)`
- 홈 언어 전환 바(감사 P2-3): `<nav class="mp-langbar" aria-label="Язык"><a href="/" hreflang="ko" lang="ko">한국어</a><a href="/en/" hreflang="en" lang="en">English</a><a href="/th/" hreflang="th" lang="th">ไทย</a><a href="/ru/" hreflang="ru" lang="ru" aria-current="page">Русский</a></nav>`

## 6. 검증

- **title ≤60·description ≤155**: /ru/esim-korea 47/152, /ru/incheon-airport-to-seoul 51/145, /ru/korea-convenience-store-guide 58/139, /ru/korea-shopping-tax-refund 56/147, /ru/korea-grand-sale-2027 48/141, /ru/calc/living-cost 52/143
- **JSON-LD**: Article·BreadcrumbList·FAQPage 6개 페이지 모두 생성, FAQ 문항 수 /ru/esim-korea:7, /ru/incheon-airport-to-seoul:7, /ru/korea-convenience-store-guide:7, /ru/korea-shopping-tax-refund:7, /ru/korea-grand-sale-2027:8, /ru/calc/living-cost:8
- **hreflang**: 신규 6개 + 기존 패치 18개, 코드 순서 `ko·th·en·ru·x-default` (ja·zh·vi·fr 팩 반영 시 그 줄을 ru 앞에) — 역방향 누락 0 구조.
- **금지어**: 0건 0 (가격 단정·내부 명칭 37개, 금지 주제 계열 10개, 거주지명 7개 검사)
- **거주지명(영문)**: Gwangju·gjcity 검사 0건 — 지자체 출처 1건은 이름을 중립 러시아어 표기로 바꿨고(URL 유지), URL의 gjcity는 공개 문안 검사 밖이라 예외로 명시(`verification.compliance.residenceException`).
- **PII**: 이메일 0·휴대전화 0·주민번호 0
- **검사 범위**: 발행될 ru 문안 전체(가이드 5종 메타·본문·표·FAQ·출처 이름 + living-cost 스펙 + ru 스니펫 라벨 + excludedThailandSources 이름) (80451자)
- **CDN 일치**: 푸시 후 raw@commit·jsDelivr@commit·jsDelivr@main·GitHub Pages 4경로 sha256 일치, `manifest.json` sha256 불변 확인 → `push_result.json`·`cdn_verification.json`

### 발견·수정 권장 (이 팩 범위 밖)

- 기존 en/ko 가이드 3종(incheon-airport-to-seoul, korea-convenience-store-guide, korea-shopping-tax-refund)과 /en/calc/living-cost의 Article JSON-LD image URL이 중복 경로(/assets/img/articles/assets/img/…)로 404다. 이 팩의 ru JSON-LD는 200인 단일 경로로 넣었다. 기존 페이지 수정은 이 팩 범위 밖(발행 시 함께 고칠 것을 권장).
- 그랜드세일 페이지는 mp-langbar 컴포넌트가 없다(전용 템플릿, 실측 2027-01-01).
- ko/en/th living-cost 본문의 해외송금 수치는 한국→태국 노선 전용이다 — ru 사전(ru.calculators.json)도 이 태국 노선 문장을 그대로 러시아어로 번역해 두었다(бат·THB·E9pay тайский счёт 등). ru로 발행하기 전에 러시아/CIS 노선 공식 수치로 교체해야 한다(livingCost.corridorNote).
- 실측 2027-01-01: /ru/ 홈 footer는 이미 러시아어 번역이 있으나 href 9개가 한국어 URL이고, 라벨 "Гайд по корейским круглосуточным магазинам"에 "Гайд" 혼용이 있다(라이브 라벨 그대로 유지, 의미 오류 없음).
- 실측 2027-01-01: /ru/ 홈 제목은 107자(감사 P1-4 지적 대상) — 이 팩에서 신규 ru 페이지 6개는 ≤60자로 작성했고, 기존 홈 제목은 이번 범위 밖.

## 7. 열린 것

- **RU-1** living-cost 해외송금 섹션 러시아/CIS 노선 수치 재확인(공식 페이지) — ['Перед публикацией заново проверить официальные страницы комиссий·лимитов·курсов каждого сервиса (Hanpass·WireBarley·E9pay·SentBe·банки) для маршрута Корея→Россия/СНГ и заменить таблицу тайского маршрута в теле ru цифрами маршрута Россия/СНГ', 'Данные комиссий/лимитов E9pay по маршруту Россия/СНГ не получены', 'Данные комиссий/курсов банков по маршруту Россия/СНГ не получены (764-я сессия KB относится к тайскому бату и должна быть удалена)', 'Исключённые источники только для тайского маршрута (WireBarley Thailand·Hanpass Thailand·курс тайского бата KB·Shinhan 100 батов) заменить официальными страницами маршрута Россия/СНГ вместе с таблицей и разделом sources']
- **RU-2** korea-transport · korea-travel-insurance · start-korea 3종 ru 확장은 2차 팩 — 이번 footer·허브는 404 방지를 위해 이 3개 링크를 한국어 URL로 유지한다.
- **RU-3** ja·zh·vi·fr 확장 팩과 hreflang 교차 — 여러 팩이 같은 사이트맵에 함께 들어오면 각 페이지 hreflang·사이트맵 순서를 ko·th·en·ja·zh·vi·fr·ru·x-default로 맞춘다. ru 단독 반영 시에는 ru 줄만 추가.
- **RU-4** 그랜드세일 전용 템플릿에 mp-langbar 없음 — ru 그랜드세일 페이지에 언어 전환 컴포넌트를 신설하고 기존 ko/en/th 그랜드세일 페이지에도 추가.
- **RU-5** 기존 3개 가이드 + living-cost Article image URL 중복 경로 404 — 이 팩의 ru 이미지 URL은 200 확인. 기존 페이지는 별도 수정 필요.
- **RU-6** sitemap.xml lastmod·sitemap-index 갱신 — 신규 6개 + 수정 18개 블록 lastmod 2027-01-01, sitemap-index의 sitemap.xml lastmod 2027-01-01.
- **RU-7** ru 사전 커버리지 89.7 % — 미일치 크롬 문자열 — ko living-cost 가시 텍스트 노드 514개 중 461개만 ru 사전 키와 일치. 나머지(языки ไทย/English, процентные числа, WireBarley·Hanpass·E9pay·SentBe, 오락실, Sponsored, © 2026…, 일부 링크 제목)는 발행 시 ru로 새로 번역하거나 공통 파셜 번역을 추가해야 한다.
- **RU-8** ru 사전의 태국 노선 송금 문장 교체 — ru.calculators.json의 한국→태국 송금 문장(бат·E9pay тайский счёт·Shinhan 100 батов·KB 764-я сессия THB)은 ru 페이지에 그대로 쓰지 말고 러시아/CIS 노선으로 교체.

## 8. v1.1.0 개정 내역 (교차 검수 수정요청 P2 3 · P3 7 전량 반영)

- P2-1 · livingCost.relatedCalcs[0]의 그랜드세일 가이드(/ru/korea-grand-sale-2027)를 relatedGuides 5번째로 이동, relatedCalcs=[](metrics relatedGuides 5 · relatedCalcs 0). 가이드 5종의 relatedCalcs(/ru/calc/living-cost)는 그대로.
- P2-2 · guides[0] /ru/esim-korea sec-choose 안내에서 발행일(2027-01-01) 기준 이미 지난 SKT Royal Palace Pass 만료일 문구 삭제 → “требует регистрации; состав и срок действия уточняйте на официальной странице SKT.”(SKT 공식 페이지에서 확인하도록 중립화).
- P2-3 · livingCost.cautions[5] 편집용 게이트 문구 삭제(cautions 6→5). 같은 문구는 비공개 corridorNote(issue·mustRecheckBeforePublish·status)에만 유지.
- P3-1 · guides[4] /ru/korea-grand-sale-2027 cautions[4]·faq[7].a·FAQPage JSON-LD 2곳을 KTO 고객서비스 이행표준 기준 러시아어 독자 안내로 교체(24시간 · 전화 통역 8개 언어 · 채팅 4개 언어 · 러시아어는 전화 08:00–19:00).
- P3-2 · guides[4].sources 7건 checkedAtKst를 “2027-01-01 08:50 KST”로 통일(종전에는 페이지 하단 날짜만 표기 — 당일 7건 URL 재확인 HTTP 200, 1건은 로컬 CA 체인 문제로 -k 확인).
- P3-3 · livingCost.articleJsonLd.description을 meta.description과 동일하게 통일(JSON-LD graph Article 포함).
- P3-4 · livingCost.sources[8] 공개 항목에서 한국어 메모와 중립화 표시 필드를 제거(중립 러시아어 이름·URL 유지). compliance의 옛 출처 중립화 메모 키를 residenceException으로 바꿔 gjcity URL 1건을 예외로 명시.
- P3-5 · guides[3] /ru/korea-shopping-tax-refund Olive Young “около 950 пхёнов” → “около 3 141 м² (около 950 пхёнов)”(본문 1곳·표 1곳).
- P3-6 · guides[1] 택시 구역 D 성동(Seongdong) 로마자 표기를 Сондон으로 정정, guides[4] 설날 명칭을 통용 표기 Соллаль로 통일(keywords·keyPoints·표·FAQ 2곳 — 5곳).
- P3-7 · livingCost FAQ Q6 답변에서 WireBarley 목적지 나열(Китай, Таиланд, Индия) 삭제. corridorNote·excludedThailandSources의 한국어 편집 메모는 비공개 메타라 유지.

