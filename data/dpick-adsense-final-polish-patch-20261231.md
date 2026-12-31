# 디픽넷 애드센스 마무리 미니 패치 — 19:00 재감사 잔여 결함 5건 라이브 재실측·패치 명세 (2026-12-31 19:37 KST 기준)

- **성격**: 스테이징 패치 명세(추가 전용). 라이브 사이트·`data/articles.json`·`data/manifest.json` 무변경.
- **기준 스냅샷**: 2026-12-31 **19:37 KST** 라이브 실측 · `articles.json` 447편 · `updatedAt` `2026-12-31T10:33:40Z` · 배포 힌트 `a194`
- **대상**: 2026-12-31 19:00 라이브 재감사 + E-E-A-T 전수 크롤(`7e6a2283`)의 잔여 결함 5건
- **상태 요약**: 19:00~19:37 사이 라이브 재배포(a194)로 **3개 하위 항목 해소(FP-3·FP-4a·FP-5a)**, **4개 하위 항목 열림(FP-1·FP-2·FP-4b·FP-5b)**

## 0. 한눈에 보기

| 감사 # | ID | 항목 | 19:37 라이브 상태 | 패치 |
|---|---|---|---|---|
| 1 | FP-1 | `dpick-issue-20261225-09` 제휴 고지(`disclosure`) 누락 | 🔴 열림 | disclosure 필드 추가 |
| 2 | FP-2 | 구 제목 3건(4차 #1·10차 #1·10차 #4) | 🔴 열림 | 스테이징 신 제목 1:1 매핑 3건 |
| 3 | FP-3 | `/playground/onthisday` 허브↔noindex 잎 정합성 | ✅ 해소(410) | 없음(검증만) |
| 4 | FP-4a | `llms.txt` 옛 타임캡슐 URL(구 167행) | ✅ 해소(a194) | 없음(검증만) |
| 4 | FP-4b | `llms.txt` noindex 기사 링크(12→**22편**) | 🔴 열림 | 22줄 삭제/생성기 제외 |
| 5 | FP-5a | `/copyright` 숨김 `{{TAKEDOWN_FORM_URL}}` 2회 | ✅ 해소(0건) | 없음(검증만) |
| 5 | FP-5b | `dpick.pages.dev` `/sitemap.xml`·`/robots.txt` 301 | 🔴 열림 | `_worker.js` 최상단 host 301 |

### 기준 스냅샷 해시

| 파일 | HTTP | 바이트 | SHA-256 |
|---|---|---|---|
| `data/articles.json` | 200 | 10,285,343 | `e46b4677485d1a041bfc2ebcdbc88979d30496da0a68d7255748325051b63649` |
| `llms.txt` | 200 | 194,720 | `30ef6d6688739368aae194465f7cdf14a31139bb68c4c24a9f90b2af2a930844` |
| `sitemap.xml` (641 URL·기사 411) | 200 | 207,017 | `6ad926d672bd69500a3558e0ce67bb0bab3e2839673ab25c5b9057b8b51ab021` |
| `/copyright` | 200 | 70,058 | `b39f8bcdd3ddf4d30389b1cce63c54f2259a52b2185081e6562cf88236ef6aa2` |
| `/robots.txt` | 200 | 1,265 | `195cd0bad0e0cc02d7400a42cfad9aa3fdafa5b5342afda3204a25a7ec2d15d3` |

---

## 1. FP-1 — `dpick-issue-20261225-09` 제휴 고지(`disclosure`) 추가 (열림 · P1)

- **대상**: `https://dpick.net/articles/dpick-issue-20261225-09` · 원본 `kind=original` · 여행·문화 · 2026-12-25
- **라이브 제목**: "방한 외국인 2,000만 첫 돌파"…중국 무비자 2028년 연장·엔저 방일 1,000만, 요동치는 동북아 여행 지도
- **라이브 재실측 (19:31~19:37 KST)**
  - `articles.json` 의 `disclosure`: **없음(null)** — 기사 단위 고지 잔여 1건(라이브 disclosure 306/447)
  - 기사 페이지: `#artDisclosure` **없음**, `art-relshop`(관련 상품 모듈) **없음**
  - 기사 데이터 `body`·`points`·`summary`·`sources`: URL **0**, `<a>` **0**, `actionLink` **없음** — 아고다(Agoda)는 출처로 이름만 인용
  - 페이지 공통 요소: 본문·출처 아래 **쿠팡 파트너스 캐러셀 위젯**(`ads-partners.coupang.com/widgets.html?id=1069301&trackingCode=AF0827620&subId=dpick-art-living-8552e52e`) + 자체 고지 `쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.` / 드로어 피클 초대 링크 2건(`rel="sponsored"`)
- **판단**: 기사 데이터에 제휴 링크는 없지만, 기사 페이지에 공통 쿠팡 파트너스 위젯이 노출되므로 기사 상단에 대가성 고지를 명확히 표시해 정합성을 맞춘다(표시광고법 제3조 — 경제적 이해관계 표시).

**before**
```json
{"disclosure": null}
```
**after (권장 A)** — `articles.json` 해당 항목에 `disclosure` 필드 추가
```
이 글은 2026-12-25 기준으로 문화체육관광부·외교부, 중국 외교부, 일본정부관광국(JNTO), 국토교통부 항공정보포털, 아고다(Agoda)의 공개 자료를 확인해 정리한 참고용 정보이며, 특정 상품이나 예약처를 권유하는 광고가 아닙니다. 본문에는 제휴 링크가 포함되어 있지 않습니다. 기사 아래에 표시되는 쿠팡 파트너스 배너는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 본문 이미지는 이해를 돕기 위한 AI 생성 연출 이미지입니다.
```
**대안 B(축약)**
```
이 글은 공개 자료를 정리한 참고용 정보이며 특정 상품·예약처를 권유하는 광고가 아닙니다. 기사 아래 쿠팡 파트너스 배너는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 본문 이미지는 이해를 돕기 위한 AI 생성 연출 이미지입니다.
```
- **적용**: 기존 필드 변경 없이 `disclosure`만 추가. 템플릿이 본문 위 `#artDisclosure`로 렌더.
- **수용 기준**: 라이브 articles.json의 dpick-issue-20261225-09에 disclosure 필드가 있고 값이 after.disclosure와 같다 / https://dpick.net/articles/dpick-issue-20261225-09 HTML에 id="artDisclosure" 문단이 보이고 고지 문구가 보인다 / 제휴 고지 보유 비율: disclosure 있는 기사 수 306 → 307 (기사 단위 고지 잔여 0) / 기존 필드(title·body·sources 등) 변경 0

---

## 2. FP-2 — 구 제목 3건 → 스테이징 신 제목 1:1 매핑 (열림 · P1)

라이브 3편 모두 **구 제목 유지**(`articles.json`·기사 페이지 `<h1>`·`<title>` 동일). 신 제목은 `dpick-assets` main 스테이징 배치 파일 `afterArticle.title`과 1:1.

| 배치 | id | 라이브 구 제목 (before) | 스테이징 신 제목 (after) | 스테이징 위치 |
|---|---|---|---|---|
| 4차 #1 | `dpick-issue-20261221-05` | "12월 말 들고 있으면 배당?"…상장사 68%가 바꾼 배당기준일·분리과세 체크포인트 | "12월 말 들고 있으면 배당?"…코스피 결산배당 68%는 기준일이 내년이다 | `data/dpick-adsense-thin-expand-batch4-20261231.json` (50103ba5f77d) |
| 10차 #1 | `dpick-ali-20261220-04-doco-high-speed-hairdryer` | 110,000rpm 바람, 핑크빛 드라이룸 — DOCO 고속 헤어드라이어 3만 8천 원대 | 110,000rpm·최대 75m/s는 판매처 표기 — DOCO 고속 헤어드라이어 3만 8천 원대 | `data/dpick-adsense-thin-expand-batch10-20261231.json` (50103ba5f77d) |
| 10차 #4 | `dpick-issue-20261222-04` | 오픈AI·조니 아이브의 첫 AI 기기, 내년으로 연기…중국 공급망 자회사 설립 뒷이야기 | 오픈AI·조니 아이브의 첫 AI 기기, 내년으로 연기…애플 소송이 흔든 공급망 | `data/dpick-adsense-thin-expand-batch10-20261231.json` (50103ba5f77d) |

| id | liveTitleLen | liveTitleSha1_12 | stagedTitleLen | stagedTitleSha1_12 |
|---|---|---|---|---|
| `dpick-issue-20261221-05` | 47 | `81dad273551d` | 42 | `db6189089079` |
| `dpick-ali-20261220-04-doco-high-speed-hairdryer` | 49 | `4feceeaddf0b` | 53 | `4e1f85df29bb` |
| `dpick-issue-20261222-04` | 48 | `4a2be4ce0fc1` | 43 | `7d1bf33c2b64` |

- 스테이징 파일 SHA-256: batch4 `b0ed6d74be0fe2c2d5982db6cd4bfee2f8c3416c159744fa878d85481d1d87ec` / batch10 `8a4a60e8be4ac62dec5c4a0ead830a0485929eed34d3d766f477430e61bca69c` (둘 다 마지막 커밋 `50103ba5f77d`)
- 충돌 확인: `dpick-seo-meta-length-patch-20261231.json`은 `seoTitle`·`seoDescription` 전용이라 `title`과 겹치지 않음.
- **적용**: 라이브 `title` 해시(`titleSha1_12`)가 before와 같을 때만 `stagedTitle`로 교체. 나머지 필드는 이 패치에서 건드리지 않음.
- **수용 기준**: 라이브 articles.json 3편의 title == stagedTitle (3/3) / 기사 페이지 <h1>·<title> 신 제목 반영, 중복 title 0 유지 / 라이브 title 3건의 sha1_12가 stagedTitleSha1_12와 일치

---

## 3. FP-3 — `/playground/onthisday` 허브↔잎 정합성 (✅ 라이브 해소 · 추가 패치 없음)

- 19:00 감사: 허브 `200·index,follow`가 `noindex` 타임캡슐 잎 192개로 링크.
- **19:31~19:35 실측**: 허브 `https://dpick.net/playground/onthisday` → **HTTP 410** + `x-robots-tag: noindex, nofollow` (본문 meta robots도 `noindex, nofollow`), `/playground/timecapsule` → 410.
- 타임캡슐 잎 **192/192 → 410 · 192/192 `noindex, nofollow`**.
- 링크 정리: `/playground` 허브 200(도구 14종) · `onthisday`/`timecapsule` 링크 **0** · `sitemap.xml` 0 · `llms.txt` 0 · `llms-full.txt` 0 · `rss.xml` 0 · 홈 0.
- **조치**: 없음(410 유지). 참고: 이미 색인된 URL은 410으로 자연 소멸 — GSC 삭제 요청 불요.

---

## 4. FP-4 — `llms.txt` 정리

### FP-4a. 옛 타임캡슐 URL(구 167행) — ✅ 해소(a194)

- 19:00 스냅샷: 195,638 B · 818줄 · 타임캡슐 블록(구 151행 제목·153~155행 놀이터 15종·164~169행 타임캡슐 6줄) 존재
- 19:37 스냅샷: **194,720 B · 812줄 · 타임캡슐/onthisday 참조 0** — 섹션 제목 `### 5. 놀이터 · 오락실 · 꽃말 · 작명`, 놀이터 15종→14종, 타임캡슐 블록 6줄 삭제.
- 삭제된 구 167행: `  - 대표 URL: https://dpick.net/playground/onthisday · 날짜별: https://dpick.net/playground/timecapsule/12-26 (17개 페이지: …)` → 현재 `https://dpick.net/playground/timecapsule/12-26` 검색 **0건**.

### FP-4b. noindex 기사 22편 링크 제거 (🔴 열림 · P2)

- 19:00 감사에서는 noindex 쇼핑 특가 **12편**만 남았으나, 19:33 라이브 배포에서 얇은 글 **10편이 추가 noindex**되며 `llms.txt`에 남은 noindex 기사 링크가 **22편**이 됨(라이브 sitemap 기사 URL 411 vs llms.txt 기사 링크 433).
- 19:37 실측 `llms.txt`: **194,720 B · 812줄 · SHA-256 `30ef6d6688739368aae194465f7cdf14a31139bb68c4c24a9f90b2af2a930844`** · 기사 링크 433 · noindex 기사 링크 22
- 22줄 삭제 후(현 스냅샷 기준): **186,916 B · 790줄 · SHA-256 `6fae39958a5ae2cb3dfe8fa052a59944af500ebebe44322bf80833eab76906bf`** · 기사 링크 411 · noindex 링크 0
- 그룹: 12-20 쇼핑 특가 12편 + 신규 noindex 10편(`dpick-issue-20261222-10`, `dpick-issue-20261222-09`, `dpick-issue-20261221-09`, `dpick-issue-20261221-08`, `dpick-issue-20261221-06`, `dpick-original-20261220-morning-brief`, `dpick-issue-20261230-trend-08`, `dpick-issue-20261230-trend-02`, `dpick-issue-20261228-fun3-03`, `dpick-issue-20261228-08`)
- 샘플 robots 실측(9편): `noindex, follow` (HTTP 200)
- **패치 방식**: `llms.txt`은 빌드 산출 정적 파일(`dpick.pages.dev/llms.txt`도 동일 194,720 B 200). 생성기에서 noindex 기사를 제외하거나, 현 스냅샷에서 아래 22줄을 그대로 삭제.

**before → after diff (삭제 22줄, 삭제 외 변경 0)**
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

- **수용 기준**: llms.txt 기사 링크 411 == sitemap 기사 URL 411 / llms.txt에 noindex 기사(12-20 쇼핑 특가 12 + 신규 noindex 10) URL 0 / llms.txt에 timecapsule·onthisday 0 유지 / 줄 수 812 → 790 (현 스냅샷 기준), 바이트 194,720 → 186,916

---

## 5. FP-5 — `/copyright` 플레이스홀더 + `dpick.pages.dev` 301

### FP-5a. `/copyright` 숨김 `{{TAKEDOWN_FORM_URL}}` 2회 — ✅ 해소(a194)

- 19:31 스냅샷: 2회(HTML 주석 12~13행 + 숨김 앵커 688행 `data-form-url="{{TAKEDOWN_FORM_URL}}"`) · 가시 텍스트 0.
- 19:37 스냅샷: **`{{…}}` 0건** (70,058 B · `b39f8bcdd3ddf4d30389b1cce63c54f2259a52b2185081e6562cf88236ef6aa2`) — 주석 정리(`· 전용 게시중단 접수 폼은 운영 중인 폼이 있을 때만 연결합니다…`), 숨김 앵커 제거.
- 정책 5종(`/about` `/privacy` `/terms` `/contact` `/copyright`) 플레이스홀더 **모두 0건**.
- 잔여(무해): JS 773~782행 `var formLink = document.getElementById('takedownFormLink'); if (formLink) { … }` — 앵커가 없어 `null` → 미실행. 다음 빌드에서 지우면 잔여 참조 0(선택).

### FP-5b. `dpick.pages.dev` `/sitemap.xml`·`/robots.txt` 301 (🔴 열림 · P1)

- **19:31~19:38 실측**
  - 페이지 라우트: `/` `/about` `/privacy` `/playground` `/manifest.webmanifest` `/articles/dpick-issue-20261221-07` → **301 → `https://dpick.net/…`** (정상)
  - 정적 자산: `/sitemap.xml` **200** (207,017 B) · `/robots.txt` **200** (1,265 B) · `/sitemap-index.xml` 200 · `/llms.txt` 200 · `/llms-full.txt` 200 · `/ads.txt` 200 · `/rss.xml` 200 · `/data/articles.json` 200 · `/assets/js/app.js` 200 · `/sw.js` 200
  - `/sitemap-timecapsule-intl.xml` → 410(워커 처리) · `/_redirects` 404 · `/_headers` 404 · `/_routes.json` 404
  - 참고: `https://www.dpick.net/sitemap.xml` → **301 → `https://dpick.net/sitemap.xml`** (www 호스트는 이미 동일 처리됨)
- **원인**: Cloudflare Pages 고급 모드(`_worker.js`). 워커가 HTML 페이지 라우트만 host 301을 하고 정적 파일은 host 체크 없이 200으로 패스. `_redirects` 파일은 없고(404) 고급 모드에서는 `_redirects`·`_headers`가 적용되지 않음.
- **규칙(안)**: `_worker.js` fetch 핸들러 최상단(ASSETS.fetch·라우팅보다 앞)에 host 체크 301 추가
```js
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if ((url.hostname === 'dpick.pages.dev' || url.hostname.endsWith('.dpick.pages.dev'))
        && !url.pathname.startsWith('/cdn-cgi/')) {
      return Response.redirect('https://dpick.net' + url.pathname + url.search, 301);
    }
    // … 기존 로직 그대로
  }
};
```
- 참고: Cloudflare Redirect Rules·Bulk Redirects는 `dpick.net` 존 범위라 `pages.dev` 호스트를 잡을 수 없음 → 같은 Pages 프로젝트 `_worker.js`가 무료이자 유일한 지점.
- **before**: `GET https://dpick.pages.dev/sitemap.xml` → 200 · `GET https://dpick.pages.dev/robots.txt` → 200 (dpick.net 원본과 바이트·etag 동일)
- **after(기대)**: 위 두 경로 포함 pages.dev 모든 경로 → `301 Location: https://dpick.net<경로+쿼리>` / `dpick.net` 원본 200 유지 / 리다이렉트 루프 없음(`/cdn-cgi/*` 제외)
- **수용 기준**: curl -sI https://dpick.pages.dev/sitemap.xml → HTTP 301, location: https://dpick.net/sitemap.xml / curl -sI https://dpick.pages.dev/robots.txt → HTTP 301, location: https://dpick.net/robots.txt / pages.dev 정적 자산 전부 301(LLM·RSS·데이터·에셋 포함), dpick.net 원본 전부 200 유지 / pages.dev 페이지 라우트 301 유지 · /cdn-cgi/* 무한 리다이렉트 없음 / 재배포 후 https://dpick.net/sitemap.xml 200·641 URL·robots.txt 200 유지

---

## 6. 적용 순서·검증

- 1) FP-1: dpick-issue-20261225-09에 disclosure 필드 추가
- 2) FP-2: 라이브 구 제목 3건을 스테이징 신 제목으로 교체(title 해시 일치 시에만)
- 3) FP-4b: llms.txt 생성 시 noindex 기사 제외(또는 현 스냅샷 기준 removals 22줄 삭제)
- 4) FP-5b: _worker.js fetch 핸들러 최상단에 dpick.pages.dev → dpick.net 301 host 체크 추가 후 재배포
- 5) FP-3·FP-4a·FP-5a: 라이브에서 이미 해소 — 조치 없음(검증 기록만)

