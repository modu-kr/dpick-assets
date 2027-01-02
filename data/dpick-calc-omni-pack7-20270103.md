# 🧮 Omni형 신규 고의도 계산기 7차 팩(3종) — 2027 최신 법령·고시 실측 (v7.1) 스테이징

- **packId**: `dpick-calc-omni-pack7-20270103` · **version**: `2027-01-03.7.1`
- **generatedAtKst**: 2027-01-03 05:26 KST
- **visibility**: public — modu-kr/dpick-assets main data/ 에 추가 전용 스테이징(라이브·manifest.json 무변경)
- **기준 모델**: DP-20261231-72 — Omni Calculator 모델(계산기+다국어+광고, 고의도 금융·생활·세무 계산기 확장) — 1~6차 팩에 이은 7차
- **콘텐츠 기준**: DP-20261231-69 — 1,200~1,800자(공백 제외), 짧은 호흡(1~2줄 문단), 핵심 요약 표, 체크리스트 3줄, FAQ 5개, 1차 공식 출처, 금지어 0건, shareCardSpec 포함
- **라이브·manifest**: 무변경(추가 전용, data/ 2파일)

## 0. 변경 이력 — 2027-01-03.7.1 (이전 2027-01-03.6.2, `7d9f5173959d`)

### 2027-01-03.7.1 · Omni 고의도 계산기 7차 3종 신규 스테이징 (2027 최신 법령·고시 실측)

| 계산기 | 요약 |
|---|---|
| `maternity-pay` — 출산전후휴가 급여 계산기 | 고용노동부고시 제2026-118호(2027.1.1. 시행)의 90일 675만·미숙아 100일 750만·다태아 120일 900만·배우자 20일 1,722,400원·난임 최초 4일 344,480원·배우자 유산·사산 최초 3일 258,360원과 고용보험법 §76의 우선지원대상기업 구분, 회사 차액, 최저임금 하한을 계산. |
| `basic-livelihood` — 기초생활수급자 선정 기준 계산기 | 보건복지부고시 제2026-157호 2027 기준 중위소득(1인 2,736,042~7인 10,152,665원)과 생계 32%·의료 40%, 국토교통부고시 제2026-455호 주거 48%, 교육부고시 제2026-21호 교육 50% 선정기준과 예상 생계급여 계산. 8인 이상은 고시 산정식 적용. |
| `nps-timing` — 국민연금 조기수령·연기연금 계산기 | 국민연금법 §61·§62·§63·§117 기준 출생연도별 지급개시연령 60~65세, 조기 70~94%(1개월 0.5% 가산), 연기 월 0.6%·최대 36% 가산, 10원 미만 절사 월 연금액과 손익분기 나이 계산. |

- 품질 가드: 비과세·면제·0원 분기에서 net/실수령/최종금액 계열 필드가 0으로 덮이지 않는지 검증 — maternity-pay 그 외 기업·유산 30일(고용보험 0, 회사 3,000,000 유지)·배우자 그 외 기업(고용보험 0, 회사 2,000,000 유지)·basic-livelihood 소득 초과(급여 0, 입력 소득·gap 유지)·0원 분기·nps-timing 정상수령(차이 0, 월 연금액 유지) 테스트 포함.
- 검증 요약: 테스트 115/115 통과(오차 0원), JS↔Python 교차검증 1993필드 불일치 0, 공식 출처 36/36 HTTP 200, 앵커 62/62 일치

## 1. 라이브·중복 점검 요약

- 라이브 점검: 2027-01-03 05:26 KST
- 한국어 계산기 **29종**: acqtax, annual-leave, averaging, card, cartax, compound, customs-duty, dday, deposit, electricity, esim-data, gift-tax, housing-score, isa, living-cost, loan, medical-bill, minwage, parental-leave, pension-credit, rent-conversion, rental-income-tax, retirement-income-tax, salary, severance, transfer-tax, unemployment, unit-price, year-end-refund
- 영문 계산기 링크 **40개** (/calc?lang=en HTML에서 확인)
- 기존 신규 계산기 스펙 22종: savings-early-withdrawal, prepayment-fee, freelance-tax, social-insurance, eitc, inheritance-tax, brokerage-fee, us-stock-tax, card-picking-rate, mvno-24m-total, dividend-after-tax, jeonse-vs-wolse-total, moving-estimate, rent-tax-credit, child-benefit-2027, vat-simplified, transfer-tax, retirement-income-tax, rental-income-tax, lotto-tax, overtime-pay, court-cost

### 최종 선정 3종

| 순위 | id | 계산기 | 신규 라우트 | 선정 사유 |
|---|---|---|---|---|
| 1 | `maternity-pay` | 출산전후휴가 급여 계산기 | `/calc/maternity-pay` | 라이브·기존 스펙 중복 0 · 고용노동부고시 제2026-118호(2027.1.1. 시행)로 상한 확정 · Suggest "출산휴가 급여 계산기" |
| 2 | `basic-livelihood` | 기초생활수급자 선정 기준 계산기 | `/calc/basic-livelihood` | 라이브·기존 스펙 중복 0 · 보건복지부고시 제2026-157호 2027 기준 중위소득·생계 32%·의료 40% 고정 · Suggest "기초생활수급자 기준" |
| 3 | `nps-timing` | 국민연금 조기수령·연기연금 계산기 | `/calc/nps-timing` | 라이브·기존 스펙 중복 0 · 국민연금법 §62·§63·§117로 지급률 고정 · Suggest "국민연금 조기수령 계산기" |

### 후보 결정 (선정·제외·교체)

| 후보 | 결정 | 사유 |
|---|---|---|
| 출산전후휴가 급여 계산기 (maternity-pay) | 선정 (1순위) | 라이브·기존 스펙 0건. 라이브 /calc/parental-leave는 육아휴직 급여(월 250만·200만·160만)로 의도가 다름. 고용노동부고시 제2026-118호(2027.1.1. 시행)로 90일 675만·미숙아 100일 750만·다태아 120일 900만·배우자 20일 1,722,400원·난임 최초 4일 344,480원·배우자 유산·사산 최초 3일 258,360원이 확정되어 수식 고정 가능. 6차 팩에서 차기 후보로 보류했던 주제. Suggest "출산휴가 급여 계산기·배우자 출산휴가 급여·난임치료휴가 급여". |
| 기초생활수급자 선정 기준 계산기 (basic-livelihood) | 선정 (2순위) | 라이브·기존 스펙 0건. 보건복지부고시 제2026-157호(2027.1.1. 시행)로 2027년 기준 중위소득(1인 2,736,042~7인 10,152,665원)과 생계 32%·의료 40%, 국토교통부고시 제2026-455호 주거 48%, 교육부고시 제2026-21호 교육 50%가 확정. 8인 이상 산정식도 고시에 명시. Suggest "기초생활수급자 기준·중위소득 2027·생계급여 계산기". |
| 국민연금 조기수령·연기연금 계산기 (nps-timing) | 선정 (3순위) | 라이브·기존 스펙 0건. 라이브 /calc/pension-credit은 연금저축·IRP 세액공제로 의도가 다름. 국민연금법 §61·§62·§63·§117과 공단 안내로 출생연도별 지급개시연령 60~65세, 조기 70~94%(1개월 0.5% 가산), 연기 월 0.6%·최대 36% 가산, 10원 미만 절사가 조문으로 고정. Suggest "국민연금 조기수령 계산기·연기연금·조기노령연금 감액률". |
| 증여세·상속세 계산기 | 제외 — 라이브·기존 스펙 중복 | 증여세는 라이브 /calc/gift-tax, 상속세는 1차 팩 inheritance-tax로 이미 제공. |
| 종합소득세·프리랜서 3.3% 환급 계산기 | 제외 — 기존 스펙 중복 | 2026-12-23 로컬 스펙 배치의 freelance-tax가 스펙만 있고 라이브 미반영 — 중복 방지를 위해 제외(5·6차 팩과 동일 기준). |
| 연차수당·주휴수당 계산기 | 제외 — 라이브 중복 | 연차수당은 라이브 /calc/annual-leave, 주휴수당은 라이브 /calc/minwage가 2027 최저시급 10,700원 기준으로 제공. |
| 전월세 전환율·부동산 복비(중개보수) 계산기 | 제외 — 라이브·기존 스펙 중복 | 전월세 전환율은 라이브 /calc/rent-conversion, 중개보수는 1차 팩 brokerage-fee로 스테이징. |
| 취득세 계산기 | 제외 — 라이브 중복 | 라이브 /calc/acqtax(주택 취득세)가 6억·9억 세율·생애최초 감면·농특세까지 제공. |
| 국민연금 예상수령액 계산기 | 제외 — 산식 범위 확대 | 예상수령액은 가입이력·기준소득월액·A값·재평가율 전체 입력이 필요해 범위가 과도함. 대신 조문으로 고정되는 조기·연기 지급률을 계산하는 nps-timing으로 확정. |
| 실업급여 계산기 | 제외 — 라이브 중복 | 라이브 /calc/unemployment가 2027 상·하한과 소정급여일수까지 제공. |
| 가상자산(코인) 양도소득세 계산기 | 제외 — 2027년 과세 유예 | 2026.12.22. 소득세법 개정(법률 제22151호)으로 가상자산 소득 과세 시행이 2029.1.1.로 2년 유예 — 2027년에는 과세되지 않아 7차 팩에서 제외. |
| 건강보험료 지역가입자 계산기 | 제외 — 차기 후보 | 2027년 보험료율은 확인되나 지역가입자 점수표·부과체계 표를 1차 출처로 전수 고정하기 어려워 차기 팩 후보로 보류. |
| 산재 휴업급여 계산기 | 제외 — 차기 후보 | 2027년 최고 274,575원·최저 85,600원 고시(제2026-113호)는 확인했으나 노동 주제 3종(출산휴가·기초생활·연금)과 결이 겹치지 않게 차기 팩 후보로 보류. |
| 주택임대차 월세 5% 상한 계산기 | 제외 — 차기 후보 | 주택임대차보호법 §7②(20분의 1)로 고정 가능하나 라이브 rent-conversion과 인접해 차기 팩에서 별도 검토. |
| 임금 지연이자 계산기 | 제외 — 차기 후보 | 근로기준법 §37과 시행령 이율 확인 후 차기 팩 후보로 보류. |
| 연금소득세 계산기 | 제외 — 차기 후보 | 사적연금 1,500만 원 초과 종합과세 비교까지 범위가 넓어 차기 팩 후보로 보류(6차 팩과 동일). |

중복 0건 근거: 선정 3종의 id(maternity-pay·basic-livelihood·nps-timing)와 slug(/calc/maternity-pay·/calc/basic-livelihood·/calc/nps-timing)가 라이브 한국어 계산기 29종·영문 계산기 40개·기존 신규 스펙 22종·2026-12-23 로컬 스펙 배치 어디에도 없음(대소문자 무시 완전 일치 0건). 라이브 parental-leave(육아휴직)·pension-credit(연금저축 세액공제)와 로컬 스펙 freelance-tax는 의도가 달라 중복으로 제외했다.

### Google Suggest 검색 수요 근거

