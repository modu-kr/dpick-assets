# 🇫🇷 dpick.net 프랑스어 /fr/ 검색 확장 1차 팩 — 스테이징

- **packId**: `dpick-fr-expansion-pack1-20270101` · **schema**: `dpick-pack/fr-expansion-pack1-v1` · **version** 1.1.0
- **생성**: 2027-01-01 04:59 KST · **기준일**: 2027-01-01 · **상태**: staging-only
- **근거**: 다국어 SEO 감사(tmpwork/dpick-i18n-seo-audit-20261231.md) P0-1(다국어 검색 확장) — 고단가 유럽권 유입을 노린 프랑스어(/fr/) 검색 확장 1차 팩 스테이징
- **라이브**: 무변경. `dpick.net`·`data/manifest.json` 무변경, `modu-kr/dpick-assets` main에 두 파일만 추가하는 스테이징 커밋.
- **짝 파일**: `data/dpick-fr-expansion-pack1-20270101.json` (schema `dpick-pack/fr-expansion-pack1-v1`)
- **스냅샷**: 라이브 빌드 마커 `v20261230a193`, 2027-01-01 04:54~04:55 KST GET 확인

## 1. 한눈에

| 항목 | 수 |
|---|---:|
| newFrPages | 6 |
| guideDrafts | 5 |
| livingCostSpec | 1 |
| existingPagesToPatch | 18 |
| sitemapNewBlocks | 6 |
| sitemapPatchedBlocks | 18 |
| footerLinksSwitched | 6 |
| footerLinksPending | 3 |
| homeHubCards | 6 |

| 신규 fr URL | title(자) | ≤60 | description(자) | ≤155 | 본문 글자 | 표 | FAQ | 출처 |
|---|---:|---|---:|---|---:|---:|---:|---:|
| `/fr/esim-korea` | 48 | OK | 143 | OK | 13933 | 2 | 7 | 28 |
| `/fr/incheon-airport-to-seoul` | 55 | OK | 148 | OK | 17994 | 3 | 7 | 13 |
| `/fr/korea-convenience-store-guide` | 51 | OK | 144 | OK | 14095 | 3 | 7 | 12 |
| `/fr/korea-shopping-tax-refund` | 55 | OK | 148 | OK | 16619 | 4 | 7 | 12 |
| `/fr/korea-grand-sale-2027` | 53 | OK | 149 | OK | 9457 | 3 | 8 | 7 |
| `/fr/calc/living-cost` (스펙) | 53 | OK | 138 | OK | — | — | 8 | 45 |

## 2. 규격과 주의

- **hreflang**: 기존 규격 그대로 `fr`. `<html lang="fr">` · `og:locale` `fr_FR` · `og:locale:alternate` `ko_KR`, `en_US`, `th_TH` · JSON-LD `inLanguage` `fr-FR`
- **title 접미**: 신규 fr 페이지는 `| DPick.net` (감사 P2-1 라틴권 규칙). 기존 `/fr/` 홈 제목(117자)은 이번에 손대지 않는다.
- **x-default**: ko URL 유지(감사 P2-2 결정 대기와 무관).
- **날짜**: 신규 fr 페이지 `datePublished`·`dateModified` = `2027-01-01T00:00:00+09:00`, `isBasedOn`에 ko 원본 URL.
- **이미지**: 기존 실사 WebP 재사용(신규 이미지 0), 12개 URL 전수 200 확인. Article JSON-LD 이미지는 200이 확인된 단일 경로로 넣었다.
- **내부링크**: 이 팩에서 fr 페이지가 생기는 6개 URL과 `/fr/`만 연결한다. fr가 없는 `korea-transport`·`korea-travel-insurance`·`start-korea`는 404를 막기 위해 한국어 URL 유지.
- **컴플라이언스**: 가격 단정 표현(최상급)·금지 주제 계열·거주지명·PII·내부 명칭 0건(검사어 목록은 JSON `verification.compliance`). 제휴 고지(eSIM·생활비 페이지만 제휴 링크) 문구 유지, 그랜드세일·공항·편의점·세금환급은 "제휴 링크 없음" 명시.
- **언어 품질**: 프랑스어 문안은 en·ko 원문 사실을 그대로 옮겼고 금액은 프랑스식 표기(공백 천 단위 `35 000 wons`, 소수 쉼표 `1,5 Go`, `Go`·`Mbps`·`ARC` 유지)를 썼다. 인칭은 독자에게 말을 거는 `vous`로 통일했다.

## 3. 가이드 5종 초안 (fr)

### 3-1. `/fr/esim-korea` — Guide eSIM Corée