- **사전 조건**: 각 항목 before 해시/값이 현재 라이브와 같은지 먼저 확인, 다르면 건너뛰고 보고.
- **무변경**: `data/manifest.json`·라이브 `articles.json`(이 명세로는 수정 안 함)
- **배포 후 라이브 확인**:
  - curl -s https://dpick.net/data/articles.json → dpick-issue-20261225-09.disclosure 존재, 3편 title == stagedTitle
  - curl -s https://dpick.net/articles/dpick-issue-20261225-09 | grep artDisclosure → 1건
  - curl -s https://dpick.net/llms.txt → 기사 링크 411, noindex 기사 22편 URL 0, timecapsule 0
  - curl -sI https://dpick.pages.dev/sitemap.xml / robots.txt → 301 Location https://dpick.net/…
  - curl -sI https://dpick.net/sitemap.xml → 200 · https://dpick.net/playground/onthisday → 410 유지

## 7. 가드레일

- 새로 쓰는 공개 문구: FP-1 표시광고법 제휴(대가성) 고지 + AI 연출 이미지 고지뿐.
- 개인정보(PII) 0 · 내부 호칭·도구명·작업 경로 0 · 금지 가격 표현 0.
- 인용한 라이브 원문(제목·기존 llms.txt 줄)은 삭제 diff 재현용으로만 사용.
