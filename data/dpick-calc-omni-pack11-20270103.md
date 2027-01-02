# 🧮 Omni형 신규 고의도 계산기 11차 팩(3종) — 2027 최신 법령·요율 실측 (v11.1) 스테이징

- **packId**: `dpick-calc-omni-pack11-20270103` · **version**: `2027-01-03.11.1`
- **generatedAtKst**: 2027-01-03 06:36 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·세무·연말정산 계산기 확장) — 1~9차 팩에 이은 11차(10차 병렬)
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 0. 변경 이력 — 2027-01-03.11.1 (이전 2027-01-03.9.1, `cd95ebf8d639`)

### 2027-01-03.11.1 · Omni 고의도 계산기 11차 3종 신규 스테이징 (2027 최신 법령·요율 실측)

| 계산기 | 요약 |
|---|---|
| `pension-income-tax` — 2027 사적연금 연금소득세 계산기 | 소득세법 §14③9·§47조의2·§64조의4·§129①5의2·§143조의2②·§55①(2027 세율표) 기준으로 1,500만 원 이하 나이별 원천징수(5·4·3%), 1,500만 원 초과 15% 분리과세와 종합과세 비교, 연금소득공제·세후 수령액을 계산. |
| `hometown-donation-credit` — 2027 고향사랑기부금 세액공제 계산기 | 조세특례제한법 §58①(2027.1.1. 시행)·시행령 §53조의2·지방세특례제한법 §167조의2①·고향사랑 기부금법 §8③ 기준으로 1~4권역별 국세 공제율(40·50%, 15·25%·특별재난 30%)과 지방소득세 10%, 실부담액을 계산. |
| `education-tax-credit` — 2027 교육비 세액공제 계산기 | 소득세법 §59조의4③(2027.1.1. 시행 법률 제22151호 — 취학 전 학원비 예능 한정)·시행령 §118조의6·부칙 제22조 기준으로 1명당 한도(300만·900만 원), 2027·2026 지급분 구분, 15% 세액공제와 지방세 절세액을 계산. |

- 품질 가드: 0원·전액공제·연금소득공제로 소득금액 0·1,500만 원 경계·2,000만 원 한도·2027년 일반 학원비 제외 분기에서 net/실수령/최종금액·세율·공제율 필드가 0으로 덮이지 않는지 검증 — 연금 0원에도 세율 유지·350만 원 이하 소득금액 0에도 원천징수·세후 수령액 유지·1,500만 초과 시 15% 필드 유지·고향사랑 1원 기부에도 실부담·공제율 유지·한도 초과 시 공제액 유지·교육비 전액 제외에도 지급 총액·제외액·공제율 유지 테스트 포함.
- 검증 요약: 테스트 108/108 통과(오차 0원), JS↔Python 교차검증 2916필드 불일치 0, fuzz 1800입력 48600필드 불일치 0, 공식 출처 22/22 HTTP 200, 앵커 39/39 일치

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-03 06:36 KST
- 한국어 계산기 **29종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, rental-income-tax, retirement-income-tax, salary, severance, transfer-tax, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/calc?lang=en HTML에서 확인)
- 기존 신규 계산기 스펙 34종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified, transfer-tax, retirement-income-tax, rental-income-tax, lotto-tax, overtime-pay, court-cost, maternity-pay, basic-livelihood, nps-timing, dismissal-notice-pay, sick-leave-benefit, property-tax, securities-transaction-tax, forced-heirship, sme-hire-tax-credit, child-support, financial-income-tax, wage-delay-interest

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `pension-income-tax` | 2027 사적연금 연금소득세 계산기 | `/calc/pension-income-tax` | 라이브·기존 스펙 중복 0 · 소득세법 §14③9·§47조의2·§64조의4·§129①5의2(2027.1.1. 시행)로 1,500만 원 기준·나이별 5·4·3%·15% 선택 고정 · Suggest "연금소득세 계산기" |
| 2 | `hometown-donation-credit` | 2027 고향사랑기부금 세액공제 계산기 | `/calc/hometown-donation-credit` | 라이브·기존 스펙 중복 0 · 조세특례제한법 §58①(2027.1.1. 시행, 법률 제22152호)·지방세특례제한법 §167조의2①로 권역별 40·50·15·25%·지방세 10% 고정 · Suggest "고향사랑기부금 세액공제" |
| 3 | `education-tax-credit` | 2027 교육비 세액공제 계산기 | `/calc/education-tax-credit` | 라이브·기존 스펙 중복 0 · 소득세법 §59조의4③(2027.1.1. 시행, 법률 제22151호)·시행령 §118조의6·부칙 제22조로 한도·취학 전 학원비 예능 한정 고정 · Suggest "교육비 세액공제" |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 사적연금 연금소득세 계산기 (pension-income-tax) | 선정 (1순위) | 라이브·기존 스펙 0건(라이브 retirement-income-tax는 퇴직소득세, pension-credit은 납입 세액공제로 의도가 다름). 소득세법 §14③9(1,500만 원 이하 분리과세)·§47조의2(공제표)·§64조의4(15% 선택)·§129①5의2(나이별 5·4·3%·종신 3%)·§143조의2②·§55①(2027 세율표) 모두 [시행 2027.1.1.] 현행. Suggest "연금소득세 계산기·연금소득세 1500만원·연금소득세 분리과세". |
| 고향사랑기부금 세액공제 계산기 (hometown-donation-credit) | 선정 (2순위) | 라이브·기존 스펙 0건. 조세특례제한법 §58①이 2027.1.1. 시행 개정(법률 제22152호)으로 권역별 공제율(1·2권역 40/15%, 3권역 50/15%, 4권역 50/25%, 특별재난 30%)을 확정했고, 지방세특례제한법 §167조의2① 10% 공제도 법률 제22178호로 2029.12.31.까지 연장 확인. Suggest "고향사랑기부금 세액공제·한도·공제율·공제액". |
| 교육비 세액공제 계산기 (education-tax-credit) | 선정 (3순위) | 라이브·기존 스펙 0건(라이브 year-end-refund는 2026년 귀속 전체 환급액, card는 카드 소득공제로 의도가 다름). 소득세법 §59조의4③(2027.1.1. 시행 법률 제22151호 — 취학 전 학원비 예능 한정)·시행령 §118조의6·부칙 제22조(시행 전 지급분 종전 규정)로 2027·2026 지급분을 고정. Suggest "교육비 세액공제·한도·학원비·개정". |
| 종합부동산세 계산기 | 제외 — 시행령 미확정·차기 후보 | 종합부동산세법 2027.1.1. 시행 개정(법률 제22153호)으로 1세대 1주택 거주 14억·단일세율 개편은 확인되나, 공정시장가액비율 시행령(§2조의4)이 2026.12.3. 현행 60% 그대로여서 2027년 비율·거주·공제 세부 기준이 2027-01-03 현재 미확정 — 9차 팩과 같은 사유로 차기 후보 보류. |
| 전세대출 소득공제 계산기 | 제외 — 시행령 미확정·차기 후보 | 소득세법 §52④⑦(2027.1.1. 시행, 법률 제22151호)로 주말부부 각자 공제는 확인되나, 배우자 추가 공제 요건을 정하는 시행령 제112조 개정이 2027-01-03 현재 미확인 — 차기 후보로 보류. |
| 기초연금 계산기 | 제외 — 2027 수치 미확정 | 2027년 기준연금액·선정기준액 보건복지부 고시와 기초연금법 개정안이 2027-01-03 현재 미확정. |
| 산재 장해급여 계산기 | 제외 — 수식 복잡·차기 후보 | 2027 최고·최저 보상기준은 확인되나 장해등급별 연금·일시금·중증 첨가·간병급여 계산이 복잡해 이번 팩 3종에서 제외. |
| 4대보험료·건강보험료 계산기 | 제외 — 라이브 중복 | 라이브 /calc/salary가 2027년 4대보험 요율을 이미 계산. |
| 프리랜서 2.2% 원천징수 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 freelance-tax와 겹침. |
| 재산세·산재 휴업급여·해고예고수당 계산기 | 제외 — pack8 중복 | pack8(property-tax·sick-leave-benefit·dismissal-notice-pay)으로 이미 스테이징. |
| 증권거래세·유류분·중소기업 취업자 감면 계산기 | 제외 — pack9 중복 | pack9(securities-transaction-tax·forced-heirship·sme-hire-tax-credit)로 이미 스테이징. |
| 양육비·금융소득종합과세·임금 지연이자 계산기 | 제외 — pack10 병렬 제작 중복 | 병렬 제작 중인 pack10의 child-support·financial-income-tax·wage-delay-interest 3종과 겹침. |
| 실업급여·퇴직금·연봉 실수령액·양도소득세·증여세 계산기 | 제외 — 라이브 중복 | 라이브 /calc/unemployment·severance·salary·transfer-tax·gift-tax가 이미 제공. |

중복 0건 근거: 선정 3종의 id(pension-income-tax·hometown-donation-credit·education-tax-credit)와 slug(/calc/pension-income-tax·/calc/hometown-donation-credit·/calc/education-tax-credit)가 라이브 한국어 계산기 29종·영문 계산기 40개·기존 신규 스펙 34종(pack1~10 포함)·2026-12-23 로컬 스펙 배치 어디에도 없음(대소문자 무시 완전 일치 0건).

### Google Suggest 검색 수요 근거

- `연금소득세 계산기` → "연금소득세 계산기"
- `연금소득세` → "연금소득세", "연금소득세율", "연금소득세 세율", "연금소득세 계산기", "연금소득세 계산", "연금소득세 1500만원", "연금소득세 기준", "연금소득세액공제확인서"
- `연금소득세율` → "연금소득세율", "연령별 연금소득세율"
- `연금소득세 1500만원` → "연금소득세 1500만원"
- `연금소득세 분리과세` → "연금소득세 분리과세"
- `연금저축 세금` → "연금저축 세금", "연금저축 세금공제", "연금저축 세금 혜택", "연금저축 세금우대한도 초과", "연금저축 세금공제 한도", "연금저축 세금 환급", "연금저축 세금우대한도", "연금저축 세금이연"
- `고향사랑기부금 세액공제` → "고향사랑기부금 세액공제", "고향사랑기부금 세액공제 한도", "고향사랑기부금 세액공제 90 909", "고향사랑기부금 세액공제 방법", "고향사랑기부금 세액공제 100 110", "고향사랑기부금 세액공제 이월", "고향사랑기부금 세액공제액 90909", "고향사랑기부금 세액공제 9만원"
- `고향사랑기부금 세액공제 한도` → "고향사랑기부금 세액공제 한도"
- `고향사랑기부금 세액공제율` → "고향사랑기부금 세액공제율"
- `고향사랑기부금 세액공제액` → "고향사랑기부금 세액공제액 90909", "고향사랑기부금 세액공제액"
- `고향사랑기부금 계산기` → (자동완성 없음)
- `고향사랑기부제 2027` → (자동완성 없음)
- `교육비 세액공제` → "교육비 세액공제", "교육비 세액공제 소득요건 폐지", "교육비 세액공제 대상", "교육비 세액공제 소득요건", "교육비 세액공제 한도", "교육비 세액공제 방법", "교육비 세액공제 학원비", "교육비 세액공제 개정"
- `교육비 세액공제 한도` → "교육비 세액공제 한도", "자녀 교육비 세액공제 한도", "연말정산 교육비 세액공제 한도", "성실사업자 교육비 세액공제 한도", "본인 교육비 세액공제 한도"
- `교육비 세액공제 계산` → "교육비 세액공제 계산"
- `교육비 세액공제 학원비` → "교육비 세액공제 학원비"
- `교육비 세액공제 소득요건 폐지` → "교육비 세액공제 소득요건 폐지"
- `교육비 세액공제 개정` → "교육비 세액공제 개정"

