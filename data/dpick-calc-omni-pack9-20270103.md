# 🧮 Omni형 신규 고의도 계산기 9차 팩(3종) — 2027 최신 법령·세율 실측 (v9.1) 스테이징

- **packId**: `dpick-calc-omni-pack9-20270103` · **version**: `2027-01-03.9.1`
- **generatedAtKst**: 2027-01-03 06:09 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·상속·세무 계산기 확장) — 1~7차 팩에 이은 9차(8차 병렬)
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 0. 변경 이력 — 2027-01-03.9.1 (이전 2027-01-03.7.1, `a9a3b1f833a7`)

### 2027-01-03.9.1 · Omni 고의도 계산기 9차 3종 신규 스테이징 (2027 최신 법령·세율 실측)

| 계산기 | 요약 |
|---|---|
| `securities-transaction-tax` — 증권거래세·농어촌특별세 계산기 | 증권거래세법 §7·§8, 시행령 §5(유가증권 0.05%·코넥스 0.10%·코스닥·금융투자협회 0.20%·장외 0.35%)와 농어촌특별세법 §5①5호·시행령 §5(유가증권시장 0.15%) 기준으로 시장별 세액, 세후 정산금액, 세후 실현손익, 본전 매도금액을 계산. |
| `forced-heirship` — 유류분 계산기 | 민법 §1112(형제자매 제4호 삭제)·§1113·§1114·§1115(2026.3.17. 개정 가액 지급)·§1117 기준으로 법정상속분·유류분액·기초재산·부족액을 계산. 배우자 5할 가산, 제3자 증여 1년, 특별수익·순상속분 차감. |
| `sme-hire-tax-credit` — 중소기업 취업자 소득세 감면 계산기 | 조세특례제한법 §30①(2027.1.1. 시행)의 권역별 감면율·감면기간(청년 90%·5/6/7/10년, 청년 외 70/75/80/90%·3년), 과세기간별 200만 원 한도, 남은 기간 총 감면액을 계산. |

- 품질 가드: 비과세·면제·0원 분기에서 net/실수령/최종금액 계열 필드가 0으로 덮이지 않는지 검증 — 증권거래세 세금 0원(매도 100원·2,000원 경계)에도 세후 정산금 유지·손실 매도에도 과세 유지, 유류분 형제자매·권리자 아님 분기에서 유류분 0이어도 기초재산 유지·부족액 0이어도 유류분액 유지, 중소기업 감면 산출세액 0원·감면기간 종료·한도 적용 분기에서 감면율·기간·연간 감면세액·한도 전 세액 유지 테스트 포함.
- 검증 요약: 테스트 108/108 통과(오차 0원), JS↔Python 교차검증 2016필드 불일치 0, fuzz 1800입력 33600필드 불일치 0, 공식 출처 28/28 HTTP 200, 앵커 60/60 일치

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-03 06:09 KST
- 한국어 계산기 **29종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, rental-income-tax, retirement-income-tax, salary, severance, transfer-tax, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/calc?lang=en HTML에서 확인)
- 기존 신규 계산기 스펙 28종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified, transfer-tax, retirement-income-tax, rental-income-tax, lotto-tax, overtime-pay, court-cost, maternity-pay, basic-livelihood, nps-timing, dismissal-notice-pay, sick-leave-benefit, property-tax

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `securities-transaction-tax` | 증권거래세·농어촌특별세 계산기 | `/calc/securities-transaction-tax` | 라이브·기존 스펙 중복 0 · 증권거래세법 시행령 §5·농어촌특별세법 §5①5호로 시장별 세율 고정 · Suggest "증권거래세 계산기" |
| 2 | `forced-heirship` | 유류분 계산기 | `/calc/forced-heirship` | 라이브·기존 스펙 중복 0 · 민법 §1112 제4호 삭제·§1115 가액 지급(2026.3.17. 개정) 고정 · Suggest "유류분 계산기" |
| 3 | `sme-hire-tax-credit` | 중소기업 취업자 소득세 감면 계산기 | `/calc/sme-hire-tax-credit` | 라이브·기존 스펙 중복 0 · 조세특례제한법 §30① 2027.1.1. 시행 개정으로 권역별 감면율·기간 고정 · Suggest "중소기업 취업자 소득세 감면" |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 증권거래세·농어촌특별세 계산기 (securities-transaction-tax) | 선정 (1순위) | 라이브·기존 스펙 0건. 증권거래세법 §7·§8, 같은 법 시행령 §5(유가증권 1만분의 5·코넥스 1만분의 10·코스닥·금융투자협회 1만분의 20), 농어촌특별세법 §5①5호·시행령 §5①(유가증권시장 1만분의 15)가 2027-01-03 현재 현행으로 고정. 2026년 환원 세율이 2027년에도 유지. Suggest "증권거래세 계산기·주식 매도 세금·코스피 증권거래세". |
| 유류분 계산기 (forced-heirship) | 선정 (2순위) | 라이브·기존 스펙 0건(라이브 gift-tax는 증여세, pack1 inheritance-tax는 상속세로 의도가 다름). 민법 §1112(형제자매 제4호 삭제)·§1113·§1114·§1115(2026.3.17. 개정 가액 지급)·§1117과 법률 제21454호 부칙으로 2027년 현행 수식 고정. Suggest "유류분 계산기·유류분 비율·유류분 반환청구". |
| 중소기업 취업자 소득세 감면 계산기 (sme-hire-tax-credit) | 선정 (3순위) | 라이브·기존 스펙 0건(라이브 year-end-refund는 연말정산 전체 환급액, salary는 실수령액으로 의도가 다름). 조세특례제한법 §30①이 2027.1.1. 시행 개정(법률 제22152호)으로 권역별 청년 5~10년·청년 외 70~90%, 한도 200만 원을 확정. Suggest "중소기업 취업자 소득세 감면·중소기업 소득세 감면 계산기·청년 중소기업 감면". |
| 기초연금 계산기 | 제외 — 2027 수치 미확정 | 2026년 기준연금액 349,700원·선정기준액은 보건복지부고시 제2026-156호로 확인되나, 2027년 기준연금액·선정기준액 고시와 기초연금법 개정안이 2027-01-03 현재 미확정 — 2027년 수치를 고정할 수 없어 차기 후보로 보류. |
| 종합부동산세 계산기 | 제외 — 시행령 미확정·차기 후보 | 종합부동산세법 2027.1.1. 시행 개정(법률 제22153호)으로 1세대 1주택 거주 14억·단일세율 개편은 확인되나, 공정시장가액비율 시행령 개정과 거주·공제 세부 기준이 2027-01-03 현재 미확정 — 차기 팩 후보로 보류. |
| 4대보험료·건강보험료 계산기 | 제외 — 라이브 중복 | 라이브 /calc/salary가 2027년 4대보험 요율(국민연금 5.0%, 건강보험 3.595%, 장기요양 13.90%)로 이미 계산 — 같은 산식·의도 중복. |
| 프리랜서 2.2% 원천징수 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 freelance-tax(3.3%)가 스펙만 있고 라이브 미반영 — 5~7차 팩과 같은 기준으로 중복 제외. |
| 재산세·산재 휴업급여·해고예고수당 계산기 | 제외 — pack8 병렬 제작 중복 | 병렬 제작 중인 pack8의 property-tax·sick-leave-benefit·dismissal-notice-pay 3종과 겹침 — 중복 방지를 위해 제외. |
| 출산휴가 급여·기초생활수급자·국민연금 조기·연기 계산기 | 제외 — pack7 중복 | pack7(maternity-pay·basic-livelihood·nps-timing)로 이미 스테이징. |
| 로또 당첨금 세금·연장근로수당·민사소송 인지대 계산기 | 제외 — pack6 중복 | pack6(lotto-tax·overtime-pay·court-cost)으로 이미 스테이징. |
| 양육비 산정기준표 계산기 | 제외 — 수치 고정 한계 | 현행 2021년 양육비 산정기준표(2022.3.1. 시행)는 2027년 개정이 없고, 가감 요소가 법원 재량이어서 단일 수치 고정이 어려워 차기 후보로 보류. |
| 실업급여·퇴직금·연봉 실수령액·양도소득세·증여세 계산기 | 제외 — 라이브 중복 | 라이브 /calc/unemployment·severance·salary·transfer-tax·gift-tax가 이미 제공. |
| 상속세·부동산 중개보수·근로장려금 계산기 | 제외 — 기존 스펙 중복 | pack1 inheritance-tax·brokerage-fee·eitc로 이미 스테이징. |

중복 0건 근거: 선정 3종의 id(securities-transaction-tax·forced-heirship·sme-hire-tax-credit)와 slug(/calc/securities-transaction-tax·/calc/forced-heirship·/calc/sme-hire-tax-credit)가 라이브 한국어 계산기 29종·영문 계산기 40개·기존 신규 스펙 28종(pack1~8 포함)·2026-12-23 로컬 스펙 배치 어디에도 없음(대소문자 무시 완전 일치 0건).

### Google Suggest 검색 수요 근거

