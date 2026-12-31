# 🇨🇳 dpick.net 中文（简体）/zh/ 检索扩充 第一批 落地页数据包 — 스테이징

- **packId**: `dpick-zh-expansion-pack1-20270101` · **schema**: `dpick-pack/zh-expansion-pack1-v1` · **version** 1.1.0
- **생성**: 2027-01-01 04:47 KST · **기준일**: 2027-01-01 · **상태**: staging-only
- **근거**: 다국어 SEO 감사(tmpwork/dpick-i18n-seo-audit-20261231.md) P0-1(다국어 검색 확장) — 일본어(/ja/) 다음 우선순위인 중국어 간체(/zh/) 확장 1차 팩 스테이징
- **라이브**: 무변경. `dpick.net`·`data/manifest.json` 무변경, `modu-kr/dpick-assets` main에 두 파일만 추가하는 스테이징 커밋.
- **짝 파일**: `data/dpick-zh-expansion-pack1-20270101.json` (schema `dpick-pack/zh-expansion-pack1-v1`)
- **스냅샷**: 라이브 빌드 마커 `v20261230a193`, 2027-01-01 04:44~04:46 KST GET 확인

## 1. 한눈에

| 항목 | 수 |
|---|---:|
| newZhPages | 6 |
| guideDrafts | 5 |
| livingCostSpec | 1 |
| existingPagesToPatch | 18 |
| sitemapNewBlocks | 6 |
| sitemapPatchedBlocks | 18 |
| footerLinksSwitched | 6 |
| footerLinksPending | 3 |
| homeHubCards | 6 |

| 신규 zh URL | title(자) | ≤60 | description(자) | ≤155 | 본문 글자 | 표 | FAQ | 출처 |
|---|---:|---|---:|---|---:|---:|---:|---:|
| `/zh/esim-korea` | 49 | OK | 115 | OK | 5730 | 2 | 7 | 28 |
| `/zh/incheon-airport-to-seoul` | 33 | OK | 152 | OK | 6832 | 3 | 7 | 13 |
| `/zh/korea-convenience-store-guide` | 44 | OK | 110 | OK | 4273 | 3 | 7 | 12 |
| `/zh/korea-shopping-tax-refund` | 42 | OK | 128 | OK | 5074 | 4 | 7 | 12 |
| `/zh/korea-grand-sale-2027` | 33 | OK | 118 | OK | 2906 | 3 | 8 | 7 |
| `/zh/calc/living-cost` (스펙) | 33 | OK | 105 | OK | — | — | 8 | 45 |

## 2. 규격과 주의

- **hreflang**: 기존 규격 그대로 `zh` (감사 P2-5: `hreflang="zh"` ↔ `<html lang="zh-CN">`). hreflang을 `zh-Hans`·`zh-CN`으로 바꾸지 않는다 — 홈 11종·피클 33개 URL·사이트맵 161개 그룹이 전부 `zh`로 통일돼 있어, zh만 바꾸면 상호참조가 깨진다. 전면 개편은 별도 작업.
- **html lang**: `zh-CN` · `og:locale`: `zh_CN` · `og:locale:alternate`: `ko_KR`, `th_TH`, `en_US` · JSON-LD `inLanguage`: `zh-CN`
- **title 접미**: 신규 zh 페이지는 `| DPick` (감사 P2-1 권장). 기존 `/zh/` 홈 제목의 `DPick 迪皮克 — …`는 이번에 손대지 않는다. 새 본문에서는 브랜드를 `DPick`·`DPick.net`만 쓴다.
- **x-default**: ko URL 유지(감사 P2-2 결정 대기와 무관).
- **날짜**: 신규 zh 페이지 `datePublished`·`dateModified` = `2027-01-01T00:00:00+09:00`, `isBasedOn`에 ko 원본 URL.
- **이미지**: 기존 실사 WebP 재사용(신규 이미지 0). 단, Article JSON-LD 이미지는 200이 확인된 단일 경로로 넣었다(아래 6장 참고).
- **내부링크**: 이 팩에서 zh 페이지가 생기는 6개 URL과 `/zh/`만 연결한다. zh가 없는 `korea-transport`·`korea-travel-insurance`·`start-korea`는 404를 막기 위해 한국어 URL 유지.
- **컴플라이언스**: 가격 단정 표현·금지 주제 계열·거주지명(ko·zh)·PII·내부 명칭 0건(검사어 목록은 JSON `verification.compliance`). 영문 검사어 Gwangju·gjcity는 원문 상속 공공기관 출처 1건만 예외로 명시. 제휴 고지(eSIM·생활비 페이지만 제휴 링크) 문구 유지, 그랜드세일·공항·편의점·세금환급은 "제휴 링크 없음" 명시.

## 3. 가이드 5종 초안 (zh)

### 3-1. `/zh/esim-korea` — 韩国 eSIM 指南