## 2. 검산·출처 요약

- **테스트**: 108개(본 90 + 보충 18) · 통과 **108/108** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 2916개)
- **무작위·경계 fuzz 교차검증**: 1800입력 · 48600필드 · 불일치 **0** (seed 20270103)
- **출처**: 22개 전량 HTTP 200 (2027-01-03 06:36 KST)
- **앵커 검증**: 39/39 일치 (표 이미지 판독 2건 별도)
- **관련 계산기 링크**: 9/9 HTTP 200
- **품질 가드(0원·면제·한도 분기 net 보존)**: pensionZeroGrossPreservesRate True · pensionDeductionEqualsGrossPreservesWithholdingNet True · pensionOverThresholdPreserves15Pct True · pensionSmallAmountPreservesNet True · donationZeroPreservesRates True · donationTinyPreservesNetCost True · donationCapPreservesCredit True · donationSpecialDisasterRatePreserved True · educationZeroPreservesRate True · educationAllExcludedPreservesPaid True · education2027GeneralAcademyExcluded True · education2026GeneralAcademyIncluded True · educationOverLimitPreservesPaidAndCredit True
- 품질 가드 취지: 2027-01-03 검수 지적 P1(비과세·면제·0원 경계에서 net/실수령/최종금액이 0으로 덮이는 버그) 예방 — 0원·연금소득공제 전액·1,500만 경계·한도·제외 분기에서 금액·세율 필드 보존을 테스트·교차검증으로 확인
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `pension-income-tax` | 1771 | 16 | 5 | 4 | 1 | 36/36 | 11/11 |
| `hometown-donation-credit` | 1600 | 15 | 5 | 4 | 1 | 36/36 | 7/7 |
| `education-tax-credit` | 1595 | 14 | 5 | 4 | 1 | 36/36 | 4/4 |

---

## 1) 2027 연금소득세 계산기 — 사적연금 1,500만 원 분리과세·5%/4%/3% 원천징수·15% 선택 (`pension-income-tax`)

- **라우트**: `/calc/pension-income-tax` · 영문 `/en/calc/pension-income-tax` · 해시 `#calc-pension-income-tax`
- **seoTitle** (57자): 2027 연금소득세 계산기 — 사적연금 1,500만 원·5%/4%/3%·15% 분리과세 비교 | 디픽넷
- **seoDescription** (113자): 2027년 사적연금 연금소득세를 계산합니다. 1,500만 원 이하 나이별 원천징수(5·4·3%), 1,500만 원 초과 15% 분리과세와 종합과세 비교, 연금소득공제 최대 900만 원, 세후 수령액까지.
- **oneLiner**: 연간 사적연금 수령액과 나이, 연금 외 종합소득을 넣으면 연금소득공제, 1,500만 원 분리과세 여부, 나이별 원천징수세(5·4·3%), 15% 분리과세와 종합과세 중 유리한 세액, 세후 수령액을 계산합니다.
- **본문 글자(공백 제외)**: 1771자 (with spaces 2199) · 문단 16 · FAQ 5 · 체크리스트 4 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `annualPension` | 연간 사적연금 수령액 (총연금액) | text | 원 | 12000000 | 0~1000000000 | 연금저축·IRP·DC에서 한 해 동안 연금으로 받는 과세대상 금액을 모두 합해 넣으세요. 세액공제 받지 않은 납입 원금, 공적연금(국민연금 등), 이연퇴직소득 연금수령은 제외합니다. |
| `ageBand` | 연금수령일 현재 나이·계약 유형 | segment | - | under70 | -~- | 연금을 받는 날 현재 나이로 원천징수세율을 고릅니다. 사망할 때까지 해지 없이 받는 종신계약은 나이와 관계없이 3%로 더 낮은 세율을 적용합니다. |
| `otherIncome` | 연금 외 종합소득금액 (선택) | text | 원 | 0 | 0~1000000000 | 근로·사업·이자·배당 등 연금 외 종합소득금액의 합계입니다. 종합과세를 선택할 때 합산해 비교합니다. 없으면 0으로 두세요. |
| `otherDeductions` | 종합소득공제 합계 (종합과세 비교용) | text | 원 | 1500000 | 0~100000000 | 종합과세 시 적용할 본인 기본공제·부양가족 공제 등 종합소득공제 합계입니다. 다른 소득·부양가족이 없으면 본인 기본공제 150만 원을 그대로 두세요. |

