# 🧮 Omni형 신규 고의도 계산기 6차 팩(3종) — 2027-01-03 P1-1 수정 반영(v6.3) 스테이징

- **packId**: `dpick-calc-omni-pack6-20270102` · **version**: `2027-01-03.6.3`
- **generatedAtKst**: 2027-01-03 05:05 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) — 1~5차 팩에 이은 6차
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 0. 변경 이력 — 2027-01-03.6.3 (이전 2027-01-03.6.2, `7d9f5173959d`)

### 2027-01-03.6.3 · 독립 교차검수 P1-1 수정 — lotto-tax 비과세 시 회차별·첫 회차 실수령액 0원 오류

| FIX | 계산기 | 심각도 | 문제 | 수정 내용 | 이전 → 이후(대표 수치) |
|---|---|---|---|---|---|
| P1-1 | `lotto-tax` | P1 | 비과세(200만 원 이하·0원) 입력에서 perPaymentNet(회차별 실수령액)·firstPaymentNet(첫 회차 실수령액)이 0원으로 반환(netPrize는 정상) | logicJs 비과세 분기에서 first.net = prize; regular.net = prize;로 회차별·첫 회차 실수령액을 당첨금으로 설정. 영향 8케이스(TC9·TC13·TC14·TC15·TC16·TC22·TC23·SC5)의 기대필드 16개(testCases·testResults) 및 MD 테스트 표 발췌 갱신. 표기 소득세법 §84 제2호 통일, 출처 검증일·생성 시각·dateModified 갱신. | TC9 200만 원 회차별·첫 회차 실수령 0 → 2,000,000원 · TC14 5만 원 0 → 50,000원 |

- 검증 요약: 테스트 112/112 통과(오차 0원), JS↔Python 교차검증 2292필드 불일치 0, 공식 출처 39/39 HTTP 200, 앵커 38/38 일치

### 2027-01-03.6.2 · 배포 보류 후 확정 FIX 3건 반영 (2027-01-03 접수)

| FIX | 계산기 | 심각도 | 문제 | 수정 내용 | 이전 → 이후(대표 수치) |
|---|---|---|---|---|---|
| FIX-1 | `court-cost` | 치명 | 2027.1.1.부터 1회 송달료 인상 미반영 — e-Post 5,640원 → 5,940원, e-Post 미적용 5,420원 → 5,720원 | 단가 상수(5,940/5,720)·설명·법령 근거·출처·공식·모든 테스트케이스·기대값과 JS/Python 참조 구현을 전수 갱신. 근거: 의정부지방법원 2026.12.28. 공지(대법원 전국법원소식), 과학기술정보통신부 고시 제2026-92호(등기·선택등기 수수료 2,400원 → 2,700원, 2027.1.1. 시행). | 1회 송달료 5,640원 → 5,940원(미적용 5,420 → 5,720) · 소가 1억·2명 합계 624,200원 → 633,200원 |
| FIX-2 | `lotto-tax` | 치명 | 복권 구입비 1,000원 필요경비 차감 누락, 소득세·개인지방소득세 각각 10원 미만 절사 누락, 3억 원 기준이 당첨금 기준으로 계산됨 | 기타소득금액 = 당첨금 − 구입비 1,000원(소득세법 §37②, 동행복권 FAQ, 연금식은 첫 회차만)으로 변경. 3억 원 초과 30% 구간 기준을 기타소득금액(§129①6가)으로 변경. 소득세는 정확값에서 10원 미만 절사(국고금 관리법 §47①), 개인지방소득세는 원천징수 소득세의 10%에서 다시 10원 미만 절사(지방세기본법 §59). 경계 케이스 추가: 3억 원·3억 1,000원·3억 1,001원·200만 원·200만 1,000원·5만 원 이하·10억 원·1조 원·연금복권 1등/2등·1,999,999원×2회 등. | 10억 총세금 297,000,000 → 296,999,670원(실수령 703,000,000 → 703,000,330원) · 3억 총세금 66,000,000 → 65,999,780원 · 20억 627,000,000 → 626,999,670원 · 연금 1등 총세금 369,600,000 → 369,599,780원 |
| FIX-3 | `overtime-pay` | 경미 | 근로시간 1.005시간이 부동소수점 오차로 1.00시간으로 내림(반올림 누락) | JS·Python 모두 10진 문자열 자릿수 기반 half-up 반올림으로 동일 규칙 적용(1.004 → 1.00, 1.005 → 1.01, 1.015 → 1.02, 2.335 → 2.34, 휴일 8.005 → 8.01). 경계 테스트 TC27·TC28·SC6~SC10 추가. | 1.005시간 → 1.01시간(연장수당 10,700원 시급 16,050 → 16,210원) |

- 검증 요약: 테스트 112/112 통과(오차 0원), JS↔Python 교차검증 2292필드 불일치 0, 공식 출처 39/39 HTTP 200, 앵커 38/38 일치

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-03 04:24 KST
- 한국어 계산기 **29종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, rental-income-tax, retirement-income-tax, salary, severance, transfer-tax, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/en/calc HTML에서 확인)
- 기존 신규 계산기 스펙 19종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified, transfer-tax, retirement-income-tax, rental-income-tax
- 라이브 /calc/minwage는 2027년 최저시급 10,700원 기준 **주휴수당**을 포함하고, 1차 팩 brokerage-fee는 **부동산 중개보수** 계산기이며, 로컬 스펙에 freelance-tax가 있어 세 주제는 중복으로 제외했다.

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `lotto-tax` | 로또 당첨금 세금 계산기 | `/calc/lotto-tax` | 라이브·기존 스펙 중복 0 · 2027 소득세법 §21·§129·§84·지방세법 §103조의13으로 수식 고정 · Suggest "로또 세금 계산기" |
| 2 | `overtime-pay` | 연장·야간·휴일근로수당 계산기 | `/calc/overtime-pay` | 라이브·기존 스펙 중복 0 · 근로기준법 §56·2027 최저임금 고시 10,700원으로 수식 고정 · Suggest "야간수당 계산기" |
| 3 | `court-cost` | 민사소송 인지대·송달료 계산기 | `/calc/court-cost` | 라이브·기존 스펙 중복 0 · 민사소송 등 인지법·재판예규 별표1·송달료 5,940원(2027.1.1.~)으로 수식 고정 · Suggest "소송비용 계산기" |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 로또 당첨금 세금 계산기 (lotto-tax) | 선정 (1순위) | 라이브·기존 스펙 0건. 라이브 /calc/gift-tax(증여세)·/calc/transfer-tax(양도소득세) 등 어느 계산기도 복권 당첨금 세금을 다루지 않음. 소득세법 §21①2·§14③8라목·§129①6·§84 제2호·지방세법 §103조의13①로 고정. 일시금(3억까지 20%·초과분 30%)과 연금식(회차별 22%, 과세최저한은 합계액 기준)을 모두 계산. Suggest "로또 세금 계산기·로또 1등 세금·연금복권 세금". |
| 연장·야간·휴일근로수당 계산기 (overtime-pay) | 선정 (2순위) | 라이브·기존 스펙 0건. 라이브 /calc/minwage는 최저시급·주휴수당, /calc/annual-leave는 연차수당, /calc/severance는 퇴직금으로 의도가 다름. 근로기준법 §56·§11①·§53①, 시행령 §6·§7, 2027년 최저임금 고시(10,700원)와 고용노동부 중복 가산 안내로 고정. Suggest "연장수당 계산기·야간수당 계산기·휴일수당 계산기". |
| 민사소송 인지대·송달료 계산기 (court-cost) | 선정 (3순위) | 라이브·기존 스펙 0건. 민사소송 등 인지법 §2·§3·§7·§9②, 송달료규칙·대법원재판예규 제1950호 별표1, 1회 송달료 5,940원(2027.1.1.~, e-Post 적용), 소액사건심판규칙 §1조의2로 고정. Suggest "소송비용 계산기·인지대 계산기·송달료 인지대 계산기". |
| 주휴수당 계산기 | 제외 — 라이브 중복 | 라이브 /calc/minwage가 "최저시급·주휴수당 계산기"로 2027년 최저시급 기준 주휴수당·주급·월급(209시간)·연봉을 이미 제공. |
| 부동산 중개보수 계산기 | 제외 — 기존 스펙 중복 | 1차 Omni 팩 brokerage-fee(de5f067b)가 이미 "부동산 중개보수 계산기 — 매매·전세·월세 상한요율(복비)"로 스테이징되어 있음. |
| 실업급여·고용보험 계산기 | 제외 — 라이브·스펙 중복 | 실업급여는 라이브 /calc/unemployment, 고용보험료는 로컬 스펙 social-insurance로 이미 다룸. |
| 자동차 취득세·자동차세 계산기 | 제외 — 라이브 중복 | 라이브 /calc/acqtax(주택 취득세)·/calc/cartax(자동차세)가 이미 제공. |
| 전월세 전환율 계산기 | 제외 — 라이브 중복 | 라이브 /calc/rent-conversion이 이미 제공. |
| 프리랜서 3.3% 원천징수·종합소득세 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 freelance-tax가 스펙만 있고 라이브 미반영 — 중복 방지를 위해 제외(5차 팩과 동일 기준). |
| 상속세·증여세 계산기 | 제외 — 라이브·스펙 중복 | 증여세는 라이브 /calc/gift-tax, 상속세는 1차 팩 inheritance-tax. |
| 주택청약 가점 계산기 | 제외 — 라이브 중복 | 라이브 /calc/housing-score가 이미 제공. |
| 육아휴직 급여 계산기 | 제외 — 라이브 중복 | 라이브 /calc/parental-leave(육아휴직 급여·6+6)가 이미 제공. |
| 재산세·종합부동산세 계산기 | 제외 — 공식 수치 미확정 | 5차 팩과 같은 사유 — 2027년 1주택 공정시장가액비율 특례 시행령이 2027-01-02 시점에 확정되지 않음. |
| 건강보험료 지역가입자·정산 계산기 | 제외 — 요율 확정 전 | 2027년 건강보험료율·부과체계 변경 고시를 1차 출처로 확인하지 못함. |
| 상가임대차 월세 5% 상한 계산기 | 제외 — 차기 후보 | 상가건물 임대차보호법의 지역별 환산보증금 기준(시행령)을 표로 고정해야 하는데 거주 지역명 표기 금지 기준과 충돌 — 차기 팩에서 기준 정리 후 검토. |
| 출산전후휴가 급여 계산기 | 제외 — 차기 후보 | 2027년 상한액 고시와 우선지원대상기업 구분을 확인한 뒤 차기 팩 후보로 보류. |
| 연금소득세 계산기 | 제외 — 차기 후보 | 사적연금 1,500만 원 초과 시 종합과세 비교까지 범위가 넓어 차기 팩 후보로 보류. |

중복 0건 근거: 선정 3종의 id(lotto-tax·overtime-pay·court-cost)와 slug(/calc/lotto-tax·/calc/overtime-pay·/calc/court-cost)가 라이브 한국어 계산기 29종·영문 계산기 40개·기존 신규 스펙 19종·2026-12-23 로컬 스펙 배치 어디에도 없음(대소문자 무시 완전 일치 0건). 라이브 /calc/minwage(주휴수당 포함)·pack1 brokerage-fee(부동산 중개보수)·로컬 스펙 freelance-tax는 중복으로 제외했다.

### Google Suggest 검색 수요 근거