- **원본**: `https://dpick.net/esim-korea` · `https://dpick.net/en/esim-korea` · `https://dpick.net/th/esim-korea` (ko·en·th)
- **meta title** (49자): 韩国 eSIM 对比 2026 — Airalo·Ubigi 与机场 SIM 价格 | DPick
- **meta description** (115자): 韩国上网怎么选：Airalo 5GB/7天 US$10、Ubigi 10GB/7天 US$12，三大运营商机场 7 天 LTE 为 35,000 韩元。限速规则、010 号码与开通步骤一次看清。2026-12-21 核对官方资料。
- **keywords**: 韩国 eSIM, 韩国电话卡, 韩国上网卡, Airalo 韩国, Ubigi 韩国, 仁川机场 SIM, 韩国 eSIM 价格, 韩国 MVNO
- **H1**: 韩国 eSIM 对比 2026 — 5GB/7天价格与开通方法
- **요약(art-summary)**: 我们以各官方页面为准，在 2026 年 12 月 21 日对比了韩国上网方案：Airalo 和 Ubigi 的 eSIM、SKT·KT·LG U+ 的机场预付费 SIM，以及面向外国人的 MVNO 月租套餐。只需要流量就选 eSIM；需要韩国 010 号码就选运营商的机场产品。
- **핵심 포인트 6개** / **섹션 5개** / **표 2개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 28개**
- **본문 구조**:
  - `sec-choose` — 该选哪一种？ (문단, 문단, 문단, 표, 안내, 안내)
  - `sec-esim` — Airalo 与 Ubigi — 价格和限速规则 (문단, 문단, 문단)
  - `sec-airport` — 机场三大运营商 — 什么时候需要 010 号码 (문단, 문단, 문단)
  - `sec-install` — 安装与激活检查清单 (체크리스트)
  - `sec-mvno` — 长期停留的 MVNO 月租 — 需要外国人登录证（ARC） (표, 문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/zh/esim-korea#faq`, `inLanguage` `zh-CN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, zh 페이지 한글 토큰 0 목표).
- **관련 zh 가이드**: [仁川机场到首尔 — 按到达时间选交通方式](/zh/incheon-airport-to-seoul) / [韩国便利店指南 — T-money 购买充值与即时退税](/zh/korea-convenience-store-guide)
- **관련 zh 계산기**: [韩国月生活费计算 — 最低工资·四大保险·房租·汇款](/zh/calc/living-cost)
- **공식 출처**: 28개 — JSON `guides[0].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-2. `/zh/incheon-airport-to-seoul` — 仁川机场 → 首尔指南

- **원본**: `https://dpick.net/incheon-airport-to-seoul` · `https://dpick.net/en/incheon-airport-to-seoul` · `https://dpick.net/th/incheon-airport-to-seoul` (ko·en·th)
- **meta title** (33자): 仁川机场到首尔 — 按到达时间选交通方式 2026 | DPick
- **meta description** (152자): 按落地时间选路线：AREX 直通列车 13,000 韩元（43 分钟）、普通列车 4,750 韩元（59 分钟）、机场大巴 17,000 韩元、深夜巴士 N6000·N6002·N6701·N6703，出租车起步价 4,800 韩元与固定价 70,000~95,000 韩元。2026-12-22 核对。
- **keywords**: 仁川机场到首尔, 仁川机场 机场铁路 AREX, AREX 票价, 仁川机场大巴 票价, 仁川机场 深夜巴士 N6000, 仁川机场 出租车 费用, 国际出租车 固定价, 首尔站 机场铁路
- **H1**: 仁川机场到首尔 — 按到达时间选交通方式（AREX·机场大巴·出租车·深夜巴士）
- **요약(art-summary)**: 去首尔怎么走最合适，取决于落地时间、行李多少和住在哪里。AREX 直通列车成人 13,000 韩元，到 T1 需 43 分钟、T2 需 51 分钟；普通列车用交通卡从首尔站到 T1 为 4,750 韩元；机场大巴到首尔市中心 17,000 韩元；深夜巴士 N6000、N6002、N6701、N6703 在 23:40~04:50 之间发车。出租车起步价 4,800 韩元，22:00~04:00 夜间加成 20~40%，到首尔的固定价为 70,000~95,000 韩元。内容以 2026 年 12 月 22 日核对的 AREX 与仁川机场官方信息为准。
- **핵심 포인트 6개** / **섹션 7개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 13개**
- **본문 구조**:
  - `sec-overview` — 一眼看懂 (문단, 문단, 표, 안내)
  - `sec-by-time` — 按到达时间选 (목록)
  - `sec-arex` — AREX 直通列车与普通列车的区别和购票 (문단, 문단, 문단)
  - `sec-bus` — 机场大巴（豪华巴士）— 路线、票价、支付 (문단, 문단, 문단)
  - `sec-taxi` — 出租车 — 打表价、夜间加成、区域固定价 (문단, 문단, 문단, 표, 안내)
  - `sec-night` — 深夜到达 — 深夜巴士与末班车 (문단, 문단, 표, 안내)
  - `sec-after-landing` — 落地后立刻要做的三件事 (목록)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/zh/incheon-airport-to-seoul#faq`, `inLanguage` `zh-CN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, zh 페이지 한글 토큰 0 목표).
- **관련 zh 가이드**: [韩国便利店指南 — T-money 购买充值与即时退税](/zh/korea-convenience-store-guide) / [韩国购物退税指南 — Olive Young、免税店与退税额度](/zh/korea-shopping-tax-refund) / [2027 韩国购物季 — 53 天优惠指南](/zh/korea-grand-sale-2027) / [韩国 eSIM 对比 — 价格与开通方法](/zh/esim-korea)
- **관련 zh 계산기**: [韩国月生活费计算 — 最低工资·四大保险·房租·汇款](/zh/calc/living-cost)
- **공식 출처**: 13개 — JSON `guides[1].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-3. `/zh/korea-convenience-store-guide` — 韩国便利店·T-money 指南

- **원본**: `https://dpick.net/korea-convenience-store-guide` · `https://dpick.net/en/korea-convenience-store-guide` · `https://dpick.net/th/korea-convenience-store-guide` (ko·en·th)
- **meta title** (44자): 韩国便利店指南 2026 — CU·GS25·T-money 与即时退税 | DPick
- **meta description** (110자): 外国游客在韩国便利店（CU、GS25、7-Eleven）买什么：即食餐、零食、K-beauty、旅行用品，T-money 与旅游卡的购买和充值方法，以及 15,000 韩元起现场即时退税规则。2026-12-22 核对。
- **keywords**: 韩国便利店, CU GS25 7-Eleven, 韩国便利店 零食, T-money 购买 充值, T-money 旅游卡, 便利店 即时退税, 韩国 即时退税, 韩国旅行 必备
- **H1**: 韩国便利店全攻略 — 在 CU、GS25、7-Eleven 买什么、T-money 与即时退税
- **요약(art-summary)**: 韩国大部分便利店 24 小时营业，晚到也能在一个地方解决水、零食、洗漱用品和交通卡。全国便利店超过 5 万家，CU、GS25、7-Eleven 三大连锁中约 2,000 家提供现场即时退税（Tax Refund），集中在首尔、济州、釜山等游客区。本指南没有品牌赞助或联盟链接，使用截至 2026 年 12 月 22 日核对的官方与业界资料。
- **핵심 포인트 6개** / **섹션 5개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-first-day` — 第一天在便利店解决的 5 件事 (문단, 목록)
  - `sec-tmoney` — T-money 怎么买、怎么充值 (문단, 문단, 표, 안내, 표, 표, 안내)
  - `sec-refund` — 现场即时退税 — 便利店 15,000 韩元起 (문단, 문단, 문단)
  - `sec-payment` — 支付、实用提示与无人店 (문단, 문단)
  - `sec-brands` — 关于品牌与商标 (문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/zh/korea-convenience-store-guide#faq`, `inLanguage` `zh-CN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, zh 페이지 한글 토큰 0 목표).
- **관련 zh 가이드**: [韩国购物退税指南 — Olive Young、免税店与退税额度](/zh/korea-shopping-tax-refund) / [仁川机场到首尔 — 按到达时间选交通方式](/zh/incheon-airport-to-seoul) / [2027 韩国购物季 — 53 天优惠指南](/zh/korea-grand-sale-2027) / [韩国 eSIM 对比 — 价格与开通方法](/zh/esim-korea)
- **관련 zh 계산기**: [韩国月生活费计算 — 最低工资·四大保险·房租·汇款](/zh/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[2].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-4. `/zh/korea-shopping-tax-refund` — 韩国购物·退税指南

- **원본**: `https://dpick.net/korea-shopping-tax-refund` · `https://dpick.net/en/korea-shopping-tax-refund` · `https://dpick.net/th/korea-shopping-tax-refund` (ko·en·th)
- **meta title** (42자): 韩国购物退税指南 2026 — Olive Young、免税店与额度 | DPick
- **meta description** (128자): 韩国退税与免税的区别：单笔 15,000 韩元起现场即时退税（单笔 100 万韩元以下、停留期间合计 500 万韩元），市区一般退税每笔最高 600 万韩元，入境免税额 800 美元。附 Olive Young 与机场退税步骤，2026-12-22 核对。
- **keywords**: 韩国退税, 韩国 退税 条件, 即时退税 额度, Olive Young 退税, 免税 额度 800 美元, 仁川机场 退税, 机场退税柜台, 韩国购物
- **H1**: 韩国购物退税指南 — Olive Young、免税店与即时退税额度
- **요약(art-summary)**: 在韩国拿回增值税主要有三种方式：结账时直接扣除的即时退税，离境前在市区或机场办理的一般退税，以及一开始就不含税的免税店。即时退税单笔 15,000 韩元以上、100 万韩元以下，停留期间合计不超过 500 万韩元；免税店购买的商品不能再办退税。以截至 2026 年 12 月 22 日核对的韩国观光公社、韩国关税厅、国家法令信息和 CJ Olive Young 公告为准。
- **핵심 포인트 6개** / **섹션 6개** / **표 4개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-eligible` — 谁能退税，期限多久 (문단, 문단)
  - `sec-immediate` — 即时退税 — 结账时直接扣除 (문단, 문단, 문단, 표, 안내)
  - `sec-general` — 一般退税 — 市区、机场、信箱、手机 (문단, 문단, 표, 안내)
  - `sec-dutyfree` — 免税店与退税的区别 (표, 안내, 문단, 문단, 문단)
  - `sec-oliveyoung` — 在 Olive Young 购物 — 要知道的事 (문단, 문단, 문단, 표, 안내)
  - `sec-checklist` — 购物前检查清单 (체크리스트)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/zh/korea-shopping-tax-refund#faq`, `inLanguage` `zh-CN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, zh 페이지 한글 토큰 0 목표).
- **관련 zh 가이드**: [韩国便利店指南 — T-money 购买充值与即时退税](/zh/korea-convenience-store-guide) / [仁川机场到首尔 — 按到达时间选交通方式](/zh/incheon-airport-to-seoul) / [2027 韩国购物季 — 53 天优惠指南](/zh/korea-grand-sale-2027) / [韩国 eSIM 对比 — 价格与开通方法](/zh/esim-korea)
- **관련 zh 계산기**: [韩国月生活费计算 — 最低工资·四大保险·房租·汇款](/zh/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[3].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-5. `/zh/korea-grand-sale-2027` — 2027 韩国购物季

- **원본**: `https://dpick.net/korea-grand-sale-2027` · `https://dpick.net/en/korea-grand-sale-2027` · `https://dpick.net/th/korea-grand-sale-2027` (ko·en·th)
- **meta title** (33자): 2027 韩国购物季 — 日期、优惠与明洞欢迎中心 | DPick
- **meta description** (118자): 2027 韩国购物季（Korea Grand Sale）2026-12-23 至 2027-02-13 举行，共 53 天，面向外国游客。活动日期、航空·住宿·购物·餐饮·美妆优惠类别与明洞欢迎中心开放时间。2026-12-22 核对。
- **keywords**: 韩国购物季, Korea Grand Sale 2027, 2027 韩国购物季 日期, 明洞欢迎中心, 韩国购物季 优惠, 韩国 游客 优惠, 春节 韩国 旅行
- **H1**: 2027 韩国购物季 — 面向外国游客的 53 天优惠指南（2026.12.23 – 2027.2.13）
- **요약(art-summary)**: 2027 韩国购物季（Korea Grand Sale）从 2026 年 12 月 23 日（周三）持续到 2027 年 2 月 13 日（周六），共 53 天，是面向外国游客的购物、文化和旅游节庆，优惠覆盖航空与交通、住宿、购物、餐饮、美妆健康、体验和便利服务。2027 年的特别主题是“美食”。
- **핵심 포인트 6개** / **섹션 3개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 8개** / **주의 8개** / **공식 출처 7개**
- **본문 구조**:
  - `sec-facts` — 活动事实（2026-12-22 核对） (표)
  - `sec-benefits` — 优惠类别与查询地点 (표, 안내)
  - `sec-welcome` — 欢迎中心对比 — 明洞主中心与巡回中心 (표)
- **FAQPage JSON-LD**: 8문항, `@id` `https://dpick.net/zh/korea-grand-sale-2027#faq`, `inLanguage` `zh-CN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, zh 페이지 한글 토큰 0 목표).
- **관련 zh 가이드**: [仁川机场到首尔 — 按到达时间选交通方式](/zh/incheon-airport-to-seoul) / [韩国 eSIM 对比 — 价格与开通方法](/zh/esim-korea) / [韩国购物退税指南 — Olive Young、免税店与退税额度](/zh/korea-shopping-tax-refund) / [韩国便利店指南 — T-money 购买充值与即时退税](/zh/korea-convenience-store-guide)
- **관련 zh 계산기**: [韩国月生活费计算 — 最低工资·四大保险·房租·汇款](/zh/calc/living-cost)
- **공식 출처**: 7개 — JSON `guides[4].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

## 4. `/zh/calc/living-cost` 로컬라이즈 스펙

- **페이지 유형**: `guide-article template (/calc/<slug> SSR article, same template as /en/calc/living-cost and /th/calc/living-cost; no interactive input widget in SSR — verified 2027-01-01 KST)`
- **meta title** (33자): 韩国生活费·汇款指南 2026 — 工资还能剩多少 | DPick
- **meta description** (105자): 以 2026 年 12 月 21 日官方资料为准，整理在韩国工作的外国人月生活费：2026 年最低工资月 2,156,880 韩元、四大保险费率、电费·燃气·自来水、首尔单间月租，以及汇往中国的汇款手续费比较。
- **keywords**: 韩国生活费, 韩国月生活费, 韩国最低工资 2026, 首尔单间月租, 韩国四大保险, 韩国汇款中国, 韩国生活费计算器
- **H1**: 韩国生活费·汇款指南 2026 — 工资还能剩多少
- **요약**: 为在韩国工作和生活的外国人，以 2026 年 12 月 21 日官方资料整理月生活费结构：2026 年最低工资月 2,156,880 韩元、工资中扣除的四大保险费率、电费·城市燃气·自来水·交通费、首尔单间月租统计，以及从韩国汇款的费用和限额。
- **JSON-LD**(`jsonLd`): `articleFaqGraph` = Article(`#article`, `inLanguage` `zh-CN`, `isBasedOn` ko 원본) + FAQPage(`#faq`, 8문항) + 별도 `breadcrumbList`(`#breadcrumb`)
- **UI 문자열(zh) 34개** — 템플릿 크롬: langbar 라벨, breadcrumb(`DPick 首页`), 배지, kicker, `更新于`, `DPick 编辑`, `8 分钟阅读`, `分享`·`链接已复制`·복사 실패 문구, `要点速览`, 제휴 링크 라벨·CTA·안내, `请务必确认`, `常见问题`, `官方来源`, `推荐一起查看的指南`, `相关计算器`, `返回 DPick 首页`, footer 제목, 이미지 alt·AI 고지, 오류 문구, 새 창 문구. JSON `livingCost.uiStrings`.
- **본문 번역 재사용**: 本页正文（标题·导语·要点·表格·正文段落·FAQ 答案·来源）的简体中文翻译已存在于 zh 字典（ko 원문 키 → zh 값）。/zh/calc/living-cost SSR 발행 시 이 값을 그대로 쓰고, 아래 bodySectionKeys 의 제목으로 섹션을 구성한다.
  - 원문 키 목록: `tmpwork/i18n-zh-20261224/calculators.json + ui.json (ko key → zh value)`
  - 커버리지: ko living-cost 177개 라인 중 99개 라인(제목·설명·FAQ·표 셀·본문) 키 일치 확인 (2027-01-01)
  - 섹션 제목(ko→zh, 12개): 한 달 생활비 계산 순서→月生活费计算顺序 / 2026년 최저임금과 급여 공제→2026年最低工资与工资扣除 / 주거비 — 월세·관리비·보증금→居住费 — 月租·管理费·保证金 / 전기·가스·수도·휴대폰·교통→电·燃气·自来水·手机·交通 / 해외송금 — 수수료보다 최종 수취액→海外汇款 — 比手续费更看最终到账额 / 월급 250만원·서울 원룸 가정 예시→月薪250万韩元·首尔单间假定示例 / 공식 확인처→官方确认处 / 꼭 확인하세요→请务必确认 / 자주 묻는 질문→常见问题 / 공식 출처→官方来源 / 관련 계산기→相关计算器 / 함께 보면 좋은 가이드→推荐一起查看的指南
- **FAQPage JSON-LD 8문항**: Q1~Q5·Q8은 기존 zh 사전 값과 동일. Q6은 중국 노선 질문으로 교체, Q7은 태국 국적 기준 문장을 제거해 국적 특정 없는 일반 안내로 수정(아래 주의).
- **⚠ 중국 노선 주의**: ko·en·th 3개 언어 본문의 해외송금 섹션은 '한국→태국' 노선 전용 수치(E9pay 태국 계좌송금 건당 5,000원, 신한은행 100바트 송금, KB 764회차 태국 바트 환율 등)를 담고 있다. 중국어 독자에게는 '한국→중국' 노선이 필요하다.
  - 재사용 가능한 확인 사실: Hanpass: 수수료 무료~건당 최대 5,000원(국가·수취 방법에 따라 다름, 앱에서 확인), 평균 약 3분, 중개·수취 수수료 없음 / WireBarley: 2026-09-08 보도 기준 한국발 50만원 이상 수수료 면제·50만원 미만 최대 5,000원, 한국에서 중국·태국·인도 송금 실시간 처리(보도) / SentBe: 외국인·한국 국적 비거주자 건당 US$5,000·연 US$50,000 한도 / Wise: 한국 원화 계좌에서 외화로 직접 송금 불가 / 송금 비용은 수수료+환율 스프레드+수취 수수료 3부분 → 최종 수취액·실효 환율 비교
  - 발행 전 재확인: 한국→중국 노선 각 서비스(한패스·WireBarley·E9pay·SentBe·은행)의 공식 수수료·한도·환율 페이지를 발행 전에 다시 확인해 zh 본문 표를 중국 노선 수치로 교체 / E9pay 중국 노선 수수료/한도 수치 미확보 / 은행별 중국 노선 수수료·환율 수치 미확보(KB 764회차는 태국 바트 기준이므로 삭제) / 제외한 태국 노선 전용 출처 4건(WireBarley Thailand·Hanpass Thailand·KB 태국 바트 환율·신한 100바트) 대신 중국 노선 공식 페이지로 sources·표를 함께 교체 확인
  - 상태: zh FAQ Q6·메타 설명은 확인된 일반 사실만으로 작성했다. 해외송금 섹션의 중국 노선 수치를 채우기 전에는 zh 페이지의 해외송금 표를 발행하지 말고, ko/en/th 요금표를 그대로 번역해 쓰지 않는다.
- **관련 zh 가이드 5개**: [韩国 eSIM 对比 — 价格与开通方法](/zh/esim-korea) / [仁川机场到首尔 — 按到达时间选交通方式](/zh/incheon-airport-to-seoul) / [韩国便利店指南 — T-money 购买充值与即时退税](/zh/korea-convenience-store-guide) / [韩国购物退税指南 — Olive Young、免税店与退税额度](/zh/korea-shopping-tax-refund) / [2027 韩国购物季 — 53 天优惠指南](/zh/korea-grand-sale-2027)
- **관련 zh 계산기 0개**: 없음(zh 계산기 페이지 신설 전까지 비움)
- **주의 문구 5개**·**공식 출처 45개**(원문 상속, 중국 노선 수치 아님). 태국 노선 전용 출처 4건은 `excludedThailandSources`로 분리(중국 노선 발행 전 ZH-1 재확인 필요).

## 5. 반영 스니펫

### 5-1. 신규 zh 페이지 `<head>` (canonical + hreflang)

```html
<!-- /zh/esim-korea -->
<link rel="canonical" href="https://dpick.net/zh/esim-korea" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea" />
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/esim-korea" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />
<!-- /zh/incheon-airport-to-seoul -->
<link rel="canonical" href="https://dpick.net/zh/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/incheon-airport-to-seoul" />
<!-- /zh/korea-convenience-store-guide -->
<link rel="canonical" href="https://dpick.net/zh/korea-convenience-store-guide" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-convenience-store-guide" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-convenience-store-guide" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-convenience-store-guide" />
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/korea-convenience-store-guide" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-convenience-store-guide" />
<!-- /zh/korea-shopping-tax-refund -->
<link rel="canonical" href="https://dpick.net/zh/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-shopping-tax-refund" />
<!-- /zh/korea-grand-sale-2027 -->
<link rel="canonical" href="https://dpick.net/zh/korea-grand-sale-2027" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-grand-sale-2027" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-grand-sale-2027" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-grand-sale-2027" />
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/korea-grand-sale-2027" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-grand-sale-2027" />
<!-- /zh/calc/living-cost -->
<link rel="canonical" href="https://dpick.net/zh/calc/living-cost" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/calc/living-cost" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/calc/living-cost" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/calc/living-cost" />
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/calc/living-cost" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/calc/living-cost" />
```

### 5-2. 기존 ko·en·th 18개 페이지에 추가할 줄

- 각 페이지 `<head>`의 `x-default` 줄 **바로 앞**에 1줄 삽입 (`headExistingPagesAddZhLine`, 18건):

```html
<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/<slug>" />
```

- 예시(`https://dpick.net/esim-korea`):
  - 앞: `<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />`
  - 추가: `<link rel="alternate" hreflang="zh" href="https://dpick.net/zh/esim-korea" />`

### 5-3. sitemap.xml — 신규 zh 블록 6개

```xml
<url>
    <loc>https://dpick.net/zh/esim-korea</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="zh" href="https://dpick.net/zh/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea"/>
  </url>
<!-- 나머지 5개는 JSON snippets.sitemapNewZhBlocks.blocks -->
```

- 블록 목록: `https://dpick.net/zh/esim-korea`, `https://dpick.net/zh/incheon-airport-to-seoul`, `https://dpick.net/zh/korea-convenience-store-guide`, `https://dpick.net/zh/korea-shopping-tax-refund`, `https://dpick.net/zh/korea-grand-sale-2027`, `https://dpick.net/zh/calc/living-cost`
- 기존 ko·th·en 18개 블록에는 `x-default` 줄 앞에 `<xhtml:link rel="alternate" hreflang="zh" href="https://dpick.net/zh/<slug>"/>` 1줄 추가 + lastmod `2027-01-01` 권장. sitemap.xml 및 sitemap-index.xml의 sitemap.xml lastmod를 2027-01-01로 갱신.

### 5-4. 언어 전환 바 (`mp-langbar`)

- 신규 zh 페이지(예: esim-korea):

```html
<nav class="mp-langbar" aria-label="语言"><a href="/esim-korea" hreflang="ko" lang="ko">한국어</a><a href="/th/esim-korea" hreflang="th" lang="th">ไทย</a><a href="/en/esim-korea" hreflang="en" lang="en">English</a><a href="/zh/esim-korea" hreflang="zh" lang="zh-CN" aria-current="page">简体中文</a></nav>
```

- 기존 페이지에는 `</nav>` 앞에 `<a href="/zh/<slug>" hreflang="zh" lang="zh-CN">简体中文</a>` 1줄 추가. ja 팩이 함께 들어오면 ja 링크를 zh 앞에 둔다.
- ⚠ 그랜드세일 페이지는 전용 템플릿이라 `mp-langbar`가 없다(2027-01-01 확인). zh 그랜드세일 페이지에 신설하고 기존 3개 언어 페이지에도 함께 넣어야 한다.

### 5-5. `/zh/` footer-guides (로컬라이즈 href)

```html
<nav class="footer-guides" aria-label="DPick.net 内容·指南">
        <span class="fg-title">DPick.net 内容</span>
        <a href="/playground">游乐园</a>
        <a href="/recipe">食谱</a>
        <a href="/hobby">爱好</a>
        <a href="/festival">庆典</a>
        <a href="/zh/korea-grand-sale-2027">2027 韩国购物季</a>
        <a href="/pickle">Pickle·Muse 邀请函</a>
      </nav>
      <nav class="footer-guides" aria-label="海外·韩国生活指南">
        <span class="fg-title">海外·韩国生活指南</span>
        <a href="/zh/calc/living-cost">韩国月生活费计算</a>
        <a href="/zh/esim-korea">韩国eSIM比较</a>
        <a href="/korea-transport">仁川机场→首尔 交通·交通卡</a>
        <a href="/korea-travel-insurance">韩国旅行者保险</a>
        <a href="/start-korea">韩国首个90天清单</a>
        <a href="/zh/incheon-airport-to-seoul">仁川机场→首尔出行指南</a>
        <a href="/zh/korea-shopping-tax-refund">韩国购物·退税</a>
        <a href="/zh/korea-convenience-store-guide">韩国便利店指南</a>
      </nav>
```

- `fg-title` 섹션 제목 2줄(`DPick.net 内容`·`海外·韩国生活指南`)을 포함해 라이브 `/zh/` footer와 같은 구조다(2027-01-01 확인). 통째 교체용으로 써도 제목이 사라지지 않는다.
- 치환 6건: `/calc/living-cost`→`/zh/calc/living-cost` / `/esim-korea`→`/zh/esim-korea` / `/incheon-airport-to-seoul`→`/zh/incheon-airport-to-seoul` / `/korea-shopping-tax-refund`→`/zh/korea-shopping-tax-refund` / `/korea-convenience-store-guide`→`/zh/korea-convenience-store-guide` / `/korea-grand-sale-2027`→`/zh/korea-grand-sale-2027`
- 유지(2차 팩 대기) 3건: `/korea-transport`(仁川机场→首尔 交通·交通卡) / `/korea-travel-insurance`(韩国旅行者保险) / `/start-korea`(韩国首个90天清单)

### 5-6. `/zh/` 홈 "韩国旅行·生活指南" 허브 섹션

```html
<section class="container section-block zh-guide-hub" id="zhGuideHub" aria-labelledby="zhGuideHubTitle">
      <div class="section-head">
        <h2 class="section-title" id="zhGuideHubTitle">韩国旅行·生活指南</h2>
        <p class="section-desc">用中文整理的韩国入境、交通、上网、购物退税与生活费指南。</p>
      </div>
      <div class="zh-guide-grid">
        <a class="zh-guide-card" href="/zh/incheon-airport-to-seoul"><strong>仁川机场到首尔</strong><span>按到达时间选 AREX、机场大巴、出租车和深夜巴士</span></a>
        <a class="zh-guide-card" href="/zh/esim-korea"><strong>韩国 eSIM 对比</strong><span>Airalo、Ubigi 与机场 SIM 的价格、限速和开通方法</span></a>
        <a class="zh-guide-card" href="/zh/korea-convenience-store-guide"><strong>韩国便利店指南</strong><span>CU·GS25·7-Eleven 买什么，T-money 购买充值与即时退税</span></a>
        <a class="zh-guide-card" href="/zh/korea-shopping-tax-refund"><strong>韩国购物退税指南</strong><span>Olive Young、免税店与即时退税、一般退税额度</span></a>
        <a class="zh-guide-card" href="/zh/korea-grand-sale-2027"><strong>2027 韩国购物季</strong><span>53 天优惠类别与明洞欢迎中心（至 2027-02-13）</span></a>
        <a class="zh-guide-card" href="/zh/calc/living-cost"><strong>韩国月生活费计算</strong><span>最低工资、四大保险、房租、公共事业费与汇款</span></a>
      </div>
    </section>
```

- 위치: `/zh/ home — inside <main>, after the feed and before <footer class="site-footer">`
- CSS: `.zh-guide-hub .zh-guide-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px} .zh-guide-card{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:16px;background:var(--card,#fff);border:1px solid var(--line,#e5e7eb);text-decoration:none} .zh-guide-card strong{font-size:16px} .zh-guide-card span{font-size:13px;color:var(--muted,#6b7280)} (기존 홈 카드 토큰에 맞춰 조정)`

## 6. 검증

- **title ≤60·description ≤155**: /zh/esim-korea 49/115, /zh/incheon-airport-to-seoul 33/152, /zh/korea-convenience-store-guide 44/110, /zh/korea-shopping-tax-refund 42/128, /zh/korea-grand-sale-2027 33/118, /zh/calc/living-cost 33/105
- **JSON-LD**: Article·BreadcrumbList·FAQPage 6개 페이지 모두 생성, FAQ 문항 수 /zh/esim-korea:7, /zh/incheon-airport-to-seoul:7, /zh/korea-convenience-store-guide:7, /zh/korea-shopping-tax-refund:7, /zh/korea-grand-sale-2027:8, /zh/calc/living-cost:8
- **hreflang**: 신규 6개 + 기존 패치 18개, 코드 순서 `ko·th·en·zh·x-default` (ja 팩 반영 시 ja를 zh 앞에) — 역방향 누락 0 구조.
- **금지어**: 0건 0 (가격 단정·내부 명칭 19개, 금지 주제 계열 8개, 거주지명 5개 검사)
- **거주지명(영문)**: Gwangju·gjcity 검사 1건 — `livingCost.sources[8]` Gwangju City(공공기관 출처, 라이브 `/en/calc/living-cost` 상속) 1건만 예외로 명시. 거주지 노출 아님.
- **PII**: 이메일 0·휴대전화 0·주민번호 0
- **검사 범위**: 발행될 zh 문안 전체(가이드 5종 메타·본문·표·FAQ·출처 이름 + living-cost 스펙 + zh 스니펫 라벨) (34370자)
- **CDN 일치**: 푸시 후 raw@commit·jsDelivr@commit·jsDelivr@main·GitHub Pages 4경로 sha256 일치, `manifest.json` sha256 불변 확인 → `push_result.json`·`cdn_verification.json`

### 발견·수정 권장 (이 팩 범위 밖)

- 기존 en/ko 가이드 3종(incheon-airport-to-seoul, korea-convenience-store-guide, korea-shopping-tax-refund)과 /en/calc/living-cost의 Article JSON-LD image URL이 중복 경로(/assets/img/articles/assets/img/…)로 404다. 이 팩의 zh JSON-LD는 200인 단일 경로로 넣었다. 기존 페이지 수정은 이 팩 범위 밖(발행 시 함께 고칠 것을 권장).
- /en/calc/living-cost Article JSON-LD image 2건(위와 같은 중복 경로), Grand Sale 페이지는 mp-langbar 컴포넌트가 없다(전용 템플릿).
- ko/en/th living-cost 본문의 해외송금 수치는 한국→태국 노선 전용이다 — zh에는 중국 노선 공식 수치를 발행 전에 확인해야 한다(livingCost.corridorNote).

## 7. 열린 것

- **ZH-1** living-cost 해외송금 섹션 중국 노선 수치 재확인(공식 페이지) — ['한국→중국 노선 각 서비스(한패스·WireBarley·E9pay·SentBe·은행)의 공식 수수료·한도·환율 페이지를 발행 전에 다시 확인해 zh 본문 표를 중국 노선 수치로 교체', 'E9pay 중국 노선 수수료/한도 수치 미확보', '은행별 중국 노선 수수료·환율 수치 미확보(KB 764회차는 태국 바트 기준이므로 삭제)', '제외한 태국 노선 전용 출처 4건(WireBarley Thailand·Hanpass Thailand·KB 태국 바트 환율·신한 100바트) 대신 중국 노선 공식 페이지로 sources·표를 함께 교체 확인']
- **ZH-2** korea-transport · korea-travel-insurance · start-korea 3종 zh 확장은 2차 팩 — 이번 footer·허브는 404 방지를 위해 이 3개 링크를 한국어 URL로 유지한다.
- **ZH-3** ja 확장 팩과 hreflang 교차 — ja 팩의 /ja/<slug>가 같은 사이트맵에 들어오면 zh·ko·en·th 각 페이지 hreflang과 사이트맵에 ja 줄을 함께 추가한다.
- **ZH-4** 그랜드세일 전용 템플릿에 mp-langbar 없음 — zh 그랜드세일 페이지에 언어 전환 컴포넌트를 신설하고 기존 ko/en/th 그랜드세일 페이지에도 추가.
- **ZH-5** 기존 3개 가이드 + living-cost Article image URL 중복 경로 404 — 이 팩의 zh 이미지 URL은 200 확인. 기존 페이지는 별도 수정 필요.
- **ZH-6** sitemap.xml lastmod·sitemap-index 갱신 — 신규 6개 + 수정 18개 블록 lastmod 2027-01-01, sitemap-index의 sitemap.xml lastmod 2027-01-01.