- `ageBand` 선택값: under70=70세 미만 · 5% / age70to79=70세 이상 80세 미만 · 4% / age80plus=80세 이상 · 3% / lifetime=종신계약(사망까지 수령) · 3%

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_deduction` | pensionDeduction = min(9,000,000, gross≤350만 ? gross : gross≤700만 ? 350만 + (gross−350만)×40% : gross≤1,400만 ? 490만 + (gross−700만)×20% : 630만 + (gross−1,400만)×10%) | 소득세법 §47조의2 연금소득공제표(국세청 안내). 구간별 원 미만 절사, 한도 900만 원. |
| `F2_income` | pensionIncome = max(0, annualPension − pensionDeduction) | 종합과세를 선택할 때 합산되는 연금소득금액. 연금소득공제 대상은 분리과세연금소득을 제외한 총연금액. |
| `F3_withholding` | withholdingTax = floor(annualPension × ageRate ÷ 100); withholdingLocal = floor(withholdingTax × 10 ÷ 100); withholdingTotal = 합 | 소득세법 §129①5의2·§143조의2②. 지급금액에 나이별(또는 종신 3%) 세율을 적용. 70세 미만 5%, 70~80세 4%, 80세 이상 3%. |
| `F4_threshold` | isWithinThreshold = annualPension ≤ 15,000,000; exceedsThreshold = annualPension > 15,000,000 | 소득세법 §14③9다목. 1원이라도 넘으면 전액이 분리과세에서 제외. |
| `F5_fifteen` | fifteenPctTax = floor(annualPension × 15 ÷ 100); fifteenPctLocal = floor(fifteenPctTax × 10 ÷ 100); fifteenPctTotal = 합 | 소득세법 §64조의4 제2호. 1,500만 원 초과 시 선택 가능한 15% 분리과세(지방세 포함 16.5%). 연금소득공제는 적용하지 않음. |
| `F6_comp_taxable` | taxableWith = max(0, otherIncome + pensionIncome − otherDeductions); taxableWithout = max(0, otherIncome − otherDeductions) | 종합과세 시 과세표준. 연금소득금액을 합산한 경우와 연금 없이 계산한 경우를 비교. |
| `F7_comp_tax` | comprehensivePensionTax = bracket2027(taxableWith) − bracket2027(taxableWithout); comprehensivePensionTotal = (세액+지방세 차이) | 소득세법 §55① 2027년 종합소득세율표(6~45%)와 지방소득세 10%로 연금 때문에 늘어나는 세액을 계산. |
| `F8_optimal` | within ? min(withholdingTotal, comprehensivePensionTotal) : min(comprehensivePensionTotal, fifteenPctTotal) | 1,500만 원 이하는 원천징수 종결 또는 종합과세 선택, 초과 시 종합과세 또는 15% 분리과세 중 유리한 방법. |
| `F9_settlement` | settlementAmount = optimalTaxTotal − withholdingTotal (음수면 환급, 양수면 추가 납부) | 원천징수는 5월 종합소득세 신고 때 기납부세액으로 정산. |
| `F10_effective` | effectiveRatePct = round2(optimalTaxTotal ÷ annualPension × 100) | 연간 사적연금 수령액 대비 최종 세부담률(소수 둘째 자리 사사오입). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 70세 미만·연 1,200만 원·다른 소득 없음 — 종합과세 303,600원 | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=660000, fifteenPctTotal=1980000, comprehensivePensionTotal=303600, recommendedMethod=comprehensive | 공제 5,900,000, 연금소득금액 6,100,000, 원천징수 660,000, 종합과세 303,600 유리, 세후 11,696,400 |
| 본 | TC2 | 72세·연 600만 원 — 원천징수 264,000원, 종합과세 0원 | pensionDeduction=4500000, pensionIncome=1500000, withholdingTotal=264000, fifteenPctTotal=990000, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 공제 4,500,000, 연금소득금액 1,500,000, 원천징수 264,000, 종합과세 0, 세후 6,000,000 |
| 본 | TC3 | 80세 이상·연 1,200만 원 — 3% 원천징수 396,000원 | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=396000, fifteenPctTotal=1980000, comprehensivePensionTotal=303600, recommendedMethod=comprehensive | 원천징수율 3%, 원천징수 396,000, 종합과세 303,600 유리 |
| 본 | TC4 | 종신계약·연 1,200만 원 — 나이 무관 3% | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=396000, fifteenPctTotal=1980000, comprehensivePensionTotal=303600, recommendedMethod=comprehensive | 원천징수율 3%, 원천징수 396,000, 종합과세 303,600 유리 |
| 본 | TC5 | 1,500만 원 경계(이하)·70세 미만 | pensionDeduction=6400000, pensionIncome=8600000, withholdingTotal=825000, fifteenPctTotal=2475000, comprehensivePensionTotal=468600, recommendedMethod=comprehensive | 분리과세 true, 공제 6,400,000, 원천징수 825,000, 종합과세 468,600 유리 |
| 본 | TC6 | 1,500만 원 경계(1원 초과)·70세 미만 | pensionDeduction=6400000, pensionIncome=8600001, withholdingTotal=825000, fifteenPctTotal=2475000, comprehensivePensionTotal=468600, recommendedMethod=comprehensive | 분리과세 false, 15% 적용 가능, 종합과세 468,600 유리 |
| 본 | TC7 | 연 2,000만·연금 외 3,000만 원 — 종합과세 2,161,500원 | pensionDeduction=6900000, pensionIncome=13100000, withholdingTotal=1100000, fifteenPctTotal=3300000, comprehensivePensionTotal=2161500, recommendedMethod=comprehensive | 공제 6,900,000, 원천징수 1,100,000, 종합과세 2,161,500, 15% 3,300,000, 종합과세 유리 |
| 본 | TC8 | 연 2,000만·연금 외 7,000만 원 — 15% 분리과세 3,300,000원 | pensionDeduction=6900000, pensionIncome=13100000, withholdingTotal=1100000, fifteenPctTotal=3300000, comprehensivePensionTotal=3458400, recommendedMethod=separate15 | 종합과세 3,458,400 vs 15% 3,300,000, 15% 분리과세 유리 |
| 본 | TC9 | 연 1억 원·다른 소득 없음 — 15% 분리과세 16,500,000원 | pensionDeduction=9000000, pensionIncome=91000000, withholdingTotal=5500000, fifteenPctTotal=16500000, comprehensivePensionTotal=17473500, recommendedMethod=separate15 | 공제 9,000,000, 종합과세 17,473,500 vs 15% 16,500,000, 15% 유리 |
| 본 | TC10 | 연 350만 원 경계 — 공제로 소득금액 0, 원천징수 192,500원 유지 | pensionDeduction=3500000, pensionIncome=0, withholdingTotal=192500, fifteenPctTotal=577500, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 공제 3,500,000, 연금소득금액 0, 원천징수 192,500, 종합과세 0, 세후 3,500,000 |
| 본 | TC11 | 연 3,500,001원 경계 — 공제 3,500,000·소득금액 1원 | pensionDeduction=3500000, pensionIncome=1, withholdingTotal=192500, fifteenPctTotal=577500, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 공제 3,500,000, 연금소득금액 1, 원천징수 192,500, 종합과세 0 |
| 본 | TC12 | 연 700만 원 경계·72세 — 공제 4,900,000 | pensionDeduction=4900000, pensionIncome=2100000, withholdingTotal=308000, fifteenPctTotal=1155000, comprehensivePensionTotal=39600, recommendedMethod=comprehensive | 공제 4,900,000, 원천징수 308,000, 종합과세 39,600 유리 |
| 본 | TC13 | 연 7,000,001원 경계 — 공제 4,900,000 유지 | pensionDeduction=4900000, pensionIncome=2100001, withholdingTotal=308000, fifteenPctTotal=1155000, comprehensivePensionTotal=39600, recommendedMethod=comprehensive | 공제 4,900,000, 연금소득금액 2,100,001, 종합과세 39,600 유리 |
| 본 | TC14 | 연 1,400만 원 경계·72세 — 공제 6,300,000 | pensionDeduction=6300000, pensionIncome=7700000, withholdingTotal=616000, fifteenPctTotal=2310000, comprehensivePensionTotal=409200, recommendedMethod=comprehensive | 공제 6,300,000, 원천징수 616,000, 종합과세 409,200 유리 |
| 본 | TC15 | 연 14,000,001원 경계·80세 이상 | pensionDeduction=6300000, pensionIncome=7700001, withholdingTotal=462000, fifteenPctTotal=2310000, comprehensivePensionTotal=409200, recommendedMethod=comprehensive | 공제 6,300,000, 원천징수 462,000, 종합과세 409,200 유리 |
| 본 | TC16 | 종신·연 4,000만 원 — 공제 8,900,000 | pensionDeduction=8900000, pensionIncome=31100000, withholdingTotal=1320000, fifteenPctTotal=6600000, comprehensivePensionTotal=3498000, recommendedMethod=comprehensive | 공제 8,900,000, 연금소득금액 31,100,000, 종합과세 3,498,000 유리 |
| 본 | TC17 | 연 5,000만 원 — 공제 한도 9,000,000 | pensionDeduction=9000000, pensionIncome=41000000, withholdingTotal=2750000, fifteenPctTotal=8250000, comprehensivePensionTotal=5131500, recommendedMethod=comprehensive | 공제 9,000,000, 원천징수 2,750,000, 종합과세 5,131,500 유리 |
| 본 | TC18 | 연 5,000만·연금 외 1억 원 — 15% 8,250,000원 유리 | pensionDeduction=9000000, pensionIncome=41000000, withholdingTotal=2750000, fifteenPctTotal=8250000, comprehensivePensionTotal=15785000, recommendedMethod=separate15 | 종합과세 15,785,000 vs 15% 8,250,000, 15% 유리 |
| 본 | TC19 | 연금 0원 — 세액 0, 세율 5% 유지 | pensionDeduction=0, pensionIncome=0, withholdingTotal=0, fifteenPctTotal=0, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 공제 0, 원천징수 0, 최종 0, 세율 5% 유지 |
| 본 | TC20 | 연금 1원 — 원천징수 0이어도 세후 1원 유지 | pensionDeduction=1, pensionIncome=0, withholdingTotal=0, fifteenPctTotal=0, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 공제 1, 소득금액 0, 세액 0, 세후 1 |
| 본 | TC21 | 연 410만 원 — 공제 3,740,000, 원천징수 225,500 | pensionDeduction=3740000, pensionIncome=360000, withholdingTotal=225500, fifteenPctTotal=676500, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 공제 3,740,000, 종합과세 0, 세후 4,100,000 |
| 본 | TC22 | 72세·연 4,100만 원 — 공제 한도 9,000,000 | pensionDeduction=9000000, pensionIncome=32000000, withholdingTotal=1804000, fifteenPctTotal=6765000, comprehensivePensionTotal=3646500, recommendedMethod=comprehensive | 공제 9,000,000, 원천징수 1,804,000, 종합과세 3,646,500 유리 |
| 본 | TC23 | 잘못된 나이 값 — 70세 미만 5%로 보정 | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=660000, fifteenPctTotal=1980000, comprehensivePensionTotal=303600, recommendedMethod=comprehensive | 나이 보정 under70, 원천징수 660,000 |
| 본 | TC24 | 쉼표 문자열 금액 — 12,000,000 파싱 | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=660000, fifteenPctTotal=1980000, comprehensivePensionTotal=303600, recommendedMethod=comprehensive | 연금 12,000,000 파싱, 종합과세 303,600 |
| 본 | TC25 | 음수 입력 — 0으로 보정(공제 1,500,000) | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=660000, fifteenPctTotal=1980000, comprehensivePensionTotal=402600, recommendedMethod=comprehensive | 음수 0 보정, 종합과세 과세표준 6,100,000, 세액 402,600 |
| 본 | TC26 | 종합소득공제 0 — 과세표준 6,100,000 | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=660000, fifteenPctTotal=1980000, comprehensivePensionTotal=402600, recommendedMethod=comprehensive | 종합과세 402,600 유리 |
| 본 | TC27 | 연금 외 500만 원 — 원천징수 660,000이 유리 | pensionDeduction=5900000, pensionIncome=6100000, withholdingTotal=660000, fifteenPctTotal=1980000, comprehensivePensionTotal=402600, recommendedMethod=comprehensive | 종합과세 1,006,500 vs 원천징수 660,000, 원천징수 유리 |
| 본 | TC28 | 연 2,000만·연금 외 5,000만 원 — 15% 3,300,000원 유리 | pensionDeduction=6900000, pensionIncome=13100000, withholdingTotal=1100000, fifteenPctTotal=3300000, comprehensivePensionTotal=3309900, recommendedMethod=separate15 | 종합과세 3,309,900 vs 15% 3,300,000, 15% 유리 |
| 본 | TC29 | 72세·연 600만·연금 외 100만 원 — 종합과세 66,000 | pensionDeduction=4500000, pensionIncome=1500000, withholdingTotal=264000, fifteenPctTotal=990000, comprehensivePensionTotal=66000, recommendedMethod=comprehensive | 원천징수 264,000, 종합과세 66,000 유리 |
| 본 | TC30 | 종신·연 1,500만 원 경계 — 원천징수 495,000 | pensionDeduction=6400000, pensionIncome=8600000, withholdingTotal=495000, fifteenPctTotal=2475000, comprehensivePensionTotal=468600, recommendedMethod=comprehensive | 분리과세 true, 원천징수 495,000, 종합과세 468,600 유리 |
| 보충 | TC31 | 80세 이상·연 3,000만 원 — 공제 7,900,000 | pensionDeduction=7900000, pensionIncome=22100000, withholdingTotal=990000, fifteenPctTotal=4950000, comprehensivePensionTotal=2013000, recommendedMethod=comprehensive | 공제 7,900,000, 원천징수 990,000, 종합과세 2,013,000 유리 |
| 보충 | TC32 | 연 8,000만·연금 외 6,000만 원 — 15% 13,200,000원 | pensionDeduction=9000000, pensionIncome=71000000, withholdingTotal=4400000, fifteenPctTotal=13200000, comprehensivePensionTotal=23765500, recommendedMethod=separate15 | 종합과세 23,765,500 vs 15% 13,200,000, 15% 유리 |
| 보충 | TC33 | 72세·1,500만 원 1원 초과 — 원천징수 660,000 | pensionDeduction=6400000, pensionIncome=8600001, withholdingTotal=660000, fifteenPctTotal=2475000, comprehensivePensionTotal=468600, recommendedMethod=comprehensive | 종합과세 468,600 유리, 원천징수 660,000 |
| 보충 | TC34 | 80세 이상·연 2,000만·연금 외 1억 원 | pensionDeduction=6900000, pensionIncome=13100000, withholdingTotal=660000, fifteenPctTotal=3300000, comprehensivePensionTotal=5043500, recommendedMethod=separate15 | 종합과세 5,043,500 vs 15% 3,300,000, 15% 유리 |
| 보충 | TC35 | 연 2억 원 — 공제 한도 9,000,000, 15% 33,000,000원 | pensionDeduction=9000000, pensionIncome=191000000, withholdingTotal=11000000, fifteenPctTotal=33000000, comprehensivePensionTotal=57277000, recommendedMethod=separate15 | 공제 9,000,000, 종합과세 57,277,000 vs 15% 33,000,000, 15% 유리 |
| 보충 | TC36 | 모든 입력 0·잘못된 나이 — 전부 0, 세율 5% 보정 | pensionDeduction=0, pensionIncome=0, withholdingTotal=0, fifteenPctTotal=0, comprehensivePensionTotal=0, recommendedMethod=comprehensive | 전부 0, 나이 under70 보정 |

### 핵심 요약 비교표

**2027 사적연금 연금소득세 — 1,500만 원 이하와 초과 비교**

| 구분 | 1,500만 원 이하 | 1,500만 원 초과 |
|---|---|---|
| 과세 방법 | 나이별 원천징수 분리과세(종합과세 선택 가능) | 종합과세 또는 15% 분리과세 선택 |
| 세율 | 70세 미만 5%·70~80세 4%·80세 이상 3%·종신 3% | 15%(지방세 포함 16.5%) 또는 종합소득세율 6~45% |
| 과세 기준 | 지급금액 전체 | 15% 선택은 지급금액 전체, 종합과세는 연금소득금액 합산 |
| 연금소득공제 | 원천징수 종결 시 미적용 | 종합과세 시 적용(최대 900만 원) |
| 신고 | 원천징수로 종결 | 5월 종합소득세 신고에서 선택·정산 |

### 체크리스트

1. 연금저축·IRP·DC에서 한 해 받는 과세대상 사적연금 합계가 1,500만 원을 넘는지 확인하세요.
2. 이연퇴직소득 연금수령과 부득이한 사유 인출은 1,500만 원 합계에서 빠지는지 구분하세요.
3. 원천징수 영수증에서 나이별 세율과 기납부세액이 맞는지 확인하세요.
4. 5월 종합소득세 신고 때 종합과세와 15% 분리과세 중 유리한 방법을 비교하세요.

### FAQ

- **Q. 2027년 사적연금 연금소득세율은 얼마인가요?**
  A. 연 1,500만 원 이하이면 70세 미만 5%, 70세 이상 80세 미만 4%, 80세 이상 3%, 종신계약 3%를 지급금액에 적용하고 지방소득세 10%를 더합니다. 지방세 포함 5.5%·4.4%·3.3%입니다.
- **Q. 연금 수령액이 1,500만 원을 넘으면 세금이 어떻게 되나요?**
  A. 초과분만이 아니라 그해 사적연금 전액이 종합과세 또는 15% 분리과세(지방세 포함 16.5%) 대상이 됩니다. 5월 종합소득세 신고 때 유리한 방법을 고릅니다.
- **Q. 15% 분리과세를 고르면 연금소득공제를 받을 수 없나요?**
  A. 네. 15% 분리과세는 총연금액에 15%를 곱하고 연금소득공제를 적용하지 않습니다. 연금소득공제는 종합과세를 선택할 때만 적용됩니다.
- **Q. 종합과세와 15% 분리과세 중 어느 쪽이 유리한가요?**
  A. 다른 소득의 한계세율이 15%보다 높으면 15% 분리과세가, 다른 소득이 적으면 연금소득공제를 받는 종합과세가 유리한 경우가 많습니다.
- **Q. 연금저축을 연금이 아닌 방식으로 중도 해지하면 어떻게 되나요?**
  A. 연금외수령은 기타소득세 16.5%가 적용됩니다. 이 계산기는 연금 형태로 받는 경우만 계산합니다.

### 주의 문구

- 이 계산기는 세액공제 받은 연금저축·IRP·DC의 사적연금만 다루며, 공적연금·이연퇴직소득·연금외수령은 포함하지 않습니다.
- 종합과세 비교는 연금 외 종합소득금액과 종합소득공제 합계만 반영한 단순 추정으로, 실제 결정세액은 소득·세액공제·감면에 따라 달라집니다.
- 참고용 추정치이므로 실제 신고·수령 전에는 국세청 홈택스와 금융회사 원천징수 영수증으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `optimalTaxTotal` — 최종 세액
- 표시 항목: 최종 세액(optimalTaxTotal), 세후 연간 수령액(netAnnual), 실효세율(effectiveRatePct), 유리한 방법(recommendedMethod)
- 하단 각주: 비공식 참고용 추정치 · 소득세법 §14③9·§47조의2·§64조의4·§129①5의2 기준 (기준일 2027-01-03) / dpick.net/calc/pension-income-tax · 디픽넷
- 파일명 패턴: `dpick-pension-income-tax-{optimalTaxTotal}.png`
- 공유 문구: 사적연금 {annualPension}원 → 연금소득세 {optimalTaxTotal}원, 세후 {netAnnual}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/retirement-income-tax` 2027 퇴직소득세 계산기 — 퇴직금을 연금이 아닌 일시금으로 받을 때 세금 비교
- `/calc/pension-credit` 연금저축·IRP 세액공제 계산기 — 납입 단계 세액공제와 수령 단계 연금소득세 함께 점검
- `/calc/salary` 연봉 실수령액 계산기 — 근로소득과 연금소득을 합산할 때 과세표준 참고
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 연금계좌 세액공제와 연간 세금 정산 확인
- `/calc/deposit` 예·적금 이자 계산기 — 예금 이자소득에 붙는 15.4% 세금과 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `PEN-LAW-14` | 법제처 국가법령정보센터 | 소득세법 제14조(과세표준의 계산) 제3항 제9호 | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001400000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 10330 |
| `PEN-LAW-20-3` | 법제처 국가법령정보센터 | 소득세법 제20조의3(연금소득) | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002003000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 6864 |
| `PEN-LAW-47-2` | 법제처 국가법령정보센터 | 소득세법 제47조의2(연금소득공제) | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=004702000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 4938 |
| `PEN-LAW-55` | 법제처 국가법령정보센터 | 소득세법 제55조(세율) | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005500000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5412 |
| `PEN-IMG-55` | 법제처 국가법령정보센터 (제55조 세율표 이미지) | 소득세법 제55조 제1항 종합소득세율표 이미지 (flSeq=123278409) | 시행 2027.1.1. [법률 제22151호] | https://www.law.go.kr/LSW/flDownload.do?flSeq=123278409 | 200 | 20841 |
| `PEN-LAW-64-4` | 법제처 국가법령정보센터 | 소득세법 제64조의4(연금소득에 대한 세액 계산의 특례) | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=006404000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5064 |
| `PEN-LAW-129` | 법제처 국가법령정보센터 | 소득세법 제129조(원천징수세율) 제1항 제5호의2 | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=012900000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 16769 |
| `PEN-IMG-129` | 법제처 국가법령정보센터 (제129조 세율표 이미지) | 소득세법 제129조 제1항 제5호의2 나이별 세율표 이미지 (flSeq=22186230) | 시행 2027.1.1. [법률 제22151호] | https://www.law.go.kr/LSW/flDownload.do?flSeq=22186230 | 200 | 2767 |
| `PEN-LAW-143-2` | 법제처 국가법령정보센터 | 소득세법 제143조의2(연금소득에 대한 원천징수시기 및 방법) | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=014302000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5421 |
| `PEN-NTS-7889` | 국세청 | 연금소득 안내 — 연금소득공제·과세방법 | 확인 2027-01-03 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7889 | 200 | 159366 |
| `PEN-NTS-7888` | 국세청 | 연금소득 원천징수방법 — 사적연금 나이별 세율 | 확인 2027-01-03 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7888 | 200 | 165208 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 원천징수세율 개정 여부** — 소득세법 §129①5의2 [시행 2027.1.1.] [법률 제22151호] 현행 유지(70세 미만 5%·70~80세 4%·80세 이상 3%·종신 3%) — 2027-01-03 확인 (영향: F3, constants.ageWithholdingRatesPct, 후속: 소득세법 개정 공포 시 세율표·본문 갱신)
- **종합과세 선택 시 세액공제·감면** — 계산기는 연금 외 종합소득금액과 종합소득공제 합계만 반영 — 자녀세액공제·표준세액공제·연금계좌 세액공제 등은 입력 범위 밖 (영향: F6·F7, 후속: 실제 신고는 홈택스·세무서 확인 안내 유지)
- **이연퇴직소득 연금수령·부득이한 사유 인출** — 소득세법 §14③9가목·나목으로 금액과 관계없이 별도 분리과세 — 이 계산기 범위 밖, 차기 계산기 후보 (영향: 계산 범위, 후속: 별도 계산기 제작 시 §129①5의3 세율 반영)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=87, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 고향사랑기부금 세액공제 계산기 — 권역별 44~55%·27.5%, 10만 원 전액공제 (`hometown-donation-credit`)

