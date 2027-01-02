# 🧮 Omni형 신규 고의도 계산기 8차 팩(3종) — 2027 최신 법령·고시 실측 (v8.1) 스테이징

- **packId**: `dpick-calc-omni-pack8-20270103` · **version**: `2027-01-03.8.1`
- **generatedAtKst**: 2027-01-03 05:56 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) — 1~7차 팩에 이은 8차
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 0. 변경 이력 — 2027-01-03.8.1 (이전 2027-01-03.7.1, `a9a3b1f833a7`)

### 2027-01-03.8.1 · Omni 고의도 계산기 8차 3종 신규 스테이징 (2027 최신 법령·고시 실측)

| 계산기 | 요약 |
|---|---|
| `property-tax` — 2027 주택 재산세 계산기 | 지방세법 [시행 2027.1.1.] §110·§111·§111의2·§112·§115·§119·§122·§151과 시행령 제37060호 §109·§109의2·§110의2 기준. 2027년 주택 공정시장가액비율 60%(1세대 1주택 43~45% 특례는 2026년도 납세의무 성립분 한정), 과세표준상한 5%, 특례세율 0.05~0.35%(공시가격 9억 이하)·표준세율 0.1~0.4%, 도시지역분 0.14%, 지방교육세 20%, 2천원 미만 소액 징수면제, 7월·9월 분납까지 계산. |
| `sick-leave-benefit` — 2027 산재 휴업급여 계산기 | 고용노동부고시 제2026-113호(2027.1.1.~12.31.) 최고 보상기준 1일 274,575원·최저 85,600원과 2027 최저임금 10,700원(1일 85,600원) 기준. 산업재해보상보험법 §52(평균임금 70%·3일 이내 미지급), §54(저소득 특례 90%·80% 상한 68,480원·최저임금액 보장), §36⑦(휴업급여에 최저 보상기준 미적용) 반영. |
| `dismissal-notice-pay` — 2027 해고예고수당 계산기 | 근로기준법 §26·시행령 §6 기준. 월급제 209시간 환산(통상시급 = 월 통상임금 ÷ 209, 1일 8시간), 시급제·일급제·단시간 소정근로시간, 예고 부족일수별 30일분 통상임금, 3개월 미만·천재지변·고의 손해 제외, 2027 최저임금 10,700원 충족 여부 계산. |

- 품질 가드: 비과세·면제·0원 경계 분기에서 net/실수령/최종금액 계열 필드가 0으로 덮이지 않는지 검증 — property-tax 소액 징수면제(납부 0, 산출세액·과세표준 유지)·과세표준상한·공시가격 0, sick-leave-benefit 3일 이내 미지급(총액 0, 1일 지급액 유지)·최고보상기준 대체, dismissal-notice-pay 3개월 미만·제외 사유·예고 30일(수당 0, 1일 통상임금·30일분 유지) 테스트·교차검증 포함.
- 검증 요약: 테스트 108/108 통과(오차 0원), JS↔Python 교차검증 2196필드 불일치 0, 공식 출처 35/35 HTTP 200, 앵커 64/64 일치, 세율표 이미지 2/2 확인

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-03 05:56 KST
- 한국어 계산기 **29종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, rental-income-tax, retirement-income-tax, salary, severance, transfer-tax, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/calc?lang=en HTML에서 확인)
- 기존 신규 계산기 스펙 25종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified, transfer-tax, retirement-income-tax, rental-income-tax, lotto-tax, overtime-pay, court-cost, maternity-pay, basic-livelihood, nps-timing

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `property-tax` | 2027 주택 재산세 계산기 | `/calc/property-tax` | 라이브·기존 스펙 중복 0 · 지방세법 [시행 2027.1.1.]·시행령 제37060호로 2027년 공정시장가액비율 60%·특례세율·도시지역분·지방교육세 고정 · Suggest "주택 재산세 계산기" |
| 2 | `sick-leave-benefit` | 2027 산재 휴업급여 계산기 | `/calc/sick-leave-benefit` | 라이브·기존 스펙 중복 0 · 고용노동부고시 제2026-113호 2027 최고 274,575원·최저 85,600원 확정 · Suggest "산재 휴업급여 계산기" |
| 3 | `dismissal-notice-pay` | 2027 해고예고수당 계산기 | `/calc/dismissal-notice-pay` | 라이브·기존 스펙 중복 0 · 근로기준법 §26·시행령 §6(209시간)로 30일분 통상임금 고정 · Suggest "해고예고수당 계산기" |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 2027 주택 재산세 계산기 (property-tax) | 선정 (1순위) | 라이브·기존 스펙 0건. 라이브 /calc/acqtax는 취득세, /calc/cartax는 자동차세로 보유세인 재산세 계산기가 없음. 지방세법 [시행 2027.1.1.]과 시행령 제37060호로 2027년 공정시장가액비율 60%(1주택 43~45% 특례는 2026년도 납세의무 성립분 한정), 1세대 1주택 특례세율(9억 이하 0.05~0.35%), 도시지역분 0.14%, 지방교육세 20%, 과세표준상한 5%가 조문으로 고정. Suggest "주택 재산세 계산기·재산세 공정시장가액비율 2027·2027년 재산세". |
| 2027 산재 휴업급여 계산기 (sick-leave-benefit) | 선정 (2순위) | 라이브·기존 스펙 0건. 고용노동부고시 제2026-113호(2027.1.1.~12.31.)로 최고 보상기준 274,575원·최저 85,600원이 확정되고, 산업재해보상보험법 §52(70%·3일 이내 미지급)·§54(저소득 특례 90%/80% 상한/최저임금액)·§36⑦(최저 보상기준 미적용)로 수식 고정 가능. 7차 팩에서 차기 후보로 보류했던 주제. Suggest "산재 휴업급여 계산기·휴업급여 계산기·산재 휴업급여 평균임금". |
| 2027 해고예고수당 계산기 (dismissal-notice-pay) | 선정 (3순위) | 라이브·기존 스펙 0건. 라이브 /calc/severance는 퇴직금, /calc/annual-leave는 연차수당으로 해고예고수당 계산기가 없음. 근로기준법 §26(30일 전 예고·30일분 이상 통상임금·3개월 미만 등 예외)과 시행령 §6(통상임금·209시간 환산)으로 수식 고정, 고용노동부 1350 상담 예시(월 2,666,666원 → 3,062,160원)로 교차 확인. Suggest "해고예고수당 계산기·해고예고수당 계산법·해고예고수당 30일분". |
| 증여세·상속세 계산기 | 제외 — 라이브·기존 스펙 중복 | 증여세는 라이브 /calc/gift-tax, 상속세는 1차 팩 inheritance-tax로 이미 제공. |
| 종합소득세·프리랜서 3.3% 환급 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 freelance-tax가 스펙만 있고 라이브 미반영 — 5~7차 팩과 동일 기준으로 중복 제외. |
| 취득세 계산기 | 제외 — 라이브 중복 | 라이브 /calc/acqtax(주택 취득세)가 6억·9억 세율·생애최초 감면·농특세까지 제공. |
| 전월세 전환율·중개보수(복비) 계산기 | 제외 — 라이브·기존 스펙 중복 | 전월세 전환율은 라이브 /calc/rent-conversion, 중개보수는 1차 팩 brokerage-fee로 스테이징. |
| 연차수당·주휴수당 계산기 | 제외 — 라이브 중복 | 연차수당은 라이브 /calc/annual-leave, 주휴수당은 라이브 /calc/minwage가 2027 최저시급 10,700원 기준으로 제공. |
| 자동차세 계산기 | 제외 — 라이브 중복 | 라이브 /calc/cartax가 2027 자동차세·연납까지 제공. |
| 퇴직소득세·육아휴직급여 계산기 | 제외 — 라이브 중복 | 퇴직소득세는 라이브 /calc/retirement-income-tax, 육아휴직 급여는 라이브 /calc/parental-leave, 출산전후휴가 급여는 7차 팩 maternity-pay. |
| 실업급여 계산기 | 제외 — 라이브 중복 | 라이브 /calc/unemployment가 2027 상·하한과 소정급여일수까지 제공. |
| 교통 범칙금·과태료 계산기 | 제외 — 차기 후보 | 도로교통법 시행규칙 별표 28(범칙금·벌점)의 차종·위반유형 표가 넓어 2027년 원문 표 전수 고정 후 차기 팩 후보로 보류. |
| 종합부동산세 계산기 | 제외 — 차기 후보 | 공정시장가액비율·세액공제·1주택자 고령자 공제 등 입력 범위가 넓어 차기 팩 후보로 보류. |
| 임금 지연이자 계산기 | 제외 — 차기 후보 | 근로기준법 §37① 개정(연 40% 이내 범위에서 시행령 이율)의 2027년 시행령 이율과 일수 계산 기준을 확인한 뒤 차기 팩 후보로 보류. |
| 건강보험료 지역가입자 계산기 | 제외 — 차기 후보 | 2027년 보험료율은 확인되나 지역가입자 점수표·부과체계 표를 1차 출처로 전수 고정하기 어려워 차기 팩 후보로 보류(7차 팩과 동일). |
| 기초연금 계산기 | 제외 — 공식 수치 미확정 | 2027년 기초연금 선정기준액·기준연금액 고시가 2027-01-03 기준 확인되지 않아 제외(6차 팩과 동일). |

중복 0건 근거: 선정 3종의 id(property-tax·sick-leave-benefit·dismissal-notice-pay)와 slug(/calc/property-tax·/calc/sick-leave-benefit·/calc/dismissal-notice-pay)가 라이브 한국어 계산기 29종·영문 계산기 40개·기존 신규 스펙 25종·2026-12-23 로컬 스펙 배치 어디에도 없음(대소문자 무시 완전 일치 0건). 라이브 acqtax·cartax·severance·annual-leave와 로컬 스펙 freelance-tax·social-insurance는 의도가 달라 중복으로 제외했다.

### Google Suggest 검색 수요 근거

