# 🧮 Omni형 신규 고의도 계산기 3차 팩(3종) — 2026-12-31 스테이징

- **packId**: `dpick-calc-omni-pack3-20261231` · **version**: `2026-12-31.3`
- **generatedAtKst**: 2026-12-31 19:27 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **근거**: `handoffs/🧮-omni형-신규-고의도-계산기-3차-3종-스테이징/plan.md`
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) — 1차·2차 팩에 이은 3차
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 4~5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2026-12-31 19:27 KST
- 한국어 계산기 **26종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, salary, severance, unemployment, unit-price, year-end-refund
- 영문 계산기 **41종** (sitemap /en/calc/*)
- 기존 신규 계산기 스펙 10종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `dividend-after-tax` | 배당소득세 실수령 계산기 | `/calc/dividend-after-tax` | 라이브·기존 스펙 중복 0 · 공식 출처로 수식 고정 · 검색 수요 확인 |
| 2 | `jeonse-vs-wolse-total` | 전세 vs 월세 총주거비 비교 계산기 | `/calc/jeonse-vs-wolse-total` | 라이브·기존 스펙 중복 0 · 공식 출처로 수식 고정 · 검색 수요 확인 |
| 3 | `moving-estimate` | 이사·입주청소 견적 계산기 | `/calc/moving-estimate` | 라이브·기존 스펙 중복 0 · 공식 출처로 수식 고정 · 검색 수요 확인 |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 배당소득세·월배당 실수령 계산기 (dividend-after-tax) | 선정 (1순위) | 라이브·기존 스펙 0건. /calc/isa는 ISA vs 일반계좌 절세 비교, /calc/compound는 배당 재투자 시뮬레이션, /calc/deposit은 예·적금 이자로 의도가 다름. 소득세법 §14③6호·§129①2나·§129④·§57·§62와 지방세법 §103조의13①, 한미 조세조약 §12②(a)로 수식 고정. Suggest "배당소득세 계산기·미국 배당소득세 계산기·배당금 세금 계산기·금융소득종합과세 2000만원". 2차 팩 검토 당시 "차기 팩 후보"로 보류했던 도구. |
| 전세 vs 월세 총주거비 비교 계산기 (jeonse-vs-wolse-total) | 선정 (2순위, 교체 투입) | 라이브·기존 스펙 0건. /calc/rent-conversion은 전월세 전환율 단독 계산, /calc/loan은 전세대출 상환액 계산으로 의도가 다름. 주택임대차보호법 §4①·§7의2와 시행령 §9, 한국은행 기준금리(2026-11-26 3.25%)로 상한 5.25%를 고정. Suggest "전세 월세 비교 계산기·전세 대출 이자 월세 비교·전세vs월세". 3순위 후보 stock-avg-price가 라이브 /calc/averaging과 정면 중복되어 계획서에 예시된 교체 도구로 투입. |
| 이사·입주청소 참고 견적 계산기 (moving-estimate) | 선정 (3순위, 교체 투입) | 라이브·기존 스펙 0건. 공정거래위원회 이사화물 표준약관 제10035호(계약금 10%·해제 손해배상·연착 배상), 한국부동산원 2024 포장이사 비용 조사, 한국소비자원 주의보(2026.4.21.·2026.7.21.)로 구조·상수를 고정. Suggest "이사비용 계산기·입주청소 비용·이사 비용 견적". 2순위 후보 fixed-cost-leak가 라이브 /calc/living-cost와 의도가 겹쳐 계획서에 예시된 교체 도구로 투입. |
| 월급 고정비 누수·저축률 진단기 (fixed-cost-leak) | 제외 — 교체 (라이브 중복) | 라이브 /calc/living-cost "한 달 생활비 계산기 — 월급에서 4대보험·월세·공과금·교통·송금을 빼고 한 달에 남는 돈을 계산"과 핵심 의도(월급에서 고정비·생활비를 빼고 남는 돈·저축률 진단)가 겹침. 2차 팩에서도 같은 이유로 제외했으며, 계획서 지침에 따라 전세 vs 월세 총주거비 비교기로 교체. |
| 주식 물타기·평단가·본전 상승률 계산기 (stock-avg-price) | 제외 — 교체 (라이브 중복) | 라이브 /calc/averaging "주식 물타기 계산기 — 추가 매수 후 평균 단가, 총 투자금, 손익률, 본전까지 필요한 상승률과 목표 수익률 도달 가격을 계산"이 같은 의도·같은 산식을 이미 제공. 계획서 지침에 따라 이사·입주청소 참고 견적기로 교체. |
| 전기요금 누진제·에너지캐시백 계산기 | 제외 (예비) | 라이브 /calc/electricity가 전기요금 누진제·기후환경요금·연료비조정요금을 이미 계산 — 의도 중복 |
| 주택청약 가점 계산기 | 제외 | 라이브 /calc/housing-score 이미 보유 — 중복 |
| 연말정산 카드 소득공제 계산기 | 제외 | 라이브 /calc/card 이미 보유 — 중복 |
| ISA 절세 비교 계산기 | 제외 | 라이브 /calc/isa 이미 보유 — 배당 15.4% 비교가 포함되어 있으나 배당 원천징수 단독 계산과는 의도가 다름(배당 계산기는 별도 선정) |
| 적금 중도해지 이자 계산기 | 제외 | 2026-12-30 스펙(savings-early-withdrawal, a277ee33)으로 이미 스테이징 — 중복 |
| 미국주식 양도소득세·카드 피킹률·알뜰폰 24개월 총액 | 제외 | 2차 Omni 팩(95394ce3)으로 이미 스테이징 — 중복 |
| 근로장려금·상속세·부동산 중개보수 | 제외 | 1차 Omni 팩(de5f067b)으로 이미 스테이징 — 중복 |

중복 0건 근거: 선정 3종의 id(dividend-after-tax·jeonse-vs-wolse-total·moving-estimate)와 slug(/calc/dividend-after-tax·/calc/jeonse-vs-wolse-total·/calc/moving-estimate)가 라이브 26종 한국어 목록·41종 영문 목록·기존 스펙 10종 어디에도 없음(대소문자 무시 완전 일치 0건). 라이브 /calc/averaging·/calc/living-cost와 겹치던 원 후보 2종(stock-avg-price·fixed-cost-leak)은 계획서 지침대로 교체했다.

### Google Suggest 검색 수요 근거

- `배당소득세 계산기` → "배당소득세 계산기", "미국 배당소득세 계산기"
- `배당소득세` → "배당소득세", "배당소득세율", "배당소득세 분리과세", "배당소득세 계산기", "배당소득세 세율", "배당소득세 2000 만원 디시"
- `배당금 세금` → "배당금 세금", "배당금 세금 계산기", "배당금 세금 면제", "배당금 세금 기준", "배당금 세금 디시", "배당금 세금 원천징수"
- `미국 배당소득세` → "미국 배당소득세", "미국 배당소득세 2 000 만원", "미국 배당소득세율", "미국 배당소득세 계산기", "미국 배당소득세 분리과세", "미국 주식 배당소득세"
- `해외주식 배당소득세` → "해외주식 배당소득세", "해외주식 배당소득세 신고", "해외주식 배당소득세 디시", "해외주식 배당소득세 원천징수", "해외주식 배당소득세율", "해외주식 배당소득세 환급"
- `금융소득종합과세 2000만원` → "금융소득종합과세 2000만원 초과분", "금융소득종합과세 2000만원", "isa 2000만원 금융소득종합과세"
- `전세 월세 비교` → "전세 월세 비교", "전세 월세 비교 계산기", "전세 대출 월세 비교", "전세 월세 가격 비교", "전세 대출 이자 월세 비교", "전세 이자 월세 비교"
- `전세vs월세` → "전세vs월세", "전세vs월세 디시", "전세vs월세 블라인드"
- `전세 월세 계산기` → "전세 월세 계산기", "전세 월세 전환 계산기", "전세 월세 비교 계산기", "반전세 월세 계산기", "월세 전세 환산 계산기"
- `전세 대출 이자 월세 비교` → "전세 대출 이자 월세 비교"
- `이사비용 계산기` → "이사비용 계산기"
- `이사비용` → "이사비용", "이사비용 평균", "이사비용 견적", "이사비용 지원", "이사비용 디시", "이사비용 계산기"
- `이사 비용 견적` → "이사 비용 견적", "이사 비용 견적 디시", "이사 비용 견적서", "이사 방문 견적 비용", "포장 이사 비용 견적", "원룸 이사 비용 견적"
- `입주청소 비용` → "입주청소 비용", "입주청소 비용 디시", "입주청소 비용 누가", "입주청소 비용 더쿠", "입주청소 비용 부담", "원룸 입주청소 비용"

## 2. 검산·출처 요약

- **테스트**: 41개(본 21 + 보충 20) · 통과 **41/41** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 1162개)
- **출처**: 25개 전량 HTTP 200 (2026-12-31 19:27 KST)
- **금지어·PII**: 금지어 0건 · PII 0건

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `dividend-after-tax` | 1603 | 19 | 5 | 3 | 1 | 13/13 | 12/12 |
| `jeonse-vs-wolse-total` | 1642 | 16 | 5 | 3 | 1 | 14/14 | 7/7 |
| `moving-estimate` | 1790 | 19 | 5 | 3 | 1 | 14/14 | 6/6 |

---

## 1) 배당소득세·월배당 실수령 계산기 — 국내 15.4% vs 미국 15%·2,000만 원 경고 (`dividend-after-tax`)

- **라우트**: `/calc/dividend-after-tax` · 영문 `/en/calc/dividend-after-tax` · 해시 `#calc-dividend-after-tax`
- **seoTitle** (44자): 배당소득세·월배당 실수령 계산기 — 국내 15.4% vs 미국 15% | 디픽넷
- **seoDescription** (110자): 배당소득세 실수령액을 계산합니다. 국내 배당 15.4%, 미국 배당 현지 15%, 중국 10% 차액 원천징수, 외국납부세액 차감, 2,000만 원 금융소득종합과세 기준선 경고, 월배당 실수령액까지.
- **oneLiner**: 국내·해외 배당금과 현지 원천징수율을 넣으면 국내 15.4%·미국 15% 등 세금 내역, 세후 연간·월평균 실수령액, 2,000만 원 금융소득종합과세 기준선 초과 여부를 계산합니다.
- **본문 글자(공백 제외)**: 1603자 (with spaces 1996) · 문단 19 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `stockMarket` | 배당 주식 종류 | segment | - | domestic | -~- | 국내주식·국내 상장 ETF는 15.4%가 원천징수됩니다. 해외주식은 현지 원천징수율을 직접 넣으세요. |
| `grossDividend` | 연간 세전 배당금 총액 | text | 원 | 5000000 | 0~100000000000 | 1년 동안 받는 배당금(세금 떼기 전) 합계입니다. 월배당이면 월 배당금 × 12로 넣으세요. |
| `foreignWithholdingPct` | 현지 원천징수율 (해외주식만) | text | % | 15.0 | 0~50 | 한미 조세조약 일반 배당 제한세율은 15%입니다. 중국 10%, 일본 15% 등 증권사 배당 내역서의 현지 원천징수율을 넣으세요. 국내주식에는 쓰지 않습니다. |
| `otherFinancialIncome` | 올해 이미 받은 다른 이자·배당소득 | text | 원 | 0 | 0~100000000000 | 같은 해 국내 예·적금 이자, 다른 배당·펀드 분배금 등 금융소득 합계입니다. 2,000만 원 종합과세 기준 판단에만 씁니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_domestic` | 국내: domIncomeTax = floor(gross × 14 / 100), domLocalTax = floor(domIncomeTax × 10 / 100), domTotalTax = domIncomeTax + domLocalTax, domNet = gross − domTotalTax | 소득세법 §129①2나(14%) + 지방세법 §103조의13①(소득세의 10% = 1.4%). |
| `F2_foreign_withholding` | fwTax = floor(gross × fwPct / 100)  (fwPct는 1/100% 정수로 반올림 후 정수 연산) | 현지 원천징수 — 미국은 한미 조세조약 §12②(a) 15%. |
| `F3_foreign_credit` | credit = min(fwTax, domIncomeTax); foreignIncomeTax = domIncomeTax − credit; foreignLocalTax = floor(foreignIncomeTax × 10 / 100) | 소득세법 §129④ — 국내 원천징수세액에서 외국세액을 차감. 외국세액이 더 크면 초과분은 없는 것으로 봄. |
| `F4_foreign_total` | foreignTotalTax = fwTax + foreignIncomeTax + foreignLocalTax; foreignNet = gross − foreignTotalTax | 미국 15%면 foreignIncomeTax=0, foreignLocalTax=0 → 총 15%. |
| `F5_net_monthly` | netMonthly = round_half_up(netDividend / 12) | 월배당 참고용 월평균 실수령액(반올림). |
| `F6_effective_rate` | effectiveTaxRatePct = round2(totalTax / gross × 100); netRatePct = round2(netDividend / gross × 100) | 실효세율과 실수령률(비율만 소수 둘째 자리 사사오입). |
| `F7_comprehensive` | financialIncomeTotal = gross + otherFinancialIncome; exceeded = financialIncomeTotal > 20,000,000; excess = max(0, total − 20,000,000); remaining = max(0, 20,000,000 − total) | 소득세법 §14③6호 — '2천만 원 초과'만 종합과세. |
| `F8_compare` | diffForeignVsDomestic = foreignNet − domNet | 같은 세전 배당금을 국내·해외로 받았을 때의 실수령 차이. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 국내 배당 500만 원 — 14% + 지방세 1.4% | incomeTax=700000, localTax=70000, totalTax=770000, netDividend=4230000, netMonthly=352500 | 5,000,000×14%=700,000 + 그 10%=70,000 → 770,000, 실수령 4,230,000(84.6%), 월 352,500. 같은 배당 미국(15%) 실수령 4,250,000과 20,000 차이 |
| 본 | TC2 | 미국 배당 1,000만 원 — 현지 15% 원천징수 | foreignWithholding=1500000, foreignTaxCredit=1400000, incomeTax=0, localTax=0, totalTax=1500000 | 현지 1,500,000(15%) > 국내 소득세 1,400,000(14%) → 소득세·지방세 0, 세금 1,500,000, 실수령 8,500,000(85%), 월 708,333 |
| 본 | TC3 | 중국 배당 100만 원 — 현지 10%, 차액만 국내 원천징수 | foreignWithholding=100000, foreignTaxCredit=100000, incomeTax=40000, localTax=4000, totalTax=144000 | 현지 100,000 + 국내 소득세 140,000−100,000=40,000 + 그 10%=4,000 → 144,000(14.4%), 실수령 856,000 |
| 본 | TC4 | 미국 배당 1,000만 + 다른 금융소득 1,500만 → 2,000만 원 초과 | financialIncomeTotal=25000000, comprehensiveStatus=exceeded, excessOverThreshold=5000000, remainingToThreshold=0, totalTax=1500000 | 합계 2,500만 > 2,000만 → exceeded, 초과 500만, 남은 한도 0. 원천징수는 1,500,000 그대로(추가 세액은 5월 종합소득세 신고) |
| 본 | TC5 | 국내 배당 500만 + 다른 금융소득 1,500만 = 정확히 2,000만 원 경계 | financialIncomeTotal=20000000, comprehensiveStatus=within, excessOverThreshold=0, remainingToThreshold=0, totalTax=770000 | 소득세법 §14③6호 '2천만 원 초과'만 종합과세 → 정확히 2,000만은 within, 남은 한도 0 |
| 본 | TC6 | 배당 0원 — 거래 없음 | totalTax=0, netDividend=0, netMonthly=0, effectiveTaxRatePct=0.0, remainingToThreshold=20000000 | 0으로 나누지 않고 세금 0·실효세율 0%, 남은 한도 2,000만 원 |
| 본 | TC7 | 국내 배당 1,000만 원 | incomeTax=1400000, localTax=140000, totalTax=1540000, netDividend=8460000, netMonthly=705000 | 1,400,000 + 140,000 = 1,540,000(15.4%), 실수령 8,460,000, 월 705,000. 미국(8,500,000)보다 40,000 적음 |
| 보충 | SC1 | 국내 배당 10원 — 원 단위 버림 | incomeTax=1, localTax=0, totalTax=1, netDividend=9, effectiveTaxRatePct=10.0 | 소득세 floor(1.4)=1원, 지방세 floor(0.1)=0원 → 세금 1원, 실수령 9원 |
| 보충 | SC2 | 미국 배당 100만 원·현지 15% | foreignWithholdingTax=150000, foreignTaxCredit=140000, foreignIncomeTax=0, foreignLocalTax=0, foreignTotalTax=150000 | 현지 150,000, 공제 140,000(한도), 국내 납부 0 → 총 150,000, 실수령 850,000 |
| 보충 | SC3 | 미국 배당 100만 원·현지 20% — 조약 미적용 등 초과 원천징수 | foreignWithholdingTax=200000, foreignTaxCredit=140000, foreignTotalTax=200000, foreignNetDividend=800000, effectiveTaxRatePct=20.0 | 현지 200,000, 공제는 국내 소득세 140,000까지 → 60,000은 환급·공제 불가(없는 것으로 봄, §129④ 후단) → 실수령 800,000 |
| 보충 | SC4 | 해외 배당·현지 원천징수율 0% — 국내 15.4% 전액 과세 | foreignWithholdingTax=0, foreignTaxCredit=0, foreignIncomeTax=140000, foreignLocalTax=14000, foreignTotalTax=154000 | 현지세 0 → 국내 소득세 140,000 + 지방세 14,000 = 154,000, 국내주식과 동일 |
| 보충 | SC5 | 국내 배당 3,333,333원 — 끝자리 반올림 | incomeTax=466666, localTax=46666, totalTax=513332, netDividend=2820001, netMonthly=235000 | 소득세 floor(466,666.62)=466,666, 지방세 floor(46,666.6)=46,666 → 513,332, 실수령 2,820,001 |
| 보충 | SC6 | 문자·음수 입력 — 0으로 클램프 | grossDividend=0, otherFinancialIncome=0, foreignWithholdingPct=0.0, totalTax=0, netDividend=0 | NaN·음수 → 0, 현지세율 0%로 클램프 |

### 핵심 요약 비교표

**같은 세전 배당 1,000만 원 — 국내·미국·중국 비교 (2026년 귀속)**

| 구분 | 국내주식·국내 ETF | 미국주식 (현지 15%) | 중국주식 (현지 10%) |
|---|---|---|---|
| 현지 원천징수 | 0원 | 1,500,000원 | 1,000,000원 |
| 국내 소득세 14% | 1,400,000원 | 0원 (전액 차감) | 400,000원 |
| 지방소득세 (소득세의 10%) | 140,000원 | 0원 | 40,000원 |
| 세금 합계 | 1,540,000원 (15.4%) | 1,500,000원 (15.0%) | 1,440,000원 (14.4%) |
| 세후 실수령 | 8,460,000원 | 8,500,000원 | 8,560,000원 |

### 체크리스트

1. 증권사 배당 내역서에서 세전 배당금과 현지 원천징수 금액을 먼저 확인하세요.
2. 같은 해 이자·배당 합계가 2,000만 원을 넘으면 다음 해 5월 종합소득세 신고 대상입니다.
3. 해외 증권사에서 직접 받은 배당은 금액과 관계없이 종합소득세 신고 대상이니 합산해 넣으세요.

### FAQ

- **Q. 국내 배당과 미국 배당의 세율 차이는 얼마인가요?**
  A. 국내 배당은 소득세 14%와 지방소득세 1.4%를 합쳐 15.4%, 미국 배당은 한미 조세조약에 따라 현지에서 15%를 떼고 국내 추가 세금이 없어 15.0%입니다. 1,000만 원 기준 차이는 4만 원입니다.
- **Q. 미국 배당에도 지방소득세 1.4%를 더 내나요?**
  A. 아니요. 지방소득세는 국내 소득세의 10%라서, 외국납부세액을 빼고 남은 국내 소득세가 0이면 지방소득세도 0원입니다.
- **Q. 2,000만 원 기준은 세전인가요, 세후인가요?**
  A. 세전 금액이고 부부 합산이 아니라 개인별 기준입니다. 국내 예·적금 이자, 국내외 배당, 펀드 분배금을 모두 더해 판단합니다.
- **Q. 월배당 ETF는 어떻게 넣나요?**
  A. 월 배당금에 12를 곱한 연간 세전 배당금을 넣으세요. 계산기가 세금을 뺀 연간 실수령액을 12로 나눠 월평균 실수령액을 보여 줍니다.
- **Q. ISA나 연금저축에서 받은 배당도 같은가요?**
  A. 아닙니다. ISA는 해지할 때, 연금계좌는 꺼낼 때 계좌의 과세 규칙을 따르므로 이 계산기의 15.4%·15% 원천징수와 다릅니다.

### 주의 문구

- 이 계산기는 원천징수 단계의 세금과 실수령액을 계산합니다. 2,000만 원을 넘는 경우의 추가 종합소득세·건강보험료는 다른 소득과 공제에 따라 달라 직접 계산하지 않습니다.
- 현지 원천징수율은 한미 조세조약 제한세율(미국 15%)을 기본값으로 두었습니다. W-8BEN 미제출 등으로 30%가 원천징수됐다면 실제 세율을 입력하세요.
- 고배당기업 배당 분리과세, 국내 상장 해외 ETF의 외국납부세액 처리, 해외 증권사 직접 계좌는 계산 범위 밖입니다. 실제 신고는 국세청 홈택스 안내와 세무 전문가 확인을 권합니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `netDividend` — 세후 연간 실수령액
- 표시 항목: 세후 연간 실수령액(netDividend), 세금 합계(totalTax), 실효세율(effectiveTaxRatePct), 월평균 실수령액(netMonthly), 해외주식 기준 실수령(비교)(foreignNetDividend)
- 하단 각주: 비공식 참고용 추정치 · 2026년 귀속 소득세법·한미 조세조약 기준 (기준일 2026-12-31) / dpick.net/calc/dividend-after-tax · 디픽넷
- 파일명 패턴: `dpick-dividend-after-tax-{totalTax}.png`
- 공유 문구: 배당 {grossDividend}원 → 세금 {totalTax}원, 세후 실수령 {netDividend}원(실효세율 {effectiveTaxRatePct}%) · 디픽넷 계산기

### 관련 계산기 링크

- `/calc/salary` 연봉 실수령액 계산기 — 배당과 합산되는 근로소득·종합소득세 구간을 확인하는 출발점
- `/calc/isa` ISA 절세 비교 계산기 — 일반계좌 15.4% 과세와 ISA 비과세·9.9% 분리과세 비교
- `/calc/deposit` 예·적금 이자 계산기 — 2,000만 원 기준에 함께 합산되는 이자소득 계산
- `/calc/compound` 월배당·복리 시뮬레이터 — 배당 재투자로 월배당이 늘어나는 흐름 시뮬레이션
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 5월 종합소득세·연말정산 일정과 함께 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `DIV-LAW-14` | 법제처 국가법령정보센터 | 소득세법 제14조(소득의 구분) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=001400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 10304 |
| `DIV-LAW-17` | 법제처 국가법령정보센터 | 소득세법 제17조(배당소득의 범위) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=001700&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 13931 |
| `DIV-LAW-57` | 법제처 국가법령정보센터 | 소득세법 제57조(외국납부세액공제 등) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=005700&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 7640 |
| `DIV-LAW-62` | 법제처 국가법령정보센터 | 소득세법 제62조(종합소득 산출세액의 계산 — 비교과세) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=006200&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 7006 |
| `DIV-LAW-127` | 법제처 국가법령정보센터 | 소득세법 제127조(원천징수의무) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=012700&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 9778 |
| `DIV-LAW-129` | 법제처 국가법령정보센터 | 소득세법 제129조(원천징수세율) | 시행 2026. 1. 1. [법률 제21221호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=012900&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 15587 |
| `DIV-LOCAL-103-13` | 법제처 국가법령정보센터 | 지방세법 제103조의13(특별징수의무 — 개인지방소득세) | 시행 2026. 1. 1. [법률 제21308호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010313&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 7003 |
| `DIV-TREATY-US` | 법제처 국가법령정보센터 (조약 제693호) | 대한민국과 미합중국간의 소득에 관한 조세의 이중과세 회피와 탈세방지 및 국제무역과 투자의 증진을 위한 협약 제12조(배당) | 발효 1979. 10. 20. | https://www.law.go.kr/LSW/trtyInfoR.do?trtySeq=1711 | 200 | 78261 |
| `DIV-NTS-7896` | 국세청 | 국세청 — 금융(이자·배당)소득 (종합과세와 분리과세) | 2026년 확인 | https://nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7896&mi=6471 | 200 | 197953 |
| `DIV-NTS-FIN-2025` | 국세청 개인납세국 소득세과 | 국세청 — 2025년 귀속 금융소득 종합과세 해설 (2026. 4. 발간) | 2026. 4. 30. | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2243&nttSn=1350865 | 200 | 198475 |
| `DIV-NTS-FOREIGN` | 국세청 | 국세청 — 2025년 신고안내 해외주식과 세금 (개인투자자용) | 2025년 신고안내 | https://taxlaw.nts.go.kr/downloadPDFFile.do?fleId=300000000001047678&fleSn=923559 | 200 | 341693 |
| `DIV-NTS-TREATY-TABLE` | 국세청 | 국세청 — 조세조약상 이자, 배당, 사용료 등 제한세율 요약표 (2025년 8월 현재) | 2025. 8. 22. | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2516&nttSn=1344917 | 200 | 192639 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=80, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 전세 vs 월세 총주거비 비교 계산기 — 2년 총비용·전월세전환율 상한·손익분기 월세 (`jeonse-vs-wolse-total`)

- **라우트**: `/calc/jeonse-vs-wolse-total` · 영문 `/en/calc/jeonse-vs-wolse-total` · 해시 `#calc-jeonse-vs-wolse-total`
- **seoTitle** (48자): 전세 vs 월세 총주거비 비교 계산기 — 2년 총비용·전환율 5.25% 상한 | 디픽넷
- **seoDescription** (97자): 전세와 월세 2년 총주거비를 비교합니다. 보증금 기회비용·전세대출 이자·월세·관리비 합산, 전월세전환율 상한(기준금리+2%p) 초과 여부, 손익분기 월세, 월 환산 차이까지.
- **oneLiner**: 전세 보증금·대출·월세·관리비·금리를 넣으면 2년 총주거비와 월 환산 비용을 비교하고, 전월세전환율 상한으로 계산한 월세 상한 초과 여부와 손익분기 월세를 알려 줍니다.
- **본문 글자(공백 제외)**: 1642자 (with spaces 2052) · 문단 16 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `months` | 거주 기간 (개월) | text | 개월 | 24 | 1~120 | 주택임대차보호법상 2년 미만 계약도 2년으로 보므로 기본값은 24개월입니다. |
| `jeonseDeposit` | 전세 보증금 | text | 원 | 300000000 | 0~30000000000 | 전세 계약의 보증금 전액입니다. |
| `jeonseLoan` | 전세자금 대출금 | text | 원 | 0 | 0~30000000000 | 전세 보증금 중 대출받은 금액입니다. 나머지 자기자금은 예금 이자(기회비용)로 계산합니다. |
| `jeonseLoanRatePct` | 전세대출 연이자율 | text | % | 4.0 | 0~20 | 실제 전세대출 금리(변동금리 포함)를 넣으세요. 버팀목전세자금은 연 2.3~2.9% 선입니다. |
| `depositRatePct` | 자기자금 연이자율 (예금 금리·기회비용) | text | % | 3.0 | 0~20 | 보증금 자기자금을 예금으로 굴렸다면 받았을 금리입니다. 월세 보증금의 기회비용에도 같이 적용됩니다. |
| `jeonseMaintenance` | 전세 관리비 (월) | text | 원 | 100000 | 0~100000000 | 전세 집의 월 관리비입니다. |
| `wolseDeposit` | 월세 보증금 | text | 원 | 50000000 | 0~30000000000 | 비교할 월세 계약의 보증금입니다. |
| `wolseMonthly` | 월세 월차임 | text | 원 | 1000000 | 0~1000000000 | 한 달에 내는 월세입니다. 부가세·관리비는 별도로 넣습니다. |
| `wolseMaintenance` | 월세 관리비 (월) | text | 원 | 100000 | 0~100000000 | 월세 집의 월 관리비입니다. |
| `conversionRatePct` | 전월세전환율 | text | % | 5.25 | 0~20 | 법정 상한(기준금리 3.25% + 시행령 2.0% = 5.25%와 은행 대출금리 기준 10% 중 낮은 비율)이 기본값입니다. 계약 시점 기준금리에 맞춰 조정하세요. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_jeonse_cost` | jeonseOwnCash = max(0, jeonseDeposit − jeonseLoan); jeonseLoanInterest = floor(jeonseLoan × loanRate% × months / 12); jeonseOwnOpportunity = floor(jeonseOwnCash × depositRate% × months / 12); jeonseMaintenanceTotal = jeonseMaintenance × months | 전세대출 이자 + 자기자금 기회비용 + 관리비. 이자·기회비용은 원 단위 버림(1/100% 정수 연산). |
| `F2_jeonse_total` | jeonseTotal = jeonseLoanInterest + jeonseOwnOpportunity + jeonseMaintenanceTotal | 거주 기간 동안 전세의 총주거비. |
| `F3_wolse_cost` | wolseDepositOpportunity = floor(wolseDeposit × depositRate% × months / 12); wolseRentTotal = wolseMonthly × months; wolseMaintenanceTotal = wolseMaintenance × months | 월세 보증금 기회비용 + 월차임 + 관리비. |
| `F4_wolse_total` | wolseTotal = wolseDepositOpportunity + wolseRentTotal + wolseMaintenanceTotal | 거주 기간 동안 월세의 총주거비. |
| `F5_compare` | diff = wolseTotal − jeonseTotal; cheaper = 'jeonse' if diff > 0 else ('wolse' if diff < 0 else 'same'); monthlySaving = round_half_up(/diff/ / months) | 양수면 월세가 더 비싸 전세 유리. |
| `F6_monthly` | monthlyJeonse = round_half_up(jeonseTotal / months); monthlyWolse = round_half_up(wolseTotal / months) | 월 환산 비교. |
| `F7_conversion_cap` | depositGap = jeonseDeposit − wolseDeposit; capConvertedMonthly = floor(depositGap × conversionRate% / 12) (depositGap > 0일 때); capStatus = 'exceeded' if wolseMonthly > capConvertedMonthly else 'within'; capGap = wolseMonthly − capConvertedMonthly | 전월세전환율 상한으로 환산한 월세(보증금 차액 × 전환율 ÷ 12). |
| `F8_breakeven` | breakevenMonthlyRent = max(0, round_half_up((jeonseTotal − wolseDepositOpportunity − wolseMaintenanceTotal) / months)); breakevenGap = wolseMonthly − breakevenMonthlyRent | 양쪽 총주거비가 같아지는 월세. 실제 월세가 이보다 낮으면 월세 유리. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 전세 3억 vs 월세 보증금 5,000만·월 100만 (24개월, 예금 3%) | jeonseOwnOpportunity=18000000, jeonseTotal=20400000, monthlyJeonse=850000, wolseDepositOpportunity=3000000, wolseRentTotal=24000000 | 전세 3억×3%×2년=1,800만+관리비 240만=2,040만(월 85만). 월세 기회비용 300만+월세 2,400만+관리비 240만=2,940만(월 122.5만) → 전세 900만 유리(월 37.5만). 상한 월세 2.5억×5.25%÷12=1,093,750 |
| 본 | TC2 | 전세 3억 중 2억 대출 4% + 자기자금 1억 3% | jeonseOwnCash=100000000, jeonseLoanInterest=16000000, jeonseOwnOpportunity=6000000, jeonseTotal=24400000, monthlyJeonse=1016667 | 대출이자 2억×4%×2년=1,600만 + 자기자금 기회비용 1억×3%×2년=600만 + 관리비 240만=2,440만(월 1,016,667). 2,940만 대비 500만 유리(월 208,333) |
| 본 | TC3 | 월세가 유리한 경우 — 월세 60만·보증금 5,000만 | wolseTotal=19800000, diffWolseMinusJeonse=-600000, cheaperOption=wolse, monthlySaving=25000, breakevenMonthlyRent=625000 | 월세 300만+1,440만+240만=1,980만 < 전세 2,040만 → 월세 60만 유리(월 25,000). 손익분기 625,000보다 25,000 낮음 |
| 본 | TC4 | 전세 4억 vs 월세 보증금 1억·월 180만 — 전환율 상한 초과 | jeonseTotal=26400000, wolseTotal=51600000, diffWolseMinusJeonse=25200000, cheaperOption=jeonse, monthlySaving=1050000 | 전세 2,400만+240만=2,640만, 월세 600만+4,320만+240만=5,160만 → 전세 2,520만 유리. 보증금 차 3억×5.25%÷12=1,312,500 < 월세 1,800,000 → 상한 초과(487,500) |
| 본 | TC5 | 1년(12개월)만 거주 | jeonseTotal=10200000, monthlyJeonse=850000, wolseTotal=14700000, monthlyWolse=1225000, diffWolseMinusJeonse=4500000 | 전세 900만+120만=1,020만, 월세 150만+1,200만+120만=1,470만 → 450만 차이, 월 37.5만 차이(기간이 반이면 차이도 반) |
| 본 | TC6 | 월세가 전환율 상한과 정확히 같은 경계(1,093,750원) | capConvertedMonthly=1093750, capStatus=within, capExceeded=False, capGap=0, diffWolseMinusJeonse=11250000 | 월세 = 상한 → 초과 아님(within), capGap 0. 총비용은 월세가 유리 |
| 본 | TC7 | 월세 보증금이 전세보다 큰 경우 — 전환율 상한 해당 없음 | depositGap=-50000000, capConvertedMonthly=0, capStatus=notApplicable, capGap=0, jeonseTotal=8400000 | 보증금 차 −5,000만 → notApplicable. 전세 840만, 월세 2,340만. 손익분기월세 음수 → 0으로 절단 |
| 보충 | SC1 | 1개월만 거주 | jeonseTotal=850000, monthlyJeonse=850000, wolseTotal=1225000, monthlyWolse=1225000, diffWolseMinusJeonse=375000 | 전세 750,000+100,000=850,000, 월세 125,000+1,000,000+100,000=1,225,000 → 차이 375,000 |
| 보충 | SC2 | 금리 0%·관리비 0원 — 기회비용 없음 | jeonseTotal=0, wolseTotal=24000000, diffWolseMinusJeonse=24000000, monthlySaving=1000000, breakevenMonthlyRent=0 | 전세 총 0, 월세 2,400만 → 월 100만 차이. 손익분기 0 |
| 보충 | SC3 | 손익분기 월세가 음수 — 0으로 절단 | jeonseTotal=0, wolseTotal=2400000, breakevenMonthlyRent=0, breakevenGap=0, cheaperOption=jeonse | 전세 0, 월세 관리비만 240만 → breakeven 0, breakevenGap 0 |
| 보충 | SC4 | 월 환산 반올림 경계 — 보증금 1,000원·연 1%·24개월 | jeonseTotal=20, monthlyJeonse=1, diffWolseMinusJeonse=-20, monthlySaving=1, capStatus=within | 이자 floor(1,000×1%×2년)=20원 → 월 20÷24=0.83 → 반올림 1원 |
| 보충 | SC5 | 연이율 4.25% 소수 둘째 자리 | jeonseOwnOpportunity=25500000, jeonseTotal=27900000, monthlyJeonse=1162500 | 3억×4.25%×2년=25,500,000 + 관리비 240만 = 27,900,000 → 월 1,162,500 |
| 보충 | SC6 | 대출이 전세보증금보다 큼 — 자기자금 0 클램프 | jeonseOwnCash=0, jeonseLoanInterest=16000000, jeonseOwnOpportunity=0, jeonseTotal=18400000, monthlyJeonse=766667 | 자기자금 0, 대출이자 2억×4%×2년=1,600만 + 관리비 240만 = 1,840만 |
| 보충 | SC7 | 거주 기간 0개월 입력 — 1개월로 절단 | months=1, jeonseTotal=850000, wolseTotal=1225000, diffWolseMinusJeonse=375000 | months=1로 클램프 → SC1과 동일 |

### 핵심 요약 비교표

**전세 3억 원 vs 월세 보증금 5,000만·월 100만 원 — 2년 총주거비 (예금 3% 가정)**

| 비용 항목 | 전세 (보증금 3억 원) | 월세 (보증금 5,000만·월 100만 원) |
|---|---|---|
| 보증금 이자·기회비용 | 18,000,000원 (3%) | 3,000,000원 (3%) |
| 월세 | 0원 | 24,000,000원 |
| 관리비 (월 10만 원 × 24개월) | 2,400,000원 | 2,400,000원 |
| 2년 총주거비 | 20,400,000원 | 29,400,000원 |
| 월 환산 비용 | 850,000원 | 1,225,000원 |
| 전환율 상한 월세 (보증금 차 2억 5,000만) | - | 1,093,750원 (5.25%) |

### 체크리스트

1. 전세대출은 실제 실행 금리로, 자기자금은 예금 금리로 나눠 넣으세요.
2. 월세가 전월세전환율 상한(기준금리+2%p)을 넘으면 계약 전에 임대인에게 근거를 확인하세요.
3. 관리비처럼 두 선택 모두에 드는 비용도 빠짐없이 넣어야 비교가 공정합니다.

### FAQ

- **Q. 전세가 유리한지 월세가 유리한지 어떻게 판단하나요?**
  A. 같은 거주 기간 동안의 총주거비를 비교합니다. 전세는 보증금 이자와 관리비, 월세는 월차임·보증금 이자·관리비를 모두 더한 금액이 작은 쪽이 유리합니다. 이 계산기는 그 차이를 월 단위로도 보여 줍니다.
- **Q. 전세 보증금 이자를 비용으로 넣는 이유는 무엇인가요?**
  A. 보증금은 계약 기간 동안 다른 곳에 쓸 수 없는 돈입니다. 대출이면 실제로 내는 이자가 비용이고, 자기자금이면 예금으로 굴렸을 때 받았을 이자가 비용입니다.
- **Q. 전월세전환율 5.25%는 어떻게 나온 숫자인가요?**
  A. 주택임대차보호법 제7조의2는 한국은행 기준금리에 대통령령 이율을 더한 비율과 은행 대출금리 기준 비율 중 낮은 쪽을 적용합니다. 기준금리 3.25%(2026년 11월 26일부터)에 시행령 제9조의 2.0%를 더한 5.25%가 기본값이고, 은행 대출금리 기준 비율은 시행령상 연 10%입니다.
- **Q. 월세가 전환율 상한을 넘으면 어떻게 되나요?**
  A. 법은 전환 월차임이 상한을 초과하지 못하도록 정하고 있습니다. 초과한 경우 계약 조건과 전환 경위에 따라 다툼이 생길 수 있으므로 계약 전에 전문가나 지자체 상담을 받아 보세요.
- **Q. 보증금은 돌려받는데 왜 비용에 넣나요?**
  A. 돌려받기 전까지 묶여 있는 자금의 이자를 비용으로 본 것입니다. 보증금을 떼이거나 반환이 늦어지는 위험은 계산에 들어가지 않으므로 전세보증금반환보증(HUG) 가입 여부를 따로 확인하세요.

### 주의 문구

- 이 계산기는 보증금 반환 위험, 대출금리 변동, 관리비 항목 차이, 취득세·재산세·소득공제 같은 세금 효과를 반영하지 않습니다.
- 전월세전환율 상한은 기준금리 변경이나 은행 대출금리 기준에 따라 달라질 수 있습니다. 계약 시점의 기준금리를 확인하세요.
- 전세대출·전세보증금반환보증은 상품별 요건과 금리가 다르므로 금융회사 공식 안내를 우선하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `diffWolseMinusJeonse` — 총주거비 차이 (월세 − 전세)
- 표시 항목: 총주거비 차이 (월세 − 전세)(diffWolseMinusJeonse), 전세 총주거비(jeonseTotal), 월세 총주거비(wolseTotal), 월 환산 차이(monthlySaving), 손익분기 월세(breakevenMonthlyRent)
- 하단 각주: 비공식 참고용 추정치 · 2026-12-31 기준금리 3.25%·주택임대차보호법 반영 (기준일 2026-12-31) / dpick.net/calc/jeonse-vs-wolse-total · 디픽넷
- 파일명 패턴: `dpick-jeonse-vs-wolse-total-{cheaperOption}-{monthlySaving}.png`
- 공유 문구: 전세 {jeonseTotal}원 vs 월세 {wolseTotal}원 ({months}개월) → {cheaperOption} 유리, 월 {monthlySaving}원 차이 · 디픽넷 계산기

### 관련 계산기 링크

- `/calc/rent-conversion` 전월세 전환율 계산기 — 보증금과 월세를 전환율로 서로 바꿔 보는 계산
- `/calc/loan` 대출 월 상환액 계산기 — 전세대출 원리금균등·원금균등 상환액과 총이자 비교
- `/calc/living-cost` 한 달 생활비 계산기 — 월세·관리비가 매달 현금흐름에 미치는 영향 점검
- `/calc/deposit` 예·적금 이자 계산기 — 자기자금 기회비용에 쓸 예금 금리와 세후 이자 확인
- `/calc/salary` 연봉 실수령액 계산기 — 월세 부담을 월 실수령액과 함께 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `JSW-LAW-4` | 법제처 국가법령정보센터 | 주택임대차보호법 제4조(임대차기간 등) | 시행 2026. 1. 2. [법률 제21065호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=000400&lsNm=%EC%A3%BC%ED%83%9D%EC%9E%84%EB%8C%80%EC%B0%A8%EB%B3%B4%ED%98%B8%EB%B2%95&mode=11 | 200 | 4779 |
| `JSW-LAW-7-2` | 법제처 국가법령정보센터 | 주택임대차보호법 제7조의2(월차임 전환 시 산정률) | 시행 2026. 1. 2. [법률 제21065호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=000702&lsNm=%EC%A3%BC%ED%83%9D%EC%9E%84%EB%8C%80%EC%B0%A8%EB%B3%B4%ED%98%B8%EB%B2%95&mode=11 | 200 | 5043 |
| `JSW-DECREE-9` | 법제처 국가법령정보센터 | 주택임대차보호법 시행령 제9조(월차임 전환 시 산정률) | 시행 2026. 7. 1. [대통령령 제36423호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=000900&lsNm=%EC%A3%BC%ED%83%9D%EC%9E%84%EB%8C%80%EC%B0%A8%EB%B3%B4%ED%98%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 4920 |
| `JSW-BOK-BASE` | 한국은행 | 한국은행 — 기준금리 추이(한국은행 기준금리) | 2026. 11. 26. 변경(3.25%) | https://www.bok.or.kr/portal/singl/baseRate/list.do?dataSeCd=01&menuNo=200761 | 200 | 1001570 |
| `JSW-BOK-DECISION` | 한국은행 금융통화위원회 | 한국은행 — 통화정책방향(2026. 11. 26.) | 2026. 11. 26. | https://www.bok.or.kr/portal/bbs/P0000559/view.do?menuNo=200789&nttId=11067084 | 200 | 1012075 |
| `JSW-HUG-DEPOSIT` | 주택도시보증공사(HUG) | HUG 주택도시보증공사 — 전세보증금반환보증 | 2026년 확인 | https://www.khug.or.kr/khmb/m/hg/gg/hggg000002_0.jsp | 200 | 8433 |
| `JSW-HUG-LOAN` | 주택도시보증공사(HUG)·주택도시기금 | HUG 주택도시보증공사 — 주택전세자금대출(버팀목전세자금) | 2026년 확인 | https://www.khug.or.kr/khmb/m/hg/gg/prop/propMain.jsp | 200 | 9939 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=94, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 이사·입주청소 참고 견적 계산기 — 포장이사 평당 단가·사다리차·계약금 10% (`moving-estimate`)

- **라우트**: `/calc/moving-estimate` · 영문 `/en/calc/moving-estimate` · 해시 `#calc-moving-estimate`
- **seoTitle** (46자): 이사·입주청소 비용 참고 견적 계산기 — 포장이사·사다리차·계약금 10% | 디픽넷
- **seoDescription** (98자): 이사·입주청소 예상 비용을 계산합니다. 포장·반포장·일반이사 평당 참고 단가, 거리 추가 운임, 사다리차, 손 없는 날 할증, 계약금 10%와 취소 위약금·연착 배상 기준까지.
- **oneLiner**: 이사 방식과 평수, 거리, 사다리차, 할증, 입주청소 평수를 넣으면 참고 견적과 계약금(10%), 취소·연착 시 표준약관 기준 금액을 계산합니다.
- **본문 글자(공백 제외)**: 1790자 (with spaces 2215) · 문단 19 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `moveType` | 이사 방식 | segment | - | package | -~- | 방식별 기본 참고 단가는 포장 44,000원·반포장 30,000원·일반 22,000원/평입니다. 아래 평당 단가를 직접 넣으면 그 값이 우선합니다. |
| `pyeong` | 이사 집 평수 (공급면적) | text | 평 | 24 | 1~200 | 공급면적 기준 평수입니다. 짐이 많으면 한 단계 큰 차량이 필요하므로 평당 단가를 올려 잡으세요. |
| `unitPrice` | 평당 단가 직접 입력 (0 = 방식별 기본 단가) | text | 원 | 0 | 0~1000000 | 방문 견적서에 평당 단가가 있으면 그 금액을 넣으세요. 0이면 방식별 참고 단가(포장 44,000원)를 씁니다. |
| `distanceKm` | 이동 거리 | text | km | 10 | 0~1000 | 출발지와 도착지 거리입니다. 25km까지는 기본 운임에 포함된 것으로 봅니다(한국부동산원 조사 기준). |
| `extraKmFee` | 25km 초과 1km당 추가 운임 | text | 원 | 1500 | 0~100000 | 업체 견적에 초과 거리 운임이 있으면 그 금액을 넣으세요. 없으면 0으로 두세요. |
| `ladderCount` | 사다리차 사용 횟수 | segment | - | 0 | -~- | 사다리차는 출발지·도착지에 각각 붙을 수 있습니다. 엘리베이터로 옮길 수 있으면 0입니다. |
| `ladderFee` | 사다리차 1회 요금 | text | 원 | 150000 | 0~5000000 | 5톤 기준 2~6층 서울·경기 평균이 약 15만 원입니다. 고층은 더 높습니다. |
| `dateSurchargePct` | 날짜 할증 (손 없는 날·주말·월말) | text | % | 0 | 0~100 | 손 없는 날·월말·주말에는 보통 10~30% 할증이 붙습니다. |
| `extraCost` | 특수작업·기타 비용 직접 입력 | text | 원 | 0 | 0~100000000 | 에어컨 철거·설치, 피아노 운반, 보관료, 폐기물 처리 등 견적서에 적힌 추가 항목 합계입니다. |
| `cleaningPyeong` | 입주청소 평수 (0 = 안 함) | text | 평 | 24 | 0~300 | 입주청소를 함께 할 경우 공급면적 평수입니다. 안 하면 0으로 두세요. |
| `cleaningUnitPrice` | 입주청소 평당 단가 | text | 원 | 12000 | 0~100000 | 2026년 시세는 평당 12,000~15,000원 선이고 신축 분진이 많으면 평당 18,000원까지 올라갑니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_base` | unitUsed = unitPrice > 0 ? unitPrice : DEFAULT_UNIT[moveType]; movingBase = pyeong × unitUsed | moveType 기본 단가: 포장 44,000원(한국부동산원 2024 5톤 104.8만 원 ÷ 24평), 반포장 30,000원, 일반 22,000원/평. |
| `F2_distance` | extraKm = max(0, distanceKm − 25); distanceFee = extraKm × extraKmFee | 한국부동산원 조사 25km 이내 기준 — 초과 거리만 추가 운임. |
| `F3_ladder_extra` | ladderFeeTotal = ladderCount × ladderFee; subtotal = movingBase + distanceFee + ladderFeeTotal + extraCost | 사다리차는 출발·도착 각각 1회, 특수작업은 직접 입력. |
| `F4_surcharge` | surcharge = floor(subtotal × dateSurchargePct / 100); movingTotal = subtotal + surcharge | 손 없는 날·월말·주말 할증(보통 10~30%). |
| `F5_cleaning` | cleaningCost = cleaningPyeong × cleaningUnitPrice; totalCost = movingTotal + cleaningCost | 입주청소는 평수 × 평당 단가. |
| `F6_per_pyeong` | perPyeongCost = round_half_up(totalCost / pyeong) | 총 예상 비용을 평수로 나눈 평당 부담(반올림). |
| `F7_deposit` | deposit10 = floor(movingTotal × 10 / 100); balance = totalCost − deposit10 | 이사화물 표준약관 §6 계약금 10%. |
| `F8_penalty` | 고객 1일 전 = deposit10, 고객 당일 = deposit10×2; 사업자 2일 전 = ×2, 1일 전 = ×4, 당일 = ×6, 미통지 = ×10; 연착 1시간당 = floor(deposit10/2), 연착 상한 = ×10 | 이사화물 표준약관 §9·§14. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 포장이사 24평 기본(평당 44,000원 자동)·입주청소 24평(평당 12,000원) | unitPriceUsed=44000, movingBase=1056000, movingTotal=1056000, cleaningCost=288000, totalCost=1344000 | 24×44,000=1,056,000 + 청소 24×12,000=288,000 → 1,344,000(평당 56,000). 계약금 10%=105,600, 잔액 1,238,400. 당일 취소 계약금 배액 211,200 |
| 본 | TC2 | 포장이사 34평·거리 40km·사다리차 양쪽·손 없는 날 20% | movingBase=1496000, extraKm=15, distanceFee=22500, ladderFeeTotal=300000, surcharge=363700 | 34×44,000=1,496,000 + (40−25)km×1,500=22,500 + 사다리 2×150,000=300,000 = 1,818,500 × 20% = 363,700 → 이사 2,182,200 + 청소 408,000 = 2,590,200 |
| 본 | TC3 | 반포장이사 10평(평당 30,000원 자동)·청소 없음 | unitPriceUsed=30000, movingBase=300000, cleaningCost=0, totalCost=300000, perPyeongCost=30000 | 10×30,000=300,000, 청소 0 → 총 300,000(평당 30,000), 계약금 30,000 |
| 본 | TC4 | 일반이사 24평(평당 22,000원 자동)·청소 없음 | unitPriceUsed=22000, movingBase=528000, totalCost=528000, perPyeongCost=22000, deposit10=52800 | 24×22,000=528,000, 청소 없음 → 총 528,000, 계약금 52,800 |
| 본 | TC5 | 평당 단가 직접 입력 50,000원·24평 | unitPriceUsed=50000, movingBase=1200000, movingTotal=1200000, cleaningCost=288000, totalCost=1488000 | 24×50,000=1,200,000 + 청소 288,000 = 1,488,000(평당 62,000), 계약금 120,000 |
| 본 | TC6 | 이동 거리 정확히 25km — 추가 운임 없음 | extraKm=0, distanceFee=0, movingTotal=1056000, totalCost=1056000, perPyeongCost=44000 | 25km까지는 기본 포함(한국부동산원 조사 25km 이내 기준) → 거리 추가 0, 총 1,056,000 |
| 본 | TC7 | 사다리차 한쪽·기본 24평·청소 없음 | ladderFeeTotal=150000, movingTotal=1206000, totalCost=1206000, perPyeongCost=50250, deposit10=120600 | 1,056,000 + 150,000 = 1,206,000(평당 50,250), 계약금 120,600 |
| 보충 | SC1 | 평수 0 입력 — 1평으로 절단 | pyeong=1, movingBase=44000, totalCost=44000, perPyeongCost=44000 | pyeong=1 → 1×44,000=44,000, 평당 44,000 |
| 보충 | SC2 | 할증 반올림 — 7평·평당 33,333원·할증 10% | movingBase=233331, surcharge=23333, movingTotal=256664, deposit10=25666, perPyeongCost=36666 | 233,331×10%=23,333.1 → 버림 23,333, 이사비 256,664, 계약금 25,666, 평당 36,666 |
| 보충 | SC3 | 청소 평수 0 — 청소비 0 | cleaningCost=0, totalCost=1056000, balance=950400 | 청소 0평 → cleaningCost 0, 총액 = 이사비 |
| 보충 | SC4 | 할증 100% — 두 배 | surcharge=1056000, movingTotal=2112000, deposit10=211200 | 1,056,000 × 100% = 1,056,000 → 이사비 2,112,000, 계약금 211,200 |
| 보충 | SC5 | 사다리차 횟수 3 입력 — 2로 절단 | ladderCount=2, ladderFeeTotal=300000, movingTotal=1356000 | ladderCount 2 → 300,000, 이사비 1,356,000 |
| 보충 | SC6 | 거리 추가 단가 음수 — 0으로 절단 | extraKm=15, distanceFee=0, movingTotal=1056000 | extraKmFee 0 클램프 → 15km여도 distanceFee 0 |
| 보충 | SC7 | 알 수 없는 이사 방식 — 포장이사 기본 단가로 대체 | moveType=package, unitPriceUsed=44000, movingBase=1056000 | foo → package 44,000원/평 |

### 핵심 요약 비교표

**예시 — 포장이사 24평(평당 44,000원)·입주청소 24평(평당 12,000원) 기준 참고 견적**

| 항목 | 기본 조건 (10km·사다리 없음) | 거리 40km·사다리 양쪽·할증 20% |
|---|---|---|
| 기본 이사비 | 1,056,000원 | 1,056,000원 |
| 거리 추가 (25km 초과 15km×1,500원) | 0원 | 22,500원 |
| 사다리차 (2회×150,000원) | 0원 | 300,000원 |
| 할증 20% | 0원 | 275,700원 |
| 이사 합계 | 1,056,000원 | 1,654,200원 |
| 입주청소 (24평×12,000원) | 288,000원 | 288,000원 |
| 총 예상 비용 | 1,344,000원 | 1,942,200원 |
| 계약금 (이사비의 10%) | 105,600원 | 165,420원 |

### 체크리스트

1. 방문 견적서에 차량 톤수·작업 인원·사다리차·포장 범위가 적혔는지 확인하세요.
2. 표준약관상 사업자는 계약서에 적은 금액을 넘겨 청구할 수 없으니, 견적서와 계약서 금액이 같은지 대조하세요.
3. 계약 전 허가 이사업체와 이사화물배상책임보험 가입 여부를 확인하세요.

### FAQ

- **Q. 이 계산기 금액을 실제 견적이라고 봐도 되나요?**
  A. 아니요. 이사·청소 요금은 정부 고시 요금이 없어 시장 참고 단가로 계산한 예상 범위입니다. 실제 금액은 같은 조건으로 2~3곳에서 방문 견적을 받아 비교하세요.
- **Q. 계약금은 얼마나 내나요?**
  A. 이사화물 표준약관 제6조는 사업자가 계약서를 교부할 때 운임 등 합계액의 10%를 계약금으로 청구할 수 있다고 정합니다.
- **Q. 이사 당일에 추가 요금을 요구하면 어떻게 하나요?**
  A. 표준약관은 사업자가 계약서에 기재된 금액을 초과해 청구하지 못하게 하고, 고객 사유로 조건이 바뀐 경우에도 초과 금액을 미리 고지한 경우에만 청구할 수 있습니다. 고지가 없었다면 사유를 확인하고 거절하세요.
- **Q. 고객이 취소하면 위약금이 얼마인가요?**
  A. 고객 사유로 취소하면 인수일 1일 전까지는 계약금, 당일에는 계약금의 배액을 배상합니다. 사업자가 취소하면 2일 전 배액부터 당일 6배, 미통지 10배까지 배상합니다.
- **Q. 입주청소 비용은 얼마가 적당한가요?**
  A. 일반적으로 공급면적 평당 12,000~15,000원 선이고, 신축 분진이나 리모델링 직후는 더 높습니다. 계약서에 작업 범위와 추가 비용 조건을 적고 작업 전후 사진을 남기세요.

### 주의 문구

- 이 계산기 금액은 정부 고시 요금이 아닌 시장 참고 단가와 입력값으로 계산한 참고 견적입니다. 실제 계약 금액은 방문 견적과 계약서를 우선하세요.
- 이사화물 표준약관은 당사자 간 약정이 없을 때 적용되는 권고 기준입니다. 개별 계약 조건이 다를 수 있습니다.
- 평당 청소 단가와 사다리차·할증 요금은 지역, 층수, 날짜, 집 상태에 따라 달라집니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `totalCost` — 총 예상 비용 (이사 + 입주청소)
- 표시 항목: 총 예상 비용(totalCost), 이사 합계(movingTotal), 입주청소비(cleaningCost), 계약금 (이사비 10%)(deposit10), 평당 부담(perPyeongCost)
- 하단 각주: 비공식 참고 견적 · 시장 참고 단가와 이사화물 표준약관 제10035호 기준 (기준일 2026-12-31) / dpick.net/calc/moving-estimate · 디픽넷
- 파일명 패턴: `dpick-moving-estimate-{totalCost}.png`
- 공유 문구: 이사+입주청소 참고 견적 {totalCost}원 (이사 {movingTotal}원·청소 {cleaningCost}원·계약금 {deposit10}원) · 디픽넷 계산기

### 관련 계산기 링크

- `/calc/living-cost` 한 달 생활비 계산기 — 이사 후 첫 달 생활비·고정비를 함께 점검
- `/calc/rent-conversion` 전월세 전환율 계산기 — 이사 갈 집의 보증금·월세 조건 비교
- `/calc/unit-price` 단위가격·묶음 할인 계산기 — 이사·청소 용품과 가전 구매 단가 비교
- `/calc/loan` 대출 월 상환액 계산기 — 이사 자금을 대출로 마련할 때 월 상환액 확인
- `/calc/salary` 연봉 실수령액 계산기 — 이사 예산을 월 실수령액과 함께 비교

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `MOV-FTC-10035` | 공정거래위원회 | 공정거래위원회 — 이사화물 표준약관 (표준약관 제10035호, 2014. 9. 19. 개정) | 2014. 9. 19. 시행 | https://www.ftc.go.kr/www/selectBbsNttView.do?bordCd=201&key=202&nttSn=11148 | 200 | 307402 |
| `MOV-EASYLAW` | 법제처 찾기쉬운 생활법령정보 | 찾기쉬운 생활법령정보 — 이사 (이사화물 표준약관 중심) | 2026년 확인 | https://www.easylaw.go.kr/CSA/template/hwp/csm/1704/2-3-1-5/parsed/content.view.html | 200 | 24610 |
| `MOV-REB-2024` | 한국부동산원(REB) | 한국부동산원 — 포장이사 비용(표 Ⅱ-4, 2024년 조사) | 2024년(25km 이내·8시간·사다리차·특수작업 제외) | https://www.reb.or.kr/reb/cf/fileDownload.do?fileKey=5f105e0b98b875a73117e0923f1232a2 | 200 | 97916 |
| `MOV-KCA-2026-04` | 한국소비자원·공정거래위원회 소비자24 | 한국소비자원 소비자 피해주의보 — 방문 견적 없는 소규모 이사 계약, 추가 비용 요구 등 피해 많아요 (2026. 4. 21.) | 2026. 4. 21. | https://www.consumer.go.kr/user/ftc/consumer/cnsmrBBS/740/selectInfoCDMGCSLCDetail.do?infoId=A1081326 | 200 | 251147 |
| `MOV-KCA-2026-07` | 한국소비자원·공정거래위원회 소비자24 | 한국소비자원 소비자 피해주의보 — 청소·하수도위생서비스, 현장 추가 비용 요구 주의하세요! (2026. 7. 21.) | 2026. 7. 21. | https://www.consumer.go.kr/user/ftc/consumer/cnsmrBBS/740/selectInfoCDMGCSLCDetail.do?infoId=A1081386 | 200 | 248721 |
| `MOV-KCA-2016` | 한국소비자원 | 한국소비자원 피해예방주의보 — 이사업체 허가여부 확인하고, 계약서 꼼꼼히 작성해야 (2016. 9. 5.) | 2016. 9. 5. | https://www.kca.go.kr/home/sub.do?menukey=4005&mode=view&no=1001925679 | 200 | 101544 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=107, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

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
- 최종 검사 시각: 2026-12-31 19:27 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack3-20261231.json`
- `data/dpick-calc-omni-pack3-20261231.md`