- **라우트**: `/calc/hometown-donation-credit` · 영문 `/en/calc/hometown-donation-credit` · 해시 `#calc-hometown-donation-credit`
- **seoTitle** (55자): 2027 고향사랑기부금 세액공제 계산기 — 권역별 44~55%·27.5%·10만 원 전액 | 디픽넷
- **seoDescription** (106자): 2027년 고향사랑기부금 세액공제를 계산합니다. 1~4권역별 10만~20만 원 44·55%, 20만 원 초과 16.5·27.5%, 특별재난지역 33%, 지방소득세 포함 환급액과 실부담액까지.
- **oneLiner**: 연간 기부금과 기부처 권역(1~4권역), 특별재난지역 여부를 넣으면 2027년 권역별 세액공제율(국세 40·50%, 20만 원 초과 15·25·30%)과 지방소득세 10%, 실제 부담액을 계산합니다.
- **본문 글자(공백 제외)**: 1600자 (with spaces 1949) · 문단 15 · FAQ 5 · 체크리스트 4 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `donationYear` | 기부 시기 (귀속 과세연도) | segment | - | 2027 | -~- | 2027년 1월 1일 이후 기부분부터 권역별 공제율이 적용됩니다. 2026년에 기부한 금액은 종전 규정으로 계산합니다. |
| `amount` | 연간 고향사랑기부금 합계 | text | 원 | 500000 | 0~100000000 | 한 해 동안 여러 지방자치단체에 기부한 금액을 모두 합해 넣으세요. 개인별 연간 상한은 2,000만 원이며, 초과분은 세액공제 대상에서 빠집니다. |
| `regionBand` | 기부받는 지방자치단체의 지방우대권역 | segment | - | 1 | -~- | 2027년 기부분만 적용됩니다. 기부받는 지방자치단체가 행정안전부 지방우대지수 고시 별표에서 몇 권역인지 확인해 고르세요. 1·2권역은 공제율이 같습니다. |
| `specialDisaster` | 특별재난지역 선포 후 3개월 내 기부 | segment | - | no | -~- | 특별재난지역으로 선포된 지방자치단체에 선포일부터 3개월 이내 기부하면 20만 원 초과분에 30%를 적용합니다. 10만~20만 원 구간은 권역별 공제율 그대로입니다. |