- `주택 재산세 계산기` → "주택 재산세 계산기"
- `재산세율` → "재산세율", "재산세율 2026", "재산세율 계산", "재산세율 2025", "재산세율 과세표준", "한국 재산세율", "토지 재산세율", "주택 재산세율"
- `재산세 공정시장가액비율 2027` → "재산세 공정시장가액비율 2027"
- `2027년 재산세` → "2027년 재산세"
- `1주택 재산세 계산` → "1주택 재산세 계산"
- `재산세 계산 방법` → "재산세 계산 방법", "재산세 과세 표준 계산 방법", "재산세 세부담 상한 계산 방법", "아파트 재산세 계산 방법", "건축물 재산세 계산 방법", "오피스텔 재산세 계산 방법", "주택 재산세 계산 방법", "토지분 재산세 계산 방법"
- `산재 휴업급여 계산기` → "산재 휴업급여 계산기"
- `휴업급여 계산기` → "휴업급여 계산기", "산재 휴업급여 계산기"
- `산재 휴업급여` → "산재 휴업급여 지급 기간", "산재 휴업급여", "산재 휴업급여 신청", "산재 휴업급여 계산", "산재 휴업급여 평균임금", "산재 휴업급여 지급일", "산재 휴업급여 신청 방법", "산재 휴업급여 디시"
- `휴업급여 계산방법` → "휴업급여 계산방법"
- `산재 휴업급여 평균임금` → "산재 휴업급여 평균임금", "산재 휴업급여 평균임금 산정"
- `산재 휴업급여 지급 기간` → "산재 휴업급여 지급 기간"
- `해고예고수당 계산기` → "해고예고수당 계산기"
- `해고예고수당 계산법` → "해고예고수당 계산법"
- `해고예고수당 30일분` → "해고예고수당 30일분"
- `해고예고수당 지급 조건` → "해고예고수당 지급 조건"
- `해고예고수당 조건` → "해고예고수당 조건", "해고예고수당 지급 조건"
- `통상임금 계산` → "통상임금 계산법", "통상임금 계산", "통상임금 계산기", "통상임금 계산식", "통상임금 계산기 엑셀", "통상임금 계산 기준", "통상임금 계산 공식", "통상임금 계산 시점"

## 2. 검산·출처 요약

- **테스트**: 108개(본 90 + 보충 18) · 통과 **108/108** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 2196개)
- **출처**: 35개 전량 HTTP 200 (2027-01-03 05:56 KST)
- **앵커 검증**: 64/64 일치 · 세율표 이미지 2/2 확인
- **관련 계산기 링크**: 13/13 HTTP 200
- **품질 가드(면제·0원 분기 net 보존)**: 재산세 소액면제 산출세액 유지 True · 과세표준상한 True · 휴업급여 3일 이내 1일 지급액 유지 True · 해고예고수당 0원 시 통상임금 유지 True · 재산세 합계 정합 True · 휴업급여 합계 정합 True
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `property-tax` | 1679 | 10 | 5 | 3 | 1 | 36/36 | 14/14 |
| `sick-leave-benefit` | 1627 | 10 | 5 | 3 | 1 | 36/36 | 12/12 |
| `dismissal-notice-pay` | 1592 | 10 | 5 | 3 | 1 | 36/36 | 9/9 |

---

## 1) 2027 주택 재산세 계산기 — 공정시장가액비율 60%·1주택 특례세율·도시지역분 (`property-tax`)

- **라우트**: `/calc/property-tax` · 영문 `/en/calc/property-tax` · 해시 `#calc-property-tax`
- **seoTitle** (38자): 2027 주택 재산세 계산기 — 1주택 특례세율·도시지역분 | 디픽넷
- **seoDescription** (109자): 2027년 주택 재산세를 공시가격으로 계산합니다. 공정시장가액비율 60%, 과세표준상한 5%, 1세대 1주택 특례세율(9억 이하), 도시지역분 0.14%, 지방교육세 20%, 7·9월 납부액까지.
- **oneLiner**: 공시가격과 1세대 1주택 여부, 전년도 공시가격을 넣으면 2027년 공정시장가액비율 60%와 과세표준상한, 특례세율(0.05~0.35%)·표준세율(0.1~0.4%), 도시지역분·지방교육세까지 합한 재산세와 7월·9월 납부액을 계산합니다.
- **본문 글자(공백 제외)**: 1679자 (with spaces 2070) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `publicPrice` | 주택 공시가격 (시가표준액) | text | 원 | 500000000 | 0~3000000000 | 매년 4~5월 공개되는 개별주택가격·공동주택가격(부속토지 포함)입니다. 과세기준일(6월 1일) 현재 공시가격을 넣으세요. |
| `oneHousehold` | 1세대 1주택 여부 | segment | - | single | -~- | 1세대 1주택이고 공시가격이 9억 원 이하일 때만 특례세율(0.05~0.35%)이 적용됩니다. 9억 원을 넘거나 다주택이면 표준세율(0.1~0.4%)입니다. |
| `priorPublicPrice` | 전년도 공시가격 (과세표준상한용, 선택) | text | 원 | 0 | 0~3000000000 | 전년도 공시가격입니다. 0이면 과세표준상한을 적용하지 않습니다. 올해 공시가격이 전년보다 5% 넘게 오를 때 상한이 걸립니다. |
| `urbanArea` | 도시지역분 적용 | segment | - | yes | -~- | 도시지역 안 주택에는 과세표준의 0.14%(조례 0.14~0.23%)를 도시지역분으로 더합니다. 대부분의 주택이 해당합니다. |