- `증권거래세 계산기` → "증권거래세 계산기"
- `증권거래세율 2027` → (자동완성 없음)
- `주식 매도 세금` → "주식 매도 세금", "주식 매도 세금 계산기", "주식 매도 세금 계산", "주식 매도 세금 수수료", "주식 매도 세금 기준", "주식 매도 세금 디시", "주식 매도 세금 신고", "국내 주식 매도 세금"
- `코스피 증권거래세` → "코스피 증권거래세", "코스피 증권거래세율", "코스피 코스닥 증권거래세"
- `농어촌특별세 0.15%` → "농어촌특별세", "농어촌특별세법", "농어촌특별세 과세대상", "농어촌특별세 세율", "농어촌특별세법 시행령", "농어촌특별세란", "농어촌특별세 영어로", "농어촌특별세 계산"
- `코스닥 증권거래세` → "코스닥 증권거래세", "코스닥 증권거래세율", "코스피 코스닥 증권거래세"
- `유류분 계산기` → "유류분 계산기"
- `유류분 비율` → "유류분 비율", "유류분 비율 계산", "유류분 청구 비율", "유류분 제도 비율", "유류분 반환 청구 비율", "유류분 소송 비율", "상속 유류분 비율", "배우자 유류분 비율"
- `유류분 반환청구` → "유류분 반환청구", "유류분 반환청구 소멸시효", "유류분 반환청구권", "유류분 반환청구 소멸시효 10년", "유류분 반환청구소송", "유류분 반환청구 폐지", "유류분 반환청구 뜻", "유류분 반환청구권 소멸시효"
- `형제자매 유류분 폐지` → "형제자매 유류분 폐지", "형제자매 유류분", "형제자매 유류분 폐지 언제 부터", "형제자매 유류분이란", "형제자매 유류분 위헌", "형제자매 유류분 청구권 전면 폐지", "형제자매 유류분 청구", "형제자매 상속 유류분"
- `유류분 기초재산` → "유류분 기초재산", "유류분 산정 기초재산"
- `유류분 부족액` → "유류분 부족액", "유류분 부족액 계산식", "유류분 부족액 지문", "유류분 부족액 계산", "유류분 부족액 뜻"
- `중소기업 취업자 소득세 감면` → "중소기업 취업자 소득세 감면신청서", "중소기업 취업자 소득세 감면", "중소기업 취업자 소득세 감면신청서 작성법", "중소기업 취업자 소득세 감면 대상 확인", "중소기업 취업자 소득세 감면 신청 방법", "중소기업 취업자 소득세 감면신청서 작성법 예시", "중소기업 취업자 소득세 감면 신청", "중소기업 취업자 소득세 감면 대상 명세서"
- `중소기업 소득세 감면 계산기` → "중소기업 소득세 감면 계산기", "중소기업 취업자 소득세 감면 신청서 계산기", "중소기업 취업자 소득세 감면 계산기", "중소기업 소득세 감면 금액 계산기", "중소기업 소득세 감면 실수령액 계산기", "중소기업 소득세 감면 연령 계산기", "중소기업 소득세 감면 기간 계산기", "중소기업 소득세 감면 신청서 계산기"
- `청년 중소기업 감면` → "청년 중소기업 감면", "청년 창업 중소기업 세액 감면", "청년 중소기업 취업자 소득세 감면", "중소기업 청년 소득세 감면", "중소기업 청년 소득세 감면 신청서", "중소기업 청년 소득세 감면 대상자 확인", "중소기업 청년 소득세 감면 연말정산 환급", "중소기업 청년 소득세 감면 확인방법"
- `지방 중소기업 소득세 감면` → "중소기업 소득세 감면 지방 소득세", "중소기업 특별 세액 감면 지방 소득세", "중소기업 취업자 소득세 감면 지방 소득세"
- `감면 한도 200만원` → "중소기업 소득세 감면 한도", "중소기업 취업자 소득세 감면 한도", "중소기업 취업자 소득세 감면 신청서 한도 수정", "중소기업 취업 청년 소득세 감면 한도", "청년 중소기업 소득세 감면 한도"
- `중소기업 취업자 감면 기간` → "중소기업 취업자 감면 기간", "중소기업 취업자 감면 기간 종료일", "중소기업 취업자 감면 기간 조회", "중소기업 취업자 소득세 감면 기간", "중소기업 취업자 소득세 감면 기간 확인", "중소기업 취업자 소득세 감면 신청 기간", "중소기업 취업자 소득세 감면 기간 계산", "중소기업 취업자 소득세 감면 경정청구 기간"

## 2. 검산·출처 요약

- **테스트**: 108개(본 90 + 보충 18) · 통과 **108/108** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 2016개)
- **무작위·경계 fuzz 교차검증**: 1800입력 · 33600필드 · 불일치 **0** (seed 20270103)
- **출처**: 28개 전량 HTTP 200 (2027-01-03 06:09 KST)
- **앵커 검증**: 60/60 일치 (표 이미지 판독 1건 별도)
- **관련 계산기 링크**: 10/10 HTTP 200
- **품질 가드(면제·0원 분기 net 보존)**: 증권거래세 세금 0원 정산 유지 True · 손실 과세 유지 True · 취득가액 0 유지 True · 유류분 권리자 아님 기초재산 유지 True · 부족액 0 유류분액 유지 True · 감면 산출세액 0 유지 True · 감면기간 종료 유지 True · 한도 적용 유지 True
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `securities-transaction-tax` | 1442 | 12 | 5 | 4 | 1 | 36/36 | 11/11 |
| `forced-heirship` | 1487 | 12 | 5 | 4 | 1 | 36/36 | 12/12 |
| `sme-hire-tax-credit` | 1470 | 13 | 5 | 4 | 1 | 36/36 | 5/5 |

---

## 1) 2027 증권거래세 계산기 — 코스피 0.05%+농특세 0.15%, 코스닥 0.20%·매도 정산금까지 (`securities-transaction-tax`)

- **라우트**: `/calc/securities-transaction-tax` · 영문 `/en/calc/securities-transaction-tax` · 해시 `#calc-securities-transaction-tax`
- **seoTitle** (52자): 2027 증권거래세 계산기 — 코스피 0.05%+농특세 0.15%·코스닥 0.20% | 디픽넷
- **seoDescription** (103자): 2027년 주식 매도 세금을 계산합니다. 코스피 증권거래세 0.05%+농어촌특별세 0.15%, 코스닥 0.20%, 코넥스 0.10%, 장외 0.35%, 세후 정산금과 본전 매도금액까지.
- **oneLiner**: 매도 금액과 시장(코스피·코스닥·코넥스·K-OTC·장외)을 넣으면 증권거래세와 농어촌특별세, 세후 정산금액, 취득가액 기준 세후 실현손익과 본전 매도금액까지 계산합니다.
- **본문 글자(공백 제외)**: 1442자 (with spaces 1737) · 문단 12 · FAQ 5 · 체크리스트 4 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `market` | 양도 시장 | segment | - | kospi | -~- | 매도한 주식이 거래된 시장을 고르세요. 유가증권시장만 증권거래세 0.05%에 농어촌특별세 0.15%가 따로 붙고, 나머지 시장은 증권거래세만 부과됩니다. |
| `sellAmount` | 매도 금액 (체결 금액) | text | 원 | 10000000 | 0~1000000000000 | 증권거래세는 양도차익이 아니라 매도 금액 전체에 부과됩니다. 수수료를 빼기 전 체결 금액을 넣으세요. |
| `feeAmount` | 증권사 수수료 (선택) | text | 원 | 0 | 0~100000000 | 매매 수수료와 제세금 외 비용을 넣으면 세후 정산금액에서 함께 차감합니다. 모르면 0으로 두세요. |
| `costBasis` | 매수 금액·취득가액 (선택) | text | 원 | 0 | 0~1000000000000 | 취득가액을 넣으면 세후 실현손익과 세금·수수료를 감안한 본전 매도금액을 계산합니다. 0이면 손익·본전 계산을 표시하지 않습니다. |