- `donationYear` 선택값: 2027=2027년 기부분 (권역별 공제율) / 2026=2026년 기부분 (전국 동일 공제율)
- `regionBand` 선택값: 1=1권역 (10~20만 40%·초과 15%) / 2=2권역 (10~20만 40%·초과 15%) / 3=3권역 (10~20만 50%·초과 15%) / 4=4권역 (10~20만 50%·초과 25%)
- `specialDisaster` 선택값: no=해당 없음 / yes=특별재난지역 3개월 내 기부 (초과분 30%)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_eligible` | eligibleDonation = min(amount, 20,000,000); excessDonation = max(0, amount − 20,000,000) | 고향사랑 기부금에 관한 법률 §8③ 개인별 연간 상한 2,000만 원. |
| `F2_tiers` | tier1 = min(eligible, 100,000); tier2 = max(0, min(eligible, 200,000) − 100,000); tier3 = max(0, eligible − 200,000) | 조세특례제한법 §58① 제1~3호의 10만 원·20만 원 구간. |
| `F3_rates` | 2027: band1·2 → 40%/15%, band3 → 50%/15%, band4 → 50%/25%; 2026: 40%/15%; 특별재난지역 3개월 내 tier3=30% | 법률 제22152호(2027.1.1. 시행) 권역별 공제율, 시행령 §53조의2 특별재난지역. |
| `F4_national` | nationalTaxCredit = floor(tier1 × 100 ÷ 110) + floor(tier2 × tier2Rate ÷ 100) + floor(tier3 × tier3Rate ÷ 100) | 국세 세액공제. 10만 원 이하는 110분의 100, 나머지는 구간별 공제율. |
| `F5_local` | localTaxCredit = round_half_up(nationalTaxCredit × 10 ÷ 100) | 지방세특례제한법 §167조의2① 공제액의 10% — 2029.12.31.까지 적용. 원 미만 사사오입. |
| `F6_total` | totalTaxCredit = nationalTaxCredit + localTaxCredit; netDonationCost = amount − totalTaxCredit | 국세·지방세를 합친 세액공제액과 기부 후 실제 부담액. |
| `F7_effective` | effectiveCreditRatePct = round2(totalTaxCredit ÷ amount × 100) | 기부 금액 대비 실제 환급률(소수 둘째 자리 사사오입). amount 0이면 0. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 2027년 10만 원·1권역 — 국세 90,909 + 지방세 9,091 = 100,000원 | eligibleDonation=100000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=90909, localTaxCredit=9091, totalTaxCredit=100000 | 총 100,000원, 실부담 0, 환급률 100% |
| 본 | TC2 | 2027년 50만 원·1권역 — 193,500원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=175909, localTaxCredit=17591, totalTaxCredit=193500 | 국세 175,909 + 지방세 17,591 = 193,500, 실부담 306,500 |
| 본 | TC3 | 2027년 50만 원·2권역 — 1권역과 동일 193,500원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=175909, localTaxCredit=17591, totalTaxCredit=193500 | 국세 175,909 + 지방세 17,591 = 193,500 |
| 본 | TC4 | 2027년 50만 원·3권역 — 204,500원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=185909, localTaxCredit=18591, totalTaxCredit=204500 | 국세 185,909 + 지방세 18,591 = 204,500 |
| 본 | TC5 | 2027년 50만 원·4권역 — 237,500원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=25, nationalTaxCredit=215909, localTaxCredit=21591, totalTaxCredit=237500 | 국세 215,909 + 지방세 21,591 = 237,500, 실부담 262,500 |
| 본 | TC6 | 2027년 50만 원·4권역·특별재난지역 — 254,000원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=30, nationalTaxCredit=230909, localTaxCredit=23091, totalTaxCredit=254000 | 초과분 30% 적용, 국세 230,909 + 지방세 23,091 = 254,000 |
| 본 | TC7 | 2026년 50만 원·4권역 — 종전 규정 193,500원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=175909, localTaxCredit=17591, totalTaxCredit=193500 | 권역 구분 없음, 국세 175,909 + 지방세 17,591 = 193,500 |
| 본 | TC8 | 2027년 20만 원·1권역 — 144,000원 | eligibleDonation=200000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=130909, localTaxCredit=13091, totalTaxCredit=144000 | 국세 130,909 + 지방세 13,091 = 144,000 |
| 본 | TC9 | 2027년 20만 원·3권역 — 155,000원 | eligibleDonation=200000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=140909, localTaxCredit=14091, totalTaxCredit=155000 | 국세 140,909 + 지방세 14,091 = 155,000 |
| 본 | TC10 | 2027년 200,001원·4권역 — 1원 초과분 공제 0 | eligibleDonation=200001, excessDonation=0, tier3RatePct=25, nationalTaxCredit=140909, localTaxCredit=14091, totalTaxCredit=155000 | 총 155,000, 실부담 45,001 |
| 본 | TC11 | 2027년 2,000만 원·4권역 — 5,600,000원 | eligibleDonation=20000000, excessDonation=0, tier3RatePct=25, nationalTaxCredit=5090909, localTaxCredit=509091, totalTaxCredit=5600000 | 국세 5,090,909 + 지방세 509,091 = 5,600,000, 실부담 14,400,000 |
| 본 | TC12 | 2027년 20,000,001원·4권역 — 한도 초과 1원 | eligibleDonation=20000000, excessDonation=1, tier3RatePct=25, nationalTaxCredit=5090909, localTaxCredit=509091, totalTaxCredit=5600000 | 초과 1원, 총 5,600,000, 실부담 14,400,001 |
| 본 | TC13 | 2027년 2,500만 원·3권역 — 한도 2,000만, 초과 500만 | eligibleDonation=20000000, excessDonation=5000000, tier3RatePct=15, nationalTaxCredit=3110909, localTaxCredit=311091, totalTaxCredit=3422000 | 총 3,422,000, 초과 5,000,000, 실부담 21,578,000 |
| 본 | TC14 | 기부금 0원 — 세액 0, 공제율 유지 | eligibleDonation=0, excessDonation=0, tier3RatePct=15, nationalTaxCredit=0, localTaxCredit=0, totalTaxCredit=0 | 총 0, 실부담 0, 환급률 0 |
| 본 | TC15 | 기부금 1원 — 국세 절사 0, 실부담 1원 유지 | eligibleDonation=1, excessDonation=0, tier3RatePct=15, nationalTaxCredit=0, localTaxCredit=0, totalTaxCredit=0 | 국세 0, 총 0, 실부담 1 |
| 본 | TC16 | 기부금 99원 — 국세 90 + 지방세 9 = 99원 | eligibleDonation=99, excessDonation=0, tier3RatePct=15, nationalTaxCredit=90, localTaxCredit=9, totalTaxCredit=99 | 총 99, 실부담 0 |
| 본 | TC17 | 기부금 110원 — 국세 100 + 지방세 10 = 110원 | eligibleDonation=110, excessDonation=0, tier3RatePct=15, nationalTaxCredit=100, localTaxCredit=10, totalTaxCredit=110 | 총 110, 실부담 0 |
| 본 | TC18 | 100,001원·1권역 — 2구간 1원 절사 0 | eligibleDonation=100001, excessDonation=0, tier3RatePct=15, nationalTaxCredit=90909, localTaxCredit=9091, totalTaxCredit=100000 | 국세 90,909, 총 100,000, 실부담 1 |
| 본 | TC19 | 100,001원·3권역 — 2구간 50% 1원 절사 0 | eligibleDonation=100001, excessDonation=0, tier3RatePct=15, nationalTaxCredit=90909, localTaxCredit=9091, totalTaxCredit=100000 | 국세 90,909, 총 100,000, 실부담 1 |
| 본 | TC20 | 15만 원·3권역·특별재난 — 2구간만 50% | eligibleDonation=150000, excessDonation=0, tier3RatePct=30, nationalTaxCredit=115909, localTaxCredit=11591, totalTaxCredit=127500 | 국세 115,909 + 지방세 11,591 = 127,500, 3구간 공제율 30% 유지 |
| 본 | TC21 | 2026년 10만 원·특별재난 — 100,000원 | eligibleDonation=100000, excessDonation=0, tier3RatePct=30, nationalTaxCredit=90909, localTaxCredit=9091, totalTaxCredit=100000 | 권역 all, 총 100,000 |
| 본 | TC22 | 잘못된 연도·권역 — 2027·1권역 보정 | eligibleDonation=500000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=175909, localTaxCredit=17591, totalTaxCredit=193500 | 2027·1권역 보정, 총 193,500 |
| 본 | TC23 | 쉼표 문자열 500,000 — 4권역 237,500원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=25, nationalTaxCredit=215909, localTaxCredit=21591, totalTaxCredit=237500 | 총 237,500 |
| 본 | TC24 | 음수 기부금 — 0 보정 | eligibleDonation=0, excessDonation=0, tier3RatePct=15, nationalTaxCredit=0, localTaxCredit=0, totalTaxCredit=0 | 전부 0 |
| 본 | TC25 | 30만 원·4권역·특별재난 — 188,000원 | eligibleDonation=300000, excessDonation=0, tier3RatePct=30, nationalTaxCredit=170909, localTaxCredit=17091, totalTaxCredit=188000 | 국세 170,909 + 지방세 17,091 = 188,000 |
| 본 | TC26 | 100만 원·3권역 — 287,000원 | eligibleDonation=1000000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=260909, localTaxCredit=26091, totalTaxCredit=287000 | 국세 260,909 + 지방세 26,091 = 287,000 |
| 본 | TC27 | 100만 원·4권역 — 375,000원 | eligibleDonation=1000000, excessDonation=0, tier3RatePct=25, nationalTaxCredit=340909, localTaxCredit=34091, totalTaxCredit=375000 | 국세 340,909 + 지방세 34,091 = 375,000 |
| 본 | TC28 | 2026년 200만 원·4권역 — 441,000원 | eligibleDonation=2000000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=400909, localTaxCredit=40091, totalTaxCredit=441000 | 국세 400,909 + 지방세 40,091 = 441,000 |
| 본 | TC29 | 2027년 200만 원·1권역 — 441,000원 | eligibleDonation=2000000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=400909, localTaxCredit=40091, totalTaxCredit=441000 | 국세 400,909 + 지방세 40,091 = 441,000 |
| 본 | TC30 | 2027년 200만 원·3권역 — 452,000원 | eligibleDonation=2000000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=410909, localTaxCredit=41091, totalTaxCredit=452000 | 국세 410,909 + 지방세 41,091 = 452,000 |
| 보충 | TC31 | 5만 원·4권역 — 49,999원, 실부담 1원 | eligibleDonation=50000, excessDonation=0, tier3RatePct=25, nationalTaxCredit=45454, localTaxCredit=4545, totalTaxCredit=49999 | 국세 45,454 + 지방세 4,545 = 49,999 |
| 보충 | TC32 | 10만 원·4권역·특별재난 — 100,000원, 3구간 30% 유지 | eligibleDonation=100000, excessDonation=0, tier3RatePct=30, nationalTaxCredit=90909, localTaxCredit=9091, totalTaxCredit=100000 | 총 100,000, tier3Rate 30 |
| 보충 | TC33 | 2026년 50만 원·특별재난 — 243,000원 | eligibleDonation=500000, excessDonation=0, tier3RatePct=30, nationalTaxCredit=220909, localTaxCredit=22091, totalTaxCredit=243000 | 국세 220,909 + 지방세 22,091 = 243,000 |
| 보충 | TC34 | 1,000만 원·2권역 — 1,761,000원 | eligibleDonation=10000000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=1600909, localTaxCredit=160091, totalTaxCredit=1761000 | 국세 1,600,909 + 지방세 160,091 = 1,761,000 |
| 보충 | TC35 | 2,000만 원·1권역 — 3,411,000원 | eligibleDonation=20000000, excessDonation=0, tier3RatePct=15, nationalTaxCredit=3100909, localTaxCredit=310091, totalTaxCredit=3411000 | 국세 3,100,909 + 지방세 310,091 = 3,411,000 |
| 보충 | TC36 | 19,999,999원·4권역 — 5,599,999원 | eligibleDonation=19999999, excessDonation=0, tier3RatePct=25, nationalTaxCredit=5090908, localTaxCredit=509091, totalTaxCredit=5599999 | 국세 5,090,908 + 지방세 509,091 = 5,599,999 |

### 핵심 요약 비교표

**2027 고향사랑기부금 세액공제율 (지방소득세 포함)**

| 2027 기부처 권역 | 10만~20만 원 구간 | 20만 원 초과 구간 |
|---|---|---|
| 1·2권역 | 44% | 16.5% |
| 3권역 | 55% | 16.5% |
| 4권역 | 55% | 27.5% |
| 특별재난지역 3개월 내 | 44~55% | 33% |
| 10만 원 이하(전 권역) | 100% | — |

### 체크리스트

1. 기부받는 지방자치단체가 지방우대지수 몇 권역인지 행정안전부 고시 별표에서 확인하세요.
2. 2027년 기부분은 10만 원 초과분 권역별 공제율, 2026년 기부분은 종전 공제율이 적용됩니다.
3. 한 해 기부 합계가 2,000만 원을 넘지 않게 하고, 여러 곳에 기부하면 합계로 권역을 확인하세요.
4. 특별재난지역 3개월 내 기부는 20만 원 초과분에만 30%가 적용되는지 확인하세요.

### FAQ

- **Q. 2027년 고향사랑기부금 세액공제율은 어떻게 바뀌나요?**
  A. 10만 원 이하는 전액(110분의 100), 10만~20만 원은 1·2권역 40%·3·4권역 50%, 20만 원 초과는 1·2·3권역 15%·4권역 25%입니다. 지방소득세 10%를 더하면 각각 44%·55%, 16.5%·27.5%입니다.
- **Q. 10만 원을 기부하면 정말 전액 돌려받나요?**
  A. 종합소득산출세액이 충분하면 국세 세액공제 90,909원과 지방소득세 공제 9,091원을 합쳐 100,000원을 돌려받습니다.
- **Q. 특별재난지역에 기부하면 공제율이 얼마인가요?**
  A. 특별재난지역 선포일부터 3개월 이내 기부하면 20만 원 초과분에 30%를 적용합니다. 10만~20만 원 구간은 권역별 공제율을 그대로 적용합니다.
- **Q. 여러 지방자치단체에 나눠 기부하면 어떻게 계산하나요?**
  A. 한 해 기부금 합계액을 기준으로 10만 원·20만 원 구간을 나누고, 각 지방자치단체의 권역별 공제율을 적용합니다. 적용순서는 시행령에서 정합니다.
- **Q. 2026년에 기부한 금액은 어떤 공제율을 적용하나요?**
  A. 2026년 기부분은 권역 구분 없이 10만~20만 원 40%, 20만 원 초과 15%의 종전 규정을 적용합니다.

### 주의 문구

- 이 계산기는 개인 거주자의 세액공제만 계산하며, 사업자의 필요경비 산입과 종합소득산출세액 한도 초과는 반영하지 않습니다.
- 2027년 세액공제에 적용할 지방우대권역을 정하는 조세특례제한법 시행령은 2027-01-03 현재 확인되지 않아, 행정안전부 지방우대지수 고시를 참고해 권역을 직접 선택합니다.
- 참고용 추정치이므로 기부 전후에는 고향사랑e음과 국세청 안내로 최종 권역·공제액을 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalTaxCredit` — 총 세액공제
- 표시 항목: 총 세액공제(totalTaxCredit), 실제 부담액(netDonationCost), 환급률(effectiveCreditRatePct), 적용 권역(regionBandLabel)
- 하단 각주: 비공식 참고용 추정치 · 조세특례제한법 §58①(2027.1.1. 시행)·지방세특례제한법 §167조의2① 기준 (기준일 2027-01-03) / dpick.net/calc/hometown-donation-credit · 디픽넷
- 파일명 패턴: `dpick-hometown-donation-credit-{totalTaxCredit}.png`
- 공유 문구: 고향사랑기부금 {amount}원 기부 → 세액공제 {totalTaxCredit}원, 실제 부담 {netDonationCost}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/year-end-refund` 연말정산 환급액 계산기 — 고향사랑기부금 세액공제와 연간 환급액 함께 확인
- `/calc/gift-tax` 증여세 계산기 — 가족에게 증여할 때 세금과 비교
- `/calc/salary` 연봉 실수령액 계산기 — 총급여와 소득세 부담 수준 확인
- `/calc/card` 연말정산 카드 공제 계산기 — 소득공제와 세액공제 합산 절세 점검
- `/calc/deposit` 예·적금 이자 계산기 — 이자소득세 15.4%와 세액공제 효과 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `DON-LAW-58` | 법제처 국가법령정보센터 | 조세특례제한법 제58조(고향사랑 기부금에 대한 세액공제 등) | 시행 2027.1.1. [법률 제22159호, 2026.12.22., 타법개정] — 제58조 개정은 법률 제22152호(2026.12.22.) | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005800000&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 8646 |
| `DON-AMEND-22152` | 법제처 국가법령정보센터 (개정문) | 조세특례제한법 일부개정법률 [법률 제22152호, 2026.12.22.] 개정문·부칙 제51조 | 시행 2027.1.1. | https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=292831 | 200 | 210535 |
| `DON-DEC-53-2` | 법제처 국가법령정보센터 | 조세특례제한법 시행령 제53조의2(특별재난지역에 기부한 고향사랑기부금의 범위) | 시행 2027.1.1. [대통령령 제37050호, 2026.12.31., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005302000&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 4612 |
| `DON-LOCAL-167-2` | 법제처 국가법령정보센터 | 지방세특례제한법 제167조의2(개인지방소득세의 세액공제·감면 등) | 시행 2027.1.1. [법률 제22178호, 2026.12.31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=016702000&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 6585 |
| `DON-LAW-GOHYANG-8` | 법제처 국가법령정보센터 | 고향사랑 기부금에 관한 법률 제8조(고향사랑 기부금의 접수 및 상한액) | 시행 2024.2.20. [법률 제20314호, 2024.2.20., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000800000&lsNm=%EA%B3%A0%ED%96%A5%EC%82%AC%EB%9E%91%20%EA%B8%B0%EB%B6%80%EA%B8%88%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 | 200 | 5318 |
| `DON-ADMRUL` | 법제처 국가법령정보센터 (행정규칙) | 지방우대지수 운영 및 관리 규정 [행정안전부고시 제2026-66호] | 시행 2026.11.3. | https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000287728 | 200 | 17222 |
| `DON-MOIS-PRESS` | 행정안전부 (보도자료) | 고향사랑기부 세액공제 확대 등 지방 주도 성장 세제개편 추진 (2026.8.10.) | 게시 2026.8.10. | https://www.mois.go.kr/frt/bbs/type010/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000008&nttId=128567 | 200 | 331688 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 세액공제용 지방우대권역 지정 시행령** — 조세특례제한법 §58①은 권역을 대통령령으로 위임 — 2027-01-03 현재 2027년용 시행령 미확인. 행정안전부고시 제2026-66호 지방우대지수 별표(1~4권역)를 참고 기준으로 안내 (영향: regionBand 옵션, F3_rates, 후속: 조세특례제한법 시행령 공포 시 권역 명단·적용순서 반영)
- **둘 이상 지방자치단체 기부 시 적용순서** — 조세특례제한법 §58④는 적용순서를 대통령령으로 위임 — 시행령 미확인 (영향: F2_tiers·F3_rates, 후속: 시행령 공포 시 지자체별 순서 배분 로직 추가)
- **사업자 필요경비 산입** — 사업자인 거주자의 10만 원 초과 기부금은 이월결손금을 뺀 소득금액 범위에서 필요경비 산입(§58① 단서) — 이 계산기 범위 밖 (영향: 계산 범위, 후속: 사업자용 계산기는 별도 제작 검토)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=83, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 교육비 세액공제 계산기 — 취학 전·초중고 300만, 대학 900만, 15% 공제 (`education-tax-credit`)

- **라우트**: `/calc/education-tax-credit` · 영문 `/en/calc/education-tax-credit` · 해시 `#calc-education-tax-credit`
- **seoTitle** (57자): 2027 교육비 세액공제 계산기 — 자녀 300만·900만 한도, 취학 전 학원비 예능 한정 | 디픽넷
- **seoDescription** (115자): 2027년 교육비 세액공제를 계산합니다. 취학 전·초중고 1명당 300만 원, 대학생 900만 원, 본인·장애인 한도 없음, 15% 공제, 2027년 취학 전 학원비 예능 한정과 지방소득세 포함 절세액까지.
- **oneLiner**: 지급 연도와 본인·취학 전 아동·초중고·대학생 교육비, 장애인 특수교육비를 넣으면 1명당 한도(300만·900만 원)와 2027년 취학 전 학원비 예능 한정 규정을 반영해 15% 세액공제와 지방소득세 절세액을 계산합니다.
- **본문 글자(공백 제외)**: 1595자 (with spaces 1984) · 문단 14 · FAQ 5 · 체크리스트 4 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `taxYear` | 교육비 지급 연도 | segment | - | 2027 | -~- | 2027년 1월 1일 이후 지급분부터 취학 전 아동 학원비는 예능 학원만 공제됩니다. 2026년 지급분은 종전 규정을 적용합니다. |
| `selfEducation` | 본인 교육비 (대학·대학원·학자금대출 등) | text | 원 | 0 | 0~100000000 | 근로자 본인의 대학·대학원 등록금, 직업능력개발훈련 수강료, 학자금대출 원리금 상환액입니다. 한도가 없습니다. |
| `preschoolChildren` | 취학 전 아동 수 (1명당 300만 원 한도) | text | 명 | 1 | 0~10 | 어린이집·유치원·예능 학원·체육시설에 다니는 만 7세 미만 자녀 수입니다. 1명당 연 300만 원이 한도입니다. |
| `preschoolEligible` | 취학 전 아동 공제대상 교육비 (어린이집·유치원·예능학원·체육시설) | text | 원 | 3000000 | 0~100000000 | 자녀 수와 관계없이 합계 금액을 넣으세요. 어린이집·유치원 보육비, 예능을 교습하는 학원, 체육시설 수강료 등 2027년에도 공제되는 금액입니다. |
| `preschoolGeneralAcademy` | 취학 전 아동 일반 학원비 (2026년만 공제) | text | 원 | 0 | 0~100000000 | 예능이 아닌 교과 학원 등에 지급한 취학 전 아동 학원비입니다. 2026년 지급분은 공제 대상이지만, 2027년 지급분부터는 제외됩니다. |
| `schoolChildren` | 초·중·고등학생 자녀 수 (1명당 300만 원 한도) | text | 명 | 1 | 0~10 | 초등·중·고등학교에 다니는 자녀 수입니다. 1명당 연 300만 원이 한도입니다. |
| `schoolTotal` | 초·중·고 교육비 합계 (수업료·급식비·교과서·방과후 등) | text | 원 | 3000000 | 0~100000000 | 자녀 수와 관계없이 합계를 넣으세요. 교복 50만 원·현장체험 30만 원 등 항목별 한도를 적용한 금액입니다. |
| `universityChildren` | 대학생 자녀 수 (1명당 900만 원 한도) | text | 명 | 1 | 0~10 | 대학교에 재학 중인 자녀 수입니다. 1명당 연 900만 원이 한도이며, 대학원생 자녀는 제외됩니다. |
| `universityTotal` | 대학생 자녀 등록금 합계 | text | 원 | 0 | 0~100000000 | 대학 등록금·입학금 등 자녀 교육비 합계입니다. 자녀가 학자금 대출로 낸 등록금은 부모 공제에서 빠지고 학생 본인 교육비로 공제됩니다. |
| `disabledSpecial` | 장애인 특수교육비 (한도 없음) | text | 원 | 0 | 0~100000000 | 기본공제대상자인 장애인을 위해 사회복지시설·비영리법인·발달재활서비스 기관 등에 지급한 특수교육비입니다. 직계존속 장애인도 포함합니다. |