- `출산휴가 급여 계산기` → "출산휴가 급여 계산기", "배우자 출산휴가 급여 계산기"
- `출산전후휴가 급여` → "출산전후휴가 급여", "출산전후휴가 급여 신청", "출산전후휴가 급여 상한액", "출산전후휴가 급여 신청서", "출산전후휴가 급여 신청 방법", "출산전후휴가 급여등 상한액 고시", "출산전후휴가 급여등 신청서", "출산전후휴가 급여 대위신청"
- `배우자 출산휴가 급여` → "배우자 출산휴가 급여", "배우자 출산휴가 급여 신청", "배우자 출산휴가 급여 회사 부담", "배우자 출산휴가 급여 신청 방법", "배우자 출산휴가 급여 계산", "배우자 출산휴가 급여 대위신청", "배우자 출산휴가 급여 상한 액", "배우자 출산휴가 급여 비과세"
- `난임치료휴가 급여` → "난임치료휴가 급여", "난임치료휴가 급여 지원", "난임치료휴가 급여 신청", "난임치료휴가 급여 상한액", "난임치료휴가 및 급여제도 활용 가이드"
- `유산 사산 휴가 급여` → "유산 사산 휴가 급여", "유산 사산 휴가 급여 신청", "배우자 유산 사산 휴가 급여"
- `출산휴가 급여 상한액` → "출산휴가 급여 상한액", "배우자 출산휴가 급여 상한액", "배우자 출산휴가 급여 상한액 고시", "2026년 출산휴가 급여 상한액"
- `기초생활수급자 기준` → "기초생활수급자 기준", "기초생활수급자 기준 디시", "기초생활수급자 기준 재산", "기초생활수급자 기준 중위소득", "기초생활수급자 기준소득", "기초생활수급자 기준표", "장애인 기초생활수급자 기준", "대학생 기초생활수급자 기준"
- `중위소득 2027` → "중위소득 2027", "2027년 기준 중위소득", "2027년 1인가구 중위소득", "2027년 3인가구 중위소득", "2027년 중위소득 예상", "2027년 2인가구 중위소득", "2027년 중위소득 100", "2027년 중위소득 60"
- `생계급여 계산기` → "생계급여 계산기", "생계급여 실제 지급액 계산기"
- `2027년 기준 중위소득` → "2027년 기준 중위소득"
- `의료급여 기준` → "의료급여 기준", "의료급여 기준 중위소득", "의료급여 부양의무자 기준", "의료급여 부양의무자 소득 기준", "의료급여 수가 의 기준 및 일반기준", "의료급여 부양의무자 재산 기준", "2026년 의료급여 기준", "2027년 의료급여 기준"
- `주거급여 기준` → "주거급여 기준", "주거급여 기준임대료", "주거급여 기준 디시", "주거급여 기준액", "주거급여 기준소득", "주거급여 기준중위소득", "주거급여 기준 2026", "2026년 주거급여 기준"
- `국민연금 조기수령 계산기` → "국민연금 조기수령 계산기"
- `국민연금 연기연금` → "국민연금 연기연금", "국민연금 연기연금제도", "국민연금 연기연금 신청", "국민연금 연기연금 주의사항"
- `조기노령연금 감액률` → "조기노령연금 감액률"
- `국민연금 조기수령 손해` → "국민연금 조기수령 손해"
- `국민연금 수령시기` → "국민연금 수령시기", "국민연금 수령시기 연장", "국민연금 수령시기 연기", "국민연금 수령시기 늦추면", "국민연금 수령시기 조회", "65년생 국민연금 수령시기", "64년생 국민연금 수령시기", "63년생 국민연금 수령시기"
- `국민연금 연기연금 신청` → "국민연금 연기연금 신청"

## 2. 검산·출처 요약

- **테스트**: 115개(본 95 + 보충 20) · 통과 **115/115** · 오차 **0원** · JS(dukpy) 교차검증 불일치 **0** (교차확인 필드 1993개)
- **출처**: 36개 전량 HTTP 200 (2027-01-03 05:26 KST)
- **앵커 검증**: 62/62 일치
- **관련 계산기 링크**: 13/13 HTTP 200
- **품질 가드(면제·0원 분기 net 보존)**: 출산휴가 급여 0원·총액 유지 True · 기초생활 탈락 소득 유지 True · 국민연금 정상수령 유지 True
- **컴플라이언스**: 금지어 0 · 거주 지역명 0 · 엔터테인먼트 0 · 금지 보도 매체 0 · 단독 브랜드 표기 0 · PII 0

### 계산기별 본문·검산

| id | 본문 글자(공백 제외) | 문단 | FAQ | 체크리스트 | 표 | 테스트 통과 | 출처 200 |
|---|---|---|---|---|---|---|---|
| `maternity-pay` | 1629 | 10 | 5 | 3 | 1 | 40/40 | 14/14 |
| `basic-livelihood` | 1490 | 10 | 5 | 3 | 1 | 39/39 | 15/15 |
| `nps-timing` | 1380 | 10 | 5 | 3 | 1 | 36/36 | 7/7 |

---

## 1) 2027 출산전후휴가 급여 계산기 — 상한 675만·배우자 20일·난임 4일, 회사 차액까지 (`maternity-pay`)

- **라우트**: `/calc/maternity-pay` · 영문 `/en/calc/maternity-pay` · 해시 `#calc-maternity-pay`
- **seoTitle** (46자): 2027 출산휴가 급여 계산기 — 상한 675만·배우자 20일·회사 차액 | 디픽넷
- **seoDescription** (110자): 2027년 출산전후휴가 급여를 계산합니다. 고용보험 상한 90일 675만·미숙아 750만·다태아 900만, 배우자 20일 1,722,400원, 우선지원대상기업 구분, 회사 차액과 최저임금 하한까지.
- **oneLiner**: 휴가 종류와 회사 규모, 월 통상임금을 넣으면 2027년 고용보험 상한(90일 675만·미숙아 100일 750만·다태아 120일 900만·배우자 20일 1,722,400원)과 회사 차액, 총 수령액을 계산합니다.
- **본문 글자(공백 제외)**: 1629자 (with spaces 2004) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `leaveType` | 휴가 종류 | segment | - | maternity | -~- | 출산전후휴가는 단태아 90일, 미숙아 100일, 다태아 120일입니다. 배우자·난임·배우자 유산·사산은 유급으로 인정되는 일수만 계산합니다. |
| `companySize` | 회사 규모 | segment | - | priority | -~- | 우선지원대상기업은 고용보험이 휴가 전 기간을 지급하고, 그 외 기업은 60일(다태아 75일)을 초과한 일수만 최대 30일(미숙아 40일·다태아 45일) 지급합니다. 배우자·난임·배우자 유산·사산 급여는 우선지원대상기업만 받습니다. |
| `monthlyOrdinaryWage` | 월 통상임금 (세전) | text | 원 | 3000000 | 0~100000000 | 휴가를 시작한 날 기준 통상임금(기본급과 매달 정해진 고정수당)의 월 금액입니다. 성과급처럼 달라지는 급여는 보통 빠집니다. |
| `leaveDays` | 유산·사산휴가 일수 (유산·사산 선택 시) | text | 일 | 90 | 10~90 | 유산·사산휴가일 때만 사용합니다. 임신 15주 이내 10일, 16~21주 30일, 22~27주 60일, 28주 이상 90일이며, 다른 휴가 종류에서는 법정 일수를 자동 적용합니다. |

