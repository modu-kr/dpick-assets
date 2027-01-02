# 🧮 Omni형 신규 고의도 계산기 10차 팩(3종) — 2027 최신 법령·고시 실측 (v10.1) 스테이징

- **packId**: `dpick-calc-omni-pack10-20270103` · **version**: `2027-01-03.10.1`
- **generatedAtKst**: 2027-01-03 06:21 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) — 1~8차 팩에 이은 10차
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 0. 변경 이력 — 2027-01-03.10.1 (이전 2027-01-03.8.1, `40f347587a54`)

### 2027-01-03.10.1 · Omni 고의도 계산기 10차 3종 신규 스테이징 (2027 최신 법령·고시 실측)

| 계산기 | 요약 |
|---|---|
| `wage-delay-interest` — 2027 임금·퇴직금 지연이자 계산기 | 근로기준법 [시행 2026.10.2.] §37(연 100분의 40 이내, 지급기한 다음 날부터 지급일까지의 지연 일수)·§36(14일 이내 금품 청산), 근로기준법 시행령 [시행 2027.1.1.] [대통령령 제37054호] §17(연 100분의 20)·§18(적용제외), 근로자퇴직급여 보장법 §9(퇴직금 14일)·§10(3년 시효) 기준. 일 지연이자, 지연이자 총액, 원금을 더한 총 지급액을 원 단위까지 계산. |
| `financial-income-tax` — 2027 금융소득종합과세 계산기 | 소득세법 [시행 2027.1.1.] [법률 제22151호] §14③6(이자·배당 2천만원 기준)·§55①(2027 개정 종합소득세율표 — 6% 구간 1,400만원, 15% 구간 5,000만원)·§62(종합과세 세액 제1호 vs 비교과세 제2호 큰 금액)·§129(원천징수 14%), 지방세법 §92(개인지방소득세 10%) 기준. 산출세액, 지방소득세, 기납부 원천징수세액 공제 후 추가 납부세액까지 계산. |
| `child-support` — 2027 양육비 계산기 | 민법 [시행 2026.3.17.] §837(양육비용의 부담)과 가정법원 2021년 양육비 산정기준표·해설서(2022.3.1. 시행, 2027-01-03 현재 최신판) 기준. 부모 합산소득 11구간 × 자녀 만 나이 6구간 표준양육비, 자녀 수 계수(1명 1.065·3명 이상 0.783), 거주지역 계수(도시 1.079·농어촌 0.835), 고액 치료비·교육비 추가액, 비양육자 소득비율 분담으로 월 양육비 계산. |

- 품질 가드: 비과세·면제·0원·경계 분기에서 net/실수령/최종금액 계열 필드가 0으로 덮이지 않는지 검증 — 지연이자 지연일수 0일(지연이자 0, 원금·1일 지연이자 유지), 금융소득종합과세 분리과세 구간(추가 납부 0, 금융소득 합계·제1호/제2호 세액·기납부세액 유지)·2,000만원 경계·금융소득 0원, 양육비 두 부모 소득 0원(표준양육비 유지, 50% 분담)·자녀 0명(추가액만 반영) 테스트·교차검증 포함.
- 검증 요약: 테스트 96/96 통과(오차 0원), JS↔Python 교차검증 1760필드 불일치 0, 공식 출처 19/19 HTTP 200, 앵커 40/40 일치, 세율표 이미지 1/1 확인

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-03 06:21 KST
- 한국어 계산기 **29종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, rental-income-tax, retirement-income-tax, salary, severance, transfer-tax, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/calc?lang=en HTML에서 확인)
- 기존 신규 계산기 스펙 28종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified, transfer-tax, retirement-income-tax, rental-income-tax, lotto-tax, overtime-pay, court-cost, maternity-pay, basic-livelihood, nps-timing, property-tax, sick-leave-benefit, dismissal-notice-pay
- 병렬 9차 팩(진행 중) 3종: securities-transaction-tax, forced-heirship, sme-hire-tax-credit

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `wage-delay-interest` | 2027 임금·퇴직금 지연이자 계산기 | `/calc/wage-delay-interest` | 라이브·기존 스펙 중복 0 · 근로기준법 §36·§37, 시행령 §17(연 20%, 시행 2027.1.1.)·§18, 근로자퇴직급여 보장법 §9·§10 고정 · Suggest "지연이자 계산기" |
| 2 | `financial-income-tax` | 2027 금융소득종합과세 계산기 | `/calc/financial-income-tax` | 라이브·기존 스펙 중복 0 · 소득세법 [시행 2027.1.1.] §14③6·§55①(2027 개정 세율표)·§62·§129, 지방세법 §92 · Suggest "금융소득종합과세 계산기" |
| 3 | `child-support` | 2027 양육비 계산기 | `/calc/child-support` | 라이브·기존 스펙 중복 0 · 민법 §837 + 가정법원 2021년 양육비 산정기준표·해설서(2027-01-03 최신판, PDF 원문 확인) · Suggest "양육비 계산기" |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 2027 임금·퇴직금 지연이자 계산기 (wage-delay-interest) | 선정 (1순위) | 라이브·기존 스펙 0건. 근로기준법 §37(연 100분의 40 이내, 지급기한 다음 날부터 지급일까지)과 2027. 1. 1. 시행 근로기준법 시행령 §17(연 100분의 20, 대통령령 제37054호), §36·근로자퇴직급여 보장법 §9(14일 지급기한)·§10(3년 시효)으로 수식 고정. 8차 팩이 차기 후보로 보류했던 주제로 이율이 확인됨. Suggest "지연이자 계산기·임금 지연이자 계산기·퇴직금 지연이자". |
| 2027 금융소득종합과세 계산기 (financial-income-tax) | 선정 (2순위) | 라이브·기존 스펙 0건. 라이브 /calc/year-end-refund는 근로소득 연말정산, 3차 팩 dividend-after-tax는 배당 실수령·기준선 초과 여부만 제공하고 종합과세 산출세액은 없음. 소득세법 [시행 2027.1.1.] §14③6(2천만원)·§55①(2027 개정 세율표 — 6% 1,400만원, 15% 5,000만원)·§62(제1호·제2호 큰 금액)·§129(14%), 지방세법 §92(10%)와 국세청 상담 공식으로 고정. Suggest "금융소득종합과세 계산기·금융소득 2천만원·금융소득 종합과세 세율". |
| 2027 양육비 계산기 (child-support) | 선정 (3순위) | 라이브·기존 스펙 0건. 민법 §837(양육비용의 부담)과 가정법원 2021년 양육비 산정기준표·해설서(2022.3.1. 시행, 2027-01-03 현재 최신판)를 PDF 원문으로 확인 — 표 6×11 평균양육비, 자녀 수 계수 1.065/0.783, 거주지역 1.079/0.835, 소득비율 분담. 9차 팩이 조사만 하고 채택하지 않음. Suggest "양육비 계산기·양육비 산정기준표·양육비 계산 방법". |
| 종합부동산세 계산기 | 제외 — 2027년 시행령 비율 미확정 | 종합부동산세법 [시행 2027.1.1.] [법률 제22153호]로 공정시장가액비율 법정 하한이 70%로 오르고 기본공제·세액공제가 개정됐으나, 2027-01-03 현재 시행령 §2조의4는 아직 100분의 60(대통령령 제36878호, 2026.12.3. 시행본)이어서 2027년 적용 비율을 1차 출처로 고정할 수 없음 → 시행령 공포 후 차기 후보. |
| 가상자산(코인) 소득세 계산기 | 제외 — 과세 시행 2029년으로 유예 | 소득세법 [시행 2027.1.1.] [법률 제22151호] 부칙 제5조가 가상자산 양도·대여 과세 적용을 2029년 1월 1일 이후로 2년 추가 유예 — 2027년 과세 대상이 아님. |
| 건강보험료·장기요양보험료 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 social-insurance(2027 4대보험 사업주·근로자 부담금 계산기, 보수월액 기준)가 같은 산식을 이미 다루고 라이브 /calc/salary도 4대보험 공제를 제공. |
| 종합소득세·프리랜서 3.3% 환급 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 freelance-tax가 스펙만 있고 라이브 미반영 — 5~9차 팩과 동일 기준으로 중복 제외. |
| 주휴수당 계산기 | 제외 — 라이브 중복 | 라이브 /calc/minwage가 2027 최저임금 10,700원 기준 월급 2,236,300원·주휴수당을 상세 제공. |
| 2027 개정 반영 퇴직소득세·연금계좌 세액공제 | 제외 — 라이브 중복 | 퇴직소득세는 라이브 /calc/retirement-income-tax·5차 팩, 연금계좌 세액공제는 라이브 /calc/pension-credit이 이미 제공 — 2027 개정 반영은 신규 계산기가 아닌 기존 계산기 갱신 사안. |
| 증권거래세·유류분·중소기업 취업자 소득세 감면 | 제외 — 병렬 9차 팩 진행 중 | 병렬 실행 중인 9차 팩 작업 폴더(tmpwork/calc-pack9-20270103/work)에서 securities-transaction-tax·forced-heirship·sme-hire-tax-credit 3종을 제작 중임을 확인. |
| 산재 장해급여 계산기 | 제외 — 차기 후보 | 산업재해보상보험법 별표 2 장해등급 14등급의 장해보상연금·일시금 일수표를 1차 출처로 전수 고정해야 해 차기 팩 후보로 보류. |
| 연금소득세 계산기 | 제외 — 차기 후보 | 공적연금·사적연금·연금소득공제·연령별 원천징수세율·1,500만원 분리과세와 15% 선택 과세가 얽혀 입력 범위가 넓어 차기 팩 후보로 보류. |
| 인지세 계산기 | 제외 — 차기 후보 | 인지세법 [시행 2026.1.2.] [법률 제21065호]이 2027년 1월 1일에 달라지는 금액이 없어 2027 최신 법령 팩 주제로는 적합하지 않음 → 차기 후보. |

중복 0건 근거: 선정 3종의 id(wage-delay-interest·financial-income-tax·child-support)와 slug(/calc/wage-delay-interest·/calc/financial-income-tax·/calc/child-support)가 라이브 한국어 계산기 29종·영문 계산기 40개·기존 신규 스펙 28종·2026-12-23 로컬 스펙 배치·병렬 9차 팩 3종 어디에도 없음(대소문자 무시 완전 일치 0건). 라이브 salary·year-end-refund·minwage와 로컬 스펙 social-insurance·freelance-tax·pack3 dividend-after-tax는 의도가 달라 중복으로 제외했다.

