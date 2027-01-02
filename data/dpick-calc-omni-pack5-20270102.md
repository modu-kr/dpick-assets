# 🧮 Omni형 신규 고의도 계산기 5차 팩(3종) — 2027-01-02 공식 법령 검산 스테이징

- **packId**: `dpick-calc-omni-pack5-20270102` · **version**: `2027-01-02.5.1`
- **generatedAtKst**: 2027-01-02 13:06 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) — 1~4차 팩에 이은 5차
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-02 13:06 KST
- 한국어 계산기 **26종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, salary, severance, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/en/calc HTML에서 확인)
- 기존 신규 계산기 스펙 16종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `transfer-tax` | 양도소득세 계산기 | `/calc/transfer-tax` | 라이브·기존 스펙 중복 0 · 2027 공식 출처로 수식 고정 · 검색 수요 확인 |
| 2 | `retirement-income-tax` | 퇴직소득세 계산기 | `/calc/retirement-income-tax` | 라이브·기존 스펙 중복 0 · 2027 공식 출처로 수식 고정 · 검색 수요 확인 |
| 3 | `rental-income-tax` | 주택임대소득세 계산기 | `/calc/rental-income-tax` | 라이브·기존 스펙 중복 0 · 2027 공식 출처로 수식 고정 · 검색 수요 확인 |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 2027 양도소득세 계산기 (transfer-tax) | 선정 (1순위) | 라이브·기존 스펙 0건. 라이브 /calc/gift-tax는 증여세, /calc/acqtax는 취득세, /calc/rent-conversion은 전월세 전환율로 의도가 다름. 2차 스펙 us-stock-tax(미국주식)·3차 dividend-after-tax(배당)는 주식 세금으로 별개. 2026.12.22. 개정 소득세법(§103 기본공제 2,500만, §104⑧ 2027년 중과 +5%p·+10%p, 2029년 복귀)과 현행 §95 표1·표2, 시행령 §160 고가주택, 지방세법 §103조의3으로 고정. Suggest "양도소득세 계산기·양도소득세 비과세 12억·장기보유특별공제 계산기·양도소득세 기본공제 2500만원". |
| 2027 퇴직소득세 계산기 (retirement-income-tax) | 선정 (2순위) | 라이브·기존 스펙 0건. 라이브 /calc/severance는 퇴직금(퇴직급여) 계산기로, 이 계산기는 퇴직금에서 떼는 퇴직소득세·지방소득세·세후 수령액을 계산해 의도가 다름(계획서 예시 "퇴직소득세" 채택). 소득세법 §48(근속연수공제·환산급여공제)·§55②(÷12×근속연수)·시행령 §105·지방세법 §92④로 고정, 국세청 계산 사례(근속 20년·1억 원 → 1,120,000원)와 일치. Suggest "퇴직소득세 계산기·퇴직금 세금 계산기·환산급여공제". |
| 2027 주택임대소득세 계산기 (rental-income-tax) | 선정 (3순위) | 라이브·기존 스펙 0건. 라이브 /calc/rent-conversion은 전월세 전환율, 3차 jeonse-vs-wolse-total은 전세·월세 총비용 비교, 4차 rent-tax-credit은 세입자 월세 세액공제로 의도가 다름(계획서 예시 "주택임대소득 분리과세 vs 종합과세" 채택). 소득세법 §14③7·§64조의2(2,000만 원 이하 14% 분리과세, 필요경비 50%·등록 60%, 공제 200만·400만)·시행령 §122의2·§25①로 고정. Suggest "주택임대소득세 계산기·주택임대소득 분리과세·임대소득 2000만원". |
| 2027 증여세 계산기 (계획서 예시) | 제외 — 라이브 중복 | 라이브 /calc/gift-tax가 이미 증여세 계산기를 제공. |
| 2027 상속세 간이 계산기 (계획서 예시) | 제외 — 기존 스펙 중복 | 1차 Omni 팩 inheritance-tax(상속세 계산기, de5f067b)가 이미 스테이징되어 있음. |
| 2027 연금저축·IRP 세액공제 계산기 (계획서 예시) | 제외 — 라이브 중복 | 라이브 /calc/pension-credit(연금 세액공제 계산기)과 의도·산식이 같음. |
| 2027 부동산 중개보수 계산기 (차기 후보) | 제외 — 차기 팩 후보 | 중복은 없으나(brokerage-fee는 증권 수수료) 2027년 시행 세법 개정이 없는 안정 제도라 이번 "2027 공식 법령" 팩의 세무 3종 테마에서 제외. 공인중개사법 시행규칙 별표1(주택 상한요율)·§20⑤(월세 ×100, 5천만 미만 ×70)로 고정 가능해 다음 팩 후보로 보류. |
| 2027 종합부동산세 계산기 | 제외 — 공식 수치 미확정 | 2027년 종부세 기본공제 개편(거주 1주택 14억 등)은 확정됐으나 공정시장가액비율·세부담상한 적용 수치를 2027-01-02 시점에 1차 출처로 고정하기 어려움. |
| 2027 재산세 계산기 | 제외 — 공식 수치 미확정 | 4차 팩에서 제외한 것과 같은 이유 — 2027년 1주택 공정시장가액비율 특례 시행령 미확정. |
| 2027 건강보험료 정산·지역보험료 계산기 | 제외 — 요율 확정 전 | 2027년 건강보험료율·부과체계 변경 고시를 2027-01-02 시점에 1차 출처로 확인하지 못함. |
| 로또 세금 계산기·연장·야간·휴일근로수당 계산기·주휴수당 계산기 | 제외 — 차기 후보 | 요율은 확정이나 광고 단가·품격 기준에서 2027 세법 개정 고의도 세무 3종을 우선 선정. 다음 팩 후보로 보류. |
| ISA·연말정산 카드·주택청약·전기요금·적금 중도해지·배당·전세월세총비용·이사견적·월세 세액공제·아이맞이지원금·간이과세 | 제외 — 중복 | 라이브(isa·card·housing-score·electricity) 또는 기존 스펙(savings-early-withdrawal·dividend-after-tax·jeonse-vs-wolse-total·moving-estimate·rent-tax-credit·child-benefit-2027·vat-simplified)과 중복. |

중복 0건 근거: 선정 3종의 id(transfer-tax·retirement-income-tax·rental-income-tax)와 slug(/calc/transfer-tax·/calc/retirement-income-tax·/calc/rental-income-tax)가 라이브 26종 한국어 목록·영문 40개 목록·기존 스펙 16종 어디에도 없음(대소문자 무시 완전 일치 0건). 계획서 예시 중 증여세(live gift-tax)·상속세(pack1 inheritance-tax)·연금저축·IRP 세액공제(live pension-credit)는 중복으로 제외하고, 주택임대소득 분리과세·퇴직소득세는 채택했다.

### Google Suggest 검색 수요 근거

- `양도소득세 계산기` → "양도소득세 계산기", "양도소득세 계산기 국세청", "양도소득세 계산기 엑셀", "양도소득세 계산기 홈택스", "양도소득세 계산기 주식", "양도소득세 계산기 해외주식"
- `양도소득세 비과세 12억` → "양도소득세 비과세 12억"
- `장기보유특별공제 계산` → "장기보유특별공제 계산법", "장기보유특별공제 계산기", "장기보유특별공제 계산 방법", "장기보유특별공제 거주기간 계산", "장기보유특별공제 보유기간 계산", "장기보유특별공제 기간 계산"
- `다주택 양도소득세 중과` → "다주택 양도소득세 중과", "다주택 양도소득세 중과유예 종료 보완방안"
- `양도소득세 기본공제` → "양도소득세 기본공제", "양도소득세 기본공제 2500만원", "양도소득세 기본공제 250만원", "양도소득세 기본공제 대상", "양도소득세 기본공제 순서", "양도소득세 기본공제액"
- `퇴직소득세 계산기` → "퇴직소득세 계산기", "퇴직소득세 계산기 엑셀", "퇴직소득세 계산기 2026", "퇴직소득세 계산기 국세청", "퇴직금 퇴직소득세 계산기", "퇴직연금 퇴직소득세 계산기"
- `퇴직소득세 계산방법` → "퇴직소득세 계산방법"
- `근속연수공제` → (자동완성 없음)
- `환산급여공제` → "환산급여공제", "퇴직소득 환산급여공제", "퇴직금 환산급여공제"
- `퇴직금 세금 계산` → "퇴직금 세금 계산기", "퇴직금 세금 계산", "퇴직금 세금 계산 방법", "퇴직금 세금계산서", "명예 퇴직금 세금 계산기", "명예퇴직금 세금계산"
- `주택임대소득세 계산기` → "주택임대소득세 계산기"
- `주택임대소득 분리과세` → "주택임대소득 분리과세", "주택임대소득 분리과세 계산", "주택임대소득 분리과세 요건", "주택임대소득 분리과세 필요경비", "주택임대소득 분리과세 신고방법", "주택임대소득 분리과세 종합과세"
- `임대소득 2000만원` → "임대소득 2000만원 이하", "임대소득 2000만원 초과", "임대소득 2000만원", "2000만원 이하 임대소득 신고"
- `주택임대소득 필요경비율` → "주택임대소득 필요경비율"
- `주택임대소득 종합소득세` → "주택임대소득 종합소득세 신고", "주택임대소득 종합소득세", "근로소득 주택임대소득 종합소득세 신고", "종합소득세 주택임대소득 분리과세"

## 2. 검산·출처 요약

- **테스트**: 77개(본 56 + 보충 21) · 통과 **77/77** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 1698개)
- **출처**: 31개 전량 HTTP 200 (2027-01-02 13:06 KST)
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `transfer-tax` | 1791 | 14 | 5 | 3 | 1 | 32/32 | 16/16 |
| `retirement-income-tax` | 1585 | 14 | 5 | 3 | 1 | 25/25 | 7/7 |
| `rental-income-tax` | 1604 | 15 | 5 | 3 | 1 | 20/20 | 8/8 |

---

## 1) 2027 양도소득세 계산기 — 1세대 1주택 12억 비과세·기본공제 2,500만·다주택 중과 +5%p (`transfer-tax`)

