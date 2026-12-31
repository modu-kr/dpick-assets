# 🧮 Omni형 신규 고의도 계산기 1차 팩(3종) — 2026-12-31 스테이징

- **packId**: `dpick-calc-omni-pack1-20261231` · **version**: `2026-12-31.1`
- **generatedAtKst**: 2026-12-31 18:53 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **근거**: `handoffs/🧮-omni형-신규-고의도-계산기-1차-3종-스테이징/plan.md`
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무·건강 계산기 확장)
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자 이상(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 4~5개, 1차 공식 출처, 금지어 0건
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2026-12-31 18:41~18:46 KST
- 한국어 계산기 **26종**: deposit, minwage, salary, averaging, compound, loan, acqtax, isa, card, severance, pension-credit, unemployment, cartax, esim-data, parental-leave, electricity, year-end-refund, gift-tax, housing-score, annual-leave, dday, customs-duty, rent-conversion, medical-bill, living-cost, unit-price
- 영문 계산기 **41종** (sitemap /en/calc/*)
- 기존 신규 계산기 스펙 4종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `eitc` | 근로장려금·자녀장려금 계산기 | `/calc/eitc` | 라이브·기존 스펙 중복 0 · 공식 산정표/법령 고정 수식 · 검색 수요 확인 |
| 2 | `inheritance-tax` | 상속세 계산기 | `/calc/inheritance-tax` | 라이브·기존 스펙 중복 0 · 공식 산정표/법령 고정 수식 · 검색 수요 확인 |
| 3 | `brokerage-fee` | 부동산 중개보수 계산기 | `/calc/brokerage-fee` | 라이브·기존 스펙 중복 0 · 공식 산정표/법령 고정 수식 · 검색 수요 확인 |

### 제외·보류 후보

| 후보 | 결정 | 사유 |
|---|---|---|
| 주택청약 가점 계산기 | 제외 | 라이브 /calc/housing-score(HTTP 200) 이미 보유 — 중복 |
| 전월세 전환율·월세 환산 계산기 | 제외 | 라이브 /calc/rent-conversion 이미 보유 — 중복 |
| 연말정산 카드 소득공제 계산기 | 제외 | 라이브 /calc/card 이미 보유 — 중복 |
| 연금저축·IRP 세액공제 계산기 | 제외 | 라이브 /calc/pension-credit 이미 보유 — 중복 |
| 증여세 계산기 | 제외 | 라이브 /calc/gift-tax 이미 보유 — 중복(상속세는 별도 사건·별도 공제·별도 과세표준으로 중복 아님) |
| 퇴직금·퇴직소득세 계산기 | 제외 | 라이브 /calc/severance 이미 보유 — 중복 |
| 월세 세액공제 단독 계산기 | 제외 | 라이브 /calc/year-end-refund가 월세·연금저축·기부금·자녀·출산·혼인 세액공제를 이미 계산(페이지 설명 "월세·연금저축 세액공제") — 의도 중복으로 제외 |
| 연말정산 환급액 계산기 | 제외 | 라이브 /calc/year-end-refund 이미 보유 — 중복 |
| 양도소득세(주택) 계산기 | 보류 | 검색 수요는 크지만 2026.12.2. 소득세법 개정(장기보유특별공제→장기거주 소득공제 전환, 2027 시행)으로 산식이 바뀌는 중 — 1차 팩(안정 고정 수식)에서 제외, 2027 시행령 확정 후 2차 팩 후보 |
| 대출 중도상환수수료 계산기 | 제외 | batch2 스펙(prepayment-fee)으로 이미 작성됨 — 중복 |
| 프리랜서 3.3% 종합소득세 환급 계산기 | 제외 | batch2 스펙(freelance-tax)으로 이미 작성됨 — 중복 |
| 4대보험 사업주·근로자 부담금 계산기 | 제외 | batch2 스펙(social-insurance)으로 이미 작성됨 — 중복 |
| 적금 중도해지 이자 계산기 | 제외 | 2026-12-30 스펙(savings-early-withdrawal, a277ee33)으로 이미 스테이징 — 중복 |
| 재산세 계산기 | 보류 | 공정시장가액비율·특례세율이 연도별로 바뀌어 연 1회 갱신 부담 — 2차 팩 후보 |
| DSR 계산기 | 보류 | 스트레스 DSR 가산금리·지역별 적용이 금융위 정책으로 수시 변경 — 고정 수식 안정성 낮음 |

중복 0건 근거: 선정 3종의 id(eitc·inheritance-tax·brokerage-fee)와 slug(/calc/eitc·/calc/inheritance-tax·/calc/brokerage-fee)가 라이브 26종 한국어 목록·41종 영문 목록·기존 스펙 4종 어디에도 없음(대소문자 무시 완전 일치 0건).

## 2. 검산·출처 요약

- **테스트**: 37개(본 22 + 보충 15) · 통과 **37/37** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0**
- **출처**: 27개 전량 HTTP 200 (2026-12-31 18:52 KST)
- **금지어·PII**: 금지어 0건 · PII 0건

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `eitc` | 1598 | 17 | 5 | 3 | 1 | 12/12 | 13/13 |
| `inheritance-tax` | 1442 | 16 | 5 | 3 | 1 | 11/11 | 9/9 |
| `brokerage-fee` | 1520 | 14 | 5 | 3 | 3 | 14/14 | 5/5 |

---

## 1) 근로장려금·자녀장려금 계산기 — 단독·홑벌이·맞벌이 지급액 계산 (`eitc`)

- **라우트**: `/calc/eitc` · 영문 `/en/calc/eitc` · 해시 `#calc-eitc`
- **seoTitle**: 근로장려금 계산기 2026 — 단독 165만·홑벌이 285만·맞벌이 330만 지급액·감액 판정 | 디픽넷
- **seoDescription**: 2025년 귀속(2026년 신청) 근로장려금·자녀장려금 산정표(조특법 시행령 별표 11·11의2)로 예상 지급액을 계산합니다. 재산 1.7억~2.4억 50% 감액, 기한 후 신청 95%, 최소 3만 원 규정까지 반영.
- **oneLiner**: 가구 유형과 연간 총급여액·재산·부양자녀 수를 넣으면 조세특례제한법 시행령 별표 11·별표 11의2 산정표로 근로장려금과 자녀장려금 예상 지급액, 재산 감액(50%), 기한 후 감액(95%), 최소 지급 보정을 계산합니다.
- **본문 글자(공백 제외)**: 1598자 (with spaces 2020) · 문단 17 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `household` | 가구 유형 | segment | - | single | -~- | 단독=배우자·18세 미만 부양자녀·70세 이상 직계존속 모두 없음. 홑벌이=배우자 총급여 300만 원 미만이거나 배우자 없이 부양자녀·직계존속 있음. 맞벌이=부부 각각 총급여액 등 300만 원 이상. |
| `income` | 연간 총급여액 등 (부부 합산) | text | 원 | 15000000 | 0~100000000 | 근로소득(총급여) + 사업소득(총수입금액×업종별 조정률) + 종교인소득. 산정표에 들어가는 금액입니다. |
| `otherIncome` | 이자·배당·연금·기타소득 (연간 합계) | text | 원 | 0 | 0~100000000 | 소득요건(총소득) 판정에만 더해집니다. 지급액 산정표에는 들어가지 않습니다. |
| `propertyValue` | 가구원 재산 합계액 (6월 1일 기준) | text | 원 | 50000000 | 0~5000000000 | 주택·토지·건물 시가표준액, 자동차, 전세금(실제 전세금과 간주전세금 55% 중 작은 금액), 예금·주식·회원권 합계. 부채는 차감하지 않습니다. |
| `children` | 부양자녀 수 (18세 미만) | text | 명 | 0 | 0~5 | 자녀장려금은 자녀 1명당 금액이므로 자녀 수를 곱합니다. 연간 소득금액 100만 원 이하인 부양자녀만 셉니다. |
| `childTaxCredit` | 연말정산 자녀세액공제 받은 금액 | text | 원 | 0 | 0~5000000 | 자녀세액공제와 자녀장려금은 중복 적용할 수 없어, 받은 공제액을 자녀장려금에서 뺍니다. 받지 않았으면 0. |
| `late` | 신청 시기 | toggle | - | False | -~- | 정기 신청(5월 1일~6월 1일)을 놓치고 6월 2일~12월 1일에 신청하면 산정액의 95%만 지급합니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_total_income` | totalIncome = income + otherIncome | 소득요건(총소득) 판정 전용. 산정표는 income(총급여액 등)만 사용(조특법 §100의3①2호·§100의5). |
| `F2_income_gate` | incomeOk = (totalIncome < LIMIT[household])  — 단독 22,000,000 / 홑벌이 32,000,000 / 맞벌이 44,000,000 | 미충족이면 근로장려금 0. |
| `F3_property_gate` | propertyStatus = 'ineligible' if propertyValue ≥ 240,000,000 else ('reduced50' if propertyValue ≥ 170,000,000 else 'ok') | ineligible이면 근로·자녀장려금 모두 0(§100의3①4호). |
| `F4_table_lookup` | eitcRaw = row(별표 11, lo ≤ income < hi)[household]  (없으면 0) | 447구간 표를 그대로 적재. 표 구간은 '이상 ~ 미만'. |
| `F5_property_reduce` | eitc1 = floor(eitcRaw / 2) if propertyStatus='reduced50' else eitcRaw | §100의5④ 100분의 50. |
| `F6_late_reduce` | eitc2 = floor(eitc1 × 95 / 100) if late else eitc1 | §100의7② 기한 후 신청 100분의 95. |
| `F7_band` | band = 'increase' if income < increaseEnd else ('flat' if income < flatEnd else 'decrease')  — increaseEnd/flatEnd: 단독 4,000,000/9,000,000 · 홑벌이 7,000,000/14,000,000 · 맞벌이 8,000,000/17,000,000 | 최소지급 보정(§100의7③)의 가목·다목 판정에 사용. |
| `F8_eitc_floor` | eitc = 0 if eitc2 < 15,000; = 100,000 if band='increase' and eitc2 < 100,000; = 30,000 if band='decrease' and eitc2 < 30,000; else eitc2 | §100의7③ — 감액분(§100의5④·§100의7②)을 포함한 금액 기준. |
| `F9_ctc_lookup` | ctcPerChild = row(별표 11의2, lo ≤ income < hi)[household]  (단독은 해당 없음 → 0); ctcGross = ctcPerChild × children | §100의29②·시행령 별표 11의2. 자녀 1명당 금액이므로 자녀 수를 곱함. |
| `F10_ctc_reduce` | ctc1 = floor(ctcGross × 50 / 100) if reduced50 else ctcGross; ctc2 = floor(ctc1 × 95 / 100) if late else ctc1 | §100의31①이 §100의5④·§100의7②를 준용. |
| `F11_ctc_credit_floor` | a = ctc2 − childTaxCredit; ctc = 0 if a ≤ 0; = 30,000 if a < 30,000; else a | §100의30②(자녀세액공제 중복 불가) + §100의31②(3만 원 최소지급, 0·음수 제외). |
| `F12_total` | total = eitc + ctc | 최종 예상 지급액. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 단독가구, 총급여 1,000만 원 | eitcRaw=1524000, eitcAfterProperty=1524000, eitcAfterLate=1524000, eitc=1524000, ctc=0 | 별표 11 단독 1,000만~1,010만 원 = 1,524,000원 |
| 본 | TC2 | 홑벌이·자녀 1명, 총급여 1,500만 원·재산 2억 원(50% 감액) | eitcRaw=2692000, eitcAfterProperty=1346000, eitc=1346000, ctcPerChild=1000000, ctcGross=1000000 | 별표 11 홑벌이 1,500만~1,510만 원 2,692,000 → 50% 1,346,000 / 별표 11의2 1,000,000 → 50% 500,000 |
| 본 | TC3 | 맞벌이·자녀 2명, 총급여 3,000만 원 | eitcRaw=1712000, eitc=1712000, ctcPerChild=945000, ctcGross=1890000, ctc=1890000 | 별표 11 맞벌이 3,000만~3,010만 원 1,712,000 / 별표 11의2 맞벌이 945,000×2 |
| 본 | TC4 | 맞벌이·자녀 2명, 총급여 3,000만 원·기한 후 신청(95%) | eitcAfterLate=1626400, eitc=1626400, ctcAfterLate=1795500, ctc=1795500, total=3421900 | §100의7②·§100의31① 95% 감액: 1,712,000×95%=1,626,400 / 1,890,000×95%=1,795,500 |
| 본 | TC5 | 단독가구, 총급여 2,185만 원 — 점감구간 최소지급 3만 원 보정 | eitcRaw=26000, eitc=30000, ctc=0, total=30000, band=decrease | 별표 11 단독 2,185만~2,188.19만 원 26,000 → §100의7③ 3만 원으로 결정 |
| 본 | TC6 | 홑벌이·자녀 1명·재산 2억 원 + 자녀세액공제 20만 원 차감 | ctcAfterProperty=500000, ctcAfterLate=500000, ctc=300000, eitc=1346000, total=1646000 | §100의30② 자녀세액공제 차감: 500,000−200,000=300,000 |
| 본 | TC7 | 홑벌이·자녀 1명, 총급여 1,500만 원·재산 1억 원(감액 없음) | eitcRaw=2692000, eitc=2692000, ctcPerChild=1000000, ctc=1000000, total=3692000 | 감액 없음: 2,692,000 + 1,000,000 |
| 보충 | SC1 | 단독 총급여 5만 원 — 점증구간 최소지급 10만 원 보정 | eitcRaw=29000, eitc=100000, band=increase | 별표 11 40,000~70,000 구간 29,000 → §100의7③ 점증구간 10만 원 |
| 보충 | SC2 | 단독 총급여 2,189만 원 — 산정표 끝(2,188.19만 원) 초과 | eitcRaw=0, eitc=0, total=0 | 별표 11 단독 표 끝 21,881,900 → 0 |
| 보충 | SC3 | 맞벌이 총급여 500만 원 — 맞벌이 표 시작(600만 원) 미만 | eitcRaw=0, eitc=0, total=0, incomeOk=True | 별표 11 맞벌이 6,000,000부터 시작 → 해당없음 |
| 보충 | SC4 | 단독 총급여 1,000만 원·재산 2억 4,000만 원 — 재산요건 초과 | eitc=0, ctc=0, total=0, propertyStatus=ineligible | §100의3①4호 2.4억 원 미만 → ineligible |
| 보충 | SC5 | 단독 총급여 3,000만 원 — 소득요건 초과 | eitc=0, total=0, incomeOk=False | 2,200만 원 미만 요건 미충족 → 0 |

### 핵심 요약 비교표

**가구 유형별 근로장려금 요약 (2025년 귀속·2026년 신청 기준)**

| 구분 | 단독 | 홑벌이 | 맞벌이 |
|---|---|---|---|
| 총소득 기준 | 2,200만 원 미만 | 3,200만 원 미만 | 4,400만 원 미만 |
| 최대 지급액 | 165만 원 | 285만 원 | 330만 원 |
| 점증 구간 | 400만 원 미만 | 700만 원 미만 | 800만 원 미만 |
| 평탄 구간 | 400만~900만 원 | 700만~1,400만 원 | 800만~1,700만 원 |
| 자녀장려금 | 해당 없음 | 자녀 1명당 최대 100만 원 | 자녀 1명당 최대 100만 원 |

### 체크리스트

1. 총소득이 가구 유형별 기준금액(2,200·3,200·4,400만 원) 아래인지 확인했습니다.
2. 6월 1일 기준 가구원 재산이 1억 7천만 원을 넘거나 2억 4천만 원에 가까운지 따져봤습니다.
3. 정기 신청 기간을 놓쳤다면 기한 후 신청은 5% 감액된다는 점을 계산에 넣었습니다.

### FAQ

- **Q. 근로장려금은 얼마까지 받을 수 있나요?**
  A. 2025년 귀속 기준으로 단독 165만 원, 홑벌이 285만 원, 맞벌이 330만 원이 최대입니다. 자녀가 있으면 자녀장려금으로 자녀 1명당 최대 100만 원이 더해집니다.
- **Q. 재산이 조금 많으면 아예 못 받나요?**
  A. 2억 4천만 원 미만이면 대상입니다. 다만 1억 7천만 원 이상이면 산정액의 50%만 지급합니다. 부채는 빼지 않고 부동산·자동차·전세금·예금·주식을 모두 더합니다.
- **Q. 기한 후 신청하면 얼마나 줄어드나요?**
  A. 산정액의 95%만 지급합니다. 재산 감액까지 끝난 금액에서 5%가 빠진다고 보면 되고, 그 뒤에도 최소 지급 보정은 그대로 적용됩니다.
- **Q. 자녀가 여러 명이면 자녀장려금도 곱해지나요?**
  A. 네. 산정표 금액은 자녀 1명당 금액이므로 부양자녀 수를 곱합니다. 연말정산에서 자녀세액공제를 받으면 그 금액만큼 차감합니다.
- **Q. 산정표 금액과 산식으로 계산한 금액이 다른데 어느 쪽이 맞나요?**
  A. 조특법 제100조의5 제5항에 따라 실제 지급액은 시행령 별표 11 산정표로 정합니다. 이 계산기도 산정표를 그대로 옮겨 계산합니다.

### 주의 문구

- 이 결과는 2025년 귀속(2026년 신청) 기준 산정표로 계산한 참고용 추정치입니다. 실제 지급액은 국세청 심사(금융재산·소득 확인) 결과에 따라 달라지거나 지급 제외될 수 있습니다.
- 2027년 귀속부터는 총소득기준금액(단독 2,600만·홑벌이 3,700만·맞벌이 5,200만 원)과 최대 지급액(180만·310만·360만 원)이 오르는 개정이 의결됐지만, 시행령 산정표는 아직 공표되지 않았습니다.
- 재산은 6월 1일 기준 가구원 전체 합계이며 부채를 차감하지 않습니다. 주택은 시가표준액, 전세금은 실제 전세금과 간주전세금(기준시가 55%) 중 작은 금액으로 평가합니다.
- 전문직 사업자, 다른 거주자의 부양자녀, 국적 요건, 상용근로자 월평균 근로소득 500만 원 이상 등은 신청할 수 없습니다.
- 반기 신청(상반기분 35%)의 분할 지급·정산, 지급일, 환수 규정은 이 계산기가 다루지 않습니다.

### 관련 계산기 링크

- `/calc/salary` 연봉 실수령액 계산기 — 총급여(비과세 제외)를 입력값으로 옮겨 오는 출발점
- `/calc/year-end-refund` 연말정산 환급액 계산기 — 자녀세액공제를 받았는지·얼마인지 확인해 childTaxCredit에 반영
- `/calc/unemployment` 2027 실업급여 모의계산기 — 실직·소득 감소 상황에서의 현금흐름 비교
- `/calc/minwage` 최저시급·주휴수당 계산기 — 2027년 최저임금 10,700원 기준 총급여 가늠
- `/calc/parental-leave` 육아휴직 급여·6+6 계산기 — 휴직 중 급여와 함께 저소득 구간 판단
- `/calc/living-cost` 한 달 생활비 계산기 — 지급액을 월 생활비에 어떻게 배분할지
- `/calc/card` 연말정산 카드 공제 계산기 — 연말정산 시즌 같은 방문 세션 내부 연결

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `EITC-LAW-100-3` | 법제처 국가법령정보센터 | 조세특례제한법 제100조의3(근로장려금의 신청자격) | 시행 2026. 9. 18. [법률 제21467호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010003&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 11228 |
| `EITC-LAW-100-5` | 법제처 국가법령정보센터 | 조세특례제한법 제100조의5(근로장려금의 산정) | 시행 2026. 9. 18. [법률 제21467호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010005&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 7594 |
| `EITC-LAW-100-7` | 법제처 국가법령정보센터 | 조세특례제한법 제100조의7(근로장려금의 결정) | 시행 2026. 9. 18. [법률 제21467호] | https://law.go.kr/LSW/lsLinkProc.do?joNo=010007&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 7022 |
| `EITC-LAW-100-29` | 법제처 국가법령정보센터 | 조세특례제한법 제100조의29(자녀장려금의 산정) | 시행 2026. 9. 18. [법률 제21467호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=010029&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 5444 |
| `EITC-LAW-100-31` | 법제처 국가법령정보센터 | 조세특례제한법 제100조의31(자녀장려금 관련 사항의 준용 등) | 시행 2026. 9. 18. [법률 제21467호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=010031&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 | 200 | 5848 |
| `EITC-DECREE-100-6` | 법제처 국가법령정보센터 | 조세특례제한법 시행령 제100조의6(근로장려금 산정 등) | 시행 2026. 12. 3. [대통령령 제36902호] | https://www.law.go.kr/lsLinkProc.do?joNo=010006&lsClsCd=L&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95+%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 7187 |
| `EITC-DECREE-100-29` | 법제처 국가법령정보센터 | 조세특례제한법 시행령 제100조의29(자녀장려금의 산정 등) | 시행 2026. 12. 3. [대통령령 제36902호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=010029&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95+%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 4620 |
| `EITC-BYL-11` | 법제처 국가법령정보센터 | 조세특례제한법 시행령 [별표 11] 근로장려금 산정표(제100조의6제5항 관련) | 개정 2025. 2. 28. | https://www.law.go.kr/LSW/flDownload.do?bylClsCd=110201&flSeq=170016365 | 200 | 118428 |
| `EITC-BYL-11-2` | 법제처 국가법령정보센터 | 조세특례제한법 시행령 [별표 11의2] 자녀장려금 산정표(제100조의29제1항 관련) | 개정 2024. 2. 29. | https://www.law.go.kr/LSW/flDownload.do?flSeq=170016391 | 200 | 65766 |
| `EITC-NTS-GUIDE` | 국세청 | 국세청 — 근로·자녀장려금 (신청자격·재산요건·업종별 조정률) | 2026년 신청분 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7783&mi=2449 | 200 | 194629 |
| `EITC-NTS-PR-20260430` | 국세청 | 일하는 가구에 최대 330만 원 지원 … 정기분 근로·자녀장려금 6월 1일까지 신청하세요 (보도참고자료) | 2026. 4. 30. | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1350768 | 200 | 179701 |
| `EITC-NTS-LEAFLET-2026` | 국세청 | 2026년 근로·자녀장려금 제도안내 리플릿 | 2026. 4. 28. | https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2456&nttSn=1350718 | 200 | 190147 |
| `EITC-NABO-2026-187` | 국회예산정책처 | 국회예산정책처 나보포커스 제187호 — 2026년 개정세법 심의 결과 및 주요 내용 | 2026. 12. 8. | https://nabo.go.kr/board/file/down.do?fid=33319791 | 200 | 206841 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage(@id `https://dpick.net/calc/eitc#webapp`) — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=87, sampleEn 포함
- 통화·단위: 원(KRW), 비율은 %%

---

## 2) 상속세 계산기 — 배우자·자녀 공제와 세율로 예상 납부세액 계산 (`inheritance-tax`)

- **라우트**: `/calc/inheritance-tax` · 영문 `/en/calc/inheritance-tax` · 해시 `#calc-inheritance-tax`
- **seoTitle**: 상속세 계산기 2026 — 배우자 공제 5~30억·일괄공제 5억·세율 10~50% | 디픽넷
- **seoDescription**: 상속재산·채무·배우자·자녀 수로 상속세를 계산합니다. 기초공제 2억·일괄공제 5억·배우자 공제 5~30억·금융재산 공제·세율 10~50%·신고세액공제 3%까지 상증세법 그대로.
- **oneLiner**: 상속재산 시가·채무·배우자와 자녀 구성을 넣으면 기초·인적·일괄·배우자·금융재산 공제를 차례로 적용해 과세표준과 10~50% 누진세율의 상속세, 신고세액공제 3%까지 계산합니다.
- **본문 글자(공백 제외)**: 1442자 (with spaces 1830) · 문단 16 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `estate` | 총 상속재산가액 (시가) | text | 원 | 1000000000 | 0~10000000000 | 부동산·예금·주식 등 상속재산을 상속개시일 시가로 합친 금액. |
| `debt` | 채무·공과금·장례비용 합계 | text | 원 | 0 | 0~10000000000 | 상속재산에서 차감합니다(과세가액 = 재산 − 채무 등, 음수는 0). |
| `spouse` | 배우자 생존 | toggle | - | True | -~- | 배우자가 있으면 최소 5억 원, 최대 30억 원의 배우자 상속공제가 적용됩니다. |
| `spouseReceived` | 배우자가 실제 상속받은 재산가액 | text | 원 | 0 | 0~10000000000 | 상속재산 분할 결과 배우자 몫. 0이거나 5억 원 미만이어도 5억 원은 공제됩니다. |
| `children` | 자녀 수 (직계비속) | text | 명 | 1 | 0~10 | 자녀 1명당 5,000만 원 공제 + 배우자 법정상속분 계산에 쓰입니다. |
| `minorYearsSum` | 미성년 자녀 19세까지 남은 연수 합계 | text | 년 | 0 | 0~50 | 미성년 자녀마다 19세까지 남은 연수(1년 미만은 1년)를 더한 값. 1년마다 1,000만 원 공제. |
| `elderly` | 65세 이상 상속인·동거가족 수 | text | 명 | 0 | 0~6 | 1명당 5,000만 원 공제(배우자 제외). |
| `financialAssets` | 금융재산 가액 | text | 원 | 0 | 0~10000000000 | 예금·주식·보험금 등. 순금융재산 기준으로 20%(최대 2억 원) 공제. |
| `financialDebt` | 금융채무 | text | 원 | 0 | 0~10000000000 | 금융재산에서 차감해 순금융재산을 구합니다. |
| `appraisalFee` | 감정평가수수료 | text | 원 | 0 | 0~1000000000 | 상속재산 평가에 실제로 든 감정평가수수료(과세표준에서 별도 차감). |
| `filed` | 기한 내 신고 | toggle | - | True | -~- | 상속개시일이 속한 달의 말일부터 6개월 안에 신고하면 산출세액의 3%를 공제합니다. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_taxable_estate` | taxableEstate = max(0, estate − debt) | 상속세 과세가액(§13·§14) 단순 모델. 사전증여 합산은 제외. |
| `F2_personal` | personal = children×50,000,000 + minorYearsSum×10,000,000 + elderly×50,000,000; basePlusPersonal = 200,000,000 + personal | §20①: 자녀 5,000만 원, 미성년 1,000만 원×19세까지 연수, 65세 이상 5,000만 원. |
| `F3_basic` | spouseSole = spouse and children=0 and elderly=0; basic = basePlusPersonal if spouseSole else max(basePlusPersonal, 500,000,000) | §21①: 기초+인적 합계와 5억 원 중 큰 금액. §21②: 배우자 단독 상속은 합계만. |
| `F4_legal_share` | legalShare = 3 / (3 + 2×children) if children>0 else 1 | 민법 §1009 (배우자 1.5 : 자녀 1) → 자녀 1명 0.6, 2명 3/7, 3명 1/3. |
| `F5_spouse_cap` | cap = clamp(floor(legalShare × taxableEstate), 500,000,000, 3,000,000,000) | §19①1호 한도금액 (A−B+C)×D−E 에서 사전증여 항목 E=0, B=0 단순화. |
| `F6_spouse_ded` | spouseDed = 500,000,000 if spouseReceived < 500,000,000 else min(spouseReceived, cap) | §19①·§19④: 실제 상속액 5억 미만·0이면 5억 원. |
| `F7_financial` | netFin = max(0, financialAssets − financialDebt); finDed = 0 if netFin=0; = netFin if netFin ≤ 20,000,000; else min(200,000,000, max(20,000,000, floor(netFin×0.2))) | §22: 2천만 원 초과 시 20%(최소 2천만)·2억 원 한도. |
| `F8_deductions` | deductionsTotal = min(basic + spouseDed + finDed + appraisalFee, taxableEstate) | §24 공제 한도(과세가액) + §25①2호 감정평가수수료. |
| `F9_tax_base` | taxBase = max(0, taxableEstate − deductionsTotal); if taxBase < 500,000 → 세액 0 | §25①·§25② 과세최저한 50만 원. |
| `F10_tax` | tax = floor(taxBase × rate) − progressive, 구간: ≤1억 10%/0 · ≤5억 20%/1,000만 · ≤10억 30%/6,000만 · ≤30억 40%/1억6,000만 · >30억 50%/4억6,000만 | §26·국세청 세율표. |
| `F11_filing_credit` | filingCredit = floor(tax × 3 / 100) if filed else 0 | §69① 신고세액공제 3%. |
| `F12_payable` | payable = max(0, tax − filingCredit); effectiveRatePct = round(payable / estate × 100, 3) | 납부할 세액(자진납부 전 참고값). |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 배우자+자녀 1명, 상속재산 15억 원(배우자 9억 원 상속) | taxableEstate=1500000000, basicDeduction=500000000, personalDeduction=50000000, spouseCap=900000000, spouseDeduction=900000000 | 국세청 상속·증여 세금상식 예시(15억 원 주택, 배우자+자녀1, 배우자 상속 시 공제 14억 원)와 일치 |
| 본 | TC2 | 자녀 2명(성년), 상속재산 10억 원 — 일괄공제 5억 | deductionsTotal=500000000, taxBase=500000000, computedTax=90000000, filingCredit=2700000, payable=87300000 | 일괄공제 5억 → 과표 5억 → 5억×20%−1,000만=9,000만 → 신고세액공제 3% 270만 |
| 본 | TC3 | 자녀 3명(성년1, 미성년 연수 합 17년), 상속재산 12억 원 — 기초+인적 5.2억 | personalDeduction=320000000, basicDeduction=520000000, deductionsTotal=520000000, taxBase=680000000, computedTax=144000000 | 2억+1.5억+1.7억=5.2억 > 5억 → 과표 6.8억 → 6.8억×30%−6,000만=1.44억 |
| 본 | TC4 | 배우자+자녀 2명, 30억 원·배우자 10억 원·금융재산 6억 원 | spouseCap=1285714285, spouseDeduction=1000000000, financialDeduction=120000000, deductionsTotal=1620000000, taxBase=1380000000 | 법정상속분 3/7=0.4286 → 한도 12.857억, 실제 10억 / 금융재산 6억×20%=1.2억 |
| 본 | TC5 | 배우자 단독 상속, 상속재산 10억 원 | spouseSole=True, basicDeduction=200000000, spouseCap=1000000000, spouseDeduction=1000000000, deductionsTotal=1000000000 | §21② 일괄공제 배제 → 기본 2억 + 배우자 한도 10억 = 12억 → §24 한도 10억 → 과표 0 |
| 보충 | SC1 | 자녀 2명·10억 원, 기한 내 신고 안 함 | computedTax=90000000, filingCredit=0, payable=90000000 | §69① 신고세액공제 미적용 |
| 보충 | SC2 | 자녀 없음, 상속재산 5억 40만 원 — 과세표준 40만 원 < 50만 원 | deductionsTotal=500000000, taxBase=0, computedTax=0, payable=0 | §25② 과세최저한 50만 원 |
| 보충 | SC3 | 배우자+자녀 1명, 15억 원·채무 5억 원·배우자 4억 원 상속 | taxableEstate=1000000000, spouseCap=600000000, spouseDeduction=500000000, deductionsTotal=1000000000, taxBase=0 | 과세가액 10억, §19④ 5억 최소 공제 |
| 보충 | SC4 | 금융재산 1억 5,000만 원(20%=3,000만 원) | netFinancial=150000000, financialDeduction=30000000 | §22 순금융재산 2천만 원 초과 → 20% |
| 보충 | SC5 | 금융재산 15억 원(20%=3억 → 한도 2억 원) | netFinancial=1500000000, financialDeduction=200000000 | §22 2억 원 한도 |
| 보충 | SC6 | 배우자+자녀 1명+65세 이상 1명, 16억 원·배우자 6억 원 | personalDeduction=100000000, basicDeduction=500000000, spouseCap=960000000, spouseDeduction=600000000, deductionsTotal=1100000000 | 65세 이상 5,000만 원 공제 + 배우자 6억 |

### 핵심 요약 비교표

**상속세 과세표준 구간별 세율과 누진공제**

| 과세표준 | 세율 | 누진공제 |
|---|---|---|
| 1억 원 이하 | 10% | 없음 |
| 1억 초과 5억 원 이하 | 20% | 1,000만 원 |
| 5억 초과 10억 원 이하 | 30% | 6,000만 원 |
| 10억 초과 30억 원 이하 | 40% | 1억 6,000만 원 |
| 30억 원 초과 | 50% | 4억 6,000만 원 |

### 체크리스트

1. 상속재산 시가에서 채무·공과금·장례비를 뺀 과세가액을 먼저 적었습니다.
2. 배우자와 자녀 수, 미성년 자녀의 남은 연수를 넣어 일괄공제 5억 원과 배우자 공제 한도를 확인했습니다.
3. 기한 내 신고 여부에 따라 신고세액공제 3%가 붙는지 구분했습니다.

### FAQ

- **Q. 상속세가 나오지 않는 재산은 얼마인가요?**
  A. 배우자와 자녀가 있으면 최소 10억 원(일괄공제 5억 원+배우자 공제 5억 원), 배우자만 있으면 7억 원, 자녀만 있으면 5억 원까지는 세금이 나오지 않습니다. 다만 배우자 단독 상속은 일괄공제를 고를 수 없습니다.
- **Q. 배우자에게 재산을 많이 주면 세금이 줄어드나요?**
  A. 배우자 공제는 법정상속분을 한도로 최대 30억 원까지 늘어납니다. 다만 배우자 단독 상속이면 일괄공제 5억 원을 고를 수 없어 기본공제가 2억 원으로 줄어듭니다.
- **Q. 금융재산 공제는 얼마인가요?**
  A. 순금융재산이 2,000만 원 이하이면 전액, 2,000만 원을 넘으면 20%를 공제하고 최대 2억 원입니다.
- **Q. 기한 내에 신고하면 세액이 얼마나 줄어드나요?**
  A. 산출세액의 3%를 신고세액공제로 뺍니다. 상속세는 상속개시일이 속한 달의 말일부터 6개월 안에 신고해야 합니다.
- **Q. 사전 증여나 가업상속 공제도 계산되나요?**
  A. 이 계산기는 사전증여 합산, 증여세액공제, 가업·영농·동거주택 상속공제, 세대생략 할증은 다루지 않습니다. 해당되면 세무 전문가나 국세청 상담이 필요합니다.

### 주의 문구

- 이 결과는 2026년 기준 상속세 및 증여세법(시행 2026. 1. 2.)으로 계산한 참고용 추정치입니다. 실제 세액은 세무서 결정·재산 평가 결과에 따라 달라집니다.
- 사전증여 합산과 증여세액공제, 가업·영농·동거주택·재해손실 공제, 장애인 공제, 세대생략 할증, 연부연납·물납은 반영하지 않습니다.
- 자녀가 없고 65세 이상 직계존속이 있는 경우 배우자 법정상속분은 실제로 60%가 되므로 결과가 달라질 수 있습니다.
- 2027년 7월 1일 이후 상속개시분부터 가업상속공제 제도가 개편(경영기간 20년·공제한도 경영연수×20억 원)됩니다. 이 계산기는 가업상속공제를 다루지 않습니다.
- 과세표준 50만 원 미만이면 세금을 매기지 않습니다(과세최저한).

### 관련 계산기 링크

- `/calc/gift-tax` 증여세 계산기 — 사전증여 단계의 세금 — 같은 상증세법 세율표
- `/calc/acqtax` 주택 취득세 계산기 — 상속주택 취득 단계 세금
- `/calc/cartax` 자동차세 계산기 — 상속 자동차의 세금
- `/calc/housing-score` 주택청약 가점 계산기 — 무주택·세대 요건과 연계
- `/calc/loan` 대출 월 상환액 계산기 — 상속세 납부자금 대출 검토
- `/calc/deposit` 예·적금 이자 계산기 — 상속재산 중 금융재산 이자 정리

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `INH-LAW-18-21` | 법제처 국가법령정보센터 | 상속세 및 증여세법 제18조(기초공제)·제21조(일괄공제) | 시행 2026. 1. 2. [법률 제21065호] | https://www.law.go.kr/LSW/lsLinkProc.do?chrClsCd=010202&datClsCd=010102&gubun=admRul&joNo=001800000%5E002100000&lsNm=%EC%83%81%EC%86%8D%EC%84%B8+%EB%B0%8F+%EC%A6%9D%EC%97%AC%EC%84%B8%EB%B2%95&mode=10 | 200 | 5525 |
| `INH-LAW-19-22` | 법제처 국가법령정보센터 | 상속세 및 증여세법 제19조(배우자 상속공제)·제20조(그 밖의 인적공제)·제21조·제22조(금융재산 상속공제) | 시행 2026. 1. 2. [법률 제21065호] | https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1027435327 | 200 | 27354 |
| `INH-LAW-25` | 법제처 국가법령정보센터 | 상속세 및 증여세법 제25조(상속세의 과세표준 및 과세최저한) | 시행 2026. 1. 2. [법률 제21065호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=002500&lsNm=%EC%83%81%EC%86%8D%EC%84%B8%EB%B0%8F%EC%A6%9D%EC%97%AC%EC%84%B8%EB%B2%95&mode=11 | 200 | 5016 |
| `INH-LAW-26` | 법제처 국가법령정보센터 | 상속세 및 증여세법 제26조(상속세 세율) | 시행 2026. 1. 2. [법률 제21065호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=002600&lsClsCd=L&lsNm=%EC%83%81%EC%86%8D%EC%84%B8%EB%B0%8F%EC%A6%9D%EC%97%AC%EC%84%B8%EB%B2%95&mode=11 | 200 | 4663 |
| `INH-LAW-69` | 법제처 국가법령정보센터 | 상속세 및 증여세법 제69조(신고세액 공제) | 시행 2026. 1. 2. [법률 제21065호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=006900&lsNm=%EC%83%81%EC%86%8D%EC%84%B8%EB%B0%8F%EC%A6%9D%EC%97%AC%EC%84%B8%EB%B2%95&mode=11 | 200 | 5579 |
| `INH-NTS-FLOW` | 국세청 | 국세청 — 상속세 계산 흐름(과세가액·상속공제·세율·세대생략 할증·세액공제) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7720 | 200 | 163590 |
| `INH-NTS-RATE` | 국세청 | 국세청 — 상속세 세율표(과세표준·세율·누진공제) | 2026년 확인 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7957 | 200 | 154938 |
| `INH-NTS-BOOK` | 국세청 | 국세청 — 상속·증여 세금상식 | 2026년 확인 | https://www.nts.go.kr/comm/nttFileDownload.do?fileKey=4f287b9089ed975b51b1445287e90ab1 | 200 | 1828463 |
| `INH-NTS-QNA-SPOUSE` | 국세청 (call.nts.go.kr) | 국세청 상담 Q&A — 배우자 상속공제 | 2026년 확인 | https://call.nts.go.kr/call/qna/selectQnaInfo.do?ctgId=CTG11673&mi=2060 | 200 | 60195 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage(@id `https://dpick.net/calc/inheritance-tax#webapp`) — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=85, sampleEn 포함
- 통화·단위: 원(KRW), 비율은 %%

---

## 3) 부동산 중개보수 계산기 — 매매·전세·월세 상한요율(복비) 계산 (`brokerage-fee`)

- **라우트**: `/calc/brokerage-fee` · 영문 `/en/calc/brokerage-fee` · 해시 `#calc-brokerage-fee`
- **seoTitle**: 부동산 중개보수 계산기 2026 — 매매·전세·월세 상한요율·한도액·부가세 | 디픽넷
- **seoDescription**: 공인중개사법 시행규칙 별표 1·서울시 조례 상한요율로 주택 매매·전세·월세 중개보수 상한을 계산합니다. 월세 거래금액 환산(×100·×70), 한도액, 부가가치세 포함 금액까지.
- **oneLiner**: 거래 유형(매매·전세·월세)과 거래금액을 넣으면 공인중개사법 시행규칙 별표 1·서울시 조례 상한요율표로 상한 중개보수, 한도액 적용, 부가가치세 포함 금액, 협의 요율 금액을 계산합니다.
- **본문 글자(공백 제외)**: 1520자 (with spaces 1869) · 문단 14 · FAQ 5 · 체크리스트 3 · 표 3

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `dealType` | 거래 유형 | segment | - | sale | -~- | 매매·교환은 매매가, 전세는 보증금, 월세는 보증금과 월차임을 입력합니다. |
| `price` | 매매가 또는 전세 보증금 | text | 원 | 500000000 | 0~10000000000 | 매매·전세일 때 쓰는 거래금액. 월세일 때는 아래 보증금·월차임을 입력합니다. |
| `deposit` | 월세 보증금 | text | 원 | 10000000 | 0~5000000000 | 월세 계약의 보증금. |
| `monthlyRent` | 월차임 (월세) | text | 원 | 500000 | 0~100000000 | 월 단위 차임. 거래금액 = 보증금+월차임×100, 합계 5,000만 원 미만이면 ×70. |
| `agreedRatePct` | 협의 요율 (선택) | text | % | None | 0~1.0 | 비워두면 상한요율로 계산합니다. 상한요율보다 크게 넣으면 상한요율로 깎여 계산됩니다. |
| `includeVat` | 부가가치세 포함 금액 표시 | toggle | - | False | -~- | 법정 상한에는 부가가치세가 포함되지 않습니다(간이과세자 등은 다를 수 있음). |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_base_amount` | sale → base = price; jeonse → base = price; monthly → x = deposit + monthlyRent×100; base = (x < 50,000,000 ? deposit + monthlyRent×70 : x) | 시행규칙 §20⑤1호. 구간은 '이상 ~ 미만'. |
| `F2_bracket` | 표(매매 TRADE / 임대차 LEASE)에서 min ≤ base < max 인 행의 (ratePer1000, cap) 선택 | 별표 1 요율(1천분율). |
| `F3_upper` | raw = floor(base × ratePer1000 / 1000); upperFee = cap != null and raw > cap ? cap : raw | 한도액(25만·80만·20만·30만 원) 비교. |
| `F4_vat` | upperFeeWithVat = floor((upperFee × 11 + 5) / 10) | 부가가치세 10% 포함, 원 미만 반올림(0.5원 올림). |
| `F5_both_sides` | upperFeeBothSides = upperFee × 2 | 중개의뢰인 쌍방 각각 부담(시행규칙 §20①). |
| `F6_agreed` | r = min(agreedRatePct, ratePer1000/10); agreedFee = min(floor(base × r / 100), cap ?? ∞, upperFee) | 협의 요율은 상한요율 이내. 상한 초과 입력은 상한으로 절단. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 매매 5억 원 | baseAmount=500000000, ratePerThousand=4, upperFee=2000000, upperFeeWithVat=2200000, upperFeeBothSides=4000000 | 서울시 요율표: 2억~9억 0.4% → 200만 원, 부가세 220만 원 |
| 본 | TC2 | 매매 1억 8,000만 원 — 한도액 80만 원 적용 | baseAmount=180000000, ratePerThousand=5, capAmount=800000, capApplied=True, upperFee=800000 | 0.5% = 900,000 > 한도 80만 원 → 800,000 |
| 본 | TC3 | 매매 9억 원 — 9억 원 경계(위쪽 구간 0.5%) | ratePerThousand=5, upperFee=4500000, upperFeeWithVat=4950000 | 별표 1: 9억 원 이상 12억 원 미만 1천분의 5 → 4,500,000 |
| 본 | TC4 | 전세 3억 원 | baseAmount=300000000, ratePerThousand=3, upperFee=900000, upperFeeWithVat=990000 | 임대차 1억~6억 0.3% → 900,000, 부가세 990,000 |
| 본 | TC5 | 월세 보증금 1,000만 원·월 50만 원 — ×100 환산 | baseAmount=60000000, conversion=x100, ratePerThousand=4, upperFee=240000, upperFeeWithVat=264000 | 보증금+월세×100 = 6,000만 원 → 0.4% → 240,000 |
| 본 | TC6 | 월세 보증금 500만 원·월 30만 원 — ×70 환산 | baseAmount=26000000, conversion=x70, ratePerThousand=5, upperFee=130000, upperFeeWithVat=143000 | ×100 = 3,500만 원 < 5천만 원 → ×70 = 2,600만 원 → 0.5% → 130,000 |
| 본 | TC7 | 전세 9,000만 원 — 한도액 30만 원 적용 | ratePerThousand=4, capAmount=300000, capApplied=True, upperFee=300000 | 0.4% = 360,000 > 한도 300,000 → 300,000 |
| 본 | TC8 | 매매 8억 9,999만 9,999원 vs 9억 원 — 경계 요율 점프 | baseAmount=899999999, ratePerThousand=4, upperFee=3599999 | 8.9999억은 0.4% → floor(899,999,999×4/1000)=3,599,999 (9억 원이면 4,500,000) |
| 본 | TC9 | 매매 5억 원·협의 요율 0.3% | upperFee=2000000, agreedFee=1500000, agreedRateCapped=False | 상한 0.4% 이내 협의 0.3% → 1,500,000 |
| 본 | TC10 | 매매 4,999만 9,999원 — 5천만 원 경계(한도 25만 원) | ratePerThousand=6, capAmount=250000, capApplied=True, upperFee=250000 | 0.6% = 299,999 > 한도 250,000 → 250,000 |
| 보충 | SC1 | 전세 12억 원 — 12억 원 경계 0.5% | ratePerThousand=5, upperFee=6000000 | 12억 원은 위쪽 구간 1천분의 5 → 6,000,000 |
| 보충 | SC2 | 매매 15억 원 — 15억 원 경계 0.7% | ratePerThousand=7, upperFee=10500000 | 15억 원 이상 1천분의 7 → 10,500,000 |
| 보충 | SC3 | 월세 보증금 1,000만 원·월 40만 원 — ×100 합계 정확히 5,000만 원 | baseAmount=50000000, conversion=x100, ratePerThousand=4, upperFee=200000 | 5,000만 원 미만이 아니므로 ×100 → 0.4% → 200,000 |
| 보충 | SC4 | 매매 5억 원·협의 요율 0.6%(상한 초과 입력) | upperFee=2000000, agreedFee=2000000, agreedRateCapped=True | 상한 0.4%로 절단 → 2,000,000, agreedRateCapped=true |

### 핵심 요약 비교표

**자주 찾는 거래금액별 상한 중개보수 (한쪽, 부가가치세 별도)**

| 거래 유형 | 거래금액 | 상한 중개보수 |
|---|---|---|
| 매매 | 3억 원 | 120만 원 |
| 매매 | 5억 원 | 200만 원 |
| 매매 | 9억 원 | 450만 원 |
| 전세 | 3억 원 | 90만 원 |
| 전세 | 8억 원 | 320만 원 |
| 월세 | 보증금 1,000만 원·월 50만 원(환산 6,000만 원) | 24만 원 |
| 월세 | 보증금 500만 원·월 30만 원(환산 2,600만 원) | 13만 원 |

**매매·교환 상한요율 (공인중개사법 시행규칙 별표 1)**

| 거래금액 | 상한요율 | 한도액 |
|---|---|---|
| 5천만 원 미만 | 0.6% | 25만 원 |
| 5천만~2억 원 | 0.5% | 80만 원 |
| 2억~9억 원 | 0.4% | 없음 |
| 9억~12억 원 | 0.5% | 없음 |
| 12억~15억 원 | 0.6% | 없음 |
| 15억 원 이상 | 0.7% | 없음 |

**임대차(전세·월세) 상한요율 (공인중개사법 시행규칙 별표 1)**

| 거래금액 | 상한요율 | 한도액 |
|---|---|---|
| 5천만 원 미만 | 0.5% | 20만 원 |
| 5천만~1억 원 | 0.4% | 30만 원 |
| 1억~6억 원 | 0.3% | 없음 |
| 6억~12억 원 | 0.4% | 없음 |
| 12억~15억 원 | 0.5% | 없음 |
| 15억 원 이상 | 0.6% | 없음 |

### 체크리스트

1. 거래 유형(매매·전세·월세)에 맞는 요율표를 골랐습니다.
2. 월세라면 보증금과 월차임을 100배(5천만 원 미만은 70배)로 환산한 거래금액을 확인했습니다.
3. 한도액이 걸리는 구간인지, 부가가치세가 별도인지 확인했습니다.

### FAQ

- **Q. 복비 상한은 누가 정하나요?**
  A. 주택 중개보수는 공인중개사법 제32조와 시행규칙 별표 1의 범위 안에서 서울특별시 조례로 정합니다. 별표 1의 상한요율과 서울시 조례 별표 1의 요율은 같습니다.
- **Q. 상한대로 내야 하나요?**
  A. 아닙니다. 상한 이내에서 중개의뢰인과 개업공인중개사가 협의해 정합니다. 상한을 넘겨 받으면 법 위반입니다.
- **Q. 월세 중개보수는 어떻게 계산하나요?**
  A. 보증금에 월차임의 100배를 더한 금액을 거래금액으로 보고, 그 합계가 5천만 원 미만이면 70배를 더합니다. 예를 들어 보증금 500만 원·월 30만 원이면 거래금액은 2,600만 원입니다.
- **Q. 중개보수에 부가가치세가 붙나요?**
  A. 법정 상한에는 부가가치세가 포함되지 않아 별도로 붙습니다. 이 계산기는 상한과 부가세 포함 금액을 함께 보여줍니다.
- **Q. 다른 지역도 같은 요율인가요?**
  A. 시·도 조례마다 다를 수 있고, 중개사무소 소재지의 조례를 따릅니다. 이 계산기는 서울특별시 조례 별표 1 기준입니다.

### 주의 문구

- 이 결과는 법정 상한이고, 실제 중개보수는 상한 이내에서 협의해 정합니다. 강제로 받을 수 있는 금액이 아닙니다.
- 부가가치세는 별도이며 간이과세 사업자 등에 따라 달라질 수 있습니다.
- 주택(부속토지·분양권 포함) 거래 기준입니다. 오피스텔(85㎡ 이하 등)·상가·토지는 시행규칙 별표 2·제20조 제4항의 다른 요율이 적용됩니다.
- 시·도 조례가 다르면 요율이 달라질 수 있고, 중개사무소 소재지의 조례를 따릅니다.
- 매매 당사자와 중개사가 약정한 지급시기, 실비(권리관계 확인 등)는 이 계산기 범위가 아닙니다.

### 관련 계산기 링크

- `/calc/rent-conversion` 전월세 전환율 계산기 — 전세↔월세 전환 시 같은 거래금액으로 이어 보기
- `/calc/acqtax` 주택 취득세 계산기 — 매매 계약 후 취득 단계 세금
- `/calc/loan` 대출 월 상환액 계산기 — 전세대출·주담대와 함께 자금 계획
- `/calc/deposit` 예·적금 이자 계산기 — 보증금·잔금 운용
- `/calc/housing-score` 주택청약 가점 계산기 — 내 집 마련 계획 연결

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `BRK-LAW-32` | 법제처 국가법령정보센터 | 공인중개사법 제32조(중개보수 등) | 시행 2026. 8. 28. [법률 제21409호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=003200&lsNm=%EA%B3%B5%EC%9D%B8%EC%A4%91%EA%B0%9C%EC%82%AC%EB%B2%95&mode=11 | 200 | 5802 |
| `BRK-RULE-20` | 법제처 국가법령정보센터 | 공인중개사법 시행규칙 제20조(중개보수 및 실비의 한도 등) | 시행 2026. 8. 28. [국토교통부령 제1611호] | https://www.law.go.kr/LSW/lsLinkProc.do?joNo=002000&lsNm=%EA%B3%B5%EC%9D%B8%EC%A4%91%EA%B0%9C%EC%82%AC%EB%B2%95+%EC%8B%9C%ED%96%89%EA%B7%9C%EC%B9%99&mode=11 | 200 | 8813 |
| `BRK-RULE-BYL-1` | 법제처 국가법령정보센터 | 공인중개사법 시행규칙 [별표 1] 주택 중개보수 상한요율(제20조제1항 관련) | 신설 2021. 10. 19. | https://www.law.go.kr/LSW/flDownload.do?bylClsCd=110201&flSeq=141860807 | 200 | 48455 |
| `BRK-SEOUL-ORD` | 법제처 국가법령정보센터 (자치법규) | 서울특별시 주택 중개보수 등에 관한 조례 [별표 1] 중개보수의 한도 | 시행 2022. 12. 30. [조례 제8585호] | https://www.law.go.kr/LSW/ordinInfoR.do?ordinSeq=1773273 | 200 | 18968 |
| `BRK-SEOUL-LAND` | 서울특별시 | 서울특별시 부동산정보광장 — 부동산 중개보수 요율표와 적용기준 | 2026년 확인 | https://land.seoul.go.kr/land/broker/brokerageCommission.do | 200 | 97491 |

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage(@id `https://dpick.net/calc/brokerage-fee#webapp`) — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=78, sampleEn 포함
- 통화·단위: 원(KRW), 비율은 %%

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD 삽입(jsonLd.ko)
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(26→29종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어 검사 결과: 총 0건 (검사 목록은 JSON compliance.forbiddenWordsChecked 참조)
- PII 패턴 검사: 이메일 0 · 휴대전화 0 · 주민번호 0
- 최종 검사 시각: 2026-12-31 18:53 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack1-20261231.json`
- `data/dpick-calc-omni-pack1-20261231.md`