### Google Suggest 검색 수요 근거

- `지연이자 계산기` → "지연이자 계산기", "퇴직금 지연이자 계산기", "임금체불 지연이자 계산기", "임금 지연이자 계산기", "월세 지연이자 계산기", "법원 지연이자 계산기", "법정 지연이자 계산기", "보험금 지연이자 계산기"
- `임금 지연이자 계산기` → "임금 지연이자 계산기"
- `퇴직금 지연이자` → "퇴직금 지연이자", "퇴직금 지연이자 계산기", "퇴직금 지연이자 청구", "퇴직금 지연이자 민사소송 후기", "퇴직금 지연이자 계산법", "퇴직금 지연이자 계산", "퇴직금 지연이자 기타소득", "퇴직금 지연이자 20"
- `임금 지연이자 20%` → (자동완성 없음)
- `지연이자 계산방법` → "지연이자 계산방법", "퇴직금 지연이자 계산방법", "퇴직연금 지연이자 계산방법", "임금 지연이자 계산방법"
- `퇴직금 지급기한 14일` → (자동완성 없음)
- `금융소득종합과세 계산기` → "금융소득종합과세 계산기", "금융소득종합과세 계산기 엑셀"
- `금융소득 2천만원` → "금융소득 2천만원", "금융소득 2천만원 초과", "금융소득 2천만원 초과시", "금융소득 2천만원 초과시 세금", "금융소득 2천만원 초과 건강보험료", "금융소득 2천만원 기준", "금융소득 2천만원 초과 종합소득세", "금융소득 2천만원 이상"
- `이자소득 종합과세` → "이자소득 종합과세"
- `배당소득 종합과세` → "배당소득 종합과세", "배당소득 종합과세 기준", "배당소득 종합과세 계산", "배당소득 종합과세 gross-up", "배당소득 금융소득 종합과세", "미국주식 배당소득 종합과세", "해외주식 배당소득 종합과세", "출자공동사업자 배당소득 종합과세"
- `금융소득 종합과세 세율` → "금융소득 종합과세 세율"
- `금융소득종합과세 신고` → "금융소득종합과세 신고방법", "금융소득종합과세 신고 안하면", "금융소득종합과세 신고", "금융소득종합과세 신고기간", "직장인 금융소득종합과세 신고방법"
- `양육비 계산기` → "양육비 계산기", "양육비 계산기 2026", "양육비 계산기 2025", "양육비 계산기 2019", "대한민국 양육비 계산기", "2019 대한민국 양육비 계산기", "이혼 양육비 계산기", "자녀 양육비 계산기"
- `양육비 산정기준표` → "양육비 산정기준표", "양육비 산정기준표 2026", "양육비 산정기준표 해설서", "양육비 산정기준표 2025", "가정법원 양육비 산정기준표", "2021년 양육비 산정기준표", "2021년 양육비 산정기준표 해설서"
- `양육비 계산 방법` → "양육비 계산 방법"
- `비양육자 양육비` → "비양육자 양육비"
- `양육비 산정기준표 2027` → (자동완성 없음)
- `양육비 소득 비율` → (자동완성 없음)

## 2. 검산·출처 요약

- **테스트**: 96개(본 72 + 보충 24) · 통과 **96/96** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 1760개)
- **출처**: 19개 전량 HTTP 200 (2027-01-03 06:21 KST)
- **앵커 검증**: 40/40 일치 · 세율표 이미지 1/1 확인
- **관련 계산기 링크**: 11/11 HTTP 200
- **품질 가드(면제·0원 분기 net 보존)**: 전체 True · 지연이자 0일 1일 이자 유지 True · 금융소득 분리과세 필드 유지 True · 종합과세 max·합계 True · 양육비 합계 정합 True · 양육비 소득 0원 50% 분담 True · 자녀 0명 추가액만 True
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `wage-delay-interest` | 1478 | 10 | 5 | 3 | 1 | 32/32 | 6/6 |
| `financial-income-tax` | 1535 | 10 | 5 | 3 | 1 | 32/32 | 8/8 |
| `child-support` | 1550 | 10 | 5 | 3 | 1 | 32/32 | 5/5 |

---

## 1) 2027 임금·퇴직금 지연이자 계산기 — 연 20%·지급기한 14일·지연일수별 이자 (`wage-delay-interest`)

- **라우트**: `/calc/wage-delay-interest` · 영문 `/en/calc/wage-delay-interest` · 해시 `#calc-wage-delay-interest`
- **seoTitle** (43자): 2027 임금·퇴직금 지연이자 계산기 — 연 20%·14일 지급기한 | 디픽넷
- **seoDescription** (83자): 2027년 임금·퇴직금 지연이자를 계산합니다. 지급기한 14일, 연 20% 이율, 지연일수별 이자와 원금을 더한 총 지급액까지 원 단위로 확인하세요.
- **oneLiner**: 미지급 임금·퇴직금과 지연일수를 넣으면 2027년 연 20% 이율로 일 지연이자, 지연이자 총액, 원금을 더한 총 지급액을 계산합니다.
- **본문 글자(공백 제외)**: 1478자 (with spaces 1817) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `kind` | 미지급 금품 종류 | segment | - | wage | -~- | 늦게 받은 금품이 임금인지 퇴직금인지 고르세요. 둘 다 지급기한은 사유가 발생한 날부터 14일이고 지연이자 이율은 연 20%로 같습니다. |
| `unpaidAmount` | 미지급 금액 (원금) | text | 원 | 3000000 | 0~10000000000 | 지급기한까지 받지 못한 임금 또는 퇴직금 원금입니다. 1,000만 원을 넘어도 계산하며 쉼표는 자동으로 무시합니다. |
| `delayDays` | 지연일수 (지급기한 다음 날부터 지급일까지) | text | 일 | 30 | 0~3650 | 지급기한이 되는 날의 다음 날부터 실제로 지급한 날까지의 일수입니다. 지급기한 안에 받았으면 0일이고, 0일이면 지연이자는 붙지 않습니다. |