- `leaveType` 선택값: maternity=출산전후휴가 90일 / premature=미숙아 100일 / multiple=다태아 120일 / miscarriage=유산·사산휴가 / spouse=배우자 출산전후 20일 / infertility=난임치료 최초 4일 / spouse-loss=배우자 유산·사산 최초 3일
- `companySize` 선택값: priority=우선지원대상기업 (중소기업 등) / large=그 외 기업 (대규모)

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_days` | days = 유산·사산 ? clamp(leaveDays, 10, 90) : {출산전후 90, 미숙아 100, 다태아 120, 배우자 20, 난임 4, 배우자 유산·사산 3} | 근로기준법 §74·시행령 §43, 남녀고용평등법 §18의2~18의4. 난임·배우자 유산·사산은 유급으로 인정되는 최초 일수만 계산. |
| `F2_eligibility` | 출산전후형: companyPaidDays = min(days, 다태아?75:60); eligibleDays = 우선지원대상기업 ? days : min(max(0, days−(다태아?75:60)), 다태아?45:(미숙아?40:30)) | 고용보험법 §76①1 — 우선지원대상기업은 전 기간, 그 외 기업은 60일(다태아 75일) 초과분을 한도(30일·미숙아 40일·다태아 45일)까지만. |
| `F3_eligibility_other` | 배우자·난임·배우자 유산·사산: eligibleDays = 우선지원대상기업 ? days : 0; companyPaidDays = days | 고용보험법 §76①2~4 — 우선지원대상기업 근로자만 고용보험 급여 지급, 그 외 기업은 회사가 유급. |
| `F4_ordinary` | ordinaryTotal(d) = floor(monthlyOrdinaryWage × d ÷ 30); ordinaryEligible = ordinaryTotal(eligibleDays) | 통상임금 상당액 — 고용보험법 §76①의 통상임금(휴가 시작일 기준). 원 미만 버림. |
| `F5_cap_lower` | capDaily = 출산전후형 ? 75,000 : 86,120; capAmount = capDaily × eligibleDays; lowerAmount = floor(2,236,300 × eligibleDays ÷ 30) | 고용노동부고시 제2026-118호 상한, 고용보험법 시행령 §101② 최저임금 하한. |
| `F6_benefit` | benefitAmount = eligibleDays>0 && monthlyOrdinaryWage>0 ? min(max(ordinaryEligible, lowerAmount), capAmount) : 0 | 통상임금 상당액을 하한과 상한 사이로 맞춘 고용보험 급여액. |
| `F7_company` | 출산전후형·우선지원: companyAmount = max(0, ordinaryTotal(companyPaidDays) − floor(benefitAmount × companyPaidDays ÷ eligibleDays)); 출산전후형·그 외: ordinaryTotal(companyPaidDays); 배우자형·우선지원: max(0, ordinaryTotal(days) − benefitAmount); 배우자형·그 외: ordinaryTotal(days) | 근로기준법 §74④·남녀고용평등법 §18② — 회사 유급일수(최초 60일·다태아 75일 등) 통상임금과 고용보험 급여의 차액. |
| `F8_total` | totalReceived = benefitAmount + companyAmount; effectiveRatePct = round2(totalReceived ÷ ordinaryTotal(days) × 100) | 고용보험 급여와 회사 지급분을 합한 총 수령액과 통상임금 대비 비율. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 월 300만 원·우선지원대상기업·90일 — 고용보험 675만 + 회사 차액 150만 | eligibleDays=90, benefitAmount=6750000, companyAmount=1500000, totalReceived=8250000 | 통상임금 9,000,000. 상한 75,000×90=6,750,000 → 급여 6,750,000. 회사 60일 6,000,000−6,750,000×60/90=1,500,000. 총 8,250,000(효율 91.67%) |
| 본 | TC2 | 월 225만 원·우선지원 — 통상임금이 상한과 정확히 같음 | eligibleDays=90, benefitAmount=6750000, companyAmount=0, totalReceived=6750000 | 통상임금 6,750,000 = 상한 6,750,000 → 급여 6,750,000, 회사 0, 총 6,750,000. capApplied=false, lowerApplied=false |
| 본 | TC3 | 월 223만 6,300원(최저임금 월 환산)·우선지원 — 하한과 정확히 같음 | eligibleDays=90, benefitAmount=6708900, companyAmount=0, totalReceived=6708900 | 통상임금 6,708,900 = 하한 6,708,900 → 급여 6,708,900, 회사 0, 총 6,708,900 |
| 본 | TC4 | 월 230만 원·우선지원 — 상한과 차액 10만 원 | eligibleDays=90, benefitAmount=6750000, companyAmount=100000, totalReceived=6850000 | 통상임금 6,900,000. 상한 6,750,000 → 급여 6,750,000. 회사 4,600,000−4,500,000=100,000. 총 6,850,000 |
| 본 | TC5 | 월 400만 원·우선지원 — 회사 차액 350만 원 | eligibleDays=90, benefitAmount=6750000, companyAmount=3500000, totalReceived=10250000 | 통상임금 12,000,000, 급여 6,750,000, 회사 8,000,000−4,500,000=3,500,000, 총 10,250,000 |
| 본 | TC6 | 월 200만 원·우선지원 — 최저임금 하한 적용 | eligibleDays=90, benefitAmount=6708900, companyAmount=0, totalReceived=6708900 | 통상임금 6,000,000 < 하한 6,708,900 → 급여 6,708,900(lowerApplied=true), 회사 max(0, 4,000,000−4,472,600)=0, 총 6,708,900 |
| 본 | TC7 | 월 300만 원·그 외 기업·90일 — 회사 600만 + 고용보험 225만 | eligibleDays=30, benefitAmount=2250000, companyAmount=6000000, totalReceived=8250000 | eligibleDays 30, 상한 2,250,000 → 급여 2,250,000. 회사 유급 60일 6,000,000. 총 8,250,000 |
| 본 | TC8 | 월 200만 원·그 외 기업·90일 — 남은 30일에 하한 적용 | eligibleDays=30, benefitAmount=2236300, companyAmount=4000000, totalReceived=6236300 | 회사 60일 4,000,000. 지급대상 30일 통상 2,000,000 < 하한 2,236,300(상한 2,250,000) → 급여 2,236,300. 총 6,236,300 |
| 본 | TC9 | 미숙아 100일·우선지원·월 300만 원 — 상한 750만 | eligibleDays=100, benefitAmount=7500000, companyAmount=1500000, totalReceived=9000000 | 통상임금 10,000,000, 상한 75,000×100=7,500,000 → 급여 7,500,000. 회사 6,000,000−7,500,000×60/100=1,500,000. 총 9,000,000 |
| 본 | TC10 | 미숙아 100일·그 외 기업·월 300만 원 — 지급대상 40일 | eligibleDays=40, benefitAmount=3000000, companyAmount=6000000, totalReceived=9000000 | eligibleDays 40, 상한 75,000×40=3,000,000(통상 4,000,000) → 급여 3,000,000. 회사 6,000,000. 총 9,000,000 |
| 본 | TC11 | 다태아 120일·우선지원·월 300만 원 — 상한 900만·회사 유급 75일 | eligibleDays=120, benefitAmount=9000000, companyAmount=1875000, totalReceived=10875000 | 통상 12,000,000, 급여 9,000,000. 회사 75일 7,500,000−9,000,000×75/120=1,875,000. 총 10,875,000 |
| 본 | TC12 | 다태아 120일·그 외 기업·월 300만 원 — 지급대상 45일 | eligibleDays=45, benefitAmount=3375000, companyAmount=7500000, totalReceived=10875000 | eligibleDays 45, 상한 75,000×45=3,375,000 → 급여 3,375,000. 회사 75일 7,500,000. 총 10,875,000 |
| 본 | TC13 | 유산·사산 90일·우선지원·월 300만 원 — 출산전후 90일과 동일 | eligibleDays=90, benefitAmount=6750000, companyAmount=1500000, totalReceived=8250000 | days 90, 급여 6,750,000, 회사 1,500,000, 총 8,250,000 |
| 본 | TC14 | 유산·사산 30일·그 외 기업 — 고용보험 급여 0원이지만 회사 지급분 유지 | eligibleDays=0, benefitAmount=0, companyAmount=3000000, totalReceived=3000000 | days 30 ≤ 60 → eligibleDays 0, 급여 0(benefitEligible=false). 회사 30일 통상 3,000,000. 총 3,000,000(0으로 덮지 않음) |
| 본 | TC15 | 유산·사산 90일·그 외 기업·월 300만 원 — 초과 30일 지급 | eligibleDays=30, benefitAmount=2250000, companyAmount=6000000, totalReceived=8250000 | eligibleDays 30, 급여 2,250,000, 회사 6,000,000, 총 8,250,000 |
| 본 | TC16 | 유산·사산 30일·우선지원·월 200만 원 — 하한 적용 | eligibleDays=30, benefitAmount=2236300, companyAmount=0, totalReceived=2236300 | 통상 2,000,000 < 하한 2,236,300 → 급여 2,236,300, 회사 0, 총 2,236,300 |
| 본 | TC17 | 유산·사산 10일·우선지원·월 300만 원 — 상한 75만·회사 차액 25만 | eligibleDays=10, benefitAmount=750000, companyAmount=250000, totalReceived=1000000 | 통상 1,000,000, 하한 745,433, 상한 750,000 → 급여 750,000(capApplied). 회사 1,000,000−750,000=250,000. 총 1,000,000 |
| 본 | TC18 | 배우자 출산전후 20일·우선지원·월 300만 원 — 상한 1,722,400 | eligibleDays=20, benefitAmount=1722400, companyAmount=277600, totalReceived=2000000 | 20일 통상 2,000,000, 상한 86,120×20=1,722,400 → 급여 1,722,400, 회사 277,600, 총 2,000,000(leaveDays 무시) |
| 본 | TC19 | 배우자 20일·그 외 기업 — 고용보험 0원, 회사 유급 200만 원 | eligibleDays=0, benefitAmount=0, companyAmount=2000000, totalReceived=2000000 | eligibleDays 0, 급여 0, 회사 2,000,000, 총 2,000,000 |
| 본 | TC20 | 배우자 20일·우선지원·월 100만 원 — 하한 1,490,866 | eligibleDays=20, benefitAmount=1490866, companyAmount=0, totalReceived=1490866 | 통상 666,666 < 하한 1,490,866(상한 1,722,400) → 급여 1,490,866, 회사 0, 총 1,490,866 |
| 본 | TC21 | 난임치료 최초 4일·우선지원·월 250만 원 | eligibleDays=4, benefitAmount=333333, companyAmount=0, totalReceived=333333 | 4일 통상 333,333, 하한 298,173, 상한 344,480 → 급여 333,333, 회사 0, 총 333,333 |
| 본 | TC22 | 난임치료 최초 4일·그 외 기업 — 회사가 유급 | eligibleDays=0, benefitAmount=0, companyAmount=333333, totalReceived=333333 | 급여 0, 회사 333,333, 총 333,333 |
| 본 | TC23 | 배우자 유산·사산 최초 3일·우선지원·월 100만 원 — 하한 223,630 | eligibleDays=3, benefitAmount=223630, companyAmount=0, totalReceived=223630 | 통상 100,000 < 하한 223,630(상한 258,360) → 급여 223,630, 회사 0, 총 223,630 |
| 본 | TC24 | 배우자 유산·사산 최초 3일·그 외 기업 — 회사 100,000 | eligibleDays=0, benefitAmount=0, companyAmount=100000, totalReceived=100000 | 급여 0, 회사 100,000, 총 100,000 |
| 본 | TC25 | 월 통상임금 0원 — 모든 금액 0 | eligibleDays=90, benefitAmount=0, companyAmount=0, totalReceived=0 | 모든 금액 0, benefitEligible=false, effectiveRatePct=0 |
| 본 | TC26 | 쉼표 문자열·잘못된 선택값 보정 | eligibleDays=90, benefitAmount=6750000, companyAmount=1500000, totalReceived=8250000 | leaveType→maternity, companySize→priority, 3,000,000, leaveDays 무시 → TC1과 동일 총 8,250,000 |
| 본 | TC27 | 유산·사산 일수 상한 90 클램프 | eligibleDays=90, benefitAmount=6750000, companyAmount=1500000, totalReceived=8250000 | leaveDays 200→90 → TC13과 동일 총 8,250,000 |
| 본 | TC28 | 유산·사산 일수 하한 10 클램프 | eligibleDays=10, benefitAmount=750000, companyAmount=250000, totalReceived=1000000 | leaveDays 5→10 → TC17과 동일 급여 750,000, 회사 250,000, 총 1,000,000 |
| 본 | TC29 | 월 통상임금 상한 1억 원 클램프 | eligibleDays=90, benefitAmount=6750000, companyAmount=195500000, totalReceived=202250000 | 2억→1억: 통상 300,000,000, 급여 6,750,000, 회사 200,000,000−4,500,000=195,500,000, 총 202,250,000 |
| 본 | TC30 | 음수 월 통상임금 — 0으로 보정 | eligibleDays=30, benefitAmount=0, companyAmount=0, totalReceived=0 | wage 0 → 모든 금액 0 |
| 본 | TC31 | 월 210만 원·우선지원 — 하한 적용·회사 차액 0 | eligibleDays=90, benefitAmount=6708900, companyAmount=0, totalReceived=6708900 | 통상 6,300,000 < 하한 6,708,900 → 급여 6,708,900. 회사 max(0, 4,200,000−4,472,600)=0. 총 6,708,900 |
| 본 | TC32 | 월 223만 7,000원·우선지원 — 하한 바로 위 | eligibleDays=90, benefitAmount=6711000, companyAmount=0, totalReceived=6711000 | 통상 6,711,000(하한 6,708,900 초과, 상한 6,750,000 미만) → 급여 6,711,000, 회사 4,474,000−4,474,000=0, 총 6,711,000 |
| 보충 | SC1 | 월 225만 1원 — 상한 경계 초과 | eligibleDays=90, benefitAmount=6750000, companyAmount=2, totalReceived=6750002 | 통상 6,750,003 > 상한 6,750,000 → 급여 6,750,000(capApplied), 회사 4,500,000−4,500,000=0, 총 6,750,000 |
| 보충 | SC2 | 다태아·그 외 기업·월 200만 원 — 하한 적용 | eligibleDays=45, benefitAmount=3354450, companyAmount=5000000, totalReceived=8354450 | 회사 75일 5,000,000. eligible 45일 통상 3,000,000 < 하한 3,354,450 < 상한 3,375,000 → 급여 3,354,450, 총 8,354,450 |
| 보충 | SC3 | 미숙아·우선지원·월 400만 원 | eligibleDays=100, benefitAmount=7500000, companyAmount=3500000, totalReceived=11000000 | 통상 13,333,333, 급여 7,500,000, 회사 8,000,000−4,500,000=3,500,000, 총 11,000,000 |
| 보충 | SC4 | 월 223만 6,300원·그 외 기업 — 하한 경계 | eligibleDays=30, benefitAmount=2236300, companyAmount=4472600, totalReceived=6708900 | 회사 4,472,600. eligible 30일 통상 2,236,300 = 하한 2,236,300 → 급여 2,236,300(lowerApplied=false), 총 6,708,900 |
| 보충 | SC5 | 유산·사산 60일·우선지원·월 200만 원 — 하한 | eligibleDays=60, benefitAmount=4472600, companyAmount=0, totalReceived=4472600 | 통상 4,000,000 < 하한 4,472,600(상한 4,500,000) → 급여 4,472,600, 회사 0, 총 4,472,600 |
| 보충 | SC6 | 출산전후인데 유산 일수 1 입력 — 무시하고 90일 | eligibleDays=30, benefitAmount=2250000, companyAmount=6000000, totalReceived=8250000 | days 90(leaveDays 무시) → TC7과 동일 총 8,250,000 |
| 보충 | SC7 | 난임 4일·우선지원·월 223만 6,300원 — 하한 298,173 | eligibleDays=4, benefitAmount=298173, companyAmount=0, totalReceived=298173 | 통상 298,173 = 하한 298,173 → 급여 298,173, 회사 0, 총 298,173 |
| 보충 | SC8 | 배우자 20일·우선지원·월 250만 원 — 상한과 차액 | eligibleDays=20, benefitAmount=1666666, companyAmount=0, totalReceived=1666666 | 통상 1,666,666, 하한 1,490,866, 상한 1,722,400 → 급여 1,666,666, 회사 0, 총 1,666,666 |

### 핵심 요약 비교표

**2027 출산전후휴가 급여 상한과 회사 유급 (단태아 90일 기준)**

| 구분 | 우선지원대상기업 | 그 외 기업 | 월 통상임금 300만 원 예시 |
|---|---|---|---|
| 고용보험 지급일수 | 90일 | 61~90일(30일) | 90일 / 30일 |
| 고용보험 상한 | 675만 원 | 225만 원(30일) | 675만 원 / 225만 원 |
| 회사 유급·차액 | 최초 60일 차액 | 최초 60일 통상임금 | 150만 원 / 600만 원 |
| 총 수령액 | 통상임금 범위 | 통상임금 범위 | 825만 원 |
| 최저임금 하한(90일) | 6,708,900원 | 같음 | 6,708,900원 |

### 체크리스트

1. 휴가를 시작한 날의 통상임금(기본급과 고정수당)으로 입력하세요. 성과급처럼 매달 달라지는 급여는 보통 빠집니다.
2. 우선지원대상기업인지 먼저 확인하세요. 회사 규모에 따라 고용보험 지급일수와 회사가 부담하는 금액이 달라집니다.
3. 휴가가 끝난 날 이전 피보험 단위기간 180일 이상과 신청 기간(휴가 시작 1개월 후부터 종료 후 12개월 이내)을 확인하세요.

### FAQ

- **Q. 2027년 출산전후휴가 급여 상한은 얼마인가요?**
  A. 고용노동부고시 제2026-118호에 따라 90일 675만 원, 미숙아 100일 750만 원, 다태아 120일 900만 원입니다. 기간이 짧으면 일수로 계산합니다.
- **Q. 월급 300만 원이면 90일 동안 얼마를 받나요?**
  A. 통상임금 900만 원 중 고용보험 급여는 상한 675만 원이고, 우선지원대상기업은 회사 차액 150만 원을 더해 총 825만 원을 받습니다. 그 외 기업은 회사 600만 원과 고용보험 225만 원을 합쳐 825만 원입니다.
- **Q. 배우자 출산휴가 20일도 급여를 받을 수 있나요?**
  A. 우선지원대상기업 근로자는 20일 상한 1,722,400원을 고용보험에서 받고, 그 외 기업은 회사가 유급 20일을 지급합니다. 통상임금이 상한을 넘으면 차액은 회사가 부담합니다.
- **Q. 난임치료휴가와 배우자 유산·사산휴가는 며칠이 유급인가요?**
  A. 난임치료휴가는 연 6일 중 최초 4일(상한 344,480원), 배우자 유산·사산휴가는 5일 범위 중 최초 3일(상한 258,360원)이 유급입니다. 둘 다 우선지원대상기업 근로자만 고용보험 급여를 받습니다.
- **Q. 최저임금보다 적게 받으면 어떻게 되나요?**
  A. 통상임금이 최저임금 시간급 10,700원보다 낮으면 최저임금을 적용합니다. 월 환산 2,236,300원을 30일로 나눈 금액이 하한이 되어, 90일이면 6,708,900원 이상을 받습니다.

### 주의 문구

- 이 계산기는 근로자(피보험자)가 2027년 1월 1일 이후 휴가를 시작한 경우를 가정하며, 피보험 단위기간 180일 요건과 신청 기간은 충족한 것으로 봅니다.
- 휴가 시작일의 통상임금만 반영합니다. 휴가 중 임금 인상, 회사가 미리 지급한 금품의 공제, 단시간 근로자, 예술인·노무제공자는 별도 기준이 적용될 수 있습니다.
- 실제 지급액은 관할 고용센터의 결정과 고용24 신청 내역으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `totalReceived` — 총 수령액 (고용보험 + 회사)
- 표시 항목: 총 수령액(totalReceived), 고용보험 급여(benefitAmount), 회사 지급분(companyAmount), 고용보험 지급일수(eligibleDays)
- 하단 각주: 비공식 참고용 추정치 · 고용노동부고시 제2026-118호(2027.1.1.~) 기준 (기준일 2027-01-03) / dpick.net/calc/maternity-pay · 디픽넷
- 파일명 패턴: `dpick-maternity-pay-{totalReceived}.png`
- 공유 문구: 출산휴가 급여 고용보험 {benefitAmount}원 + 회사 {companyAmount}원 = 총 {totalReceived}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/parental-leave` 육아휴직 급여 계산기 2027 — 출산휴가 뒤 이어지는 육아휴직 급여(월 상한 250만·200만·160만)를 계산
- `/calc/minwage` 2027 최저임금 계산기 — 최저시급 10,700원과 월 환산 2,236,300원·주휴수당 확인
- `/calc/unemployment` 2027 실업급여 모의계산기 — 휴가 후 이직 시 구직급여와 소정급여일수 계산
- `/calc/salary` 연봉 실수령액 계산기 — 휴가 급여와 4대보험·근로소득세 공제 후 실수령액 비교
- `/calc/annual-leave` 연차수당 계산기 — 출산휴가·육아휴직 기간을 포함한 연차 발생일수 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `MP-LAW-74` | 법제처 국가법령정보센터 | 근로기준법 제74조(임산부의 보호) | 시행 2026. 10. 2. [법률 제21857호, 2026. 8. 4., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=007400&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95&mode=11 | 200 | 8442 |
| `MP-LAW-DEC-43` | 법제처 국가법령정보센터 | 근로기준법 시행령 제43조(유산ㆍ사산휴가의 청구 등) | 시행 2027. 1. 1. [대통령령 제37054호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=004300&lsNm=%EA%B7%BC%EB%A1%9C%EA%B8%B0%EC%A4%80%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 6316 |
| `MP-EEA-18` | 법제처 국가법령정보센터 | 남녀고용평등과 일ㆍ가정 양립 지원에 관한 법률 제18조(출산전후휴가 등에 대한 지원) | 시행 2026. 11. 27. [법률 제21700호, 2026. 5. 26., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001800&lsNm=%EB%82%A8%EB%85%80%EA%B3%A0%EC%9A%A9%ED%8F%89%EB%93%B1%EA%B3%BC%20%EC%9D%BC%E3%86%8D%EA%B0%80%EC%A0%95%20%EC%96%91%EB%A6%BD%20%EC%A7%80%EC%9B%90%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 | 200 | 6329 |
| `MP-EEA-18-2` | 법제처 국가법령정보센터 | 남녀고용평등과 일ㆍ가정 양립 지원에 관한 법률 제18조의2(배우자 출산전후휴가) | 시행 2026. 11. 27. [법률 제21700호, 2026. 5. 26., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001802&lsNm=%EB%82%A8%EB%85%80%EA%B3%A0%EC%9A%A9%ED%8F%89%EB%93%B1%EA%B3%BC%20%EC%9D%BC%E3%86%8D%EA%B0%80%EC%A0%95%20%EC%96%91%EB%A6%BD%20%EC%A7%80%EC%9B%90%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 | 200 | 6151 |
| `MP-EEA-18-3` | 법제처 국가법령정보센터 | 남녀고용평등과 일ㆍ가정 양립 지원에 관한 법률 제18조의3(난임치료휴가) | 시행 2026. 11. 27. [법률 제21700호, 2026. 5. 26., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001803&lsNm=%EB%82%A8%EB%85%80%EA%B3%A0%EC%9A%A9%ED%8F%89%EB%93%B1%EA%B3%BC%20%EC%9D%BC%E3%86%8D%EA%B0%80%EC%A0%95%20%EC%96%91%EB%A6%BD%20%EC%A7%80%EC%9B%90%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 | 200 | 5692 |
| `MP-EEA-18-4` | 법제처 국가법령정보센터 | 남녀고용평등과 일ㆍ가정 양립 지원에 관한 법률 제18조의4(배우자 유산ㆍ사산휴가) | 시행 2026. 11. 27. [법률 제21700호, 2026. 5. 26., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001804&lsNm=%EB%82%A8%EB%85%80%EA%B3%A0%EC%9A%A9%ED%8F%89%EB%93%B1%EA%B3%BC%20%EC%9D%BC%E3%86%8D%EA%B0%80%EC%A0%95%20%EC%96%91%EB%A6%BD%20%EC%A7%80%EC%9B%90%EC%97%90%20%EA%B4%80%ED%95%9C%20%EB%B2%95%EB%A5%A0&mode=11 | 200 | 5669 |
| `MP-EIA-75` | 법제처 국가법령정보센터 | 고용보험법 제75조(출산전후휴가 급여 등) | 시행 2026. 11. 27. [법률 제21699호, 2026. 5. 26., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=007500&lsNm=%EA%B3%A0%EC%9A%A9%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 5930 |
| `MP-EIA-76` | 법제처 국가법령정보센터 | 고용보험법 제76조(지급 기간 등) | 시행 2026. 11. 27. [법률 제21699호, 2026. 5. 26., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=007600&lsNm=%EA%B3%A0%EC%9A%A9%EB%B3%B4%ED%97%98%EB%B2%95&mode=11 | 200 | 6456 |
| `MP-EIA-DEC-12` | 법제처 국가법령정보센터 | 고용보험법 시행령 제12조(우선지원 대상기업의 범위) | 시행 2027. 1. 1. [대통령령 제37052호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001200&lsNm=%EA%B3%A0%EC%9A%A9%EB%B3%B4%ED%97%98%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 8577 |
| `MP-EIA-DEC-101` | 법제처 국가법령정보센터 | 고용보험법 시행령 제101조(출산전후휴가 급여등의 상ㆍ하한액) | 시행 2027. 1. 1. [대통령령 제37052호, 2026. 12. 31., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010100&lsNm=%EA%B3%A0%EC%9A%A9%EB%B3%B4%ED%97%98%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11 | 200 | 6030 |
| `MP-MOEL-2026-118` | 고용노동부 (훈령·예규·고시) | 출산전후휴가 급여등 상한액 고시 — 고용노동부고시 제2026-118호 | 발령 2026. 12. 30. / 시행 2027. 1. 1. / 유효기간 2027. 12. 31. | https://www.moel.go.kr/info/lawinfo/instruction/view.do?bbs_seq=20261201811 | 200 | 260383 |
| `MP-MOEL-2026-118-HWPX` | 고용노동부 (훈령·예규·고시 원문 HWPX) | 출산전후휴가 급여등 상한액 고시 원문 (고용노동부고시 제2026-118호) | 시행 2027. 1. 1. / 유효기간 2027. 12. 31. | https://www.moel.go.kr/common/downloadFile.do?file_seq=20261203683&bbs_seq=20261201811&bbs_id=19&file_ext=hwpx | 200 | 40887 |
| `MP-MW-COMM` | 최저임금위원회 | 최저임금위원회 소식 — 2027년 적용 최저임금 고시 | 등록 2026. 8. 5. | https://www.minimumwage.go.kr/customer/news/view.do?bultnId=4774 | 200 | 38627 |
| `MP-MW-NOTICE` | 법제처 국가법령정보센터 (고용노동부 고시) | 2027년 적용 최저임금 고시 | 시행 2027. 1. 1. [고용노동부고시 제2026-60호, 2026. 8. 5., 제정] | https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000283564 | 200 | 85256 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2027년 상한액 고시(제2026-118호)의 유효기간** — 2027년 12월 31일까지 유효 — 2028년 고시가 나오면 상수 교체 필요 (영향: F5·F6, 후속: 2028년 상한액 고시 발령 시 constants·상한표·FAQ 갱신)
- **우선지원대상기업 판정(시행령 별표 1)** — 업종별 상시 근로자 수 기준 — 계산기는 사용자 선택으로 단순화 (영향: F2·F3, 후속: 업종별 기준 변경 시 입력 도움말 갱신)
- **하한액의 월 통상임금 환산 방식** — 최저임금 월 환산액 2,236,300원을 30일로 나누는 방식 채택 — 관할 고용센터 결정이 우선 (영향: F5·F6, 후속: 고용센터 계산 예시와 다르면 일할 기준 조정)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=82, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 2) 2027 기초생활수급자 선정 기준 계산기 — 중위소득 32·40·48·50%와 생계급여 (`basic-livelihood`)

- **라우트**: `/calc/basic-livelihood` · 영문 `/en/calc/basic-livelihood` · 해시 `#calc-basic-livelihood`
- **seoTitle** (47자): 2027 기초생활수급자 계산기 — 중위소득 32·40·48·50% 선정기준 | 디픽넷
- **seoDescription** (104자): 2027년 기준 중위소득과 기초생활수급자 선정기준을 계산합니다. 생계급여 32%·의료급여 40%·주거급여 48%·교육급여 50%, 가구원 수별 기준과 예상 생계급여, 8인 이상 계산까지.
- **oneLiner**: 가구원 수와 월 소득인정액을 넣으면 2027년 기준 중위소득과 생계급여 32%·의료급여 40%·주거급여 48%·교육급여 50% 선정기준, 예상 생계급여를 계산합니다.
- **본문 글자(공백 제외)**: 1490자 (with spaces 1765) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `householdSize` | 가구원 수 | text | 명 | 4 | 1~12 | 1명부터 12명까지 계산합니다. 8명 이상은 7인 기준에 7인과 6인의 차이를 가구원 수에서 7을 뺀 만큼 더해 계산합니다. |
| `monthlyIncomeAssessed` | 월 소득인정액 | text | 원 | 1500000 | 0~100000000 | 소득평가액과 재산의 소득환산액을 합한 월 소득인정액입니다. 복지로 모의계산이나 주민센터에서 확인한 금액을 넣으세요. |

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_median` | n ≤ 7 ? medianTable[n] : medianTable[7] + (medianTable[7] − medianTable[6]) × (n − 7) | 보건복지부고시 제2026-157호 — 2027년 기준 중위소득 표와 8인 이상 산정식. |
| `F2_threshold` | livelihood = table_L[n]; medical = table_M[n]; housing = table_H[n]; education = table_E[n] (n > 7은 7인 + (7인−6인)×(n−7)) | 생계 32%·의료 40%·주거 48%·교육 50% — 각 고시 표. 4인: 2,217,563 / 2,771,954 / 3,326,345 / 3,464,943. |
| `F3_eligibility` | livelihoodEligible = income ≤ livelihood; medicalEligible = income ≤ medical; housingEligible = income ≤ housing; educationEligible = income ≤ education | 선정기준 이하(≤)이면 해당. 기준을 넘어도 다른 급여 기준 이하이면 그 급여 대상. |
| `F4_benefit` | livelihoodBenefit = livelihoodEligible ? max(0, livelihood − income) : 0 | 국민기초생활 보장법 §8③ — 생계급여 최저보장수준은 생계급여와 소득인정액을 합쳐 생계급여 선정기준 이상. 소득인정액이 기준과 같으면 0원. |
| `F5_gap` | gapToLivelihood = livelihood − income | 양수면 생계급여 예상액, 0이면 경계, 음수면 선정기준 초과액. |
| `F6_pct` | incomePctOfMedian = round2(income ÷ medianIncome × 100); eligibleBenefitCount = 해당 급여 개수(0~4) | 소득인정액이 기준 중위소득의 몇 %인지와 해당 급여 수. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 1인 가구·소득인정액 0원 — 생계급여 전액 | monthlyIncomeAssessed=0, medianIncome=2736042, livelihoodThreshold=875533, eligibleBenefitCount=4, livelihoodBenefit=875533 | 중위 2,736,042, 생계 875,533, 의료 1,094,417, 주거 1,313,300, 교육 1,368,021 → 생계급여 875,533, 해당 4개 |
| 본 | TC2 | 4인 가구·소득인정액 150만 원 — 생계급여 717,563 | monthlyIncomeAssessed=1500000, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=4, livelihoodBenefit=717563 | 중위 6,929,885, 생계 2,217,563−1,500,000=717,563, 해당 4개, 비율 21.65% |
| 본 | TC3 | 4인 가구·소득인정액 정확히 생계급여 기준(2,217,563) | monthlyIncomeAssessed=2217563, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=4, livelihoodBenefit=0 | 이하이므로 생계급여 대상이지만 급여 0원, gap 0, 해당 4개 |
| 본 | TC4 | 4인 가구·2,217,564원 — 생계급여 탈락(1원 초과) | monthlyIncomeAssessed=2217564, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=3, livelihoodBenefit=0 | 생계급여 0원, gap −1, 의료·주거·교육 해당 → 3개. incomeAssessed 2,217,564 유지 |
| 본 | TC5 | 4인 가구·정확히 의료급여 기준(2,771,954) | monthlyIncomeAssessed=2771954, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=3, livelihoodBenefit=0 | 생계 탈락, 의료 해당, 주거·교육 해당 → 3개, 급여 0 |
| 본 | TC6 | 4인 가구·2,771,955원 — 의료급여 탈락 | monthlyIncomeAssessed=2771955, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=2, livelihoodBenefit=0 | 주거·교육만 해당 → 2개, 급여 0 |
| 본 | TC7 | 4인 가구·정확히 주거급여 기준(3,326,345) | monthlyIncomeAssessed=3326345, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=2, livelihoodBenefit=0 | 주거·교육 해당 → 2개 |
| 본 | TC8 | 4인 가구·3,326,346원 — 주거급여 탈락 | monthlyIncomeAssessed=3326346, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=1, livelihoodBenefit=0 | 교육급여만 해당 → 1개 |
| 본 | TC9 | 4인 가구·정확히 교육급여 기준(3,464,943) | monthlyIncomeAssessed=3464943, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=1, livelihoodBenefit=0 | 교육급여 해당 → 1개, 급여 0, 비율 50.0% |
| 본 | TC10 | 4인 가구·3,464,944원 — 모든 급여 탈락, 입력 소득 유지 | monthlyIncomeAssessed=3464944, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=0, livelihoodBenefit=0 | 해당 0개, 급여 0, gap −1,247,381, incomeAssessed 3,464,944 유지 |
| 본 | TC11 | 4인 가구·소득인정액 0원 — 생계급여 2,217,563 | monthlyIncomeAssessed=0, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=4, livelihoodBenefit=2217563 | 생계급여 2,217,563, 해당 4개, 비율 0% |
| 본 | TC12 | 2인 가구·정확히 생계급여 기준(1,433,806) | monthlyIncomeAssessed=1433806, medianIncome=4480645, livelihoodThreshold=1433806, eligibleBenefitCount=4, livelihoodBenefit=0 | 생계급여 대상, 급여 0, 해당 4개 |
| 본 | TC13 | 2인 가구·1,433,807원 — 생계급여 탈락 | monthlyIncomeAssessed=1433807, medianIncome=4480645, livelihoodThreshold=1433806, eligibleBenefitCount=3, livelihoodBenefit=0 | 의료·주거·교육 해당 → 3개 |
| 본 | TC14 | 3인 가구·소득인정액 250만 원 — 주거·교육만 | monthlyIncomeAssessed=2500000, medianIncome=5718091, livelihoodThreshold=1829789, eligibleBenefitCount=2, livelihoodBenefit=0 | 생계 1,829,789·의료 2,287,236 탈락, 주거 2,744,684·교육 2,859,046 해당 → 2개 |
| 본 | TC15 | 5인 가구·소득인정액 400만 원 — 교육급여만 | monthlyIncomeAssessed=4000000, medianIncome=8063019, livelihoodThreshold=2580166, eligibleBenefitCount=1, livelihoodBenefit=0 | 중위 8,063,019, 생계 2,580,166, 의료 3,225,208, 주거 3,870,249 탈락, 교육 4,031,510 해당 → 1개 |
| 본 | TC16 | 6인 가구·소득인정액 300만 원 — 생계 탈락·나머지 3개 | monthlyIncomeAssessed=3000000, medianIncome=9129201, livelihoodThreshold=2921344, eligibleBenefitCount=3, livelihoodBenefit=0 | 생계 2,921,344 탈락, 의료 3,651,680·주거 4,382,016·교육 4,564,601 해당 → 3개 |
| 본 | TC17 | 7인 가구·소득인정액 500만 원 — 교육급여만 | monthlyIncomeAssessed=5000000, medianIncome=10152665, livelihoodThreshold=3248853, eligibleBenefitCount=1, livelihoodBenefit=0 | 교육 5,076,333 해당 → 1개, 급여 0 |
| 본 | TC18 | 7인 가구·정확히 생계급여 기준(3,248,853) | monthlyIncomeAssessed=3248853, medianIncome=10152665, livelihoodThreshold=3248853, eligibleBenefitCount=4, livelihoodBenefit=0 | 생계급여 대상·급여 0, 해당 4개 |
| 본 | TC19 | 8인 가구·소득인정액 150만 원 — 8인 이상 산정식 | monthlyIncomeAssessed=1500000, medianIncome=11176129, livelihoodThreshold=3576362, eligibleBenefitCount=4, livelihoodBenefit=2076362 | 중위 11,176,129, 생계 3,576,362, 급여 2,076,362, 해당 4개, 비율 13.42% |
| 본 | TC20 | 8인 가구·정확히 생계급여 기준(3,576,362) | monthlyIncomeAssessed=3576362, medianIncome=11176129, livelihoodThreshold=3576362, eligibleBenefitCount=4, livelihoodBenefit=0 | 생계급여 대상·급여 0, 해당 4개 |
| 본 | TC21 | 9인 가구·소득인정액 400만 원 — 의료·주거·교육 | monthlyIncomeAssessed=4000000, medianIncome=12199593, livelihoodThreshold=3903871, eligibleBenefitCount=3, livelihoodBenefit=0 | 중위 12,199,593, 생계 3,903,871 탈락, 의료 4,879,838·주거 5,855,805·교육 6,099,797 해당 → 3개 |
| 본 | TC22 | 10인 가구·소득인정액 600만 원 — 교육급여만 | monthlyIncomeAssessed=6000000, medianIncome=13223057, livelihoodThreshold=4231380, eligibleBenefitCount=2, livelihoodBenefit=0 | 중위 13,223,057, 주거 6,347,068 초과, 교육 6,611,529 해당 → 1개 |
| 본 | TC23 | 12인 가구·소득인정액 100만 원 — 최대 가구원 수 | monthlyIncomeAssessed=1000000, medianIncome=15269985, livelihoodThreshold=4886398, eligibleBenefitCount=4, livelihoodBenefit=3886398 | 중위 15,269,985, 생계 4,886,398−1,000,000=3,886,398, 해당 4개, 비율 6.55% |
| 본 | TC24 | 가구원 수 0 → 1명으로 보정 | monthlyIncomeAssessed=0, medianIncome=2736042, livelihoodThreshold=875533, eligibleBenefitCount=4, livelihoodBenefit=875533 | 1인 가구와 동일 — 중위 2,736,042, 생계급여 875,533 |
| 본 | TC25 | 가구원 수 20 → 12명으로 클램프 | monthlyIncomeAssessed=1000000, medianIncome=15269985, livelihoodThreshold=4886398, eligibleBenefitCount=4, livelihoodBenefit=3886398 | 12인 가구와 동일 — 중위 15,269,985, 생계급여 3,886,398 |
| 본 | TC26 | 음수 소득인정액 → 0 | monthlyIncomeAssessed=0, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=4, livelihoodBenefit=2217563 | 소득 0 → 생계급여 2,217,563, 해당 4개 |
| 본 | TC27 | 쉼표 문자열 소득 2,500,000 — 4인 의료·주거·교육 | monthlyIncomeAssessed=2500000, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=3, livelihoodBenefit=0 | 2,500,000 → 생계 탈락, 의료·주거·교육 해당 → 3개, 비율 36.08% |
| 본 | TC28 | 소득인정액 상한 1억 원 — 모든 급여 탈락 | monthlyIncomeAssessed=100000000, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=0, livelihoodBenefit=0 | 해당 0개, 급여 0, incomeAssessed 100,000,000 유지, 비율 1443.03% |
| 본 | TC29 | 4인 가구·소득인정액 1원 — 모든 급여 해당 | monthlyIncomeAssessed=1, medianIncome=6929885, livelihoodThreshold=2217563, eligibleBenefitCount=4, livelihoodBenefit=2217562 | 생계급여 2,217,562, 해당 4개, 비율 0% |
| 본 | TC30 | 6인 가구·정확히 생계급여 기준(2,921,344) | monthlyIncomeAssessed=2921344, medianIncome=9129201, livelihoodThreshold=2921344, eligibleBenefitCount=4, livelihoodBenefit=0 | 생계급여 대상·급여 0, 해당 4개 |
| 본 | TC31 | 6인 가구·2,921,345원 — 생계급여 탈락 | monthlyIncomeAssessed=2921345, medianIncome=9129201, livelihoodThreshold=2921344, eligibleBenefitCount=3, livelihoodBenefit=0 | 의료·주거·교육 해당 → 3개 |
| 본 | TC32 | 1인 가구·정확히 생계급여 기준(875,533) | monthlyIncomeAssessed=875533, medianIncome=2736042, livelihoodThreshold=875533, eligibleBenefitCount=4, livelihoodBenefit=0 | 생계급여 대상·급여 0, 해당 4개 |
| 본 | TC33 | 1인 가구·875,534원 — 생계급여 탈락 | monthlyIncomeAssessed=875534, medianIncome=2736042, livelihoodThreshold=875533, eligibleBenefitCount=3, livelihoodBenefit=0 | 의료·주거·교육 해당 → 3개 |
| 보충 | SC1 | 3인 가구·소득 0원 — 생계급여 1,829,789 | monthlyIncomeAssessed=0, medianIncome=5718091, livelihoodThreshold=1829789, eligibleBenefitCount=4, livelihoodBenefit=1829789 | 생계급여 1,829,789, 해당 4개 |
| 보충 | SC2 | 5인 가구·정확히 의료급여 기준(3,225,208) | monthlyIncomeAssessed=3225208, medianIncome=8063019, livelihoodThreshold=2580166, eligibleBenefitCount=3, livelihoodBenefit=0 | 생계 탈락, 의료·주거·교육 해당 → 3개 |
| 보충 | SC3 | 5인 가구·3,225,209원 — 의료급여 탈락 | monthlyIncomeAssessed=3225209, medianIncome=8063019, livelihoodThreshold=2580166, eligibleBenefitCount=2, livelihoodBenefit=0 | 주거·교육 해당 → 2개 |
| 보충 | SC4 | 7인 가구·정확히 의료급여 기준(4,061,066) | monthlyIncomeAssessed=4061066, medianIncome=10152665, livelihoodThreshold=3248853, eligibleBenefitCount=3, livelihoodBenefit=0 | 의료·주거·교육 해당 → 3개 |
| 보충 | SC5 | 7인 가구·정확히 주거급여 기준(4,873,279) | monthlyIncomeAssessed=4873279, medianIncome=10152665, livelihoodThreshold=3248853, eligibleBenefitCount=2, livelihoodBenefit=0 | 주거·교육 해당 → 2개 |
| 보충 | SC6 | 11인 가구·소득인정액 300만 원 — 전부 해당 | monthlyIncomeAssessed=3000000, medianIncome=14246521, livelihoodThreshold=4558889, eligibleBenefitCount=4, livelihoodBenefit=1558889 | 중위 14,246,521, 생계 4,558,889, 급여 1,558,889, 해당 4개, 비율 21.06% |

### 핵심 요약 비교표

**2027 가구원 수별 기준 중위소득과 급여별 선정기준 (월, 원)**

| 구분 | 1인 | 2인 | 4인 | 7인 |
|---|---|---|---|---|
| 기준 중위소득 | 2,736,042 | 4,480,645 | 6,929,885 | 10,152,665 |
| 생계급여 32% | 875,533 | 1,433,806 | 2,217,563 | 3,248,853 |
| 의료급여 40% | 1,094,417 | 1,792,258 | 2,771,954 | 4,061,066 |
| 주거급여 48% | 1,313,300 | 2,150,710 | 3,326,345 | 4,873,279 |
| 교육급여 50% | 1,368,021 | 2,240,323 | 3,464,943 | 5,076,333 |

### 체크리스트

1. 소득인정액은 소득평가액과 재산의 소득환산액을 합친 금액입니다. 근로소득·재산·부채를 반영해 복지로 모의계산으로 먼저 확인하세요.
2. 급여별 선정기준은 서로 달라, 생계급여에서 탈락해도 의료·주거·교육급여 대상이 될 수 있습니다.
3. 부양의무자 기준과 실제 소득인정액 산정은 관할 주민센터와 복지로 상담으로 확인하세요.

### FAQ

- **Q. 2027년 4인 가구 기준 중위소득은 얼마인가요?**
  A. 4인 가구 기준 중위소득은 월 6,929,885원으로 2026년 6,494,738원보다 6.70% 올랐습니다. 1인 가구는 2,736,042원입니다.
- **Q. 생계급여는 얼마까지 받을 수 있나요?**
  A. 4인 가구 생계급여 선정기준은 2,217,563원입니다. 소득인정액이 0원이면 최대 2,217,563원을 받고, 소득인정액이 150만 원이면 717,563원을 받습니다.
- **Q. 소득이 조금 넘으면 모든 급여를 못 받나요?**
  A. 아닙니다. 생계급여 기준을 넘어도 의료급여 40%·주거급여 48%·교육급여 50% 기준 이하이면 해당 급여를 받을 수 있습니다.
- **Q. 8인 이상 가구는 기준이 어떻게 정해지나요?**
  A. 7인 가구 기준에 7인과 6인 기준의 차이를 가구원 수에서 7을 뺀 만큼 더합니다. 8인 가구 생계급여 선정기준은 3,576,362원입니다.
- **Q. 교육급여로 무엇을 받나요?**
  A. 선정기준 이하이면 초등학생 교육활동지원비 513,000원, 중학생 714,000원, 고등학생 945,000원을 연 1회 받고, 고등학생은 교과서·입학금·수업료도 지원받습니다.

### 주의 문구

- 이 계산기는 가구원 수와 월 소득인정액만으로 선정기준 해당 여부와 생계급여 예상액을 계산합니다. 소득평가액·재산 환산·부양의무자 기준은 반영하지 않습니다.
- 소득인정액은 실제 소득과 재산·부채에 따라 달라지므로 복지로 모의계산과 주민센터 확인이 필요합니다.
- 기준 중위소득과 선정기준은 매년 고시로 바뀌며, 2027년 기준은 2027년 1월 1일부터 적용됩니다.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `livelihoodBenefit` — 예상 생계급여
- 표시 항목: 예상 생계급여(livelihoodBenefit), 기준 중위소득(medianIncome), 생계급여 기준(32%)(livelihoodThreshold), 해당 급여 수(eligibleBenefitCount)
- 하단 각주: 비공식 참고용 · 보건복지부고시 제2026-157호(2027.1.1. 시행) 기준 (기준일 2027-01-03) / dpick.net/calc/basic-livelihood · 디픽넷
- 파일명 패턴: `dpick-basic-livelihood-{livelihoodBenefit}.png`
- 공유 문구: {householdSize}인 가구 · 2027 생계급여 기준 {livelihoodThreshold}원 → 예상 생계급여 {livelihoodBenefit}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/unemployment` 2027 실업급여 모의계산기 — 생계급여와 함께 확인하는 구직급여와 소정급여일수
- `/calc/medical-bill` 병원비 본인부담금·실손보험 계산기 — 의료급여 대상일 때 병원비 본인부담과 실손 보상 비교
- `/calc/electricity` 전기요금 누진제 계산기 — 생계급여 수급 가구의 월 전기요금과 복지 할인 확인
- `/calc/living-cost` 한국 한 달 생활비 계산기 — 월 소득인정액과 실제 생활비를 함께 점검
- `/calc/year-end-refund` 2026년 귀속 연말정산 환급액 계산기 — 근로소득이 있는 가구의 연말정산 환급액 확인

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `BL-LAW-2` | 법제처 국가법령정보센터 | 국민기초생활 보장법 제2조(정의) | 시행 2025. 10. 1. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000200&lsNm=%EA%B5%AD%EB%AF%BC%EA%B8%B0%EC%B4%88%EC%83%9D%ED%99%9C%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 7031 |
| `BL-LAW-6` | 법제처 국가법령정보센터 | 국민기초생활 보장법 제6조(최저보장수준의 결정 등) | 시행 2025. 10. 1. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000600&lsNm=%EA%B5%AD%EB%AF%BC%EA%B8%B0%EC%B4%88%EC%83%9D%ED%99%9C%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 5201 |
| `BL-LAW-7` | 법제처 국가법령정보센터 | 국민기초생활 보장법 제7조(급여의 종류) | 시행 2025. 10. 1. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000700&lsNm=%EA%B5%AD%EB%AF%BC%EA%B8%B0%EC%B4%88%EC%83%9D%ED%99%9C%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 5722 |
| `BL-LAW-8` | 법제처 국가법령정보센터 | 국민기초생활 보장법 제8조(생계급여의 내용 등) | 시행 2025. 10. 1. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000800&lsNm=%EA%B5%AD%EB%AF%BC%EA%B8%B0%EC%B4%88%EC%83%9D%ED%99%9C%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 5937 |
| `BL-LAW-12` | 법제처 국가법령정보센터 | 국민기초생활 보장법 제12조(교육급여) | 시행 2025. 10. 1. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001200&lsNm=%EA%B5%AD%EB%AF%BC%EA%B8%B0%EC%B4%88%EC%83%9D%ED%99%9C%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 5631 |
| `BL-LAW-12-3` | 법제처 국가법령정보센터 | 국민기초생활 보장법 제12조의3(의료급여) | 시행 2025. 10. 1. [법률 제21065호, 2025. 10. 1., 타법개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=001203&lsNm=%EA%B5%AD%EB%AF%BC%EA%B8%B0%EC%B4%88%EC%83%9D%ED%99%9C%20%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 | 200 | 5178 |
| `BL-HOUSING-LAW-5` | 법제처 국가법령정보센터 | 주거급여법 제5조(수급권자의 범위) | 시행 2023. 10. 19. [법률 제19390호, 2023. 4. 18., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=000500&lsNm=%EC%A3%BC%EA%B1%B0%EA%B8%89%EC%97%AC%EB%B2%95&mode=11 | 200 | 4817 |
| `BL-MOHW-2026-157` | 법제처 국가법령정보센터 (보건복지부 고시) | 기준 중위소득, 생계급여ㆍ의료급여의 수급자 선정기준 및 최저보장수준 — 보건복지부고시 제2026-157호 (본문) | 시행 2027. 1. 1. [보건복지부고시 제2026-157호, 2026. 7. 29., 전부개정] | https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000283464 | 200 | 15544 |
| `BL-MOHW-2026-157-P` | 법제처 국가법령정보센터 (보건복지부 고시) | 기준 중위소득, 생계급여ㆍ의료급여의 수급자 선정기준 및 최저보장수준 — 고시 게시면 | 시행 2027. 1. 1. [보건복지부고시 제2026-157호, 2026. 7. 29., 전부개정] | https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000283464 | 200 | 85867 |
| `BL-MOHW-MEDIAN` | 보건복지부 | 기준 중위소득 (2021~2027년 가구원 수별 기준 중위소득) | 확인 2027-01-03 (최종수정 2025-09-30) | https://mohw.go.kr/menu.es?mid=a10708010900 | 200 | 117754 |
| `BL-MOHW-PRESS` | 보건복지부 | 내년 기준 중위소득 6.70% 역대 최대 인상 — 제80차 중앙생활보장위원회(2026. 7. 28.) | 행사일 2026. 7. 28. | https://www.mohw.go.kr/gallery.es?act=view&bid=0003&list_no=380303&mid=a10605040000 | 200 | 124339 |
| `BL-MOLIT-2026-455` | 법제처 국가법령정보센터 (국토교통부 고시) | 2027년 주거급여 선정기준 및 최저보장수준 — 국토교통부고시 제2026-455호 (본문) | 시행 2027. 1. 1. [국토교통부고시 제2026-455호, 2026. 8. 31., 제정] | https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000284670 | 200 | 7948 |
| `BL-MOLIT-455-PDF` | 법제처 국가법령정보센터 (국토교통부 고시 PDF) | 2027년 주거급여 선정기준 및 최저보장수준 제정고시안 (PDF) | 시행 2027. 1. 1. | https://www.law.go.kr/LSW/flDownload.do?flSeq=168989183 | 200 | 126557 |
| `BL-MOE-2026-21` | 교육부 | 「2027년 교육급여의 선정기준 및 최저보장수준」 고시 알림 — 교육부고시 제2026-21호 | 등록 2026. 9. 18. / 시행 2027. 1. 1. | https://www.moe.go.kr/boardCnts/viewRenew.do?boardID=141&boardSeq=107233&lev=0 | 200 | 162619 |
| `BL-MOE-2026-21-PDF` | 교육부 (고시 PDF) | 2027년 교육급여의 선정기준 및 최저보장수준 (교육부고시 제2026-21호) | 시행 2027. 1. 1. (최저보장수준 2027. 3. 1.) | https://www.moe.go.kr/boardCnts/fileDown.do?fileSeq=f33146becaea3d2da6079fa649a187f7&m=040401&s=moe | 200 | 97738 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **2028년 기준 중위소득·선정기준 고시** — 매년 8월 1일까지 다음 연도 기준 공표 — 2027년 고시까지만 반영 (영향: 모든 기준표, 후속: 2027년 8월 새 고시 발표 시 표·FAQ·테스트 갱신)
- **2027년 주거급여 48%·교육급여 50%** — 주거급여법 최저 43% 이상 범위에서 고시 48%, 교육급여법 50% 이상 — 각 부처 고시로 확정 (영향: F2, 후속: 고시 개정 시 기준표 교체)
- **소득인정액 산정·부양의무자 기준** — 계산기 범위 밖 — 사용자가 산정한 소득인정액을 입력 (영향: 입력, 후속: 복지로 모의계산·주민센터 상담 안내 유지)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=66, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3) 2027 국민연금 조기수령·연기연금 계산기 — 70~94% 감액, 최대 36% 가산 (`nps-timing`)

- **라우트**: `/calc/nps-timing` · 영문 `/en/calc/nps-timing` · 해시 `#calc-nps-timing`
- **seoTitle** (46자): 2027 국민연금 조기수령·연기 계산기 — 감액 70~94%·가산 36% | 디픽넷
- **seoDescription** (99자): 국민연금 조기수령 감액(70~94%)과 연기연금 가산(월 0.6%, 최대 36%)을 계산합니다. 출생연도별 지급개시연령 60~65세, 10원 절사 월 연금액, 손익분기 나이까지.
- **oneLiner**: 출생연도 구간과 지급개시연령 기준 월 연금액, 수령 시기를 넣으면 조기 감액률(70~94%)·연기 가산률(최대 136%), 10원 절사 월 연금액과 손익분기 나이를 계산합니다.
- **본문 글자(공백 제외)**: 1380자 (with spaces 1704) · 문단 10 · FAQ 5 · 체크리스트 3 · 표 1

### 입력 필드

| name | label | type | unit | default | min~max | help |
|---|---|---|---|---|---|---|
| `birthBand` | 출생연도 구간 (지급개시연령) | segment | - | 69plus | -~- | 출생연도에 따라 노령연금 지급개시연령이 60~65세로 올라갑니다. 일반 가입자 기준이며 특수직종근로자는 별도입니다. |
| `monthlyPension` | 개시연령 기준 월 노령연금액 (부양가족연금 제외) | text | 원 | 1000000 | 0~10000000 | 국민연금공단 예상연금월액에서 부양가족연금을 뺀 금액을 넣으세요. 조기 감액과 연기 가산은 부양가족연금을 제외한 노령연금액에 적용됩니다. |
| `timingYears` | 수령 시기 (개시연령 대비 연수) | text | 년 | 0 | -5~5 | 음수는 조기수령(예: -5는 5년 앞당김), 0은 개시연령, 양수는 연기(예: +3은 3년 연기)입니다. 최대 5년까지 입력할 수 있습니다. |
| `delayMonths` | 같은 구간에서 추가 지연 개월 (0~11) | text | 개월 | 0 | 0~11 | 조기수령은 연령도달일이 속한 달의 다음 달 이후 청구할 때 1개월마다 0.5%를 더하고, 연기는 매 1개월마다 0.6%를 더합니다. 5년 연기(60개월)를 넘으면 60개월로 잘립니다. |

- `birthBand` 선택값: le52=1952년생 이하 · 60세 / 53-56=1953~1956년생 · 61세 / 57-60=1957~1960년생 · 62세 / 61-64=1961~1964년생 · 63세 / 65-68=1965~1968년생 · 64세 / 69plus=1969년생 이후 · 65세

### 공식

| id | 식 | 비고 |
|---|---|---|
| `F1_baseAge` | baseAge = {1952년생 이하 60, 1953~56 61, 1957~60 62, 1961~64 63, 1965~68 64, 1969년생~ 65} | 국민연금법 §61 및 부칙(법률 제8541호) — 출생연도별 노령연금 지급개시연령. |
| `F2_rate` | 조기(timingYears<0): permille = 1000 − 60×(−timingYears) + 5×delayMonths; 개시연령: 1000 + 6×delayMonths; 연기(timingYears>0): defer = min(60, 12×timingYears + delayMonths), permille = 1000 + 6×defer | 국민연금법 §63②(조기 700~940, 1개월 5 가산)·§62②(연기 1개월 6 가산, 60개월 한도). |
| `F3_amount` | base10 = floor10(monthlyPension); monthlyPension = floor10(base10 × permille ÷ 1000) | 국민연금법 §117 — 10원 미만 단수는 국고금 관리법 준용(절사). |
| `F4_diff` | monthlyDifference = monthlyPension − base10; annualPension = monthlyPension × 12; total20Years = monthlyPension × 240 | 개시연령 수령 대비 월 차이, 연간·20년 단순 누적액. |
| `F5_breakeven_early` | leadMonths = 12×earlyYears − delayMonths; t = permille × leadMonths ÷ (1000 − permille); breakEvenAge = baseAge + t ÷ 12 | 조기수령 누적액이 개시연령 수령 누적액과 같아지는 나이. |
| `F6_breakeven_defer` | t = permille × deferMonths ÷ (permille − 1000); breakEvenAge = baseAge + t ÷ 12 | 연기 가산분이 연기 기간 미수령액을 메우는 나이. 개시연령 수령은 해당 없음. |

### 검산 테스트 케이스

| 구분 | id | 시나리오 | 결과(발췌) | 앵커 |
|---|---|---|---|---|
| 본 | TC1 | 65세 개시·월 100만 원·5년 조기수령 — 70% | monthlyPensionBase=1000000, appliedRatePct=70.0, monthlyPension=700000, monthlyDifference=-300000, breakEvenAgeYears=76.7 | permille 700, 월 700,000, 차이 −300,000, 연 8,400,000, 20년 168,000,000, 손익분기 76.7세 |
| 본 | TC2 | 5년 조기 2 — 4년 조기 760 | monthlyPensionBase=1000000, appliedRatePct=76.0, monthlyPension=760000, monthlyDifference=-240000, breakEvenAgeYears=77.7 | permille 760, 월 760,000, 손익분기 77.7세 |
| 본 | TC3 | 3년 조기 — 820 | monthlyPensionBase=1000000, appliedRatePct=82.0, monthlyPension=820000, monthlyDifference=-180000, breakEvenAgeYears=78.7 | permille 820, 월 820,000, 손익분기 78.7세 |
| 본 | TC4 | 2년 조기 — 880 | monthlyPensionBase=1000000, appliedRatePct=88.0, monthlyPension=880000, monthlyDifference=-120000, breakEvenAgeYears=79.7 | permille 880, 월 880,000, 손익분기 79.7세 |
| 본 | TC5 | 1년 조기 — 940 | monthlyPensionBase=1000000, appliedRatePct=94.0, monthlyPension=940000, monthlyDifference=-60000, breakEvenAgeYears=80.7 | permille 940, 월 940,000, 손익분기 80.7세 |
| 본 | TC6 | 개시연령 정상수령 — 100% | monthlyPensionBase=1000000, appliedRatePct=100.0, monthlyPension=1000000, monthlyDifference=0, breakEvenAgeYears=0.0 | permille 1000, 월 1,000,000, 차이 0, 20년 240,000,000, breakEvenApplicable=false·0 |
| 본 | TC7 | 1년 연기 — 107.2% | monthlyPensionBase=1000000, appliedRatePct=107.2, monthlyPension=1072000, monthlyDifference=72000, breakEvenAgeYears=79.9 | deferMonths 12, permille 1072, 월 1,072,000, 손익분기 79.9세 |
| 본 | TC8 | 2년 연기 — 114.4% | monthlyPensionBase=1000000, appliedRatePct=114.4, monthlyPension=1144000, monthlyDifference=144000, breakEvenAgeYears=80.9 | deferMonths 24, permille 1144, 월 1,144,000, 손익분기 80.9세 |
| 본 | TC9 | 3년 연기 — 121.6% | monthlyPensionBase=1000000, appliedRatePct=121.6, monthlyPension=1216000, monthlyDifference=216000, breakEvenAgeYears=81.9 | deferMonths 36, permille 1216, 월 1,216,000, 손익분기 81.9세 |
| 본 | TC10 | 4년 연기 — 128.8% | monthlyPensionBase=1000000, appliedRatePct=128.8, monthlyPension=1288000, monthlyDifference=288000, breakEvenAgeYears=82.9 | deferMonths 48, permille 1288, 월 1,288,000, 손익분기 82.9세 |
| 본 | TC11 | 5년 연기 — 136% 최대 | monthlyPensionBase=1000000, appliedRatePct=136.0, monthlyPension=1360000, monthlyDifference=360000, breakEvenAgeYears=83.9 | deferMonths 60, permille 1360, 월 1,360,000, 차이 +360,000, 손익분기 83.9세 |
| 본 | TC12 | 5년 연기+3개월 — 60개월로 상한 절단 | monthlyPensionBase=1000000, appliedRatePct=136.0, monthlyPension=1360000, monthlyDifference=360000, breakEvenAgeYears=83.9 | raw 63 → deferMonths 60, cappedDeferral=true, TC11과 동일 월 1,360,000 |
| 본 | TC13 | 개시연령+6개월 지연 — 연기로 103.6% | monthlyPensionBase=1000000, appliedRatePct=103.6, monthlyPension=1036000, monthlyDifference=36000, breakEvenAgeYears=79.4 | deferMonths 6, permille 1036, 월 1,036,000, category deferred, 손익분기 79.4세 |
| 본 | TC14 | 5년 조기+11개월 지연 — 75.5% | monthlyPensionBase=1000000, appliedRatePct=75.5, monthlyPension=755000, monthlyDifference=-245000, breakEvenAgeYears=77.6 | permille 700+55=755, 월 755,000, leadMonths 49, 손익분기 77.6세 |
| 본 | TC15 | 1년 조기+11개월 지연 — 99.5% | monthlyPensionBase=1000000, appliedRatePct=99.5, monthlyPension=995000, monthlyDifference=-5000, breakEvenAgeYears=81.6 | permille 940+55=995, 월 995,000, leadMonths 1, 손익분기 81.6세 |
| 본 | TC16 | 1953~1956년생(61세)·월 150만 원·5년 조기 | monthlyPensionBase=1500000, appliedRatePct=70.0, monthlyPension=1050000, monthlyDifference=-450000, breakEvenAgeYears=72.7 | permille 700, 월 1,050,000, 손익분기 72.7세 |
| 본 | TC17 | 1961~1964년생(63세)·월 200만 원·3년 연기+4개월 | monthlyPensionBase=2000000, appliedRatePct=124.0, monthlyPension=2480000, monthlyDifference=480000, breakEvenAgeYears=80.2 | deferMonths 40, permille 1240, 월 2,480,000, 손익분기 80.2세 |
| 본 | TC18 | 1952년생 이하(60세)·월 1,234,567원·2년 조기 — 10원 절사 | monthlyPensionBase=1234560, appliedRatePct=88.0, monthlyPension=1086410, monthlyDifference=-148150, breakEvenAgeYears=74.7 | base10 1,234,560, permille 880, 월 1,086,410, 차이 −148,150, 손익분기 74.7세 |
| 본 | TC19 | 1957~1960년생(62세)·월 999,999원·정상수령 | monthlyPensionBase=999990, appliedRatePct=100.0, monthlyPension=999990, monthlyDifference=0, breakEvenAgeYears=0.0 | base10 999,990, 월 999,990, 차이 0, breakEvenApplicable=false |
| 본 | TC20 | 1965~1968년생(64세)·월 1,000만 원·11개월 연기 | monthlyPensionBase=10000000, appliedRatePct=106.6, monthlyPension=10660000, monthlyDifference=660000, breakEvenAgeYears=78.8 | permille 1066, 월 10,660,000, 손익분기 78.8세 |
| 본 | TC21 | 월 연금 0원·5년 조기 — 금액 0, 지급률·손익분기 유지 | monthlyPensionBase=0, appliedRatePct=70.0, monthlyPension=0, monthlyDifference=0, breakEvenAgeYears=76.7 | 월 0, 차이 0, 연 0, 20년 0, permille 700, 손익분기 76.7세 |
| 본 | TC22 | 쉼표 문자열·잘못된 값 보정 | monthlyPensionBase=1000000, appliedRatePct=100.0, monthlyPension=1000000, monthlyDifference=0, breakEvenAgeYears=0.0 | band→69plus, 1,000,000, timing 0, delay 0 → TC6과 동일 |
| 본 | TC23 | 수령 시기 -9 → -5 클램프 | monthlyPensionBase=1000000, appliedRatePct=70.0, monthlyPension=700000, monthlyDifference=-300000, breakEvenAgeYears=76.7 | timing -5 → TC1과 동일 월 700,000 |
| 본 | TC24 | 수령 시기 +9 → +5 클램프 | monthlyPensionBase=1000000, appliedRatePct=136.0, monthlyPension=1360000, monthlyDifference=360000, breakEvenAgeYears=83.9 | timing +5 → TC11과 동일 월 1,360,000 |
| 본 | TC25 | 추가 지연 20개월 → 11 클램프·5년 연기 상한 | monthlyPensionBase=1000000, appliedRatePct=136.0, monthlyPension=1360000, monthlyDifference=360000, breakEvenAgeYears=83.9 | delay 11, raw 71 → defer 60, cappedDeferral=true, 월 1,360,000 |
| 본 | TC26 | 소수 연수 0 방향 절단(-2.9 → -2) | monthlyPensionBase=1000000, appliedRatePct=88.0, monthlyPension=880000, monthlyDifference=-120000, breakEvenAgeYears=79.7 | timing -2 → TC4와 동일 월 880,000 |
| 본 | TC27 | 월 1,000,005원 — 10원 미만 절사 | monthlyPensionBase=1000000, appliedRatePct=100.0, monthlyPension=1000000, monthlyDifference=0, breakEvenAgeYears=0.0 | base10 1,000,000, 월 1,000,000, 차이 0 |
| 본 | TC28 | 개시연령+1개월 — 100.6% | monthlyPensionBase=1000000, appliedRatePct=100.6, monthlyPension=1006000, monthlyDifference=6000, breakEvenAgeYears=79.0 | permille 1006, 월 1,006,000, 손익분기 79.0세 |
| 본 | TC29 | 1965~1968년생(64세)·5년 조기 | monthlyPensionBase=1000000, appliedRatePct=70.0, monthlyPension=700000, monthlyDifference=-300000, breakEvenAgeYears=75.7 | 월 700,000, 손익분기 75.7세 |
| 본 | TC30 | 4년 연기+11개월 — 59개월 135.4% | monthlyPensionBase=1000000, appliedRatePct=135.4, monthlyPension=1354000, monthlyDifference=354000, breakEvenAgeYears=83.8 | deferMonths 59, permille 1354, 월 1,354,000, 손익분기 83.8세 |
| 보충 | SC1 | 1957~1960년생(62세)·5년 조기 손익분기 | monthlyPensionBase=1000000, appliedRatePct=70.0, monthlyPension=700000, monthlyDifference=-300000, breakEvenAgeYears=73.7 | 월 700,000, 손익분기 73.7세 |
| 보충 | SC2 | 1953~1956년생(61세)·5년 연기 손익분기 | monthlyPensionBase=1000000, appliedRatePct=136.0, monthlyPension=1360000, monthlyDifference=360000, breakEvenAgeYears=79.9 | 월 1,360,000, 손익분기 79.9세 |
| 보충 | SC3 | 3년 조기+5개월 — 84.5% | monthlyPensionBase=1000000, appliedRatePct=84.5, monthlyPension=845000, monthlyDifference=-155000, breakEvenAgeYears=79.1 | permille 845, 월 845,000, leadMonths 31, 손익분기 79.1세 |
| 보충 | SC4 | 1년 연기+11개월 — 113.8% | monthlyPensionBase=1000000, appliedRatePct=113.8, monthlyPension=1138000, monthlyDifference=138000, breakEvenAgeYears=80.8 | deferMonths 23, permille 1138, 월 1,138,000, 손익분기 80.8세 |
| 보충 | SC5 | 개시연령+11개월 — 106.6% | monthlyPensionBase=1000000, appliedRatePct=106.6, monthlyPension=1066000, monthlyDifference=66000, breakEvenAgeYears=79.8 | permille 1066, 월 1,066,000, 손익분기 78.8세 |
| 보충 | SC6 | 1969년생 이후·5년 조기 재확인 | monthlyPensionBase=1000000, appliedRatePct=70.0, monthlyPension=700000, monthlyDifference=-300000, breakEvenAgeYears=76.7 | TC1과 동일 월 700,000, annual 8,400,000, total20 168,000,000 |

### 핵심 요약 비교표

**지급개시연령 65세·월 100만 원 기준 수령 시기별 지급률과 월 연금액**

| 수령 시기 | 5년 조기 | 3년 조기 | 개시연령 | 3년 연기 | 5년 연기 |
|---|---|---|---|---|---|
| 지급률 | 70% | 82% | 100% | 121.6% | 136% |
| 월 연금액 | 70만 원 | 82만 원 | 100만 원 | 121만 6,000원 | 136만 원 |
| 개시연령 대비 월 차이 | −30만 원 | −18만 원 | 0원 | +21만 6,000원 | +36만 원 |
| 누적 역전 나이 | 76.7세 | 78.7세 | — | 81.9세 | 83.9세 |
| 연 수령액 | 840만 원 | 984만 원 | 1,200만 원 | 1,459만 2,000원 | 1,632만 원 |

### 체크리스트

1. 지급개시연령 기준 월 연금액은 국민연금공단 예상연금월액 조회에서 부양가족연금을 뺀 금액으로 입력하세요.
2. 조기노령연금은 가입기간 10년 이상이고 소득이 있는 업무에 종사하지 않아야 하며, 재직 중이면 지급이 정지될 수 있습니다.
3. 연기로 늘어난 연금은 연금소득세, 건강보험료, 기초연금액에 영향을 줄 수 있으니 함께 확인하세요.

### FAQ

- **Q. 국민연금을 5년 앞당기면 얼마나 줄어드나요?**
  A. 지급개시연령보다 5년 앞당기면 지급률이 70%로 줄어 월 100만 원이면 70만 원을 평생 받습니다. 1년 앞당길 때마다 6%씩 줄어듭니다.
- **Q. 5년 늦추면 얼마나 늘어나나요?**
  A. 연기 1개월마다 0.6%씩 늘어 최대 60개월이면 136%가 됩니다. 월 100만 원이면 136만 원으로 늘어납니다.
- **Q. 조기수령 후 60세가 지나면 원래 금액으로 돌아오나요?**
  A. 아닙니다. 조기노령연금의 감액된 지급률은 생존하는 동안 계속 적용됩니다. 다만 소득이 있는 업무에 종사하면 60세(개시연령) 전까지 지급이 정지될 수 있습니다.
- **Q. 연기한 연금은 언제 다시 받나요?**
  A. 연기를 신청한 뒤 원하는 시점에 재지급을 신청하거나, 지급개시연령부터 5년이 되는 해에 연기가 끝나고 늘어난 연금을 받습니다.
- **Q. 손익분기 나이는 어떻게 계산되나요?**
  A. 조기수령은 개시연령까지의 선수령 기간 동안 받은 금액이 감액분을 메우는 시점이고, 연기는 연기 기간에 받지 못한 금액을 가산분이 메우는 시점입니다. 지급개시연령 65세·5년 연기이면 83.9세입니다.

### 주의 문구

- 이 계산기는 국민연금법상 노령연금 지급률만 계산합니다. 소득활동에 따른 감액, 부양가족연금, 분할연금, 물가연동 조정은 반영하지 않습니다.
- 지급개시연령은 출생연도와 특수직종근로자 여부에 따라 달라질 수 있으며, 이 계산기는 일반 가입자의 부칙상 연령을 적용합니다.
- 실제 연금액은 국민연금공단 예상연금월액 조회와 상담(1355)으로 확인하세요.

### 결과 공유 카드 (shareCardSpec)

- 해상도: 1200×630 PNG, 안전 여백 64px
- 강조 수치: `monthlyPension` — 조정 월 연금액
- 표시 항목: 조정 월 연금액(monthlyPension), 적용 지급률(appliedRatePct), 개시연령 대비 월 차이(monthlyDifference), 손익분기 나이(breakEvenAgeYears)
- 하단 각주: 비공식 참고용 추정치 · 국민연금법 §61·§62·§63·§117 기준 (기준일 2027-01-03) / dpick.net/calc/nps-timing · 디픽넷
- 파일명 패턴: `dpick-nps-timing-{monthlyPension}.png`
- 공유 문구: 국민연금 {timingYears}년 수령 → 지급률 {appliedRatePct}%, 월 {monthlyPension}원 · 디픽넷 계산기

### 관련 계산기 링크 (라이브 HTTP 200 확인)

- `/calc/pension-credit` 연금저축·IRP 세액공제 계산기 — 국민연금과 함께 준비하는 연금저축·IRP 세액공제 확인
- `/calc/retirement-income-tax` 2027 퇴직소득세 계산기 — 은퇴 시 퇴직소득세와 세후 수령액 계산
- `/calc/severance` 퇴직금 계산기 — 퇴직금과 국민연금 수령 시기 비교
- `/calc/deposit` 예·적금 이자 계산기 — 연기 기간 동안 생활자금 운용 수익 비교
- `/calc/year-end-refund` 2026년 귀속 연말정산 환급액 계산기 — 근로소득·연금저축 공제와 노후 준비 점검

### 출처 (HTTP 200 검증)

| key | 기관 | 문서 | 기준 | URL | HTTP | byte |
|---|---|---|---|---|---|---|
| `NPS-LAW-61` | 법제처 국가법령정보센터 | 국민연금법 제61조(노령연금 수급권자) | 시행 2026. 10. 20. [법률 제22096호, 2026. 10. 20., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=006100&lsNm=%EA%B5%AD%EB%AF%BC%EC%97%B0%EA%B8%88%EB%B2%95&mode=11 | 200 | 5058 |
| `NPS-LAW-62` | 법제처 국가법령정보센터 | 국민연금법 제62조(지급의 연기에 따른 가산) | 시행 2026. 10. 20. [법률 제22096호, 2026. 10. 20., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=006200&lsNm=%EA%B5%AD%EB%AF%BC%EC%97%B0%EA%B8%88%EB%B2%95&mode=11 | 200 | 6883 |
| `NPS-LAW-63` | 법제처 국가법령정보센터 | 국민연금법 제63조(노령연금액) | 시행 2026. 10. 20. [법률 제22096호, 2026. 10. 20., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=006300&lsNm=%EA%B5%AD%EB%AF%BC%EC%97%B0%EA%B8%88%EB%B2%95&mode=11 | 200 | 5981 |
| `NPS-LAW-117` | 법제처 국가법령정보센터 | 국민연금법 제117조(단수의 처리) | 시행 2026. 10. 20. [법률 제22096호, 2026. 10. 20., 일부개정] | https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=011700&lsNm=%EA%B5%AD%EB%AF%BC%EC%97%B0%EA%B8%88%EB%B2%95&mode=11 | 200 | 4450 |
| `NPS-NPS-0100` | 국민연금공단 | 조기노령연금·연기연금 안내 (자주하는 질문·연금 지급 시기) | 확인 2027-01-03 | https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0100M0.do | 200 | 743128 |
| `NPS-NPS-0110` | 국민연금공단 | 국민연금 제도 안내 — 연금 수급 시기·연기 가산 | 확인 2027-01-03 | https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0110P0.do | 200 | 825538 |
| `NPS-MOHW` | 보건복지부 | 국민연금 급여 (노령연금·조기노령연금 수급요건 및 급여수준) | 최종수정 2026. 6. 30. | https://mohw.go.kr/menu.es?mid=a10714010200 | 200 | 131449 |

### 공식 확인 대기 (pendingOfficialConfirmations)

- **출생연도별 지급개시연령(부칙)** — 1953~56 61세·1957~60 62세·1961~64 63세·1965~68 64세·1969년생~ 65세 — 보건복지부·국민연금공단 안내와 일치 (영향: F1, 후속: 부칙 개정 시 구간·연령 갱신)
- **조기노령연금 소득 요건(A값)** — 소득이 있는 업무 기준은 연금 수급 직전 3년 A값 — 계산기는 미반영 (영향: 가정, 후속: A값 공표 시 안내·주의 문구 갱신)
- **연기 가산의 물가연동 조정 순서** — 국민연금법 §62②는 §51② 조정 후 1천분의 6을 더하도록 규정 — 계산기는 입력 연금액 기준 단순 가산 (영향: F2·F3, 후속: 국민연금공단 실제 예상액과 차이 확인)

### 통합 메모

- registry 필드: id, order, title, shortTitle, slug, path, canonicalUrl, enPath, h1, seoTitle, seoDescription, oneLiner …
- JSON-LD: `jsonLd.ko` WebApplication+FAQPage — 페이지 생성 시 주입
- i18n: `i18nKeys.keyCount`=80, sampleEn 포함
- logicJs: dukpy(Duktape) 교차검산 통과 (Python 기준 엔진과 오차 0)

---

## 3. 통합·운영 메모

- 1. 계산기 registry(calculators.js)에 calculator.id·logicJs·inputs·outputs 매핑 추가
- 2. /calc/<slug> 정적 페이지 생성 + WebApplication·FAQPage JSON-LD(jsonLd.ko) 주입
- 3. 관련 계산기 링크(relatedCalculators) 반영, /calc 허브 카드 추가(라이브 29종 + 스테이징 신규 19종 → 반영 시 32종)
- 4. sitemap 갱신 + manifest.json 갱신(담당 편집자)
- 5. shareCardSpec으로 결과 PNG 카드 생성 경로 연결(OG 이미지·공유 버튼)
- 6. 애드센스 승인 전에는 광고 코드 미삽입(본 팩은 배치 제안만)
- 7. maternity-pay는 매년 상한액 고시(제2026-118호는 2027.12.31. 유효)·최저임금 고시 교체, basic-livelihood는 매년 8월 기준 중위소득 고시 교체, nps-timing은 출생연도 부칙·A값 안내 갱신 필요
- manifest: data/manifest.json 무변경(추가 전용). 편집자가 등록할 때 manifest 갱신.

## 4. 준수·컴플라이언스

- 금지어(내부명·도구 언급·최상급): 0건
- 거주 지역명: 0건 · 엔터테인먼트: 0건 · 금지 보도 매체: 0건 · 단독 브랜드 표기: 0건
- PII 패턴: 이메일 0 · 전화번호 0 · 주민번호 0
- 최종 검사 시각: 2027-01-03 05:26 KST

## 5. 푸시 파일

- `data/dpick-calc-omni-pack7-20270103.json`
- `data/dpick-calc-omni-pack7-20270103.md`