- `oneHousehold` 선택값: single=1세대 1주택 / other=다주택·법인 등
- `urbanArea` 선택값: yes=도시지역 (적용) / no=미적용 (읍·면 등)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_taxbase` | taxBaseBeforeCap = floor(publicPrice × 60 ÷ 100) | 지방세법 §110①·시행령 §109①2 — 주택 공시가격 × 공정시장가액비율 60%. |
| `F2_cap` | priorBaseEquiv = floor(priorPublicPrice × 60 ÷ 100); taxBaseCap = priorBaseEquiv + floor(taxBaseBeforeCap × 5 ÷ 100); taxBase = (priorPublicPrice > 0 and taxBaseBeforeCap > taxBaseCap) ? taxBaseCap : taxBaseBeforeCap | 지방세법 §110③·시행령 §109의2 — 과세표준상한액. 전년도 공시가격이 0이면 상한 미적용. |
| `F3_special` | oneHouseSpecial = (oneHousehold = single) and (0 < publicPrice ≤ 900,000,000) | 지방세법 §111의2① — 시가표준액 9억 원 이하 1세대 1주택. |
| `F4_baseTax` | rateType=special: fixedWon + floor((taxBase − thresholdWon) × ratePct ÷ 100) (0.05/0.1/0.2/0.35%); rateType=standard: 같은 방식 (0.1/0.15/0.25/0.4%) | 지방세법 §111①3나목·§111의2① 세율표 — 구간별 기본세액 + 기준 초과분 × 세율. |
| `F5_urban` | urbanTax = (urbanArea = yes) ? floor(taxBase × 14 ÷ 10000) : 0 | 지방세법 §112①2 — 과세표준의 1,000분의 1.4(조례 2.3 이내 조정). |
| `F6_edu` | educationTax = floor(baseTax × 20 ÷ 100) | 지방세법 §151①6 — 도시지역분을 제외한 재산세액의 20%. |
| `F7_total` | assessedTotal = baseTax + urbanTax + educationTax; propertyTaxAmount = baseTax + urbanTax | 산출세액 합계와 재산세액(지방교육세 제외). |
| `F8_small` | smallAmountExempt = 0 < propertyTaxAmount < 2,000; totalPayable = smallAmountExempt ? 0 : assessedTotal | 지방세법 §119 — 고지서 1장당 재산세 징수세액 2천원 미만 소액 징수면제. |
| `F9_installment` | propertyTaxAmount ≤ 200,000 ? (july=totalPayable, sep=0, julyLump=true) : (july=floor(totalPayable ÷ 2), sep=totalPayable − july) | 지방세법 §115①3 — 주택 7월·9월 각 1/2, 20만 원 이하 7월 일괄(조례). |
| `F10_effective` | effectiveRatePct = round2(totalPayable ÷ publicPrice × 100) | 공시가격 대비 실효세율(%). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 공시가격 5억·1세대 1주택·도시지역 — 표준 예시 | taxBase=300000000, rateType=special, baseTax=420000, urbanTax=420000, educationTax=84000, assessedTotal=924000 | 과표 3억, 특례 0.2% 구간, 본세 420,000, 도시지역분 420,000, 지방교육세 84,000, 총 924,000, 7월·9월 각 462,000, 실효 0.18% |
| 본 | TC2 | 공시가격 3억·1세대 1주택 | taxBase=180000000, rateType=special, baseTax=180000, urbanTax=252000, educationTax=36000, assessedTotal=468000 | 과표 1.8억, 특례 0.2% 180,000, 도시지역분 252,000, 교육세 36,000, 총 468,000 |
| 본 | TC3 | 공시가격 9억·1세대 1주택 — 특례 상한 경계 포함 | taxBase=540000000, rateType=special, baseTax=1260000, urbanTax=756000, educationTax=252000, assessedTotal=2268000 | 과표 5.4억, 특례 0.35% 1,260,000, 도시지역분 756,000, 교육세 252,000, 총 2,268,000 |
| 본 | TC4 | 공시가격 9억 1원·1세대 1주택 — 특례 배제(표준세율) | taxBase=540000000, rateType=standard, baseTax=1530000, urbanTax=756000, educationTax=306000, assessedTotal=2592000 | 과표 5.4억(절사), 표준 0.4% 1,530,000, 총 2,592,000 |
| 본 | TC5 | 공시가격 9억·다주택 — 표준세율 | taxBase=540000000, rateType=standard, baseTax=1530000, urbanTax=756000, educationTax=306000, assessedTotal=2592000 | 과표 5.4억, 표준 0.4% 1,530,000, 도시지역분 756,000, 교육세 306,000, 총 2,592,000 |
| 본 | TC6 | 공시가격 10억·1세대 1주택 — 9억 초과 표준세율 | taxBase=600000000, rateType=standard, baseTax=1770000, urbanTax=840000, educationTax=354000, assessedTotal=2964000 | 과표 6억, 표준 0.4% 1,770,000, 도시지역분 840,000, 교육세 354,000, 총 2,964,000 |
| 본 | TC7 | 공시가격 6,000만 원 과세표준 경계 — 특례 0.05% | taxBase=60000000, rateType=special, baseTax=30000, urbanTax=84000, educationTax=6000, assessedTotal=120000 | 과표 6,000만, 특례 0.05% 30,000, 도시지역분 84,000, 교육세 6,000, 총 120,000, 재산세액 114,000 ≤ 20만 → 7월 전액 |
| 본 | TC8 | 공시가격 1억·다주택 — 표준 0.1% 구간 | taxBase=60000000, rateType=standard, baseTax=60000, urbanTax=84000, educationTax=12000, assessedTotal=156000 | 과표 6,000만, 표준 0.1% 60,000, 도시지역분 84,000, 교육세 12,000, 총 156,000, 7월 일괄 |
| 본 | TC9 | 공시가격 2억 5천만 원 — 특례 0.1% 구간 | taxBase=150000000, rateType=special, baseTax=120000, urbanTax=210000, educationTax=24000, assessedTotal=354000 | 과표 1.5억, 특례 0.1% 구간: 30,000+9,000만×0.1%=120,000, 도시지역분 210,000, 교육세 24,000, 총 354,000 |
| 본 | TC10 | 공시가격 4억·1주택 — 특례 0.2% 구간 | taxBase=240000000, rateType=special, baseTax=300000, urbanTax=336000, educationTax=60000, assessedTotal=696000 | 과표 2.4억, 특례 300,000, 도시지역분 336,000, 교육세 60,000, 총 696,000 |
| 본 | TC11 | 공시가격 6억·1주택 — 특례 0.35% 구간 진입 | taxBase=360000000, rateType=special, baseTax=630000, urbanTax=504000, educationTax=126000, assessedTotal=1260000 | 과표 3.6억, 특례 420,000+0.6억×0.35%=630,000, 도시지역분 504,000, 교육세 126,000, 총 1,260,000 |
| 본 | TC12 | 공시가격 15억·다주택 — 표준 0.4% 최상단 | taxBase=900000000, rateType=standard, baseTax=2970000, urbanTax=1260000, educationTax=594000, assessedTotal=4824000 | 과표 9억, 표준 2,970,000, 도시지역분 1,260,000, 교육세 594,000, 총 4,824,000 |
| 본 | TC13 | 도시지역분 미적용(읍·면) | taxBase=300000000, rateType=special, baseTax=420000, urbanTax=0, educationTax=84000, assessedTotal=504000 | 본세 420,000, 도시지역분 0, 교육세 84,000, 총 504,000 |
| 본 | TC14 | 과세표준상한 적용 — 전년 4억→올해 5억 | taxBase=255000000, rateType=special, baseTax=330000, urbanTax=357000, educationTax=66000, assessedTotal=753000 | 상한 2억 5,500만, 과표 2억 5,500만, 본세 330,000, 도시지역분 357,000, 교육세 66,000, 총 753,000 |
| 본 | TC15 | 과세표준상한 미적용 — 전년 5억→올해 5억 | taxBase=300000000, rateType=special, baseTax=420000, urbanTax=420000, educationTax=84000, assessedTotal=924000 | 상한 3억 1,500만 > 산정액 3억 → 미적용, 총 924,000 |
| 본 | TC16 | 과세표준상한 적용 — 전년 3억→올해 4억 | taxBase=192000000, rateType=special, baseTax=204000, urbanTax=268800, educationTax=40800, assessedTotal=513600 | 상한 1억 9,200만, 과표 1억 9,200만, 본세 204,000, 도시지역분 268,800, 교육세 40,800, 총 513,600 |
| 본 | TC17 | 과세표준상한 적용 — 전년 4억→올해 4.5억 | taxBase=253500000, rateType=special, baseTax=327000, urbanTax=354900, educationTax=65400, assessedTotal=747300 | 상한 2억 5,350만, 본세 327,000, 도시지역분 354,900, 교육세 65,400, 총 747,300 |
| 본 | TC18 | 소액 징수면제 — 공시가격 100만 원 | taxBase=600000, rateType=special, baseTax=300, urbanTax=840, educationTax=60, assessedTotal=1200 | 과표 600,000, 본세 300, 도시지역분 840 → 재산세액 1,140 < 2,000 → 산출 1,200 유지, 납부 0, 7월·9월 0 |
| 본 | TC19 | 소액 징수면제 아님 — 공시가격 2,000만 원 | taxBase=12000000, rateType=special, baseTax=6000, urbanTax=16800, educationTax=1200, assessedTotal=24000 | 과표 1,200만, 본세 6,000, 도시지역분 16,800, 교육세 1,200 → 재산세액 22,800 ≥ 2,000 → 산출 24,000 징수, 7월 일괄 |
| 본 | TC20 | 20만 원 일괄 경계 아래 — 공시가격 1.5억(재산세액 186,000) | taxBase=90000000, rateType=special, baseTax=60000, urbanTax=126000, educationTax=12000, assessedTotal=198000 | 재산세액 186,000 ≤ 200,000 → 총 198,000 7월 전액, 9월 0 |
| 본 | TC21 | 20만 원 일괄 경계 위 — 공시가격 1.6억(재산세액 200,400) | taxBase=96000000, rateType=special, baseTax=66000, urbanTax=134400, educationTax=13200, assessedTotal=213600 | 재산세액 200,400 > 200,000 → 총 213,600, 7월 106,800·9월 106,800 |
| 본 | TC22 | 공시가격 0원 — 모든 세액 0 | taxBase=0, rateType=standard, baseTax=0, urbanTax=0, educationTax=0, assessedTotal=0 | 과표 0, 본세 0, 총 0, 특례 false, 소액면제 false |
| 본 | TC23 | 공시가격 2억·1주택 — 특례 0.1% 구간 경계(과표 1.2억) | taxBase=120000000, rateType=special, baseTax=90000, urbanTax=168000, educationTax=18000, assessedTotal=276000 | 과표 1.2억, 특례 30,000+6,000만×0.1%=90,000, 도시지역분 168,000, 교육세 18,000, 총 276,000 |
| 본 | TC24 | 공시가격 8억·1주택 — 특례 0.35% 구간 | taxBase=480000000, rateType=special, baseTax=1050000, urbanTax=672000, educationTax=210000, assessedTotal=1932000 | 과표 4.8억, 특례 1,050,000, 도시지역분 672,000, 교육세 210,000, 총 1,932,000 |
| 본 | TC25 | 공시가격 7억·다주택 — 표준 0.4% 구간 | taxBase=420000000, rateType=standard, baseTax=1050000, urbanTax=588000, educationTax=210000, assessedTotal=1848000 | 과표 4.2억, 표준 1,050,000, 도시지역분 588,000, 교육세 210,000, 총 1,848,000 |
| 본 | TC26 | 상한 적용 후에도 20만 원 이하 — 전년 1억→올해 1.5억·1주택 | taxBase=64500000, rateType=special, baseTax=34500, urbanTax=90300, educationTax=6900, assessedTotal=131700 | 산정 과표 9,000만, 상한 6,000만+450만=6,450만 → 과표 6,450만, 본세 34,500, 도시지역분 90,300, 교육세 6,900, 총 131,700, 7월 일괄 |
| 본 | TC27 | 쉼표 문자열 입력·잘못된 선택값 보정 | taxBase=300000000, rateType=special, baseTax=420000, urbanTax=420000, educationTax=84000, assessedTotal=924000 | 쉼표 제거 5억, 잘못된 값 → single·도시지역 yes·전년 0, TC1과 동일 924,000 |
| 본 | TC28 | 공시가격 30억 상한 클램프 | taxBase=1800000000, rateType=standard, baseTax=6570000, urbanTax=2520000, educationTax=1314000, assessedTotal=10404000 | 30억으로 절단, 과표 18억, 표준 570,000+15억×0.4%=6,570,000, 도시지역분 2,520,000, 교육세 1,314,000, 총 10,404,000 |
| 본 | TC29 | 공시가격 소수·음수 보정 | taxBase=0, rateType=standard, baseTax=0, urbanTax=0, educationTax=0, assessedTotal=0 | 음수 → 0, 전년 0, 모든 세액 0 |
| 본 | TC30 | 공시가격 1,000,000,001원·1주택 — 절사 확인 | taxBase=600000000, rateType=standard, baseTax=1770000, urbanTax=840000, educationTax=354000, assessedTotal=2964000 | 과표 600,000,000(절사), 표준 1,770,000, 총 2,964,000(TC6과 동일) |
| 보충 | SC1 | 공시가격 8,000,001원 — 소액면제 경계 직전 | taxBase=4800000, rateType=special, baseTax=2400, urbanTax=6720, educationTax=480, assessedTotal=9600 | 과표 4,800,000, 본세 2,400, 도시지역분 6,720, 교육세 480 → 재산세액 9,120 ≥ 2,000 → 산출 9,600 징수 |
| 보충 | SC2 | 공시가격 5,000,001원 — 과표 3,000,000 본세 1,500+도시 4,200 | taxBase=3000000, rateType=special, baseTax=1500, urbanTax=4200, educationTax=300, assessedTotal=6000 | 본세 1,500, 도시지역분 4,200, 교육세 300 → 재산세액 5,700 ≥ 2,000 → 산출 6,000 징수 |
| 보충 | SC3 | 도시지역 미적용·다주택 5억 | taxBase=300000000, rateType=standard, baseTax=570000, urbanTax=0, educationTax=114000, assessedTotal=684000 | 과표 3억, 표준 570,000, 도시 0, 교육세 114,000, 총 684,000 |
| 보충 | SC4 | 상한 적용·도시지역 미적용 1주택 4억(전년 3억) | taxBase=192000000, rateType=special, baseTax=204000, urbanTax=0, educationTax=40800, assessedTotal=244800 | 과표 1억 9,200만, 본세 204,000, 교육세 40,800, 총 244,800 |
| 보충 | SC5 | 공시가격 9,000,000,000원(90억)·다주택 상한 클램프 | taxBase=1800000000, rateType=standard, baseTax=6570000, urbanTax=2520000, educationTax=1314000, assessedTotal=10404000 | 30억 절단 → TC28과 동일 10,404,000 |
| 보충 | SC6 | 공시가격 12억·1주택(표준) + 전년 12억(상한 미적용) | taxBase=720000000, rateType=standard, baseTax=2250000, urbanTax=1008000, educationTax=450000, assessedTotal=3708000 | 과표 7.2억, 표준 2,250,000, 총 3,708,000, 상한 7억 5,600만 > 7.2억 미적용 |

### 핵심 요약 비교표

**2027년 주택 재산세 예시 (도시지역 적용, 1세대 1주택은 공시가격 9억 원 이하 특례세율)**

| 공시가격 | 과세표준(60%) | 재산세 본세 | 도시지역분 | 지방교육세 | 총 납부세액 |
|---|---|---|---|---|---|
| 3억 원 (1주택) | 1억 8,000만 원 | 18만 원 | 25만 2,000원 | 3만 6,000원 | 46만 8,000원 |
| 5억 원 (1주택) | 3억 원 | 42만 원 | 42만 원 | 8만 4,000원 | 92만 4,000원 |
| 9억 원 (1주택) | 5억 4,000만 원 | 126만 원 | 75만 6,000원 | 25만 2,000원 | 226만 8,000원 |
| 10억 원 (표준세율) | 6억 원 | 177만 원 | 84만 원 | 35만 4,000원 | 296만 4,000원 |
| 15억 원 (표준세율) | 9억 원 | 297만 원 | 126만 원 | 59만 4,000원 | 482만 4,000원 |

### 체크리스트

1. 과세기준일 6월 1일 현재 소유한 주택의 공시가격을 확인하세요. 공시가격은 4~5월 부동산공시가격 알리미에서 열람할 수 있습니다.
2. 1세대 1주택 특례는 공시가격 9억 원 이하이면서 주민등록상 1세대가 국내 주택을 1채만 소유할 때만 적용됩니다.
3. 도시지역분은 지자체 조례에 따라 달라질 수 있으므로 실제 고지서는 위택스와 지자체 안내로 확인하세요.

### FAQ

- **Q. 2027년에도 1주택 공정시장가액비율 43~45%가 적용되나요?**
  A. 아닙니다. 지방세법 시행령 제109조 제1항 제2호의 43~45% 특례는 2026년도에 납세의무가 성립하는 재산세에만 적용되고, 2027년 납세의무 성립분부터는 주택 60%가 적용됩니다.
- **Q. 공시가격이 정확히 9억 원이면 특례세율을 받나요?**
  A. 예. 지방세법 제111조의2는 시가표준액이 9억 원 이하인 1세대 1주택에 특례세율을 적용하므로, 공시가격 9억 원이면 과세표준 5억 4,000만 원에 0.35% 구간이 적용되어 본세는 126만 원입니다.
- **Q. 공시가격이 9억 원을 1원이라도 넘으면 세금이 얼마나 오르나요?**
  A. 표준세율(3억 원 초과 0.4%)로 바뀝니다. 공시가격 9억 1원이면 과세표준 5억 4,000만 원에 본세 153만 원으로, 특례 126만 원보다 27만 원 많습니다.
- **Q. 7월과 9월에 나눠 내는 기준은 무엇인가요?**
  A. 주택 재산세는 7월 16~31일과 9월 16~30일에 절반씩 내며, 재산세액이 20만 원 이하이면 조례에 따라 7월에 전액 냅니다.
- **Q. 재산세가 2천 원만 나와도 내야 하나요?**
  A. 지방세법 제119조에 따라 고지서 1장당 재산세로 징수할 세액이 2천 원 미만이면 징수하지 않습니다. 이 계산기는 이 경우 납부액을 0원으로 표시합니다.

### 주의 문구

- 이 계산기는 주거용 주택(부속토지 포함)만 계산하며 토지·건축물·별장·선박·항공기는 제외합니다.
- 2027년 공정시장가액비율은 2027년 1월 1일 시행 지방세법 시행령 제109조에 따른 것으로, 2027년 상반기 추가 개정 시 달라질 수 있습니다.
- 도시지역분은 지자체 조례에 따라 0.14~0.23% 범위에서 다르고, 실제 부과세액은 위택스와 지자체 고지서로 확인하세요.
- 감면·세액공제(자동이체 등), 1세대 1주택 해당 여부 판정은 반영하지 않았습니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalPayable` — 총 납부세액
- 표시 항목: 총 납부세액(totalPayable), 재산세 본세(baseTax), 도시지역분(urbanTax), 지방교육세(educationTax), 실효세율(effectiveRatePct)
- 하단 각주: 비공식 참고용 추정치 · 지방세법 §110·§111·§111의2·§112·§115·§151, 시행령 §109 기준 (기준일 2027-01-03) / dpick.net/calc/property-tax · 디픽넷
- 파일명 패턴: `dpick-property-tax-{publicPrice}.png`
- 공유 문구: 공시가격 {publicPrice}원 → 2027 재산세 {totalPayable}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/acqtax` 주택 취득세 계산기 — 집을 살 때 내는 취득세와 매년 내는 재산세 비교
- `/calc/cartax` 2027 자동차세 연납·자동차세 계산기 — 재산세와 함께 내는 대표 지방세
- `/calc/transfer-tax` 양도소득세 계산기 — 집을 팔 때 양도소득세와 보유세 비교
- `/calc/gift-tax` 증여세 계산기 — 주택을 증여할 때 증여세와 보유세 비교
- `/calc/housing-score` 주택청약 가점 계산기 — 내 집 마련 계획과 보유세 점검
- `/calc/loan` 대출 월 상환액 계산기 — 보유세와 주택담보대출 상환액 함께 계산

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `PT-LAW-110` | 법제처 국가법령정보센터 | 지방세법 제110조(과세표준) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011000&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 5559 |
| `PT-LAW-111` | 법제처 국가법령정보센터 | 지방세법 제111조(세율) — 주택 표준세율 | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011100&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 7995 |
| `PT-LAW-111-TABLE` | 법제처 국가법령정보센터 (세율표 이미지) | 지방세법 제111조 제1항 제3호나목 주택 표준세율표 | 시행 2027. 1. 1. [법률 제22177호] | https://www.law.go.kr/LSW/flDownload.do?flSeq=22166364 | 200 | 4027 |
| `PT-LAW-111-2` | 법제처 국가법령정보센터 | 지방세법 제111조의2(1세대 1주택에 대한 주택 세율 특례) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011102&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 6040 |
| `PT-LAW-111-2-TABLE` | 법제처 국가법령정보센터 (세율표 이미지) | 지방세법 제111조의2 제1항 1세대 1주택 특례세율표 | 시행 2027. 1. 1. [법률 제22177호] | https://www.law.go.kr/LSW/flDownload.do?flSeq=91335679 | 200 | 3884 |
| `PT-LAW-112` | 법제처 국가법령정보센터 | 지방세법 제112조(재산세 도시지역분) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011200&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 7842 |
| `PT-LAW-115` | 법제처 국가법령정보센터 | 지방세법 제115조(납기) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011500&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 5478 |
| `PT-LAW-119` | 법제처 국가법령정보센터 | 지방세법 제119조(소액 징수면제) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011900&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 4385 |
| `PT-LAW-122` | 법제처 국가법령정보센터 | 지방세법 제122조(세 부담의 상한) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=012200&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 5106 |
| `PT-LAW-151` | 법제처 국가법령정보센터 | 지방세법 제151조(과세표준과 세율 — 지방교육세) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=015100&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 10670 |
| `PT-DEC-109` | 법제처 국가법령정보센터 | 지방세법 시행령 제109조(공정시장가액비율) | 시행 2027. 1. 1. [대통령령 제37060호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010900&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5724 |
| `PT-DEC-109-2` | 법제처 국가법령정보센터 | 지방세법 시행령 제109조의2(과세표준상한액) | 시행 2027. 1. 1. [대통령령 제37060호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010902&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5063 |
| `PT-DEC-110-2` | 법제처 국가법령정보센터 | 지방세법 시행령 제110조의2(재산세 세율 특례 대상 1세대 1주택의 범위) | 시행 2027. 1. 1. [대통령령 제37060호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011002&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 15827 |
| `PT-WETAX` | 행정안전부 위택스 | 위택스 — 지방세 조회·납부 | 확인 2027-01-03 | https://www.wetax.go.kr/ | 200 | 5157 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 1세대 1주택 공정시장가액비율** — 2027.1.1. 시행 시행령 §109①2 단서가 43~45% 특례를 "2026년도에 납세의무가 성립하는 재산세"로 한정 — 2027년 납세의무 성립분은 주택 60% 적용으로 계산 (영향: F1, 후속: 2027년 상반기 시행령 추가 개정·입법예고 시 비율 갱신)
- **도시지역분 조례 세율** — 법 §112①2 표준 1,000분의 1.4, 조례 1,000분의 2.3 이내 조정 — 계산기는 표준 0.14% 고정 (영향: F5, 후속: 지자체 조례별 세율 안내 추가 검토)
- **7월 일괄 부과 20만 원 기준 범위** — 법 §115①3 단서 "해당 연도에 부과할 세액" — 계산기는 지방교육세를 제외한 재산세액(본세+도시지역분) 기준으로 판정 (영향: F9, 후속: 지자체 실무 기준 확인 후 필요 시 조정)
- **지방세 원 미만 절사** — 지방세법에 단수 처리 명문 조항 없음 — 지방세 실무 관행대로 원 미만 버림 적용 (영향: roundingRules, 후속: 행정안전부 지침 확인)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=84, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 산재 휴업급여 계산기 — 평균임금 70%·최고보상기준 274,575원·최저임금 보장 (`sick-leave-benefit`)

- **라우트**: `/calc/sick-leave-benefit` · 영문 `/en/calc/sick-leave-benefit` · 해시 `#calc-sick-leave-benefit`
- **seoTitle** (40자): 2027 산재 휴업급여 계산기 — 평균임금 70%·최고보상기준 | 디픽넷
- **seoDescription** (97자): 2027년 산재 휴업급여를 계산합니다. 평균임금 70%, 최고보상기준 274,575원, 저소득 특례 68,480원·최저임금 85,600원, 3일 이내 미지급, 총 수령액까지.
- **oneLiner**: 1일 평균임금과 휴업일수를 넣으면 2027년 최고보상기준 274,575원, 평균임금 70% 지급액, 저소득 근로자 특례(68,480원·최저임금 85,600원), 3일 이내 미지급을 반영한 1일 휴업급여와 총 수령액을 계산합니다.
- **본문 글자(공백 제외)**: 1627자 (with spaces 1939) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `dailyAvgWage` | 1일 평균임금 | text | 원 | 100000 | 0~10000000 | 재해 발생일 이전 3개월 동안 지급된 임금 총액을 그 기간의 총일수로 나눈 금액입니다. 2027년 최고보상기준 274,575원을 넘으면 최고보상기준으로 바꿔 계산합니다. |
| `lostDays` | 휴업일수 (요양 때문에 취업하지 못한 날) | text | 일 | 30 | 0~365 | 요양으로 일하지 못한 날수입니다. 3일 이내이면 지급하지 않고, 4일 이상이면 해당 일수 전체에 대해 지급합니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_appliedAvg` | appliedAvgWage = min(dailyAvgWage, 274,575); maxCapApplied = dailyAvgWage > 274,575 | 산업재해보상보험법 §36⑦·고용노동부고시 제2026-113호 — 최고 보상기준을 넘으면 최고 보상기준으로 대체(휴업급여에는 최저 보상기준 미적용). |
| `F2_base70` | baseDaily70 = floor(appliedAvgWage × 70 ÷ 100) | 산업재해보상보험법 §52 — 1일당 평균임금의 100분의 70. |
| `F3_lowIncome` | lowIncome = baseDaily70 ≤ 68,480 (= 85,600 × 80%) | 산업재해보상보험법 §54① — 최저 보상기준 금액의 100분의 80과 비교. |
| `F4_lowIncomeAmount` | alt90 = floor(appliedAvgWage × 90 ÷ 100); alt90 ≤ 68,480 ? dailyBenefit = max(alt90, 85,600) : dailyBenefit = 68,480 | §54① 본문·단서·§54② — 90%가 80% 이하이면 90%와 최저임금액(85,600원) 중 큰 금액, 90%가 80%를 넘으면 68,480원 상한. |
| `F5_standard` | lowIncome=false → dailyBenefit = baseDaily70 | §52 본문 — 평균임금의 70%. |
| `F6_total` | payable = lostDays ≥ 4; payableDays = payable ? lostDays : 0; totalBenefit = payable ? dailyBenefit × lostDays : 0 | §52 단서 — 취업하지 못한 기간이 3일 이내이면 지급하지 않음. |
| `F7_monthly` | monthlyEquivalent = dailyBenefit × 30 | 30일 기준 단순 월 환산액. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 평균임금 100,000원·휴업 30일 — 70% | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=30, totalBenefit=2100000 | base70 70,000 > 68,480 → standard, 1일 70,000, 총 2,100,000, 월환산 2,100,000 |
| 본 | TC2 | 평균임금 150,000원·휴업 30일 | dailyAvgWage=150000, appliedAvgWage=150000, rateType=standard, dailyBenefit=105000, payableDays=30, totalBenefit=3150000 | 1일 105,000, 총 3,150,000 |
| 본 | TC3 | 평균임금 274,575원 — 최고보상기준 경계값 | dailyAvgWage=274575, appliedAvgWage=274575, rateType=standard, dailyBenefit=192202, payableDays=30, totalBenefit=5766060 | maxCapApplied false, 1일 192,202, 총 5,766,060 |
| 본 | TC4 | 평균임금 274,576원 — 최고보상기준 초과 | dailyAvgWage=274576, appliedAvgWage=274575, rateType=standard, dailyBenefit=192202, payableDays=30, totalBenefit=5766060 | maxCapApplied true, 적용 274,575, 1일 192,202, 총 5,766,060 |
| 본 | TC5 | 평균임금 500,000원·휴업 10일 — 상한 | dailyAvgWage=500000, appliedAvgWage=274575, rateType=standard, dailyBenefit=192202, payableDays=10, totalBenefit=1922020 | 1일 192,202, 총 1,922,020 |
| 본 | TC6 | 평균임금 97,830원 — 저소득 특례 직전(70% 68,481) | dailyAvgWage=97830, appliedAvgWage=97830, rateType=standard, dailyBenefit=68481, payableDays=30, totalBenefit=2054430 | standard, 1일 68,481, 총 2,054,430 |
| 본 | TC7 | 평균임금 97,829원 — 저소득 특례 80% 상한 | dailyAvgWage=97829, appliedAvgWage=97829, rateType=low-income-80cap, dailyBenefit=68480, payableDays=30, totalBenefit=2054400 | base70 68,480 ≤ 68,480 → 90% 88,046 > 68,480 → 1일 68,480, 총 2,054,400, rateType low-income-80cap |
| 본 | TC8 | 평균임금 80,000원 — 90%가 80% 상한 초과 | dailyAvgWage=80000, appliedAvgWage=80000, rateType=low-income-80cap, dailyBenefit=68480, payableDays=30, totalBenefit=2054400 | base70 56,000, 90% 72,000 > 68,480 → 1일 68,480, 총 2,054,400 |
| 본 | TC9 | 평균임금 76,090원 — 90% 68,481로 상한 적용 시작 | dailyAvgWage=76090, appliedAvgWage=76090, rateType=low-income-80cap, dailyBenefit=68480, payableDays=30, totalBenefit=2054400 | base70 53,263, 90% 68,481 > 68,480 → 1일 68,480, 총 2,054,400 |
| 본 | TC10 | 평균임금 76,089원 — 90% 68,480 이하·최저임금 보장 | dailyAvgWage=76089, appliedAvgWage=76089, rateType=minimum-wage, dailyBenefit=85600, payableDays=30, totalBenefit=2568000 | base70 53,262, 90% 68,480 ≤ 68,480 → 68,480 < 85,600 → 1일 85,600, 총 2,568,000, rateType minimum-wage |
| 본 | TC11 | 평균임금 70,000원 — 최저임금액 보장 | dailyAvgWage=70000, appliedAvgWage=70000, rateType=minimum-wage, dailyBenefit=85600, payableDays=30, totalBenefit=2568000 | base70 49,000, 90% 63,000 ≤ 68,480 → 최저임금 85,600, 총 2,568,000 |
| 본 | TC12 | 평균임금 50,000원·휴업 3일 — 3일 이내 미지급 | dailyAvgWage=50000, appliedAvgWage=50000, rateType=minimum-wage, dailyBenefit=85600, payableDays=0, totalBenefit=0 | 1일 85,600 유지, payable false, payableDays 0, 총 0 |
| 본 | TC13 | 평균임금 50,000원·휴업 4일 — 4일 전체 지급 | dailyAvgWage=50000, appliedAvgWage=50000, rateType=minimum-wage, dailyBenefit=85600, payableDays=4, totalBenefit=342400 | 1일 85,600, payableDays 4, 총 342,400 |
| 본 | TC14 | 평균임금 100,000원·휴업 0일 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=0, totalBenefit=0 | 1일 70,000 유지, payable false, 총 0 |
| 본 | TC15 | 평균임금 100,000원·휴업 1일 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=0, totalBenefit=0 | payable false, 총 0 |
| 본 | TC16 | 평균임금 100,000원·휴업 2일 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=0, totalBenefit=0 | payable false, 총 0 |
| 본 | TC17 | 평균임금 100,000원·휴업 3일 — 경계 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=0, totalBenefit=0 | payable false, 총 0, 1일 70,000 |
| 본 | TC18 | 평균임금 100,000원·휴업 4일 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=4, totalBenefit=280000 | payable true, 총 280,000 |
| 본 | TC19 | 평균임금 100,000원·휴업 90일 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=90, totalBenefit=6300000 | 총 6,300,000 |
| 본 | TC20 | 평균임금 100,000원·휴업 365일 상한 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=365, totalBenefit=25550000 | 총 25,550,000 |
| 본 | TC21 | 휴업일수 400일 → 365일 클램프 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=365, totalBenefit=25550000 | lostDays 365, 총 25,550,000 |
| 본 | TC22 | 평균임금 0원 — 최저임금 보장 경계 | dailyAvgWage=0, appliedAvgWage=0, rateType=minimum-wage, dailyBenefit=85600, payableDays=30, totalBenefit=2568000 | base70 0, 90% 0 → 최저임금 85,600, 총 2,568,000, rateType minimum-wage |
| 본 | TC23 | 평균임금 200,000원·휴업 7일 | dailyAvgWage=200000, appliedAvgWage=200000, rateType=standard, dailyBenefit=140000, payableDays=7, totalBenefit=980000 | 1일 140,000, 총 980,000 |
| 본 | TC24 | 평균임금 120,000원·휴업 14일 | dailyAvgWage=120000, appliedAvgWage=120000, rateType=standard, dailyBenefit=84000, payableDays=14, totalBenefit=1176000 | 1일 84,000, 총 1,176,000 |
| 본 | TC25 | 평균임금 95,000원 — 90% 상한 | dailyAvgWage=95000, appliedAvgWage=95000, rateType=low-income-80cap, dailyBenefit=68480, payableDays=30, totalBenefit=2054400 | base70 66,500, 90% 85,500 > 68,480 → 1일 68,480, 총 2,054,400 |
| 본 | TC26 | 평균임금 60,000원 — 최저임금 보장 | dailyAvgWage=60000, appliedAvgWage=60000, rateType=minimum-wage, dailyBenefit=85600, payableDays=5, totalBenefit=428000 | base70 42,000, 90% 54,000 → 최저임금 85,600, 총 428,000 |
| 본 | TC27 | 평균임금 10,000,000원 → 최고보상기준 | dailyAvgWage=10000000, appliedAvgWage=274575, rateType=standard, dailyBenefit=192202, payableDays=0, totalBenefit=0 | 상한 적용 1일 192,202, 1일이라 payable false → 총 0 |
| 본 | TC28 | 쉼표 문자열·잘못된 값 보정 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=30, totalBenefit=2100000 | TC1과 동일 1일 70,000·총 2,100,000 |
| 본 | TC29 | 음수 입력 보정 | dailyAvgWage=0, appliedAvgWage=0, rateType=minimum-wage, dailyBenefit=85600, payableDays=0, totalBenefit=0 | 0·0으로 보정, 1일 85,600, payable false, 총 0 |
| 본 | TC30 | 평균임금 1,000,000원·휴업 60일 — 상한 | dailyAvgWage=1000000, appliedAvgWage=274575, rateType=standard, dailyBenefit=192202, payableDays=60, totalBenefit=11532120 | 1일 192,202, 총 11,532,120 |
| 보충 | SC1 | 평균임금 89,000원·휴업 20일 | dailyAvgWage=89000, appliedAvgWage=89000, rateType=low-income-80cap, dailyBenefit=68480, payableDays=20, totalBenefit=1369600 | base70 62,300, 90% 80,100 > 68,480 → 1일 68,480, 총 1,369,600 |
| 보충 | SC2 | 평균임금 97,828원 — 80% 상한 경계 | dailyAvgWage=97828, appliedAvgWage=97828, rateType=low-income-80cap, dailyBenefit=68480, payableDays=30, totalBenefit=2054400 | base70 68,479 → 저소득, 90% 88,045 > 68,480 → 1일 68,480, 총 2,054,400 |
| 보충 | SC3 | 평균임금 100,001원·휴업 12일 | dailyAvgWage=100001, appliedAvgWage=100001, rateType=standard, dailyBenefit=70000, payableDays=12, totalBenefit=840000 | base70 70,000 (절사), 총 840,000 |
| 보충 | SC4 | 평균임금 274,574원·휴업 30일 | dailyAvgWage=274574, appliedAvgWage=274574, rateType=standard, dailyBenefit=192201, payableDays=30, totalBenefit=5766030 | maxCapApplied false, 274,574×70%=192,201.8 → 192,201, 총 5,766,030 |
| 보충 | SC5 | 평균임금 110,000원·휴업 30일 | dailyAvgWage=110000, appliedAvgWage=110000, rateType=standard, dailyBenefit=77000, payableDays=30, totalBenefit=2310000 | 1일 77,000, 총 2,310,000 |
| 보충 | SC6 | 평균임금 100,000원·휴업 6일 | dailyAvgWage=100000, appliedAvgWage=100000, rateType=standard, dailyBenefit=70000, payableDays=6, totalBenefit=420000 | 1일 70,000, 총 420,000 |

### 핵심 요약 비교표

**2027년 산재 휴업급여 — 1일 평균임금별 1일 지급액 (휴업 30일 기준)**

| 1일 평균임금 | 적용 구분 | 1일 휴업급여 | 30일 총액 |
|---|---|---|---|
| 70,000원 | 저소득 특례·최저임금 보장 | 85,600원 | 2,568,000원 |
| 80,000원 | 저소득 특례·80% 상한 | 68,480원 | 2,054,400원 |
| 100,000원 | 평균임금 70% | 70,000원 | 2,100,000원 |
| 150,000원 | 평균임금 70% | 105,000원 | 3,150,000원 |
| 274,575원 | 평균임금 70% (최고보상기준) | 192,202원 | 5,766,060원 |
| 400,000원 | 최고보상기준 적용 | 192,202원 | 5,766,060원 |

### 체크리스트

1. 요양승인을 받은 뒤 1일 평균임금(재해 전 3개월 임금총액 ÷ 총일수)을 먼저 확인하세요.
2. 휴업일수가 3일 이내이면 지급되지 않으므로 4일 이상인지 확인하세요.
3. 만 61세 이상 고령자 감액·재요양·부분휴업급여는 별도 기준이 있으므로 근로복지공단(1588-0075)에 확인하세요.

### FAQ

- **Q. 휴업급여는 하루에 얼마나 받나요?**
  A. 원칙적으로 1일 평균임금의 70%이고, 2027년에는 최고보상기준 274,575원의 70%인 192,202원이 상한입니다. 평균임금이 낮으면 저소득 특례로 68,480원 또는 85,600원을 받습니다.
- **Q. 3일 아팠는데 휴업급여가 나오나요?**
  A. 아닙니다. 산업재해보상보험법 제52조 단서에 따라 취업하지 못한 기간이 3일 이내이면 지급하지 않습니다. 4일 이상이면 해당 기간 전체에 대해 지급합니다.
- **Q. 최고보상기준을 넘는 급여를 받으면 손해인가요?**
  A. 평균임금이 1일 274,575원을 넘으면 그 금액을 평균임금으로 보고 계산하므로 1일 192,202원이 상한이 됩니다. 이 기준은 2027년 12월 31일까지 적용됩니다.
- **Q. 평균임금이 낮으면 얼마를 보장받나요?**
  A. 평균임금의 70%가 68,480원 이하이면 90%를 적용하고, 90%가 68,480원을 넘으면 68,480원, 68,480원 이하이면 최저임금액 85,600원을 받습니다.
- **Q. 평균임금은 어떻게 계산하나요?**
  A. 재해 발생일 이전 3개월 동안 지급된 임금 총액을 그 기간의 총일수로 나눈 금액입니다. 이 계산기에는 이미 산정한 1일 평균임금을 넣으세요.

### 주의 문구

- 이 계산기는 2027년 최고·최저 보상기준 고시(제2026-113호)와 2027년 최저임금을 기준으로 한 참고용 추정치입니다.
- 만 61세 이상 고령자 감액(§55), 재요양(§56), 부분휴업급여(§53), 평균임금 증감(§36③)은 반영하지 않았습니다.
- 실제 지급액은 근로복지공단의 요양 승인과 평균임금 산정 결과에 따라 달라질 수 있습니다.
- 특수형태근로종사자·노무제공자의 별도 기준은 반영하지 않았습니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalBenefit` — 총 휴업급여
- 표시 항목: 총 휴업급여(totalBenefit), 1일 휴업급여(dailyBenefit), 지급 일수(payableDays), 30일 환산(monthlyEquivalent)
- 하단 각주: 비공식 참고용 추정치 · 산업재해보상보험법 §52·§54, 고용노동부고시 제2026-113호 기준 (기준일 2027-01-03) / dpick.net/calc/sick-leave-benefit · 디픽넷
- 파일명 패턴: `dpick-sick-leave-benefit-{lostDays}.png`
- 공유 문구: 휴업 {lostDays}일 → 2027 산재 휴업급여 {totalBenefit}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/unemployment` 2027 실업급여 모의계산기 — 휴업급여와 실업급여 지급 요건 비교
- `/calc/medical-bill` 병원비 본인부담금·실손보험 계산기 — 요양 중 본인부담금과 실손보상 확인
- `/calc/parental-leave` 육아휴직 급여·6+6 계산기 — 휴업 기간과 육아휴직 급여 비교
- `/calc/salary` 연봉 실수령액 계산기 — 휴업 전후 월급과 실수령액 비교
- `/calc/severance` 퇴직금 계산기 — 장기 요양 후 퇴직 시 퇴직금 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `SL-LAW-52` | 법제처 국가법령정보센터 | 산업재해보상보험법 제52조(휴업급여) | 시행 2026. 7. 1. [법률 제21375호, 2026. 2. 19., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005200&lsNm=%EC%82%B0%EC%97%85%EC%9E%AC%ED%95%B4%EB%B3%B4%EC%83%81%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 4606 |
| `SL-LAW-54` | 법제처 국가법령정보센터 | 산업재해보상보험법 제54조(저소득 근로자의 휴업급여) | 시행 2026. 7. 1. [법률 제21375호, 2026. 2. 19., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005400&lsNm=%EC%82%B0%EC%97%85%EC%9E%AC%ED%95%B4%EB%B3%B4%EC%83%81%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 5127 |
| `SL-LAW-36` | 법제처 국가법령정보센터 | 산업재해보상보험법 제36조(보험급여의 종류와 산정 기준 등) | 시행 2026. 7. 1. [법률 제21375호, 2026. 2. 19., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=003600&lsNm=%EC%82%B0%EC%97%85%EC%9E%AC%ED%95%B4%EB%B3%B4%EC%83%81%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 9172 |
| `SL-LAW-55` | 법제처 국가법령정보센터 | 산업재해보상보험법 제55조(고령자의 휴업급여) | 시행 2026. 7. 1. [법률 제21375호, 2026. 2. 19., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005500&lsNm=%EC%82%B0%EC%97%85%EC%9E%AC%ED%95%B4%EB%B3%B4%EC%83%81%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 4821 |
| `SL-LAW-53` | 법제처 국가법령정보센터 | 산업재해보상보험법 제53조(부분휴업급여) | 시행 2026. 7. 1. [법률 제21375호, 2026. 2. 19., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005300&lsNm=%EC%82%B0%EC%97%85%EC%9E%AC%ED%95%B4%EB%B3%B4%EC%83%81%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 5180 |
| `SL-DEC-26` | 법제처 국가법령정보센터 | 산업재해보상보험법 시행령 제26조(최고ㆍ최저 보상기준 금액의 산정방법) | 시행 2027. 1. 1. [대통령령 제37056호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002600&lsNm=%EC%82%B0%EC%97%85%EC%9E%AC%ED%95%B4%EB%B3%B4%EC%83%81%EB%B3%B4%ED%97%98%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5458 |
| `SL-MOEL-2026-113` | 고용노동부 (훈령·예규·고시) | 최고·최저 보상기준 금액 — 고용노동부고시 제2026-113호 | 등록 2026. 12. 31. / 시행 2027. 1. 1. / 유효기간 2027. 12. 31. | https://www.moel.go.kr/info/lawinfo/instruction/view.do?bbs_seq=20261201884 | 200 | 259977 |
| `SL-MOEL-2026-113-HWPX` | 고용노동부 (고시 원문 HWPX) | 최고·최저 보상기준 금액 고시 원문 (고용노동부고시 제2026-113호) | 시행 2027. 1. 1. / 유효기간 2027. 12. 31. | https://www.moel.go.kr/common/downloadFile.do?file_seq=20261203798&bbs_seq=20261201884&bbs_id=19&file_ext=hwpx | 200 | 28612 |
| `SL-MW-COMM` | 최저임금위원회 | 최저임금위원회 소식 — 2027년 적용 최저임금 고시 | 등록 2026. 8. 5. | https://www.minimumwage.go.kr/customer/news/view.do?bultnId=4774 | 200 | 38627 |
| `SL-MW-NOTICE` | 법제처 국가법령정보센터 (고용노동부 고시) | 2027년 적용 최저임금 고시 | 시행 2027. 1. 1. [고용노동부고시 제2026-60호, 2026. 8. 5., 제정] | https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000283564 | 200 | 85256 |
| `SL-LSA-2` | 법제처 국가법령정보센터 | 근로기준법 제2조(정의 — 평균임금) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000200&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 6431 |
| `SL-EASYLAW` | 법제처 찾기 쉬운 생활법령 | 산업재해보상보험Ⅱ(보험급여) — 휴업급여·저소득 근로자 휴업급여 해설 (PDF) | 2026. 12. 15. 기준 작성 | https://www.easylaw.go.kr/CSP/FileDownload.do?csmfldSeq=575&flType=pdf&onhunqnaYn=N | 200 | 1747829 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2028년 최고·최저 보상기준** — 고용노동부고시 제2026-113호는 2027. 12. 31.까지 유효 — 매년 1월 새 고시로 교체 (영향: F1, 후속: 2028년 고시 발령 시 상수 갱신)
- **저소득 특례 단서에 최저임금 보장 적용 여부** — §54②는 "제1항 본문"에 따라 산정한 90% 금액에만 적용 — 법제처 찾기쉬운 생활법령 예시(평균임금 80,000원 → 66,048원)를 따라 단서(80% 상한)에는 최저임금 보장을 적용하지 않음 (영향: F4, 후속: 근로복지공단 실무 예규 확인)
- **고령자 감액·재요양·부분휴업급여** — §55·§56·§53은 별도 산식 — 이 계산기는 미반영 (영향: assumptions, 후속: 차기 버전에서 연령 구간 입력 검토)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=70, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 해고예고수당 계산기 — 30일분 통상임금·209시간 환산·3개월 미만 제외 (`dismissal-notice-pay`)

- **라우트**: `/calc/dismissal-notice-pay` · 영문 `/en/calc/dismissal-notice-pay` · 해시 `#calc-dismissal-notice-pay`
- **seoTitle** (39자): 2027 해고예고수당 계산기 — 30일분 통상임금·209시간 | 디픽넷
- **seoDescription** (96자): 해고예고수당을 통상임금으로 계산합니다. 월급제 209시간 환산, 시급·일급·단시간 계산, 예고 부족일수별 30일분 통상임금, 3개월 미만·예외 사유, 2027 최저임금까지.
- **oneLiner**: 월 통상임금·시급·일급 중 하나와 예고일수, 계속 근로기간을 넣으면 209시간 기준 통상시급과 1일 통상임금, 부족 예고일수에 따른 해고예고수당(30일분 통상임금), 3개월 미만·예외 사유 해당 여부를 계산합니다.
- **본문 글자(공백 제외)**: 1592자 (with spaces 1906) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `wageType` | 임금 입력 방식 | segment | - | monthly | -~- | 월급제는 월 통상임금을 209시간(주 40시간+주휴 8시간)으로 나눠 통상시급을 구합니다. 시급제·일급제는 아래에서 시급 또는 일급과 1일 소정근로시간을 입력하세요. |
| `monthlyWage` | 월 통상임금 (월급제) | text | 원 | 3000000 | 0~1000000000 | 기본급 등 정기적·일률적으로 지급하기로 정한 월 임금 합계입니다. 2027년 최저임금 월 환산액은 2,236,300원(209시간)입니다. 월급제일 때만 사용합니다. |
| `hourlyWage` | 통상시급 (시급제) | text | 원 | 12000 | 0~1000000 | 시간급으로 정한 통상임금입니다. 2027년 최저시급은 10,700원입니다. 시급제일 때만 사용합니다. |
| `dailyHours` | 1일 소정근로시간 (시급제·일급제) | text | 시간 | 8 | 1~12 | 시급제라면 1일 소정근로시간을 넣으세요. 단시간 근로자는 4주 소정근로시간을 통상근로자의 4주 소정근로일수로 나눈 시간입니다. 일급제는 시급 환산 표시에만 사용합니다. |
| `dailyWage` | 1일 통상임금 (일급제) | text | 원 | 120000 | 0~100000000 | 일급으로 정한 통상임금입니다. 일급제일 때만 사용합니다. |
| `noticeDays` | 해고 예고일수 (0~30일) | text | 일 | 0 | 0~30 | 30일 전에 예고하지 못한 경우 실제로 예고한 날수를 넣습니다. 0이면 예고 없음(30일분), 10일이면 부족한 20일분을 계산합니다. |
| `employmentMonths` | 계속 근로기간 | text | 개월 | 12 | 0~600 | 3개월 미만이면 해고예고수당 지급 의무가 없습니다. |
| `exclusionReason` | 해고예고 제외 사유 | segment | - | none | -~- | 근로기준법 제26조 단서 제2호·제3호에 해당하면 해고예고수당을 지급하지 않습니다. |