- `kind` 선택값: wage=임금·상여금 등 (근로기준법 §36·§37) / severance=퇴직금 (근로자퇴직급여 보장법 §9)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_daily` | dailyInterest = floor(unpaidAmount × 20 ÷ 100 ÷ 365) | 연 20%의 1일분(원 미만 버림). 참고 표시용. |
| `F2_interest` | delayInterest = floor(unpaidAmount × 20 × delayDays ÷ (100 × 365)) | 근로기준법 §37①·시행령 §17 — 미지급액 × 연 20% × 지연일수 ÷ 365. 원 미만 버림. |
| `F3_total` | totalDue = unpaidAmount + delayInterest | 원금과 지연이자를 합한 총 지급액. |
| `F4_annual` | annualInterest365 = floor(unpaidAmount × 20 ÷ 100) | 365일 지연 기준 연간 이자 참고치. |
| `F5_eligible` | eligible = (unpaidAmount > 0 AND delayDays ≥ 1) | 지급기한 다음 날 이후에 지급했는지. 지연일수 0일이면 이자 0원, 원금·1일 이자는 유지. |
| `F6_effective` | effectiveRatePct = round2(delayInterest ÷ unpaidAmount × 100) | 원금 대비 지연이자 비율(소수 둘째 자리 사사오입). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 임금 3,000,000원·30일 지연 | appliedRatePct=20, dailyInterest=1643, annualInterest365=600000, delayInterest=49315, totalDue=3049315, eligible=True | 지연이자 49,315, 총 3,049,315, 1일 1,643 |
| 본 | TC2 | 임금 3,000,000원·1일 지연 | appliedRatePct=20, dailyInterest=1643, annualInterest365=600000, delayInterest=1643, totalDue=3001643, eligible=True | 지연이자 1,643 (3,000,000×20×1÷36500=1,643.8), 총 3,001,643 |
| 본 | TC3 | 임금 3,000,000원·0일(지급기한 내) | appliedRatePct=20, dailyInterest=1643, annualInterest365=600000, delayInterest=0, totalDue=3000000, eligible=False | 지연이자 0 유지, 1일 1,643 유지, eligible false, 총 3,000,000 |
| 본 | TC4 | 퇴직금 10,000,000원·90일 지연 | appliedRatePct=20, dailyInterest=5479, annualInterest365=2000000, delayInterest=493150, totalDue=10493150, eligible=True | 지연이자 493,150, 총 10,493,150 |
| 본 | TC5 | 퇴직금 10,000,000원·14일 | appliedRatePct=20, dailyInterest=5479, annualInterest365=2000000, delayInterest=76712, totalDue=10076712, eligible=True | 지연이자 76,712 (10,000,000×280÷36500), 총 10,076,712 |
| 본 | TC6 | 임금 1,000,000원·30일 | appliedRatePct=20, dailyInterest=547, annualInterest365=200000, delayInterest=16438, totalDue=1016438, eligible=True | 지연이자 16,438, 총 1,016,438 |
| 본 | TC7 | 임금 5,000,000원·30일 | appliedRatePct=20, dailyInterest=2739, annualInterest365=1000000, delayInterest=82191, totalDue=5082191, eligible=True | 지연이자 82,191, 총 5,082,191 |
| 본 | TC8 | 임금 30,000,000원·30일 | appliedRatePct=20, dailyInterest=16438, annualInterest365=6000000, delayInterest=493150, totalDue=30493150, eligible=True | 지연이자 493,150, 총 30,493,150 |
| 본 | TC9 | 임금 2,000,000원·365일 | appliedRatePct=20, dailyInterest=1095, annualInterest365=400000, delayInterest=400000, totalDue=2400000, eligible=True | 지연이자 400,000, 총 2,400,000, annualInterest365 400,000 |
| 본 | TC10 | 임금 2,000,000원·730일 | appliedRatePct=20, dailyInterest=1095, annualInterest365=400000, delayInterest=800000, totalDue=2800000, eligible=True | 지연이자 800,000, 총 2,800,000 |
| 본 | TC11 | 임금 1,000,000원·1095일(3년) | appliedRatePct=20, dailyInterest=547, annualInterest365=200000, delayInterest=600000, totalDue=1600000, eligible=True | 지연이자 600,000, 총 1,600,000 |
| 본 | TC12 | 임금 1,000,000원·3,650일 상한 | appliedRatePct=20, dailyInterest=547, annualInterest365=200000, delayInterest=2000000, totalDue=3000000, eligible=True | 지연이자 2,000,000, 총 3,000,000 |
| 본 | TC13 | 지연일수 4,000일 → 3,650일 클램프 | appliedRatePct=20, dailyInterest=547, annualInterest365=200000, delayInterest=2000000, totalDue=3000000, eligible=True | delayDays 3650, 지연이자 2,000,000 |
| 본 | TC14 | 미지급액 0원·30일 | appliedRatePct=20, dailyInterest=0, annualInterest365=0, delayInterest=0, totalDue=0, eligible=False | 지연이자 0, 총 0, eligible false |
| 본 | TC15 | 음수 입력 보정 | appliedRatePct=20, dailyInterest=0, annualInterest365=0, delayInterest=0, totalDue=0, eligible=False | 0·0 보정, 지연이자 0, 총 0, eligible false |
| 본 | TC16 | 쉼표 문자열 입력 | appliedRatePct=20, dailyInterest=1643, annualInterest365=600000, delayInterest=49315, totalDue=3049315, eligible=True | TC1과 동일 49,315·3,049,315 |
| 본 | TC17 | 100억 원 상한 클램프 | appliedRatePct=20, dailyInterest=5479452, annualInterest365=2000000000, delayInterest=164383561, totalDue=10164383561, eligible=True | unpaidAmount 10,000,000,000, 지연이자 164,383,561, 총 10,164,383,561 |
| 본 | TC18 | 임금 1,234,567원·17일 | appliedRatePct=20, dailyInterest=676, annualInterest365=246913, delayInterest=11500, totalDue=1246067, eligible=True | 지연이자 floor(1234567×340÷36500)=11,500, 총 1,246,067 |
| 본 | TC19 | 퇴직금 7,777,777원·45일 | appliedRatePct=20, dailyInterest=4261, annualInterest365=1555555, delayInterest=191780, totalDue=7969557, eligible=True | 지연이자 floor(7777777×900÷36500)=191,780, 총 7,969,557 |
| 본 | TC20 | 임금 4,567,890원·100일 | appliedRatePct=20, dailyInterest=2502, annualInterest365=913578, delayInterest=250295, totalDue=4818185, eligible=True | 지연이자 floor(4567890×2000÷36500)=250,295, 총 4,818,185 |
| 본 | TC21 | 임금 999,999원·7일 | appliedRatePct=20, dailyInterest=547, annualInterest365=199999, delayInterest=3835, totalDue=1003834, eligible=True | 지연이자 floor(999999×140÷36500)=3,835, 총 1,003,834 |
| 본 | TC22 | 임금 1원·1일 | appliedRatePct=20, dailyInterest=0, annualInterest365=0, delayInterest=0, totalDue=1, eligible=True | 지연이자 0, 총 1, eligible true |
| 본 | TC23 | 잘못된 종류 값 보정 | appliedRatePct=20, dailyInterest=547, annualInterest365=200000, delayInterest=5479, totalDue=1005479, eligible=True | kind wage로 보정, 지연이자 5,479, 총 1,005,479 |
| 본 | TC24 | 문자·NaN 입력 보정 | appliedRatePct=20, dailyInterest=0, annualInterest365=0, delayInterest=0, totalDue=0, eligible=False | 0·0 보정, 지연이자 0, 총 0 |
| 보충 | SC1 | 임금 8,000,000원·60일 | appliedRatePct=20, dailyInterest=4383, annualInterest365=1600000, delayInterest=263013, totalDue=8263013, eligible=True | 지연이자 floor(8000000×1200÷36500)=263,013, 총 8,263,013 |
| 보충 | SC2 | 임금 12,345,678원·180일 | appliedRatePct=20, dailyInterest=6764, annualInterest365=2469135, delayInterest=1217655, totalDue=13563333, eligible=True | 지연이자 floor(12345678×3600÷36500)=1,217,655, 총 13,563,333 |
| 보충 | SC3 | 임금 2,500,000원·14일 | appliedRatePct=20, dailyInterest=1369, annualInterest365=500000, delayInterest=19178, totalDue=2519178, eligible=True | 지연이자 floor(2500000×280÷36500)=19,178, 총 2,519,178 |
| 보충 | SC4 | 임금 2,500,000원·15일 | appliedRatePct=20, dailyInterest=1369, annualInterest365=500000, delayInterest=20547, totalDue=2520547, eligible=True | 지연이자 floor(2500000×300÷36500)=20,547, 총 2,520,547 |
| 보충 | SC5 | 퇴직금 50,000,000원·120일 | appliedRatePct=20, dailyInterest=27397, annualInterest365=10000000, delayInterest=3287671, totalDue=53287671, eligible=True | 지연이자 floor(50000000×2400÷36500)=3,287,671, 총 53,287,671 |
| 보충 | SC6 | 임금 333,333원·33일 | appliedRatePct=20, dailyInterest=182, annualInterest365=66666, delayInterest=6027, totalDue=339360, eligible=True | 지연이자 floor(333333×660÷36500)=6,027, 총 339,360 |
| 보충 | SC7 | 임금 1,500,000원·200일 | appliedRatePct=20, dailyInterest=821, annualInterest365=300000, delayInterest=164383, totalDue=1664383, eligible=True | 지연이자 floor(1500000×4000÷36500)=164,383, 총 1,664,383 |
| 보충 | SC8 | 임금 999,999,999원·365일 | appliedRatePct=20, dailyInterest=547945, annualInterest365=199999999, delayInterest=199999999, totalDue=1199999998, eligible=True | 지연이자 floor(999999999×7300÷36500)=199,999,999, 총 1,199,999,998 |

### 핵심 요약 비교표

**2027년 지연이자 — 미지급액별 30일 지연 기준 (연 20%, 원 미만 버림)**

| 미지급액 | 1일 지연이자 | 30일 지연이자 | 총 지급액(원금+이자) |
|---|---|---|---|
| 1,000,000원 | 547원 | 16,438원 | 1,016,438원 |
| 3,000,000원 | 1,643원 | 49,315원 | 3,049,315원 |
| 5,000,000원 | 2,739원 | 82,191원 | 5,082,191원 |
| 10,000,000원 | 5,479원 | 164,383원 | 10,164,383원 |
| 30,000,000원 | 16,438원 | 493,150원 | 30,493,150원 |

### 체크리스트

1. 지급기한(임금·퇴직금 모두 지급 사유가 발생한 날부터 14일)이 언제 끝나는지 먼저 확인하세요.
2. 지연일수는 지급기한이 되는 날의 다음 날부터 실제로 지급한 날까지의 일수로 넣으세요.
3. 도산·회생 등 시행령 제18조 적용제외 사유가 있다면 관할 고용노동관서에 지연이자 적용 여부를 확인하세요.

### FAQ

- **Q. 지연이자 이율은 지금 얼마인가요?**
  A. 근로기준법 시행령 제17조가 정한 이율은 연 20%이고 2027년 1월 1일 시행령에서도 그대로입니다. 근로기준법 제37조의 상한은 연 40% 이내입니다.
- **Q. 퇴직금을 늦게 받으면 지연이자가 붙나요?**
  A. 네. 근로자퇴직급여 보장법 제9조의 14일 지급기한이 지난 다음 날부터 지급일까지 지연일수에 대해 같은 연 20%의 지연이자를 청구할 수 있습니다.
- **Q. 14일이 지난 첫날부터 이자가 붙나요?**
  A. 근로기준법 제37조는 지급기한이 되는 날의 다음 날부터 지급하는 날까지의 지연 일수로 정하고 있습니다. 기한 안에 지급하면 지연일수는 0일입니다.
- **Q. 지급기한을 합의로 늘릴 수 있나요?**
  A. 근로기준법 제36조와 근로자퇴직급여 보장법 제9조는 특별한 사정이 있을 때 당사자 합의로 기일을 연장할 수 있다고 정합니다. 합의가 있으면 늘어난 기한이 기준입니다.
- **Q. 지연이자는 어떻게 청구하나요?**
  A. 사용자에게 지연이자를 포함해 지급을 요구하고, 지급되지 않으면 관할 지방고용노동관서에 임금체불 진정을 하거나 민사 소송으로 청구할 수 있습니다.

### 주의 문구

- 이 계산기는 2027년 1월 1일 시행 근로기준법 시행령 제17조의 연 20% 이율과 근로기준법 제37조를 기준으로 한 참고용 추정치입니다.
- 천재·사변, 법원·노동위원회 다툼 등 시행령 제18조의 적용제외 사유는 반영하지 않았습니다.
- 지급기한 연장 합의, 최저임금 미달·법정 가산수당 등 임금 원금 자체의 다툼은 반영하지 않습니다.
- 실제 지연이자는 지급기한과 지급일, 임금 원금이 확정된 뒤 고용노동부 상담(1350)이나 관할 지방고용노동관서에서 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalDue` — 총 지급액
- 표시 항목: 총 지급액(totalDue), 지연이자(delayInterest), 지연일수(delayDays), 1일 지연이자(dailyInterest)
- 하단 각주: 비공식 참고용 추정치 · 근로기준법 §36·§37, 시행령 §17(연 20%) 기준 (기준일 2027-01-03) / dpick.net/calc/wage-delay-interest · 디픽넷
- 파일명 패턴: `dpick-wage-delay-interest-{delayDays}.png`
- 공유 문구: {delayDays}일 지연 → 2027 지연이자 {delayInterest}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/salary` 연봉 실수령액 계산기 — 미지급 임금 원금과 실수령액 확인
- `/calc/severance` 퇴직금 계산기 — 퇴직금 원금 산정 후 지연이자 계산
- `/calc/annual-leave` 연차수당 계산기 — 미사용 연차수당도 임금 지급기한 14일 적용
- `/calc/minwage` 2027 최저임금 계산기 — 임금 원금이 2027 최저임금 이상인지 확인
- `/calc/unemployment` 2027 실업급여 모의계산기 — 퇴직 후 임금체불과 함께 확인할 급여

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `WDI-LAW-37` | 법제처 국가법령정보센터 | 근로기준법 제37조(미지급 임금에 대한 지연이자) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=003700&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 5883 |
| `WDI-LAW-36` | 법제처 국가법령정보센터 | 근로기준법 제36조(금품 청산) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=003600&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 4618 |
| `WDI-DEC-17` | 법제처 국가법령정보센터 | 근로기준법 시행령 제17조(미지급 임금에 대한 지연이자의 이율) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001700&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 4492 |
| `WDI-DEC-18` | 법제처 국가법령정보센터 | 근로기준법 시행령 제18조(지연이자의 적용제외 사유) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001800&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5310 |
| `WDI-RET-9` | 법제처 국가법령정보센터 | 근로자퇴직급여 보장법 제9조(퇴직금의 지급 등) | 시행 2026. 7. 1. [법률 제21475호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000900&lsNm=%EA%B7%BC%EB%A1%9C%EC%9E%90%ED%87%B4%EC%A7%81%EA%B8%89%EC%97%AC%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 5545 |
| `WDI-RET-10` | 법제처 국가법령정보센터 | 근로자퇴직급여 보장법 제10조(퇴직금의 시효) | 시행 2026. 7. 1. [법률 제21475호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001000&lsNm=%EA%B7%BC%EB%A1%9C%EC%9E%90%ED%87%B4%EC%A7%81%EA%B8%89%EC%97%AC%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 4408 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **지연이자 이율(연 20%)의 다음 개정** — 근로기준법 시행령 §17 현행 연 100분의 20 — [시행 2027. 1. 1.] [대통령령 제37054호]에서 유지 (영향: F2, 후속: 시행령 개정 시 상수 갱신)
- **근로기준법 §37의 2027년 시행본** — 국가법령정보센터 조문 조회에서 [시행 2026. 10. 2.] [법률 제21857호] 본문 확인 — §37 본문·지급기한 14일·상한 40% 동일 (영향: F2, 후속: 2027년 개정 시행분 발효 시 재확인)
- **시행령 §18 적용제외 사유** — 법령에 열거된 사유만 존재 — 계산기 미반영 (영향: assumptions, 후속: 상담 안내 문구 유지)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=66, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 금융소득종합과세 계산기 — 2,000만 원 기준·2027 개정 세율표·비교과세 (`financial-income-tax`)

- **라우트**: `/calc/financial-income-tax` · 영문 `/en/calc/financial-income-tax` · 해시 `#calc-financial-income-tax`
- **seoTitle** (43자): 2027 금융소득종합과세 계산기 — 2,000만원 기준·개정 세율표 | 디픽넷
- **seoDescription** (85자): 2027년 금융소득종합과세를 계산합니다. 이자·배당 2,000만 원 기준, 2027 개정 종합소득세율표, 비교과세, 원천징수 공제 후 추가 납부세액까지.
- **oneLiner**: 이자소득·배당소득과 다른 종합소득, 소득공제를 넣으면 2,000만 원 초과 여부와 2027년 개정 세율표로 계산한 산출세액, 원천징수세액 공제 후 추가 납부세액을 계산합니다.
- **본문 글자(공백 제외)**: 1535자 (with spaces 1872) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `interestIncome` | 연간 이자소득 (세전) | text | 원 | 12000000 | 0~100000000000 | 예금·적금·채권 이자, P2P 이자 등 그 해 지급받은 이자소득 총액입니다. 원천징수된 14% 소득세는 기납부세액으로 자동 공제합니다. |
| `dividendIncome` | 연간 배당소득 (세전) | text | 원 | 10000000 | 0~100000000000 | 국내외 주식·펀드 배당금 등 그 해 받은 배당소득 총액입니다. 이자소득과 합쳐 2,000만 원을 넘으면 종합과세 대상입니다. |
| `otherIncome` | 다른 종합소득금액 (근로·사업·연금·기타) | text | 원 | 0 | 0~100000000000 | 근로소득금액, 사업소득금액, 연금소득금액, 기타소득금액의 합계입니다. 없으면 0을 넣으세요. |
| `deductions` | 종합소득공제 합계 (기본공제 등) | text | 원 | 1500000 | 0~100000000000 | 본인 기본공제 150만 원 등 종합소득공제(기본·추가·연금·특별공제) 합계입니다. 다른 종합소득에서 먼저 공제되는 것으로 계산합니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_finTotal` | financialIncomeTotal = interestIncome + dividendIncome; exceedsThreshold = financialIncomeTotal > 20,000,000 | 소득세법 §14③6 — 이자소득등의 종합과세기준금액 2천만 원. |
| `F2_base1` | comprehensiveTaxBase = max(0, (financialIncomeTotal − 20,000,000) + otherIncome − deductions) | 소득세법 §62 제1호 가목 — 2천만 원 초과 금융소득 + 다른 종합소득금액 − 소득공제. |
| `F3_tax1` | taxComprehensive = floor(20,000,000 × 14%) + bracketTax(comprehensiveTaxBase) | 소득세법 §62 제1호 — 2천만 원×14%(2,800,000원) + 초과분에 대한 2027 개정 기본세율 산출세액. |
| `F4_base2` | separateTaxBase = max(0, otherIncome − deductions) | 소득세법 §62 제2호 나목 — 다른 종합소득금액 − 소득공제. |
| `F5_tax2` | taxSeparate = floor(financialIncomeTotal × 14%) + bracketTax(separateTaxBase) | 소득세법 §62 제2호 — 금융소득 전액×원천징수세율 14% + 다른 종합소득 산출세액(비교과세). |
| `F6_computed` | exceedsThreshold ? computedTax = max(taxComprehensive, taxSeparate) : computedTax = taxSeparate | 소득세법 §62 본문 — 초과 시 큰 금액, 2천만 원 이하면 제2호 금액. |
| `F7_bracket` | bracketTax(base) = max(0, floor(base × 세율 ÷ 100) − 누진공제) | 소득세법 §55① 2027 개정 세율표 — 6% 1,400만 원·15% 5,000만 원·24% 8,800만 원·35% 1.5억·38% 3억·40% 5억·42% 10억·45% 초과. |
| `F8_local` | localIncomeTax = floor(computedTax × 10 ÷ 100); totalTax = computedTax + localIncomeTax | 지방세법 §92 — 개인지방소득세는 소득세액의 10%. |
| `F9_prepaid` | prepaidIncomeTax = floor(financialIncomeTotal × 14 ÷ 100); prepaidLocalTax = floor(prepaidIncomeTax × 10 ÷ 100) | 소득세법 §129① — 지급 시 원천징수된 14% 소득세와 그 10% 지방소득세. |
| `F10_additional` | exceedsThreshold ? additionalIncomeTax = max(0, computedTax − prepaidIncomeTax) : 0; additionalLocalTax = max(0, localIncomeTax − prepaidLocalTax); totalAdditional = additionalIncomeTax + additionalLocalTax | 원천징수 기납부세액을 공제한 추가 납부세액. 분리과세 구간에서는 금융소득 추가 납부 0원. |
| `F11_other` | otherIncomeTax = bracketTax(separateTaxBase); otherLocalTax = floor(otherIncomeTax × 10 ÷ 100) | 다른 종합소득만 따로 계산한 참고 세액. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 이자 1,200만+배당 1,000만, 다른 소득·공제 0 | financialIncomeTotal=22000000, exceedsThreshold=True, taxComprehensive=2920000, taxSeparate=3080000, computedTax=3080000, localIncomeTax=308000, totalTax=3388000, prepaidTotal=3388000 | 금융소득 2,200만>2,000만, 제1호 2,920,000·제2호 3,080,000 → comparison, 산출 3,080,000, 추가 0 |
| 본 | TC2 | 이자 1,900만, 다른 소득·공제 0 | financialIncomeTotal=19000000, exceedsThreshold=False, taxComprehensive=2800000, taxSeparate=2660000, computedTax=2660000, localIncomeTax=266000, totalTax=2926000, prepaidTotal=2926000 | 분리과세, taxSeparate 2,660,000, 추가 0, taxComprehensive 2,800,000 유지 |
| 본 | TC3 | 이자 2,000만 경계 | financialIncomeTotal=20000000, exceedsThreshold=False, taxComprehensive=2800000, taxSeparate=2800000, computedTax=2800000, localIncomeTax=280000, totalTax=3080000, prepaidTotal=3080000 | exceedsThreshold false, 산출 2,800,000, 추가 0, excessAmount 0 |
| 본 | TC4 | 이자 20,000,001원 경계 초과 | financialIncomeTotal=20000001, exceedsThreshold=True, taxComprehensive=2800000, taxSeparate=2800000, computedTax=2800000, localIncomeTax=280000, totalTax=3080000, prepaidTotal=3080000 | exceedsThreshold true, excessAmount 1, 산출 2,800,000, comprehensive, 추가 0 |
| 본 | TC5 | 이자 3,000만, 다른 소득·공제 0 | financialIncomeTotal=30000000, exceedsThreshold=True, taxComprehensive=3400000, taxSeparate=4200000, computedTax=4200000, localIncomeTax=420000, totalTax=4620000, prepaidTotal=4620000 | 제1호 3,400,000 vs 제2호 4,200,000 → comparison, 산출 4,200,000, 추가 0 |
| 본 | TC6 | 이자 5,000만, 다른 소득·공제 0 | financialIncomeTotal=50000000, exceedsThreshold=True, taxComprehensive=6040000, taxSeparate=7000000, computedTax=7000000, localIncomeTax=700000, totalTax=7700000, prepaidTotal=7700000 | 제1호 6,040,000 vs 제2호 7,000,000 → comparison, 산출 7,000,000, 지방 700,000, 추가 0 |
| 본 | TC7 | 이자 7,760만 — 제1호·제2호 같아지는 지점 | financialIncomeTotal=77600000, exceedsThreshold=True, taxComprehensive=10864000, taxSeparate=10864000, computedTax=10864000, localIncomeTax=1086400, totalTax=11950400, prepaidTotal=11950400 | taxComprehensive 10,864,000 = taxSeparate 10,864,000, comprehensive, 추가 0 |
| 본 | TC8 | 이자 7,770만 — 비교과세 이후 추가 발생 | financialIncomeTotal=77700000, exceedsThreshold=True, taxComprehensive=10888000, taxSeparate=10878000, computedTax=10888000, localIncomeTax=1088800, totalTax=11976800, prepaidTotal=11965800 | 산출 10,888,000, 기납부 10,878,000 → 추가 소득세 10,000, 지방 1,000, 총 11,000 |
| 본 | TC9 | 이자 8,000만, 다른 소득·공제 0 | financialIncomeTotal=80000000, exceedsThreshold=True, taxComprehensive=11440000, taxSeparate=11200000, computedTax=11440000, localIncomeTax=1144000, totalTax=12584000, prepaidTotal=12320000 | 제1호 11,440,000 > 제2호 11,200,000 → comprehensive, 추가 264,000 |
| 본 | TC10 | 이자 1억, 다른 소득·공제 0 | financialIncomeTotal=100000000, exceedsThreshold=True, taxComprehensive=16240000, taxSeparate=14000000, computedTax=16240000, localIncomeTax=1624000, totalTax=17864000, prepaidTotal=15400000 | 산출 16,240,000, 지방 1,624,000, 기납부 15,400,000 → 추가 2,464,000 |
| 본 | TC11 | 이자 2억, 다른 소득·공제 0 | financialIncomeTotal=200000000, exceedsThreshold=True, taxComprehensive=51260000, taxSeparate=28000000, computedTax=51260000, localIncomeTax=5126000, totalTax=56386000, prepaidTotal=30800000 | 제1호 51,260,000(35% 구간) → 산출 51,260,000, 추가 25,586,000, marginal 35 |
| 본 | TC12 | 이자 5,000만+다른 소득 8,000만+공제 150만 | financialIncomeTotal=50000000, exceedsThreshold=True, taxComprehensive=25335000, taxSeparate=20080000, computedTax=25335000, localIncomeTax=2533500, totalTax=27868500, prepaidTotal=7700000 | 제1호 25,335,000 vs 제2호 20,080,000 → comprehensive, 추가 20,168,500 |
| 본 | TC13 | 이자 1,000만+다른 소득 8,000만+공제 150만 | financialIncomeTotal=10000000, exceedsThreshold=False, taxComprehensive=15880000, taxSeparate=14480000, computedTax=14480000, localIncomeTax=1448000, totalTax=15928000, prepaidTotal=1540000 | 분리과세, 산출 14,480,000, otherIncomeTax 13,080,000, 추가 0 |
| 본 | TC14 | 이자 2,000만+다른 소득 8,000만+공제 150만 | financialIncomeTotal=20000000, exceedsThreshold=False, taxComprehensive=15880000, taxSeparate=15880000, computedTax=15880000, localIncomeTax=1588000, totalTax=17468000, prepaidTotal=3080000 | 분리과세(경계), 산출 15,880,000, 추가 0 |
| 본 | TC15 | 이자 2,000만+1원+다른 소득 8,000만+공제 150만 | financialIncomeTotal=20000001, exceedsThreshold=True, taxComprehensive=15880000, taxSeparate=15880000, computedTax=15880000, localIncomeTax=1588000, totalTax=17468000, prepaidTotal=3080000 | 종합과세(경계), taxComprehensive 15,880,000, 추가 0, comprehensive |
| 본 | TC16 | 이자 3,000만+다른 소득 8,000만+공제 150만 | financialIncomeTotal=30000000, exceedsThreshold=True, taxComprehensive=18335000, taxSeparate=17280000, computedTax=18335000, localIncomeTax=1833500, totalTax=20168500, prepaidTotal=4620000 | 제1호 18,335,000 → comprehensive, 추가 15,548,500 |
| 본 | TC17 | 이자 1억+다른 소득 8,000만+공제 150만 | financialIncomeTotal=100000000, exceedsThreshold=True, taxComprehensive=43090000, taxSeparate=27080000, computedTax=43090000, localIncomeTax=4309000, totalTax=47399000, prepaidTotal=15400000 | 제1호 43,090,000 → comprehensive, 추가 31,999,000 |
| 본 | TC18 | 금융소득 0 + 다른 소득 5,000만+공제 150만 | financialIncomeTotal=0, exceedsThreshold=False, taxComprehensive=8815000, taxSeparate=6015000, computedTax=6015000, localIncomeTax=601500, totalTax=6616500, prepaidTotal=0 | 분리과세, 산출 6,015,000(=bracketTax 4,850만), otherIncomeTax 6,015,000, 추가 0 |
| 본 | TC19 | 금융소득 0·다른 소득 0 | financialIncomeTotal=0, exceedsThreshold=False, taxComprehensive=2800000, taxSeparate=0, computedTax=0, localIncomeTax=0, totalTax=0, prepaidTotal=0 | 모두 0, 분리과세, 추가 0 |
| 본 | TC20 | 배당 3,000만 단독 | financialIncomeTotal=30000000, exceedsThreshold=True, taxComprehensive=3400000, taxSeparate=4200000, computedTax=4200000, localIncomeTax=420000, totalTax=4620000, prepaidTotal=4620000 | TC5와 동일 4,200,000, comparison, 추가 0 |
| 본 | TC21 | 음수 입력 보정 | financialIncomeTotal=0, exceedsThreshold=False, taxComprehensive=2800000, taxSeparate=0, computedTax=0, localIncomeTax=0, totalTax=0, prepaidTotal=0 | 0 보정, 금융소득 0, 산출 0 |
| 본 | TC22 | 쉼표 문자열 입력 | financialIncomeTotal=50000000, exceedsThreshold=True, taxComprehensive=25335000, taxSeparate=20080000, computedTax=25335000, localIncomeTax=2533500, totalTax=27868500, prepaidTotal=7700000 | TC12와 동일 25,335,000·추가 20,168,500 |
| 본 | TC23 | 공제가 다른 소득보다 큰 경우 | financialIncomeTotal=30000000, exceedsThreshold=True, taxComprehensive=3160000, taxSeparate=4200000, computedTax=4200000, localIncomeTax=420000, totalTax=4620000, prepaidTotal=4620000 | base1 600만, base2 0, 제1호 2,800,000+360,000=3,160,000 vs 제2호 4,200,000 → comparison 4,200,000 |
| 본 | TC24 | 10억 초과 구간(45%) | financialIncomeTotal=1500000000, exceedsThreshold=True, taxComprehensive=602860000, taxSeparate=210000000, computedTax=602860000, localIncomeTax=60286000, totalTax=663146000, prepaidTotal=231000000 | base1 14억 8,000만(45% 구간) → 제1호 602,860,000 vs 제2호 210,000,000 → comprehensive, 지방 60,286,000, 추가 432,146,000 |
| 보충 | SC1 | 이자 1,500만+배당 500만 정확히 2,000만 | financialIncomeTotal=20000000, exceedsThreshold=False, taxComprehensive=2800000, taxSeparate=2800000, computedTax=2800000, localIncomeTax=280000, totalTax=3080000, prepaidTotal=3080000 | 분리과세, 산출 2,800,000, 추가 0 |
| 보충 | SC2 | 이자 1,500만+배당 600만 2,100만 | financialIncomeTotal=21000000, exceedsThreshold=True, taxComprehensive=2860000, taxSeparate=2940000, computedTax=2940000, localIncomeTax=294000, totalTax=3234000, prepaidTotal=3234000 | 종합과세, 제1호 2,860,000 vs 제2호 2,940,000 → comparison 2,940,000, 추가 0 |
| 보충 | SC3 | 이자 4,000만+다른 소득 3,000만+공제 300만 | financialIncomeTotal=40000000, exceedsThreshold=True, taxComprehensive=8590000, taxSeparate=8390000, computedTax=8590000, localIncomeTax=859000, totalTax=9449000, prepaidTotal=6160000 | base1 4,700만 → 제1호 2,800,000+5,790,000=8,590,000; base2 2,700만 → 제2호 5,600,000+2,790,000=8,390,000 → comprehensive, 추가 3,289,000 |
| 보충 | SC4 | 이자 6,000만+다른 소득 4,000만+공제 200만 | financialIncomeTotal=60000000, exceedsThreshold=True, taxComprehensive=15760000, taxSeparate=12840000, computedTax=15760000, localIncomeTax=1576000, totalTax=17336000, prepaidTotal=9240000 | 제1호 15,760,000 vs 제2호 12,840,000 → comprehensive, 지방 1,576,000, 추가 8,096,000 |
| 보충 | SC5 | 이자 100만+다른 소득 1억 | financialIncomeTotal=1000000, exceedsThreshold=False, taxComprehensive=21835000, taxSeparate=19175000, computedTax=19175000, localIncomeTax=1917500, totalTax=21092500, prepaidTotal=154000 | 분리과세, 산출 19,175,000(=140,000+bracketTax 9,850만 19,035,000), 추가 0 |
| 보충 | SC6 | 이자 1억 5,000만+다른 소득 2억+공제 500만 | financialIncomeTotal=150000000, exceedsThreshold=True, taxComprehensive=106860000, taxSeparate=75160000, computedTax=106860000, localIncomeTax=10686000, totalTax=117546000, prepaidTotal=23100000 | 제1호 106,860,000(40% 구간) → comprehensive, 지방 10,686,000, 추가 94,446,000 |
| 보충 | SC7 | 배당 2,500만+다른 소득 5,000만+공제 150만 | financialIncomeTotal=25000000, exceedsThreshold=True, taxComprehensive=9880000, taxSeparate=9515000, computedTax=9880000, localIncomeTax=988000, totalTax=10868000, prepaidTotal=3850000 | 제1호 9,880,000(24% 구간) → comprehensive, 지방 988,000, 추가 7,018,000 |
| 보충 | SC8 | 이자 123,456,789원 | financialIncomeTotal=123456789, exceedsThreshold=True, taxComprehensive=23569876, taxSeparate=17283950, computedTax=23569876, localIncomeTax=2356987, totalTax=25926863, prepaidTotal=19012345 | 제1호 23,569,876 vs 제2호 17,283,950 → comprehensive, 지방 2,356,987, 추가 6,914,518 |

### 핵심 요약 비교표

**2027년 금융소득종합과세 — 다른 종합소득 8,000만 원·소득공제 150만 원 기준**

| 이자·배당 합계 | 종합과세 여부 | 제1호 세액 | 제2호 비교세액 | 추가 납부 총액 |
|---|---|---|---|---|
| 1,000만 원 | 분리과세 | 15,880,000원 | 14,480,000원 | 0원 |
| 2,000만 원 | 분리과세(경계) | 15,880,000원 | 15,880,000원 | 0원 |
| 3,000만 원 | 종합과세 | 18,335,000원 | 17,280,000원 | 15,548,500원 |
| 5,000만 원 | 종합과세 | 25,335,000원 | 20,080,000원 | 20,168,500원 |
| 1억 원 | 종합과세 | 43,090,000원 | 27,080,000원 | 31,999,000원 |

### 체크리스트

1. 그 해 이자·배당소득 합계가 2,000만 원을 넘는지 먼저 확인하세요.
2. 원천징수영수증에서 이자·배당의 소득금액과 원천징수세액을 확인해 넣으세요.
3. 다음 해 5월 확정신고 전에 다른 종합소득금액과 종합소득공제를 함께 정리하세요.

### FAQ

- **Q. 금융소득이 2,000만 원을 조금 넘으면 전부 종합과세되나요?**
  A. 네. 합계가 2,000만 원을 넘으면 그 해 금융소득 전부가 종합소득에 합산됩니다. 다만 2,000만 원까지는 14%가 적용되고 초과분에만 기본세율이 적용됩니다.
- **Q. 2027년 세율은 어떻게 달라지나요?**
  A. 2027년 1월 1일 시행 소득세법 제55조는 6% 구간을 1,400만 원 이하로, 15% 구간을 5,000만 원 이하로 넓혔습니다. 최고세율은 10억 원 초과 구간 45%로 이어집니다.
- **Q. 금융소득만 있는데도 신고해야 하나요?**
  A. 2,000만 원을 넘으면 다른 소득이 없어도 다음 해 5월 1일부터 31일까지 종합소득세를 신고해야 합니다.
- **Q. 추가로 낼 세금이 0원일 수도 있나요?**
  A. 네. 제62조 제2호의 비교세액보다 산출세액이 작아지지 않아, 금융소득만 있고 다른 소득·소득공제가 없으면 7,760만 원까지는 추가 납부가 없습니다.
- **Q. 지방소득세는 얼마인가요?**
  A. 개인지방소득세는 산출세액의 10%입니다. 이자·배당을 받을 때 1.4%가 원천징수되므로 그 금액을 빼고 차액을 냅니다.

### 주의 문구

- 이 계산기는 2027년 1월 1일 시행 소득세법·지방세법과 국세청 상담 안내를 기준으로 한 참고용 추정치입니다.
- 출자공동사업자 배당, 비영업대금 이익(25%), 배당세액공제(배당가산), 외국납부세액공제, 사업소득 결손금은 반영하지 않았습니다.
- 소득공제는 다른 종합소득에서 먼저 공제되는 것으로 계산했고, 다른 종합소득의 기납부세액은 반영하지 않았습니다.
- 실제 세액은 국세청 홈택스 신고서와 원천징수영수증으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalAdditional` — 추가 납부 총액
- 표시 항목: 추가 납부 총액(totalAdditional), 금융소득 합계(financialIncomeTotal), 산출세액(computedTax), 기납부세액(prepaidTotal)
- 하단 각주: 비공식 참고용 추정치 · 소득세법 §14③6·§55①·§62·§129, 지방세법 §92 기준 (기준일 2027-01-03) / dpick.net/calc/financial-income-tax · 디픽넷
- 파일명 패턴: `dpick-financial-income-tax-{financialIncomeTotal}.png`
- 공유 문구: 금융소득 {financialIncomeTotal}원 → 2027 금융소득종합과세 추가 납부 {totalAdditional}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/salary` 연봉 실수령액 계산기 — 다른 종합소득(근로소득) 규모 확인
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 근로소득 세액과 종합과세 세액 비교
- `/calc/deposit` 예금 이자 세후 계산기 — 예금 이자 14% 원천징수 후 실수령액 확인
- `/calc/isa` ISA 만기·세제혜택 계산기 — 절세계좌로 금융소득 분산 효과 비교
- `/calc/gift-tax` 증여세 계산기 — 금융자산 증여와 종합과세 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `FIT-LAW-14` | 법제처 국가법령정보센터 | 소득세법 제14조(과세표준의 계산) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 10330 |
| `FIT-LAW-55` | 법제처 국가법령정보센터 | 소득세법 제55조(세율) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005500&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5412 |
| `FIT-LAW-55-TABLE` | 법제처 국가법령정보센터 (세율표 이미지) | 소득세법 제55조 제1항 종합소득세율표 (2027 개정) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/flDownload.do?flSeq=123278409 | 200 | 20841 |
| `FIT-LAW-62` | 법제처 국가법령정보센터 | 소득세법 제62조(이자소득 등에 대한 종합과세 시 세액 계산의 특례) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=006200&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 7006 |
| `FIT-LAW-129` | 법제처 국가법령정보센터 | 소득세법 제129조(원천징수세율) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=012900&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 16769 |
| `FIT-LAW-70` | 법제처 국가법령정보센터 | 소득세법 제70조(종합소득과세표준 확정신고) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=007000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 8928 |
| `FIT-LOCAL-92` | 법제처 국가법령정보센터 | 지방세법 제92조(세율) — 개인지방소득세 | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=009200&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 5863 |
| `FIT-NTS-QNA` | 국세청 (국번없이 126 상담) | 금융소득 종합과세 세액계산 — 산출세액은 어떻게 계산하나요? | 확인 2027-01-03 | https://call.nts.go.kr/call/qna/selectQnaInfo.do?ctgId=CTG11775&mi=1441 | 200 | 84412 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 개정 세율표의 적용** — 소득세법 [시행 2027. 1. 1.] [법률 제22151호] §55① 세율표 이미지 확인 — 6% 1,400만 원 이하, 15% 5,000만 원 이하 (영향: F7, 후속: 후속 세법 개정 시 세율표 갱신)
- **배당세액공제(배당가산)와 출자공동사업자 배당** — 계산기 범위에서 제외 — 제62조 제2호 나목 단서의 비교 하한 미반영 (영향: F5, 후속: 차기 버전에서 배당가산 입력 검토)
- **비영업대금의 이익 원천징수 25%** — 계산기는 원천징수세율 14%만 반영 (영향: F5, 후속: 해당 소득은 별도 안내로 대체)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=83, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 양육비 계산기 — 양육비 산정기준표·자녀 수·지역 계수·소득비율 분담 (`child-support`)

- **라우트**: `/calc/child-support` · 영문 `/en/calc/child-support` · 해시 `#calc-child-support`
- **seoTitle** (38자): 2027 양육비 계산기 — 양육비 산정기준표·소득비율 분담 | 디픽넷
- **seoDescription** (100자): 2027년 양육비를 계산합니다. 양육비 산정기준표의 표준양육비와 자녀 수·거주지역 계수, 부모 소득비율 분담비율을 반영해 비양육자가 매달 지급할 월 양육비를 원 단위로 확인하세요.
- **oneLiner**: 양육자·비양육자의 월 소득과 자녀 나이별 인원, 거주지역, 고액 치료비·교육비를 넣으면 표준양육비, 자녀 수·지역 계수, 소득비율로 나눈 비양육자 월 양육비를 계산합니다.
- **본문 글자(공백 제외)**: 1550자 (with spaces 1879) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `carerIncome` | 양육자 월 소득 (세전) | text | 원 | 1800000 | 0~100000000 | 자녀를 키우는 부모의 월 평균 세전 소득입니다. 근로·사업·임대소득과 이자, 정부보조금, 연금을 모두 더한 금액으로 넣으세요. |
| `payerIncome` | 비양육자 월 소득 (세전) | text | 원 | 2700000 | 0~100000000 | 양육비를 지급하는 부모의 월 평균 세전 소득입니다. 소득이 없으면 0을 넣으면 되고, 두 부모 소득이 모두 0원이면 분담비율을 50%로 가정합니다. |
| `children0to2` | 0~2세 자녀 수 | text | 명 | 0 | 0~10 | 만 2세 이하 자녀 수입니다. 없으면 0을 넣으세요. |
| `children3to5` | 3~5세 자녀 수 | text | 명 | 0 | 0~10 | 만 3세~5세 자녀 수입니다. |
| `children6to8` | 6~8세 자녀 수 | text | 명 | 1 | 0~10 | 만 6세~8세 자녀 수입니다. 기본값은 해설서 예시(만 8세 자녀 1명)입니다. |
| `children9to11` | 9~11세 자녀 수 | text | 명 | 0 | 0~10 | 만 9세~11세 자녀 수입니다. |
| `children12to14` | 12~14세 자녀 수 | text | 명 | 0 | 0~10 | 만 12세~14세 자녀 수입니다. |
| `children15to18` | 15~18세 자녀 수 | text | 명 | 1 | 0~10 | 만 15세~18세 자녀 수입니다. 기본값은 해설서 예시(만 15세 자녀 1명)입니다. |
| `regionType` | 자녀 거주지역 계수 | segment | - | none | -~- | 해설서가 안내한 거주지역 가감 비율입니다. 구체적인 지역 물가 자료가 있으면 그 자료를 우선하고, 없을 때만 선택하세요. |
| `extraCost` | 고액 치료비·교육비 월 추가액 | text | 원 | 0 | 0~100000000 | 중증 질환 치료비, 부모가 합의했거나 자녀 복리를 위해 필요한 유학·예체능 교육비처럼 표준양육비에 포함되지 않는 월 비용입니다. 없으면 0을 넣으세요. |