- `market` 선택값: kospi=유가증권시장(코스피) · 0.05%+농특세 0.15% / kosdaq=코스닥시장 · 0.20% / konex=코넥스시장 · 0.10% / k-otc=K-OTC(금융투자협회) · 0.20% / otc=그 밖의 장외거래(비상장주식 등) · 0.35%

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_stt` | sttAmount = floor(sellAmount × sttRatePermyriad ÷ 10000) | 증권거래세법 §8·시행령 §5의 시장별 세율을 양도가액에 곱해 원 미만 절사. |
| `F2_agri` | agriTaxAmount = floor(sellAmount × agriRatePermyriad ÷ 10000) — 유가증권시장만 15 | 농어촌특별세법 §5①5호·시행령 §5①. 증권거래세 과세표준에 산입하지 않고 따로 계산(시행령 §5③). |
| `F3_total` | totalTaxAmount = sttAmount + agriTaxAmount; totalRatePermyriad = sttRatePermyriad + agriRatePermyriad | 코스피·코스닥은 합계 1만분의 20(0.20%)으로 같고, 코넥스 0.10%, 장외 0.35%. |
| `F4_net` | netProceeds = sellAmount − totalTaxAmount − feeAmount | 매도 대금에서 세금과 수수료를 뺀 세후 정산금액. |
| `F5_gain` | realizedGainBeforeTax = sellAmount − costBasis − feeAmount; realizedGainAfterTax = netProceeds − costBasis | 취득가액 입력 시 세전·세후 실현손익. 손실이어도 세금은 매도 금액에 부과. |
| `F6_breakeven` | breakEvenSellAmount = ceil((costBasis + feeAmount) × 10000 ÷ (10000 − totalRatePermyriad)) | 세금·수수료를 내고도 취득가액을 회수하는 최소 매도 금액. 취득가액 0이면 0. |
| `F7_effective` | effectiveRatePct = round2(totalTaxAmount ÷ sellAmount × 100) | 매도 금액 대비 실제 세부담률(소수 둘째 자리 사사오입). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 코스피 1,000만 원 매도·수수료 0 — 5,000+15,000=20,000원 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=9980000 | stt 5,000, agri 15,000, total 20,000, 실효 0.2%, 정산 9,980,000 |
| 본 | TC2 | 코스닥 1,000만 원 — 증권거래세 20,000원 | sttAmount=20000, agriTaxAmount=0, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=9980000 | stt 20,000, agri 0, total 20,000, 정산 9,980,000 |
| 본 | TC3 | 코넥스 1,000만 원 — 0.10% 10,000원 | sttAmount=10000, agriTaxAmount=0, totalTaxAmount=10000, effectiveRatePct=0.1, netProceeds=9990000, realizedGainAfterTax=9990000 | stt 10,000, total 10,000, 정산 9,990,000 |
| 본 | TC4 | K-OTC 1,000만 원 — 0.20% 20,000원 | sttAmount=20000, agriTaxAmount=0, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=9980000 | stt 20,000, agri 0, 정산 9,980,000 |
| 본 | TC5 | 장외거래 1,000만 원 — 기본세율 0.35% 35,000원 | sttAmount=35000, agriTaxAmount=0, totalTaxAmount=35000, effectiveRatePct=0.35, netProceeds=9965000, realizedGainAfterTax=9965000 | stt 35,000, 총 35,000, 실효 0.35%, 정산 9,965,000 |
| 본 | TC6 | 코스피 1억 원 — 50,000+150,000=200,000원 | sttAmount=50000, agriTaxAmount=150000, totalTaxAmount=200000, effectiveRatePct=0.2, netProceeds=99800000, realizedGainAfterTax=99800000 | stt 50,000, agri 150,000, total 200,000, 정산 99,800,000 |
| 본 | TC7 | 코스피 1,000만 원·수수료 15,000·취득가액 800만 원 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9965000, realizedGainAfterTax=1965000 | 세후 정산 9,965,000, 세후 손익 1,965,000, 본전 8,031,063 |
| 본 | TC8 | 코스닥 1,000만 원·수수료 15,000·취득가액 800만 원 | sttAmount=20000, agriTaxAmount=0, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9965000, realizedGainAfterTax=1965000 | 세후 정산 9,965,000, 세후 손익 1,965,000, 본전 8,031,063(합계세율 동일) |
| 본 | TC9 | 코넥스 12,345,678원 — 원 미만 절사 12,345원 | sttAmount=12345, agriTaxAmount=0, totalTaxAmount=12345, effectiveRatePct=0.1, netProceeds=12333333, realizedGainAfterTax=12333333 | stt 12,345, 정산 12,333,333, 실효 0.1% |
| 본 | TC10 | 코스피 12,345,678원 — 세목별 절사 6,172+18,518 | sttAmount=6172, agriTaxAmount=18518, totalTaxAmount=24690, effectiveRatePct=0.2, netProceeds=12320988, realizedGainAfterTax=12320988 | stt 6,172, agri 18,518, total 24,690, 정산 12,320,988 |
| 본 | TC11 | 코스피 0원 매도 — 세금 0, 정산 0 | sttAmount=0, agriTaxAmount=0, totalTaxAmount=0, effectiveRatePct=0, netProceeds=0, realizedGainAfterTax=0 | stt 0, agri 0, total 0, 정산 0, 실효 0 |
| 본 | TC12 | 코스피 100원 매도 — 세목별 세액 0, 정산 100원 유지 | sttAmount=0, agriTaxAmount=0, totalTaxAmount=0, effectiveRatePct=0.0, netProceeds=100, realizedGainAfterTax=100 | stt 0, agri 0, total 0, 정산 100(0으로 덮지 않음) |
| 본 | TC13 | 코스피 2,000원 매도 — 증권거래세 0, 농특세 3원 | sttAmount=1, agriTaxAmount=3, totalTaxAmount=4, effectiveRatePct=0.2, netProceeds=1996, realizedGainAfterTax=1996 | stt 1(2000×5/10000=1.0), agri 3, total 4, 정산 1,996 |
| 본 | TC14 | 코스피 1,999원 매도 — 증권거래세 0, 농특세 2원 | sttAmount=0, agriTaxAmount=2, totalTaxAmount=2, effectiveRatePct=0.1, netProceeds=1997, realizedGainAfterTax=1997 | stt 0, agri 2, total 2, 정산 1,997 |
| 본 | TC15 | 코스피 1,000만 원·수수료 5,000·취득가액 1,200만 원 — 손실에도 과세 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9975000, realizedGainAfterTax=-2025000 | total 20,000, 정산 9,975,000, 세전손익 −2,005,000, 세후손익 −2,025,000, 본전 12,029,059 |
| 본 | TC16 | 장외 1억 원 — 350,000원 | sttAmount=350000, agriTaxAmount=0, totalTaxAmount=350000, effectiveRatePct=0.35, netProceeds=99650000, realizedGainAfterTax=99650000 | stt 350,000, 정산 99,650,000 |
| 본 | TC17 | 코스피 1조 원 — 상한 입력 | sttAmount=500000000, agriTaxAmount=1500000000, totalTaxAmount=2000000000, effectiveRatePct=0.2, netProceeds=998000000000, realizedGainAfterTax=998000000000 | stt 500,000,000, agri 1,500,000,000, total 2,000,000,000 |
| 본 | TC18 | 쉼표 문자열·잘못된 시장 보정 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=9980000 | market→kospi, sell 10,000,000 → TC1과 동일 |
| 본 | TC19 | 음수 입력 보정 | sttAmount=0, agriTaxAmount=0, totalTaxAmount=0, effectiveRatePct=0, netProceeds=0, realizedGainAfterTax=0 | 모두 0 → TC11과 동일 |
| 본 | TC20 | 코스피 1,000만 원·수수료만 3,000원 — 세금 있음 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9977000, realizedGainAfterTax=9977000 | total 20,000, 정산 9,977,000, hasCostBasis=false, 본전 0 |
| 본 | TC21 | 코스닥 1,000만 원·취득가액 1,050만 원 — 손실 | sttAmount=20000, agriTaxAmount=0, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=-520000 | 세후 손익 −520,000, 본전 10,521,043 |
| 본 | TC22 | 코넥스 1,000만 원·수수료 2,000·취득 900만 원 | sttAmount=10000, agriTaxAmount=0, totalTaxAmount=10000, effectiveRatePct=0.1, netProceeds=9988000, realizedGainAfterTax=988000 | total 10,000, 정산 9,988,000, 세후손익 988,000, 본전 9,011,012 |
| 본 | TC23 | K-OTC 5,000만 원 | sttAmount=100000, agriTaxAmount=0, totalTaxAmount=100000, effectiveRatePct=0.2, netProceeds=49900000, realizedGainAfterTax=49900000 | stt 100,000, 정산 49,900,000 |
| 본 | TC24 | 코스피 999,999,999원 — 세목별 절사 | sttAmount=499999, agriTaxAmount=1499999, totalTaxAmount=1999998, effectiveRatePct=0.2, netProceeds=998000001, realizedGainAfterTax=998000001 | stt floor(499,999.9995)=499,999, agri floor(1,499,999.9985)=1,499,999, total 1,999,998 |
| 본 | TC25 | 시장 값 대문자 KOSPI 정규화 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=9980000 | kospi로 정규화 → TC1과 동일 |
| 본 | TC26 | 코스피 1,000만 원·수수료 1억 원 — 정산 음수 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=-90020000, realizedGainAfterTax=-90020000 | total 20,000, 정산 −90,020,000 |
| 본 | TC27 | 장외 3,000원 — 1원 절사 | sttAmount=10, agriTaxAmount=0, totalTaxAmount=10, effectiveRatePct=0.33, netProceeds=2990, realizedGainAfterTax=2990 | stt floor(10.5)=10, 정산 2,990 |
| 본 | TC28 | 코스피 1,000만 원·취득 1,000만 원 — 본전 = 10,020,041 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=-20000 | 세후손익 −20,000, 본전 ceil(10,000,000×10000/9980)=10,020,041 |
| 본 | TC29 | 코스피 1,000만 원·수수료 9,999·취득 0 — 본전 0 유지 | sttAmount=5000, agriTaxAmount=15000, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9970001, realizedGainAfterTax=9970001 | 정산 9,970,001, hasCostBasis=false, breakEven 0 |
| 본 | TC30 | 소수 입력·문자열 혼합 보정 | sttAmount=20000, agriTaxAmount=0, totalTaxAmount=20000, effectiveRatePct=0.2, netProceeds=9980000, realizedGainAfterTax=9980000 | sell 10,000,000, fee 0, cost 0 → TC2와 동일 |
| 보충 | SC1 | 코스피 5,000만 원 | sttAmount=25000, agriTaxAmount=75000, totalTaxAmount=100000, effectiveRatePct=0.2, netProceeds=49900000, realizedGainAfterTax=49900000 | 25,000+75,000=100,000, 정산 49,900,000 |
| 보충 | SC2 | 코스닥 5,000만 원 | sttAmount=100000, agriTaxAmount=0, totalTaxAmount=100000, effectiveRatePct=0.2, netProceeds=49900000, realizedGainAfterTax=49900000 | stt 100,000, 정산 49,900,000 |
| 보충 | SC3 | 코넥스 5,000만 원 | sttAmount=50000, agriTaxAmount=0, totalTaxAmount=50000, effectiveRatePct=0.1, netProceeds=49950000, realizedGainAfterTax=49950000 | stt 50,000, 정산 49,950,000 |
| 보충 | SC4 | 코스피 250만 원·수수료 1,000·취득 200만 원 | sttAmount=1250, agriTaxAmount=3750, totalTaxAmount=5000, effectiveRatePct=0.2, netProceeds=2494000, realizedGainAfterTax=494000 | total 5,000, 정산 2,494,000, 세후손익 494,000, 본전 2,005,011 |
| 보충 | SC5 | 코스피 1,000원 매도 — 세금 0, 정산 1,000 | sttAmount=0, agriTaxAmount=1, totalTaxAmount=1, effectiveRatePct=0.1, netProceeds=999, realizedGainAfterTax=999 | stt 0, agri 1(1000×15/10000=1.5→1), total 1, 정산 999 |
| 보충 | SC6 | 장외 1억 원·수수료 50,000·취득 9,000만 원 | sttAmount=350000, agriTaxAmount=0, totalTaxAmount=350000, effectiveRatePct=0.35, netProceeds=99600000, realizedGainAfterTax=9600000 | total 350,000, 정산 99,600,000, 세후손익 9,600,000, 본전 90,366,282 |

### 핵심 요약 비교표

**2027년 시장별 증권거래세율과 1,000만 원 매도 시 세액**

| 시장 | 증권거래세 | 농어촌특별세 | 합계 세율 | 1,000만 원 세액 |
|---|---|---|---|---|
| 유가증권시장(코스피) | 0.05% | 0.15% | 0.20% | 20,000원 |
| 코스닥시장 | 0.20% | 없음 | 0.20% | 20,000원 |
| 코넥스시장 | 0.10% | 없음 | 0.10% | 10,000원 |
| K-OTC(금융투자협회) | 0.20% | 없음 | 0.20% | 20,000원 |
| 그 밖의 장외거래 | 0.35% | 없음 | 0.35% | 35,000원 |

### 체크리스트

1. 매도 전 증권사 매매명세서의 거래세 과세표준이 체결 금액인지 확인하세요.
2. 코스피는 증권거래세와 농어촌특별세가 두 줄로 나뉘어 찍히므로 합계가 0.20%인지 보세요.
3. 세율은 시행령 개정으로 바뀔 수 있어 연말·연초에 시행령 제5조 개정 여부를 확인하세요.
4. 매도 금액에서 세금과 수수료를 뺀 세후 정산금액이 실제 입금액과 맞는지 증권사 거래명세서와 대조하세요.

### FAQ

- **Q. 2027년 증권거래세율은 얼마인가요?**
  A. 코스피는 증권거래세 0.05%에 농어촌특별세 0.15%를 더해 0.20%, 코스닥과 K-OTC는 0.20%, 코넥스는 0.10%, 그 밖의 장외거래는 0.35%입니다.
- **Q. 1,000만 원어치 주식을 팔면 세금이 얼마인가요?**
  A. 코스피와 코스닥 모두 20,000원입니다. 코스피는 증권거래세 5,000원과 농어촌특별세 15,000원으로 나뉘고, 코스닥은 증권거래세 20,000원 한 줄로 부과됩니다.
- **Q. 손해를 보고 팔아도 세금을 내나요?**
  A. 네. 증권거래세는 양도차익이 아니라 매도 금액 전체에 부과됩니다. 양도소득세와 달리 손실에도 세금이 붙습니다.
- **Q. 코스피에 농어촌특별세가 붙는 이유는 무엇인가요?**
  A. 농어촌특별세법 제5조 제1항 제5호가 유가증권시장에서 거래된 증권의 양도가액에 1만분의 15를 부과하도록 정하고 있기 때문입니다.
- **Q. 본전 매도금액은 어떻게 계산되나요?**
  A. 취득가액과 수수료를 합한 금액을 (1−합계세율)로 나눠 올림한 금액입니다. 코스피·코스닥 0.20%라면 취득가액과 수수료 합계의 약 1.002배가 본전 매도금액이 됩니다.

### 주의 문구

- 이 계산기는 증권시장 매도분의 증권거래세·농어촌특별세만 계산하며 양도소득세, 금융투자소득세, 배당소득세는 포함하지 않습니다.
- 세목별 세액은 원 미만을 절사한 값으로, 실제 거래징수액은 증권사 매매명세서와 다를 수 있습니다.
- 증권거래세율은 시행령 사항이라 개정될 수 있으므로 매매 전 최신 시행령과 증권사 안내를 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalTaxAmount` — 총 세금
- 표시 항목: 총 세금(totalTaxAmount), 세후 정산금액(netProceeds), 실효세율(effectiveRatePct), 본전 매도금액(breakEvenSellAmount)
- 하단 각주: 비공식 참고용 추정치 · 증권거래세법 §7·§8, 시행령 §5, 농어촌특별세법 §5①5호 기준 (기준일 2027-01-03) / dpick.net/calc/securities-transaction-tax · 디픽넷
- 파일명 패턴: `dpick-securities-transaction-tax-{totalTaxAmount}.png`
- 공유 문구: {marketLabel} {sellAmount}원 매도 → 세금 {totalTaxAmount}원, 세후 {netProceeds}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/transfer-tax` 양도소득세 계산기 — 주식이 아닌 부동산 양도차익 세금과 비교
- `/calc/isa` ISA 계좌 세제 계산기 — 개인종합자산관리계좌의 비과세·분리과세 혜택 확인
- `/calc/deposit` 예·적금 이자 계산기 — 예금 이자에 붙는 이자소득세 15.4%와 비교
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 주식 매도 세금과 연간 세금 부담 함께 점검
- `/calc/retirement-income-tax` 2027 퇴직소득세 계산기 — 퇴직금·연금 수령 시 세금 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `SEC-LAW-3` | 법제처 국가법령정보센터 | 증권거래세법 제3조(납세의무자) | 시행 2022. 7. 1. [법률 제18724호, 2022. 1. 6., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000300000&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95&mode=11 | 200 | 5877 |
| `SEC-LAW-5` | 법제처 국가법령정보센터 | 증권거래세법 제5조(양도의 시기) | 시행 2022. 7. 1. [법률 제18724호, 2022. 1. 6., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000500000&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95&mode=11 | 200 | 4615 |
| `SEC-LAW-6` | 법제처 국가법령정보센터 | 증권거래세법 제6조(비과세양도) | 시행 2022. 7. 1. [법률 제18724호, 2022. 1. 6., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000600000&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95&mode=11 | 200 | 5404 |
| `SEC-LAW-7` | 법제처 국가법령정보센터 | 증권거래세법 제7조(과세표준) | 시행 2022. 7. 1. [법률 제18724호, 2022. 1. 6., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000700000&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95&mode=11 | 200 | 5995 |
| `SEC-LAW-8` | 법제처 국가법령정보센터 | 증권거래세법 제8조(세율) | 시행 2022. 7. 1. [법률 제18724호, 2022. 1. 6., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000800000&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95&mode=11 | 200 | 4867 |
| `SEC-LAW-9` | 법제처 국가법령정보센터 | 증권거래세법 제9조(거래징수) | 시행 2022. 7. 1. [법률 제18724호, 2022. 1. 6., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000900000&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95&mode=11 | 200 | 5235 |
| `SEC-LAW-DEC-5` | 법제처 국가법령정보센터 | 증권거래세법 시행령 제5조(탄력세율) | 시행 2026. 1. 1. [대통령령 제36001호, 2025. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000500&lsNm=%EC%A6%9D%EA%B6%8C%EA%B1%B0%EB%9E%98%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5609 |
| `SEC-AGRI-LAW-4` | 법제처 국가법령정보센터 | 농어촌특별세법 제4조(비과세) | 시행 2027. 1. 1. [법률 제22147호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000400000&lsNm=%EB%86%8D%EC%96%B4%EC%B4%8C%ED%8A%B9%EB%B3%84%EC%84%B8%EB%B2%95&mode=11 | 200 | 9581 |
| `SEC-AGRI-LAW-5` | 법제처 국가법령정보센터 | 농어촌특별세법 제5조(과세표준과 세율) | 시행 2027. 1. 1. [법률 제22147호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000500000&lsNm=%EB%86%8D%EC%96%B4%EC%B4%8C%ED%8A%B9%EB%B3%84%EC%84%B8%EB%B2%95&mode=11 | 200 | 7018 |
| `SEC-AGRI-IMG-5` | 법제처 국가법령정보센터 (제5조 표 이미지) | 농어촌특별세법 제5조 제1항 과세표준·세율 표 원문 이미지 (flSeq=147207925) | 시행 2027. 1. 1. [법률 제22147호] | https://www.law.go.kr/LSW/flDownload.do?flSeq=147207925 | 200 | 26901 |
| `SEC-AGRI-DEC-5` | 법제처 국가법령정보센터 | 농어촌특별세법 시행령 제5조(과세표준의 계산) | 시행 2027. 1. 1. [대통령령 제37050호, 2026. 12. 31., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000500&lsNm=%EB%86%8D%EC%96%B4%EC%B4%8C%ED%8A%B9%EB%B3%84%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 6155 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 증권거래세율 시행령 제5조** — 시행령 [시행 2026.1.1.] [대통령령 제36001호]의 탄력세율(유가증권 1만분의 5, 코넥스 1만분의 10, 코스닥·금융투자협회 1만분의 20)이 2027-01-03 현재 유지 — 2027년 개정 시행령 미확인 (영향: F1·F2, constants.markets, 후속: 시행령 제5조 개정 공포 시 세율표와 본문 갱신)
- **유가증권시장 농어촌특별세율** — 농어촌특별세법 §5①5호·표(flSeq=147207925) 1만분의 15 — 시행령 §5①이 대상을 유가증권시장으로 한정 (영향: F2, 후속: 농특세법 개정 시 표·본문 갱신)
- **장외거래 세율 구분** — 시행령 §5 제3호 나목(금융투자협회를 통한 양도 1만분의 20)과 그 밖의 장외거래(법 §8① 1만분의 35)를 구분 — 실제 거래 유형별 적용은 증권사·세무서 확인 필요 (영향: market 옵션, 후속: 장외거래 유형 안내 보강)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=79, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 유류분 계산기 — 형제자매 유류분 폐지·기초재산과 부족액, 2026 개정 민법 가액청구 (`forced-heirship`)

- **라우트**: `/calc/forced-heirship` · 영문 `/en/calc/forced-heirship` · 해시 `#calc-forced-heirship`
- **seoTitle** (37자): 2027 유류분 계산기 — 형제자매 폐지·기초재산·부족액 | 디픽넷
- **seoDescription** (99자): 유류분 부족액을 계산합니다. 직계비속·배우자 1/2, 직계존속 1/3, 형제자매 유류분 폐지, 기초재산(재산+증여−채무), 2026 개정 민법 가액 지급과 1년·10년 시효까지.
- **oneLiner**: 상속 구조와 청구권자, 상속재산·채무·증여액을 넣으면 법정상속분과 유류분 비율, 기초재산, 유류분액, 이미 받은 특별수익·순상속분을 뺀 부족액을 계산합니다.
- **본문 글자(공백 제외)**: 1487자 (with spaces 1833) · 문단 12 · FAQ 5 · 체크리스트 4 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `heirStructure` | 상속인 구성 | segment | - | spouse+children | -~- | 민법 제1000조 상속순위에 따라 실제 상속인 구성을 고르세요. 배우자는 1·2순위 상속인과 공동상속하고 5할을 가산합니다. |
| `claimant` | 유류분을 주장하는 사람 | segment | - | descendant | -~- | 상속인 구성에 없는 사람을 고르면 유류분권자가 아닌 것으로 판정합니다. 형제자매는 2024.4.25. 위헌 결정 이후 유류분이 없습니다. |
| `childCount` | 직계비속(자녀) 수 | text | 명 | 2 | 1~10 | 배우자+직계비속 또는 직계비속만인 경우의 자녀 수입니다. 대습상속은 사망한 자녀 1명을 기준으로 세면 됩니다. |
| `parentCount` | 직계존속(부모) 수 | text | 명 | 2 | 1~2 | 배우자+직계존속 또는 직계존속만인 경우의 부모 수입니다. 한 분만 생존하면 1을 넣으세요. |
| `estateValue` | 상속개시 당시 적극재산 | text | 원 | 600000000 | 0~10000000000000 | 사망 당시 남긴 부동산·예금·주식 등 재산의 시가 총액입니다. 채무는 따로 입력합니다. |
| `debtValue` | 상속채무 | text | 원 | 0 | 0~10000000000000 | 대출·담보채무·미납금 등 피상속인의 채무 전액입니다. 기초재산에서 공제합니다. |
| `giftsToCoheirs` | 공동상속인에게 한 증여 (특별수익) | text | 원 | 0 | 0~10000000000000 | 공동상속인이 생전에 받은 증여입니다. 시기와 관계없이 기초재산에 더합니다. 2026년 개정으로 부양·기여에 대한 보상 증여는 기여 범위에서 빠집니다. |
| `giftsToThirdParty` | 제3자에게 한 증여 (상속개시 전 1년 이내) | text | 원 | 0 | 0~10000000000000 | 상속인이 아닌 사람에게 상속개시 전 1년 이내에 증여한 재산입니다. 쌍방이 손해를 알고 한 1년 전 증여도 여기에 합산해 입력하세요. |
| `specialBenefit` | 청구권자가 이미 받은 특별수익 | text | 원 | 0 | 0~10000000000000 | 유류분을 주장하는 사람이 공동상속인으로서 생전에 증여받은 재산입니다. 유류분액에서 뺍니다. |
| `netInherited` | 청구권자의 순상속분 (실제 받은 상속분) | text | 원 | 0 | 0~10000000000000 | 상속재산분할로 실제 받은 재산에서 부담한 채무를 뺀 금액입니다. 유류분액에서 특별수익과 함께 뺍니다. |