- **라우트**: `/calc/transfer-tax` · 영문 `/en/calc/transfer-tax` · 해시 `#calc-transfer-tax`
- **seoTitle** (42자): 2027 양도소득세 계산기 — 1주택 12억 비과세·중과 +5%p | 디픽넷
- **seoDescription** (115자): 2027년 주택 양도소득세를 계산합니다. 1세대 1주택 12억 비과세, 고가주택 초과분 과세, 장기보유특별공제 최대 80%, 장기거주 기본공제 2,500만 원, 다주택 중과 +5%p·+10%p, 지방세까지.
- **oneLiner**: 양도가액·취득가액·필요경비·보유·거주기간·주택 수·양도일과 취득 당시 조정대상지역 여부를 넣으면 2027년 양도 기준 양도차익, 장기보유특별공제, 양도소득 기본공제(최대 2,500만 원), 양도소득세와 지방소득세를 계산합니다.
- **본문 글자(공백 제외)**: 1791자 (with spaces 2211) · 문단 14 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `salePrice` | 양도가액 (매도 가격) | text | 원 | 1500000000 | 0~1000000000000 | 주택을 판 실제 가격입니다. 12억 원 이하 1세대 1주택은 비과세, 12억 원을 넘으면 비과세 요건을 충족할 때만 초과분 비율만큼 과세합니다. |
| `acquisitionPrice` | 취득가액 (산 가격) | text | 원 | 800000000 | 0~1000000000000 | 취득 당시 실지거래가액입니다. 상속·증여로 받았다면 피상속인·증여자의 취득가액을 기준으로 합니다. |
| `expenses` | 필요경비 (자본적지출·양도비) | text | 원 | 10000000 | 0~1000000000000 | 리모델링·확장 등 자본적지출과 중개보수·세금 등 양도비입니다. 없으면 0을 입력하세요. |
| `holdingYears` | 보유기간 (년) | text | 년 | 10 | 0~100 | 취득일부터 양도일까지의 기간입니다. 2년 이상이어야 1세대 1주택 비과세·고가주택 비율과세 대상이고, 1년 미만은 70%, 1~2년은 60% 단기세율, 3년부터 장기보유특별공제가 적용됩니다. |
| `residenceYears` | 거주기간 (년) | text | 년 | 10 | 0~100 | 취득 당시 조정대상지역 주택은 비과세를 위해 거주 2년 이상이 필요합니다. 표2 장기보유특별공제(거주 2년 8%부터 10년 이상 40%)와 장기거주 기본공제(10년 이상)에도 쓰입니다. |
| `houseCount` | 양도일 현재 1세대 주택 수 | segment | - | 1 | -~- | 1세대 1주택은 비과세·표2 공제, 2채 이상은 중과(조정대상지역)와 표1 공제 대상입니다. 조합원입주권·분양권도 주택 수에 포함됩니다. |
| `isAdjustmentArea` | 양도일 현재 조정대상지역 소재 | segment | - | no | -~- | 양도일 현재 조정대상지역이면 1세대 2주택 이상 중과(+5%p·+10%p) 대상입니다. 1세대 1주택은 해당되지 않으며, 1세대 1주택의 거주요건은 '취득 당시' 조정대상지역 여부로 따로 판정합니다. |
| `acquiredInAdjustmentArea` | 취득 당시 조정대상지역 소재 | segment | - | no | -~- | 취득 당시 조정대상지역에 있던 주택은 1세대 1주택 비과세를 받으려면 보유기간 중 2년 이상 거주해야 합니다(시행령 §154①). 나중에 조정대상지역에서 해제돼도 취득 당시 기준으로 봅니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_gain` | capitalGain = max(0, salePrice − acquisitionPrice − expenses) | 소득세법 §97 — 양도차익. |
| `F2_exempt` | eligible = (houseCount=1) && (holdingYears ≥ 2) && (!acquiredInAdjustmentArea // residenceYears ≥ 2); exempt = eligible && (salePrice > 0) && (salePrice ≤ 12억) | §89①3·시행령 §154① — 1세대 1주택 비과세 요건(보유 2년 이상, 취득 당시 조정대상지역 주택은 거주 2년 이상). 요건을 충족하지 못하면 비과세 없음. |
| `F3_high_price` | proportional = eligible && salePrice>12억; taxableGain = exempt ? 0 : proportional ? floor(capitalGain × (salePrice−12억)/salePrice) : capitalGain | §95③·시행령 §160①1 — 고가주택 비율과세는 1세대 1주택 비과세 요건(eligible)을 충족한 주택이 12억 원을 초과할 때만 적용. 요건 미충족이면 양도차익 전액 과세(비율 계산 안 함). |
| `F4_lthd_rate` | 3년 이상일 때: houseCount=1 && residenceYears ≥ 2 → 표2 보유율 + 표2 거주율 / 그 외 표1 / 조정대상지역 다주택(§104⑦): 0 / 3년 미만: 0 | §95② 표1·표2, 시행령 §159의4(표2는 1주택 보유 + 보유기간 중 거주 2년 이상) — 거주 2년 미만은 표1, 제104조제7항 각 호 자산은 장기보유특별공제 배제. |
| `F5_lthd` | lthdAmount = floor(capitalGain × lthdRate/100) → 고가주택 비율과세 적용 시 × (salePrice−12억)/salePrice | 시행령 §160①2 — 고가주택 장기보유특별공제액. |
| `F6_income` | capitalGainIncome = taxableGain − lthdAmount | §95① — 양도소득금액. |
| `F7_deduction` | basicDeduction = min(houseCount=1 && residenceYears≥10 && salePrice≤30억 && holdingYears≥10 ? 2,500만 : 250만, capitalGainIncome) | §103① 단서 — 장기거주주택 기본공제 2,500만 원(특수관계인 양도 제외, 2027.1.1. 양도분부터). 공제는 양도소득금액 한도(거주 10년 이상이면 시행령 §154①의 보유·거주 요건도 충족). |
| `F8_tax_base` | taxBase = max(0, capitalGainIncome − basicDeduction) | 양도소득 과세표준. |
| `F9_basic_tax` | basicTax = §55① 누진세율(1,400만 6% … 10억 초과 45%) | §104①1 — 기본세율. |
| `F10_short` | shortTax = taxBase × (holdingYears<1 ? 70% : holdingYears<2 ? 60% : 없음) | §104①2·3 — 주택 단기세율. |
| `F11_surcharge` | surchargeTax = basicTax + floor(taxBase × p/100), p = 보유 2년 이상 ? (2주택 5 · 3주택 이상 10) : (2주택 20 · 3주택 이상 30) | §104⑧1(2027년 양도분 한시 완화, 대통령령 주택) / 보유 2년 미만은 §104⑦. |
| `F12_final` | transferTax = max(해당 후보 세액) → localIncomeTax = floor(transferTax × 10%) → totalTax = transferTax + localIncomeTax | §104① '둘 이상 해당 시 큰 세액', §104⑨ 단기·중과 경합, 지방세법 §103조의3(소득세액의 10%). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 1세대 1주택 고가주택(15억)·10년 보유·10년 거주 — 12억 초과분 과세·LTHD 80%·장기거주 기본공제 2,500만 | capitalGain=690000000, exempt=False, highPriceHouse=True, taxableGain=138000000, longResidenceHouse=True | 양도차익 6억9,000만. 고가주택 과세대상 양도차익 6억9,000만×(15억−12억)/15억=1억3,800만. LTHD 보유 40%+거주 40%=80% → 1억1,040만. 양도소득금액 2,760만−기본공제 2,500만=260만 ×6%=156,000, 지방세 15,600 |
| 본 | TC2 | 1세대 1주택 10억·5년 보유 — 12억 이하 비과세 | exempt=True, taxableGain=0, lthdAmount=0, basicDeduction=0, taxBase=0 | 양도가액 10억 원 ≤ 12억 → §89①3 비과세(exempt=true), 과세표준 0·세액 0 |
| 본 | TC3 | 1세대 1주택 정확히 12억·2년 보유 — 비과세 경계(이하이므로 비과세) | exempt=True, highPriceHouse=False, taxMode=exempt, transferTax=0 | §89①3 '12억원을 초과하는 고가주택은 제외' → 정확히 12억은 비과세. 1원이라도 넘으면 고가주택으로 과세 |
| 본 | TC4 | 1세대 1주택 12억 1원·10년 보유·2년 거주 — 고가주택 경계(초과분만 과세) | exempt=False, highPriceHouse=True, lthdRatePct=0, taxableGain=0, lthdAmount=0 | 12억 1원 초과 → 고가주택 판정(true). 과세대상 양도차익=floor(양도차익×1/1,200,000,001)=0(양도차익 5억) → 과세표준 0·세액 0 |
| 본 | TC5 | 1세대 1주택 3년 보유·2년 거주 — LTHD 12%+8%=20% | highPriceHouse=True, lthdRatePct=20, lthdAmount=7692307, taxableGain=38461538, capitalGainIncome=30769231 | 표2 보유 3~4년 12% + 거주 2~3년 8% = 20%. 보유 3년 미만이면 거주 공제 없음 |
| 본 | TC6 | 1세대 1주택 15억·10년 보유·1년 거주 — 거주 2년 미만은 표2 미적용(시행령 §159의4) → 표1 20% | oneHouseEligible=True, highPriceHouse=True, lthdRatePct=20, lthdAmount=24000000, longResidenceHouse=False | 취득 당시 비조정대상지역 1세대 1주택·보유 2년 이상 → 비과세 요건 충족·고가주택 비율과세. 다만 표2는 거주 2년 이상 필요(시행령 §159의4) → 거주 1년은 표1 10년 20% 적용: 양도차익 6억×20%=1억 2,000만, 비율 3/15 → 2,400만. 양도소득금액 1억 2,000만−2,400만=9,600만, 기본공제 250만 → 과세표준 9,350만 → 1,536만+(9,350만−8,800만)×35%=1,728만 5,000 |
| 본 | TC7 | 1세대 1주택 15억·2년 보유 — 고가주택이지만 LTHD 3년 미만 0% | highPriceHouse=True, lthdRatePct=0, lthdAmount=0, taxableGain=100000000, basicDeduction=2500000 | 양도차익 5억 × 3/15 = 1억 과세대상. 보유 2년(<3년)이라 LTHD 0. 기본공제 250만 |
| 본 | TC8 | 1세대 1주택 20억·15년 보유·10년 거주 — 장기거주주택 기본공제 2,500만 | longResidenceHouse=True, lthdRatePct=80, taxableGain=400000000, lthdAmount=320000000, capitalGainIncome=80000000 | 양도가액 20억 ≤ 30억·거주 10년 → §103① 단서 기본공제 2,500만(2027.1.1. 양도분부터). LTHD 40%+40%=80%. 고가주택 과세대상 양도차익 = 10억×8/20=4억 |
| 본 | TC9 | 1세대 1주택 35억·15년 보유·10년 거주 — 30억 초과로 장기거주 기본공제 미적용 | longResidenceHouse=False, lthdRatePct=80, basicDeduction=2500000, taxBase=260357143, transferTax=78995714 | 양도가액 35억 > 30억 → 장기거주 기본공제 미적용, 일반 250만. LTHD 80%는 그대로 |
| 본 | TC10 | 조정대상지역 2주택·5년 보유 — 2027년 중과 +5%p·LTHD 배제 | surchargeTarget=True, surchargePct=5, lthdRatePct=0, lthdAmount=0, taxBase=497500000 | §104⑧1(2027년 양도분) 2주택 +5%p. §95② 중과대상은 LTHD 0. 과세표준 4억9,750만 → 기본세율 40% 구간 1억7,306만 + 과표×5%=2,487만 5,000 → 1억9,793만 5,000 |
| 본 | TC11 | 조정대상지역 3주택 이상·5년 보유 — 2027년 중과 +10%p | surchargeTarget=True, surchargePct=10, lthdRatePct=0, taxMode=surcharge, appliedSurchargePct=10 | §104⑧1 3주택 이상 +10%p → 기본세율 산출세액 + 과표×10%. 2029년부터는 종전 +30%p 복귀 예정 |
| 본 | TC12 | 비조정대상지역 2주택·10년 보유 — 중과 없음·표1 LTHD 20% | surchargeTarget=False, lthdRatePct=20, lthdAmount=100000000, taxMode=basic, transferTax=133060000 | 비조정대상지역 다주택은 중과 아님 → 표1 10~11년 20% 적용, 기본세율 |
| 본 | TC13 | 조정대상지역 3주택 이상·1년 보유 — 단기 60%와 중과(+10%p) 중 큰 세액 | surchargeTarget=True, surchargePct=30, lthdRatePct=0, taxMode=surcharge, appliedShortTermRatePct=0 | §104⑨ 보유 2년 미만이면 §104⑦·⑧ 세율 산출세액과 단기 60% 중 큰 세액. 2년 미만은 완화(§104⑧) 대상 아님 → §104⑦ +30%p: 1억7,306만+과표×30%(1억4,925만)=3억2,231만 > 단기 2억9,850만 → 중과(+30%p) |
| 본 | TC14 | 조정대상지역 2주택·정확히 2년 보유 — 중과 적용 최소 보유기간 경계 | surchargeTarget=True, surchargePct=5, taxMode=surcharge, appliedSurchargePct=5, transferTax=107985000 | 보유 2년 이상 → §104⑧ 중과 완화(+5%p) 적용. LTHD는 2년(<3년)이라 어차피 0 |
| 본 | TC15 | 1세대 1주택 15억·1년 보유 — 비과세 요건 미충족 → 비율과세 없이 양도차익 전액 과세·단기 60% | oneHouseEligible=False, exempt=False, highPriceHouse=False, taxableGain=500000000, lthdRatePct=0 | 보유 2년 미만 → 시행령 §154① 비과세 요건 미충족(oneHouseEligible=false). §95③·시행령 §160 비율과세는 비과세 요건을 충족한 고가주택에만 적용 → 12억 초과여도 과세대상 양도차익은 양도차익 5억 원 전액. LTHD 0(3년 미만), 기본공제 250만 → 과세표준 4억 9,750만 × 단기 60%(§104①2)=2억 9,850만, 지방세 2,985만 → 합계 3억 2,835만(종전 비율과세 오산출 5,850만·합계 6,435만 → 과소 2억 6,400만) |
| 본 | TC16 | 1세대 1주택 8억·1년 보유 — 12억 이하지만 보유 2년 미만이라 단기 60% | exempt=False, highPriceHouse=False, taxableGain=300000000, lthdAmount=0, basicDeduction=2500000 | 양도차익 3억 − 기본공제 250만=2억9,750만, 60% 단기세율(§104①2 주택)=1억7,850만 |
| 본 | TC17 | 양도차익 0원(양도가액=취득가액) — 세액 0 | capitalGain=0, taxableGain=0, basicDeduction=0, taxBase=0, taxMode=none | 양도차익 0 → 과세표준 0·세액 0(taxMode none) |
| 본 | TC18 | 음수·문자 입력 — 0과 기본값으로 보정 | salePrice=0, acquisitionPrice=0, expenses=0, holdingYears=0, residenceYears=0 | 음수·NaN → 0, 주택 수 미지정 → '1', 조정대상지역 'maybe' → false. 양도가액 0 → 과세 0 |
| 본 | TC19 | 조정대상지역 2주택·1년 미만 보유 — 단기 70%와 중과(+5%p) 중 큰 세액 | taxMode=short, appliedShortTermRatePct=70, appliedSurchargePct=0, transferTax=208250000, totalTax=229075000 | 1년 미만 단기 70%(§104①3) vs §104⑦ +20%p(기본 9,311만+과표×20% 5,950만=1억5,261만) 중 큰 세액 → 단기 70% 2억825만 |
| 본 | TC20 | 1세대 1주택 12억 5,000만·15년 보유·10년 거주 — 고가주택 비율·반올림 경계 | highPriceHouse=True, lthdRatePct=80, taxableGain=21506172, lthdAmount=17204938, capitalGainIncome=4301234 | 양도차익 5억3,765만 4,322 × 5,000만/12억 5,000만(원 단위 버림). LTHD 80%, 장기거주 기본공제 2,500만 |
| 본 | TC21 | 1세대 1주택 정확히 12억·1년 보유 — 12억 경계라도 보유 2년 미만이면 비과세 없음·양도차익 전액 과세 | oneHouseEligible=False, exempt=False, highPriceHouse=False, taxableGain=500000000, lthdRatePct=0 | 양도가액 12억 원 이하라도 보유 2년 미만이라 비과세 요건(시행령 §154①) 미충족 → 과세. 양도차익 5억 전액 − 기본공제 250만=4억 9,750만 × 단기 60%=2억 9,850만, 지방세 2,985만 → 합계 3억 2,835만 |
| 보충 | SC1 | 1세대 1주택 양도가액 정확히 30억·거주 10년 — 장기거주 기본공제 적용 경계(이하) | longResidenceHouse=True, basicDeduction=25000000, lthdRatePct=80, transferTax=17810000 | §103① 단서 '양도가액 30억원 이하' → 정확히 30억은 2,500만 원 공제. 1원 초과면 250만 원 |
| 보충 | SC2 | 1세대 1주택 10년 보유·9년 거주 — 거주 9~10년 36%+보유 40%=76% | lthdRatePct=76, lthdAmount=106400000, longResidenceHouse=False, basicDeduction=2500000, transferTax=3405000 | 표2 거주 9~10년 36% → 40+36=76%. 거주 9년이라 장기거주 기본공제(10년) 미적용 → 250만 |
| 보충 | SC3 | 비조정대상지역 2주택·4년 보유 — 표1 8% | lthdRatePct=8, lthdAmount=40000000, taxMode=basic, taxBase=457500000, transferTax=157060000 | 표1 4~5년 8% → 양도차익 5억×8%=4,000만. 기본세율 |
| 보충 | SC4 | 주택 수 값 '3'·조정대상지역 ' YES ' — 3주택 이상·중과 적용 | houseCount=3plus, isAdjustmentArea=True, surchargePct=10, taxMode=surcharge, transferTax=222810000 | '3' → '3plus', ' YES ' → true. 3주택 이상 +10%p |
| 보충 | SC5 | 조정대상지역 3주택 이상·15년 보유 — 과세표준 10억 초과 구간 +10%p | surchargeTarget=True, lthdAmount=0, taxBase=1997500000, appliedMarginalRatePct=55, transferTax=1032685000 | LTHD 0, 과세표준 19억9,750만 → 기본세율 45% 구간, 중과 +10%p → 55% |
| 보충 | SC6 | 1세대 1주택 15억·정확히 2년 보유·2년 거주 — 보유 2년 경계: 비과세 요건 충족 → 고가주택 비율과세 적용 | oneHouseEligible=True, exempt=False, highPriceHouse=True, taxableGain=100000000, lthdRatePct=0 | 보유 2년(경계 이상) → 시행령 §154① 요건 충족 → 고가주택 비율과세 적용. 과세대상 양도차익 5억×3/15=1억, LTHD 0(3년 미만), 과세표준 9,750만 → 기본세율 35% 1,536만+(9,750만−8,800만)×35%=1,868만 5,000 |
| 보충 | SC7 | 취득 당시 조정대상지역 1세대 1주택 15억·5년 보유·거주 1년 — 거주 2년 요건 미충족 → 비과세·비율과세 배제·전액 과세·표1 10% | oneHouseEligible=False, exempt=False, highPriceHouse=False, taxableGain=500000000, lthdRatePct=10 | 취득 당시 조정대상지역 주택은 보유 2년 이상·거주 2년 이상 필요(시행령 §154①) → 거주 1년은 미충족. 과세대상 양도차익 5억 전액(12억 초과분 비율 미적용), 표2 대신 표1 5년 10%=5,000만 → 양도소득금액 4억 5,000만−250만=과세표준 4억 4,750만 → 9,406만+(4억 4,750만−3억)×40%=1억 5,306만 |
| 보충 | SC8 | 취득 당시 조정대상지역 1세대 1주택 15억·5년 보유·거주 2년 — 거주 2년 경계 충족 → 비율과세·표2 28%(20%+8%) | oneHouseEligible=True, exempt=False, highPriceHouse=True, taxableGain=100000000, lthdRatePct=28 | 거주 2년(경계) → 요건 충족 → 과세대상 양도차익 5억×3/15=1억. 표2 보유 5년 20%+거주 2년 8%=28% → 장특공 5억×28%×3/15=2,800만. 양도소득금액 7,200만−250만=6,950만 → 624만+(6,950만−5,000만)×24%=1,092만 |
| 보충 | SC9 | 양도일 현재 조정대상지역(취득 당시 비조정) 1세대 1주택 15억·5년 보유·거주 0년 — 1세대 1주택 거주요건 없음 → 비율과세, 표2는 거주 2년 미달이라 표1 10% | oneHouseEligible=True, isAdjustmentArea=True, acquiredInAdjustmentArea=False, highPriceHouse=True, taxableGain=100000000 | 양도일 현재 조정대상지역 여부는 다주택 중과(§104⑦) 판정에만 쓰고, 1세대 1주택 거주요건은 취득 당시 기준(시행령 §154①) → 취득 당시 비조정이면 거주 0년이어도 요건 충족. 과세대상 1억, 표1 5년 10% × 3/15=1,000만 → 과세표준 8,750만 → 624만+(8,750만−5,000만)×24%=1,524만 |
| 보충 | SC10 | 취득 당시 조정대상지역 1세대 1주택 10억(12억 이하)·5년 보유·거주 1년 — 12억 이하여도 거주요건 미충족이면 전액 과세 | oneHouseEligible=False, exempt=False, highPriceHouse=False, taxableGain=400000000, lthdRatePct=10 | 양도가액 10억≤12억이어도 거주 2년 요건 미충족으로 비과세 배제. 양도차익 4억 전액 과세, 표1 5년 10%=4,000만 → 양도소득금액 3억 6,000만−250만=과세표준 3억 5,750만 → 9,406만+(3억 5,750만−3억)×40%=1억 1,706만 |
| 보충 | SC11 | 취득 당시 조정대상지역 1세대 1주택 15억·2년 보유·거주 1년 — 보유 2년은 충족해도 거주 2년 미달 → 전액 과세·기본세율 | oneHouseEligible=False, exempt=False, highPriceHouse=False, taxableGain=500000000, lthdRatePct=0 | 보유 2년 이상이라 단기세율(§104①2·3)은 아님. 그러나 거주 2년 미달로 비과세·비율과세 배제 → 양도차익 5억 전액, LTHD 0(3년 미만), 과세표준 4억 9,750만 → 기본세율 40% 9,406만+(4억 9,750만−3억)×40%=1억 7,306만 |

### 핵심 요약 비교표

**양도가액 15억·취득가액 10억·보유 5년 — 2027년 양도분 상황별 비교**

| 구분 | 1세대 1주택 고가주택 (거주 3년) | 비조정지역 2주택 | 조정대상지역 2주택 |
|---|---|---|---|
| 과세대상 양도차익 | 1억 원 (12억 초과 비율 20%) | 5억 원 | 5억 원 |
| 장기보유특별공제 | 32% → 3,200만 원 | 10% → 5,000만 원 | 배제 (0원) |
| 양도소득금액 | 6,800만 원 | 4억 5,000만 원 | 5억 원 |
| 양도소득 과세표준 | 6,550만 원 | 4억 4,750만 원 | 4억 9,750만 원 |
| 양도소득세 (지방세 포함) | 1,095만 6,000원 | 1억 6,836만 6,000원 | 2억 1,772만 8,500원 |

### 체크리스트

1. 양도가액 12억 원 이하라면 1세대 1주택 비과세 요건(2년 이상 보유, 조정대상지역 취득분은 2년 이상 거주)을 확인하세요.
2. 양도일 현재 주택 수와 조정대상지역 여부로 중과세율(+5%p·+10%p)과 장기보유특별공제 배제가 갈립니다.
3. 거주 10년 이상·양도가액 30억 원 이하 1세대 1주택은 기본공제 2,500만 원을 꼭 챙기세요.

### FAQ

- **Q. 2027년에 집을 팔면 기본공제 2,500만 원을 받을 수 있나요?**
  A. 네. 2027년 양도분부터 거주 10년 이상·양도가액 30억 원 이하 1세대 1주택이 대상이고, 특수관계인 양도는 제외됩니다.
- **Q. 1세대 1주택인데 15억 원에 팔면 세금이 얼마인가요?**
  A. 비과세 요건을 갖췄다면 12억 원 초과 비율만큼만 과세합니다. 양도차익 6억 9,000만 원이면 20%인 1억 3,800만 원이 과세대상이고, 여기에 장기보유특별공제(최대 80%)와 기본공제를 적용합니다.
- **Q. 다주택 중과세율은 2027년에 어떻게 바뀌나요?**
  A. 조정대상지역 1세대 2주택은 기본세율에 5%p, 3주택 이상은 10%p를 더합니다. 2028년은 10%p·15%p, 2029년부터 종전 20%p·30%p로 돌아갑니다. 완화 대상은 대통령령으로 정하는 주택(정부 발표 기준 보유 2년 이상)입니다.
- **Q. 장기보유특별공제는 최대 얼마인가요?**
  A. 1세대 1주택은 거주 2년 이상일 때 보유기간별(3년 12%부터 10년 이상 40%)과 거주기간별(2년 8%부터 10년 이상 40%)을 더해 최대 80%입니다. 거주 2년 미만은 표1, 중과 대상은 공제가 배제됩니다.
- **Q. 보유 2년 미만이면 세율이 어떻게 되나요?**
  A. 1년 이상 2년 미만은 과세표준의 60%, 1년 미만은 70% 단기세율입니다. 비과세도 안 되고 12억 원을 넘어도 비율 과세 없이 양도차익 전액이 과세됩니다.

### 주의 문구

- 이 계산기는 주택(주택에 딸린 토지 포함)의 일반 양도만 계산합니다. 토지·상가·분양권·조합원입주권, 비사업용 토지, 미등기 양도, 각종 감면은 별도입니다.
- 1세대 1주택 비과세 요건(보유 2년 이상, 취득 당시 조정대상지역 주택은 거주 2년 이상)은 입력값으로 판정합니다. 일시적 2주택·상속주택·농어촌주택 등 주택 수 특례, 세대 구성, 실제 거주 여부는 반영하지 않습니다.
- 2027년 중과 완화(§104⑧) 대상은 대통령령으로 정하는 주택으로, 시행령 공포 전인 2027년 1월 2일 현재는 보유 2년 이상을 가정해 계산합니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `totalTax` — 양도소득세 합계 (지방소득세 포함)
- 표시 항목: 양도소득세 합계 (지방세 포함)(totalTax), 양도소득세(transferTax), 과세표준(taxBase), 장기보유특별공제율(lthdRatePct), 적용 최고세율(appliedMarginalRatePct)
- 하단 각주: 비공식 참고용 추정치 · 2027.1.1. 시행 소득세법·시행령·지방세법 기준 (기준일 2027-01-02) / dpick.net/calc/transfer-tax · 디픽넷
- 파일명 패턴: `dpick-transfer-tax-{totalTax}.png`
- 공유 문구: {salePrice}원 양도 → 양도소득세 {totalTax}원 (지방세 포함) · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/gift-tax` 증여세 계산기 — 증여로 취득한 주택을 팔 때는 증여자의 취득가액이 기준입니다
- `/calc/acqtax` 취득세 계산기 — 주택을 살 때 내는 취득세와 양도세를 함께 점검
- `/calc/rent-conversion` 전월세 전환율 계산기 — 보증금·월세 비중이 바뀌면 매도·임대 판단도 달라집니다
- `/calc/housing-score` 청약 가점 계산기 — 주택을 팔고 새 집을 살 계획이라면 청약 가점도 확인
- `/calc/loan` 대출 이자 계산기 — 매도 시점의 잔여 대출·중도상환 비용 점검

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `TT-LAW-104` | 법제처 국가법령정보센터 | 소득세법 제104조(양도소득세의 세율) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 16536 |
| `TT-LAW-95` | 법제처 국가법령정보센터 | 소득세법 제95조(양도소득금액과 장기보유 특별공제액) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=009500&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 9099 |
| `TT-LAW-89` | 법제처 국가법령정보센터 | 소득세법 제89조(비과세 양도소득 — 1세대 1주택) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=008900&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 8271 |
| `TT-LAW-103` | 법제처 국가법령정보센터 | 소득세법 제103조(양도소득 기본공제 — 장기거주주택 2,500만 원) | 시행 2027. 1. 1. [법률 제22151호, 2026. 12. 22.] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010300&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 7231 |
| `TT-LAW-55` | 법제처 국가법령정보센터 | 소득세법 제55조(세율 — 기본세율표) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005500&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5412 |
| `TT-DECREE-160` | 법제처 국가법령정보센터 | 소득세법 시행령 제160조(고가주택에 대한 양도차익 등의 계산) | 시행 2027. 1. 1. [대통령령 제37050호, 2026. 12. 31.] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=016000&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5894 |
| `TT-DECREE-154` | 법제처 국가법령정보센터 | 소득세법 시행령 제154조(1세대 1주택의 범위) | 시행 2027. 1. 1. [대통령령 제37050호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=015400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 14604 |
| `TT-DECREE-159-4` | 법제처 국가법령정보센터 | 소득세법 시행령 제159조의4(장기보유특별공제 — 표2 적용 대상 1세대 1주택) | 시행 2027. 1. 1. [대통령령 제37050호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=015904&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5609 |
| `TT-DECREE-156` | 법제처 국가법령정보센터 | 소득세법 시행령 제156조(고가주택의 범위) | 시행 2027. 1. 1. [대통령령 제37050호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=015600&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 5542 |
| `TT-LOCAL-103-3` | 법제처 국가법령정보센터 | 지방세법 제103조의3(양도소득에 대한 개인지방소득세 세율) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31.] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010303&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 17124 |
| `TT-NTS-RATE` | 국세청 | 국세청 — 양도소득세 세율 변동 연혁표 | 2026년 확인 (2023년 이후 기본세율 적용) | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7711&mi=2227 | 200 | 219149 |
| `TT-NTS-FLOW` | 국세청 | 국세청 — 양도소득세 세액계산 흐름도 (납부 종합 안내) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7709&mi=2356 | 200 | 204123 |
| `TT-NTS-PRESS` | 국세청 부동산납세과 | 국세청 보도참고자료 — 다주택 중과유예 종료, 전용 신고·상담창구 운영 (2026. 3. 1.) | 2026. 3. 1. | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?bbsId=1028&mi=2201&nttSn=1349339 | 200 | 182200 |
| `TT-LAW-REASON` | 법제처 국가법령정보센터 | 소득세법 전체 제정·개정이유 [시행 2027. 1. 1.] [법률 제22151호] | 2026. 12. 22. 공포 | https://www.law.go.kr/lsRvsRsnListP.do?lsId=001565 | 200 | 358840 |
| `TT-NTS-CALC` | 국세청 | 국세청 — 세액계산요령: 1세대 1주택 고가주택의 양도소득금액 계산 | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=8799&mi=12271 | 200 | 197583 |
| `TT-NTS-QNA` | 국세청 | 국세청 — 자주묻는Q&A: 1세대 1주택 비과세(보유·거주기간, 고가주택) | 2026년 확인 | https://call.nts.go.kr/call/qna/selectQnaInfo.do?mi=2013 | 200 | 83075 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **다주택 중과 완화(§104⑧) 대상 '보유기간 등을 고려하여 대통령령으로 정하는 주택'** — 2026-12-26 기준 시행령 미공포 — 정부 발표는 보유 2년 이상 (영향: F4·F11, 후속: 시행령 공포 후 보유기간 기준 확인, 다르면 보유기간 입력 규칙·문구 조정)
- **장기보유특별공제 → 장기거주·장기보유 소득공제 이원화(2028년 양도분부터, 2029년 공제한도 10억)** — 2026.12.22. 개정 소득세법 반영 — 2027년 양도분은 종전 장기보유특별공제 적용 (영향: F4·F5, 후속: 2028년 양도분 계산식 추가 시 교체)
- **2026.5.10.~12.31. 양도분 완화 특례(부칙 §14②, 2027년 신고 시 +5%p·+10%p)** — 조문 확인 (영향: 안내 문구, 후속: 2026년 양도·2027년 신고분 안내 별도 추가)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=90, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 퇴직소득세 계산기 — 근속연수공제·환산급여공제로 예상 세액 확인 (`retirement-income-tax`)

- **라우트**: `/calc/retirement-income-tax` · 영문 `/en/calc/retirement-income-tax` · 해시 `#calc-retirement-income-tax`
- **seoTitle** (36자): 2027 퇴직소득세 계산기 — 근속연수공제·환산급여공제 | 디픽넷
- **seoDescription** (103자): 2027년 퇴직소득세를 계산합니다. 근속연수공제(5년 100만~20년 4,000만), 환산급여공제, 기본세율, 지방소득세, 세후 수령액까지 소득세법 제48조·제55조 그대로 계산합니다.
- **oneLiner**: 퇴직급여액과 근속연수를 넣으면 근속연수공제, 환산급여, 환산급여공제, 퇴직소득세와 지방소득세, 세후 수령액을 계산합니다.
- **본문 글자(공백 제외)**: 1585자 (with spaces 1933) · 문단 14 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `retirementPay` | 퇴직급여액 (과세대상 퇴직소득금액) | text | 원 | 100000000 | 0~1000000000000 | 퇴직금·퇴직연금 일시금 등 퇴직급여에서 비과세 소득(장해보상금 등)을 뺀 금액입니다. 근로소득 원천징수영수증·퇴직소득 원천징수영수증에서 확인하세요. |
| `serviceYears` | 근속연수 | text | 년 | 20 | 1~100 | 입사일부터 퇴사일까지의 근속연수입니다. 1년 미만 기간은 1년으로 보므로 정수로 입력하세요(최소 1년). |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_service_deduction` | serviceDeduction = y≤5 ? 100만×y : y≤10 ? 500만+200만×(y−5) : y≤20 ? 1,500만+250만×(y−10) : 4,000만+300만×(y−20); min(공제, retirementPay) | §48①1·② — 근속연수공제. 퇴직급여보다 크면 퇴직급여 전액 공제. |
| `F2_after_service` | incomeAfterServiceDeduction = max(0, retirementPay − serviceDeduction) | 근속연수공제 후 퇴직소득금액. |
| `F3_converted` | convertedSalary = floor(incomeAfterServiceDeduction × 12 / serviceYears) | §48① — 환산급여, 원 단위 버림. |
| `F4_converted_deduction` | 환산급여 ≤ 800만 100% / ≤ 7,000만 800만+60% / ≤ 1억 4,520만+55% / ≤ 3억 6,170만+45% / 초과 1억 5,170만+35% | §48①2 — 환산급여공제(원 단위 버림). |
| `F5_converted_tax_base` | convertedTaxBase = max(0, convertedSalary − convertedDeduction) | 퇴직소득과세표준(환산 기준). |
| `F6_converted_tax` | convertedTax = §55① 기본세율(convertedTaxBase) (1,400만 6% … 10억 초과 45%) | §55②1 — 환산산출세액. |
| `F7_income_tax` | incomeTax = floor(convertedTax × serviceYears / 12) | §55②2 — ÷12×근속연수, 원 단위 버림. |
| `F8_local_total` | localIncomeTax = floor(incomeTax × 10/100); totalTax = incomeTax + localIncomeTax; takeHome = retirementPay − totalTax | 지방세법 §92④ — 퇴직소득 개인지방소득세(소득세액의 10% 수준). 세후 수령액. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 국세청 사례 — 퇴직급여 1억·근속 20년 | serviceDeduction=40000000, incomeAfterServiceDeduction=60000000, convertedSalary=36000000, convertedDeduction=24800000, convertedTaxBase=11200000 | 국세청 계산 사례: 근속연수공제 4,000만(1,500만+2,500만×10) → 환산급여 3,600만 → 환산급여공제 2,480만 → 과세표준 1,120만×6%=672,000 → ÷12×20=1,120,000, 지방세 112,000 |
| 본 | TC2 | 퇴직급여 5,000만·근속 10년 — 근속연수공제 경계(5년 초과 10년 이하) | serviceDeduction=15000000, convertedSalary=42000000, convertedDeduction=28400000, convertedTaxBase=13600000, convertedTax=816000 | 근속연수공제 500만+200만×5=1,500만 → 환산급여 (3,500만÷10×12)=4,200만 → 공제 800만+3,400만×60%=2,840만 → 과표 1,360만×6%=816,000 → ÷12×10=680,000 |
| 본 | TC3 | 퇴직급여 3,000만·근속 5년 — 5년 이하 구간(100만×근속) | serviceDeduction=5000000, convertedSalary=60000000, convertedDeduction=39200000, convertedTaxBase=20800000, convertedTax=1860000 | 공제 500만 → 환산급여 6,000만 → 공제 800만+5,200만×60%=3,920만 → 과표 2,080만×15% 구간=1,860,000 → ÷12×5=775,000 |
| 본 | TC4 | 퇴직급여 2,000만·근속 3년 | serviceDeduction=3000000, convertedSalary=68000000, convertedDeduction=44000000, convertedTaxBase=24000000, convertedTax=2340000 | 공제 300만 → 환산급여 6,800만 → 공제 800만+6,000만×60%=4,400만 → 과표 2,400만 → 840,000+1,000만×15%=2,340,000 → ÷12×3=585,000 |
| 본 | TC5 | 퇴직급여 1,500만·근속 2년 | serviceDeduction=2000000, convertedSalary=78000000, convertedDeduction=49600000, convertedTaxBase=28400000, convertedTax=3000000 | 공제 200만 → 환산급여 7,800만(7,000만 초과~1억 이하 55% 구간) → 공제 4,520만+800만×55%=4,960만 → 과표 2,840만 → 840,000+1,440만×15%=3,000,000 → ÷12×2=500,000 |
| 본 | TC6 | 퇴직급여 800만·근속 1년 — 근속연수 1년 미만은 1년으로 | serviceYears=1, serviceDeduction=1000000, convertedSalary=84000000, convertedDeduction=52900000, convertedTaxBase=31100000 | 공제 100만 → 환산급여 8,400만 → 공제 4,520만+1,400만×55%=5,290만 → 과표 3,110만 → 840,000+1,710만×15%=3,405,000 → ÷12×1=283,750 |
| 본 | TC7 | 퇴직급여 1억·근속 5년 — 환산급여 2억 2,800만(7,000만 초과 1억 이하 구간) | serviceDeduction=5000000, convertedSalary=228000000, convertedDeduction=119300000, convertedTaxBase=108700000, convertedTax=22605000 | 공제 500만 → 환산급여 2억 2,800만 → 공제 6,170만+1억 2,800만×45%=1억 1,930만 → 과표 1억 870만 → 1,536만+2,070만×35%=2,260.5만 → ÷12×5=9,418,750 |
| 본 | TC8 | 퇴직급여 5억·근속 30년 — 20년 초과 근속연수공제 | serviceDeduction=70000000, convertedSalary=172000000, convertedDeduction=94100000, convertedTaxBase=77900000, convertedTax=12936000 | 공제 4,000만+300만×10=7,000만 → 환산급여 1억 7,200만 → 공제 6,170만+7,200만×45%=9,410만 → 과표 7,790만 → 6,240,000+2,790만×24%=12,936,000 → ÷12×30=32,340,000 |
| 본 | TC9 | 퇴직급여 10억·근속 30년 — 환산급여 3억 초과 구간(공제 35%) | serviceDeduction=70000000, convertedSalary=372000000, convertedDeduction=176900000, convertedTaxBase=195100000, convertedTax=54198000 | 공제 7,000만 → 환산급여 3억 7,200만 → 공제 1억 5,170만+7,200만×35%=1억 7,690만 → 과표 1억 9,510만 → 3,706만+4,510만×38%=5,419.8만 → ÷12×30=135,495,000 |
| 본 | TC10 | 퇴직급여 1,000만·근속 1년 | serviceDeduction=1000000, convertedSalary=108000000, convertedDeduction=65300000, convertedTaxBase=42700000, convertedTax=5145000 | 공제 100만 → 환산급여 1억 800만 → 공제 6,170만+800만×45%=6,530만 → 과표 4,270만 → 840,000+2,870만×15%=5,145,000 → ÷12×1=428,750 |
| 본 | TC11 | 퇴직급여 200만·근속 1년 | serviceDeduction=1000000, convertedSalary=12000000, convertedDeduction=10400000, convertedTaxBase=1600000, convertedTax=96000 | 공제 100만 → 환산급여 1,200만 → 공제 800만+400만×60%=1,040만 → 과표 160만 → 96,000 → ÷12=8,000 |
| 본 | TC12 | 퇴직급여 100만·근속 10년 — 공제가 퇴직급여보다 큰 경우(공제=퇴직급여) | serviceDeduction=1000000, incomeAfterServiceDeduction=0, convertedSalary=0, convertedTaxBase=0, incomeTax=0 | 근속연수공제 1,500만 > 퇴직급여 100만 → §48② 공제액 = 퇴직급여 → 과표 0·세액 0 |
| 본 | TC13 | 퇴직급여 0원 — 세액 0 | retirementPay=0, serviceDeduction=0, convertedSalary=0, incomeTax=0, totalTax=0 | 퇴직급여 0 → 공제 0·환산급여 0·세액 0(0으로 나누지 않음) |
| 본 | TC14 | 퇴직급여 4,000만·근속 7년 — 원 단위 버림 확인 | serviceDeduction=9000000, convertedSalary=53142857, convertedDeduction=35085714, convertedTaxBase=18057143, convertedTax=1448571 | 공제 900만 → 환산급여 floor(3,100만×12÷7)=53,142,857 → 공제 3,508만 5,714 → 과표 1,805만 7,143 → 세액 원 단위 버림 |
| 본 | TC15 | 퇴직급여 1억·근속 10년 | serviceDeduction=15000000, convertedSalary=102000000, convertedDeduction=62600000, convertedTaxBase=39400000, convertedTax=4650000 | 공제 1,500만 → 환산급여 1억 200만 → 공제 6,170만+200만×45%=6,260만 → 과표 3,940만 → 4,650,000 → ÷12×10=3,875,000 |
| 본 | TC16 | 퇴직급여 6,000만·근속 11년 — 10년 초과 20년 이하 구간(250만×초과연수) | serviceDeduction=17500000, convertedSalary=46363636, convertedDeduction=31018181, convertedTaxBase=15345455, convertedTax=1041818 | 공제 1,500만+250만=1,750만 → 환산급여 floor(4,250만×12÷11)=46,363,636 → 공제 800만+3,836만 3,636×60%=3,101만 8,181 → 과표 1,534만 5,455 → 1,041,818 → ÷12×11=954,999 |
| 본 | TC17 | 환산급여 정확히 7,000만 경계 — 퇴직급여 6,833,333·근속 1년 | serviceDeduction=1000000, convertedSalary=69999996, convertedDeduction=45199997, convertedTaxBase=24799999, convertedTax=2459999 | 공제 100만 → 과세 대상 5,833,333×12=6,999만 9,996 → 7,000만 이하 구간 60% 적용 |
| 본 | TC18 | 환산급여 정확히 1억 경계 — 퇴직급여 9,333,333·근속 1년 | convertedSalary=99999996, convertedDeduction=61699997, convertedTaxBase=38299999, convertedTax=4484999, incomeTax=373749 | 환산급여 9,999만 9,996 → 1억 이하 구간 55% 공제 적용(4,520만+2,999만 9,996×55%) |
| 본 | TC19 | 환산급여 3억 경계 — 퇴직급여 2,600만·근속 1년 | serviceDeduction=1000000, convertedSalary=300000000, convertedDeduction=151700000, convertedTaxBase=148300000, convertedTax=36465000 | 공제 100만 → 환산급여 정확히 3억 → 1억 초과 3억 이하 구간 45% 공제(6,170만+2억×45%=1억 5,170만) |
| 본 | TC20 | 환산급여 800만 이하 — 전액 공제로 세액 0 | serviceDeduction=1000000, convertedSalary=7999992, convertedDeduction=7999992, convertedTaxBase=0, incomeTax=0 | 공제 100만 → 환산급여 799만 9,992 ≤ 800만 → 전액 공제 → 과표 0 |
| 보충 | SC1 | 근속연수 100년 — 20년 초과 구간(300만×초과연수) | serviceDeduction=280000000, convertedSalary=2400000, convertedDeduction=2400000, convertedTaxBase=0, incomeTax=0 | 공제 4,000만+300만×80=2억 8,000만 → 과세 대상 2,000만 → 환산급여 240만 → 전액 공제 → 세액 0 |
| 보충 | SC2 | 근속연수 0 — 1년으로 보정 | serviceYears=1, serviceDeduction=1000000, convertedSalary=84000000, incomeTax=283750 | 근속연수 최소 1년(§48① '1년 미만은 1년으로') → TC6과 동일 |
| 보충 | SC3 | 음수 퇴직급여 — 0으로 보정 | retirementPay=0, serviceDeduction=0, incomeTax=0, totalTax=0 | 음수 → 0, 세액 0 |
| 보충 | SC4 | 문자열 숫자 입력 — 정수로 변환 | retirementPay=100000000, serviceYears=20, incomeTax=1120000, localIncomeTax=112000, totalTax=1232000 | 문자열 '100000000'·'20' → TC1과 동일(1,120,000 / 112,000 / 1,232,000) |
| 보충 | SC5 | 퇴직급여 2,000만·근속 20년 — 공제(4,000만)가 퇴직급여보다 큰 경우 | serviceDeduction=20000000, incomeAfterServiceDeduction=0, convertedSalary=0, incomeTax=0, totalTax=0 | 근속연수공제 4,000만 > 퇴직급여 2,000만 → 공제=퇴직급여 → 과표 0·세액 0 |

### 핵심 요약 비교표

**같은 퇴직급여 1억 원 — 근속연수별 퇴직소득세 비교 (2027년)**

| 구분 | 근속 5년 | 근속 10년 | 근속 20년 |
|---|---|---|---|
| 근속연수공제 | 500만 원 | 1,500만 원 | 4,000만 원 |
| 환산급여 | 2억 2,800만 원 | 1억 200만 원 | 3,600만 원 |
| 환산급여공제 | 1억 1,930만 원 | 6,260만 원 | 2,480만 원 |
| 과세표준 (환산) | 1억 870만 원 | 3,940만 원 | 1,120만 원 |
| 퇴직소득세 (지방세 포함) | 1,036만 625원 | 426만 2,500원 | 123만 2,000원 |

### 체크리스트

1. 퇴직급여액은 비과세 소득(장해보상금 등)을 뺀 과세대상 퇴직소득금액으로 입력하세요.
2. 근속연수는 입사일부터 퇴사일까지이며 1년 미만은 1년으로 계산합니다.
3. 퇴직급여를 IRP 등 연금계좌로 이체하면 퇴직소득세가 바로 떼어지지 않고 연금 수령 때 과세됩니다.

### FAQ

- **Q. 퇴직소득세는 왜 근속연수로 나눠 계산하나요?**
  A. 장기 근속자의 세 부담이 한 해에 몰리지 않도록, 퇴직급여를 근속연수로 나눈 환산급여에 기본세율을 적용한 뒤 다시 근속연수를 곱하는 방식입니다. 그래서 근속연수가 길수록 같은 퇴직금이라도 세금이 적습니다.
- **Q. 근속연수 1년 미만은 어떻게 계산되나요?**
  A. 소득세법 제48조는 1년 미만의 기간을 1년으로 봅니다. 이 계산기는 근속연수를 정수로 받아 최소 1년으로 계산합니다.
- **Q. 중간정산·명예퇴직·임원 퇴직금도 같은가요?**
  A. 중간정산금은 별도로 과세되고, 임원 퇴직소득금액 중 일정 금액을 초과하는 부분은 근로소득으로 봅니다. 이 계산기는 일반 근로자의 퇴직금을 퇴직 시 일시금으로 받는 경우를 가정합니다.
- **Q. IRP·연금계좌로 받으면 세금이 달라지나요?**
  A. 퇴직급여를 IRP 등 연금계좌로 이체하면 퇴직소득세가 바로 원천징수되지 않고 연금 수령 때 연금소득세로 과세됩니다. 이 계산기는 퇴직 시 일시금으로 받는 경우의 퇴직소득세입니다.
- **Q. 지방소득세도 포함되나요?**
  A. 네. 퇴직소득에도 개인지방소득세가 붙으며 소득세액의 10% 수준입니다. 이 계산기는 지방소득세와 세후 수령액까지 함께 보여 줍니다.

### 주의 문구

- 퇴직급여 중 비과세 소득(장해보상금 등)은 빼고 입력하세요.
- 이 계산기는 2027년 1월 1일 시행 소득세법 제48조·제55조 기준의 일반 근로자 퇴직금을 계산합니다. 중간정산, 임원 퇴직금, 같은 해 2회 이상 퇴직의 세액정산, 연금계좌 이연은 반영하지 않습니다.
- 실제 원천징수세액은 회사와 국세청 홈택스 '퇴직소득 세액계산'으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `totalTax` — 퇴직소득세 합계 (지방소득세 포함)
- 표시 항목: 퇴직소득세 합계 (지방세 포함)(totalTax), 퇴직소득세(incomeTax), 근속연수공제(serviceDeduction), 환산급여(convertedSalary), 세후 수령액(takeHome)
- 하단 각주: 비공식 참고용 추정치 · 2027.1.1. 시행 소득세법·지방세법 기준 (기준일 2027-01-02) / dpick.net/calc/retirement-income-tax · 디픽넷
- 파일명 패턴: `dpick-retirement-income-tax-{totalTax}.png`
- 공유 문구: 퇴직급여 {retirementPay}원·근속 {serviceYears}년 → 퇴직소득세 {totalTax}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/severance` 퇴직금 계산기 — 먼저 퇴직금(퇴직급여)을 계산한 뒤 이 계산기에 넣어 세금을 확인
- `/calc/salary` 연봉 실수령액 계산기 — 재직 중 월 실수령액과 퇴직 후 세후 수령액을 비교
- `/calc/pension-credit` 연금 세액공제 계산기 — IRP·연금저축으로 퇴직급여를 이체할 때 세액공제 확인
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 퇴직한 해의 연말정산 환급액 점검
- `/calc/unemployment` 실업급여 계산기 — 퇴직 후 실업급여 예상액도 함께 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `RI-LAW-48` | 법제처 국가법령정보센터 | 소득세법 제48조(퇴직소득공제 — 근속연수공제·환산급여공제) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=004800&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 6017 |
| `RI-LAW-55` | 법제처 국가법령정보센터 | 소득세법 제55조(세율 — 퇴직소득 산출세액 계산 구조) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=005500&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 5412 |
| `RI-DECREE-105` | 법제처 국가법령정보센터 | 소득세법 시행령 제105조(근속연수) | 시행 2027. 1. 1. [대통령령 제37050호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010500&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 6748 |
| `RI-LAW-22` | 법제처 국가법령정보센터 | 소득세법 제22조(퇴직소득 — 퇴직소득금액) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002200&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 6859 |
| `RI-LOCAL-92` | 법제처 국가법령정보센터 | 지방세법 제92조(세율 — 퇴직소득 개인지방소득세 산출세액) | 시행 2027. 1. 1. [법률 제22177호, 2026. 12. 31.] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=009200&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 5863 |
| `RI-NTS-CALC` | 국세청 | 국세청 — 퇴직소득세 계산방법 (항목별 설명) | 2026년 확인 (2020년 이후 퇴직 적용) | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7880&mi=6535 | 200 | 219806 |
| `RI-NTS-ITEM` | 국세청 | 국세청 — 퇴직소득 (세액정산·근속연수) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7881&mi=6601 | 200 | 198354 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **근속연수 계산의 월 단위 처리(시행령 §105, 1년 미만 1년)** — 2027-01-01 시행 시행령 확인 (영향: F1, 후속: 근속연수를 월 단위로 받는 확장 시 반영)
- **임원 퇴직소득금액의 근로소득 전환(§22③)** — 계산 범위 외 (영향: 가정, 후속: 임원 퇴직금 계산 확장 시 별도 입력 추가)
- **연금계좌 이연·연금 수령 시 과세(퇴직소득세 이연)** — 계산 범위 외 (영향: 안내 문구, 후속: 연금소득세 계산기와 연결 안내 검토)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=65, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 주택임대소득세 계산기 — 2,000만 원 이하 14% 분리과세 vs 종합과세 (`rental-income-tax`)

- **라우트**: `/calc/rental-income-tax` · 영문 `/en/calc/rental-income-tax` · 해시 `#calc-rental-income-tax`
- **seoTitle** (41자): 2027 주택임대소득세 계산기 — 14% 분리과세 vs 종합과세 | 디픽넷
- **seoDescription** (100자): 2027년 주택임대소득세를 계산합니다. 총수입 2,000만 원 이하 14% 분리과세, 등록임대 필요경비 60%·공제 400만, 미등록 50%·200만, 종합과세 비교와 절세액까지.
- **oneLiner**: 연간 월세 수입과 등록임대 여부, 다른 소득을 넣으면 2027년 주택임대소득의 분리과세(14%) 세액과 종합과세 비교 세액을 함께 계산합니다.
- **본문 글자(공백 제외)**: 1604자 (with spaces 1978) · 문단 15 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `grossRentalIncome` | 연간 주택임대 총수입금액 (월세+간주임대료) | text | 원 | 12000000 | 0~1000000000000 | 1년 동안 받은 월세 합계에 간주임대료가 있으면 더한 금액입니다. 2,000만 원 이하이면 분리과세(14%)를 선택할 수 있습니다. |
| `isRegistered` | 등록임대주택 여부 | segment | - | no | -~- | 지자체 임대사업자등록과 세무서 사업자등록을 모두 하고 임대료 증가율 5% 이하 요건을 지킨 주택입니다. |
| `otherIncome` | 임대소득을 뺀 다른 종합소득금액 | text | 원 | 0 | 0~1000000000000 | 근로소득금액·사업소득금액 등 임대 외 종합소득금액입니다. 2,000만 원 이하이면 추가 공제(200만·400만 원)를 받습니다. |
| `otherTaxBase` | 임대소득을 뺀 다른 종합소득 과세표준 | text | 원 | 0 | 0~1000000000000 | 소득공제를 뺀 다른 종합소득의 과세표준입니다. 종합과세로 합산했을 때 늘어나는 세액을 비교하는 데 씁니다. 모르면 0으로 두세요. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_expense` | expenseRatePct = isRegistered ? 60 : 50; expenseAmount = floor(grossRentalIncome × expenseRatePct/100) | §64조의2② — 필요경비 50%(등록임대주택 60%). |
| `F2_deduction` | basicDeduction = otherIncome ≤ 2,000만 ? (isRegistered ? 400만 : 200만) : 0 | §64조의2② — 분리과세 주택임대소득을 제외한 종합소득금액이 2천만 원 이하인 경우 추가 공제. |
| `F3_eligible` | separateEligible = grossRentalIncome ≤ 20,000,000 | §14③7 — 총수입금액 합계액 2천만 원 이하. |
| `F4_separate_base` | separateTaxBase = max(0, grossRentalIncome − expenseAmount − basicDeduction) | 분리과세 사업소득금액(과세표준). |
| `F5_separate_tax` | separateIncomeTax = floor(separateTaxBase × 14/100); separateLocalTax = floor(separateIncomeTax × 10/100) | §64조의2①2가 — 14% 단일세율, 지방소득세 10%. |
| `F6_combined` | rentalBusinessIncome = grossRentalIncome − expenseAmount; combinedIncomeTax = basicTax(otherTaxBase + rentalBusinessIncome) − basicTax(otherTaxBase) | 종합과세 비교 — 같은 필요경비율 가정, 다른 종합소득 과세표준에 합산해 늘어나는 세액. |
| `F7_combined_total` | combinedLocalTax = floor(combinedIncomeTax × 10/100); combinedTotalTax = combinedIncomeTax + combinedLocalTax | 종합과세 비교 세액(소득세+지방소득세). |
| `F8_recommend` | recommended = income≤0 ? none : !separateEligible ? combined_only : separateTotalTax ≤ combinedTotalTax ? separate : combined | 두 세액 중 작은 쪽. 2,000만 원 초과면 종합과세만. |
| `F9_saving` | savingAmount = /separateTotalTax − combinedTotalTax/ (선택 가능한 경우) | 유리한 방법 선택 시 절세 차이. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 월세 1,200만·미등록·다른 소득 없음 — 분리과세 14% vs 종합과세 6% | expenseRatePct=50, expenseAmount=6000000, basicDeduction=2000000, separateEligible=True, separateTaxBase=4000000 | 필요경비 50%=600만, 공제 200만 → 과표 400만×14%=560,000, 지방세 56,000 → 616,000. 종합과세: 소득 600만×6%=360,000+36,000=396,000 → 종합과세 유리(차이 220,000) |
| 본 | TC2 | 월세 1,800만·등록임대·다른 소득 없음 — 필요경비 60%·공제 400만 | expenseRatePct=60, expenseAmount=10800000, basicDeduction=4000000, separateTaxBase=3200000, separateIncomeTax=448000 | 필요경비 60%=1,080만, 공제 400만 → 과표 320만×14%=448,000+44,800=492,800. 종합: 720만×6%=432,000+43,200=475,200 → 종합과세가 17,600 유리 |
| 본 | TC3 | 총수입금액 정확히 2,000만·미등록 — 분리과세 가능 경계(이하) | separateEligible=True, separateTaxBase=8000000, separateIncomeTax=1120000, separateLocalTax=112000, separateTotalTax=1232000 | §14③7 '2천만원 이하' → 정확히 2,000만은 선택 가능. 필요경비 1,000만·공제 200만 → 과표 800만×14%=1,120,000+112,000=1,232,000 |
| 본 | TC4 | 총수입금액 2,000만 1원·미등록 — 분리과세 불가·종합과세만 | separateEligible=False, separateTaxBase=0, separateIncomeTax=0, separateTotalTax=0, rentalBusinessIncome=10000001 | 2,000만 초과 → §14③7 분리과세 대상 아님 → 종합과세만(combined_only). 필요경비 1,000만 → 소득금액 1,000만 1원 → 6% 600,000+60,000 |
| 본 | TC5 | 월세 1,800만·미등록·다른 종합소득금액 정확히 2,000만 — 추가 공제 200만 적용 | otherIncomeLimitMet=True, basicDeduction=2000000, separateTaxBase=7000000, separateTotalTax=1078000, combinedTaxBase=29000000 | 다른 종합소득금액 2,000만 이하 → 공제 200만. 과표 700만×14%=980,000+98,000=1,078,000. 종합: 과표 2,000만+900만=2,900만 → 증분 1,350,000+135,000=1,485,000 → 분리과세 유리(407,000) |
| 본 | TC6 | 월세 1,800만·미등록·다른 종합소득금액 2,000만 1원 — 공제 0·종합과세가 유리 | otherIncomeLimitMet=False, basicDeduction=0, separateTaxBase=9000000, separateTotalTax=1386000, combinedTotalTax=1485000 | 다른 종합소득금액 2,000만 초과 → 공제 0. 과표 900만×14%=1,260,000+126,000=1,386,000. 종합 증분 1,350,000+135,000=1,485,000 → 분리과세가 99,000 유리 |
| 본 | TC7 | 월세 1,200만·등록임대·다른 소득 500만 — 과표 80만 | expenseAmount=7200000, basicDeduction=4000000, separateTaxBase=800000, separateIncomeTax=112000, separateLocalTax=11200 | 필요경비 720만+공제 400만 → 과표 80만×14%=112,000, 지방세 11,200 → 123,200 |
| 본 | TC8 | 월세 400만·미등록·다른 소득 없음 — 공제 200만으로 과표 0 | separateTaxBase=0, separateIncomeTax=0, separateTotalTax=0, combinedTotalTax=132000, recommended=separate | 필요경비 200만 → 200만−공제 200만=0 → 분리과세 세액 0. 종합과세 132,000 → 분리과세 유리(132,000) |
| 본 | TC9 | 월세 1,200만·등록임대·다른 과세표준 5,000만 — 분리과세 유리 | separateTaxBase=800000, separateTotalTax=123200, combinedTaxBase=54800000, combinedIncomeTax=1152000, combinedLocalTax=115200 | 분리과세 과표 80만 → 112,000+11,200=123,200. 종합: 5,000만+480만=5,480만 → 증분 24% 1,152,000+115,200=1,267,200 → 분리과세 유리(1,144,000) |
| 본 | TC10 | 임대수입 0원 — 세액 0·추천 없음 | grossRentalIncome=0, expenseAmount=0, separateTaxBase=0, separateTotalTax=0, combinedTotalTax=0 | 임대수입 0 → 모든 세액 0, recommended 'none' |
| 본 | TC11 | 월세 2,500만·미등록·다른 소득 없음 — 2,000만 초과로 종합과세만 | separateEligible=False, separateTotalTax=0, rentalBusinessIncome=12500000, combinedTaxBase=12500000, combinedIncomeTax=750000 | 필요경비 50%=1,250만 → 소득금액 1,250만×6%=750,000+75,000=825,000(사업소득 기본 6% 구간) |
| 본 | TC12 | 월세 1,000만·미등록·다른 종합소득금액 3,000만 — 추가 공제 0 | otherIncomeLimitMet=False, basicDeduction=0, separateTaxBase=5000000, separateTotalTax=770000, combinedTotalTax=825000 | 공제 0 → 과표 500만×14%=700,000+70,000=770,000. 종합: 3,000만+500만=3,500만 → 증분 750,000+75,000=825,000 → 분리과세 55,000 유리 |
| 본 | TC13 | 총수입금액 정확히 2,000만·등록임대 — 필요경비 60%·공제 400만 | expenseAmount=12000000, basicDeduction=4000000, separateTaxBase=4000000, separateTotalTax=616000, combinedTotalTax=528000 | 필요경비 1,200만·공제 400만 → 과표 400만×14%=560,000+56,000=616,000. 종합: 소득 800만×6%=480,000+48,000=528,000 → 종합과세 유리 |
| 본 | TC14 | 월세 19,999,999·미등록 — 원 단위 버림 확인 | expenseAmount=9999999, separateTaxBase=8000000, separateIncomeTax=1120000, separateLocalTax=112000, separateTotalTax=1232000 | 필요경비 floor(19,999,999×50%)=9,999,999 → 과표 800만(19,999,999−9,999,999−200만) → 14%=1,120,000, 지방세 112,000 → 1,232,000 |
| 본 | TC15 | 음수·문자 입력 — 0으로 보정 | grossRentalIncome=0, isRegistered=False, otherIncome=0, otherTaxBase=0, expenseRatePct=50 | 음수·NaN → 0, 'maybe' → 미등록 → 모든 세액 0 |
| 보충 | SC1 | 다른 종합소득금액 2,100만(공제 0)·다른 과세표준 0 — 입력 분리 확인 | otherIncomeLimitMet=False, basicDeduction=0, separateTaxBase=6000000, separateTotalTax=924000, combinedTotalTax=396000 | 다른 소득금액 2,100만 > 2,000만 → 공제 0 → 과표 600만×14%=840,000+84,000=924,000. 다른 과세표준 0 이면 종합 6% 360,000+36,000=396,000 → 종합과세 유리 |
| 보충 | SC2 | 월세 1,800만·미등록·다른 과세표준 1,000만 — 세액 차이 11,000 | basicDeduction=2000000, separateTotalTax=1078000, combinedTaxBase=19000000, combinedTotalTax=1089000, recommended=separate | 분리 1,078,000 vs 종합(1,000만+900만=1,900만 → 증분 990,000+99,000=1,089,000) → 분리과세 11,000 유리 |
| 보충 | SC3 | 등록임대 ' YES '·다른 소득 2,000만 정확히 — 공제 400만 | isRegistered=True, expenseRatePct=60, otherIncomeLimitMet=True, basicDeduction=4000000, separateTaxBase=4000000 | ' YES ' → true. 필요경비 60%=1,200만, 공제 400만 → 과표 400만×14%=560,000+56,000=616,000 |
| 보충 | SC4 | 월세 1,800만·등록임대·다른 과세표준 1억 — 고소득자는 분리과세 유리 | separateTotalTax=1108800, combinedTaxBase=107200000, combinedIncomeTax=2520000, combinedTotalTax=2772000, recommended=separate | 다른 소득금액 8,000만 > 2,000만 → 공제 0 → 과표 720만×14%=1,008,000+100,800=1,108,800. 종합: 1억+720만=1억 720만 → 증분 2,520,000+252,000=2,772,000 → 분리과세 유리(1,663,200) |
| 보충 | SC5 | 총수입금액 2,000만 1원·등록임대 — 2,000만 초과면 등록 여부와 무관하게 종합과세 | separateEligible=False, separateTotalTax=0, rentalBusinessIncome=8000001, combinedTaxBase=8000001, combinedTotalTax=528000 | 등록 여부는 분리과세 선택 가능 여부를 바꾸지 않음(§14③7 총수입금액 기준). 필요경비 60%=1,200만 → 소득금액 800만 1원 → 6% 480,000+48,000=528,000 |

### 핵심 요약 비교표

**월세 1,800만 원·다른 소득 없음 — 미등록·등록임대, 분리과세·종합과세 비교 (2027년)**

| 구분 | 미등록·분리과세 | 등록임대·분리과세 | 종합과세 (미등록) |
|---|---|---|---|
| 필요경비 | 50% → 900만 원 | 60% → 1,080만 원 | 50% → 900만 원 |
| 추가 공제 | 200만 원 | 400만 원 | 없음 |
| 과세표준 | 700만 원 | 320만 원 | 900만 원 |
| 소득세 | 98만 원 | 44만 8,000원 | 54만 원 |
| 지방소득세 포함 | 107만 8,000원 | 49만 2,800원 | 59만 4,000원 |

### 체크리스트

1. 총수입금액(월세+간주임대료)이 연 2,000만 원을 넘으면 분리과세를 고를 수 없고 종합과세로 신고해야 합니다.
2. 등록임대주택은 필요경비 60%·공제 400만 원으로 유리하지만 등록 요건과 의무임대기간을 지켜야 합니다.
3. 3주택 이상이거나 기준시가 12억 원 초과 2주택이면 보증금 간주임대료가 총수입금액에 포함됩니다.

### FAQ

- **Q. 2,000만 원 이하면 무조건 분리과세가 유리한가요?**
  A. 아니요. 다른 소득이 적으면 6% 구간 종합과세가 더 낮을 수 있습니다. 이 계산기처럼 두 세액을 나란히 계산해 낮은 쪽을 고르세요.
- **Q. 등록임대주택과 미등록은 무엇이 다른가요?**
  A. 등록임대주택은 필요경비 60%, 추가 공제 400만 원이 적용되고 미등록은 50%, 200만 원입니다. 등록임대주택은 지자체 임대사업자등록과 세무서 사업자등록, 임대료 증가율 5% 이하 요건을 갖춰야 합니다.
- **Q. 2,000만 원을 조금 넘으면 어떻게 되나요?**
  A. 총수입금액이 2,000만 원을 초과하면 분리과세를 선택할 수 없고 다른 소득과 합산해 6~45% 종합세율로 신고합니다. 부부 합산이 아니라 사람별 수입금액으로 판단합니다.
- **Q. 추가 공제 200만·400만 원은 누구나 받나요?**
  A. 분리과세 주택임대소득을 제외한 다른 종합소득금액이 2,000만 원 이하일 때만 받습니다. 이를 넘으면 필요경비만 빼고 세금을 계산합니다.
- **Q. 종합과세로 신고하면 세금이 얼마인가요?**
  A. 임대 소득금액을 다른 종합소득과 합산한 과세표준에 6~45% 누진세율을 적용합니다. 이 계산기의 종합과세 비교는 같은 필요경비율(50%·60%)을 가정하고 다른 종합소득 과세표준에 합산했을 때 늘어나는 세액을 보여 줍니다.

### 주의 문구

- 이 계산기는 주택임대소득만 계산합니다. 상가·토지 임대, 사업용 부동산, 국외 부동산은 다릅니다.
- 1주택(기준시가 12억 원 이하)의 월세처럼 과세대상이 아닌 주택임대소득은 입력하지 마세요.
- 종합과세 비교는 다른 종합소득의 소득공제·세액공제와 실제 필요경비(장부·기준·단순경비율)를 반영하지 않은 참고값입니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG (1200:630 (1.91:1)), 안전 여백 64px
- 강조 수치: `separateTotalTax` — 분리과세 합계 (지방소득세 포함)
- 표시 항목: 분리과세 합계 (지방세 포함)(separateTotalTax), 분리과세 과세표준(separateTaxBase), 필요경비율(expenseRatePct), 종합과세 비교(combinedTotalTax), 절세 차이(savingAmount)
- 하단 각주: 비공식 참고용 추정치 · 2027.1.1. 시행 소득세법·지방세법 기준 (기준일 2027-01-02) / dpick.net/calc/rental-income-tax · 디픽넷
- 파일명 패턴: `dpick-rental-income-tax-{separateTotalTax}.png`
- 공유 문구: 연 월세 {grossRentalIncome}원 → 분리과세 {separateTotalTax}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/rent-conversion` 전월세 전환율 계산기 — 보증금을 월세로 바꿀 때 월세 수입과 간주임대료가 달라집니다
- `/calc/housing-score` 청약 가점 계산기 — 주택 수와 무주택 기간은 청약 가점에도 영향을 줍니다
- `/calc/living-cost` 한 달 생활비 계산기 — 월세 수입과 주거비를 함께 점검
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 근로소득이 있는 집주인은 연말정산과 5월 합산 신고를 함께 확인
- `/calc/salary` 연봉 실수령액 계산기 — 근로소득금액을 파악해 다른 종합소득금액 입력에 활용

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `RIT-LAW-14` | 법제처 국가법령정보센터 | 소득세법 제14조(과세표준의 계산 — 분리과세 주택임대소득) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001400&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 10330 |
| `RIT-LAW-64-2` | 법제처 국가법령정보센터 | 소득세법 제64조의2(주택임대소득에 대한 세액 계산의 특례) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=006402&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 8147 |
| `RIT-DECREE-122-2` | 법제처 국가법령정보센터 | 소득세법 시행령 제122조의2(분리과세 주택임대소득에 대한 사업소득금액 등 계산의 특례) | 시행 2027. 1. 1. [대통령령 제37050호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=012202&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 11991 |
| `RIT-LAW-25` | 법제처 국가법령정보센터 | 소득세법 제25조(총수입금액 계산의 특례 — 간주임대료) | 시행 2027. 1. 1. [법률 제22151호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=002500&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 | 200 | 6318 |
| `RIT-LOCAL-92` | 법제처 국가법령정보센터 | 지방세법 제92조(세율 — 종합소득 개인지방소득세) | 시행 2027. 1. 1. [법률 제22177호] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=009200&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 | 200 | 5863 |
| `RIT-NTS-METHOD` | 국세청 | 국세청 — 주택임대 소득세 신고방법 (계산 구조) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7684&mi=2252 | 200 | 224084 |
| `RIT-NTS-GUIDE` | 국세청 | 국세청 — 주택임대소득 신고안내 (종합·분리과세 선택 사례) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7686&mi=2250 | 200 | 223931 |
| `RIT-NTS-SEP` | 국세청 | 국세청 — 선택적 분리과세 (가산세·신고 안내) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7679&mi=2228 | 200 | 207425 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 주택임대소득 과세대상 1주택 기준시가 12억 원 상향(§12②나목)** — 2026.12.22. 소득세법 개정 — 2027.1.1. 시행 (영향: 안내 문구, 후속: 과세대상 주택 판정 안내 갱신)
- **소형주택(전용 40㎡ 이하·기준시가 2억 원 이하) 주택 수 제외 특례 2029.12.31.까지 연장(§25①)** — 2026.12.22. 개정 확인 (영향: 간주임대료 안내, 후속: 2029년 이후 재확인)
- **종합과세 비교의 필요경비 가정(50%·60%)** — 종합과세 실제 필요경비는 장부 또는 기준·단순경비율 (영향: F6, 후속: 필요경비율 직접 입력 확장 시 정확도 개선)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=76, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 26종 + 스테이징 16종 → 반영 시 29종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. transfer-tax는 다주택 중과 완화(§104⑧) 대통령령 공포 후 보유기간 기준을 확인하고, 2028년 장기거주·장기보유 소득공제 전환 시 계산식 교체 예정
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 휴대전화 0 · 주민번호 0
- 최종 검사 시각: 2027-01-02 13:06 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack5-20270102.json`
- `data/dpick-calc-omni-pack5-20270102.md`