- `로또 세금 계산기` → "로또 세금 계산기", "로또 1 등 세금 계산기", "로또 당첨금 세금 계산기"
- `로또 세금` → "로또 세금", "로또 세금 비율", "로또 세금 계산기", "로또 세금 떼는 이유", "로또 세금 얼마", "로또 세금 계산 방법", "로또 세금 몇프로", "로또 세금 공제"
- `로또 1등 세금` → "로또 1등 세금", "로또 1등 세금 떼고", "로또 1등 세금 계산기", "로또 1등 세금 몇 프로", "로또 1등 세금 얼마", "로또 1등 세금 비율", "로또 1등 세금 디시", "로또 1등 당첨금 세금"
- `로또 당첨금 세금` → "로또 당첨금 세금", "로또 당첨금 세금 계산", "로또 당첨금 세금 계산기", "로또 당첨금 세금 제외", "로또 당첨금 세금 은", "로또 당첨금 세금 몇 프로", "로또 당첨금 세금 얼마", "로또 당첨금 세금 비율"
- `연금복권 세금` → "연금복권 세금", "연금복권 세금 떼고", "연금복권 세금 공제", "연금복권 세금 계산기", "연금복권 세금 계산", "연금복권 세금 디시", "연금복권 1등 세금", "연금복권 2등 세금"
- `복권 당첨금 세금` → "복권 당첨금 세금", "복권 당첨금 세금 계산", "복권 1 등 당첨금 세금", "로또 복권 당첨금 세금", "미국 복권 당첨금 세금", "연금 복권 당첨금 세금", "일본 복권 당첨금 세금", "해외 복권 당첨금 세금"
- `연장수당 계산기` → "연장수당 계산기"
- `야간수당 계산기` → "야간수당 계산기", "야간수당 계산기 2025", "야간수당 계산기 엑셀", "야간수당 월급 계산기", "야간수당 포함 계산기", "주휴수당 야간수당 계산기", "알바 야간수당 계산기", "알바 월급 계산기 야간수당"
- `휴일수당 계산기` → "휴일수당 계산기"
- `연장근로수당 계산기` → "연장근로수당 계산기"
- `야간 연장수당` → "야간 연장수당", "쿠팡 야간 연장수당"
- `2027 최저시급` → "2027 최저시급", "2027 최저시급 예상", "2027 최저시급 월급", "2027 최저시급 연봉", "2027 최저시급 인상률", "2027 최저시급 주휴수당 포함", "2027 최저시급 세후", "2027 최저시급 인상"
- `소송비용 계산기` → "소송비용 계산기", "소송비용 확정신청 계산기", "소송비용 이자 계산기", "소송비용 확정 계산기", "소송비용 자동 계산기", "전자소송 소송비용 계산기", "법률구조공단 소송비용 계산기", "변호사보수 소송비용 계산기"
- `인지대 계산기` → "인지대 계산기", "송달료 인지대 계산기", "소송 인지대 계산기"
- `송달료 인지대 계산기` → "송달료 인지대 계산기"
- `민사소송 인지대` → "민사소송 인지대 계산", "민사소송 인지대", "민사소송 인지대 송달료 계산", "민사소송 인지대 송달료"
- `소송 인지대 계산기` → "소송 인지대 계산기"
- `가압류 인지대` → "가압류 인지대", "가압류 인지대 송달료", "가압류 신청 인지대", "가압류 취소 신청 인지대", "부동산 가압류 인지대", "채권 가압류 인지대", "채권 가압류 인지대 송달료"

## 2. 검산·출처 요약

- **테스트**: 112개(본 88 + 보충 24) · 통과 **112/112** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 2292개)
- **출처**: 39개 전량 HTTP 200 (2027-01-03 04:24)
- **앵커 검증**: 38/38 일치
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `lotto-tax` | 1795 | 12 | 5 | 3 | 1 | 38/38 | 14/14 |
| `overtime-pay` | 1436 | 12 | 5 | 3 | 1 | 38/38 | 12/12 |
| `court-cost` | 1615 | 12 | 5 | 3 | 1 | 36/36 | 13/13 |

---

## 1) 2027 로또 당첨금 세금 계산기 — 3억 원 이하 22%·초과분 33%, 실수령액까지 (`lotto-tax`)

- **라우트**: `/calc/lotto-tax` · 영문 `/en/calc/lotto-tax` · 해시 `#calc-lotto-tax`
- **seoTitle** (45자): 2027 로또 세금 계산기 — 3억 이하 22%·초과분 33% 실수령액 | 디픽넷
- **seoDescription** (120자): 2027년 로또·연금복권 당첨금 세금을 계산합니다. 구입비 1,000원 필요경비, 200만 원 이하 비과세, 3억 원까지 22%·초과분 33%, 10원 미만 절사, 지방소득세 포함 실수령액과 연금식 회차별 세금까지.
- **oneLiner**: 당첨금과 지급 방식을 넣으면 복권 구입비 1,000원 필요경비 차감, 200만 원 이하 과세최저한, 3억 원(기타소득금액)까지 20%·초과분 30%의 소득세와 지방소득세 10%를 10원 미만 절사까지 2027년 세법 그대로 계산합니다.
- **본문 글자(공백 제외)**: 1795자 (with spaces 2160) · 문단 12 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `payoutType` | 지급 방식 | segment | - | lump | -~- | 일시금은 당첨금 전액을 한 번에 받고, 연금식은 매월 나눠 받습니다. 연금식은 회차 지급액마다 세율을 적용하고, 구입비 1,000원은 첫 회차에만 공제하며, 200만 원 과세최저한은 지급액 합계로 판단합니다. |
| `prizeAmount` | 당첨금 (일시금은 총액, 연금식은 회차 지급액) | text | 원 | 2000000000 | 0~1000000000000 | 세금을 떼기 전 당첨금입니다. 일시금이면 지급받는 총액, 연금식이면 매월(매회) 지급받는 금액을 입력하세요. 복권 1게임(연금복권 1매) 구입비 1,000원은 필요경비로 자동 공제합니다. |
| `paymentCount` | 총 지급 횟수 (연금식만) | text | 회 | 1 | 1~240 | 연금식일 때만 사용합니다. 20년 매월이면 240회, 10년 매월이면 120회입니다. 일시금은 1회로 계산합니다. |