- `wageType` 선택값: monthly=월급제 (209시간 환산) / hourly=시급제 / daily=일급제
- `exclusionReason` 선택값: none=해당 없음 / force-majeure=천재지변 등 사업 지속 불가 / serious-harm=고의로 막대한 지장·손해

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_hourly` | wageType=monthly: hourly = floor(monthlyWage ÷ 209); hourly: hourly = hourlyWage; daily: hourly = floor(dailyWage × 10 ÷ dailyHoursTenths) | 근로기준법 시행령 §6②4 — 월급 금액을 월 통상임금 산정 기준시간 수(209시간)로 나눈 몫. 일급제 시급은 표시용. |
| `F2_daily` | wageType=monthly: daily = hourly × 8; hourly: daily = floor(hourlyWage × dailyHoursTenths ÷ 10); daily: daily = dailyWage | 시행령 §6③ — 시간급 통상임금에 1일의 소정근로시간 수를 곱해 일급 통상임금 산정. |
| `F3_eligible` | eligible = (employmentMonths ≥ 3) and (exclusionReason = none) | 근로기준법 §26 단서 — 3개월 미만, 천재지변 등, 고의 손해 예외. |
| `F4_shortfall` | shortfallDays = 30 − noticeDays | 30일 예고 중 부족한 일수. |
| `F5_allowance` | allowance = eligible ? dailyOrdinaryWage × shortfallDays : 0 | 근로기준법 §26 — 30일분 이상의 통상임금. 예고 부족일수분으로 계산. |
| `F6_full30` | full30Amount = dailyOrdinaryWage × 30 | 예고 없이 해고했을 때의 30일분 통상임금(지급 대상 여부와 무관하게 표시). |
| `F7_minwage` | minimumWageCompliant = hourlyOrdinaryWage ≥ 10,700; minimumWageShortfallPerHour = max(0, 10,700 − hourlyOrdinaryWage) | 2027년 적용 최저임금 고시(시간급 10,700원)와 비교. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 월 3,000,000원·예고 없음·12개월 — 표준 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=True, allowance=3444960, full30Amount=3444960 | 시급 14,354, 일급 114,832, 부족 30일, 수당 3,444,960, 최저임금 충족 |
| 본 | TC2 | 월 2,666,666원 — 고용노동부 1350 예시 | hourlyOrdinaryWage=12759, dailyOrdinaryWage=102072, shortfallDays=30, eligible=True, allowance=3062160, full30Amount=3062160 | 시급 12,759, 일급 102,072, 수당 3,062,160 |
| 본 | TC3 | 월 2,236,300원 — 2027 최저임금 월 환산 | hourlyOrdinaryWage=10700, dailyOrdinaryWage=85600, shortfallDays=30, eligible=True, allowance=2568000, full30Amount=2568000 | 시급 10,700, 일급 85,600, 수당 2,568,000, 최저임금 충족 |
| 본 | TC4 | 월 2,236,299원 — 최저임금 1원 미달 | hourlyOrdinaryWage=10699, dailyOrdinaryWage=85592, shortfallDays=30, eligible=True, allowance=2567760, full30Amount=2567760 | 시급 10,699, minimumWageCompliant false, 부족 시급 1, 일급 85,592, 수당 2,567,760 |
| 본 | TC5 | 월 2,500,000원·예고 없음 | hourlyOrdinaryWage=11961, dailyOrdinaryWage=95688, shortfallDays=30, eligible=True, allowance=2870640, full30Amount=2870640 | 시급 11,961, 일급 95,688, 수당 2,870,640 |
| 본 | TC6 | 월 4,000,000원·예고 없음 | hourlyOrdinaryWage=19138, dailyOrdinaryWage=153104, shortfallDays=30, eligible=True, allowance=4593120, full30Amount=4593120 | 시급 19,138, 일급 153,104, 수당 4,593,120 |
| 본 | TC7 | 월 3,000,000원·10일 예고 — 부족 20일 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=20, eligible=True, allowance=2296640, full30Amount=3444960 | 부족 20일, 수당 2,296,640, 30일분 3,444,960 |
| 본 | TC8 | 월 3,000,000원·29일 예고 — 부족 1일 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=1, eligible=True, allowance=114832, full30Amount=3444960 | 부족 1일, 수당 114,832 |
| 본 | TC9 | 30일 예고 완료 — 대상이나 부족분 0 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=0, eligible=True, allowance=0, full30Amount=3444960 | eligible true, 부족 0, 수당 0, 30일분 3,444,960 유지 |
| 본 | TC10 | 예고 40일 → 30일 클램프 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=0, eligible=True, allowance=0, full30Amount=3444960 | noticeDays 30, 부족 0, 수당 0 |
| 본 | TC11 | 근로 3개월 — 지급 대상 경계 포함 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=True, allowance=3444960, full30Amount=3444960 | under3Months false, eligible true, 수당 3,444,960 |
| 본 | TC12 | 근로 2개월 — 3개월 미만 제외 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=False, allowance=0, full30Amount=3444960 | under3Months true, eligible false, 수당 0, 일급 114,832·30일분 3,444,960 유지 |
| 본 | TC13 | 근로 0개월 — 3개월 미만 제외 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=False, allowance=0, full30Amount=3444960 | eligible false, 수당 0 |
| 본 | TC14 | 천재지변 예외 사유 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=False, allowance=0, full30Amount=3444960 | exemptionApplied true, eligible false, 수당 0, 일급 114,832 유지 |
| 본 | TC15 | 고의 손해 예외 사유 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=False, allowance=0, full30Amount=3444960 | exemptionApplied true, eligible false, 수당 0 |
| 본 | TC16 | 시급 15,000원·1일 8시간·10일 예고 | hourlyOrdinaryWage=15000, dailyOrdinaryWage=120000, shortfallDays=20, eligible=True, allowance=2400000, full30Amount=3600000 | 일급 120,000, 부족 20일, 수당 2,400,000, 30일분 3,600,000 |
| 본 | TC17 | 시급 15,000원·1일 1.6시간 — 단시간 | hourlyOrdinaryWage=15000, dailyOrdinaryWage=24000, shortfallDays=30, eligible=True, allowance=720000, full30Amount=720000 | dailyHoursTenths 16, 일급 24,000, 수당 720,000 |
| 본 | TC18 | 시급 10,700원·1일 8시간 — 최저임금 경계 | hourlyOrdinaryWage=10700, dailyOrdinaryWage=85600, shortfallDays=30, eligible=True, allowance=2568000, full30Amount=2568000 | 시급 10,700, 일급 85,600, 수당 2,568,000, 최저임금 충족 |
| 본 | TC19 | 시급 10,699원 — 최저임금 1원 미달 | hourlyOrdinaryWage=10699, dailyOrdinaryWage=85592, shortfallDays=30, eligible=True, allowance=2567760, full30Amount=2567760 | minimumWageCompliant false, 부족 시급 1, 일급 85,592, 수당 2,567,760 |
| 본 | TC20 | 시급 12,000원·1일 7.5시간 | hourlyOrdinaryWage=12000, dailyOrdinaryWage=90000, shortfallDays=30, eligible=True, allowance=2700000, full30Amount=2700000 | tenths 75, 일급 90,000, 수당 2,700,000 |
| 본 | TC21 | 시급 12,000원·1일 0.5시간 → 1시간 클램프 | hourlyOrdinaryWage=12000, dailyOrdinaryWage=12000, shortfallDays=30, eligible=True, allowance=360000, full30Amount=360000 | tenths 10, 일급 12,000, 수당 360,000 |
| 본 | TC22 | 시급 12,000원·1일 13시간 → 12시간 클램프 | hourlyOrdinaryWage=12000, dailyOrdinaryWage=144000, shortfallDays=30, eligible=True, allowance=4320000, full30Amount=4320000 | tenths 120, 일급 144,000, 수당 4,320,000 |
| 본 | TC23 | 일급 120,000원·1일 8시간 — 일급제 | hourlyOrdinaryWage=15000, dailyOrdinaryWage=120000, shortfallDays=30, eligible=True, allowance=3600000, full30Amount=3600000 | 시급 15,000, 일급 120,000, 수당 3,600,000 |
| 본 | TC24 | 일급 120,000원·1일 7시간 — 시급 환산 절사 | hourlyOrdinaryWage=17142, dailyOrdinaryWage=120000, shortfallDays=25, eligible=True, allowance=3000000, full30Amount=3600000 | tenths 70, 시급 floor(1,200,000/70)=17,142, 일급 120,000, 부족 25일, 수당 3,000,000 |
| 본 | TC25 | 일급 0원 — 수당 0 | hourlyOrdinaryWage=0, dailyOrdinaryWage=0, shortfallDays=30, eligible=True, allowance=0, full30Amount=0 | 일급 0, 수당 0, minimumWageCompliant false |
| 본 | TC26 | 월 0원 — 수당 0, 최저임금 미준수 | hourlyOrdinaryWage=0, dailyOrdinaryWage=0, shortfallDays=30, eligible=True, allowance=0, full30Amount=0 | 시급 0, 일급 0, 수당 0, 부족 시급 10,700 |
| 본 | TC27 | 쉼표 문자열·잘못된 선택값 보정 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=True, allowance=3444960, full30Amount=3444960 | wageType monthly, 3,000,000, dailyHours 8, none → TC1과 동일 3,444,960 |
| 본 | TC28 | 음수 입력 보정 | hourlyOrdinaryWage=0, dailyOrdinaryWage=0, shortfallDays=30, eligible=False, allowance=0, full30Amount=0 | 월 0, notice 0, months 0 → eligible false, 수당 0 |
| 본 | TC29 | 월 1,000,000,000원 상한 클램프 | hourlyOrdinaryWage=4784688, dailyOrdinaryWage=38277504, shortfallDays=30, eligible=True, allowance=1148325120, full30Amount=1148325120 | 월 10억, 시급 4,784,688, 일급 38,277,504, 수당 1,148,325,120 |
| 본 | TC30 | 예고 1일·근로 3개월 — 부족 29일 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=29, eligible=True, allowance=3330128, full30Amount=3444960 | 부족 29일, 수당 3,330,128 (114,832×29) |
| 보충 | SC1 | 월 3,500,000원·15일 예고 | hourlyOrdinaryWage=16746, dailyOrdinaryWage=133968, shortfallDays=15, eligible=True, allowance=2009520, full30Amount=4019040 | 시급 16,746, 일급 133,968, 부족 15일, 수당 2,009,520 |
| 보충 | SC2 | 시급 20,000원·1일 6시간·예고 없음 | hourlyOrdinaryWage=20000, dailyOrdinaryWage=120000, shortfallDays=30, eligible=True, allowance=3600000, full30Amount=3600000 | 일급 120,000, 수당 3,600,000 |
| 보충 | SC3 | 일급 90,000원·예고 20일 | hourlyOrdinaryWage=11250, dailyOrdinaryWage=90000, shortfallDays=10, eligible=True, allowance=900000, full30Amount=2700000 | 시급 11,250, 일급 90,000, 부족 10일, 수당 900,000 |
| 보충 | SC4 | 월 3,000,000원·2개월·천재지변 — 복수 제외 사유 | hourlyOrdinaryWage=14354, dailyOrdinaryWage=114832, shortfallDays=30, eligible=False, allowance=0, full30Amount=3444960 | under3Months true, exemptionApplied true, eligible false, 수당 0 |
| 보충 | SC5 | 월 6,000,000원·예고 없음·10년 | hourlyOrdinaryWage=28708, dailyOrdinaryWage=229664, shortfallDays=30, eligible=True, allowance=6889920, full30Amount=6889920 | 시급 28,708, 일급 229,664, 수당 6,889,920 |
| 보충 | SC6 | 시급 12,000원·1일 1.65시간 — 0.1시간 half-up | hourlyOrdinaryWage=12000, dailyOrdinaryWage=20400, shortfallDays=30, eligible=True, allowance=612000, full30Amount=612000 | tenths 17(1.7시간), 일급 floor(12000×17/10)=20,400, 수당 612,000 |

### 핵심 요약 비교표

**월 통상임금별 2027 해고예고수당 (예고 없음·3개월 이상, 주 40시간 기준)**

| 월 통상임금 | 통상시급(÷209) | 1일 통상임금 | 해고예고수당(30일분) |
|---|---|---|---|
| 2,236,300원 (2027 최저임금) | 10,700원 | 85,600원 | 2,568,000원 |
| 2,500,000원 | 11,961원 | 95,688원 | 2,870,640원 |
| 2,666,666원 | 12,759원 | 102,072원 | 3,062,160원 |
| 3,000,000원 | 14,354원 | 114,832원 | 3,444,960원 |
| 4,000,000원 | 19,138원 | 153,104원 | 4,593,120원 |

### 체크리스트

1. 해고 통보일이 아니라 실제 해고일을 기준으로 30일 전에 예고했는지 확인하세요.
2. 월급제는 209시간(주 40시간+주휴 8시간)으로 환산하고, 단시간 근로자는 시급제에서 1일 소정근로시간을 입력하세요.
3. 3개월 미만·천재지변·고의 손해 등 제외 사유에 해당하지 않으면, 미지급 시 관할 지방고용노동관서에 진정할 수 있습니다.

### FAQ

- **Q. 해고예고수당은 얼마인가요?**
  A. 예고 없이 해고하면 30일분 이상의 통상임금입니다. 월급제 주 40시간 기준 월 300만 원이면 통상시급 14,354원, 1일 통상임금 114,832원, 해고예고수당 3,444,960원입니다.
- **Q. 월급제인데 왜 한 달 월급보다 해고예고수당이 큰가요?**
  A. 월 통상임금을 209시간으로 나눈 통상시급에 8시간을 곱해 1일 통상임금을 구하고 30일분을 계산하기 때문입니다. 월 300만 원은 3,444,960원으로 월급보다 많습니다.
- **Q. 10일 전에 예고하면 얼마를 받나요?**
  A. 부족한 20일분 통상임금을 받습니다. 월 300만 원이면 1일 통상임금 114,832원 × 20일 = 2,296,640원입니다.
- **Q. 3개월 미만이면 해고예고수당을 못 받나요?**
  A. 근로기준법 제26조 제1호에 따라 계속 근로한 기간이 3개월 미만이면 해고예고 규정이 적용되지 않아 해고예고수당을 받기 어렵습니다.
- **Q. 시급제 단시간 근로자는 어떻게 계산하나요?**
  A. 통상시급 × 1일 소정근로시간 × 30일입니다. 시급 15,000원이면 1일 8시간 기준 1일 120,000원, 해고예고수당 3,600,000원이고, 1일 소정근로시간이 1.6시간이면 720,000원입니다.

### 주의 문구

- 이 계산기는 근로기준법 제26조의 해고예고수당만 계산하며, 부당해고 구제신청·실업급여·퇴직금은 별도입니다.
- 통상임금에 상여금·식대·차량유지비 등을 포함할지는 취업규칙과 판례에 따라 달라질 수 있습니다.
- 해고예고 제외 사유(천재지변·고의 손해) 해당 여부는 관할 노동관서 또는 법원의 판단이 필요할 수 있습니다.
- 실제 통상임금과 체불 해결은 관할 지방고용노동관서와 고용노동부 상담(1350)으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `allowance` — 해고예고수당
- 표시 항목: 해고예고수당(allowance), 1일 통상임금(dailyOrdinaryWage), 부족 예고일수(shortfallDays), 30일분 통상임금(full30Amount)
- 하단 각주: 비공식 참고용 추정치 · 근로기준법 §26, 같은 법 시행령 §6 기준 (기준일 2027-01-03) / dpick.net/calc/dismissal-notice-pay · 디픽넷
- 파일명 패턴: `dpick-dismissal-notice-pay-{shortfallDays}.png`
- 공유 문구: 예고 {noticeDays}일 → 2027 해고예고수당 {allowance}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/annual-leave` 연차수당 계산기 — 해고 시 미사용 연차수당 함께 확인
- `/calc/severance` 퇴직금 계산기 — 해고 후 퇴직금과 퇴직소득세 확인
- `/calc/unemployment` 2027 실업급여 모의계산기 — 해고 후 실업급여 수급 요건 확인
- `/calc/salary` 연봉 실수령액 계산기 — 퇴직 전 월급과 실수령액 비교
- `/calc/minwage` 최저시급·주휴수당 계산기 — 2027 최저임금 10,700원과 주휴수당 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `DN-LAW-26` | 법제처 국가법령정보센터 | 근로기준법 제26조(해고의 예고) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002600&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 5162 |
| `DN-LAW-2` | 법제처 국가법령정보센터 | 근로기준법 제2조(정의) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000200&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 6431 |
| `DN-DEC-6` | 법제처 국가법령정보센터 | 근로기준법 시행령 제6조(통상임금) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000600&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 6546 |
| `DN-DEC-9` | 법제처 국가법령정보센터 | 근로기준법 시행령 제9조(단시간근로자의 근로조건 기준 등) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000900&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 4700 |
| `DN-MW-COMM` | 최저임금위원회 | 최저임금위원회 소식 — 2027년 적용 최저임금 고시 | 등록 2026. 8. 5. | https://www.minimumwage.go.kr/customer/news/view.do?bultnId=4774 | 200 | 38627 |
| `DN-MW-NOTICE` | 법제처 국가법령정보센터 (고용노동부 고시) | 2027년 적용 최저임금 고시 | 시행 2027. 1. 1. [고용노동부고시 제2026-60호, 2026. 8. 5., 제정] | https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000283564 | 200 | 85256 |
| `DN-MOEL-FAQ` | 고용노동부 | 자주 하는 질문 — 해고예고수당 적용 여부 | 확인 2027-01-03 | https://www.moel.go.kr/faq/faqView.do?seqRepeat=58 | 200 | 248767 |
| `DN-MOEL-1350-A` | 고용노동부 1350 모바일 상담 | 1350 상담 — 해고예고수당은 1일 소정근로시간×통상시급×30일 | 답변 2026. 4. 29. | https://1350.moel.go.kr/rtmview.do?id=1000322426 | 200 | 15734 |
| `DN-MOEL-1350-B` | 고용노동부 1350 모바일 상담 | 1350 상담 — 월급제 통상시급 = 월 통상임금 ÷ 209시간 | 답변 2025. 12. 2. | https://1350.moel.go.kr/rtmview.do?id=1000265016 | 200 | 15249 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 최저임금** — 고용노동부고시 제2026-60호 — 2027. 1. 1.~12. 31. 시간급 10,700원(월 환산 2,236,300원) 확인 (영향: F7, 후속: 2028년 고시 발령 시 갱신)
- **월급제 단시간 근로자 환산** — 계산기는 월급제를 주 40시간·1일 8시간(209시간)만 지원하고 단시간은 시급제 입력으로 분리 — 단시간 월급제의 4주 기준 월 소정근로시간 산정은 미지원 (영향: F1, 후속: 차기 버전에서 주 소정근로시간 입력 검토)
- **예고 부족일수 지급 방식** — 30일 미만 예고 시 부족 일수분 통상임금 지급은 고용노동부 행정해석·실무 기준 — 다툼이 있으면 30일분 전액을 요구할 수 있어 주의 문구 유지 (영향: F5, 후속: 판례·행정해석 변경 시 갱신)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=85, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 29종 + 스테이징 신규 19종 + 8차 3종 → 전체 반영 시 51종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. property-tax는 매년 지방세법 시행령 공정시장가액비율 개정(2027년 상반기 1주택 특례 재연장 여부) 확인, sick-leave-benefit은 매년 1월 최고·최저 보상기준 고시 교체, dismissal-notice-pay는 매년 최저임금 고시 교체 필요
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 전화번호 0 · 주민번호 0
- 최종 검사 시각: 2027-01-03 05:56 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack8-20270103.json`
- `data/dpick-calc-omni-pack8-20270103.md`