- `taxYear` 선택값: 2027=2027년 지급분 (취학 전 학원비 예능 한정) / 2026=2026년 지급분 (종전 규정·모든 학원 인정)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_preschool` | preschoolPool = preschoolEligible + (taxYear=2026 ? preschoolGeneralAcademy : 0); preschoolEligibleAmount = min(preschoolPool, 3,000,000 × preschoolChildren) | 소득세법 §59조의4③1호. 취학 전 아동 1명당 300만 원 한도. 2027년 지급분은 일반 학원비 제외. |
| `F2_school` | schoolEligibleAmount = min(schoolTotal, 3,000,000 × schoolChildren) | 초·중·고등학생 자녀 1명당 300만 원 한도. |
| `F3_university` | universityEligibleAmount = min(universityTotal, 9,000,000 × universityChildren) | 대학생 자녀 1명당 900만 원 한도(대학원생 제외). |
| `F4_self_disabled` | selfEligibleAmount = selfEducation; disabledEligibleAmount = disabledSpecial | 본인 교육비와 장애인 특수교육비는 한도 없음(소득세법 §59조의4③2호·3호). |
| `F5_total` | totalPaid = self + preschoolEligible + preschoolGeneralAcademy + school + university + disabled; totalEligible = 합계 공제대상액; totalExcluded = totalPaid − totalEligible | 한도 초과·2027년 일반 학원비 제외액을 포함한 지출 총액과 공제대상액 구분. |
| `F6_credit` | incomeTaxCredit = floor(totalEligible × 15 ÷ 100); localTaxSaving = floor(incomeTaxCredit × 10 ÷ 100) | 소득세법 §59조의4③ 15% 세액공제, 지방세특례제한법 §167조의2① 지방소득세 10% 참고. |
| `F7_saving` | totalSaving = incomeTaxCredit + localTaxSaving; effectiveSavingRatePct = round2(totalSaving ÷ totalPaid × 100) | 지방세 포함 절세액과 지출 대비 실제 절세율(소수 둘째 자리 사사오입). |
| `F8_max` | maxEligibleAtLimits = self + 300만×preschoolChildren + 300만×schoolChildren + 900만×universityChildren + disabled; maxCreditAtLimits = floor(maxEligibleAtLimits × 15 ÷ 100) | 각 한도를 채웠을 때의 최대 공제대상액과 세액공제액 참고. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 2027년 취학 전 300만·초등 300만 — 세액공제 900,000원 | preschoolGeneralAcademyExcluded=0, totalEligible=6000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=900000, totalSaving=990000 | 지출 6,000,000, 공제대상 6,000,000, 세액공제 900,000, 지방세 90,000, 합계 990,000 |
| 본 | TC2 | 2027년 취학 전 일반 학원비 100만 원 — 공제 제외 | preschoolGeneralAcademyExcluded=1000000, totalEligible=0, totalExcluded=1000000, creditRatePct=15, incomeTaxCredit=0, totalSaving=0 | 공제대상 0, 제외 1,000,000, 세액공제 0 |
| 본 | TC3 | 2026년 취학 전 일반 학원비 100만 원 — 165,000원 절세 | preschoolGeneralAcademyExcluded=0, totalEligible=1000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=150000, totalSaving=165000 | 공제대상 1,000,000, 세액공제 150,000, 지방세 15,000, 합계 165,000 |
| 본 | TC4 | 2027년 취학 전 400만 원 — 한도 300만, 제외 100만 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=1000000, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 공제대상 3,000,000, 제외 1,000,000, 세액공제 450,000 |
| 본 | TC5 | 2027년 취학 전 2명 700만 원 — 한도 600만 | preschoolGeneralAcademyExcluded=0, totalEligible=6000000, totalExcluded=1000000, creditRatePct=15, incomeTaxCredit=900000, totalSaving=990000 | 공제대상 6,000,000, 제외 1,000,000, 세액공제 900,000 |
| 본 | TC6 | 2027년 초중고 2명 800만 원 — 한도 600만 | preschoolGeneralAcademyExcluded=0, totalEligible=6000000, totalExcluded=2000000, creditRatePct=15, incomeTaxCredit=900000, totalSaving=990000 | 공제대상 6,000,000, 제외 2,000,000, 세액공제 900,000 |
| 본 | TC7 | 2027년 대학생 1명 1,000만 원 — 한도 900만 | preschoolGeneralAcademyExcluded=0, totalEligible=9000000, totalExcluded=1000000, creditRatePct=15, incomeTaxCredit=1350000, totalSaving=1485000 | 공제대상 9,000,000, 제외 1,000,000, 세액공제 1,350,000 |
| 본 | TC8 | 2027년 대학생 2명 1,800만 원 — 한도 1,800만 | preschoolGeneralAcademyExcluded=0, totalEligible=18000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=2700000, totalSaving=2970000 | 공제대상 18,000,000, 세액공제 2,700,000, 합계 2,970,000 |
| 본 | TC9 | 2027년 본인 교육비 500만 원 — 한도 없음 | preschoolGeneralAcademyExcluded=0, totalEligible=5000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=750000, totalSaving=825000 | 공제대상 5,000,000, 세액공제 750,000, 합계 825,000 |
| 본 | TC10 | 2027년 장애인 특수교육비 200만 원 — 한도 없음 | preschoolGeneralAcademyExcluded=0, totalEligible=2000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=300000, totalSaving=330000 | 공제대상 2,000,000, 세액공제 300,000, 합계 330,000 |
| 본 | TC11 | 모든 지출 0원 — 세액 0, 공제율 15% 유지 | preschoolGeneralAcademyExcluded=0, totalEligible=0, totalExcluded=0, creditRatePct=15, incomeTaxCredit=0, totalSaving=0 | 지출 0, 세액 0, 공제율 15 |
| 본 | TC12 | 취학 전 자녀 0명인데 교육비 300만 — 공제대상 0 | preschoolGeneralAcademyExcluded=0, totalEligible=0, totalExcluded=3000000, creditRatePct=15, incomeTaxCredit=0, totalSaving=0 | 공제대상 0, 제외 3,000,000, 세액공제 0 |
| 본 | TC13 | 2027년 취학 전 예능 200만+일반 100만 — 일반 100만 제외 | preschoolGeneralAcademyExcluded=1000000, totalEligible=2000000, totalExcluded=1000000, creditRatePct=15, incomeTaxCredit=300000, totalSaving=330000 | 공제대상 2,000,000, 일반학원 제외 1,000,000, 세액공제 300,000 |
| 본 | TC14 | 2026년 취학 전 예능 200만+일반 100만 — 300만 전액 공제 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 공제대상 3,000,000, 제외 0, 세액공제 450,000 |
| 본 | TC15 | 2027년 취학 전 예능 250만+일반 50만 — 50만 제외 | preschoolGeneralAcademyExcluded=500000, totalEligible=2500000, totalExcluded=500000, creditRatePct=15, incomeTaxCredit=375000, totalSaving=412500 | 공제대상 2,500,000, 제외 500,000, 세액공제 375,000 |
| 본 | TC16 | 2026년 취학 전 예능 250만+일반 50만 — 300만 한도 전액 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 공제대상 3,000,000, 제외 0, 세액공제 450,000 |
| 본 | TC17 | 2027년 취학 전 예능 250만+일반 80만 — 80만 제외 | preschoolGeneralAcademyExcluded=800000, totalEligible=2500000, totalExcluded=800000, creditRatePct=15, incomeTaxCredit=375000, totalSaving=412500 | 공제대상 2,500,000, 제외 800,000, 세액공제 375,000 |
| 본 | TC18 | 2027년 초등 교육비 500만 — 한도 300만 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=2000000, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 공제대상 3,000,000, 제외 2,000,000, 세액공제 450,000 |
| 본 | TC19 | 2027년 대학생 900만 원 — 한도 정확히 | preschoolGeneralAcademyExcluded=0, totalEligible=9000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=1350000, totalSaving=1485000 | 공제대상 9,000,000, 세액공제 1,350,000 |
| 본 | TC20 | 2027년 대학생 9,000,001원 — 1원 초과 제외 | preschoolGeneralAcademyExcluded=0, totalEligible=9000000, totalExcluded=1, creditRatePct=15, incomeTaxCredit=1350000, totalSaving=1485000 | 공제대상 9,000,000, 제외 1, 세액공제 1,350,000 |
| 본 | TC21 | 2027년 전체 항목 합산 1,800만 — 세액공제 2,700,000 | preschoolGeneralAcademyExcluded=0, totalEligible=18000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=2700000, totalSaving=2970000 | 지출 18,000,000, 공제대상 18,000,000, 세액공제 2,700,000, 합계 2,970,000 |
| 본 | TC22 | 2027년 다자녀 한도 초과 — 지출 3,600만, 공제대상 3,000만 | preschoolGeneralAcademyExcluded=0, totalEligible=30000000, totalExcluded=6000000, creditRatePct=15, incomeTaxCredit=4500000, totalSaving=4950000 | 공제대상 30,000,000, 제외 6,000,000, 세액공제 4,500,000 |
| 본 | TC23 | 2026년 취학 전 일반 학원비 30만 원 — 45,000원 | preschoolGeneralAcademyExcluded=0, totalEligible=300000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=45000, totalSaving=49500 | 공제대상 300,000, 세액공제 45,000, 합계 49,500 |
| 본 | TC24 | 2027년 취학 전 일반 학원비 30만 원 — 공제 0 | preschoolGeneralAcademyExcluded=300000, totalEligible=0, totalExcluded=300000, creditRatePct=15, incomeTaxCredit=0, totalSaving=0 | 지출 300,000, 공제대상 0, 제외 300,000, 세액공제 0 |
| 본 | TC25 | 잘못된 연도·문자열 자녀 수 — 2027·1명 보정 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 2027 보정, 파싱 3,000,000, 세액공제 450,000 |
| 본 | TC26 | 쉼표 문자열 합계 600만 — 세액공제 900,000 | preschoolGeneralAcademyExcluded=0, totalEligible=6000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=900000, totalSaving=990000 | 지출 6,000,000, 세액공제 900,000 |
| 본 | TC27 | 음수 입력 — 0 보정 | preschoolGeneralAcademyExcluded=0, totalEligible=0, totalExcluded=0, creditRatePct=15, incomeTaxCredit=0, totalSaving=0 | 전부 0, 세액공제 0 |
| 본 | TC28 | 취학 전 10명 3,000만 — 한도 3,000만 | preschoolGeneralAcademyExcluded=0, totalEligible=30000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=4500000, totalSaving=4950000 | 공제대상 30,000,000, 세액공제 4,500,000 |
| 본 | TC29 | 대학생 자녀 0명인데 등록금 500만 — 공제대상 0 | preschoolGeneralAcademyExcluded=0, totalEligible=0, totalExcluded=5000000, creditRatePct=15, incomeTaxCredit=0, totalSaving=0 | 공제대상 0, 제외 5,000,000, 세액공제 0 |
| 본 | TC30 | 본인 교육비 1억 원 — 한도 없이 1,500만 원 공제 | preschoolGeneralAcademyExcluded=0, totalEligible=100000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=15000000, totalSaving=16500000 | 공제대상 100,000,000, 세액공제 15,000,000, 합계 16,500,000 |
| 보충 | TC31 | 2027년 취학 전 예능 290만+일반 20만 — 20만 제외 | preschoolGeneralAcademyExcluded=200000, totalEligible=2900000, totalExcluded=200000, creditRatePct=15, incomeTaxCredit=435000, totalSaving=478500 | 공제대상 2,900,000, 제외 200,000, 세액공제 435,000 |
| 보충 | TC32 | 2026년 취학 전 예능 290만+일반 20만 — 310만 중 300만 한도 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=100000, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 공제대상 3,000,000, 제외 100,000, 세액공제 450,000 |
| 보충 | TC33 | 2027년 초중고 300만·대학 850만·본인 150만 — 1,300만 공제 | preschoolGeneralAcademyExcluded=0, totalEligible=13000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=1950000, totalSaving=2145000 | 공제대상 13,000,000, 세액공제 1,950,000, 합계 2,145,000 |
| 보충 | TC34 | 2027년 취학 전 예능 10만+일반 5만 — 5만 제외 | preschoolGeneralAcademyExcluded=50000, totalEligible=100000, totalExcluded=50000, creditRatePct=15, incomeTaxCredit=15000, totalSaving=16500 | 공제대상 100,000, 제외 50,000, 세액공제 15,000 |
| 보충 | TC35 | 2027년 장애인 특수교육비 1,000만 — 세액공제 1,500,000 | preschoolGeneralAcademyExcluded=0, totalEligible=10000000, totalExcluded=0, creditRatePct=15, incomeTaxCredit=1500000, totalSaving=1650000 | 공제대상 10,000,000, 세액공제 1,500,000, 합계 1,650,000 |
| 보충 | TC36 | 2027년 초중고 3,000,001원 — 1원 제외 | preschoolGeneralAcademyExcluded=0, totalEligible=3000000, totalExcluded=1, creditRatePct=15, incomeTaxCredit=450000, totalSaving=495000 | 공제대상 3,000,000, 제외 1, 세액공제 450,000 |

### 핵심 요약 비교표

**2027 교육비 세액공제 대상·한도·공제율**

| 교육비 구분 | 1명당 연 한도 | 세액공제율 | 2027년 지급분 특이사항 |
|---|---|---|---|
| 본인(대학·대학원·학자금대출) | 한도 없음 | 15% | 직업능력개발훈련 포함 |
| 취학 전 아동 | 300만 원 | 15% | 학원은 예능 교습 학원만 |
| 초·중·고등학생 | 300만 원 | 15% | 초등 저학년 예능 학원·체육 포함 |
| 대학생 자녀 | 900만 원 | 15% | 대학원·자녀 학자금대출 제외 |
| 장애인 특수교육비 | 한도 없음 | 15% | 직계존속 장애인 포함 |

### 체크리스트

1. 자녀 수를 넣어 1명당 한도(취학 전·초중고 300만, 대학생 900만 원)가 적용되는지 확인하세요.
2. 2027년 지급분 취학 전 학원비는 예능 학원만 공제되는지 확인하세요.
3. 본인 학자금대출 원리금과 자녀 대출은 공제 주체가 다르므로 구분하세요.
4. 교육비 납입증명서를 연말정산 간소화 서비스에서 확인하세요.

### FAQ

- **Q. 2027년 교육비 세액공제 한도는 얼마인가요?**
  A. 취학 전 아동과 초·중·고등학생 자녀는 1명당 연 300만 원, 대학생 자녀는 1명당 연 900만 원입니다. 본인 교육비와 장애인 특수교육비는 한도가 없습니다.
- **Q. 2027년부터 취학 전 학원비 공제가 어떻게 바뀌나요?**
  A. 2027년 1월 1일 이후 지급분부터 예능을 교습하는 학원만 공제됩니다. 어린이집·유치원·체육시설은 그대로 공제되고, 2026년에 지급한 일반 학원비는 종전 규정으로 공제됩니다.
- **Q. 초등학생 학원비는 공제되나요?**
  A. 과세기간 종료일 현재 9세 미만 또는 초등학교 2학년 이하인 초등학생의 예능 학원·체육시설 수강료만 공제됩니다. 교과 학원비는 공제 대상이 아닙니다.
- **Q. 자녀가 아르바이트 소득이 있어도 교육비 공제를 받을 수 있나요?**
  A. 교육비 공제의 기본공제대상자는 나이와 소득의 제한을 받지 않습니다. 다만 직계비속 등 관계 요건은 그대로 적용됩니다.
- **Q. 세액공제액에 지방소득세도 줄어드나요?**
  A. 소득세 세액공제액의 10%에 해당하는 개인지방소득세도 함께 줄어듭니다. 계산기의 절세 합계는 소득세 공제액과 지방소득세 감소분을 더한 참고 금액입니다.

### 주의 문구

- 이 계산기는 교육비 세액공제만 계산하며, 종합소득산출세액 한도와 실제 신고·증빙 요건은 반영하지 않습니다.
- 교복 50만 원·현장체험 30만 원 등 시행령 항목별 한도는 입력 금액에 이미 반영된 것으로 가정합니다.
- 2027년 지급분 취학 전 예능 학원의 범위를 정하는 개정 시행령은 2027-01-03 현재 확인되지 않아 기존 예능분야 정의를 참고했습니다. 지급 전 국세청 안내를 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `incomeTaxCredit` — 소득세 세액공제액
- 표시 항목: 소득세 세액공제액(incomeTaxCredit), 절세 합계(totalSaving), 공제대상 교육비(totalEligible), 실제 절세율(effectiveSavingRatePct)
- 하단 각주: 비공식 참고용 추정치 · 소득세법 §59조의4③(2027.1.1. 시행)·시행령 §118조의6 기준 (기준일 2027-01-03) / dpick.net/calc/education-tax-credit · 디픽넷
- 파일명 패턴: `dpick-education-tax-credit-{incomeTaxCredit}.png`
- 공유 문구: 교육비 {totalPaid}원 → 세액공제 {incomeTaxCredit}원, 절세 합계 {totalSaving}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/year-end-refund` 연말정산 환급액 계산기 — 교육비 세액공제와 연말정산 환급액 함께 확인
- `/calc/salary` 연봉 실수령액 계산기 — 총급여와 소득세 부담 수준 확인
- `/calc/card` 연말정산 카드 공제 계산기 — 소득공제와 세액공제 합산 절세 점검
- `/calc/medical-bill` 병원비 본인부담금·실손보험 계산기 — 의료비 지출과 실손보상 확인
- `/calc/deposit` 예·적금 이자 계산기 — 이자소득세 15.4%와 세액공제 효과 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `EDU-LAW-59-4` | 법제처 국가법령정보센터 | 소득세법 제59조의4(특별세액공제) 제3항 교육비 | 시행 2027.1.1. [법률 제22151호, 2026.12.22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005904000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 19229 |
| `EDU-DEC-118-6` | 법제처 국가법령정보센터 | 소득세법 시행령 제118조의6(교육비 세액공제) | 시행 2027.1.1. [대통령령 제37050호, 2026.12.31., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011806000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 16044 |
| `EDU-AMEND-22151` | 법제처 국가법령정보센터 (개정문) | 소득세법 일부개정법률 [법률 제22151호, 2026.12.22.] 개정문·부칙 제22조 | 시행 2027.1.1. | https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=292829 | 200 | 60133 |
| `EDU-NTS-239024` | 국세청 | 교육비 세액공제 안내 | 확인 2027-01-03 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=239024 | 200 | 156194 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 취학 전 예능 학원의 범위** — 법률 제22151호 §59조의4③1호라목은 2027.1.1. 지급분부터 예능을 교습하는 학원으로 한정 — 범위를 정하는 개정 시행령이 2027-01-03 현재 확인되지 않음(현행 시행령 §118조의6⑧ 예능분야 정의 참고) (영향: preschoolGeneralAcademy 구분, F1_preschool, 후속: 개정 시행령 공포 시 예능 학원 범위·문구 반영)
- **산출세액 한도·세액공제 신청** — 세액공제는 종합소득산출세액을 한도로 하고 근로소득자가 신청한 경우 적용(§59조의4⑥) — 계산기는 한도 반영 전 공제액 표시 (영향: F6_credit, 후속: 실제 연말정산은 회사·홈택스에서 산출세액과 함께 확인 안내)
- **항목별 세부 한도** — 교복 50만 원·현장체험 30만 원·급식비 등 시행령 §118조의6 항목별 한도는 입력 금액에 반영된 것으로 가정 (영향: schoolTotal 입력, 후속: 입력 도움말·본문 유지, 필요 시 항목별 입력 분리 검토)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=92, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 29종 + 스테이징 신규 팩 → 반영 시 카드 추가)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. 연금소득세는 §129 원천징수세율·§55 세율표 교체 시, 고향사랑기부금은 2027년 세액공제용 권역 시행령 공포 시, 교육비는 취학 전 예능 학원 범위 시행령 공포 시 본문·상수 갱신 필요
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 전화번호 0 · 주민번호 0
- 최종 검사 시각: 2027-01-03 06:36 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack11-20270103.json`
- `data/dpick-calc-omni-pack11-20270103.md`