- `heirStructure` 선택값: spouse+children=배우자 + 직계비속(자녀) / children=직계비속(자녀)만 / spouse+parents=배우자 + 직계존속(부모) / parents=직계존속(부모)만 / spouse=배우자만 / siblings=형제자매만 (유류분 없음)
- `claimant` 선택값: descendant=직계비속 (자녀) / spouse=배우자 / ascendant=직계존속 (부모) / sibling=형제자매 (유류분 0)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_legalShare` | 배우자+자녀 n: 배우자 3/(3+2n), 자녀 2/(3+2n) · 배우자+부모 p: 배우자 3/(3+2p), 부모 2/(3+2p) · 자녀만 n: 1/n · 부모만 p: 1/p · 배우자만: 1 | 민법 §1000·§1003·§1009② — 배우자는 직계비속·직계존속 상속분의 5할을 가산. |
| `F2_forcedRatio` | 직계비속·배우자 × 1/2, 직계존속 × 1/3, 형제자매 0 | 민법 §1112. 형제자매 제4호는 2024.4.25. 위헌 결정 후 2024.9.20. 삭제. |
| `F3_baseEstate` | baseEstate = max(0, estateValue − debtValue + giftsToCoheirs + giftsToThirdParty) | 민법 §1113(재산+증여−채무)·§1114(제3자 증여 1년 내). 음수면 0. |
| `F4_forcedShare` | forcedShareAmount = floor(baseEstate × legalShare × forcedRatio) = floor(baseEstate × forcedFractionNumerator ÷ forcedFractionDenominator) | 원 미만 절사. 유류분권자가 아니면 0. |
| `F5_shortfall` | shortfallAmount = max(0, forcedShareAmount − specialBenefit − netInherited) | 유류분 부족액 = 유류분액 − 특별수익 − 순상속분. |
| `F6_claim` | claimPossible = claimantEligible && shortfallAmount > 0 | 2026.3.17. 이후 상속개시분은 부족액을 가액으로 청구하고 청구일부터 이자 가산(§1115①). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 배우자+자녀 2명·재산 6억 — 배우자(3/14) | legalSharePct=42.86, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=128571428, shortfallAmount=128571428 | 법정 3/7, 유류분 3/14, 128,571,428원 |
| 본 | TC2 | 배우자+자녀 2명·재산 6억 — 자녀 1명(1/7) | legalSharePct=28.57, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=85714285, shortfallAmount=85714285 | 법정 2/7, 유류분 1/7, 85,714,285원 |
| 본 | TC3 | 배우자+자녀 1명 — 배우자(3/5 → 유류분 3/10) | legalSharePct=60.0, forcedShareRatePct=50.0, baseEstate=500000000, forcedShareAmount=150000000, shortfallAmount=150000000 | 법정 3/5, 유류분 3/10, 150,000,000원 |
| 본 | TC4 | 배우자+자녀 1명 — 자녀(1/5) | legalSharePct=40.0, forcedShareRatePct=50.0, baseEstate=500000000, forcedShareAmount=100000000, shortfallAmount=100000000 | 법정 2/5, 유류분 1/5, 100,000,000원 |
| 본 | TC5 | 배우자+자녀 3명 — 자녀 1명(1/9) | legalSharePct=22.22, forcedShareRatePct=50.0, baseEstate=900000000, forcedShareAmount=100000000, shortfallAmount=100000000 | 법정 2/9, 유류분 1/9, 100,000,000원 |
| 본 | TC6 | 배우자+자녀 3명 — 배우자(1/3) | legalSharePct=33.33, forcedShareRatePct=50.0, baseEstate=900000000, forcedShareAmount=150000000, shortfallAmount=150000000 | 법정 3/9=1/3, 유류분 1/6, 150,000,000원 |
| 본 | TC7 | 자녀 2명만 — 자녀 1명(1/4) | legalSharePct=50.0, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=150000000, shortfallAmount=150000000 | 법정 1/2, 유류분 1/4, 150,000,000원 |
| 본 | TC8 | 자녀 3명만·재산 5억·채무 5천만·증여 8천만·특별수익 2천만·순상속 3천만 | legalSharePct=33.33, forcedShareRatePct=50.0, baseEstate=530000000, forcedShareAmount=88333333, shortfallAmount=38333333 | 기초 530,000,000, 유류분 88,333,333, 부족 38,333,333 |
| 본 | TC9 | 배우자+부모 2명 — 부모 1명(2/21) | legalSharePct=28.57, forcedShareRatePct=33.33, baseEstate=600000000, forcedShareAmount=57142857, shortfallAmount=57142857 | 법정 2/7, 유류분 2/21, 57,142,857원 |
| 본 | TC10 | 배우자+부모 2명 — 배우자(3/14) | legalSharePct=42.86, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=128571428, shortfallAmount=128571428 | 법정 3/7, 유류분 3/14, 128,571,428원 |
| 본 | TC11 | 배우자+부모 1명 — 부모(2/5 × 1/3=2/15) | legalSharePct=40.0, forcedShareRatePct=33.33, baseEstate=600000000, forcedShareAmount=80000000, shortfallAmount=80000000 | 법정 2/5, 유류분 2/15, 80,000,000원 |
| 본 | TC12 | 부모 2명만 — 부모 1명(1/2 × 1/3=1/6) | legalSharePct=50.0, forcedShareRatePct=33.33, baseEstate=600000000, forcedShareAmount=100000000, shortfallAmount=100000000 | 법정 1/2, 유류분 1/6, 100,000,000원 |
| 본 | TC13 | 부모 1명만 — 부모(1 × 1/3=1/3) | legalSharePct=100.0, forcedShareRatePct=33.33, baseEstate=300000000, forcedShareAmount=100000000, shortfallAmount=100000000 | 법정 1, 유류분 1/3, 100,000,000원 |
| 본 | TC14 | 배우자만 — 배우자(1 × 1/2) | legalSharePct=100.0, forcedShareRatePct=50.0, baseEstate=400000000, forcedShareAmount=200000000, shortfallAmount=200000000 | 법정 1, 유류분 1/2, 200,000,000원 |
| 본 | TC15 | 형제자매만 — 유류분 0(폐지)·기초재산 유지 | legalSharePct=100.0, forcedShareRatePct=0, baseEstate=300000000, forcedShareAmount=0, shortfallAmount=0 | eligible=false, 유류분 0, 부족 0, 기초 300,000,000, forcedShareRatePct 0, claimPossible=false |
| 본 | TC16 | 자녀만 있는데 청구권자 배우자 — 권리자 아님·기초재산 유지 | legalSharePct=0, forcedShareRatePct=50.0, baseEstate=500000000, forcedShareAmount=0, shortfallAmount=0 | inStructure=false, eligible=false, 유류분 0, 기초 500,000,000, legalSharePct 0 |
| 본 | TC17 | 배우자+자녀 2명인데 청구권자 부모 — 권리자 아님 | legalSharePct=0, forcedShareRatePct=33.33, baseEstate=600000000, forcedShareAmount=0, shortfallAmount=0 | eligible=false, 유류분 0, 기초 600,000,000 유지 |
| 본 | TC18 | 제3자 증여 1년 내 합산 — 기초재산 증가 | legalSharePct=50.0, forcedShareRatePct=50.0, baseEstate=500000000, forcedShareAmount=125000000, shortfallAmount=125000000 | 기초 500,000,000, 유류분 125,000,000 |
| 본 | TC19 | 채무가 재산 초과 — 기초재산 0·유류분 0 | legalSharePct=42.86, forcedShareRatePct=50.0, baseEstate=0, forcedShareAmount=0, shortfallAmount=0 | baseEstate 0, 유류분 0, 부족 0, 법정상속분 42.86 유지 |
| 본 | TC20 | 특별수익이 유류분액 초과 — 부족 0 | legalSharePct=50.0, forcedShareRatePct=50.0, baseEstate=400000000, forcedShareAmount=100000000, shortfallAmount=0 | 유류분 100,000,000, 부족 0, claimPossible=false |
| 본 | TC21 | 순상속분이 유류분액 초과 — 부족 0 | legalSharePct=50.0, forcedShareRatePct=50.0, baseEstate=400000000, forcedShareAmount=100000000, shortfallAmount=0 | 유류분 100,000,000, 부족 0 |
| 본 | TC22 | 특별수익+순상속분 합이 유류분액과 정확히 같음 — 부족 0 | legalSharePct=50.0, forcedShareRatePct=50.0, baseEstate=400000000, forcedShareAmount=100000000, shortfallAmount=0 | 유류분 100,000,000, 부족 0, claimPossible=false |
| 본 | TC23 | 재산 0·증여 0 — 비율 유지·금액 0 | legalSharePct=42.86, forcedShareRatePct=50.0, baseEstate=0, forcedShareAmount=0, shortfallAmount=0 | 기초 0, 유류분 0, 법정 42.86·유류분비율 50 유지 |
| 본 | TC24 | 원 미만 절사 — 재산 1억·자녀 3명 | legalSharePct=33.33, forcedShareRatePct=50.0, baseEstate=100000000, forcedShareAmount=16666666, shortfallAmount=16666666 | 유류분 floor(100,000,000/6)=16,666,666 |
| 본 | TC25 | 자녀 수 0 → 1 보정 | legalSharePct=40.0, forcedShareRatePct=50.0, baseEstate=500000000, forcedShareAmount=100000000, shortfallAmount=100000000 | childCount 1 → TC4와 동일 100,000,000 |
| 본 | TC26 | 부모 수 5 → 2 보정 | legalSharePct=50.0, forcedShareRatePct=33.33, baseEstate=600000000, forcedShareAmount=100000000, shortfallAmount=100000000 | parentCount 2 → TC12와 동일 100,000,000 |
| 본 | TC27 | 쉼표 문자열·잘못된 구성 보정 | legalSharePct=28.57, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=85714285, shortfallAmount=85714285 | spouse+children·descendant 보정 → TC2와 동일 85,714,285 |
| 본 | TC28 | 음수 입력 0 보정 | legalSharePct=100.0, forcedShareRatePct=50.0, baseEstate=0, forcedShareAmount=0, shortfallAmount=0 | 모두 0 → TC23과 동일(단 배우자만: 비율 100·50 유지) |
| 본 | TC29 | 배우자+자녀 2명·특별수익 3천만·순상속 5천만 — 부족 48,571,428 | legalSharePct=42.86, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=128571428, shortfallAmount=48571428 | 유류분 128,571,428, 부족 48,571,428 |
| 본 | TC30 | 공동상속인 증여 2억 포함 — 배우자 유류분 | legalSharePct=42.86, forcedShareRatePct=50.0, baseEstate=600000000, forcedShareAmount=128571428, shortfallAmount=128571428 | 기초 600,000,000, 유류분 128,571,428 |
| 보충 | SC1 | 배우자+자녀 4명 — 자녀(2/11 × 1/2=1/11) | legalSharePct=18.18, forcedShareRatePct=50.0, baseEstate=1100000000, forcedShareAmount=100000000, shortfallAmount=100000000 | 법정 2/11, 유류분 1/11, 100,000,000 |
| 보충 | SC2 | 배우자+자녀 4명 — 배우자(3/11 × 1/2=3/22) | legalSharePct=27.27, forcedShareRatePct=50.0, baseEstate=1100000000, forcedShareAmount=150000000, shortfallAmount=150000000 | 법정 3/11, 유류분 3/22, 150,000,000 |
| 보충 | SC3 | 형제자매가 아닌 사람이 형제자매 구성에서 청구 — 권리자 아님 | legalSharePct=0, forcedShareRatePct=50.0, baseEstate=200000000, forcedShareAmount=0, shortfallAmount=0 | eligible=false, 기초 200,000,000 유지, 부족 0 |
| 보충 | SC4 | 자녀 10명 상한 — 자녀 1명(1/20) | legalSharePct=10.0, forcedShareRatePct=50.0, baseEstate=1000000000, forcedShareAmount=50000000, shortfallAmount=50000000 | 법정 1/10, 유류분 1/20, 50,000,000 |
| 보충 | SC5 | 채무·증여로 기초재산 정확히 0 — 원 단위 절사 없음 | legalSharePct=50.0, forcedShareRatePct=50.0, baseEstate=0, forcedShareAmount=0, shortfallAmount=0 | 기초 0, 유류분 0, 비율 유지 |
| 보충 | SC6 | 부모 2명만·재산 1억 — 유류분 16,666,666 | legalSharePct=50.0, forcedShareRatePct=33.33, baseEstate=100000000, forcedShareAmount=16666666, shortfallAmount=16666666 | 법정 1/2, 유류분 1/6, floor=16,666,666 |

### 핵심 요약 비교표

**상속 구조별 법정상속분과 유류분 비율 (같은 순위 상속인 균분)**

| 상속 구조 | 청구권자 | 법정상속분 | 유류분 비율 | 유류분(법정상속분 대비) |
|---|---|---|---|---|
| 배우자+자녀 2명 | 배우자 | 3/7 (42.86%) | 1/2 | 3/14 (21.43%) |
| 배우자+자녀 2명 | 자녀 1명 | 2/7 (28.57%) | 1/2 | 1/7 (14.29%) |
| 배우자+부모 2명 | 부모 1명 | 2/7 (28.57%) | 1/3 | 2/21 (9.52%) |
| 자녀 2명만 | 자녀 1명 | 1/2 (50%) | 1/2 | 1/4 (25%) |
| 형제자매만 | 형제자매 | 1 (100%) | 0 | 0원 (폐지) |

### 체크리스트

1. 상속개시일이 2026년 3월 17일 이후이면 유류분 부족분을 가액으로 청구하고 이자를 가산할 수 있습니다.
2. 증여재산은 공동상속인 증여 전부와 제3자 증여(1년 내·쌍방 악의)를 구분해 입력하세요.
3. 제3자 증여라도 쌍방이 손해를 알고 한 경우에는 1년이 지난 증여도 합산해 입력하세요.
4. 유류분 청구권은 상속개시와 증여 사실을 안 날부터 1년, 상속개시부터 10년이 지나면 소멸합니다.

### FAQ

- **Q. 형제자매도 유류분을 받을 수 있나요?**
  A. 아닙니다. 민법 제1112조 제4호는 2024년 4월 25일 위헌 결정으로 효력을 잃고 2024년 9월 20일 삭제되어, 형제자매의 유류분은 0입니다.
- **Q. 배우자와 자녀가 함께 상속하면 유류분은 얼마인가요?**
  A. 자녀가 2명이면 배우자의 법정상속분은 3/7로 유류분은 3/14(21.43%), 자녀 1명은 법정상속분 2/7로 유류분은 1/7(14.29%)입니다.
- **Q. 기초재산에는 어떤 증여가 들어가나요?**
  A. 공동상속인이 받은 증여는 시기와 관계없이 들어가고, 제3자 증여는 상속개시 전 1년 이내분이 들어갑니다. 쌍방이 손해를 알고 한 증여는 1년 전도 포함됩니다.
- **Q. 2026년 개정 민법에서 달라진 점은 무엇인가요?**
  A. 부양·기여에 대한 보상으로 한 증여는 기여 범위에서 특별수익에서 빠지고, 유류분 부족분은 재산 자체가 아니라 가액으로 지급 청구하며 청구일부터 이자가 붙습니다.
- **Q. 유류분 부족액이 0원이면 청구할 수 없나요?**
  A. 네. 이미 받은 특별수익과 순상속분이 유류분액 이상이면 부족액이 0원이라 반환청구 대상이 없습니다. 다만 계산상 부족액이 있으면 반환청구를 검토할 수 있습니다.

### 주의 문구

- 이 계산기는 민법상 법정상속분과 유류분 부족액만 계산하며 유언의 효력, 기여분, 상속권 상실 선고, 유류분 포기 등은 별도 판단이 필요합니다.
- 실제 소송에서는 재산 평가 시점, 특별수익 가액, 기여 보상 범위를 법원이 판단하므로 결과가 달라질 수 있습니다.
- 가족 간 분쟁은 내용이 복잡하므로 변호사나 대한법률구조공단 등 전문가 상담으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `shortfallAmount` — 유류분 부족액
- 표시 항목: 유류분 부족액(shortfallAmount), 유류분액(forcedShareAmount), 기초재산(baseEstate), 법정상속분(legalSharePct)
- 하단 각주: 비공식 참고용 추정치 · 민법 §1112·§1113·§1114·§1115·§1117 기준 (기준일 2027-01-03) / dpick.net/calc/forced-heirship · 디픽넷
- 파일명 패턴: `dpick-forced-heirship-{shortfallAmount}.png`
- 공유 문구: 유류분 부족액 {shortfallAmount}원 (유류분액 {forcedShareAmount}원) · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/gift-tax` 증여세 계산기 — 생전 증여에 따른 증여세와 유류분 반환 비교
- `/calc/transfer-tax` 양도소득세 계산기 — 상속·증여받은 부동산을 팔 때 양도소득세 확인
- `/calc/retirement-income-tax` 2027 퇴직소득세 계산기 — 상속재산에 포함되는 퇴직금 세금 확인
- `/calc/isa` ISA 계좌 세제 계산기 — 상속 전 금융자산 세제 정리

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `FH-LAW-1000` | 법제처 국가법령정보센터 | 민법 제1000조(상속의 순위) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=100000&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 5160 |
| `FH-LAW-1001` | 법제처 국가법령정보센터 | 민법 제1001조(대습상속) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=100100&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4681 |
| `FH-LAW-1003` | 법제처 국가법령정보센터 | 민법 제1003조(배우자의 상속순위) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=100300&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4980 |
| `FH-LAW-1008` | 법제처 국가법령정보센터 | 민법 제1008조(특별수익자의 상속분) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=100800&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4867 |
| `FH-LAW-1009` | 법제처 국가법령정보센터 | 민법 제1009조(법정상속분) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=100900&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4859 |
| `FH-LAW-1112` | 법제처 국가법령정보센터 | 민법 제1112조(유류분의 권리자와 유류분) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=111200&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 5436 |
| `FH-LAW-1113` | 법제처 국가법령정보센터 | 민법 제1113조(유류분의 산정) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=111300&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4735 |
| `FH-LAW-1114` | 법제처 국가법령정보센터 | 민법 제1114조(증여의 대상) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=111400&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4609 |
| `FH-LAW-1115` | 법제처 국가법령정보센터 | 민법 제1115조(유류분의 보전) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=111500&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4990 |
| `FH-LAW-1117` | 법제처 국가법령정보센터 | 민법 제1117조(소멸시효) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=111700&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4624 |
| `FH-LAW-1118` | 법제처 국가법령정보센터 | 민법 제1118조(준용) | 시행 2026. 3. 17. [법률 제21454호, 2026. 3. 17., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=111800&lsNm=%EB%AF%BC%EB%B2%95&mode=11 | 200 | 4668 |
| `FH-AMEND-21454` | 법제처 국가법령정보센터 (개정문) | 민법 일부개정법률 [법률 제21454호, 2026. 3. 17.] 개정문·부칙 | 공포·시행 2026. 3. 17. | https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=284415 | 200 | 8777 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **민법 제1112조 제4호 삭제·제1115조 가액 지급** — 법률 제21454호(2026.3.17. 공포·시행)와 법률 제20432호(2024.9.20.) 반영 — 2027-01-03 현행 (영향: F2·F6, 후속: 추가 개정 시 본문·부칙 갱신)
- **기여 보상 증여의 특별수익 제외 범위** — 제1008조 단서 신설(2024.4.25. 이후 상속 소급) — 기여 정도의 판단은 법원 재량 (영향: assumptions, 후속: 기여분 관련 안내 보강)
- **상속권 상실 선고(제1004조의2)** — 2026.3.17. 개정으로 모든 상속인 대상 확대 — 계산기는 미반영 (영향: assumptions, 후속: 상실 선고 확정 시 별도 안내)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=94, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 중소기업 취업자 소득세 감면 계산기 — 권역별 청년 5~10년·비청년 70~90%, 한도 200만 원 (`sme-hire-tax-credit`)

- **라우트**: `/calc/sme-hire-tax-credit` · 영문 `/en/calc/sme-hire-tax-credit` · 해시 `#calc-sme-hire-tax-credit`
- **seoTitle** (51자): 2027 중소기업 취업자 소득세 감면 계산기 — 권역별 70~90%·한도 200만 | 디픽넷
- **seoDescription** (105자): 2027년 개정 조세특례제한법 제30조로 달라진 중소기업 취업자 소득세 감면을 계산합니다. 권역별 청년 감면기간 5~10년, 청년 외 감면율 70~90%, 과세기간별 200만 원 한도까지.
- **oneLiner**: 사업장 권역과 대상 유형(청년·60세 이상·장애인·경력단절), 연간 산출세액, 경과 연수를 넣으면 감면율·감면기간, 연간 감면세액(200만 원 한도), 남은 감면기간의 총 감면액을 계산합니다.
- **본문 글자(공백 제외)**: 1470자 (with spaces 1834) · 문단 13 · FAQ 5 · 체크리스트 4 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `regionBand` | 사업장 소재지 권역 | segment | - | 1 | -~- | 근무하는 사업장(지점·공장 포함) 소재지의 지방우대지수 권역입니다. 조세특례제한법 제10조 제1항 제1호 나목의 1~4권역을 기준으로 합니다. |
| `workerType` | 대상 유형 | segment | - | youth | -~- | 청년은 근로계약 체결일 현재 15세 이상 34세 이하(병역기간 최대 6년 차감)입니다. 청년이 아닌 60세 이상·장애인·경력단절 근로자는 감면기간 3년에 권역별 감면율이 적용됩니다. |
| `annualTax` | 해당 과세기간 근로소득 산출세액 (감면 전) | text | 원 | 1000000 | 0~100000000 | 원천징수영수증·연말정산 미리보기의 산출세액(세액공제 전 소득세)을 넣으세요. 근로소득 외 종합소득이 있으면 §27⑧에 따라 안분 계산해야 합니다. |
| `yearsElapsed` | 감면 개시 후 경과 연수 | text | 년 | 0 | 0~20 | 최초 취업일부터 지난 연수입니다. 남은 감면기간과 남은 기간의 총 감면액을 계산합니다. 감면기간은 최초 취업일부터 계산하므로 이직해도 새로 시작하지 않습니다. |

- `regionBand` 선택값: 1=1권역 · 청년 5년 / 청년 외 70% / 2=2권역 · 청년 6년 / 청년 외 75% / 3=3권역 · 청년 7년 / 청년 외 80% / 4=4권역 · 청년 10년 / 청년 외 90%
- `workerType` 선택값: youth=청년 (만 15~34세) / senior=60세 이상 / disabled=장애인 / career-break=경력단절 근로자

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_rateYears` | 청년: 감면율 90%, 기간 = {1:5, 2:6, 3:7, 4:10}년 · 청년 외: 기간 3년, 감면율 = {1:70, 2:75, 3:80, 4:90}% | 조세특례제한법 §30①1·2 (2027.1.1. 시행). |
| `F2_computed` | computedCredit = floor(annualTax × creditRatePct ÷ 100) | 산출세액에 감면율을 곱해 원 미만 절사. |
| `F3_cap` | annualCredit = min(computedCredit, 2,000,000); capApplied = computedCredit > 2,000,000 | 조세특례제한법 §30① 과세기간별 200만 원 한도. |
| `F4_after` | taxAfterCredit = annualTax − annualCredit | 감면 후 부담할 소득세(다른 세액공제 전). |
| `F5_remaining` | remainingYears = max(0, creditYears − yearsElapsed); totalRemainingCredit = annualCredit × remainingYears | 최초 취업일부터 기산한 남은 감면기간과 동일 세액이 유지된다는 가정의 총 감면액. |
| `F6_effective` | effectiveRatePct = round2(annualCredit ÷ annualTax × 100) — annualTax 0이면 0 | 산출세액 대비 실제 감면 비율(한도 반영). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 청년·1권역·산출 150만 — 135만(90%, 한도 이하) | creditRatePct=90, creditYears=5, annualCredit=1350000, capApplied=False, taxAfterCredit=150000, remainingYears=5 | rate 90, years 5, computed 1,350,000, credit 1,350,000, after 150,000, remaining 5, total 6,750,000 |
| 본 | TC2 | 청년·1권역·산출 300만 — 한도 200만 적용 | creditRatePct=90, creditYears=5, annualCredit=2000000, capApplied=True, taxAfterCredit=1000000, remainingYears=5 | computed 2,700,000, capApplied=true, credit 2,000,000, after 1,000,000, total 10,000,000 |
| 본 | TC3 | 청년·2권역 — 6년 | creditRatePct=90, creditYears=6, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=6 | rate 90, years 6, credit 900,000, total 5,400,000 |
| 본 | TC4 | 청년·3권역 — 7년 | creditRatePct=90, creditYears=7, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=7 | rate 90, years 7, credit 900,000, total 6,300,000 |
| 본 | TC5 | 청년·4권역 — 10년 | creditRatePct=90, creditYears=10, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=10 | rate 90, years 10, credit 900,000, total 9,000,000 |
| 본 | TC6 | 청년·4권역·산출 300만·경과 6년 — 남은 4년 | creditRatePct=90, creditYears=10, annualCredit=2000000, capApplied=True, taxAfterCredit=1000000, remainingYears=4 | credit 2,000,000, after 1,000,000, remaining 4, total 8,000,000, creditExpired=false |
| 본 | TC7 | 청년·1권역·경과 4년 — 남은 1년 | creditRatePct=90, creditYears=5, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=1 | remaining 1, total 900,000 |
| 본 | TC8 | 청년·1권역·경과 5년 — 감면기간 종료 | creditRatePct=90, creditYears=5, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=0 | remaining 0, total 0, creditExpired=true, annualCredit 900,000 유지 |
| 본 | TC9 | 청년·1권역·경과 10년 — 종료 | creditRatePct=90, creditYears=5, annualCredit=450000, capApplied=False, taxAfterCredit=50000, remainingYears=0 | remaining 0, total 0, annualCredit 450,000 유지 |
| 본 | TC10 | 60세 이상·1권역 — 70%·3년 | creditRatePct=70, creditYears=3, annualCredit=1400000, capApplied=False, taxAfterCredit=600000, remainingYears=3 | rate 70, years 3, credit 1,400,000, after 600,000, total 4,200,000 |
| 본 | TC11 | 60세 이상·2권역 — 75%·3년 | creditRatePct=75, creditYears=3, annualCredit=1500000, capApplied=False, taxAfterCredit=500000, remainingYears=2 | rate 75, credit 1,500,000, after 500,000, remaining 2, total 3,000,000 |
| 본 | TC12 | 60세 이상·3권역 — 80%·3년 | creditRatePct=80, creditYears=3, annualCredit=1600000, capApplied=False, taxAfterCredit=400000, remainingYears=3 | rate 80, credit 1,600,000, after 400,000, total 4,800,000 |
| 본 | TC13 | 60세 이상·4권역 — 90%·3년 | creditRatePct=90, creditYears=3, annualCredit=1800000, capApplied=False, taxAfterCredit=200000, remainingYears=3 | rate 90, credit 1,800,000, after 200,000, total 5,400,000 |
| 본 | TC14 | 장애인·3권역 — 80%·3년 | creditRatePct=80, creditYears=3, annualCredit=800000, capApplied=False, taxAfterCredit=200000, remainingYears=1 | rate 80, years 3, credit 800,000, remaining 1, total 800,000 |
| 본 | TC15 | 경력단절·4권역 — 90%·3년·경과 3년 종료 | creditRatePct=90, creditYears=3, annualCredit=720000, capApplied=False, taxAfterCredit=80000, remainingYears=0 | rate 90, credit 720,000, after 80,000, remaining 0, creditExpired=true |
| 본 | TC16 | 경력단절·1권역 — 70%·3년 | creditRatePct=70, creditYears=3, annualCredit=700000, capApplied=False, taxAfterCredit=300000, remainingYears=3 | rate 70, credit 700,000, total 2,100,000 |
| 본 | TC17 | 한도 경계 — 청년 산출 2,222,222원(90%=1,999,999.8→1,999,999) | creditRatePct=90, creditYears=5, annualCredit=1999999, capApplied=False, taxAfterCredit=222223, remainingYears=5 | computed floor=1,999,999, capApplied=false, credit 1,999,999 |
| 본 | TC18 | 한도 경계 — 청년 산출 2,222,223원(90%=2,000,000.7→2,000,000) | creditRatePct=90, creditYears=5, annualCredit=2000000, capApplied=False, taxAfterCredit=222223, remainingYears=5 | computed 2,000,000, capApplied=false, credit 2,000,000 |
| 본 | TC19 | 한도 경계 — 청년 산출 2,222,224원(90%=2,000,001.6→2,000,001) | creditRatePct=90, creditYears=5, annualCredit=2000000, capApplied=True, taxAfterCredit=222224, remainingYears=5 | computed 2,000,001, capApplied=true, credit 2,000,000 |
| 본 | TC20 | 산출 0원 — 감면 0, 감면율·기간 유지 | creditRatePct=90, creditYears=10, annualCredit=0, capApplied=False, taxAfterCredit=0, remainingYears=10 | rate 90, years 10, computed 0, credit 0, after 0, remaining 10, effectiveRatePct 0 |
| 본 | TC21 | 원 미만 절사 — 청년 산출 1,234,567원 | creditRatePct=90, creditYears=5, annualCredit=1111110, capApplied=False, taxAfterCredit=123457, remainingYears=5 | computed floor(1,111,110.3)=1,111,110, credit 1,111,110 |
| 본 | TC22 | 원 미만 절사 — 60세 이상 산출 1,234,567원·2권역 75% | creditRatePct=75, creditYears=3, annualCredit=925925, capApplied=False, taxAfterCredit=308642, remainingYears=3 | computed floor(925,925.25)=925,925, credit 925,925 |
| 본 | TC23 | 쉼표 문자열·잘못된 값 보정 | creditRatePct=90, creditYears=5, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=5 | band 1·youth·1,000,000·0 → credit 900,000, years 5 |
| 본 | TC24 | 권역 3.0 문자열 → 3권역 보정 | creditRatePct=90, creditYears=7, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=7 | band 3, years 7, credit 900,000 |
| 본 | TC25 | 경과 연수 20 상한 — 남은 0 | creditRatePct=90, creditYears=10, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=0 | elapsed 20, remaining 0, creditExpired=true, annualCredit 900,000 유지 |
| 본 | TC26 | 음수 입력 보정 | creditRatePct=90, creditYears=6, annualCredit=0, capApplied=False, taxAfterCredit=0, remainingYears=6 | annualTax 0, elapsed 0, credit 0, years 6, remaining 6 |
| 본 | TC27 | 청년·4권역·산출 500만 — 한도 200만·경과 9년 | creditRatePct=90, creditYears=10, annualCredit=2000000, capApplied=True, taxAfterCredit=3000000, remainingYears=1 | computed 4,500,000, capApplied=true, credit 2,000,000, after 3,000,000, remaining 1, total 2,000,000 |
| 본 | TC28 | 장애인·2권역 — 75%·산출 400만(한도 200만) | creditRatePct=75, creditYears=3, annualCredit=2000000, capApplied=True, taxAfterCredit=2000000, remainingYears=3 | computed 3,000,000, capApplied=true, credit 2,000,000, after 2,000,000 |
| 본 | TC29 | 청년·3권역·산출 1원 — 0원 절사 | creditRatePct=90, creditYears=7, annualCredit=0, capApplied=False, taxAfterCredit=1, remainingYears=7 | computed floor(0.9)=0, credit 0, after 1, effectiveRatePct 0 |
| 본 | TC30 | 경력단절·3권역·경과 2년 — 남은 1년 | creditRatePct=80, creditYears=3, annualCredit=1600000, capApplied=False, taxAfterCredit=400000, remainingYears=1 | rate 80, credit 1,600,000, remaining 1, total 1,600,000 |
| 보충 | SC1 | 청년·2권역·산출 100만 | creditRatePct=90, creditYears=6, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=6 | credit 900,000, years 6 |
| 보충 | SC2 | 청년·3권역·산출 100만·경과 3년 | creditRatePct=90, creditYears=7, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=4 | remaining 4, total 3,600,000 |
| 보충 | SC3 | 60세 이상·1권역·산출 300만 — 70% 210만→한도 200만 | creditRatePct=70, creditYears=3, annualCredit=2000000, capApplied=True, taxAfterCredit=1000000, remainingYears=3 | computed 2,100,000, capApplied=true, credit 2,000,000, after 1,000,000 |
| 보충 | SC4 | 청년·4권역·산출 100만·경과 10년 종료 | creditRatePct=90, creditYears=10, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=0 | remaining 0, total 0, annualCredit 900,000 유지 |
| 보충 | SC5 | 장애인·4권역 — 90%·3년 | creditRatePct=90, creditYears=3, annualCredit=900000, capApplied=False, taxAfterCredit=100000, remainingYears=2 | rate 90, credit 900,000, remaining 2, total 1,800,000 |
| 보충 | SC6 | 청년·1권역·산출 1억 원 — 한도 200만 | creditRatePct=90, creditYears=5, annualCredit=2000000, capApplied=True, taxAfterCredit=98000000, remainingYears=5 | computed 90,000,000, capApplied=true, credit 2,000,000, after 98,000,000 |

### 핵심 요약 비교표

**2027년 권역별 중소기업 취업자 소득세 감면 (과세기간별 200만 원 한도)**

| 권역 | 청년 감면율 | 청년 감면기간 | 청년 외 감면율 | 청년 외 기간 |
|---|---|---|---|---|
| 1권역 | 90% | 5년 | 70% | 3년 |
| 2권역 | 90% | 6년 | 75% | 3년 |
| 3권역 | 90% | 7년 | 80% | 3년 |
| 4권역 | 90% | 10년 | 90% | 3년 |
| 산출세액 100만 원 예시 | 90만 원 | — | 70~90만 원 | — |

### 체크리스트

1. 근무하는 사업장 소재지의 지방우대지수 권역(1~4권역)을 먼저 확인하세요.
2. 임원, 최대주주·대표자와 친족, 일용근로자는 대상에서 빠지고 중소기업·업종 요건도 함께 확인해야 합니다.
3. 감면신청서는 취업일이 속하는 달의 다음 달 말일까지 회사에 제출해야 원천징수 때 감면율이 적용됩니다.
4. 산출세액은 원천징수영수증이나 연말정산 미리보기의 세액공제 전 소득세로 확인하세요.

### FAQ

- **Q. 2027년부터 무엇이 달라지나요?**
  A. 감면 혜택이 사업장 소재지 권역에 따라 달라집니다. 청년은 90% 감면에 기간이 5~10년으로 늘고, 청년이 아닌 대상은 3년 동안 70~90%를 감면받습니다.
- **Q. 청년은 어떤 사람인가요?**
  A. 근로계약 체결일 현재 15세 이상 34세 이하인 사람입니다. 병역을 이행한 기간은 최대 6년까지 연령에서 빼고 계산합니다.
- **Q. 감면 한도는 얼마인가요?**
  A. 과세기간별로 200만 원입니다. 산출세액이 300만 원인 청년은 90%인 270만 원이 아니라 200만 원까지만 감면받습니다.
- **Q. 2026년에 취업한 사람도 새 기준을 적용받나요?**
  A. 2025년 12월 31일 기준 감면기간이 끝나지 않은 사람은 2027년 1월 1일 이후 소득분부터 개정 기준이 적용됩니다. 부칙 제12조 제2항에 따른 것입니다.
- **Q. 회사를 옮기면 감면기간이 새로 시작되나요?**
  A. 아닙니다. 감면기간은 소득세를 감면받은 최초 취업일부터 계산하며 다른 중소기업으로 이직하거나 재취업해도 새로 시작되지 않습니다.

### 주의 문구

- 이 계산기는 근로소득만 있는 경우의 산출세액 기준으로 감면세액을 계산하며, 근로소득 외 종합소득이 있으면 시행령 제27조 제8항에 따라 안분 계산해야 합니다.
- 권역별 지방우대지수 세부 기준과 사업장 소재지 변경 시 적용 방법은 시행령·행정규칙에서 정하므로 관할 세무서나 회사 급여 담당자에게 확인하세요.
- 중소기업·업종·제외 대상 요건과 감면신청 기한을 충족하지 못하면 감면이 취소되고 가산세가 붙을 수 있습니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `annualCredit` — 연간 감면세액
- 표시 항목: 연간 감면세액(annualCredit), 적용 감면율(creditRatePct), 감면기간(creditYears), 남은 기간 총 감면액(totalRemainingCredit)
- 하단 각주: 비공식 참고용 추정치 · 조세특례제한법 §30①·시행령 §27 기준 (기준일 2027-01-03) / dpick.net/calc/sme-hire-tax-credit · 디픽넷
- 파일명 패턴: `dpick-sme-hire-tax-credit-{annualCredit}.png`
- 공유 문구: 중소기업 취업자 감면 {annualCredit}원 ({creditRatePct}%·{creditYears}년) · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/salary` 2027 연봉 실수령액 계산기 — 감면 전후 월 실수령액 비교
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 연말정산 환급액과 소득세 감면 함께 확인
- `/calc/minwage` 2027 최저시급·주휴수당 계산기 — 중소기업 급여와 2027 최저임금 확인
- `/calc/unemployment` 2027 실업급여 모의계산기 — 이직 시 실업급여와 소득세 감면 기간 비교
- `/calc/severance` 퇴직금 계산기 — 장기근속·이직 시 퇴직금 함께 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `SME-LAW-30` | 법제처 국가법령정보센터 | 조세특례제한법 제30조(중소기업 취업자에 대한 소득세 감면) | 시행 2027. 1. 1. [법률 제22159호, 2026. 12. 22., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=003000&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 13236 |
| `SME-LAW-DEC-27` | 법제처 국가법령정보센터 | 조세특례제한법 시행령 제27조(중소기업 취업자에 대한 소득세 감면) | 시행 2027. 1. 1. [대통령령 제37050호, 2026. 12. 31., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002700000&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 13678 |
| `SME-AMEND-22152` | 법제처 국가법령정보센터 (개정문) | 조세특례제한법 일부개정법률 [법률 제22152호, 2026. 12. 22.] 개정문·부칙 제12조 | 시행 2027. 1. 1. | https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=292831 | 200 | 210535 |
| `SME-NTS-GUIDE` | 국세청 | 중소기업 취업자 소득세 감면 안내 | 확인 2027-01-03 (제도 개요 — 감면기간·감면율은 2027년 개정 기준을 조문으로 확인) | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=239023 | 200 | 158972 |
| `SME-ECONEDU-2027` | 재정경제부 「2027년부터 이렇게 달라집니다」(경제교육포털 게시) | 2027년 이렇게 달라집니다 — 중소기업 취업자 근로소득세 감면 지방 우대 | 게시 2027년(2027년 제도 변경) | https://www.econedu.go.kr/mec/ots/dif/subList.do?comBaseCd=DIFPERCD&difPer1=DIFPER001&temp=2027&temp2=HALF001 | 200 | 491557 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **권역별 지역 구분(지방우대지수)** — 조세특례제한법 §30①은 1~4권역만 규정하고, 권역별 지역 구분은 지방우대지수 관련 시행령·행정규칙 사항 — 2027-01-03 현재 시행령 §27에 권역 표 미확인, 계산기는 권역을 직접 입력받음 (영향: regionBand 옵션·안내, 후속: 권역 고시·시행령 공포 시 권역 안내 보강)
- **사업장 소재지 변경 시 감면율·기간 적용** — 법 §30⑨가 대통령령에 위임 — 2027 시행령 개정 미확인 (영향: assumptions, 후속: 시행령 공포 시 계산 규칙 검토)
- **근로소득 외 종합소득 안분** — 시행령 §27⑧이 과세기간별 200만 원 한도로 안분 계산 — 계산기는 근로소득만 있는 경우만 계산 (영향: F2·F3, 후속: 종합소득 입력 확장 검토)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=80, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 29종 + 스테이징 신규 팩 → 반영 시 카드 추가)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. 증권거래세는 시행령 §5 탄력세율·농특세법 §5 표 교체 시, 유류분은 민법 유류분 조문 추가 개정 시, 중소기업 감면은 권역 고시·시행령 변경 시 갱신 필요
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 전화번호 0 · 주민번호 0
- 최종 검사 시각: 2027-01-03 06:09 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack9-20270103.json`
- `data/dpick-calc-omni-pack9-20270103.md`