- `payoutType` 선택값: lump=일시금 (로또 6/45 등) / installment=연금식 (매월 분할, 연금복권 등)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_total` | count = 연금식 ? clamp(paymentCount, 1, 240) : 1; totalPrize = prizeAmount × count | 연금식은 회차 지급액에 지급 횟수를 곱해 세전 합계를 구합니다. |
| `F2_threshold` | thresholdExempt = totalPrize > 0 && totalPrize ≤ 2,000,000 | 소득세법 §84 제2호 — 복권 당첨금 과세최저한. 구입비 공제 전 당첨금 기준, 분할 지급은 지급액 합계액 기준(괄호). |
| `F3_base` | firstBase = max(0, prizeAmount − 1,000); regularBase = prizeAmount (연금식 2회차 이후, count−1회) | 소득세법 §37② 필요경비 — 당첨된 복권 구입비 1,000원을 첫 회차(일시금은 그 지급분)에서만 차감(동행복권 안내). |
| `F4_split` | lowRateBase = min(base, 300,000,000); highRateBase = max(0, base − 300,000,000) | 소득세법 §129①6 가·라 — 3억 원 기준은 구입비를 뺀 기타소득금액. 3억 원 이하분 20%, 초과분 30%. |
| `F5_income` | paymentIncomeTax = floor((lowRateBase×20 + highRateBase×30) ÷ 1,000) × 10; incomeTax = firstIncomeTax + regularIncomeTax × (count − 1) | §129①6 원천징수세율. 정확값에서 10원 미만 절사(국고금 관리법 §47①). 과세최저한 해당 시 0원. |
| `F6_local` | paymentLocalTax = floor(paymentIncomeTax × 10 ÷ 1,000) × 10; localIncomeTax = firstLocalTax + regularLocalTax × (count − 1) | 지방세법 §103조의13① — 원천징수 소득세의 10%를 개인지방소득세로 특별징수하고 다시 10원 미만 절사(지방세기본법 §59). |
| `F7_total_tax` | totalTax = incomeTax + localIncomeTax; netPrize = totalPrize − totalTax; perPayment* = 연금식(count>1)은 2회차 이후 일반 회차, 일시금은 그 지급분; firstPayment* = 첫 회차(일시금은 그 지급분) | 총 세금·실수령액. 연금식 첫 회차는 구입비 공제로 세금이 조금 적습니다. |
| `F8_rate` | topRatePct = 0(비과세) / 20(기타소득금액 3억 이하) / 30(3억 초과); effectiveRatePct = round2(totalTax / totalPrize × 100) | 적용 최고세율과 당첨금 대비 실효세율. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 로또 1등 20억 원 — 구입비 1,000원 차감·3억까지 20%·초과 30%·지방세 10% | totalPrize=2000000000, thresholdExempt=False, perPaymentTax=626999670, perPaymentNet=1373000330, incomeTax=569999700, localIncomeTax=56999970 | 기타소득금액 1,999,999,000원. 소득세 3억×20%=6,000만 + 1,699,999,000×30%=509,999,700 = 569,999,700. 지방소득세 56,999,970 → 총 626,999,670, 실수령 1,373,000,330(실효 31.35%) |
| 본 | TC2 | 1등 10억 원 — 동행복권 FAQ 예시와 일치 | totalPrize=1000000000, thresholdExempt=False, perPaymentTax=296999670, perPaymentNet=703000330, incomeTax=269999700, localIncomeTax=26999970 | 기타소득금액 1,000,000,000−1,000=999,999,000. 소득세 60,000,000+699,999,000×30%=209,999,700 → 269,999,700. 지방 26,999,970 → 총 296,999,670, 실수령 703,000,330 (동행복권 FAQ 296,999,670/703,000,330과 일치) |
| 본 | TC3 | 1등 5억 원 — 초과분 1억 9,999만 9,000원에 30% | totalPrize=500000000, thresholdExempt=False, perPaymentTax=131999670, perPaymentNet=368000330, incomeTax=119999700, localIncomeTax=11999970 | 기타소득금액 499,999,000. 소득세 60,000,000 + 199,999,000×30%=59,999,700 → 119,999,700. 지방 11,999,970 → 총 131,999,670, 실수령 368,000,330 |
| 본 | TC4 | 정확히 3억 원 — 구입비 차감 후 2억 9,999만 9,000원(20%만) | totalPrize=300000000, thresholdExempt=False, perPaymentTax=65999780, perPaymentNet=234000220, incomeTax=59999800, localIncomeTax=5999980 | 기타소득금액 299,999,000 ≤ 3억 → 20%만. 소득세 59,999,800, 지방 5,999,980, 총 65,999,780, 실수령 234,000,220, 최고세율 20 |
| 본 | TC5 | 3억 1원 — 구입비 차감 후 299,999,001원, 여전히 20% 구간 | totalPrize=300000001, thresholdExempt=False, perPaymentTax=65999780, perPaymentNet=234000221, incomeTax=59999800, localIncomeTax=5999980 | 기타소득금액 299,999,001 → 20%: 59,999,800.2 → 10원 절사 59,999,800. 지방 5,999,980 → 총 65,999,780, 실수령 234,000,221, 최고세율 20 |
| 본 | TC6 | 3억 1,000원 — 경계(구입비 차감 후 정확히 3억 원) | totalPrize=300001000, thresholdExempt=False, perPaymentTax=66000000, perPaymentNet=234001000, incomeTax=60000000, localIncomeTax=6000000 | 기타소득금액 300,001,000−1,000=300,000,000 = 3억 → 초과분 없음. 소득세 60,000,000, 지방 6,000,000, 총 66,000,000, 실수령 234,001,000, 최고세율 20, over3eok=false |
| 본 | TC7 | 3억 1,001원 — 30% 구간 첫 진입(초과분 1원) | totalPrize=300001001, thresholdExempt=False, perPaymentTax=66000000, perPaymentNet=234001001, incomeTax=60000000, localIncomeTax=6000000 | 기타소득금액 300,000,001 → 초과분 1원×30%=0.3원, 10원 절사 후 소득세 60,000,000. 지방 6,000,000, 총 66,000,000, 실수령 234,001,001, 최고세율 30, over3eok=true |
| 본 | TC8 | 3억 1,000만 원 — 초과분 9,999,000원에 30% | totalPrize=310000000, thresholdExempt=False, perPaymentTax=69299670, perPaymentNet=240700330, incomeTax=62999700, localIncomeTax=6299970 | 기타소득금액 309,999,000. 소득세 60,000,000 + 9,999,000×30%=2,999,700 → 62,999,700. 지방 6,299,970 → 총 69,299,670, 실수령 240,700,330 |
| 본 | TC9 | 정확히 200만 원 — 과세최저한(이하) 0원 | totalPrize=2000000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=2000000, incomeTax=0, localIncomeTax=0 | §84 제2호 건별 200만 원 이하(구입비 차감 전 당첨금) → 과세 안 함. 소득세·지방세 0, 실수령 200만, thresholdExempt=true |
| 본 | TC10 | 200만 1원 — 경계 초과, 구입비 차감 후 1,999,001원에 20% | totalPrize=2000001, thresholdExempt=False, perPaymentTax=439780, perPaymentNet=1560221, incomeTax=399800, localIncomeTax=39980 | 기타소득금액 1,999,001×20%=399,800.2 → 10원 절사 399,800. 지방 39,980, 총 439,780, 실수령 1,560,221 |
| 본 | TC11 | 200만 1,000원 — 구입비 차감 후 정확히 200만 원 | totalPrize=2001000, thresholdExempt=False, perPaymentTax=440000, perPaymentNet=1561000, incomeTax=400000, localIncomeTax=40000 | 기타소득금액 2,000,000×20%=400,000. 지방 40,000, 총 440,000, 실수령 1,561,000 (200만 원 비과세와 561,000원 차이) |
| 본 | TC12 | 200만 10원 — 소득세 10원 미만 절사 경계 | totalPrize=2000010, thresholdExempt=False, perPaymentTax=439780, perPaymentNet=1560230, incomeTax=399800, localIncomeTax=39980 | 기타소득금액 1,999,010×20%=399,802 → 10원 미만 절사 399,800(절사 없으면 399,802). 지방 39,980 → 총 439,780, 실수령 1,560,230 |
| 본 | TC13 | 3등 150만 원 — 200만 원 이하 비과세 | totalPrize=1500000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=1500000, incomeTax=0, localIncomeTax=0 | 150만 ≤ 200만 → 세금 0, 실수령 150만 |
| 본 | TC14 | 4등 5만 원 — 5만 원 이하 비과세 | totalPrize=50000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=50000, incomeTax=0, localIncomeTax=0 | 5만 ≤ 200만 → 세금 0, 실수령 50,000 |
| 본 | TC15 | 5등 5,000원 — 최소 당첨금 | totalPrize=5000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=5000, incomeTax=0, localIncomeTax=0 | 5,000 ≤ 200만 → 세금 0, thresholdExempt=true |
| 본 | TC16 | 5만 1원 — 옛 기준(5만 원)을 넘어도 200만 원 이하라 비과세 | totalPrize=50001, thresholdExempt=True, perPaymentTax=0, perPaymentNet=50001, incomeTax=0, localIncomeTax=0 | 50,001 ≤ 200만 → 세금 0, 실수령 50,001, thresholdExempt=true |
| 본 | TC17 | 당첨금 0원 — 모든 세액 0 | totalPrize=0, thresholdExempt=False, perPaymentTax=0, perPaymentNet=0, incomeTax=0, localIncomeTax=0 | 당첨금 0 → 과세 없음(thresholdExempt=false), 실효세율 0 |
| 본 | TC18 | 1등 100억 원 — 초과분 96억 9,999만 9,000원에 30% | totalPrize=10000000000, thresholdExempt=False, perPaymentTax=3266999670, perPaymentNet=6733000330, incomeTax=2969999700, localIncomeTax=296999970 | 기타소득금액 9,999,999,000. 소득세 60,000,000 + 9,699,999,000×30%=2,909,999,700 → 2,969,999,700. 지방 296,999,970 → 총 3,266,999,670, 실수령 6,733,000,330 |
| 본 | TC19 | 3억 10원 — 구입비 차감 후 2억 9,999만 9,010원, 10원 절사 | totalPrize=300000010, thresholdExempt=False, perPaymentTax=65999780, perPaymentNet=234000230, incomeTax=59999800, localIncomeTax=5999980 | 기타소득금액 299,999,010×20%=59,999,802 → 10원 절사 59,999,800. 지방 5,999,980 → 총 65,999,780, 실수령 234,000,230 |
| 본 | TC20 | 연금복권 1등 월 700만 원 × 240회 — 첫 회차만 구입비 공제 | totalPrize=1680000000, thresholdExempt=False, perPaymentTax=1540000, perPaymentNet=5460000, incomeTax=335999800, localIncomeTax=33599980 | 첫 회차 (7,000,000−1,000)×20%=1,399,800, 지방 139,980 → 세금 1,539,780·실수령 5,460,220. 2회차~ 7,000,000×20%=1,400,000, 지방 140,000 → 세금 1,540,000·실수령 5,460,000. 합계 소득세 335,999,800, 지방 33,599,980, 총 369,599,780, 실수령 1,310,400,220 (동행복권 FAQ와 일치) |
| 본 | TC21 | 연금복권 2등 월 100만 원 × 120회 — 합계 1억 2,000만으로 과세 | totalPrize=120000000, thresholdExempt=False, perPaymentTax=220000, perPaymentNet=780000, incomeTax=23999800, localIncomeTax=2399980 | §84 제2호 괄호: 분할 지급액 합계 1억 2,000만 > 200만 → 과세. 첫 회차 (1,000,000−1,000)×20%=199,800, 지방 19,980 → 219,780·780,220. 2회차~ 200,000+20,000=220,000·780,000. 합계 소득세 23,999,800, 지방 2,399,980, 총 26,399,780, 실수령 93,600,220 |
| 본 | TC22 | 연금식 월 100만 원 × 1회 — 합계 100만 원 이하 비과세 | totalPrize=1000000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=1000000, incomeTax=0, localIncomeTax=0 | 합계 100만 ≤ 200만 → 과세최저한 0원 |
| 본 | TC23 | 연금식 월 100만 원 × 2회 — 합계 정확히 200만 원(이하) 비과세 | totalPrize=2000000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=1000000, incomeTax=0, localIncomeTax=0 | 합계 200만 = 경계 → 과세 없음. thresholdExempt=true |
| 본 | TC24 | 연금식 월 100만 원 × 3회 — 합계 300만 원으로 과세 | totalPrize=3000000, thresholdExempt=False, perPaymentTax=220000, perPaymentNet=780000, incomeTax=599800, localIncomeTax=59980 | 첫 회차 999,000×20%=199,800·지방 19,980 → 219,780. 2·3회차 각 200,000·20,000 → 220,000. 소득세 599,800, 지방 59,980, 총 659,780, 실수령 2,340,220 |
| 본 | TC25 | 연금식 회차 지급액 4억 원 — 회차 기준 3억 초과분 30% | totalPrize=400000000, thresholdExempt=False, perPaymentTax=98999670, perPaymentNet=301000330, incomeTax=89999700, localIncomeTax=8999970 | 기타소득금액 399,999,000: 60,000,000 + 99,999,000×30%=29,999,700 → 89,999,700. 지방 8,999,970, 총 98,999,670, 실수령 301,000,330, 최고세율 30 |
| 본 | TC26 | 연금식 지급 횟수 0회 — 1회로 보정 | totalPrize=7000000, thresholdExempt=False, perPaymentTax=1539780, perPaymentNet=5460220, incomeTax=1399800, localIncomeTax=139980 | paymentCount 0 → clamp 1. 첫 회차만: 1,539,780, 실수령 5,460,220, totalPrize 700만 |
| 본 | TC27 | 쉼표 문자열·잘못된 구분값 보정 | totalPrize=2000000000, thresholdExempt=False, perPaymentTax=626999670, perPaymentNet=1373000330, incomeTax=569999700, localIncomeTax=56999970 | "2,000,000,000" → 2,000,000,000, payoutType weird → lump, paymentCount → 1. TC1과 동일 |
| 본 | TC28 | 음수·일시금 지급횟수 무시 보정 | totalPrize=0, thresholdExempt=False, perPaymentTax=0, perPaymentNet=0, incomeTax=0, localIncomeTax=0 | 음수 → 0, 일시금이면 횟수 999 무시(1회). 세액 0 |
| 본 | TC29 | 상한 1조 원 — 초과 입력은 1조 원으로 절단 | totalPrize=1000000000000, thresholdExempt=False, perPaymentTax=329966999670, perPaymentNet=670033000330, incomeTax=299969999700, localIncomeTax=29996999970 | prizeAmount 2조 → 1조로 clamp. 기타소득금액 999,999,999,000: 소득세 299,969,999,700, 지방 29,996,999,970, 총 329,966,999,670, 실수령 670,033,000,330 |
| 보충 | SC1 | 30억 원 — 초과분 26억 9,999만 9,000원 | totalPrize=3000000000, thresholdExempt=False, perPaymentTax=956999670, perPaymentNet=2043000330, incomeTax=869999700, localIncomeTax=86999970 | 기타소득금액 2,999,999,000. 소득세 60,000,000 + 2,699,999,000×30%=809,999,700 → 869,999,700. 지방 86,999,970, 총 956,999,670, 실수령 2,043,000,330 |
| 보충 | SC2 | 연금식 월 700만 × 지급 횟수 300 → 상한 240으로 절단 | totalPrize=1680000000, thresholdExempt=False, perPaymentTax=1540000, perPaymentNet=5460000, incomeTax=335999800, localIncomeTax=33599980 | paymentCount 300 → clamp 240. TC20과 동일: 실수령 1,310,400,220 |
| 보충 | SC3 | 연금식 회차 1,999,999원 × 2회 — 합계 3,999,998원 과세 | totalPrize=3999998, thresholdExempt=False, perPaymentTax=439980, perPaymentNet=1560019, incomeTax=799780, localIncomeTax=79960 | 첫 회차 1,998,999×20%=399,799.8 → 399,790, 지방 39,970 → 세금 439,760·실수령 1,560,239. 2회차 1,999,999×20%=399,999.8 → 399,990, 지방 39,990 → 세금 439,980·실수령 1,560,019. 합계 소득세 799,780, 지방 79,960, 총 879,740, 실수령 3,120,258 |
| 보충 | SC4 | 일시금 20억 원과 연금식 회차 20억 원 × 1회는 동일 | totalPrize=2000000000, thresholdExempt=False, perPaymentTax=626999670, perPaymentNet=1373000330, incomeTax=569999700, localIncomeTax=56999970 | 회차 20억: TC1과 동일 총 626,999,670, 실수령 1,373,000,330 |
| 보충 | SC5 | 일시금인데 지급 횟수 120 입력 — 무시하고 1회 | totalPrize=1000000, thresholdExempt=True, perPaymentTax=0, perPaymentNet=1000000, incomeTax=0, localIncomeTax=0 | 일시금은 count=1 → 100만 ≤ 200만 → 비과세 0원(연금식이면 합계 1억 2,000만으로 과세) |
| 보충 | SC6 | 5,000,001원 — 10원 미만 절사 확인 | totalPrize=5000001, thresholdExempt=False, perPaymentTax=1099780, perPaymentNet=3900221, incomeTax=999800, localIncomeTax=99980 | 기타소득금액 4,999,001×20%=999,800.2 → 999,800. 지방 99,980 → 총 1,099,780, 실수령 3,900,221 |
| 보충 | SC7 | 1억 원 — 22% 구간 대표값 | totalPrize=100000000, thresholdExempt=False, perPaymentTax=21999780, perPaymentNet=78000220, incomeTax=19999800, localIncomeTax=1999980 | 기타소득금액 99,999,000×20%=19,999,800. 지방 1,999,980 → 총 21,999,780, 실수령 78,000,220 |
| 보충 | SC8 | 1,000만 원 — 22% 구간 | totalPrize=10000000, thresholdExempt=False, perPaymentTax=2199780, perPaymentNet=7800220, incomeTax=1999800, localIncomeTax=199980 | 기타소득금액 9,999,000×20%=1,999,800. 지방 199,980 → 총 2,199,780, 실수령 7,800,220 |
| 보충 | SC9 | 연금식 회차 3억 1,000원 × 2회 — 첫 회차는 20%, 2회차부터 30% 구간 | totalPrize=600002000, thresholdExempt=False, perPaymentTax=66000330, perPaymentNet=234000670, incomeTax=120000300, localIncomeTax=12000030 | 첫 회차: 300,000,000×20%=60,000,000, 지방 6,000,000 → 세금 66,000,000·실수령 234,001,000. 2회차: 300,001,000 → 초과분 1,000×30%=300, 소득세 60,000,300, 지방 6,000,030 → 세금 66,000,330·실수령 234,000,670. 합계 소득세 120,000,300, 지방 12,000,030, 총 132,000,330, 실수령 468,001,670, 최고세율 30 |

### 핵심 요약 비교표

**당첨금별 세금과 실수령액 비교 (2027년, 구입비 1,000원 공제·10원 절사)**

| 구분 | 4등 5만 원 | 3등 150만 원 | 2억 원 | 3억 원 | 1등 20억 원 |
|---|---|---|---|---|---|
| 과세 여부 | 비과세 | 비과세 | 과세 | 과세(20%) | 과세(20%·초과 30%) |
| 필요경비(구입비) | — | — | 1,000원 | 1,000원 | 1,000원 |
| 소득세 | 0원 | 0원 | 39,999,800원 | 59,999,800원 | 569,999,700원 |
| 지방소득세 | 0원 | 0원 | 3,999,980원 | 5,999,980원 | 56,999,970원 |
| 총 세금 | 0원 | 0원 | 43,999,780원 | 65,999,780원 | 626,999,670원 |
| 실수령액 | 50,000원 | 1,500,000원 | 156,000,220원 | 234,000,220원 | 1,373,000,330원 |

### 체크리스트

1. 당첨금은 세금을 떼기 전 금액으로 입력하세요. 구입비 1,000원은 필요경비로 자동 공제되고, 연금식은 첫 회차에만 공제됩니다.
2. 200만 원 이하(로또 4등·5등)는 세금이 없고, 3억 원은 구입비를 뺀 기타소득금액 기준으로 넘는 부분에만 30%가 붙습니다.
3. 복권 당첨금은 무조건 분리과세라 종합소득세 신고로 합산하거나 환급받을 수 없습니다.

### FAQ

- **Q. 로또 1등 10억 원에 당첨되면 세금과 실수령액은 얼마인가요?**
  A. 구입비 1,000원을 뺀 999,999,000원이 과세 대상입니다. 소득세 269,999,700원과 지방소득세 26,999,970원, 총 296,999,670원을 빼면 실수령액은 703,000,330원입니다.
- **Q. 로또 1등 20억 원이면 실수령액이 얼마인가요?**
  A. 구입비 1,000원을 뺀 1,999,999,000원에 3억 원까지 20%, 남은 1,699,999,000원에 30%를 매겨 총 세금 626,999,670원을 뺀 1,373,000,330원을 받습니다.
- **Q. 3억 원을 넘으면 전부 30%가 붙나요?**
  A. 아닙니다. 구입비 1,000원을 뺀 기타소득금액이 3억 원까지는 20%, 3억 원을 초과하는 부분에만 30%가 적용됩니다. 지방소득세 10%를 더하면 각각 22%와 33%입니다.
- **Q. 4등이나 5등처럼 작은 당첨금도 세금을 떼나요?**
  A. 200만 원 이하인 복권 당첨금은 소득세법 제84조 제2호의 과세최저한에 따라 세금이 0원입니다. 다만 200만 원을 넘으면 구입비 1,000원을 뺀 금액 전체에 20%(지방세 포함 22%)가 부과됩니다.
- **Q. 연금복권처럼 매월 나눠 받으면 세금이 다른가요?**
  A. 세금은 매월 지급액마다 계산합니다. 월 700만 원인 1등은 첫 달 1,539,780원, 2개월째부터 매달 1,540,000원을 떼고 20년 총 세금은 369,599,780원입니다. 과세최저한 200만 원은 지급액 합계로 판단해 월 100만 원인 2등도 과세됩니다.

### 주의 문구

- 이 계산기는 국내 거주자가 복권 및 복권기금법 제2조의 복권(로또 6/45·연금복권 등) 1게임·1매에 당첨되어 받는 당첨금만 계산합니다. 경품·추첨권, 승마투표권 환급금, 슬롯머신 당첨금은 과세최저한과 필요경비가 달라 이 계산기와 다릅니다.
- 당첨된 복권의 구입비 1,000원만 필요경비로 공제합니다. 같은 회차 여러 게임·연금복권 세트(5매 5,000원) 등 구입비가 다른 경우와 종합소득 합산·기본공제·세액공제는 반영하지 않습니다.
- 실제 원천징수세액은 복권 수탁사업자의 원천징수 내역과 국세청 안내로 확인하세요. 연금식은 매월 지급 회차별로 계산합니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `netPrize` — 실수령액 합계 (세후)
- 표시 항목: 실수령액(netPrize), 총 세금 (지방세 포함)(totalTax), 소득세(incomeTax), 지방소득세(localIncomeTax), 실효세율(effectiveRatePct)
- 하단 각주: 비공식 참고용 추정치 · 2027.1.1. 시행 소득세법·지방세법 기준 (기준일 2027-01-03) / dpick.net/calc/lotto-tax · 디픽넷
- 파일명 패턴: `dpick-lotto-tax-{netPrize}.png`
- 공유 문구: 당첨금 {prizeAmount}원 → 세금 {totalTax}원, 실수령 {netPrize}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/gift-tax` 증여세 계산기 — 당첨금을 가족에게 증여하면 증여세는 별도로 계산합니다
- `/calc/deposit` 예·적금 이자 계산기 — 이자·배당 15.4% 세금과 복권 세율을 비교해 보세요
- `/calc/compound` 월배당·복리 시뮬레이터 — 당첨금을 운용할 때 복리 성장을 시뮬레이션
- `/calc/salary` 연봉 실수령액 계산기 — 근로소득 세금과 복권 세금(분리과세)을 비교
- `/calc/isa` ISA 절세 비교 계산기 — 목돈을 절세 계좌에 넣을 때 세금 차이를 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `LT-LAW-21` | 법제처 국가법령정보센터 | 소득세법 제21조(기타소득) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002100&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 13538 |
| `LT-LAW-14` | 법제처 국가법령정보센터 | 소득세법 제14조(과세표준의 계산 — 분리과세기타소득) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 10330 |
| `LT-LAW-37` | 법제처 국가법령정보센터 | 소득세법 제37조(기타소득의 필요경비 계산) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=003700&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 6185 |
| `LT-LAW-129` | 법제처 국가법령정보센터 | 소득세법 제129조(원천징수세율) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=012900&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 16769 |
| `LT-LAW-84` | 법제처 국가법령정보센터 | 소득세법 제84조(기타소득의 과세최저한) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=008400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5717 |
| `LT-LOCAL-103-13` | 법제처 국가법령정보센터 | 지방세법 제103조의13(특별징수의무) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010313&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 7003 |
| `LT-GOV-FUND-47` | 법제처 국가법령정보센터 | 국고금 관리법 제47조(국고금의 끝수 계산) | 시행 2026. 1. 2. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=004700&lsNm=%EA%B5%AD%EA%B3%A0%EA%B8%88%20%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 | 200 | 5177 |
| `LT-LOCAL-FRAMEWORK-59` | 법제처 국가법령정보센터 | 지방세기본법 제59조(끝수 계산에 관한 국고금 관리법의 준용) | 시행 2027. 1. 1. [법률 제22176호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005900&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EA%B8%B0%EB%B3%B8%EB%B2%95&mode=11 | 200 | 4498 |
| `LT-DHLOTTERY-FAQ` | 동행복권 | 자주하는 질문 — 당첨금 세금은 얼마나 되나요? (로또 10억·연금복권 1등·2등·중복 예시) | 확인 2027-01-03 | https://www.dhlottery.co.kr/faq/selectFaqList.do?srchText=%EB%8B%B9%EC%B2%A8%EA%B8%88%20%EC%84%B8%EA%B8%88&pageNum=1&recordCountPerPage=10&pageCount=5 | 200 | 4046 |
| `LT-DHLOTTERY-GUIDE` | 동행복권 | 당첨자 가이드 — 원천징수 세율 및 연금복권 22% | 확인 2027-01-03 | https://www.dhlottery.co.kr/guide/wnrGuide | 200 | 172042 |
| `LT-LOTTERY-ACT-2` | 법제처 국가법령정보센터 | 복권 및 복권기금법 제2조(정의) | 시행 2026. 1. 2. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000200&lsNm=%EB%B3%B5%EA%B6%8C%20%EB%B0%8F%20%EB%B3%B5%EA%B6%8C%EA%B8%B0%EA%B8%88%EB%B2%95&mode=11 | 200 | 7469 |
| `LT-NTS-WHT` | 국세청 | 국세청 — 기타소득의 원천징수(원천징수세율·과세최저한) | 2026년 확인 (국세청 누리집 안내) | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7893&mi=2227 | 200 | 206159 |
| `LT-NTS-RATE` | 국세청 | 국세청 — 원천징수 세율표(거주자·내국법인) | 2026년 확인 (국세청 누리집 안내) | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7703&mi=2291 | 200 | 200330 |
| `LT-NTS-SEP` | 국세청 | 국세청 — 종합과세와 분리과세(기타소득) | 2026년 확인 (국세청 누리집 안내) | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7896&mi=2227 | 200 | 196152 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **연금식 복권의 과세최저한 합계액 기준(§84 제2호 괄호)** — 조문 확인 — 분할 지급은 지급액 합계액으로 200만 원 초과 여부 판정 (영향: F2, 후속: 연금복권 2등(월 100만 원)처럼 합계가 200만 원을 넘는 경우 매회 22% 과세 확인 유지)
- **복권 구입비 1,000원 필요경비(§37②)·연금식 첫 회차 공제** — 동행복권 FAQ 계산 예시(10억 원·연금복권 1등·2등·세트)와 일치 확인 (영향: F3·F5, 후속: 구입비(1게임 1,000원, 세트 5,000원) 또는 안내 변경 시 상수·공제 방식 갱신)
- **3억 원 초과 30% 구간 기준은 기타소득금액(§129①6가)** — 조문 확인 — 구입비 1,000원을 뺀 금액 기준 (영향: F4, 후속: 세율·기준금액 개정 시 상수 교체)
- **소득세·개인지방소득세 각각 10원 미만 절사** — 국고금 관리법 §47①·지방세기본법 §59 확인 (영향: F5·F6, 후속: 끝수 규정 개정 여부 모니터링)
- **개인지방소득세 특별징수율 10%** — 지방세법 §103조의13① 확인 (영향: F6, 후속: 지방소득세율 개정 여부 모니터링)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=80, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 연장·야간·휴일근로수당 계산기 — 통상시급 209시간·가산 50%·휴일 8시간 초과 250% (`overtime-pay`)

- **라우트**: `/calc/overtime-pay` · 영문 `/en/calc/overtime-pay` · 해시 `#calc-overtime-pay`
- **seoTitle** (43자): 2027 연장·야간·휴일수당 계산기 — 통상시급 209·가산 50% | 디픽넷
- **seoDescription** (116자): 2027년 연장·야간·휴일근로수당을 계산합니다. 통상시급(월급÷209), 연장·야간 50%, 휴일 8시간 이내 50%·초과 250%, 야간 중복 가산, 5인 미만 적용 여부, 최저시급 10,700원 점검까지.
- **oneLiner**: 시급 또는 월 통상임금과 연장·야간·휴일 근로시간을 넣으면 통상시급(월급÷209), 가산수당(연장·야간 50%, 휴일 8시간 이내 50%·초과 100%+연장 50%), 중복 가산과 5인 미만 적용 여부까지 계산합니다.
- **본문 글자(공백 제외)**: 1436자 (with spaces 1741) · 문단 12 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `wageType` | 임금 입력 방식 | segment | - | hourly | -~- | 시급을 알면 시급, 월급제라면 월 통상임금을 선택하세요. 월급제는 209시간(주 40시간+주휴 8시간)으로 나눠 통상시급을 구합니다. |
| `hourlyWage` | 시급 (통상시급) | text | 원 | 10700 | 0~1000000 | 2027년 최저시급은 10,700원입니다. 시급 방식일 때만 사용합니다. |
| `monthlyWage` | 월 통상임금 | text | 원 | 2236300 | 0~1000000000 | 기본급 등 정기적·일률적 임금의 월 합계입니다. 2027년 최저임금 월 환산액은 2,236,300원(209시간)입니다. 월급 방식일 때만 사용합니다. |
| `overtimeHours` | 연장근로 시간 (야간·휴일 아님) | text | 시간 | 4 | 0~200 | 소정근로시간(1일 8시간·1주 40시간)을 넘은 주간 연장근로 시간입니다. 1주 12시간을 넘으면 한도 위반입니다(§53①). |
| `nightHours` | 야간근로 시간 (연장·휴일 아님) | text | 시간 | 0 | 0~200 | 오후 10시부터 다음 날 오전 6시 사이의 야간근로 중 연장·휴일에 해당하지 않는 시간입니다. |
| `nightOvertimeHours` | 야간 연장근로 시간 (연장+야간 중복) | text | 시간 | 0 | 0~200 | 야간이면서 연장근로인 시간입니다. 연장 50%와 야간 50%를 더해 200%로 계산합니다. |
| `holidayHours` | 휴일근로 시간 (야간 아님) | text | 시간 | 8 | 0~200 | 주휴일·공휴일·약정휴일의 근로 시간입니다. 8시간 이내는 150%, 8시간 초과분은 휴일 100%+연장 50%로 250%입니다. |
| `holidayNightHours` | 휴일 야간근로 시간 (휴일+야간 중복) | text | 시간 | 0 | 0~200 | 휴일이면서 야간인 시간입니다. 8시간 이내는 200%, 8시간 초과분은 300%입니다. |
| `workplaceSize` | 상시 근로자 수 | segment | - | over5 | -~- | 상시 5명 이상 사업장에만 제56조 가산수당이 적용됩니다. 5명 미만은 가산 없이 기본 임금(100%)만 계산합니다. |

- `wageType` 선택값: hourly=시급으로 입력 / monthly=월 통상임금으로 입력
- `workplaceSize` 선택값: over5=5명 이상 / under5=5명 미만

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_hourly` | hourlyOrdinaryWage = wageType=monthly ? floor(monthlyWage ÷ 209) : floor(hourlyWage) | 시행령 §6②4·고용노동부 안내 — 월 통상임금을 월 통상임금 산정 기준시간 수(209시간)로 나눈 몫. |
| `F2_base` | basePay = floor(hourlyOrdinaryWage × totalHours) | 입력한 모든 근로시간의 기본 임금(100%). 근로시간은 소수 셋째 자리에서 half-up 반올림한 1/100시간 정수로 계산(1.005→1.01). |
| `F3_overtime` | overtimePay = premium ? floor(hourly×h×150/100) : floor(hourly×h×100/100) | 근로기준법 §56① — 연장근로 50% 이상 가산. |
| `F4_night` | nightPay = premium ? floor(hourly×h×150/100) : floor(hourly×h×100/100) | §56③ — 야간근로(22:00~06:00) 50% 이상 가산. |
| `F5_night_overtime` | nightOvertimePay = premium ? floor(hourly×h×200/100) : floor(hourly×h×100/100) | 연장+야간 중복 — 고용노동부 안내대로 각 사유별 할증률 합산(50%+50%=100% 가산, 200%). |
| `F6_holiday` | holidayPay = floor(hourly×min(h,8)×150/100) + floor(hourly×max(0,h−8)×250/100) | §56② — 8시간 이내 50% 가산(150%), 8시간 초과 100% 가산(200%)에 연장 가산 50%를 합산한 250%(고용노동부 안내). |
| `F7_holiday_night` | holidayNightPay = floor(hourly×min(h,8)×200/100) + floor(hourly×max(0,h−8)×300/100) | 휴일+야간 중복 — 8시간 이내 휴일 50%+야간 50%(200%), 초과분 휴일 100%+연장 50%+야간 50%(300%). |
| `F8_total` | totalPay = overtimePay + nightPay + nightOvertimePay + holidayPay + holidayNightPay; premiumPay = totalPay − basePay | 가산수당 포함 총 지급액과 가산분만의 합계. |
| `F9_rate` | averageRatePct = basePay>0 ? round2(totalPay / basePay × 100) : 0 | 가중 평균 배율(모두 150% 적용이면 150.00). |
| `F10_minwage` | minimumWageCompliant = hourlyOrdinaryWage ≥ 10,700; minimumWageShortfallPerHour = max(0, 10,700 − hourlyOrdinaryWage) | 2027년 적용 최저임금 고시(시간급 10,700원)와 비교. 미달이어도 입력 임금대로 계산하고 부족액만 표시. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 기본 — 시급 10,700원 · 연장 4시간 + 휴일 8시간 | hourlyOrdinaryWage=10700, overtimePay=64200, holidayPay=128400, premiumPay=64200, totalPay=192600, averageRatePct=150.0 | 연장 4×10,700×1.5=64,200, 휴일 8×10,700×1.5=128,400. 총 12시간 192,600, 기본 128,400, 가산 64,200, 평균 150% |
| 본 | TC2 | 야간 단독 4시간 — 150% | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=21400, totalPay=64200, averageRatePct=150.0 | 야간 4×10,700×1.5=64,200. 기본 42,800, 가산 21,400 |
| 본 | TC3 | 야간 연장 2시간 — 중복 가산 200% | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=21400, totalPay=42800, averageRatePct=200.0 | 2×10,700×2.0=42,800. 기본 21,400, 가산 21,400, 평균 200% |
| 본 | TC4 | 휴일 10시간 — 8시간 이내 150% + 초과 2시간 250% | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=181900, premiumPay=74900, totalPay=181900, averageRatePct=170.0 | 8×10,700×1.5=128,400 + 2×10,700×2.5=53,500 → 181,900. 기본 107,000, 평균 170% |
| 본 | TC5 | 휴일 정확히 8시간 — 경계(이내) | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=128400, premiumPay=42800, totalPay=128400, averageRatePct=150.0 | 8시간까지 150% → 128,400. 초과분 0원 |
| 본 | TC6 | 휴일 8.01시간 — 경계 직후(초과 0.01시간) | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=128667, premiumPay=42960, totalPay=128667, averageRatePct=150.12 | 8시간 128,400 + 0.01×10,700×2.5=267.5→267 → 128,667. 기본 85,707(8.01×10,700=85,707) |
| 본 | TC7 | 휴일 야간 8시간 — 200% | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=85600, totalPay=171200, averageRatePct=200.0 | 8×10,700×2.0=171,200. 기본 85,600, 가산 85,600, 평균 200% |
| 본 | TC8 | 휴일 야간 10시간 — 이내 200% + 초과 300% | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=128400, totalPay=235400, averageRatePct=220.0 | 8×10,700×2=171,200 + 2×10,700×3=64,200 → 235,400. 기본 107,000, 평균 220% |
| 본 | TC9 | 전 유형 합산 — 연장 4·야간 2·야간연장 2·휴일 10·휴일야간 2 | hourlyOrdinaryWage=10700, overtimePay=64200, holidayPay=181900, premiumPay=149800, totalPay=363800, averageRatePct=170.0 | 64,200+32,100+42,800+181,900+42,800=363,800. 총 20시간 기본 214,000, 가산 149,800, 평균 170% |
| 본 | TC10 | 상시 5인 미만 — 가산수당 0원(전 유형 100%) | hourlyOrdinaryWage=10700, overtimePay=42800, holidayPay=107000, premiumPay=0, totalPay=214000, averageRatePct=100.0 | §56 미적용 → 20시간×10,700=214,000. 가산 0, 평균 100%, premiumApplied=false |
| 본 | TC11 | 월 통상임금 2,236,300원 — 최저임금 월 환산액 | hourlyOrdinaryWage=10700, overtimePay=64200, holidayPay=0, premiumPay=21400, totalPay=64200, averageRatePct=150.0 | 통상시급 floor(2,236,300÷209)=10,700 → 연장 4×10,700×1.5=64,200. 최저임금 이상 true |
| 본 | TC12 | 월 통상임금 3,000,000원 — 통상시급 절사 | hourlyOrdinaryWage=14354, overtimePay=172248, holidayPay=0, premiumPay=57416, totalPay=172248, averageRatePct=150.0 | 3,000,000÷209=14,354.06 → 14,354. 연장 8×14,354×1.5=172,248, 기본 114,832, 가산 57,416 |
| 본 | TC13 | 월 통상임금 2,236,299원 — 1원 부족으로 최저임금 미달 | hourlyOrdinaryWage=10699, overtimePay=16048, holidayPay=0, premiumPay=5349, totalPay=16048, averageRatePct=150.0 | ÷209=10,699.99 → 10,699. 최저임금 미달(false), 부족 시급 1원. 연장 1시간 floor(10,699×1.5)=16,048 |
| 본 | TC14 | 시급 10,000원 — 최저임금 미달 700원 | hourlyOrdinaryWage=10000, overtimePay=15000, holidayPay=0, premiumPay=5000, totalPay=15000, averageRatePct=150.0 | 최저임금 미달(false), 부족 700원. 연장 15,000원(입력 시급 기준) |
| 본 | TC15 | 시급 0원 — 수당 0, 최저임금 미달 | hourlyOrdinaryWage=0, overtimePay=0, holidayPay=0, premiumPay=0, totalPay=0, averageRatePct=0 | hourly 0 → 수당 0, 부족 시급 10,700원, 미달(false) |
| 본 | TC16 | 모든 시간 0시간 — 총 지급 0·평균 배율 0 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=0, totalPay=0, averageRatePct=0 | 총 0시간 → totalPay 0, basePay 0, averageRatePct 0, 최저임금 이상 true |
| 본 | TC17 | 연장 2.5시간 — 소수 시간 | hourlyOrdinaryWage=10700, overtimePay=40125, holidayPay=0, premiumPay=13375, totalPay=40125, averageRatePct=150.0 | floor(10,700×2.5×1.5)=40,125. 기본 26,750, 가산 13,375 |
| 본 | TC18 | 연장 2.33시간 — 소수 둘째 자리·버림 경계 | hourlyOrdinaryWage=10700, overtimePay=37396, holidayPay=0, premiumPay=12465, totalPay=37396, averageRatePct=150.0 | 10,700×2.33×1.5=37,396.5 → floor 37,396. 기본 24,931(24,931원) |
| 본 | TC19 | 휴일 7.5시간 — 8시간 이내 소수 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=120375, premiumPay=40125, totalPay=120375, averageRatePct=150.0 | 7.5×10,700×1.5=120,375. 기본 80,250, 가산 40,125 |
| 본 | TC20 | 연장 12시간 — 주 연장 한도 경계(계산은 그대로) | hourlyOrdinaryWage=10700, overtimePay=192600, holidayPay=0, premiumPay=64200, totalPay=192600, averageRatePct=150.0 | 12×10,700×1.5=192,600. 기본 128,400, 가산 64,200 |
| 본 | TC21 | 연장 13시간 — 주 12시간 한도 초과(계산엔 상한 없음) | hourlyOrdinaryWage=10700, overtimePay=208650, holidayPay=0, premiumPay=69550, totalPay=208650, averageRatePct=150.0 | 13×10,700×1.5=208,650. 한도 위반은 경고 문구로 안내 |
| 본 | TC22 | 연장 500시간 — 200시간 상한 절단 | hourlyOrdinaryWage=10700, overtimePay=3210000, holidayPay=0, premiumPay=1070000, totalPay=3210000, averageRatePct=150.0 | 200시간으로 clamp → 200×10,700×1.5=3,210,000. 기본 2,140,000 |
| 본 | TC23 | 쉼표 문자열·잘못된 구분값·음수 보정 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=0, totalPay=0, averageRatePct=0 | wageType weird → hourly, workplaceSize → over5, "10,700" → 10,700, abc → 0, 음수 → 0. 시간 0 → 수당 0 |
| 본 | TC24 | 월 1,000,000원 — 최저임금 크게 미달 | hourlyOrdinaryWage=4784, overtimePay=14352, holidayPay=0, premiumPay=4784, totalPay=14352, averageRatePct=150.0 | ÷209=4,784. 최저임금 미달·부족 5,916원. 연장 2×4,784×1.5=14,352 |
| 본 | TC25 | 시급 200만 원 — 100만 원 상한 절단 | hourlyOrdinaryWage=1000000, overtimePay=1500000, holidayPay=0, premiumPay=500000, totalPay=1500000, averageRatePct=150.0 | hourlyWage 1,000,000으로 clamp → 연장 1,500,000, 기본 1,000,000 |
| 본 | TC26 | 휴일 16시간 — 8시간 이내 8 + 초과 8 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=342400, premiumPay=171200, totalPay=342400, averageRatePct=200.0 | 128,400+214,000=342,400. 기본 171,200, 가산 171,200, 평균 200% |
| 보충 | SC1 | 야간 4시간 + 야간연장 2시간 — 두 항목 구분 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=42800, totalPay=107000, averageRatePct=166.67 | 야간 64,200 + 야간연장 42,800 = 107,000. 기본 64,200, 가산 42,800 |
| 보충 | SC2 | 야간연장 2.5시간 — 2.0배 버림 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=26750, totalPay=53500, averageRatePct=200.0 | 10,700×2.5×2.0=53,500. 기본 26,750, 가산 26,750 |
| 보충 | SC3 | 휴일야간 8.01시간 — 초과 0.01시간 300% | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=0, premiumPay=85814, totalPay=171521, averageRatePct=200.12 | 8시간 171,200 + 0.01×10,700×3=321 → 171,521. 기본 85,707, 가산 85,814 |
| 보충 | SC4 | 시급 10,701원 — 최저임금 1원 초과 | hourlyOrdinaryWage=10701, overtimePay=16051, holidayPay=0, premiumPay=5350, totalPay=16051, averageRatePct=150.0 | 최저임금 이상 true, 부족 0. 연장 floor(10,701×1.5)=16,051 |
| 보충 | SC5 | 월 통상임금 0원 — 통상시급 0 | hourlyOrdinaryWage=0, overtimePay=0, holidayPay=0, premiumPay=0, totalPay=0, averageRatePct=0 | hourly 0 → 수당 0, 최저임금 미달(false), 부족 10,700원 |
| 본 | TC27 | 연장 1.005시간 — half-up 경계(1.005 → 1.01) | hourlyOrdinaryWage=10700, overtimePay=16210, holidayPay=0, premiumPay=5403, totalPay=16210, averageRatePct=150.0 | 1.005×100=100.4999… 부동소수점 오차 없이 half-up → 1.01시간. 기본 10,807, 연장 floor(10,700×1.01×1.5)=16,210, 가산 5,403 |
| 본 | TC28 | 연장 1.004시간 — 1.00시간으로 내림 | hourlyOrdinaryWage=10700, overtimePay=16050, holidayPay=0, premiumPay=5350, totalPay=16050, averageRatePct=150.0 | 1.004 → 1.00시간. 기본 10,700, 연장 floor(10,700×1.00×1.5)=16,050, 가산 5,350 |
| 보충 | SC6 | 연장 2.335시간 — half-up 2.34시간 | hourlyOrdinaryWage=10700, overtimePay=37557, holidayPay=0, premiumPay=12519, totalPay=37557, averageRatePct=150.0 | 2.335 → 2.34시간. 기본 25,038, 연장 floor(10,700×2.34×1.5)=37,557, 가산 12,519 |
| 보충 | SC7 | 휴일 8.005시간 — 8시간 경계가 8.01로 올라 초과분 0.01시간 발생 | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=128667, premiumPay=42960, totalPay=128667, averageRatePct=150.12 | 8.005 → 8.01시간: 8시간 128,400 + 0.01×10,700×2.5=267.5→267 = 128,667. 기본 85,707, 가산 42,960 |
| 보충 | SC8 | 휴일 8.004시간 — 8.00시간으로 내림(초과분 없음) | hourlyOrdinaryWage=10700, overtimePay=0, holidayPay=128400, premiumPay=42800, totalPay=128400, averageRatePct=150.0 | 8.004 → 8.00시간: 8×10,700×1.5=128,400. 기본 85,600, 가산 42,800 |
| 보충 | SC9 | 연장 1.006시간 — 1.01시간으로 올림 | hourlyOrdinaryWage=10700, overtimePay=16210, holidayPay=0, premiumPay=5403, totalPay=16210, averageRatePct=150.0 | 1.006 → 1.01시간. 기본 10,807, 연장 16,210, 가산 5,403(TC27과 동일) |
| 보충 | SC10 | 연장 1.015시간 — 종전 부동소수점 오차(1.01)가 나던 경계 | hourlyOrdinaryWage=10700, overtimePay=16371, holidayPay=0, premiumPay=5457, totalPay=16371, averageRatePct=150.0 | 1.015×100=101.4999… → half-up 1.02시간. 기본 10,914, 연장 floor(10,700×1.02×1.5)=16,371, 가산 5,457 |

### 핵심 요약 비교표

**시급 10,700원 기준 근로 유형별 1시간 지급액 (2027년)**

| 구분 | 연장(주간) | 야간(단독) | 연장+야간 | 휴일 8h 이내 | 휴일 8h 초과 | 휴일 야간 8h 초과 |
|---|---|---|---|---|---|---|
| 배율 | 150% | 150% | 200% | 150% | 250% | 300% |
| 1시간 지급액 | 16,050원 | 16,050원 | 21,400원 | 16,050원 | 26,750원 | 32,100원 |

### 체크리스트

1. 통상시급은 월 통상임금 ÷ 209시간(주 40시간+주휴 8시간)으로 계산합니다. 상여·식대 등이 통상임금에 해당하는지 먼저 확인하세요.
2. 연장·야간·휴일이 같은 시간에 겹치면 각 가산율을 더합니다(야간 연장 200%, 휴일 8시간 초과 250%).
3. 상시 5인 미만은 가산수당 의무가 없고, 1주 연장근로는 12시간을 넘을 수 없습니다.

### FAQ

- **Q. 야간 연장근로 수당은 얼마인가요?**
  A. 연장 가산 50%와 야간 가산 50%가 함께 붙어 통상시급의 200%입니다. 시급 10,700원이면 시간당 21,400원입니다.
- **Q. 휴일근로를 8시간 넘게 하면 어떻게 계산하나요?**
  A. 8시간까지는 150%, 8시간을 초과한 부분은 휴일 가산 100%와 연장 가산 50%를 더한 250%입니다. 시급 10,700원으로 10시간이면 181,900원입니다.
- **Q. 월급제인데 통상시급은 어떻게 구하나요?**
  A. 월 통상임금을 209시간으로 나눕니다. 예를 들어 2,236,300원이면 통상시급은 10,700원이고, 연장 1시간 수당은 16,050원입니다.
- **Q. 5인 미만 사업장이면 수당을 받지 못하나요?**
  A. 근로기준법 제56조의 연장·야간·휴일 가산수당은 상시 5명 이상 사업장에만 적용됩니다. 5인 미만은 가산 의무가 없어 기본 시급만 계산됩니다.
- **Q. 2027년 최저시급은 얼마인가요?**
  A. 2027년 1월 1일부터 12월 31일까지 시간급 10,700원, 월 환산 2,236,300원(주 40시간·209시간 기준)입니다. 이보다 낮은 시급은 최저임금법 위반입니다.

### 주의 문구

- 이 계산기는 근로기준법 제56조의 가산수당만 계산합니다. 주휴수당·연차수당·4대보험료·소득세는 별도로 확인하세요.
- 포괄임금제, 간주근로·재량근로, 휴일대체 등 특약이 있으면 실제 정산이 달라질 수 있습니다. 1주 연장근로 12시간 한도(§53①)는 반영하지 않습니다.
- 실제 지급액은 근로계약서·취업규칙·임금명세서와 고용노동부 상담(1350)으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalPay` — 총 지급액 (가산수당 포함)
- 표시 항목: 총 지급액(totalPay), 가산수당 합계(premiumPay), 연장근로수당(overtimePay), 휴일근로수당(holidayPay), 적용 통상시급(hourlyOrdinaryWage)
- 하단 각주: 비공식 참고용 추정치 · 근로기준법 §56·2027 최저임금 고시 기준 (기준일 2027-01-03) / dpick.net/calc/overtime-pay · 디픽넷
- 파일명 패턴: `dpick-overtime-pay-{totalPay}.png`
- 공유 문구: 연장·야간·휴일 {totalHours}시간 → 총 지급액 {totalPay}원 (가산 {premiumPay}원) · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/minwage` 최저시급·주휴수당 계산기 — 2027년 최저시급 10,700원과 주휴수당·월급 209시간을 함께 확인
- `/calc/annual-leave` 연차수당 계산기 — 미사용 연차수당도 통상임금으로 계산합니다
- `/calc/salary` 연봉 실수령액 계산기 — 가산수당을 더한 월급의 4대보험·세금 실수령액 확인
- `/calc/severance` 퇴직금 계산기 — 가산수당이 포함된 평균임금으로 퇴직금을 계산합니다
- `/calc/unemployment` 실업급여 모의계산기 — 퇴직 전 임금으로 구직급여일액을 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `OT-LAW-56` | 법제처 국가법령정보센터 | 근로기준법 제56조(연장·야간 및 휴일 근로) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005600&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 5366 |
| `OT-LAW-53` | 법제처 국가법령정보센터 | 근로기준법 제53조(연장 근로의 제한) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005300&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 6930 |
| `OT-LAW-11` | 법제처 국가법령정보센터 | 근로기준법 제11조(적용 범위) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001100&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 4978 |
| `OT-DECREE-6` | 법제처 국가법령정보센터 | 근로기준법 시행령 제6조(통상임금) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000600&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 6546 |
| `OT-DECREE-7` | 법제처 국가법령정보센터 | 근로기준법 시행령 제7조(적용 범위 — 상시 4명 이하) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000700&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 4431 |
| `OT-MINWAGE-LAW-6` | 법제처 국가법령정보센터 | 최저임금법 제6조(최저임금의 효력) | 시행 2026. 12. 8. [법률 제21534호, 2026. 4. 7., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000600&lsNm=%EC%B5%9C%EC%A0%80%EC%9E%84%EA%B8%88%EB%B2%95&mode=11 | 200 | 8474 |
| `OT-MW-NOTICE` | 법제처 국가법령정보센터 (고용노동부 고시) | 2027년 적용 최저임금 고시 | 시행 2027. 1. 1. [고용노동부고시 제2026-60호, 2026. 8. 5., 제정] | https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000283564 | 200 | 85256 |
| `OT-MW-COMM` | 최저임금위원회 | 최저임금위원회 보도 — 2027년 적용 최저임금 고시 | 등록일 2026. 8. 5. | https://www.minimumwage.go.kr/customer/news/view.do?bultnId=4774 | 200 | 38627 |
| `OT-MOEL-OVERLAP1` | 고용노동부 | 고용노동부 빠른인터넷상담 — 휴일근로 8시간 초과·야간 중복 가산(2025. 1. 8. 답변) | 답변일 2025. 1. 8. | https://www.moel.go.kr/minwon/fastcounsel/fastcounselView.do?inetDcssMngId=202501081218321630413 | 200 | 244618 |
| `OT-MOEL-OVERLAP2` | 고용노동부 | 고용노동부 빠른인터넷상담 — 연장·야간·휴일 중복 가산, 5인 미만(2022. 6. 3. 답변) | 답변일 2022. 6. 3. | https://www.moel.go.kr/minwon/fastcounsel/fastcounselView.do?inetDcssMngId=202206031323570511000 | 200 | 245267 |
| `OT-MOEL-209` | 고용노동부 | 고용노동부 빠른인터넷상담 — 월급제 통상시급 209시간(2025. 3. 14. 답변) | 답변일 2025. 3. 14. | https://www.moel.go.kr/minwon/fastcounsel/fastcounselView.do?inetDcssMngId=202503141123556640815 | 200 | 245412 |
| `OT-MOEL-GUIDE` | 고용노동부 | 고용노동부 — 근로시간 제도의 이해 (2021. 8.) | 발간 2021. 8. | https://www.moel.go.kr/common/downloadFile.do?bbs_id=29&bbs_seq=20210801964&file_ext=pdf&file_seq=20220700839 | 200 | 1153970 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 최저임금 시간급 10,700원·월 환산 2,236,300원** — 고용노동부고시 제2026-60호(2026.8.5.) 확정 — 2027.1.1.~12.31. 적용 (영향: F10, 후속: 2028년 최저임금 고시 후 상수 교체)
- **휴일 8시간 초과분의 연장 가산 50% 합산(250%)** — 고용노동부 빠른상담 답변·근로시간 제도 안내 확인 (영향: F6·F7, 후속: 행정해석 변경 여부 모니터링)
- **5인 미만 사업장 §56 미적용** — 근로기준법 §11①·시행령 §7 별표1, 고용노동부 답변 확인 (영향: F3~F7, 후속: 시행령 별표 변경 여부 모니터링)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=86, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 민사소송 인지대·송달료 계산기 — 소장 0.5%~0.35%, 항소 1.5배·상고 2배 (`court-cost`)

- **라우트**: `/calc/court-cost` · 영문 `/en/calc/court-cost` · 해시 `#calc-court-cost`
- **seoTitle** (43자): 2027 민사소송 인지대·송달료 계산기 — 소장 0.5%~0.35% | 디픽넷
- **seoDescription** (124자): 2027년 민사소송 인지대와 송달료를 계산합니다. 소가별 인지대(0.5%~0.35%), 항소 1.5배·상고 2배·지급명령 1/10·화해 1/5, 가압류 1만 원·가처분 상한 50만 원, 송달료 5,940원×회수×당사자까지.
- **oneLiner**: 사건 유형과 소송목적의 값(소가), 당사자 수를 넣으면 민사소송 등 인지법의 인지대(1,000원~100원 절사), 항소 1.5배·상고 2배·지급명령 1/10·화해 1/5, 가압류 1만 원·가처분 1/2(상한 50만), 송달료 예납액(1회 5,940원×회수×당사자)까지 계산합니다.
- **본문 글자(공백 제외)**: 1615자 (with spaces 1959) · 문단 12 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `caseType` | 사건 유형 | segment | - | first-sole | -~- | 접수할 서류의 종류를 고르세요. 인지 배율과 송달료 회수(별표1)가 사건 유형에 따라 달라집니다. |
| `claimAmount` | 소송목적의 값 (소가) | text | 원 | 100000000 | 0~1000000000000 | 청구 금액입니다. 가압류 1만 원 정액을 선택하면 인지대에는 쓰이지 않고, 가처분은 본안 인지액의 1/2 계산에 쓰입니다. |
| `partyCount` | 당사자 수 (원고·피고 등) | text | 명 | 2 | 1~10 | 송달료 예납은 당사자 1인당 회수에 당사자 수를 곱해 계산합니다. 원고 1명·피고 1명이면 2명입니다. |

- `caseType` 선택값: first-panel=민사 1심 합의 (가합) · 인지 1배 · 송달 15회 / first-sole=민사 1심 단독 (가단) · 인지 1배 · 송달 15회 / small=민사 소액 (가소, 소가 3천만 이하) · 송달 10회 / appeal=민사 항소 (나) · 인지 1.5배 · 송달 12회 / final-appeal=민사 상고 (다) · 인지 2배 · 송달 8회 / payment-order=지급명령 (독촉) · 인지 1/10 · 송달 6회 / conciliation=화해신청 (자) · 인지 1/5 · 송달 4회 / provisional-seizure=가압류 신청 · 인지 1만 원 · 송달 3회 / injunction=임시의 지위 가처분 신청 · 본안 1/2(상한 50만) · 송달 8회

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_base_fee` | claim<1천만: floor(claim×0.5%); claim<1억: floor(claim×0.45%)+5,000; claim<10억: floor(claim×0.4%)+55,000; 그 외 floor(claim×0.35%)+555,000 | 민사소송 등 인지법 §2① — 소장 인지액 산식. |
| `F2_round` | roundFee(x) = x < 1,000 ? 1,000 : floor(x/100)×100; baseFilingFee = roundFee(F1) | §2② — 1천 원 미만은 1천 원, 1천 원 이상은 100원 미만 절사. |
| `F3_rule` | standard: base; x1_5: roundFee(floor(base×1.5)); x2: roundFee(base×2); oneTenth: roundFee(floor(base/10)); oneFifth: roundFee(floor(base/5)); fixed10000: 10,000; halfCap500000: min(500,000, roundFee(floor(base/2))) | §3(항소 1.5배·상고 2배), §7①·②·④(화해 1/5·지급명령 1/10·§2② 준용), §9②(가압류 1만 원·임시의 지위 가처분 본안 1/2·상한 50만 원). |
| `F4_deliveries` | deliveryCountPerParty = 사건 유형별 회수(15/15/10/12/8/6/4/3/8); totalDeliveries = 회수 × partyCount | 대법원재판예규 제1950호 별표1 — 당사자 1인당 송달료 납부기준. |
| `F5_service` | serviceFee = 5,940 × totalDeliveries | 2027.1.1.부터 e-Post 적용 사건 1회 송달료 5,940원(미적용 5,720원). |
| `F6_total` | totalCost = filingFee + serviceFee | 인지대와 송달료 예납액 합계. |
| `F7_small` | smallCaseExceeded = caseType=small && claim > 3,000만 | 소액사건심판규칙 §1조의2 — 소액사건은 소가 3,000만 원 이하. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 민사 1심 단독 · 소가 1억 원 · 당사자 2명 | appliedRule=standard, baseFilingFee=455000, filingFee=455000, serviceFee=178200, totalCost=633200, smallCaseExceeded=False | §2① 1억×0.4%+55,000=455,000원. 송달료 5,940×15회×2명=178,200원, 합계 633,200원 |
| 본 | TC2 | 민사 1심 합의 · 소가 3억 원 · 당사자 1명 | appliedRule=standard, baseFilingFee=1255000, filingFee=1255000, serviceFee=89100, totalCost=1344100, smallCaseExceeded=False | 3억×0.4%+55,000=1,255,000원. 송달료 5,940×15×1=89,100원, 합계 1,344,100원 |
| 본 | TC3 | 소액사건 · 소가 2,000만 원 · 당사자 2명 | appliedRule=standard, baseFilingFee=95000, filingFee=95000, serviceFee=118800, totalCost=213800, smallCaseExceeded=False | 2,000만×0.45%+5,000=95,000원. 송달료 5,940×10×2=118,800원, 합계 213,800원, 소액 기준 이내 |
| 본 | TC4 | 소액사건 · 정확히 3,000만 원 — 경계(이하) | appliedRule=standard, baseFilingFee=140000, filingFee=140000, serviceFee=118800, totalCost=258800, smallCaseExceeded=False | 3,000만×0.45%+5,000=140,000원. smallCaseExceeded=false(이하), 합계 140,000+118,800=258,800원 |
| 본 | TC5 | 소액사건 · 3,000만 1원 — 경계 초과 경고 | appliedRule=standard, baseFilingFee=140000, filingFee=140000, serviceFee=118800, totalCost=258800, smallCaseExceeded=True | base floor(30,000,001×0.45%)+5,000=135,000+5,000=140,000원. smallCaseExceeded=true, 합계 258,800원 |
| 본 | TC6 | 항소장 · 소가 1억 원 · 당사자 2명 | appliedRule=x1_5, baseFilingFee=455000, filingFee=682500, serviceFee=142560, totalCost=825060, smallCaseExceeded=False | 455,000×1.5=682,500원. 송달료 5,940×12×2=142,560원, 합계 825,060원 |
| 본 | TC7 | 항소장 · 소가 1,000만 원 | appliedRule=x1_5, baseFilingFee=50000, filingFee=75000, serviceFee=142560, totalCost=217560, smallCaseExceeded=False | base 50,000×1.5=75,000원. 송달료 142,560원, 합계 217,560원 |
| 본 | TC8 | 상고장 · 소가 1억 원 · 당사자 2명 | appliedRule=x2, baseFilingFee=455000, filingFee=910000, serviceFee=95040, totalCost=1005040, smallCaseExceeded=False | 455,000×2=910,000원. 송달료 5,940×8×2=95,040원, 합계 1,005,040원 |
| 본 | TC9 | 상고장 · 소가 25만 원 — 최소 인지 1,000원 × 2 | appliedRule=x2, baseFilingFee=1200, filingFee=2400, serviceFee=95040, totalCost=97440, smallCaseExceeded=False | base 250,000×0.5%=1,250→1,200원 ×2=2,400원. 송달료 95,040원, 합계 97,440원 |
| 본 | TC10 | 지급명령 · 소가 1억 원 · 당사자 2명 | appliedRule=oneTenth, baseFilingFee=455000, filingFee=45500, serviceFee=71280, totalCost=116780, smallCaseExceeded=False | 455,000÷10=45,500원. 송달료 5,940×6×2=71,280원, 합계 116,780원 |
| 본 | TC11 | 지급명령 · 소가 100만 원 — 1/10 후 최소 1,000원 | appliedRule=oneTenth, baseFilingFee=5000, filingFee=1000, serviceFee=71280, totalCost=72280, smallCaseExceeded=False | base 5,000÷10=500→최소 1,000원. 송달료 71,280원, 합계 72,280원 |
| 본 | TC12 | 지급명령 · 소가 1,550만 원 — 1/10 절사 두 번 | appliedRule=oneTenth, baseFilingFee=74700, filingFee=7400, serviceFee=71280, totalCost=78680, smallCaseExceeded=False | base 15,500,000×0.45%=69,750+5,000=74,750→74,700원. ÷10=7,470→floor 100=7,400원. 송달료 71,280원, 합계 78,680원 |
| 본 | TC13 | 화해신청 · 소가 1억 원 · 당사자 2명 | appliedRule=oneFifth, baseFilingFee=455000, filingFee=91000, serviceFee=47520, totalCost=138520, smallCaseExceeded=False | 455,000÷5=91,000원. 송달료 5,940×4×2=47,520원, 합계 138,520원 |
| 본 | TC14 | 화해신청 · 소가 30만 원 — 1/5 후 최소 1,000원 | appliedRule=oneFifth, baseFilingFee=1500, filingFee=1000, serviceFee=47520, totalCost=48520, smallCaseExceeded=False | base 1,500→÷5=300→최소 1,000원. 송달료 47,520원, 합계 48,520원 |
| 본 | TC15 | 가압류 · 소가 1억 원 · 당사자 2명 — 정액 1만 원 | appliedRule=fixed10000, baseFilingFee=455000, filingFee=10000, serviceFee=35640, totalCost=45640, smallCaseExceeded=False | §9② 정액 10,000원. 송달료 5,940×3×2=35,640원, 합계 45,640원 |
| 본 | TC16 | 가압류 · 당사자 1명 | appliedRule=fixed10000, baseFilingFee=455000, filingFee=10000, serviceFee=17820, totalCost=27820, smallCaseExceeded=False | 인지 10,000원. 송달료 5,940×3×1=17,820원, 합계 27,820원 |
| 본 | TC17 | 임시의 지위 가처분 · 소가 1억 원 — 본안 1/2 | appliedRule=halfCap500000, baseFilingFee=455000, filingFee=227500, serviceFee=95040, totalCost=322540, smallCaseExceeded=False | base 455,000÷2=227,500원(상한 미달). 송달료 5,940×8×2=95,040원, 합계 322,540원 |
| 본 | TC18 | 가처분 · 소가 2억 5,000만 원 — 상한 50만 원 | appliedRule=halfCap500000, baseFilingFee=1055000, filingFee=500000, serviceFee=95040, totalCost=595040, smallCaseExceeded=False | base 1,055,000÷2=527,500→상한 500,000원. 송달료 95,040원, 합계 595,040원 |
| 본 | TC19 | 가처분 · 소가 2억 원 — 상한 미달 | appliedRule=halfCap500000, baseFilingFee=855000, filingFee=427500, serviceFee=95040, totalCost=522540, smallCaseExceeded=False | base 855,000÷2=427,500원. 송달료 95,040원, 합계 522,540원 |
| 본 | TC20 | 소가 20만 원 — 1,000원 경계 | appliedRule=standard, baseFilingFee=1000, filingFee=1000, serviceFee=178200, totalCost=179200, smallCaseExceeded=False | 200,000×0.5%=1,000원. 송달료 178,200원, 합계 179,200원 |
| 본 | TC21 | 소가 199,999원 — 1천 원 미만은 최소 1,000원 | appliedRule=standard, baseFilingFee=1000, filingFee=1000, serviceFee=178200, totalCost=179200, smallCaseExceeded=False | 199,999×0.5%=999.995→floor 999 <1,000 → 최소 1,000원. 송달료 178,200원, 합계 179,200원 |
| 본 | TC22 | 소가 25만 원 — 100원 미만 절사 | appliedRule=standard, baseFilingFee=1200, filingFee=1200, serviceFee=178200, totalCost=179400, smallCaseExceeded=False | 250,000×0.5%=1,250→floor 100=1,200원. 송달료 178,200원, 합계 179,400원 |
| 본 | TC23 | 소가 9,999,999원 — 1천만 원 직전(0.45% 구간) | appliedRule=standard, baseFilingFee=49900, filingFee=49900, serviceFee=178200, totalCost=228100, smallCaseExceeded=False | 9,999,999×0.45%=44,999.9955+5,000=49,999.9955→49,999→49,900원. 송달료 178,200원, 합계 228,100원 |
| 본 | TC24 | 소가 1억 원 경계 vs 9,999만 9,999원 | appliedRule=standard, baseFilingFee=454900, filingFee=454900, serviceFee=178200, totalCost=633100, smallCaseExceeded=False | 99,999,999×0.45%=449,999.9955+5,000=454,999.9955→454,999→454,900원. 1억 원(455,000원)과 100원 차이, 합계 633,100원 |
| 본 | TC25 | 소가 9억 9,999만 9,999원 — 10억 직전(0.4% 구간) | appliedRule=standard, baseFilingFee=4054900, filingFee=4054900, serviceFee=178200, totalCost=4233100, smallCaseExceeded=False | 999,999,999×0.4%=3,999,999.996+55,000=4,054,999.996→4,054,900원. 송달료 178,200원, 합계 4,233,100원 |
| 본 | TC26 | 소가 10억 원 — 경계(0.35%+555,000) | appliedRule=standard, baseFilingFee=4055000, filingFee=4055000, serviceFee=178200, totalCost=4233200, smallCaseExceeded=False | 10억×0.35%+555,000=4,055,000원. 송달료 178,200원, 합계 4,233,200원 |
| 본 | TC27 | 소가 1조 원 — 상한 | appliedRule=standard, baseFilingFee=3500555000, filingFee=3500555000, serviceFee=178200, totalCost=3500733200, smallCaseExceeded=False | 1조×0.35%+555,000=3,500,555,000원. 송달료 178,200원, 합계 3,500,733,200원 |
| 본 | TC28 | 당사자 수 보정 — 0은 1명, 99는 10명, 2.9는 2명 | appliedRule=standard, baseFilingFee=455000, filingFee=455000, serviceFee=89100, totalCost=544100, smallCaseExceeded=False | partyCount 0→1명: 송달료 5,940×15×1=89,100원, 합계 455,000+89,100=544,100원 |
| 본 | TC29 | 소가 음수 — 0으로 보정 후 최소 1,000원 | appliedRule=standard, baseFilingFee=1000, filingFee=1000, serviceFee=178200, totalCost=179200, smallCaseExceeded=False | claim 0→인지 최소 1,000원, 송달료 178,200원, 합계 179,200원 |
| 본 | TC30 | 알 수 없는 사건 유형 — 1심 단독으로 보정 | appliedRule=standard, baseFilingFee=455000, filingFee=455000, serviceFee=178200, totalCost=633200, smallCaseExceeded=False | caseType→first-sole: 인지 455,000원, 송달료 178,200원, 합계 633,200원(TC1과 동일) |
| 본 | TC31 | 쉼표 문자열 소가·당사자 수 초과 보정 | appliedRule=standard, baseFilingFee=4055000, filingFee=4055000, serviceFee=891000, totalCost=4946000, smallCaseExceeded=False | "1,000,000,000"→10억(4,055,000원), party 99→10명: 송달료 5,940×15×10=891,000원, 합계 4,946,000원 |
| 보충 | SC1 | 항소장 · 소가 0원 — 최소 1,000원 × 1.5 | appliedRule=x1_5, baseFilingFee=1000, filingFee=1500, serviceFee=142560, totalCost=144060, smallCaseExceeded=False | base 최소 1,000원 ×1.5=1,500원. 송달료 142,560원, 합계 144,060원 |
| 보충 | SC2 | 지급명령 · 소가 1,234,500원 — 1/10 절사 | appliedRule=oneTenth, baseFilingFee=6100, filingFee=1000, serviceFee=71280, totalCost=72280, smallCaseExceeded=False | base 1,234,500×0.45%=5,555.25+5,000=10,555.25→10,500원. ÷10=1,050→1,000원. 송달료 71,280원, 합계 72,280원 |
| 보충 | SC3 | 당사자 수 2.9 — 소수점 버림 2명 | appliedRule=standard, baseFilingFee=50000, filingFee=50000, serviceFee=118800, totalCost=168800, smallCaseExceeded=False | party 2명: base 50,000원, 송달료 118,800원, 합계 168,800원 |
| 보충 | SC4 | 가처분 · 소가 1억 1원 — 1/2 절사 | appliedRule=halfCap500000, baseFilingFee=455000, filingFee=227500, serviceFee=95040, totalCost=322540, smallCaseExceeded=False | base 100,000,001×0.4%=400,000.004+55,000=455,000.004→455,000원. ÷2=227,500원, 송달료 95,040원, 합계 322,540원 |
| 보충 | SC5 | 화해신청 · 소가 1,200만 원 — 1/5 | appliedRule=oneFifth, baseFilingFee=59000, filingFee=11800, serviceFee=47520, totalCost=59320, smallCaseExceeded=False | base 12,000,000×0.45%=54,000+5,000=59,000원. ÷5=11,800원, 송달료 47,520원, 합계 59,320원 |

### 핵심 요약 비교표

**소가 1억 원·당사자 2명 기준 사건별 인지대와 송달료 (2027년)**

| 구분 | 민사 1심 소장 | 항소장 | 상고장 | 지급명령 | 화해신청 | 가압류 |
|---|---|---|---|---|---|---|
| 인지대 | 455,000원 | 682,500원 | 910,000원 | 45,500원 | 91,000원 | 10,000원 |
| 송달료(2명) | 178,200원 | 142,560원 | 95,040원 | 71,280원 | 47,520원 | 35,640원 |
| 합계 | 633,200원 | 825,060원 | 1,005,040원 | 116,780원 | 138,520원 | 45,640원 |

### 체크리스트

1. 인지대는 소가와 사건 유형으로 정해지며, 1천 원 미만은 1천 원·1천 원 이상은 100원 미만을 버립니다.
2. 송달료는 1회 5,940원에 별표1 회수와 당사자 수를 곱해 예납하고, 쓰고 남은 금액은 환급됩니다.
3. 소액사건은 소가 3,000만 원 이하이고, 가처분 인지대는 본안의 1/2·상한 50만 원입니다.

### FAQ

- **Q. 소가 1억 원 소송을 시작하면 인지대와 송달료는 얼마인가요?**
  A. 1심 단독(가단)에 당사자 2명이면 인지대 455,000원과 송달료 178,200원(5,940원×15회×2명)을 더해 633,200원입니다.
- **Q. 항소·상고·지급명령 때 인지대는 어떻게 달라지나요?**
  A. 항소장은 1심 인지액의 1.5배, 상고장은 2배입니다. 지급명령은 1/10, 화해신청은 1/5이고, 계산 후 1천 원 미만은 1천 원·100원 미만은 버립니다.
- **Q. 가압류와 가처분 인지대는 다른가요?**
  A. 가압류 신청은 소가와 관계없이 1만 원입니다. 임시의 지위를 정하기 위한 가처분은 본안 소송 인지액의 1/2이고 상한은 50만 원입니다.
- **Q. 송달료 1회 5,940원은 어떻게 정해졌나요?**
  A. 2027년 1월 1일부터 등기 수수료가 2,400원에서 2,700원으로 오르면서(과학기술정보통신부 고시 제2026-92호) e-Post 적용 사건의 1회 송달료가 5,640원에서 5,940원으로, e-Post 미적용은 5,420원에서 5,720원으로 올랐습니다. 여기에 별표1 회수와 당사자 수를 곱해 예납합니다.
- **Q. 소액사건 기준은 얼마인가요?**
  A. 소송목적의 값이 3,000만 원을 초과하지 않는 금전·대체물·유가증권 지급 제1심 민사사건입니다. 소가가 3,000만 원을 넘으면 소액사건이 아니므로 단독·합의 사건으로 접수해야 합니다.

### 주의 문구

- 이 계산기는 민사소송 등 인지법의 인지대와 일반 민사 사건의 송달료 예납액만 계산합니다. 가사·행정·특허·회생·파산 사건과 변호사보수·감정료·집행비용은 다루지 않습니다.
- 송달료는 예납 후 실제 송달에 사용한 내역에 따라 정산·환급되므로, 이 금액은 접수 시 필요한 예납액입니다.
- 실제 접수 금액은 대법원 전자소송과 관할 법원의 납부 안내로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalCost` — 인지대 + 송달료 예납 합계
- 표시 항목: 인지대 + 송달료 합계(totalCost), 인지대(filingFee), 송달료 예납액(serviceFee), 당사자 1인당 회수(deliveryCountPerParty), 제2조 소장 기준 인지액(baseFilingFee)
- 하단 각주: 비공식 참고용 추정치 · 민사소송 등 인지법·대법원재판예규 제1950호·송달료 5,940원 기준 (기준일 2027-01-03) / dpick.net/calc/court-cost · 디픽넷
- 파일명 패턴: `dpick-court-cost-{totalCost}.png`
- 공유 문구: 소가 {claimAmount}원 · 민사 1심 → 인지대 {filingFee}원 + 송달료 {serviceFee}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/loan` 대출 월 상환액 계산기 — 대여금 청구 소송 전에 원금·이자를 계산해 청구 금액을 정하세요
- `/calc/rent-conversion` 전월세 전환율 계산기 — 보증금 반환 소송 전에 전환 월세를 확인
- `/calc/severance` 퇴직금 계산기 — 퇴직금 체불 소송 전에 체불액을 계산
- `/calc/salary` 연봉 실수령액 계산기 — 임금 체불 소송의 청구 금액 산정에 참고
- `/calc/medical-bill` 병원비·실손보험 계산기 — 손해배상 청구 시 치료비·보상금을 정리

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `CC-INJI-2` | 법제처 국가법령정보센터 | 민사소송 등 인지법 제2조(소장) | 시행 2025. 3. 1. [법률 제20003호, 2024. 1. 16., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000200&lsNm=%EB%AF%BC%EC%82%AC%EC%86%8C%EC%86%A1%20%EB%93%B1%20%EC%9D%B8%EC%A7%80%EB%B2%95&mode=11 | 200 | 6236 |
| `CC-INJI-3` | 법제처 국가법령정보센터 | 민사소송 등 인지법 제3조(항소장, 상고장) | 시행 2025. 3. 1. [법률 제20003호, 2024. 1. 16., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000300&lsNm=%EB%AF%BC%EC%82%AC%EC%86%8C%EC%86%A1%20%EB%93%B1%20%EC%9D%B8%EC%A7%80%EB%B2%95&mode=11 | 200 | 4647 |
| `CC-INJI-7` | 법제처 국가법령정보센터 | 민사소송 등 인지법 제7조(화해신청서 등) | 시행 2025. 3. 1. [법률 제20003호, 2024. 1. 16., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000700&lsNm=%EB%AF%BC%EC%82%AC%EC%86%8C%EC%86%A1%20%EB%93%B1%20%EC%9D%B8%EC%A7%80%EB%B2%95&mode=11 | 200 | 5181 |
| `CC-INJI-9` | 법제처 국가법령정보센터 | 민사소송 등 인지법 제9조(그 밖의 신청서) | 시행 2025. 3. 1. [법률 제20003호, 2024. 1. 16., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000900&lsNm=%EB%AF%BC%EC%82%AC%EC%86%8C%EC%86%A1%20%EB%93%B1%20%EC%9D%B8%EC%A7%80%EB%B2%95&mode=11 | 200 | 7934 |
| `CC-SONGDAL-RULE` | 법제처 국가법령정보센터 (대법원규칙) | 송달료규칙 | 시행 2023. 1. 1. [대법원규칙 제3066호, 2022. 9. 29., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&lsNm=%EC%86%A1%EB%8B%AC%EB%A3%8C%20%EA%B7%9C%EC%B9%99&mode=11 | 200 | 24644 |
| `CC-COURT-EXAM` | 법제처 국가법령정보센터 (대법원재판예규) | 송달료규칙의 시행에 따른 업무처리요령(재일 87-4) | 시행 2026. 3. 1. [대법원재판예규 제1950호, 2026. 2. 26., 일부개정] | https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2200000108591 | 200 | 163641 |
| `CC-COURT-EXAM-BYEOLPYO1` | 법제처 국가법령정보센터 (대법원재판예규) | [별표 1] 적용대상사건 및 당사자 1인당 송달료납부기준 (HWP 첨부) | 대법원재판예규 제1950호 [별표 1] | https://www.law.go.kr/LSW/flDownload.do?flSeq=162015281 | 200 | 22016 |
| `CC-SCOURT-FEE` | 대법원 전국법원소식 | 1회 송달료 기준금액 변경 안내 (2026. 9. 28.) — 종전 기준 2026.7.1.~2026.12.31. | 게시 2026. 9. 28. (2026. 7. 1.부터 적용, 2026. 12. 31.까지) | https://www.scourt.go.kr/portal/dcboard/DcNewsViewAction.work?cbub_code=000600&gubun=41&seqnum=20986 | 200 | 61889 |
| `CC-UJB-NOTICE` | 의정부지방법원 새소식 | 1회 송달료 기준금액 인상 안내 (2026. 12. 28.) | 게시 2026. 12. 28. (2027. 1. 1.부터 적용) | https://uijeongbu.scourt.go.kr/dcboard/new/DcNewsViewAction.work?cbub_code=000214&gubun=41&pageIndex=1&searchWord=&seqnum=21727 | 200 | 27460 |
| `CC-SCOURT-LIST` | 대법원 전국법원소식 | 1회 송달료 기준금액 인상 안내 — 의정부지방법원 (2026. 12. 28.) | 게시 2026. 12. 28. | https://www.scourt.go.kr/portal/dcboard/DcNewsViewAction.work?cbub_code=000214&gubun=41&seqnum=21727 | 200 | 53428 |
| `CC-MSIT-2026-92` | 과학기술정보통신부 | (과학기술정보통신부고시 제2026-92호) 국내 통상우편요금 및 우편이용에 관한 수수료 고시 일부 개정 | 게시 2026. 12. 31. (2027. 1. 1. 시행) | https://www.msit.go.kr/bbs/view.do?bbsSeqNo=83&mId=108&mPid=103&nttSeqNo=3186488&sCode=user | 200 | 140284 |
| `CC-MSIT-2026-92-MD` | 과학기술정보통신부 | 과학기술정보통신부고시 제2026-92호 개정이유 및 주요내용·개정고시 전문 (MD 첨부) | 게시 2026. 12. 31. (2027. 1. 1. 시행) | https://www.msit.go.kr/ssm/file/fileDown.do?atchFileNo=56142&fileOrd=4 | 200 | 10307 |
| `CC-SMALL-RULE` | 법제처 국가법령정보센터 (대법원규칙) | 소액사건심판규칙 제1조의2(소액사건의 범위) | 시행 2017. 1. 1. [대법원규칙 제2694호, 2016. 11. 29., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&lsNm=%EC%86%8C%EC%95%A1%EC%82%AC%EA%B1%B4%EC%8B%AC%ED%8C%90%EA%B7%9C%EC%B9%99&mode=11 | 200 | 12890 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **1회 송달료 5,940원(e-Post 적용, 2027.1.1.~)·미적용 5,720원** — 의정부지방법원 2026.12.28. 공지·과학기술정보통신부 고시 제2026-92호 확인 — 우편요금 고시 개정 시 변동 (영향: F5, 후속: 1회 송달료 기준금액 변경 공지 시 상수 교체)
- **별표1 당사자 1인당 송달료 회수** — 대법원재판예규 제1950호(시행 2026.3.1.) 별표1 확인 (영향: F4, 후속: 재판예규 개정 시 회수표 갱신)
- **인지법 개정(시행 2025.3.1. 법률 제20003호)** — 현행 조문 확인 (영향: F1~F3, 후속: 요율·배율 개정 여부 모니터링)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=77, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 29종 + 스테이징 신규 16종 → 반영 시 32종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. lotto-tax는 §84 제2호 분할 지급 합계액 기준·구입비 1,000원 필요경비·10원 절사, overtime-pay는 2028년 최저임금 고시 후 상수 교체, court-cost는 1회 송달료 기준금액(2027.1.1.~ 5,940원)·별표1 회수 변경 공지 시 상수 교체
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 전화번호 0 · 주민번호 0
- 최종 검사 시각: 2027-01-03 05:05 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack6-20270102.json`
- `data/dpick-calc-omni-pack6-20270102.md`