- **원본**: `https://dpick.net/esim-korea` · `https://dpick.net/en/esim-korea` · `https://dpick.net/th/esim-korea` (ko·en·th)
- **meta title** (48자): eSIM Corée 2026 : prix et activation | DPick.net
- **meta description** (143자): Comparatif eSIM Airalo 5 Go/7 j à 10 USD, Ubigi 10 Go/7 j à 12 USD et SIM aéroport 7 j à 35 000 wons. Débit réduit, numéro 010 et installation.
- **keywords**: eSIM Corée, SIM Corée, carte données Corée, Airalo Corée, Ubigi Corée, SIM aéroport Incheon, prix eSIM Corée, MVNO Corée
- **H1**: Comparatif eSIM Corée 2026 — prix 5 Go/7 jours et activation
- **요약(art-summary)**: Nous avons comparé les solutions internet en Corée au 21 décembre 2026 à partir des sites officiels : eSIM Airalo et Ubigi, SIM prépayées à l'aéroport de SKT, KT, LG U+ et forfaits MVNO mensuels pour étrangers. Pour les données uniquement, choisissez une eSIM ; pour un numéro coréen 010, choisissez l'offre d'un opérateur à l'aéroport.
- **핵심 포인트 6개** / **섹션 5개** / **표 2개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 28개**
- **본문 구조**:
  - `sec-choose` — Que choisir ? (문단, 문단, 문단, 표, 안내, 안내)
  - `sec-esim` — Airalo et Ubigi — prix et bridage (문단, 문단, 문단)
  - `sec-airport` — Les trois opérateurs à l'aéroport — quand il vous faut un numéro 010 (문단, 문단, 문단)
  - `sec-install` — Liste de vérification pour l'installation et l'activation (체크리스트)
  - `sec-mvno` — Forfaits MVNO mensuels pour long séjour — carte de séjour (ARC) requise (표, 문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/fr/esim-korea#faq`, `inLanguage` `fr-FR`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, fr 페이지 한글 토큰 0 목표).
- **관련 fr 가이드**: [Aéroport d'Incheon → Séoul — choisir son transport selon l'heure d'atterrissage](/fr/incheon-airport-to-seoul) / [Supérettes en Corée — T-money et détaxe immédiate en caisse](/fr/korea-convenience-store-guide) / [Guide du remboursement de TVA en Corée — Olive Young et duty-free](/fr/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 jours d'offres pour les visiteurs étrangers](/fr/korea-grand-sale-2027)
- **관련 fr 계산기**: [Calculer son coût de la vie mensuel en Corée](/fr/calc/living-cost)
- **공식 출처**: 28개 — JSON `guides[0].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-2. `/fr/incheon-airport-to-seoul` — Guide aéroport d'Incheon → Séoul

- **원본**: `https://dpick.net/incheon-airport-to-seoul` · `https://dpick.net/en/incheon-airport-to-seoul` · `https://dpick.net/th/incheon-airport-to-seoul` (ko·en·th)
- **meta title** (55자): Aéroport d'Incheon à Séoul : quel transport | DPick.net
- **meta description** (148자): AREX Express 13 000 wons (43–51 min), omnibus 4 750 wons, bus aéroport 17 000 wons, taxi et bus de nuit N6000. Choisir selon l'heure d'atterrissage.
- **keywords**: aéroport d'Incheon à Séoul, AREX, train aéroport Incheon, bus aéroport Incheon, taxi aéroport Incheon, bus de nuit Incheon, tarif AREX, transport Incheon
- **H1**: Aéroport d'Incheon → Séoul — choisir son transport selon l'heure d'atterrissage (AREX, bus, taxi, bus de nuit)
- **요약(art-summary)**: Le meilleur moyen de rejoindre Séoul dépend de votre heure d'atterrissage, de vos bagages et de votre hébergement. L'AREX Express coûte 13 000 wons pour un adulte et met 43 minutes jusqu'au terminal T1 et 51 minutes jusqu'au T2 ; l'omnibus coûte 4 750 wons de la gare de Séoul au T1 avec une carte de transport. Le bus navette aéroport coûte 17 000 wons vers le centre de Séoul, et les bus de nuit N6000, N6002, N6701 et N6703 circulent de 23 h 40 à 4 h 50. Le taxi démarre à 4 800 wons, avec une majoration de nuit de 20 à 40 % de 22 h à 4 h, et un tarif fixe vers Séoul de 70 000 à 95 000 wons. D'après les informations officielles d'AREX et de l'aéroport d'Incheon vérifiées le 22 décembre 2026.
- **핵심 포인트 6개** / **섹션 7개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 13개**
- **본문 구조**:
  - `sec-overview` — En bref (문단, 문단, 표, 안내)
  - `sec-by-time` — Choisir selon l'heure d'atterrissage (목록)
  - `sec-arex` — AREX Express et omnibus — différences et achat des billets (문단, 문단, 문단)
  - `sec-bus` — Bus navette aéroport — lignes, tarifs, paiement (문단, 문단, 문단)
  - `sec-taxi` — Taxi — compteur, majoration de nuit, tarif fixe par zone (문단, 문단, 문단, 표, 안내)
  - `sec-night` — Arrivée tardive — bus de nuit et calcul du dernier train (문단, 문단, 표, 안내)
  - `sec-after-landing` — Trois choses à faire dès l'atterrissage (목록, 안내)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/fr/incheon-airport-to-seoul#faq`, `inLanguage` `fr-FR`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, fr 페이지 한글 토큰 0 목표).
- **관련 fr 가이드**: [Comparatif eSIM Corée — prix et activation](/fr/esim-korea) / [Supérettes en Corée — acheter et recharger la T-money, détaxe immédiate](/fr/korea-convenience-store-guide) / [Guide du remboursement de TVA en Corée — Olive Young, duty-free](/fr/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 jours d'offres pour les visiteurs étrangers](/fr/korea-grand-sale-2027)
- **관련 fr 계산기**: [Calculer son coût de la vie mensuel en Corée](/fr/calc/living-cost)
- **공식 출처**: 13개 — JSON `guides[1].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-3. `/fr/korea-convenience-store-guide` — Guide des supérettes en Corée et de la T-money

- **원본**: `https://dpick.net/korea-convenience-store-guide` · `https://dpick.net/en/korea-convenience-store-guide` · `https://dpick.net/th/korea-convenience-store-guide` (ko·en·th)
- **meta title** (51자): Supérettes en Corée : T-money et détaxe | DPick.net
- **meta description** (144자): Quoi acheter chez CU, GS25, 7-Eleven : onigiris, lait à la banane, T-money 3 000 wons et détaxe dès 15 000 wons. Recharger la carte et plafonds.
- **keywords**: supérettes Corée, CU GS25 7-Eleven, où acheter T-money, recharger T-money, détaxe supérette, T-money Travel Card, snacks Corée, astuces voyage Corée
- **H1**: Supérettes en Corée — quoi acheter chez CU, GS25, 7-Eleven, la T-money et la détaxe immédiate en caisse
- **요약(art-summary)**: La plupart des supérettes coréennes sont ouvertes 24 h : même en arrivant tard, vous réglez en une visite l'eau, les snacks, les articles d'hygiène et une carte de transport. Le pays compte plus de 50 000 supérettes, et les trois grandes chaînes CU, GS25 et 7-Eleven exploitent environ 2 000 magasins proposant la détaxe immédiate en caisse (Tax Refund), concentrés dans les zones touristiques comme Séoul, Jeju et Busan. Ce guide ne bénéficie d'aucun parrainage de marque ni de lien d'affiliation et s'appuie sur des sources officielles et professionnelles vérifiées jusqu'au 22 décembre 2026.
- **핵심 포인트 6개** / **섹션 5개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-first-day` — Cinq choses à régler en supérette le premier jour (문단, 목록)
  - `sec-tmoney` — Comment acheter et recharger une T-money (문단, 문단, 표, 안내, 표, 안내, 표, 안내)
  - `sec-refund` — Détaxe immédiate en caisse — dès 15 000 wons en supérette (문단, 문단, 문단)
  - `sec-payment` — Paiement, astuces pratiques et magasins automatiques (문단, 문단)
  - `sec-brands` — À propos des marques et des enseignes (문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/fr/korea-convenience-store-guide#faq`, `inLanguage` `fr-FR`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, fr 페이지 한글 토큰 0 목표).
- **관련 fr 가이드**: [Guide du remboursement de TVA en Corée — Olive Young, duty-free](/fr/korea-shopping-tax-refund) / [Aéroport d'Incheon → Séoul — choisir son transport selon l'heure d'atterrissage](/fr/incheon-airport-to-seoul) / [Korea Grand Sale 2027 — 53 jours d'offres pour les visiteurs étrangers](/fr/korea-grand-sale-2027) / [Comparatif eSIM Corée — prix et activation](/fr/esim-korea)
- **관련 fr 계산기**: [Calculer son coût de la vie mensuel en Corée](/fr/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[2].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-4. `/fr/korea-shopping-tax-refund` — Guide shopping et remboursement de TVA en Corée

- **원본**: `https://dpick.net/korea-shopping-tax-refund` · `https://dpick.net/en/korea-shopping-tax-refund` · `https://dpick.net/th/korea-shopping-tax-refund` (ko·en·th)
- **meta title** (55자): Remboursement de TVA en Corée : Olive Young | DPick.net
- **meta description** (148자): Détaxe en Corée : remboursement immédiat dès 15 000 wons, max 1 000 000 wons par achat, 5 000 000 wons par séjour. Olive Young, duty-free, plafonds.
- **keywords**: remboursement TVA Corée, détaxe Corée, détaxe TVA Corée, détaxe Olive Young, boutiques duty-free Corée, plafond détaxe, shopping Corée, Tax Refund Corée
- **H1**: Guide du remboursement de TVA en Corée — Olive Young, boutiques duty-free et plafonds de détaxe immédiate
- **요약(art-summary)**: Il existe trois grands moyens de récupérer la TVA lors d'un shopping en Corée : la détaxe immédiate déduite en magasin, la détaxe ordinaire demandée en centre-ville ou à l'aéroport avant le départ, et les boutiques duty-free où la taxe n'est pas prélevée dès le départ. La détaxe immédiate s'applique de 15 000 wons à moins de 1 000 000 wons par achat, dans la limite de 5 000 000 wons par séjour, et les articles achetés en duty-free ne sont pas éligibles au remboursement. D'après l'Office du tourisme coréen, le service des douanes coréen, l'information juridique nationale et les annonces de CJ Olive Young vérifiées jusqu'au 22 décembre 2026.
- **핵심 포인트 6개** / **섹션 6개** / **표 4개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-eligible` — Qui peut obtenir un remboursement et sous quel délai (문단, 문단)
  - `sec-immediate` — Détaxe immédiate — déduite à la caisse (문단, 문단, 문단, 표, 안내)
  - `sec-general` — Détaxe ordinaire — centre-ville, aéroport, boîte aux lettres, téléphone (문단, 문단, 표, 안내)
  - `sec-dutyfree` — Duty-free et détaxe — quelle différence ? (표, 안내, 문단, 문단, 문단)
  - `sec-oliveyoung` — Shopping chez Olive Young — ce qu'il faut savoir (문단, 문단, 문단, 표, 안내)
  - `sec-checklist` — Liste de vérification avant de faire ses achats (체크리스트)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/fr/korea-shopping-tax-refund#faq`, `inLanguage` `fr-FR`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, fr 페이지 한글 토큰 0 목표).
- **관련 fr 가이드**: [Supérettes en Corée — acheter et recharger la T-money, détaxe immédiate](/fr/korea-convenience-store-guide) / [Aéroport d'Incheon → Séoul — choisir son transport selon l'heure d'atterrissage](/fr/incheon-airport-to-seoul) / [Korea Grand Sale 2027 — 53 jours d'offres pour les visiteurs étrangers](/fr/korea-grand-sale-2027) / [Comparatif eSIM Corée — prix et activation](/fr/esim-korea)
- **관련 fr 계산기**: [Calculer son coût de la vie mensuel en Corée](/fr/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[3].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-5. `/fr/korea-grand-sale-2027` — Korea Grand Sale 2027

- **원본**: `https://dpick.net/korea-grand-sale-2027` · `https://dpick.net/en/korea-grand-sale-2027` · `https://dpick.net/th/korea-grand-sale-2027` (ko·en·th)
- **meta title** (53자): Korea Grand Sale 2027 : 53 jours d'offres | DPick.net
- **meta description** (149자): Korea Grand Sale 2027 du 23-12-2026 au 13-02-2027, 53 jours, réservé aux visiteurs étrangers. Vols, hôtels, shopping, gastronomie, centre Myeongdong.
- **keywords**: Korea Grand Sale 2027, Korea Grand Sale, offres voyage Corée, centre d'accueil Myeongdong, shopping Corée 2027, Seollal Corée, événement touristique Corée, réductions visiteurs étrangers Corée
- **H1**: Korea Grand Sale 2027 — guide des 53 jours d'offres pour les visiteurs étrangers (23-12-2026 – 13-02-2027)
- **요약(art-summary)**: Korea Grand Sale 2027 se déroule du mercredi 23 décembre 2026 au samedi 13 février 2027, soit 53 jours. C'est un festival de shopping, de culture et de tourisme destiné aux visiteurs étrangers, avec des offres sur les billets d'avion et les transports, l'hébergement, le shopping, la restauration, la beauté et la santé, les expériences et les services pratiques. Le thème spécial de 2027 est la gastronomie.
- **핵심 포인트 6개** / **섹션 3개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 8개** / **주의 8개** / **공식 출처 7개**
- **본문 구조**:
  - `sec-facts` — Informations sur l'événement (vérifiées le 2026-12-22) (표)
  - `sec-benefits` — Catégories d'offres et où les vérifier (표, 안내)
  - `sec-welcome` — Comparatif des centres d'accueil — centre principal de Myeongdong et centres itinérants (표)
- **FAQPage JSON-LD**: 8문항, `@id` `https://dpick.net/fr/korea-grand-sale-2027#faq`, `inLanguage` `fr-FR`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, fr 페이지 한글 토큰 0 목표).
- **관련 fr 가이드**: [Aéroport d'Incheon → Séoul — choisir son transport selon l'heure d'atterrissage](/fr/incheon-airport-to-seoul) / [Comparatif eSIM Corée — prix et activation](/fr/esim-korea) / [Guide du remboursement de TVA en Corée — Olive Young, duty-free](/fr/korea-shopping-tax-refund) / [Supérettes en Corée — acheter et recharger la T-money, détaxe immédiate](/fr/korea-convenience-store-guide)
- **관련 fr 계산기**: [Calculer son coût de la vie mensuel en Corée](/fr/calc/living-cost)
- **공식 출처**: 7개 — JSON `guides[4].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

## 4. `/fr/calc/living-cost` 로컬라이즈 스펙

- **페이지 유형**: `guide-article template (/calc/<slug> SSR article, same template as /en/calc/living-cost and /th/calc/living-cost; no interactive input widget in SSR — verified 2027-01-01 KST)`
- **meta title** (53자): Coût de la vie en Corée 2026 et virements | DPick.net
- **meta description** (138자): Coût de la vie en Corée au 21-12-2026 : salaire minimum 2 156 880 wons/mois, 4 assurances, électricité·gaz·eau, loyer d'un studio à Séoul.
- **keywords**: coût de la vie Corée, dépenses mensuelles Corée, salaire minimum Corée 2026, loyer studio Séoul, 4 assurances Corée, virement Corée vers France, calculateur coût de la vie Corée
- **H1**: Guide du coût de la vie et des virements en Corée 2026 — combien reste-t-il du salaire
- **요약**: Pour les étrangers qui travaillent et vivent en Corée, synthèse de la structure des dépenses mensuelles d'après les sources officielles du 21 décembre 2026 : salaire minimum 2026 de 2 156 880 wons/mois, part salariale des 4 assurances prélevées sur le salaire, électricité·gaz de ville·eau·transport, loyer d'un studio à Séoul et frais, plafonds des virements depuis la Corée.
- **JSON-LD**(`jsonLd`): `articleFaqGraph` = Article(`#article`, `inLanguage` `fr-FR`, `isBasedOn` ko 원본) + FAQPage(`#faq`, 8문항) + 별도 `breadcrumbList`(`#breadcrumb`)
- **UI 문자열(fr) 34개** — 템플릿 크롬: langbar 라벨(`Langue` / `Français`), breadcrumb(`Accueil DPick`), 배지, kicker, `Mis à jour`, `Rédaction DPick`, `8 min de lecture`, `Partager`·`Lien copié`·복사 실패 문구, `Points clés`, 제휴 링크 라벨·CTA·안내, `À vérifier`, `Questions fréquentes`, `Sources officielles`, `Guides utiles`, `Calculateur associé`, `Retour à l'accueil DPick`, footer 제목, 이미지 alt·IA 고지, 오류 문구, 새 창 문구. JSON `livingCost.uiStrings`.
- **본문 번역 재사용**: La traduction française du corps de l'article (titres, introduction, points clés, tableaux, paragraphes, réponses FAQ, sources) existe déjà dans le dictionnaire fr (clé ko → valeur fr). Pour publier la page SSR /fr/calc/living-cost, reprendre ces valeurs telles quelles et construire les sections selon les titres de bodySectionKeys.
  - 원문 키 목록: `tmpwork/pages-i18n-20261225/live/i18n/fr.calculators.json + fr.ui.json (ko key → fr value)`
  - 커버리지: Sur 529 nœuds de texte visibles de la page ko living-cost, 463 (87,5 %) correspondent à une clé du dictionnaire fr (vérifié le 2027-01-01). Les écarts sont : libellés de langues (ไทย/English), nombres en pourcentage, noms propres de services (WireBarley·Hanpass·E9pay·SentBe), éléments de chrome (오락실, Sponsored, © 2026…, liens de pied de page) et titres de liens non traduits.
  - 섹션 제목(ko→fr, 12개): 한 달 생활비 계산 순서→Ordre de calcul des dépenses mensuelles / 2026년 최저임금과 급여 공제→Salaire minimum 2026 et cotisations salariales / 주거비 — 월세·관리비·보증금→Frais de logement — loyer, charges, dépôt / 전기·가스·수도·휴대폰·교통→Électricité · gaz · eau · téléphonie mobile · transport / 해외송금 — 수수료보다 최종 수취액→Virement international — le montant reçu avant les frais / 월급 250만원·서울 원룸 가정 예시→Exemple avec un salaire mensuel de 2,5 M won et un studio à Séoul / 공식 확인처→Vérification officielle / 꼭 확인하세요→À vérifier / 자주 묻는 질문→Questions fréquentes / 공식 출처→Sources officielles / 관련 계산기→Calculateur associé / 함께 보면 좋은 가이드→Guides utiles
- **FAQPage JSON-LD 8문항**: Q1~Q5·Q8은 원문 사실 그대로. Q6은 프랑스/EU 독자용 일반 사실로, Q7(4대보험)은 태국 국적 기준 문장을 삭제한 국적 중립 안내로 교체(아래 주의).
- **⚠ 프랑스/EU 노선 주의**: La partie virements internationaux du corps ko·en·th repose sur des chiffres propres à la route Corée→Thaïlande (E9pay 5 000 wons par virement vers un compte thaïlandais, virement 100 bahts de Shinhan Bank, cours du baht thaïlandais de la 764e séance de KB…). Le lecteur francophone a besoin de la route Corée→France/UE. Le dictionnaire fr (fr.calculators.json) a déjà traduit tels quels ces passages thaïlandais en français (avec baht et THB) — il ne faut absolument pas publier ces passages tels quels pour /fr/.
  - 재사용 가능한 확인 사실: Hanpass : frais de 0 à 5 000 wons maximum par opération (variable selon le pays et le mode de réception, à voir dans l'application), environ 3 minutes en moyenne, sans frais d'intermédiaire ni de réception / WireBarley : selon l'article du 08-09-2026, envoi depuis la Corée sans frais à partir de 500 000 wons, jusqu'à 5 000 wons en dessous de 500 000 wons ; envoi de Corée vers la Chine, la Thaïlande et l'Inde traité en temps réel (rapport) / SentBe : plafond pour les étrangers et les ressortissants coréens non-résidents de 5 000 USD par opération · 50 000 USD par an / Wise : impossible d'envoyer directement depuis un compte bancaire en wons coréens vers une devise étrangère / Les frais de virement comprennent 3 éléments : frais + écart de change (spread) + frais de réception → comparer le montant final reçu · le taux effectif
  - 발행 전 재확인: Reconfirmer avant publication les pages officielles de frais·plafonds·taux de chaque service (Hanpass·WireBarley·E9pay·SentBe·banques) pour la route Corée→France/UE, et remplacer le tableau de la route Thaïlande dans le corps fr par les chiffres de la route France/UE / Aucune donnée de frais/plafond de la route France/UE chez E9pay n'est vérifiée / Aucune donnée de frais/taux de la route France/UE par banque n'est vérifiée (la 764e séance de KB concerne le baht thaïlandais et doit être supprimée) / Remplacer dans livingCost.sources les 4 sources propres à la route Corée→Thaïlande (WireBarley Thaïlande, guide Hanpass Thaïlande, avis de change du baht thaïlandais de KB, virement de 100 bahts de Shinhan) par les pages officielles de la route Corée→France/UE — elles sont déplacées dans livingCost.excludedThailandSources
  - 상태: La FAQ Q6 et la meta description fr n'utilisent que des faits généraux vérifiés. Tant que les chiffres de la route France/UE ne sont pas renseignés, ne pas publier le tableau des virements du corps fr et ne pas traduire tels quels les tableaux de prix ko/en/th.
- **주의 문구 5개**·**공식 출처 45개**(원문 상속, 프랑스/EU 노선 수치 아님). 태국 노선 전용 출처 4건은 `excludedThailandSources`로 분리(프랑스/EU 노선 발행 전 FR-1 재확인 필요).

## 5. 반영 스니펫

### 5-1. 신규 fr 페이지 `<head>` (canonical + hreflang)

```html
<!-- /fr/esim-korea -->
<link rel="canonical" href="https://dpick.net/fr/esim-korea" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea" />
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/esim-korea" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />
<!-- /fr/incheon-airport-to-seoul -->
<link rel="canonical" href="https://dpick.net/fr/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/incheon-airport-to-seoul" />
<!-- /fr/korea-convenience-store-guide -->
<link rel="canonical" href="https://dpick.net/fr/korea-convenience-store-guide" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-convenience-store-guide" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-convenience-store-guide" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-convenience-store-guide" />
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/korea-convenience-store-guide" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-convenience-store-guide" />
<!-- /fr/korea-shopping-tax-refund -->
<link rel="canonical" href="https://dpick.net/fr/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-shopping-tax-refund" />
<!-- /fr/korea-grand-sale-2027 -->
<link rel="canonical" href="https://dpick.net/fr/korea-grand-sale-2027" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-grand-sale-2027" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-grand-sale-2027" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-grand-sale-2027" />
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/korea-grand-sale-2027" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-grand-sale-2027" />
<!-- /fr/calc/living-cost -->
<link rel="canonical" href="https://dpick.net/fr/calc/living-cost" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/calc/living-cost" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/calc/living-cost" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/calc/living-cost" />
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/calc/living-cost" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/calc/living-cost" />
```

### 5-2. 기존 ko·en·th 18개 페이지에 추가할 줄

- 각 페이지 `<head>`의 `x-default` 줄 **바로 앞**에 1줄 삽입 (`headExistingPagesAddFrLine`, 18건):

```html
<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/<slug>" />
```

- 예시(`https://dpick.net/esim-korea`):
  - 앞: `<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />`
  - 추가: `<link rel="alternate" hreflang="fr" href="https://dpick.net/fr/esim-korea" />`

### 5-3. sitemap.xml — 신규 fr 블록 6개

```xml
<url>
    <loc>https://dpick.net/fr/esim-korea</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="fr" href="https://dpick.net/fr/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea"/>
  </url>
<!-- 나머지 5개는 JSON snippets.sitemapNewFrBlocks.blocks -->
```

- 블록 목록: `https://dpick.net/fr/esim-korea`, `https://dpick.net/fr/incheon-airport-to-seoul`, `https://dpick.net/fr/korea-convenience-store-guide`, `https://dpick.net/fr/korea-shopping-tax-refund`, `https://dpick.net/fr/korea-grand-sale-2027`, `https://dpick.net/fr/calc/living-cost`
- 기존 ko·th·en 18개 블록에는 `x-default` 줄 앞에 `<xhtml:link rel="alternate" hreflang="fr" href="https://dpick.net/fr/<slug>"/>` 1줄 추가 + lastmod `2027-01-01` 권장. sitemap.xml 및 sitemap-index.xml의 sitemap.xml lastmod를 2027-01-01로 갱신.

### 5-4. 언어 전환 바 (`mp-langbar`)

- 신규 fr 페이지(예: esim-korea):

```html
<nav class="mp-langbar" aria-label="Langue"><a href="/esim-korea" hreflang="ko" lang="ko">한국어</a><a href="/th/esim-korea" hreflang="th" lang="th">ไทย</a><a href="/en/esim-korea" hreflang="en" lang="en">English</a><a href="/fr/esim-korea" hreflang="fr" lang="fr" aria-current="page">Français</a></nav>
```

- 기존 페이지에는 `</nav>` 앞에 `<a href="/fr/<slug>" hreflang="fr" lang="fr">Français</a>` 1줄 추가. ja·zh·vi 팩이 함께 들어오면 그 링크를 fr 앞에 둔다.
- ⚠ 그랜드세일 페이지는 전용 템플릿이라 `mp-langbar`가 없다(확인). fr 그랜드세일 페이지에 신설하고 기존 3개 언어 페이지에도 함께 넣어야 한다.

### 5-5. `/fr/` footer-guides (로컬라이즈 href)

```html
<nav class="footer-guides" aria-label="Contenus et guides DPick.net">
        <span class="fg-title">Contenus DPick.net</span>
        <a href="/playground">Aire de jeux</a>
        <a href="/recipe">Recette</a>
        <a href="/hobby">Loisirs</a>
        <a href="/festival">Festivals</a>
        <a href="/fr/korea-grand-sale-2027">Grande vente de Corée 2027</a>
        <a href="/pickle">Invitation Pickle · Muse</a>
      </nav>
      <nav class="footer-guides" aria-label="Guide vie à l'étranger · en Corée">
        <span class="fg-title">Guide vie à l'étranger · en Corée</span>
        <a href="/fr/calc/living-cost">Calcul des dépenses mensuelles en Corée</a>
        <a href="/fr/esim-korea">Comparaison eSIM Corée</a>
        <a href="/korea-transport">Aéroport d'Incheon → Séoul : transports et cartes</a>
        <a href="/korea-travel-insurance">Assurance voyage Corée</a>
        <a href="/start-korea">Liste des 90 premiers jours en Corée</a>
        <a href="/fr/incheon-airport-to-seoul">Guide de déplacement de l'aéroport d'Incheon à Séoul</a>
        <a href="/fr/korea-shopping-tax-refund">Shopping et remboursement de TVA en Corée</a>
        <a href="/fr/korea-convenience-store-guide">Guide des supérettes en Corée</a>
      </nav>
```

- 치환 6건: `/calc/living-cost`→`/fr/calc/living-cost` / `/esim-korea`→`/fr/esim-korea` / `/incheon-airport-to-seoul`→`/fr/incheon-airport-to-seoul` / `/korea-shopping-tax-refund`→`/fr/korea-shopping-tax-refund` / `/korea-convenience-store-guide`→`/fr/korea-convenience-store-guide` / `/korea-grand-sale-2027`→`/fr/korea-grand-sale-2027`
- 유지(2차 팩 대기) 3건: `/korea-transport`(Aéroport d'Incheon → Séoul : transports et cartes) / `/korea-travel-insurance`(Assurance voyage Corée) / `/start-korea`(Liste des 90 premiers jours en Corée)
- 라벨 수정: `/korea-shopping-tax-refund` "Shopping en Corée·Remboursement de TVA"→"Shopping et remboursement de TVA en Corée"
- `fg-title` 섹션 제목 2줄(`Contenus DPick.net`·`Guide vie à l'étranger · en Corée`)을 포함해 라이브 `/fr/` footer와 같은 구조다(2027-01-01 확인). 통째 교체용으로 써도 제목이 사라지지 않는다.

### 5-6. `/fr/` 홈 "Guides voyage · vie quotidienne en Corée" 허브 섹션

```html
<section class="container section-block fr-guide-hub" id="frGuideHub" aria-labelledby="frGuideHubTitle">
      <div class="section-head">
        <h2 class="section-title" id="frGuideHubTitle">Guides voyage · vie quotidienne en Corée</h2>
        <p class="section-desc">Guides en français sur l'arrivée, les transports, internet, le shopping, la détaxe et le coût de la vie en Corée.</p>
      </div>
      <div class="fr-guide-grid">
        <a class="fr-guide-card" href="/fr/incheon-airport-to-seoul"><strong>Aéroport d'Incheon → Séoul</strong><span>Choisir AREX, bus aéroport, taxi et bus de nuit selon l'heure d'atterrissage</span></a>
        <a class="fr-guide-card" href="/fr/esim-korea"><strong>Comparatif eSIM Corée</strong><span>Prix, bridage et activation d'Airalo, Ubigi et de la SIM aéroport</span></a>
        <a class="fr-guide-card" href="/fr/korea-convenience-store-guide"><strong>Supérettes en Corée</strong><span>Quoi acheter chez CU·GS25·7-Eleven, acheter et recharger la T-money, détaxe immédiate</span></a>
        <a class="fr-guide-card" href="/fr/korea-shopping-tax-refund"><strong>Shopping et détaxe en Corée</strong><span>Olive Young, boutiques duty-free, détaxe immédiate et plafonds</span></a>
        <a class="fr-guide-card" href="/fr/korea-grand-sale-2027"><strong>Korea Grand Sale 2027</strong><span>53 jours d'offres (jusqu'au 13-02-2027) et centre d'accueil de Myeongdong</span></a>
        <a class="fr-guide-card" href="/fr/calc/living-cost"><strong>Calculer son coût de la vie en Corée</strong><span>Salaire minimum, 4 assurances, loyer, électricité et eau, virements</span></a>
      </div>
    </section>
```

- 위치: `/fr/ home — inside <main>, after the feed and before <footer class="site-footer">`
- CSS: `.fr-guide-hub .fr-guide-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px} .fr-guide-card{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:16px;background:var(--card,#fff);border:1px solid var(--line,#e5e7eb);text-decoration:none} .fr-guide-card strong{font-size:16px} .fr-guide-card span{font-size:13px;color:var(--muted,#6b7280)} (기존 홈 카드 토큰에 맞춰 조정)`
- 홈 언어 전환 바(감사 P2-3): `<nav class="mp-langbar" aria-label="Langue"><a href="/" hreflang="ko" lang="ko">한국어</a><a href="/en/" hreflang="en" lang="en">English</a><a href="/th/" hreflang="th" lang="th">ไทย</a><a href="/fr/" hreflang="fr" lang="fr" aria-current="page">Français</a></nav>`

## 6. 검증

- **title ≤60·description ≤155**: /fr/esim-korea 48/143, /fr/incheon-airport-to-seoul 55/148, /fr/korea-convenience-store-guide 51/144, /fr/korea-shopping-tax-refund 55/148, /fr/korea-grand-sale-2027 53/149, /fr/calc/living-cost 53/138
- **JSON-LD**: Article·BreadcrumbList·FAQPage 6개 페이지 모두 생성, FAQ 문항 수 /fr/esim-korea:7, /fr/incheon-airport-to-seoul:7, /fr/korea-convenience-store-guide:7, /fr/korea-shopping-tax-refund:7, /fr/korea-grand-sale-2027:8, /fr/calc/living-cost:8
- **hreflang**: 신규 6개 + 기존 패치 18개, 코드 순서 `ko·th·en·fr·x-default` (ja·zh·vi 팩 반영 시 ja·zh·vi를 fr 앞에) — 역방향 누락 0 구조.
- **금지어**: 0건 0 (가격 단정 최상급·내부 명칭 25개, 금지 주제 계열 12개, 거주지명 6개 검사)
- **거주지명 예외**: `livingCost.sources[8]`(gjcity.go.kr, 라이브 `/en/calc/living-cost` 상속 공공기관 출처) 1건 — 원문 도시명이 검사어라 프랑스어 중립 표기로 바꾸고 URL만 유지. 공개 fr 문안 내 거주지명 노출 0건(`verification.compliance.residenceException`).
- **PII**: 이메일 0·휴대전화 0·주민번호 0
- **검사 범위**: 발행될 fr 문안 전체(가이드 5종 메타·본문·표·FAQ·출처 이름 + living-cost 스펙 + fr 스니펫 라벨) (87448자)
- **CDN 일치**: 푸시 후 raw@commit·jsDelivr@commit·jsDelivr@main·GitHub Pages 4경로 sha256 일치, `manifest.json` sha256 불변 확인 → `push_result.json`·`cdn_verification.json`

### 발견·수정 권장 (이 팩 범위 밖)

- 기존 en/ko 가이드 3종(incheon-airport-to-seoul, korea-convenience-store-guide, korea-shopping-tax-refund)과 /en/calc/living-cost의 Article JSON-LD image URL이 중복 경로(/assets/img/articles/assets/img/…)로 404다. 이 팩의 fr JSON-LD는 200인 단일 경로로 넣었다. 기존 페이지 수정은 이 팩 범위 밖(발행 시 함께 고칠 것을 권장).
- 그랜드세일 페이지는 mp-langbar 컴포넌트가 없다(전용 템플릿, 확인 2027-01-01).
- ko/en/th living-cost 본문의 해외송금 수치는 한국→태국 노선 전용이다 — fr 사전(fr.calculators.json)도 이 태국 노선 문장을 그대로 프랑스어로 번역해 두었다(baht·THB·E9pay 태국 계좌 등). fr로 발행하기 전에 프랑스/유럽 노선 공식 수치로 교체해야 한다(livingCost.corridorNote).
- 확인 2027-01-01: /fr/ 홈 footer는 이미 프랑스어 번역이 있으나 href 9개가 한국어 URL이고, 라벨 "Shopping en Corée·Remboursement de TVA"는 가운뎃점 표기가 어색해 snippets.footer.labelFixes에 정리 라벨을 넣었다(의미 오류는 없음).

## 7. 열린 것

- **FR-1** living-cost 해외송금 섹션 프랑스/EU 노선 수치 재확인(공식 페이지) — ['Reconfirmer avant publication les pages officielles de frais·plafonds·taux de chaque service (Hanpass·WireBarley·E9pay·SentBe·banques) pour la route Corée→France/UE, et remplacer le tableau de la route Thaïlande dans le corps fr par les chiffres de la route France/UE', "Aucune donnée de frais/plafond de la route France/UE chez E9pay n'est vérifiée", "Aucune donnée de frais/taux de la route France/UE par banque n'est vérifiée (la 764e séance de KB concerne le baht thaïlandais et doit être supprimée)", 'Remplacer dans livingCost.sources les 4 sources propres à la route Corée→Thaïlande (WireBarley Thaïlande, guide Hanpass Thaïlande, avis de change du baht thaïlandais de KB, virement de 100 bahts de Shinhan) par les pages officielles de la route Corée→France/UE — elles sont déplacées dans livingCost.excludedThailandSources']
- **FR-2** korea-transport · korea-travel-insurance · start-korea 3종 fr 확장은 2차 팩 — 이번 footer·허브는 404 방지를 위해 이 3개 링크를 한국어 URL로 유지한다.
- **FR-3** ja·zh·vi·fr 확장 팩 hreflang 교차 — 여러 팩이 같은 사이트맵에 함께 들어오면 각 페이지 hreflang·사이트맵 순서를 ko·th·en·ja·zh·vi·fr·x-default로 맞춘다. 단독 반영 시에는 각 팩의 fr(또는 ja·zh·vi) 줄만 추가.
- **FR-4** 그랜드세일 전용 템플릿에 mp-langbar 없음 — fr 그랜드세일 페이지에 언어 전환 컴포넌트를 신설하고 기존 ko/en/th 그랜드세일 페이지에도 추가.
- **FR-5** 기존 3개 가이드 + living-cost Article image URL 중복 경로 404 — 이 팩의 fr 이미지 URL은 200 확인. 기존 페이지는 별도 수정 필요.
- **FR-6** sitemap.xml lastmod·sitemap-index 갱신 — 신규 6개 + 수정 18개 블록 lastmod 2027-01-01, sitemap-index의 sitemap.xml lastmod 2027-01-01.
- **FR-7** /fr/ 홈 footer 라벨 표기 정리 — snippets.footer.labelFixes 참조 — /korea-shopping-tax-refund 라벨을 "Shopping et remboursement de TVA en Corée"로.
- **FR-8** fr body 사전의 태국 노선 송금 문장 교체 — fr.calculators.json의 한국→태국 송금 문장(바트·E9pay 태국·신한 100바트·KB 764회차 THB)은 fr 페이지에 그대로 쓰지 말고 프랑스/유럽 노선으로 교체.
- **FR-9** fr 사전 커버리지 87.5% — 미일치 크롬 문자열 — ko living-cost 가시 텍스트 노드 529개 중 463개만 fr 사전 키와 일치. 나머지(오락실, Sponsored, © 2026…, 일부 링크 제목, 전월세 전환율 계산기·단위가격·묶음할인 계산기 링크명 등)는 발행 시 fr로 새로 번역하거나 공통 파셜 번역을 추가해야 한다.

