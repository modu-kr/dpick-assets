# 🧮 Omni형 신규 고의도 계산기 2차 팩(3종 · 썰박스 벤치마크 반영) — 2026-12-31 스테이징

- **packId**: `dpick-calc-omni-pack2-20261231` · **version**: `2026-12-31.2`
- **generatedAtKst**: 2026-12-31 19:13 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **근거**: `handoffs/🧮-omni형-신규-고의도-계산기-2차-3종-썰박스-반영/plan.md`
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) + ssulbox.com 벤치마크(3종 대응)
- **콘텐츠 기준**: DP-20261231-69 — 1,200~2,000자 이상(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 4~5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2026-12-31 18:56~19:10 KST
- 한국어 계산기 **26종**: deposit, minwage, salary, averaging, compound, loan, acqtax, isa, card, severance, pension-credit, unemployment, cartax, esim-data, parental-leave, electricity, year-end-refund, gift-tax, housing-score, annual-leave, dday, customs-duty, rent-conversion, medical-bill, living-cost, unit-price
- 영문 계산기 **41종** (sitemap /en/calc/*)
- 기존 신규 계산기 스펙 7종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee

### 썰박스 벤치마크(2026-12-31 18:55 공유)

| 도구 | HTTP | 페이지 제목 | 시사점 |
|---|---|---|---|
| https://ssulbox.com/us-stock-tax/ | 200 | 미국주식 양도소득세 계산기 — 250만원 공제·22%·손익통산 / 썰박스 | (이익−손실−250만)×22% 단일 공식, 손익통산 절세액·T+1 결제일·환율 안내 |
| https://ssulbox.com/card-pick/ | 200 | 카드 피킹률 계산기 — 연회비 뽑는 카드인지 1초 판정 / 썰박스 | (월 혜택 − 연회비÷12) ÷ 월 사용액, 손익분기 사용액·2% 유지 한도 |
| https://ssulbox.com/mvno/ | 200 | 알뜰폰 24개월 총액 계산기 — 유심비·할인 종료 후 요금까지 체감 월요금 / 썰박스 | 유심비 + 할인기간 요금 + 정상가×(24−할인개월) − 사은품, 체감 월요금·기존 대비 절약액 |

차별화:
- 문구·구성·예시를 복제하지 않고 소득세법·지방세법·금융감독원·스마트초이스·과기정통부 1차 출처로 공식·상수를 재설계
- us-stock-tax: 원화 직접 입력 외에 달러 매수·매도 금액과 결제일 기준환율(시행령 §178조의5) 환산 모드, 국세·지방세를 각각 원 단위 버림 계산, 공제 잔여액·과세 상태 반환
- card-picking-rate: 전월실적 3구간(기준선·한도/정액)을 입력받아 구간별 피킹률 비교표와 다음 구간까지 부족한 실적을 계산, 정률형·정액형 모두 지원, 체크카드 소득공제율 참고 지표
- mvno-24m-total: 요금제 A·B 두 개를 나란히 비교(차이·더 저렴한 요금제)하고 기존 통신사 위약금을 포함한 절약액·절약률을 계산, 0.5개월 반올림 규칙 명시
- 세 계산기 모두 logicJs·testCases(Python+JS 0원 교차검산)·shareCardSpec(1200×630 PNG)·i18nKeys·JSON-LD 포함

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `us-stock-tax` | 미국주식 양도소득세 계산기 | `/calc/us-stock-tax` | 라이브·기존 스펙 중복 0 · 공식 출처로 수식 고정 · 검색 수요 확인 · 썰박스 벤치마크 동일 도구 |
| 2 | `card-picking-rate` | 카드 피킹률 계산기 | `/calc/card-picking-rate` | 라이브·기존 스펙 중복 0 · 공식 출처로 수식 고정 · 검색 수요 확인 · 썰박스 벤치마크 동일 도구 |
| 3 | `mvno-24m-total` | 알뜰폰 24개월 총액 계산기 | `/calc/mvno-24m-total` | 라이브·기존 스펙 중복 0 · 공식 출처로 수식 고정 · 검색 수요 확인 · 썰박스 벤치마크 동일 도구 |

### 제외·보류 후보

| 후보 | 결정 | 사유 |
|---|---|---|
| 전기요금 누진제·에너지캐시백 계산기 | 제외(예비) | 라이브 /calc/electricity가 전기요금 계산을 이미 제공 — 의도 일부 중복. 1순위 3종이 중복 0건으로 확정되어 불필요 |
| 월급 고정비 누수·저축률 진단기 | 제외(예비) | 라이브 /calc/living-cost·/calc/salary와 의도가 겹치고 입력 항목이 자유 서술형이라 고정 수식·검산 테스트에 부적합 |
| 배당소득세 실수령 계산기 | 제외(예비) | 배당소득은 금융소득종합과세(2,000만 원 초과 시 다른 소득 합산) 구조가 복잡해 1차 팩 범위를 넘음 — 차기 팩 후보 |
| 주택청약 가점 계산기 | 제외 | 라이브 /calc/housing-score 이미 보유 — 중복 |
| 연말정산 카드 소득공제 계산기 | 제외 | 라이브 /calc/card 이미 보유 — 피킹률(연회비 차감 실질 혜택률)과는 의도가 다름 |
| eSIM 데이터 요금 계산기 | 제외 | 라이브 /calc/esim-data 이미 보유 — 알뜰폰 국내 요금제 24개월 총액과는 의도가 다름 |
| 적금 중도해지 이자 계산기 | 제외 | 2026-12-30 스펙(savings-early-withdrawal, a277ee33)으로 이미 스테이징 — 중복 |

중복 0건 근거: 선정 3종의 id(us-stock-tax·card-picking-rate·mvno-24m-total)와 slug(/calc/us-stock-tax·/calc/card-picking-rate·/calc/mvno-24m-total)가 라이브 26종 한국어 목록·41종 영문 목록·기존 스펙 7종 어디에도 없음(대소문자 무시 완전 일치 0건). 라이브 /calc/card, /calc/esim-data, /calc/electricity는 각각 연말정산 공제·해외 eSIM·전기요금으로 의도·산식이 다름.

## 2. 검산·출처 요약

- **테스트**: 40개(본 25 + 보충 15) · 통과 **40/40** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 795개)
- **출처**: 22개 전량 HTTP 200 (2026-12-31 19:12 KST)
- **금지어·PII**: 금지어 0건 · PII 0건

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `us-stock-tax` | 1626 | 17 | 5 | 3 | 1 | 13/13 | 9/9 |
| `card-picking-rate` | 1612 | 17 | 5 | 3 | 1 | 13/13 | 6/6 |
| `mvno-24m-total` | 1673 | 17 | 5 | 3 | 1 | 14/14 | 7/7 |

---

## 1) 미국주식 양도소득세 계산기 — 250만 원 공제·22%·손익통산 (`us-stock-tax`)

- **라우트**: `/calc/us-stock-tax` · 영문 `/en/calc/us-stock-tax` · 해시 `#calc-us-stock-tax`
- **seoTitle** (41자): 미국주식 양도소득세 계산기 — 250만 원 공제·22%·손익통산 | 디픽넷
- **seoDescription** (94자): 2026년 귀속 해외주식 양도소득세를 계산합니다. 손익통산, 연 250만 원 공제, 소득세 20%+지방세 2%, 달러 결제일 환율 환산, 이듬해 5월 확정신고 안내까지.
- **oneLiner**: 올해 실현한 해외주식 이익과 손실(원화 또는 달러·환율)을 넣으면 손익통산, 연 250만 원 기본공제, 소득세 20%+지방소득세 2%로 예상 양도소득세와 손실 통산 절세액을 계산합니다.
- **본문 글자(공백 제외)**: 1626자 (with spaces 2049) · 문단 17 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `inputMode` | 입력 방식 | segment | - | krw | -~- | 증권사 계산보조자료의 원화 금액이 있으면 원화 모드, 달러 매수·매도 금액과 환율만 있으면 달러 모드를 쓰세요. |
| `gainKrw` | 올해 실현 이익 합계 (원화) | text | 원 | 10000000 | 0~10000000000 | 원화 모드. 같은 해에 매도(결제)한 해외주식의 차익을 수수료·환율 반영 후 원화로 합친 금액입니다. |
| `lossKrw` | 올해 실현 손실 합계 (원화) | text | 원 | 0 | 0~10000000000 | 원화 모드. 같은 해에 팔아 확정한 손실만 셉니다. 평가손실(팔지 않은 손실)은 통산할 수 없습니다. |
| `buyUsd` | 매수(취득) 결제 금액 합계 (USD) | text | USD | 0 | 0~10000000 | 달러 모드. 취득가액에 해당하는 달러 금액(수수료 포함 가능)입니다. 소수 둘째 자리까지 입력하세요. |
| `buyRate` | 매수 결제일 기준환율 (원/USD) | text | 원 | 1350 | 0~5000 | 달러 모드. 취득 대금이 출금된 날의 외국환거래법상 기준환율(매매기준율)입니다. 소득세법 시행령 §178조의5. |
| `sellUsd` | 매도(양도) 결제 금액 합계 (USD) | text | USD | 0 | 0~10000000 | 달러 모드. 매도 대금(양도가액)의 달러 합계입니다. 소수 둘째 자리까지 입력하세요. |
| `sellRate` | 매도 결제일 기준환율 (원/USD) | text | 원 | 1350 | 0~5000 | 달러 모드. 양도 대금이 입금된 날의 기준환율입니다. 입금일이 여러 날이면 입금일별 환율로 나눠 합산하는 것이 정확합니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_normalize` | 원화 모드: totalGain = gainKrw, totalLoss = lossKrw · 달러 모드: cost = floor(round(buyUsd×100) × round(buyRate×100) / 10,000), proceeds = floor(round(sellUsd×100) × round(sellRate×100) / 10,000), netProfit = proceeds − cost | 시행령 §178조의5 외화환산 — 양도가액은 수령일, 필요경비는 지출일의 기준환율. |
| `F2_net_profit` | 원화 모드 netProfit = totalGain − totalLoss · 달러 모드 totalGain = max(0, netProfit), totalLoss = max(0, −netProfit) | 같은 과세기간 손익통산(국세청 안내). 서로 다른 자산 종류와는 통산하지 않음. |
| `F3_taxable_net` | taxableNet = max(0, netProfit) | 순손실이면 과세표준 0·세액 0. 손실은 이월되지 않음. |
| `F4_basic_deduction` | basicApplied = min(2,500,000, taxableNet); deductionRemaining = max(0, 2,500,000 − taxableNet) | 소득세법 §103①2호 주식등 양도소득금액 연 250만 원 공제. |
| `F5_tax_base` | taxBase = taxableNet − basicApplied | 소득세법 §95 양도소득과세표준. |
| `F6_income_tax` | incomeTax = floor(taxBase × 20 / 100) | 소득세법 §104①12나 — 국외주식 단일세율 20%(분리과세). |
| `F7_local_tax` | localTax = floor(taxBase × 2 / 100) | 지방세법 §103조의3①12나 — 개인지방소득세 1천분의 20. |
| `F8_total_tax` | totalTax = incomeTax + localTax | 과세표준의 22%와 같지만 국세·지방세를 각각 원 단위로 버림해 더함. |
| `F9_loss_saving` | lossSavingTax = taxWithoutLoss(totalGain) − totalTax  (taxWithoutLoss(x): 과표 max(0, x − 2,500,000)에 대해 F6~F8 적용) | 손실을 통산하지 않았다면 내야 했을 세액과의 차이. |
| `F10_effective_rate` | effectiveRatePct = round2(totalTax / totalGain × 100); combinedRatePct = round2(totalTax / taxBase × 100) | 실효세율은 실현 이익 대비, combinedRatePct는 과세표준 대비. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 원화 모드 — 올해 실현 이익 1,000만 원 | totalGain=10000000, totalLoss=0, netProfit=10000000, basicApplied=2500000, taxBase=7500000 | (1,000만−250만)=750만 과표 × 20%=150만 + 지방 2%=15만 → 165만 원(과표의 22%) |
| 본 | TC2 | 이익 2,000만·손실 500만 손익통산 | netProfit=15000000, basicApplied=2500000, taxBase=12500000, incomeTax=2500000, localTax=250000 | 통산 순이익 1,500만 → 과표 1,250만 → 275만 원. 손실 미통산(과표 1,750만→385만) 대비 110만 절세 |
| 본 | TC3 | 이익 200만 원 — 기본공제 250만 원 이하 | netProfit=2000000, basicApplied=2000000, taxBase=0, totalTax=0, deductionRemaining=500000 | §103 연 250만 원 공제 → 과표 0·세액 0, 남은 공제 50만 원 |
| 본 | TC4 | 이익 500만·손실 600만 — 순손실 | totalGain=5000000, totalLoss=6000000, netProfit=-1000000, taxBase=0, totalTax=0 | 순손실 −100만 → 세액 0. 손실 통산이 없었다면 과표 250만→55만 원 → 절세 55만 원. 손실 이월 없음 |
| 본 | TC5 | 달러 모드 — 매수 $10,000@1,300 / 매도 $12,000@1,350 | proceedsKrw=16200000, costKrw=13000000, netProfit=3200000, taxBase=700000, incomeTax=140000 | 양도 16,200,000 − 취득 13,000,000 = 차익 3,200,000 → 과표 700,000 → 140,000+14,000=154,000 |
| 본 | TC6 | 달러 모드 — 환율 하락으로 환차손 ($10,000 @1,400→1,300) | proceedsKrw=13000000, costKrw=14000000, netProfit=-1000000, taxBase=0, totalTax=0 | 달러로는 제자리여도 원화 환산 13,000,000−14,000,000=−1,000,000 → 세액 0(§178조의5 수령·지출일 기준환율) |
| 본 | TC7 | 이익 5,000만 원 — 고액 구간 | taxBase=47500000, incomeTax=9500000, localTax=950000, totalTax=10450000, effectiveRatePct=20.9 | 과표 4,750만 → 소득세 950만 + 지방세 95만 = 1,045만 원. 분리과세라 금액이 커져도 22% 그대로 |
| 보충 | SC1 | 통산 순이익 정확히 2,500,000원 — 공제 경계 | basicApplied=2500000, taxBase=0, totalTax=0, deductionRemaining=0, taxStatus=belowDeduction | 공제로 과표 0 |
| 보충 | SC2 | 통산 순이익 2,500,001원 — 과표 1원 | taxBase=1, incomeTax=0, localTax=0, totalTax=0, taxStatus=taxable | 과표 1원 → floor로 세액 0원 |
| 보충 | SC3 | 통산 순이익 2,500,010원 — 과표 10원 | taxBase=10, incomeTax=2, localTax=0, totalTax=2 | 과표 10원 → 소득세 2원, 지방세 floor(0.2)=0원 |
| 보충 | SC4 | 이익 300만·손실 100만 — 공제 이하로 내려가는 통산 | netProfit=2000000, taxBase=0, totalTax=0, lossSavingTax=110000 | 통산 후 순이익 200만 → 0원, 미통산 과표 50만→11만 원 절세 |
| 보충 | SC5 | 달러 모드 소수점 — $12,345.67@1,300.50 취득 / $15,000.25@1,333.25 양도 | proceedsKrw=19999083, costKrw=16055543, netProfit=3943540, taxBase=1443540, totalTax=317578 | 센트·환율 소수 둘째 자리까지 정수 연산 후 원 단위 버림 |
| 보충 | SC6 | 이익 0·손실 0 — 거래 없음 | netProfit=0, taxBase=0, totalTax=0, taxStatus=none, deductionRemaining=2500000 | 세액 0, taxStatus=none, 공제 250만 원 전액 잔여 |

### 핵심 요약 비교표

**손익통산·기본공제 후 예상 세액 (2026년 귀속, 20%+2%)**

| 실현 이익 | 실현 손실 | 과세표준 | 예상 세액 | 실효세율 |
|---|---|---|---|---|
| 200만 원 | 0원 | 0원 | 0원 | 0% |
| 500만 원 | 0원 | 250만 원 | 55만 원 | 11.0% |
| 1,000만 원 | 0원 | 750만 원 | 165만 원 | 16.5% |
| 2,000만 원 | 500만 원 | 1,250만 원 | 275만 원 | 13.75% |
| 5,000만 원 | 0원 | 4,750만 원 | 1,045만 원 | 20.9% |

### 체크리스트

1. 올해 매도(결제)일이 12월 31일 안에 들어오는 거래만 세는지 확인했습니다.
2. 평가손실이 아니라 실제로 팔아 확정한 손실만 넣었는지 확인했습니다.
3. 달러 거래라면 매수·매도 결제일의 기준환율로 환산했는지 확인했습니다.

### FAQ

- **Q. 미국주식 양도세는 무조건 22%인가요?**
  A. 해외주식 양도차익은 다른 소득과 합산하지 않는 분리과세로, 과세표준에 소득세 20%와 개인지방소득세 2%를 합친 22%가 적용됩니다. 다만 연 250만 원 기본공제를 빼고 나서의 과세표준에 적용하므로, 실제 이익 대비 실효세율은 이보다 낮습니다.
- **Q. 250만 원 공제는 매년 받을 수 있나요?**
  A. 네. 매년 1월 1일~12월 31일 결제분의 주식등 양도소득금액에서 연 250만 원을 공제합니다. 남은 공제액은 다음 해로 넘어가지 않고, 부부는 각자 본인 계좌 기준으로 따로 받습니다.
- **Q. 손실 난 종목은 어떻게 절세되나요?**
  A. 같은 해에 판 해외주식 이익과 손실을 합산하므로, 연말 전에 손실 종목을 팔아 손실을 확정하면 과세표준이 줄어듭니다. 팔지 않은 평가손실은 인정되지 않으며, 해외주식은 결제일이 매도 다음 영업일이라 연내 결제가 끝나도록 매도일을 잡아야 합니다.
- **Q. 신고는 언제, 어디서 하나요?**
  A. 매도한 다음 해 5월 1일~5월 31일에 홈택스에서 양도소득세를 신고·납부하고, 개인지방소득세는 위택스에서 따로 신고합니다. 국외주식은 예정신고가 없고 확정신고만 하며, 증권사 계산보조자료를 첨부하면 계산명세서 제출을 생략할 수 있습니다.
- **Q. 달러로 손해 보지 않았는데 왜 세금이 나오나요?**
  A. 세금은 원화 기준으로 계산하기 때문입니다. 달러 차익이 없어도 매도 결제일 환율이 매수 결제일 환율보다 높으면 원화 기준 차익이 생겨 과세됩니다. 반대로 환율이 내리면 달러 차익이 있어도 원화 손실로 세액이 0원이 될 수 있습니다.

### 주의 문구

- 이 결과는 2026년 귀속 소득세법·지방세법을 기준으로 한 참고용 추정치입니다. 실제 세액은 증권사 계산보조자료와 국세청 신고 결과에 따라 달라질 수 있습니다.
- 국내 대주주 주식·비상장주식과 같은 해에 양도했다면 손익통산과 250만 원 공제를 합쳐 신고해야 하므로 이 계산기의 세액과 달라집니다.
- 외국에 납부한 양도소득세(외국납부세액공제)와 필요경비 산입은 반영하지 않았습니다. 조세조약과 증빙에 따라 달라집니다.
- 중소기업 해외주식(세율 10%)과 미국 상장 ETF·배당소득은 별도 규정이 적용될 수 있으므로 증권사·세무서에서 확인하세요.
- 지방소득세는 지자체 조례로 표준세율(2%)의 50% 범위에서 가감될 수 있어 신고지에 따라 소액 차이가 날 수 있습니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `totalTax` — 예상 양도소득세
- 표시 항목: 예상 양도소득세(totalTax), 과세표준(taxBase), 소득세 20%(incomeTax), 지방소득세 2%(localTax), 손익통산 순이익(netProfit)
- 하단 각주: 비공식 참고용 추정치 · 2026년 귀속 소득세법 기준 (기준일 2026-12-31) / dpick.net/calc/us-stock-tax · 디픽넷
- 파일명 패턴: `dpick-us-stock-tax-{totalTax}.png`
- 공유 문구: 올해 해외주식 손익통산 후 예상 양도소득세는 {totalTax}원 (과세표준 {taxBase}원, 20%+2%) · 디픽넷 계산기

### 관련 계산기 링크

- `/calc/salary` 연봉 실수령액 계산기 — 해외주식 양도소득이 종합소득과 분리된다는 점을 비교해 보는 출발점
- `/calc/isa` ISA 계좌 세금 계산기 — 국내 투자 계좌의 비과세·분리과세와 비교
- `/calc/compound` 복리 계산기 — 환율·수익률을 반영한 장기 수익 시뮬레이션
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 5월 종합소득세·연말정산 일정과 함께 확인
- `/calc/gift-tax` 증여세 계산기 — 가족에게 해외주식을 증여한 뒤 양도 시 취득가액 특례 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `USST-LAW-94` | 법제처 국가법령정보센터 | 소득세법 제94조(양도소득의 범위) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=009400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 11025 |
| `USST-LAW-103` | 법제처 국가법령정보센터 | 소득세법 제103조(양도소득 기본공제) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010300&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5683 |
| `USST-LAW-104` | 법제처 국가법령정보센터 | 소득세법 제104조(양도소득세의 세율) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 15665 |
| `USST-LAW-110` | 법제처 국가법령정보센터 | 소득세법 제110조(양도소득과세표준 확정신고) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=011000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 6184 |
| `USST-DECREE-178-5` | 법제처 국가법령정보센터 | 소득세법 시행령 제178조의5(국외자산 양도차익의 외화환산) | 시행 2026. 12. 29. [대통령령 제36973호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=017805&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95+%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5192 |
| `USST-LOCAL-103-3` | 법제처 국가법령정보센터 | 지방세법 제103조의3(세율) | 시행 2026. 1. 1. [법률 제21308호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010303&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 16267 |
| `USST-NTS-8800` | 국세청 | 국세청 — 주식등 양도소득세(과세대상·국내외주식 손익통산·기본공제) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=8800 | 200 | 162981 |
| `USST-NTS-PR-20260504` | 국세청 | 국세청 보도자료 — '25년 귀속 양도소득세, 홈택스로 편리하게 신고하세요 (2026. 5. 4.) | 2026. 5. 4. | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2201&nttSn=1350890 | 200 | 188023 |
| `USST-NTS-BOOK-2026` | 국세청 | 국세청 발간책자 — 2026년 해외주식과 세금(개인투자자용) | 2026년 확인 | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?bbsId=131012&mi=13452&nttSn=1350977 | 200 | 189817 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=85, sampleEn 포함
- logicJs: `DPickCalcUsStockTax` — dukpy(Duktape) 교차검산 통과

---

## 2) 신용·체크카드 피킹률 계산기 — 연회비 차감 실질 혜택률·전월실적 구간 비교 (`card-picking-rate`)

- **라우트**: `/calc/card-picking-rate` · 영문 `/en/calc/card-picking-rate` · 해시 `#calc-card-picking-rate`
- **seoTitle** (43자): 카드 피킹률 계산기 — 연회비 차감 실질 혜택률·전월실적 구간 비교 | 디픽넷
- **seoDescription** (94자): 신용·체크카드 피킹률을 계산합니다. 월 사용액·연회비·전월실적 3구간 한도를 반영해 연 순혜택, 실질 피킹률, 손익분기 사용액, 다음 구간까지 필요한 실적을 보여줍니다.
- **oneLiner**: 월 평균 사용액·연회비·전월실적과 혜택률(또는 월 정액)을 넣으면 전월실적 구간별 한도를 적용해 연회비를 뺀 실질 피킹률, 연 순혜택, 손익분기 사용액을 계산합니다.
- **본문 글자(공백 제외)**: 1612자 (with spaces 2022) · 문단 17 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `cardType` | 카드 종류 | segment | - | credit | -~- | 체크카드는 대개 연회비가 없고 소득공제율이 30%(신용 15%)입니다. 피킹률 계산은 같고 소득공제율은 참고 지표로만 보여줍니다. |
| `annualFee` | 연회비 (1년) | text | 원 | 120000 | 0~1000000 | 국내전용·해외겸용 중 실제로 내는 연회비(기본+제휴). 무연회비 카드나 체크카드는 0. |
| `monthlySpend` | 월 평균 카드 사용액 | text | 원 | 1000000 | 0~50000000 | 최근 3개월 명세서 합계를 3으로 나눈 값이 가장 정확합니다. |
| `prevMonthSpend` | 전월실적 (실적 인정 금액) | text | 원 | 1000000 | 0~50000000 | 전월 1일~말일 사용액 중 할인받은 금액·무이자할부·세금·보험료 등 실적 제외 항목을 뺀 금액입니다. 카드사 앱에서 확인하세요. |
| `benefitMode` | 혜택 방식 | segment | - | rate | -~- | 캐시백·포인트 적립은 대개 정률형, 통신비·구독료 할인은 정액형입니다. |
| `benefitRatePct` | 기본 혜택률 (정률형) | text | % | 2.0 | 0~100 | 정률형에서 정액형으로 바꾸면 정액 금액만 사용합니다. 명세서의 '혜택 받은 금액 ÷ 사용액'으로 역산해도 됩니다. |
| `tier1Spend` | 1구간 최소 전월실적 | text | 원 | 300000 | 0~100000000 | 전월실적이 이 금액 이상이면 1구간 혜택이 적용됩니다. 미달이면 혜택 0원. |
| `tier1Benefit` | 1구간 월 혜택 한도 (정액형은 월 정액) | text | 원 | 10000 | 0~10000000 | 정률형에서는 월 혜택 한도, 정액형에서는 그 구간의 월 정액 혜택입니다. |
| `tier2Spend` | 2구간 최소 전월실적 | text | 원 | 500000 | 0~100000000 | 전월실적이 이 금액 이상이면 2구간이 적용됩니다. |
| `tier2Benefit` | 2구간 월 혜택 한도 (정액형은 월 정액) | text | 원 | 20000 | 0~10000000 | 2구간의 월 혜택 한도(정률형) 또는 월 정액(정액형)입니다. |
| `tier3Spend` | 3구간 최소 전월실적 | text | 원 | 1000000 | 0~100000000 | 전월실적이 이 금액 이상이면 3구간이 적용됩니다. |
| `tier3Benefit` | 3구간 월 혜택 한도 (정액형은 월 정액) | text | 원 | 30000 | 0~10000000 | 3구간의 월 혜택 한도(정률형) 또는 월 정액(정액형)입니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_tier_match` | tiers = 입력 3행을 (threshold, tier) 오름차순 정렬 · active = max{ i : prevMonthSpend ≥ threshold_i } (없으면 미달) | 전월실적이 마지막 구간보다 낮으면 혜택 0, shortfallToTier1 = tier1.threshold − prevMonthSpend. |
| `F2_raw_benefit_rate` | 정률형: rawBenefit = floor(monthlySpend × benefitRatePct / 100) | 정액형: rawBenefit = tier.benefit(월 정액). |
| `F3_cap` | 정률형: monthlyBenefit = cap > 0 and rawBenefit > cap ? cap : rawBenefit (capApplied = rawBenefit > cap) · 정액형: monthlyBenefit = cap | 구간별 월 혜택 한도. |
| `F4_annual_net` | annualBenefit = monthlyBenefit × 12; annualNet = annualBenefit − annualFee | 연회비를 1년치로 차감. |
| `F5_picking_rate` | pickingRatePct = round2(annualNet / (monthlySpend × 12) × 100) · grossRatePct = round2(monthlyBenefit / monthlySpend × 100) | 피킹률은 연회비 차감 실질 혜택률, grossRatePct는 연회비 차감 전. |
| `F6_fee_monthly` | feeMonthlyFloor = floor(annualFee / 12); monthlyNet = monthlyBenefit − feeMonthlyFloor | 월 단위 표시용(원 단위 버림). |
| `F7_breakeven` | 정률형: breakevenSpend = ceil(annualFee × 10,000 / (12 × rateHundredths)) — 단, 한도 때문에 연회비를 못 뽑으면 null | 연회비 ÷ (12 × 혜택률)과 같음. breakevenTierThreshold = 연 혜택 ≥ 연회비가 되는 첫 구간 기준선. |
| `F8_tier_compare` | 각 구간 i: 기준선에서 사용액 = threshold_i로 가정 → monthlyBenefitAtThreshold = 정률형 min(floor(threshold×rate), cap) / 정액형 cap; annualNetAtThreshold = monthlyBenefitAtThreshold×12 − annualFee; pickingRatePctAtThreshold = round2(annualNetAtThreshold/(threshold×12)×100) | 구간별 비교표. meetsNow = prevMonthSpend ≥ threshold. |
| `F9_next_tier` | nextTier.extraSpendNeeded = next.threshold − prevMonthSpend; monthlyBenefitIfReached = F2~F3을 next 구간 한도로 계산; monthlyBenefitGain = monthlyBenefitIfReached − monthlyBenefit | 다음 구간까지 필요한 전월실적과 늘어나는 혜택. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 신용, 연회비 12만·월 100만·전월 100만·정률 2% | activeTier=3, tierStatus=tier3, rawBenefit=20000, monthlyBenefit=20000, capApplied=False | 3구간(100만) 충족 → 혜택 20,000×12=240,000 − 연회비 120,000 = 120,000 → 피킹률 120,000÷12,000,000=1.00% |
| 본 | TC2 | 전월 40만 — 1구간(30만) 한도 1만 원에 걸림 | activeTier=1, tierStatus=tier1, rawBenefit=20000, monthlyBenefit=10000, capApplied=True | 원 혜택 20,000 > 1구간 한도 10,000 → 10,000×12−120,000=0 → 피킹률 0%. 다음 구간(50만)까지 10만 원 |
| 본 | TC3 | 전월 25만 — 전월실적 미달 | activeTier=0, tierStatus=below, monthlyBenefit=0, annualNet=-120000, pickingRatePct=-1.0 | 미달 → 혜택 0, 120,000÷12,000,000=−1.00%. 1구간까지 5만 원 부족 |
| 본 | TC4 | 정액형 — 월 3만 원 정액·연회비 20만·월 80만·전월 100만 | monthlyBenefit=30000, annualNet=160000, monthlyNet=13334, grossRatePct=3.75, pickingRatePct=1.67 | 정액 30,000×12−200,000=160,000 → 160,000÷9,600,000=1.67%. 손익분기 구간은 2구간(20,000×12≥200,000) |
| 본 | TC5 | 정률 2%·월 200만·전월 35만 — 1구간 한도 1만 바인딩 | activeTier=1, rawBenefit=40000, monthlyBenefit=10000, capApplied=True, grossRatePct=0.5 | 원 40,000 → 한도 10,000 → 연 순혜택 0 → 0.00% |
| 본 | TC6 | 정률 1.5%·연회비 18만·월 150만·전월 150만 | monthlyBenefit=22500, annualNet=90000, pickingRatePct=0.5, breakevenSpend=1000000, breakevenTierThreshold=500000 | 혜택 22,500×12=270,000−180,000=90,000 → 0.50%. 손익분기 사용액 180,000÷(12×1.5%)=1,000,000 |
| 본 | TC7 | 체크카드 — 연회비 0·월 50만·전월 50만·정률 1% | cardType=check, activeTier=2, monthlyBenefit=5000, annualNet=60000, pickingRatePct=1.0 | 2구간(50만) 5,000×12=60,000 → 1.00%. 체크카드 소득공제율 참고 30%(조특법 §126의2) |
| 본 | TC8 | 구간 입력이 뒤섞여도 기준선 오름차순 정렬(1M/30만/50만) | activeTier=3, activeThreshold=500000, activeCap=20000, monthlyBenefit=20000, pickingRatePct=1.0 | 정렬 후 [30만/1만, 50만/2만, 100만/3만] → 전월 60만은 원래 3번째 행(기준 50만) 구간, 다음 구간 100만 |
| 보충 | SC1 | 전월 정확히 50만 — 2구간 경계 | activeTier=2, monthlyBenefit=10000, annualNet=0, pickingRatePct=0.0 | 2구간, 혜택 10,000 → 연 순혜택 0 → 0.00% |
| 보충 | SC2 | 월 사용액 0 — 피킹률 0 가드 | monthlyBenefit=0, annualNet=-120000, grossRatePct=0.0, pickingRatePct=0.0 | 0으로 나누지 않고 0 반환 |
| 보충 | SC3 | 정액형·전월실적 미달 — 혜택 0·연회비만 부담 | tierStatus=below, monthlyBenefit=0, annualNet=-240000, pickingRatePct=-2.0, shortfallToTier1=200000 | 연 순혜택 −240,000 → −2.00% |
| 보충 | SC4 | 구간 기준선이 모두 0 — 마지막 구간(3) 적용 | activeTier=3, monthlyBenefit=3000, pickingRatePct=3.0 | 정렬 안정성 유지 → 3번째 행(3,000) 적용 |
| 보충 | SC5 | 정률 0% — 혜택 0·손익분기 없음 | monthlyBenefit=0, breakevenSpend=None, pickingRatePct=-0.5 | rate 0 → breakevenSpend null, 피킹률 −0.50% |

### 핵심 요약 비교표

**전월실적 구간별 비교 (연회비 12만 원·정률 2%·구간별 월 한도 1만/2만/3만 원)**

| 전월실적 구간 | 월 혜택 한도 | 기준선 사용액에서 월 혜택 | 연 순혜택 | 피킹률 |
|---|---|---|---|---|
| 1구간 30만 원 | 10,000원 | 6,000원 | −48,000원 | −1.33% |
| 2구간 50만 원 | 20,000원 | 10,000원 | 0원 | 0.00% |
| 3구간 100만 원 | 30,000원 | 20,000원 | 120,000원 | 1.00% |
| 미달 (30만 원 미만) | 혜택 없음 | 0원 | −120,000원 | −1.00%(사용액 100만 원 기준) |

### 체크리스트

1. 연회비(기본+제휴)와 월 평균 사용액을 최근 명세서에서 확인했습니다.
2. 전월실적에서 할인받은 금액·무이자할부 등 제외 항목을 빼고 넣었는지 확인했습니다.
3. 내 카드의 구간별 월 한도(또는 정액 혜택)를 상품설명서에서 확인해 3개 구간에 넣었습니다.

### FAQ

- **Q. 피킹률은 몇 %부터 쓸 만한 카드인가요?**
  A. 업계에서 흔히 쓰는 기준은 1% 안팎입니다. 다만 카드 혜택은 실적 조건·제외 항목·건당 조건에 따라 달라지므로, 이 계산기에서 내 사용액과 전월실적으로 실제 받을 혜택만 넣어 1%를 넘는지 확인하는 것이 가장 정확합니다.
- **Q. 연회비는 어떻게 반영하나요?**
  A. 1년치 연회비를 연 혜택 합계에서 빼고, 월 단위로 보여줄 때는 연회비 ÷ 12를 월 혜택에서 뺍니다. 첫 해 연회비 면제나 해지 시 일할 반환은 계산에 넣지 않았습니다.
- **Q. 전월실적에 안 잡히는 항목이 있나요?**
  A. 카드별로 다르지만 할인받은 금액, 무이자할부, 대학등록금, 국세·지방세, 4대보험료, 공과금·아파트관리비·보험료 등이 실적에서 빠지는 경우가 많습니다. 카드사 앱의 '전월실적' 화면에 표시된 인정 금액을 넣는 것이 안전합니다.
- **Q. 정액형 카드도 계산할 수 있나요?**
  A. 네. 혜택 방식을 '정액형'으로 바꾸면 구간별로 월 정액 혜택을 넣고, 사용액과 무관하게 그 금액이 적용됩니다. 사용액이 늘수록 피킹률은 낮아집니다.
- **Q. 체크카드는 어떻게 다른가요?**
  A. 체크카드는 대개 연회비가 없어 연회비 0원으로 넣으면 되고, 피킹률 공식은 신용카드와 같습니다. 대신 연말정산 소득공제율이 30%로 신용카드(15%)보다 높아 소득공제율을 참고 지표로 함께 보여줍니다.

### 주의 문구

- 이 결과는 입력한 혜택·연회비·구간 한도를 기준으로 한 참고용 계산입니다. 실제 청구·적립은 카드사 상품설명서와 약관에 따라 달라집니다.
- 전월실적 제외 항목, 건당 할인 조건, 업종 제한, 무이자할부·상품권 구매 제외는 자동 반영되지 않습니다.
- 포인트·마일리지의 현금 가치, 제휴 서비스(공항라운지·발렛 등)의 가치는 원 혜택에 임의로 환산해 넣지 않았습니다.
- 연회비 첫 해 면제, 해지 시 일할 반환, 전년도 실적에 따른 다음 해 연회비·혜택 변경은 계산에 넣지 않았습니다.
- 카드 발급·사용 이력이 신용평점에 영향을 줄 수 있으므로, 혜택 비교만으로 발급을 결정하지 마세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `pickingRatePct` — 피킹률
- 표시 항목: 피킹률(pickingRatePct), 월 혜택(monthlyBenefit), 연 순혜택 (연회비 차감)(annualNet), 손익분기 월 사용액(breakevenSpend), 적용 전월실적 구간(tierStatus)
- 하단 각주: 비공식 참고용 추정치 · 입력한 카드 조건 기준 (기준일 2026-12-31) / dpick.net/calc/card-picking-rate · 디픽넷
- 파일명 패턴: `dpick-card-picking-rate-{pickingRatePct}.png`
- 공유 문구: 이 카드 피킹률은 {pickingRatePct}% (월 혜택 {monthlyBenefit}원, 연 순혜택 {annualNet}원) · 디픽넷 계산기

### 관련 계산기 링크

- `/calc/card` 연말정산 카드 공제 계산기 — 피킹률과 별개로 연말정산 소득공제까지 비교
- `/calc/living-cost` 한 달 생활비 계산기 — 월 평균 사용액을 생활비 항목에서 확인
- `/calc/unit-price` 단가·용량 비교 계산기 — 카드 혜택이 붙는 소비의 실제 단가 비교
- `/calc/salary` 연봉 실수령액 계산기 — 소득공제율 15%·30%가 환급에 미치는 영향 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `CARD-FSS-GUIDE` | 금융감독원 | 금융감독원 — 신용카드가이드 (금융생활 길라잡이·금융소비자보호) | 2026년 확인 | https://www.fss.or.kr/fss/main/contents.do?menuNo=200499 | 200 | 717745 |
| `CARD-FINE-INTRO` | 금융감독원 (파인) | 금융감독원 금융상품 — 카드 거래단계별 정보(가입 전·가입 후) | 2026년 확인 | https://fine.fss.or.kr/main/prc/cd/cdintro.jsp?menuNo=900334 | 200 | 12033 |
| `CARD-FSS-CD010` | 금융감독원 | 금융감독원 — 주요서류 및 서식(신용카드 표준약관·핵심설명서·연회비 반환) | 2026년 확인 | https://www.fss.or.kr/main/prc/cd/sub/cd010.jsp?menuNo=900359 | 200 | 137088 |
| `CARD-FSS-TIP150` | 금융감독원 | 금융감독원 — 금융꿀팁 200선 (150) 신입사원의 금융상품 현명하게 가입하기(시리즈 제4편 신용카드) | 2024. 6. 18. | https://www.fss.or.kr/fss/bbs/B0000173/view.do?nttId=136623&menuNo=200498&pageIndex=1 | 200 | 658583 |
| `CARD-FSS-TIPS` | 금융감독원 | 금융감독원 — 금융꿀팁 200선 목록 | 2026년 확인 | https://www.fss.or.kr/fss/bbs/B0000173/list.do?menuNo=200498 | 200 | 675934 |
| `CARD-LAW-126-2` | 법제처 국가법령정보센터 | 조세특례제한법 제126조의2(신용카드 등 사용금액에 대한 소득공제) | 시행 2026. 9. 18. [법률 제21467호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=012602&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 18978 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=98, sampleEn 포함
- logicJs: `DPickCalcCardPicking` — dukpy(Duktape) 교차검산 통과

---

## 3) 알뜰폰 24개월 총액 계산기 — 유심비·할인 종료 후 요금까지 체감 월요금 비교 (`mvno-24m-total`)

- **라우트**: `/calc/mvno-24m-total` · 영문 `/en/calc/mvno-24m-total` · 해시 `#calc-mvno-24m-total`
- **seoTitle** (41자): 알뜰폰 24개월 총액 계산기 — 유심비·할인 종료 후 요금 비교 | 디픽넷
- **seoDescription** (97자): 알뜰폰 24개월 실납부 총액과 체감 월요금을 계산합니다. 유심비, 할인 기간 요금, 할인 종료 후 정상가, 사은품·포인트, 기존 통신사 위약금까지 반영해 절약액을 비교합니다.
- **oneLiner**: 유심비·할인 기간 요금·할인 종료 후 정상가·사은품을 넣으면 알뜰폰 24개월 실납부 총액, 체감 월요금, 기존 통신사 대비 절약액을 계산하고 두 요금제 A·B를 나란히 비교합니다.
- **본문 글자(공백 제외)**: 1673자 (with spaces 2103) · 문단 17 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `usimA` | 요금제 A — 유심비 (eSIM·무료 유심은 0) | text | 원 | 5000 | 0~200000 | 유심 구매·배송비입니다. eSIM이거나 무료 유심 이벤트면 0. 가입비·개통비가 따로 있으면 함께 넣으세요. |
| `discountMonthlyA` | 요금제 A — 할인 기간 월 요금 | text | 원 | 0 | 0~500000 | 1~N개월 동안 실제로 내는 특가 요금(부가세 포함 금액). |
| `discountMonthsA` | 요금제 A — 할인 기간 개월 (0~24) | text | 개월 | 6 | 0~24 | 특가 요금이 적용되는 개월 수. 24면 24개월 내내 할인가, 0이면 처음부터 정상 요금입니다. |
| `regularMonthlyA` | 요금제 A — 할인 종료 후 정상 요금 | text | 원 | 33000 | 0~500000 | 할인 기간이 끝난 뒤 매달 내는 요금(부가세 포함). 광고의 작은 글씨에 있는 금액입니다. |
| `giftA` | 요금제 A — 사은품·포인트 합계 (24개월) | text | 원 | 0 | 0~5000000 | 유지 조건을 채워 실제로 받을 수 있는 현금·캐시백·포인트만 넣으세요. 중도 해지 시 환수되는 금액은 빼세요. |
| `usimB` | 요금제 B — 유심비 (eSIM·무료 유심은 0) | text | 원 | 5000 | 0~200000 | 비교할 두 번째 요금제의 유심비·배송비입니다. |
| `discountMonthlyB` | 요금제 B — 할인 기간 월 요금 | text | 원 | 19800 | 0~500000 | 두 번째 요금제의 특가 요금입니다. |
| `discountMonthsB` | 요금제 B — 할인 기간 개월 (0~24) | text | 개월 | 24 | 0~24 | 24면 '평생 할인형'처럼 24개월 내내 같은 요금으로 계산합니다. |
| `regularMonthlyB` | 요금제 B — 할인 종료 후 정상 요금 | text | 원 | 33000 | 0~500000 | 두 번째 요금제의 할인 종료 후 정상 요금입니다. |
| `giftB` | 요금제 B — 사은품·포인트 합계 (24개월) | text | 원 | 0 | 0~5000000 | 두 번째 요금제에서 24개월 동안 실제 받을 수 있는 사은품·포인트입니다. |
| `currentMonthly` | 지금 쓰는 통신사 월 요금 | text | 원 | 40000 | 0~500000 | 비교 기준. 현재 계약의 월 요금(부가세 포함)입니다. |
| `currentPenalty` | 번호이동 시 위약금·유심비 등 일회성 비용 | text | 원 | 0 | 0~5000000 | 기존 통신사 약정 할인반환금·위약금과 새 유심비를 합친 금액. 기존 24개월 합계에만 더합니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_months_clamp` | discountMonths = min(24, max(0, discountMonths)) | 0~24개월 범위로 절단. |
| `F2_discount_total` | discountTotal = discountMonthly × discountMonths | 할인 기간 동안 내는 요금 합계. |
| `F3_regular_total` | regularTotal = regularMonthly × (24 − discountMonths) | 할인 종료 후 정상 요금 기간의 합계. |
| `F4_total` | total = max(0, usim + discountTotal + regularTotal − gift) | 24개월 실납부 총액. 음수면 0으로 절단(giftClamped=true). |
| `F5_effective_monthly` | effectiveMonthly = floor((total + 12) / 24) | 체감 월요금(원 단위 사사오입). |
| `F6_increase` | increaseAfterDiscount = regularMonthly − discountMonthly | 할인 종료 후 매달 늘어나는 금액. |
| `F7_compare_ab` | diffAB = totalA − totalB; cheaperPlan = 'A' if diffAB<0 else ('B' if diffAB>0 else 'same') | 두 요금제 24개월 총액 차이. |
| `F8_current_total` | currentTotal = currentMonthly × 24 + currentPenalty | 기존 통신사 24개월 합계(위약금·유심비 등 일회성 비용 포함). |
| `F9_saving` | savingA = currentTotal − totalA; savingRatePctA = round2(savingA / currentTotal × 100)  (B도 동일); bestPlan = A if savingA ≥ savingB else B | 절약액이 음수면 기존 통신사가 더 저렴하다는 뜻. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | A 0원×6개월→33,000 / B 19,800 평생할인 / 현재 40,000 | totalA=599000, effectiveMonthlyA=24958, increaseAfterDiscountA=33000, totalB=480200, effectiveMonthlyB=20008 | A: 5,000+0×6+33,000×18=599,000 → 체감 24,958 / B: 5,000+19,800×24=480,200 → 20,008 / 기존 960,000 대비 A 361,000(37.6%)·B 479,800(49.98%) |
| 본 | TC2 | 반값 12개월형 — 16,500×12 → 33,000×12, 유심 0원 | totalA=594000, effectiveMonthlyA=24750, diffAB=0, cheaperPlan=same | 16,500×12+33,000×12=594,000 → 체감 24,750 |
| 본 | TC3 | 고용량 6개월 특가형 — 9,900×6 → 44,000×18, 유심 11,000, 사은품 30,000 | totalA=832400, effectiveMonthlyA=34683, discountTotalA=59400, regularTotalA=792000, increaseAfterDiscountA=34100 | 11,000+59,400+792,000−30,000=832,400 → 체감 34,683 |
| 본 | TC4 | 할인 개월 0 — 24개월 전부 정상가 | totalA=792000, effectiveMonthlyA=33000, discountTotalA=0, regularTotalA=792000, increaseAfterDiscountA=23000 | 33,000×24=792,000 → 체감 33,000 |
| 본 | TC5 | 할인 개월 24 — 24개월 전부 할인가 | totalA=480200, effectiveMonthlyA=20008, discountTotalA=475200, regularTotalA=0 | 19,800×24+5,000=480,200 → 체감 20,008 |
| 본 | TC6 | 할인 개월 30 입력 — 24로 절단 | totalA=475200, effectiveMonthlyA=19800, discountTotalA=475200, regularTotalA=0 | 24개월 상한 → TC5와 동일 475,200(유심 0) |
| 본 | TC7 | 사은품이 요금 합계보다 큼 — 총액 0 하한 | totalA=0, effectiveMonthlyA=0, giftClampedA=True | 음수 총액은 0으로 절단(giftClamped=true) |
| 본 | TC8 | 기존 통신사가 더 저렴 — 절약액 음수 | currentTotal=360000, savingA=-239000, savingRatePctA=-66.39, savingB=-120200, savingRatePctB=-33.39 | 기존 360,000 → A −239,000, B −120,200 → bestPlan B |
| 본 | TC9 | 번호이동 위약금 100,000 포함 | currentTotal=1060000, savingA=461000, savingRatePctA=43.49, savingB=579800 | 기존 960,000+100,000=1,060,000 → A 461,000(43.49%) |
| 본 | TC10 | A·B 완전 동일 — cheaperPlan same | diffAB=0, diffAbs=0, cheaperPlan=same, bestPlan=A | 차이 0 → same, bestPlan A(동률) |
| 보충 | SC1 | 체감 월요금 반올림 경계 — 총액 599,999원 | totalA=599999, effectiveMonthlyA=25000 | 599,999÷24=24,999.958 → 반올림 25,000 |
| 보충 | SC2 | 유심비 0·사은품 0·할인 12개월 — 할인 종료 후 증가액 | totalA=597600, increaseAfterDiscountA=30000, savingA=722400, savingRatePctA=54.73 | 118,800+478,800=597,600 → 증가액 30,000, 기존 1,320,000 대비 722,400(54.73%) |
| 보충 | SC3 | 현재 월 요금 0 — 절약률 0 가드 | currentTotal=0, savingA=-480200, savingRatePctA=0.0, bestPlan=same | 분모 0 → 절약률 0.00% |
| 보충 | SC4 | 할인가가 정상가보다 큼 — 증가액 음수 그대로 반환 | totalA=834000, increaseAfterDiscountA=-7000, totalB=792000, diffAB=42000 | 240,000+594,000=834,000, 증가액 −7,000(경고 대상) |

### 핵심 요약 비교표

**알뜰폰 요금제 유형별 24개월 총액 예시 (부가세 포함)**

| 유형 | 할인 요금×개월 | 정상 요금×개월 | 유심·사은품 | 24개월 총액 | 체감 월요금 |
|---|---|---|---|---|---|
| 0원 6개월형 | 0원×6 | 33,000원×18 | 유심 5,000원 | 599,000원 | 24,958원 |
| 평생 할인형 | 19,800원×24 | 없음 | 유심 5,000원 | 480,200원 | 20,008원 |
| 반값 12개월형 | 16,500원×12 | 33,000원×12 | 유심 0원 | 594,000원 | 24,750원 |
| 고용량 6개월 특가형 | 9,900원×6 | 44,000원×18 | 유심 11,000원·사은품 30,000원 | 832,400원 | 34,683원 |

### 체크리스트

1. 할인 기간이 끝난 뒤 정상 요금과 매달 늘어나는 금액을 확인했습니다.
2. 유심비·eSIM 여부와 사은품·포인트의 유지·환수 조건을 확인했습니다.
3. 번호이동 시 기존 통신사 위약금·할인반환금을 기존 합계에 넣었는지 확인했습니다.

### FAQ

- **Q. 왜 24개월을 기준으로 계산하나요?**
  A. 알뜰폰 할인은 6개월·12개월처럼 짧게 끝나고 이후 정상 요금으로 올라가는 경우가 많습니다. 할인 기간과 정상 기간을 모두 포함하는 24개월로 봐야 실제 부담과 체감 월요금을 비교할 수 있습니다.
- **Q. 유심비는 얼마로 넣어야 하나요?**
  A. 유심을 새로 사는 경우 통신사·판매처마다 가격이 다르고 배송비가 붙을 수 있으므로, 신청 화면의 최종 결제 금액을 넣으세요. eSIM으로 개통하거나 무료 유심 이벤트면 0원으로 넣으면 됩니다.
- **Q. 사은품·포인트는 어떻게 반영되나요?**
  A. 24개월 동안 실제로 받을 수 있는 현금·캐시백·포인트를 원 단위로 넣으면 총액에서 한 번에 차감합니다. 몇 개월 이상 유지해야 주는지, 중도 해지 때 환수되는지 확인하고 받을 수 있는 금액만 넣는 편이 안전합니다.
- **Q. 할인 기간이 끝나면 요금이 얼마나 오르나요?**
  A. 결과의 '할인 종료 후 월 증가액'이 정상 요금과 특가 요금의 차이입니다. 예를 들어 6개월 0원 뒤 33,000원이 되는 조건이면 7개월째부터 매달 33,000원이 더 나가는 셈입니다.
- **Q. 기존 통신사와 비교할 때 무엇을 더 넣어야 하나요?**
  A. 지금 월 요금에 더해 번호이동 시 내는 위약금·약정 할인반환금과 새 유심비를 '일회성 비용' 칸에 넣으세요. 기존 24개월 합계에만 더해져서 알뜰폰으로 바꿨을 때의 실제 절약액이 나옵니다.

### 주의 문구

- 이 결과는 입력한 요금 조건을 단순 합산한 참고용 시뮬레이션입니다. 실제 청구 금액은 통신사 요금제·약정·부가서비스 조건에 따라 달라질 수 있습니다.
- 부가세는 요금제 표시가에 포함된 것으로 가정했습니다. 별도 표기된 요금은 부가세를 더해 입력하세요.
- 단말 할부금·소액결제·로밍·유료 부가서비스·가족결합 할인은 계산에 넣지 않았습니다.
- 알뜰폰은 이동통신 3사 요금감면 중복할인과 통신사 멤버십 혜택이 제공되지 않습니다.
- 약정 할인·할인반환금·사은품 환수 조건은 요금제마다 다르므로 신청 전 약관과 고객센터에서 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `effectiveMonthlyA` — 요금제 A 체감 월요금
- 표시 항목: 요금제 A 체감 월요금(effectiveMonthlyA), A 24개월 총액(totalA), B 24개월 총액(totalB), 더 저렴한 요금제(cheaperPlan), 기존 통신사 대비 절약액(savingA)
- 하단 각주: 비공식 참고용 추정치 · 입력한 요금 조건·부가세 포함 기준 (기준일 2026-12-31) / dpick.net/calc/mvno-24m-total · 디픽넷
- 파일명 패턴: `dpick-mvno-24m-total-{cheaperPlan}-{diffAbs}.png`
- 공유 문구: 알뜰폰 24개월 총액 A {totalA}원 · B {totalB}원, 체감 월요금 {effectiveMonthlyA}원 · 디픽넷 계산기

### 관련 계산기 링크

- `/calc/living-cost` 한 달 생활비 계산기 — 통신비를 줄인 만큼 월 고정비에서 차지하는 비중 확인
- `/calc/salary` 연봉 실수령액 계산기 — 월 실수령액 대비 통신비 비율 확인
- `/calc/unit-price` 단가·용량 비교 계산기 — 데이터 제공량당 원가 비교
- `/calc/esim-data` eSIM 데이터 요금 계산기 — 해외여행용 eSIM과 국내 요금제 비교
- `/calc/compound` 복리 계산기 — 매달 아낀 통신비를 적립·투자했을 때의 효과

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `MVNO-MSIT-HUB` | 과학기술정보통신부 | 과학기술정보통신부 보도자료 — '알뜰폰 허브' 10년 만에 전면 개편 (2025. 12. 23.) | 2025. 12. 23. | https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&mId=129&mPid=128&nttSeqNo=3186695&sCode=user | 200 | 131899 |
| `MVNO-HUB` | 과학기술정보통신부·한국정보통신진흥협회·알뜰폰 사업자 운영 | 알뜰폰 허브 — 알뜰폰 요금제·단말·혜택 통합 정보 포털 | 2026년 확인 | https://www.mvnohub.kr/ | 200 | 4362 |
| `MVNO-KAIT` | 한국정보통신진흥협회(KAIT) | 한국정보통신진흥협회 — 알뜰폰 허브사이트 운영 | 2026년 확인 | https://kcp.kait.or.kr/user/MainMenuList.do?cateSeq=8&menuSeq=131 | 200 | 55800 |
| `MVNO-MSIT-2026-2` | 과학기술정보통신부 | 과학기술정보통신부 보도자료 — 「이동통신시장 새로운 경쟁과 혁신 촉진방안 알뜰폰 2.0」 발표 (2026. 7. 31.) | 2026. 7. 31. | https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&nttSeqNo=3187613&sCode=user | 200 | 134111 |
| `MVNO-SMART-PREPAY` | 한국통신사업자연합회(KTOA) 운영 통신요금 정보포털 | 스마트초이스 — 알뜰폰(MVNO) 요금제 찾기 | 2026년 확인 | https://www.smartchoice.or.kr/smc/plan/prepay03.do | 200 | 208659 |
| `MVNO-SMART-COMPARE` | 한국통신사업자연합회(KTOA) | 스마트초이스 — 모바일 요금제 비교(약정할인·할인반환금 안내) | 2026년 확인 | https://www.smartchoice.or.kr/smc/plan/planCompare.do | 200 | 314429 |
| `MVNO-SMART-FAQ` | 한국통신사업자연합회(KTOA) | 스마트초이스 — 자주 묻는 질문(단말기 자급제·USIM 교체·선불요금제) | 2026년 확인 | https://smartchoice.or.kr/smc/support/faq.do?tab=B | 200 | 222289 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=98, sampleEn 포함
- logicJs: `DPickCalcMvnoTotal` — dukpy(Duktape) 교차검산 통과

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(26→29종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어 검사 결과: 총 0건 (검사 목록은 JSON compliance.forbiddenWordsChecked 참조)
- PII 패턴 검사: 이메일 0 · 휴대전화 0 · 주민번호 0
- 최종 검사 시각: 2026-12-31 19:13 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack2-20261231.json`
- `data/dpick-calc-omni-pack2-20261231.md`