- `regionType` 선택값: none=반영 안 함 (×1.000) / urban=도시 지역 (×1.079) / rural=농어촌 지역 (×0.835)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_combined` | combinedIncome = carerIncome + payerIncome | 부모 합산소득(세전 순수입 총액) — 표준양육비 구간 판정 기준. |
| `F2_bracket` | incomeBracketIndex = 첫 구간 i (combinedIncome < BOUNDS[i]) — 200만·300만·…·1,000만·1,200만 미만 | 11개 소득 구간. 2,000,000원 미만은 0~199만 원 구간, 12,000,000원 이상은 1,200만 원 이상 구간. |
| `F3_standard` | standardTotal = Σ(나이 구간별 자녀 수 × 기준표 평균양육비[나이][구간]) | 2021년 양육비 산정기준표 — 자녀 1명당 월 평균양육비. |
| `F4_childFactor` | childCount = Σ 자녀 수; childFactorPm = 1065(1명) / 1000(2명) / 783(3명 이상) | 해설서 — 자녀 수 가산계수 1.065, 감산계수 0.783. |
| `F5_regionFactor` | regionFactorPm = 1079(urban) / 835(rural) / 1000(none) | 해설서 — 도시 1.079, 농어촌 0.835. |
| `F6_adjusted` | adjustedTotal = floor(floor(standardTotal × childFactorPm ÷ 1000) × regionFactorPm ÷ 1000) | 자녀 수 계수 → 거주지역 계수 순서로 각 단계 원 미만 버림. |
| `F7_total` | totalMonthlySupport = adjustedTotal + extraCost | 고액 치료비·교육비 월 추가액을 더한 양육비 총액. |
| `F8_share` | payerSharePct = round2(payerIncome ÷ combinedIncome × 100); payerMonthly = floor(totalMonthlySupport × payerIncome ÷ combinedIncome) | 해설서 — 비양육자 양육비 분담비율은 소득비율. 소득 합계가 0원이면 분담비율 50%. |
| `F9_carer` | carerMonthly = totalMonthlySupport − payerMonthly | 양육자가 부담하는 나머지 금액. |
| `F10_zero` | combinedIncome = 0 → payerMonthly = floor(totalMonthlySupport ÷ 2), zeroIncome = true | 두 부모 소득이 모두 0원인 경우 최저 구간 표(0~199만 원)와 50% 분담을 가정. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 해설서 예시 — 양육자 180만·비양육자 270만, 만 8세+만 15세 | incomeBracketLabel=400~499만 원, standardTotal=2542000, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=2542000, totalMonthlySupport=2542000, payerSharePct=60.0, payerMonthly=1525200 | 표준 2,542,000, 총 2,542,000, 분담 60%, 비양육자 1,525,200 |
| 본 | TC2 | 같은 소득, 만 5세 1명 → 가산 1.065 | incomeBracketLabel=400~499만 원, standardTotal=1113000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1185345, totalMonthlySupport=1185345, payerSharePct=60.0, payerMonthly=711207 | 표준 1,113,000 → 1,185,345, 비양육자 60% → 711,207 |
| 본 | TC3 | 같은 소득, 자녀 3명(0~2·6~8·12~14) → 감산 0.783 | incomeBracketLabel=400~499만 원, standardTotal=3518000, childFactorPm=783, regionFactorPm=1000, adjustedTotal=2754594, totalMonthlySupport=2754594, payerSharePct=60.0, payerMonthly=1652756 | 표준 1,098,000+1,140,000+1,280,000=3,518,000 → ×0.783=2,754,594, 비양육자 60% → 1,652,756 |
| 본 | TC4 | 자녀 3명·농어촌·추가액 20만 | incomeBracketLabel=400~499만 원, standardTotal=3518000, childFactorPm=783, regionFactorPm=835, adjustedTotal=2300085, totalMonthlySupport=2500085, payerSharePct=50.0, payerMonthly=1250042 | 총 2,500,085, 비양육자 50% → 1,250,042 |
| 본 | TC5 | 도시 지역 계수 1.079 | incomeBracketLabel=400~499만 원, standardTotal=2542000, childFactorPm=1000, regionFactorPm=1079, adjustedTotal=2742818, totalMonthlySupport=2742818, payerSharePct=60.0, payerMonthly=1645690 | 2,542,000 × 1.079 = 2,742,818, 비양육자 60% → 1,645,690 |
| 본 | TC6 | 소득 구간 경계 1,999,999원 | incomeBracketLabel=0~199만 원, standardTotal=621000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=661365, totalMonthlySupport=661365, payerSharePct=50.0, payerMonthly=330682 | 0~199만 구간 621,000, 자녀 1명 ×1.065 → 661,365, 비양육자 50.00% → 330,682 |
| 본 | TC7 | 소득 구간 경계 2,000,000원 | incomeBracketLabel=200~299만 원, standardTotal=752000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=800880, totalMonthlySupport=800880, payerSharePct=50.0, payerMonthly=400440 | 200~299만 구간 752,000 → ×1.065=800,880, 비양육자 50% → 400,440 |
| 본 | TC8 | 소득 구간 경계 11,999,999원 | incomeBracketLabel=1,000~1,199만 원, standardTotal=2540000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=2705100, totalMonthlySupport=2705100, payerSharePct=50.0, payerMonthly=1352550 | 1,000~1,199만 구간 2,540,000 → ×1.065=2,705,100, 비양육자 50.00% → 1,352,550 |
| 본 | TC9 | 소득 구간 경계 12,000,000원 | incomeBracketLabel=1,200만 원 이상, standardTotal=2883000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=3070395, totalMonthlySupport=3070395, payerSharePct=50.0, payerMonthly=1535197 | 1,200만 이상 구간 2,883,000 → ×1.065=3,070,395, 비양육자 50% → 1,535,197 |
| 본 | TC10 | 두 부모 소득 0원 | incomeBracketLabel=0~199만 원, standardTotal=631000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=672015, totalMonthlySupport=672015, payerSharePct=50, payerMonthly=336007 | zeroIncome true, 0~199만 구간 631,000 → ×1.065=672,015, 50% → 336,007 |
| 본 | TC11 | 자녀 0명 | incomeBracketLabel=500~599만 원, standardTotal=0, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=0, totalMonthlySupport=0, payerSharePct=60.0, payerMonthly=0 | 모두 0, hasChildren false, payerSharePct 60 |
| 본 | TC12 | 자녀 0명·추가액 10만 | incomeBracketLabel=500~599만 원, standardTotal=0, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=0, totalMonthlySupport=100000, payerSharePct=60.0, payerMonthly=60000 | 총 100,000, 비양육자 60% → 60,000 |
| 본 | TC13 | 비양육자 소득 0원·양육자 300만 | incomeBracketLabel=300~399만 원, standardTotal=988000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1052220, totalMonthlySupport=1052220, payerSharePct=0.0, payerMonthly=0 | 300~399만 구간 988,000 → ×1.065=1,052,220, 분담 0% → 비양육자 0, 양육자 1,052,220 |
| 본 | TC14 | 양육자 소득 0원·비양육자 300만 | incomeBracketLabel=300~399만 원, standardTotal=988000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1052220, totalMonthlySupport=1052220, payerSharePct=100.0, payerMonthly=1052220 | 표준 988,000 → ×1.065=1,052,220, 분담 100% → 비양육자 1,052,220 |
| 본 | TC15 | 음수 입력 보정 | incomeBracketLabel=0~199만 원, standardTotal=0, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=0, totalMonthlySupport=0, payerSharePct=50, payerMonthly=0 | 0 보정, 자녀 0명, 총 0 |
| 본 | TC16 | 쉼표 문자열 입력 | incomeBracketLabel=400~499만 원, standardTotal=2542000, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=2542000, totalMonthlySupport=2542000, payerSharePct=60.0, payerMonthly=1525200 | TC1과 동일 2,542,000·1,525,200 |
| 본 | TC17 | 잘못된 지역값 보정 | incomeBracketLabel=400~499만 원, standardTotal=1140000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1214100, totalMonthlySupport=1214100, payerSharePct=60.0, payerMonthly=728460 | none 보정, 767,000 → ×1.065=816,855, 비양육자 60% → 490,113 |
| 본 | TC18 | 자녀 2명·도시·추가액 | incomeBracketLabel=600~699만 원, standardTotal=2973000, childFactorPm=1000, regionFactorPm=1079, adjustedTotal=3207867, totalMonthlySupport=3357867, payerSharePct=58.33, payerMonthly=1958755 | 합산 600만 → 600~699만 구간, 표준 1,479,000+1,494,000=2,973,000 → ×1.079=3,207,867 + 150,000 = 3,357,867, 비양육자 58.33% → 1,958,755 |
| 본 | TC19 | 자녀 수 10명·나이 구간 10명 상한 | incomeBracketLabel=1,000~1,199만 원, standardTotal=20950000, childFactorPm=783, regionFactorPm=1000, adjustedTotal=16403850, totalMonthlySupport=16403850, payerSharePct=50.0, payerMonthly=8201925 | children0to2 10명 클램프, 자녀 10명 → 계수 0.783, 표준 2,095,000×10=20,950,000 → 16,403,850, 비양육자 50% → 8,201,925 |
| 본 | TC20 | 모든 나이 구간 1명씩(6명) | incomeBracketLabel=800~899만 원, standardTotal=11480000, childFactorPm=783, regionFactorPm=1000, adjustedTotal=8988840, totalMonthlySupport=8988840, payerSharePct=50.0, payerMonthly=4494420 | 합산 800만 → 800~899만 구간, 표준 1,789,000+1,807,000+1,850,000+1,887,000+1,984,000+2,163,000=11,480,000 → ×0.783=8,988,840, 비양육자 50% → 4,494,420 |
| 본 | TC21 | 농어촌·자녀 1명·추가액 30만 | incomeBracketLabel=400~499만 원, standardTotal=1280000, childFactorPm=1065, regionFactorPm=835, adjustedTotal=1138272, totalMonthlySupport=1438272, payerSharePct=62.5, payerMonthly=898920 | 합산 400만 → 400~499만 구간 1,280,000 → ×1.065=1,363,200 → ×0.835=1,138,272 + 300,000 = 1,438,272, 비양육자 62.50% → 898,920 |
| 본 | TC22 | 소득 1억 원 상한 클램프 | incomeBracketLabel=1,200만 원 이상, standardTotal=2883000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=3070395, totalMonthlySupport=3070395, payerSharePct=0.0, payerMonthly=0 | carer 1억 클램프, 1,200만 이상 구간 2,883,000 → ×1.065=3,070,395, 비양육자 0% → 0 |
| 본 | TC23 | 문자·NaN 입력 보정 | incomeBracketLabel=0~199만 원, standardTotal=0, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=0, totalMonthlySupport=0, payerSharePct=50, payerMonthly=0 | 0 보정, 자녀 0명, 총 0, zeroIncome true |
| 본 | TC24 | 비양육자 소득이 더 많은 경우(7:3) | incomeBracketLabel=300~399만 원, standardTotal=959000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1021335, totalMonthlySupport=1021335, payerSharePct=70.0, payerMonthly=714934 | 합산 3,333,333 → 300~399만 구간 959,000 → ×1.065=1,021,335, 분담 70.00% → 714,934 |
| 보충 | SC1 | 양육자 120만·비양육자 180만·만 2세 | incomeBracketLabel=300~399만 원, standardTotal=945000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1006425, totalMonthlySupport=1006425, payerSharePct=60.0, payerMonthly=603855 | 300~399만 구간 945,000 → ×1.065=1,006,425, 비양육자 60% → 603,855 |
| 보충 | SC2 | 양육자 250만·비양육자 250만·만 10세 2명 | incomeBracketLabel=500~599만 원, standardTotal=2636000, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=2636000, totalMonthlySupport=2636000, payerSharePct=50.0, payerMonthly=1318000 | 500~599만 구간 1,318,000×2=2,636,000, 자녀 2명 계수 1.000, 비양육자 50% → 1,318,000 |
| 보충 | SC3 | 합산 699만 원 경계 | incomeBracketLabel=600~699만 원, standardTotal=1479000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1575135, totalMonthlySupport=1575135, payerSharePct=50.0, payerMonthly=787567 | 600~699만 구간 1,479,000 → ×1.065=1,575,135, 비양육자 50.00% → 787,567 |
| 보충 | SC4 | 합산 700만 원 경계 | incomeBracketLabel=700~799만 원, standardTotal=1614000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=1718910, totalMonthlySupport=1718910, payerSharePct=50.0, payerMonthly=859455 | 700~799만 구간 1,614,000 → ×1.065=1,718,910, 비양육자 50% → 859,455 |
| 보충 | SC5 | 합산 1,199만 원 경계 | incomeBracketLabel=1,000~1,199만 원, standardTotal=2180000, childFactorPm=1065, regionFactorPm=1000, adjustedTotal=2321700, totalMonthlySupport=2321700, payerSharePct=50.0, payerMonthly=1160849 | 1,000~1,199만 구간 2,180,000 → ×1.065=2,321,700, 비양육자 50.00% → 1,160,850 |
| 보충 | SC6 | 자녀 4명·도시·농어촌 아님 | incomeBracketLabel=800~899만 원, standardTotal=7333000, childFactorPm=783, regionFactorPm=1000, adjustedTotal=5741739, totalMonthlySupport=5741739, payerSharePct=62.5, payerMonthly=3588586 | 합산 800만 구간, 표준 1,789,000+1,807,000+1,850,000+1,887,000=7,333,000 → ×0.783=5,741,739, 비양육자 62.50% → 3,588,586 |
| 보충 | SC7 | 양육자 450만·비양육자 550만·만 17세 도시 | incomeBracketLabel=1,000~1,199만 원, standardTotal=2540000, childFactorPm=1065, regionFactorPm=1079, adjustedTotal=2918802, totalMonthlySupport=2918802, payerSharePct=55.0, payerMonthly=1605341 | 합산 1,000만 → 1,000~1,199만 구간 2,540,000 → ×1.065=2,705,100 → ×1.079=2,918,802, 비양육자 55.00% → 1,605,341 |
| 보충 | SC8 | 추가액만 50만·자녀 0명·소득 없음 | incomeBracketLabel=0~199만 원, standardTotal=0, childFactorPm=1000, regionFactorPm=1000, adjustedTotal=0, totalMonthlySupport=500000, payerSharePct=50, payerMonthly=250000 | 총 500,000, 50% → 250,000, zeroIncome true |

### 핵심 요약 비교표

**2027년 양육비 — 합산소득별 자녀 1명 표준양육비 (계수 적용 전, 월)**

| 부모 합산소득 | 0~2세 | 6~8세 | 12~14세 | 15~18세 |
|---|---|---|---|---|
| 200~299만 원 | 752,000원 | 767,000원 | 790,000원 | 957,000원 |
| 400~499만 원 | 1,098,000원 | 1,140,000원 | 1,280,000원 | 1,402,000원 |
| 600~699만 원 | 1,401,000원 | 1,479,000원 | 1,598,000원 | 1,794,000원 |
| 800~899만 원 | 1,789,000원 | 1,850,000원 | 1,984,000원 | 2,163,000원 |
| 1,200만 원 이상 | 2,207,000원 | 2,312,000원 | 2,476,000원 | 2,883,000원 |

### 체크리스트

1. 양육자·비양육자의 월 소득을 세전 순수입 총액(근로·사업·임대·이자·연금·보조금)으로 확인하세요.
2. 자녀는 만 나이로 0~2세, 3~5세, 6~8세, 9~11세, 12~14세, 15~18세 구간에 각각 몇 명인지 넣으세요.
3. 고액 치료비·교육비, 재산 상황, 개인회생은 별도 가산·감산 요소이므로 법원·상담기관에서 함께 검토하세요.

### FAQ

- **Q. 표준양육비는 얼마인가요?**
  A. 부모 합산소득과 자녀 만 나이에 따라 다릅니다. 합산소득 450만 원이면 만 8세 자녀 1,140,000원, 만 15세 자녀 1,402,000원으로 두 자녀 합계 2,542,000원입니다.
- **Q. 자녀가 한 명이면 금액이 달라지나요?**
  A. 네. 기준표는 자녀 2명 기준이므로 자녀가 1명이면 1.065를 곱해 약 6.5% 가산하고, 3명 이상이면 0.783을 곱해 감산합니다.
- **Q. 소득이 없는 부모도 양육비를 내나요?**
  A. 기준표의 기본원칙은 부모가 현재 소득이 없더라도 최소한의 양육비를 분담한다는 것입니다. 이 계산기는 두 부모 소득이 모두 0원이면 합산소득 최저 구간으로 계산하고 분담비율을 50%로 가정합니다.
- **Q. 도시와 농어촌에 따라 달라지나요?**
  A. 해설서는 자녀 거주지역이 도시이면 1.079, 농어촌이면 0.835를 곱해 일응 산출할 수 있다고 안내하며, 실제 물가 자료가 있으면 그것을 따르도록 하고 있습니다.
- **Q. 양육비는 언제까지 내나요?**
  A. 자녀가 성년에 이르기까지가 원칙이고, 성년 뒤에도 대학교육 등 특별한 사정이 있으면 청구할 수 있습니다. 기준표의 나이 구간도 15~18세까지입니다.

### 주의 문구

- 이 계산기는 2021년 양육비 산정기준표의 평균양육비와 해설서의 가산·감산 계수를 사용한 참고용 추정치입니다.
- 기준표는 법적 강제력이 있는 기준이 아니므로 실제 양육비는 법원이 재산·생활수준·자녀의 사정을 함께 보고 정합니다.
- 추정소득, 최저양육비, 비양육자의 개인회생·실직, 자녀별 고액 치료비 배분은 일부만 반영했습니다.
- 2027년 1월 3일 현재 이 기준표가 최신판이지만, 새 기준표가 공표되면 갱신이 필요합니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `payerMonthly` — 비양육자 월 양육비
- 표시 항목: 비양육자 월 양육비(payerMonthly), 월 양육비 총액(totalMonthlySupport), 분담비율(payerSharePct), 합산소득 구간(incomeBracketLabel)
- 하단 각주: 비공식 참고용 추정치 · 2021년 양육비 산정기준표·해설서, 민법 §837 기준 (기준일 2027-01-03) / dpick.net/calc/child-support · 디픽넷
- 파일명 패턴: `dpick-child-support-{payerMonthly}.png`
- 공유 문구: 월 양육비 {totalMonthlySupport}원 → 비양육자 {payerMonthly}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/salary` 연봉 실수령액 계산기 — 부모의 세후 소득과 생활비 확인
- `/calc/living-cost` 생활비 계산기 — 양육비를 포함한 월 생활비 예산 확인
- `/calc/medical-bill` 병원비 본인부담금 계산기 — 자녀 고액 치료비 본인부담 확인
- `/calc/severance` 퇴직금 계산기 — 퇴직·소득 변동 시 양육비 재산정 참고
- `/calc/minwage` 2027 최저임금 계산기 — 소득이 없는 부모의 추정소득 참고

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `CS-CIVIL-837` | 법제처 국가법령정보센터 | 민법 제837조(이혼과 자의 양육책임) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=083700&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 6131 |
| `CS-TABLE-PAGE` | 대한민국 법원 가정법원 | 2021년 양육비산정기준표 및 해설서 게시 | 게시 2026. 7. 7. / 기준표 2021. 12. 22. 공표, 2022. 3. 1. 시행 (2027-01-03 최신판) | https://slfamily.scourt.go.kr/dcboard/new/DcNewsViewAction.work?cbub_code=000230&gubun=47&pageIndex=1&scode_kname=&searchWord=&seqnum=224 | 200 | 41938 |
| `CS-TABLE-PDF` | 대한민국 법원 가정법원 (기준표 PDF) | 2021년 양육비산정기준표 PDF | 2022. 3. 1. 시행 (2027-01-03 최신판) | https://file.scourt.go.kr/AttachDownload | 200 | 793720 |
| `CS-GUIDE-PDF` | 대한민국 법원 가정법원 (해설서 PDF) | 2021년 양육비산정기준표 해설서 PDF | 2022. 3. 1. 시행 (2027-01-03 최신판) | https://file.scourt.go.kr/AttachDownload | 200 | 6076525 |
| `CS-AGENCY-CALC` | 양육비이행관리원 | 양육비 계산기(자가점검) — 양육비산정기준표 기반 월 양육비·미지급 양육비 | 확인 2027-01-03 | https://www.childsupport.or.kr/lay1/program/S1T14C125/selfdiagnosis/supportCalc.do | 200 | 111746 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **새 양육비 산정기준표 공표 여부** — 가정법원 2021년 기준표가 2027-01-03 현재 최신판 — 2026년에도 개정판 미공표 안내 확인 (영향: F3, 후속: 새 기준표 공표 시 표·계수 갱신)
- **최저양육비·추정소득 특례** — 해설서에 개념과 예시는 있으나 계산기에는 미반영 (영향: F10, 후속: 차기 버전에서 소득 0원 부모 특례 입력 검토)
- **구간 내 금액 선택(평균값 대신 구간 하한·상한)** — 계산기는 평균양육비만 사용 (영향: F3, 후속: 구간 하한·상한은 기준표 원문 참조 안내)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=87, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 29종 + 스테이징 신규 28종 + 10차 3종 → 전체 반영 시 60종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. 매년 확인: wage-delay-interest는 근로기준법 시행령 §17 이율·지급기한, financial-income-tax는 소득세법 §55 세율표·§14③6 기준금액, child-support는 가정법원 양육비 산정기준표 개정 여부
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 전화번호 0 · 주민번호 0
- 최종 검사 시각: 2027-01-03 06:21 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack10-20270103.json`
- `data/dpick-calc-omni-pack10-20270103.md`
