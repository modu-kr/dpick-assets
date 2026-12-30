# 디픽넷 출처(sources) 없는 P1 기사 3차 공식 출처 보강 팩 (2026-12-31)

- **납품 파일**: `data/dpick-missing-sources-p1-batch3-20261231.json` (schema `dpick-patch/missing-sources-p1-pack-v1`, kind `missing-sources-p1-batch3`), 이 문서(`data/dpick-missing-sources-p1-batch3-20261231.md`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** · SHA-256 `d96da2589f161f51…` (분류 감사 스냅샷과 바이트 동일)
- **검증 시각**: 2026-12-31 06:27 KST · 출처 URL **25/25 HTTP 200** · 페이지 키워드 **25/25 일치**
- **상태**: 스테이징 납품 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id`로 기사를 찾아 `sourcesPatch`만 병합한다.
- **선정**: 출처 누락 분류(`6ab7c9f3`)의 P1-즉시 보강 가능 36건 중 아직 다루지 않은 **외국인 생활 가이드 tip 10편(ko/en/th)**. 1·2차 팩(14건)·짧은 기사 보강 1~10차 배치와 **중복 0건**.

## 한눈에 보기

| # | 기사 id | 언어 | 분야 | kind | 발행 | 본문(공백 제외) | 출처 수 | URL 200·키워드 |
|---|---|---|---|---|---|---|---|---|
| 1 | `korea-net-salary-severance-calculator-2026` | ko | 경제·재테크 | tip | 2026-12-20 | 2,852자 | **8** | 8/8 |
| 2 | `korea-net-salary-severance-calculator-2026-en` | en | Guide | tip | 2026-12-20 | 7,411자 | **8** | 8/8 |
| 3 | `korea-net-salary-severance-calculator-2026-th` | th | คู่มือแนะนำ | tip | 2026-12-20 | 8,508자 | **8** | 8/8 |
| 4 | `korea-online-shopping-foreigner-checklist` | ko | 쇼핑·추천템 | tip | 2026-12-20 | 2,292자 | **5** | 5/5 |
| 5 | `korea-online-shopping-foreigner-checklist-en` | en | Guide | tip | 2026-12-20 | 7,057자 | **5** | 5/5 |
| 6 | `korea-online-shopping-foreigner-checklist-th` | th | คู่มือแนะนำ | tip | 2026-12-20 | 7,284자 | **5** | 5/5 |
| 7 | `korea-severance-pay-minimum-wage-calculator-en` | en | Guide | tip | 2026-12-20 | 3,754자 | **7** | 7/7 |
| 8 | `korea-severance-pay-minimum-wage-calculator-th` | th | คู่มือแนะนำ | tip | 2026-12-20 | 3,768자 | **7** | 7/7 |
| 9 | `korea-housing-acquisition-tax-calculator-en` | en | Guide | tip | 2026-12-20 | 3,140자 | **7** | 7/7 |
| 10 | `korea-housing-acquisition-tax-calculator-th` | th | คู่มือแนะนำ | tip | 2026-12-20 | 3,284자 | **7** | 7/7 |

합계: 기사 10편(ko 2 · en 4 · th 4) · 1차 출처 **67건**(고유 URL 25개) · 전 URL HTTP 200 · 키워드 일치 25/25.

## 선정 기준과 제외

- 기준: `data/dpick-missing-sources-triage-20261231.json` P1-즉시 보강 가능 36건(issue 12 · tip 17 · shop 6 · original 1) 중, 1·2차 팩과 겹치지 않는 **외국인 생활 가이드 `tip` 10편**을 선정했다. 10편 모두 라이브 `sources[]`가 비어 있음을 확인했다.
- 주제 묶음: ① 실수령액·국민연금·4대보험·퇴직금 가이드(ko·en·th 3편) ② 외국인 온라인 쇼핑 체크리스트(ko·en·th 3편) ③ 퇴직금·2026 최저임금 계산 가이드(en·th 2편) ④ 주택 취득세 계산 가이드(en·th 2편).
- 제외(1차 팩 `8f6310b6` 선점 6건): `dpick-issue-20261223-06`, `dpick-issue-20261223-04`, `dpick-issue-20261222-09`, `dpick-issue-20261222-06`, `dpick-issue-20261220-05`, `dpick-issue-20261221-04`
- 제외(2차 팩 `43ee0a1f` 선점 8건): `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-ali-batch2-20261220-03-ugreen-100w-gan-6in1-desktop-charger`, `dpick-coupang-winter-20261221-04-philips-hd9318-cordless-kettle`, `dpick-coupang-winter-20261221-07-shinil-sehw800s-quartz-heater`, `dpick-finance-tips-20261220-01-yearend-card-rent-medical`, `dpick-finance-tips-20261220-02-isa-2026-2027`, `dpick-finance-tips-20261220-04-severance-irp`, `dpick-finance-tips-20261220-05-acqtax-first-home-newlywed`
- 제외(애드센스 짧은 기사 보강 1~9차 · 진행 중 10차 후보): 아래 목록과 대조해 **중복 0건**.
  - 1차: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
  - 2차: `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket`, `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village`, `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden`, `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance`, `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027`
  - 3차: `dpick-issue-20261221-07`, `dpick-issue-20261221-02`, `dpick-issue-20261221-03`, `dpick-issue-20261221-01`, `dpick-ali-20261220-05-timemore-basic3-coffee-scale`
  - 4차: `dpick-issue-20261221-05`, `dpick-issue-20261230-trend-06`, `dpick-issue-20261230-trend-07`, `dpick-issue-20261222-01`, `dpick-issue-20261226-07`
  - 5차: `dpick-issue-20261223-01`, `dpick-issue-20261226-02`, `dpick-issue-20261229-04`, `dpick-issue-20261222-02`, `dpick-issue-20261220-01`
  - 6차: `dpick-issue-20261222-03`, `dpick-issue-20261222-08`, `dpick-issue-20261222-05`, `dpick-travel-20261220-04-taipei-101-maokong`, `dpick-travel-20261220-05-singapore-uss-night-safari`
  - 7차: `dpick-ali-20261220-03-baseus-bowie-mc2-air`, `dpick-ali-20261220-01-baseus-45w-powerbank`, `dpick-coupang-20261220-03-xiaomi-mini-vacuum-ssxcq01xy`, `dpick-coupang-20261220-06-philips-na220-airfryer`, `dpick-ali-20261220-02-etenwolf-zephyr-s3-inflator`
  - 8차(진행 중): `dpick-travel-20261220-01-tokyo-disney-winter`, `dpick-travel-20261220-02-osaka-amazing-pass`, `dpick-travel-20261220-03-bangkok-chaophraya-cruise`, `dpick-issue-20261229-02`, `dpick-coupang-20261220-04-morui-tl30t-powerbank`
  - 9차(진행 중): `dpick-issue-20261222-06`, `dpick-issue-20261221-04`, `dpick-recipe-20261230-16-yeongeunjorim`, `dpick-original-20261220-year-end-checklist`, `dpick-coupang-20261220-05-bullsone-coolant-3l`, `dpick-issue-20261222-10`
  - 10차(진행 중 후보): `dpick-ali-20261220-04-doco-high-speed-hairdryer`, `dpick-coupang-20261220-02-homeplanet-humidifier-4l`, `dpick-coupang-winter-20261221-02-anotherd-peach-fleece-pajama`, `dpick-issue-20261222-04`, `dpick-issue-20261224-10`
- 출처는 전부 공공기관 공식 페이지와 법령 조문(국민연금공단·국민건강보험공단·보건복지부·국세청·고용노동부·최저임금위원회·국가기술표준원·국가법령정보센터)만 사용했다. 쇼핑 플랫폼·제조사·언론사·제휴 링크는 넣지 않았다.

## 기사별 출처 보강안

### 1. `korea-net-salary-severance-calculator-2026` — 2026 한국 실수령액·국민연금·퇴직금 계산 가이드 — 외국인 직장인용

- URL: https://dpick.net/articles/korea-net-salary-severance-calculator-2026 · lang `ko` · kind `tip` · 분야 **경제·재테크** · 발행 `2026-12-20T14:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **8건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국민연금공단** — 보험료 금액 및 보험료율 — 기준소득월액 상한액·하한액 · https://nps.or.kr/pnsinfo/ntpsklg/getOHAF0038M0.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 연금보험료율 9.5%(사업장가입자는 본인과 사용자가 각각 절반씩 부담), 기준소득월액 2026.7.1.~2027.6.30. 최저 41만원·최고 659만원, 2026년부터 매년 0.5%p 인상되어 2033년 13% 적용, 기준소득월액은 매년 7월 정기결정 확인
  2. **국민연금공단** — 자주 묻는 질문 — 4대 보험료율('26.1월 기준) · https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0097M0.do?menuId=MN24001131 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 1월 기준 4대 보험료율 — 국민연금 9.5%(근로자 4.75%), 건강보험(노인장기요양보험 포함) 8.1348%(근로자 4.0674%), 고용보험 1.8%(근로자 0.9%), 산재보험 사용자 전액 부담 확인
  3. **국민건강보험공단** — 2026년도 보험료율 인상 안내 · https://www.nhis.or.kr/nhis/etc/20251204_banner_pop01.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 직장가입자 건강보험료율 7.19%(가입자·사용자 각 50% 부담), 장기요양보험료율 0.9448%, 외국인 지역가입자 평균보험료 158,630원(건강보험료 140,210원+장기요양보험료 18,420원) 확인
  4. **보건복지부** — 2026년도 장기요양보험료율 0.9448%(보도자료) · https://www.mohw.go.kr/board.es?act=view&bid=0027&list_no=1487817&mid=a10503010100 · 게시/기준 2025-11-04
     - 인용: 2026년도 장기요양보험료율 0.9448%(2025년 0.9182%), 건강보험료 대비 장기요양보험료율 13.14% 확인
  5. **국세청** — 세율 — 종합소득 과세표준과 기본세율 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7873&mi=2227 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 소득세 기본세율 8단계 — 1,400만원 이하 6%, 5,000만원 이하 15%, 8,800만원 이하 24%, 1억5천만원 이하 35%, 3억원 이하 38%, 5억원 이하 40%, 10억원 이하 42%, 10억원 초과 45% 확인
  6. **국가법령정보센터** — 소득세법 제50조(기본공제) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C50%EC%A1%B0&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제50조 제1항 — 종합소득이 있는 거주자에 대해 해당하는 사람 1명당 연 150만원을 곱한 금액을 기본공제(본인·배우자·부양가족)로 공제 확인
  7. **고용노동부** — 퇴직금 계산 · https://www.moel.go.kr/retirementpayCal.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직금 = 1일 평균임금 × 30일분 × 재직일수 ÷ 365, 평균임금은 퇴직 전 3개월 임금총액 ÷ 총일수, 연간 상여금·연차수당 3/12 가산, 평균임금이 통상임금보다 적으면 통상임금 기준 등 공식 계산 안내 확인
  8. **고용노동부** — 2026년 적용 최저임금 시간급 10,320원(보도자료) · https://moel.go.kr/news/enews/report/enewsView.do?news_seq=18144 · 게시/기준 2025-08-05
     - 인용: 2026년 적용 최저임금 시간급 10,320원(2025년 대비 290원·2.9% 인상), 월 환산액 2,156,880원(주 40시간·월 209시간 기준), 업종 구분 없이 모든 사업장에 동일 적용 확인

### 2. `korea-net-salary-severance-calculator-2026-en` — Korea Net Salary & Severance Pay Guide 2026: NPS, 4 Insurances, and Take-Home Pay

- URL: https://dpick.net/en/articles/korea-net-salary-severance-calculator-2026 · lang `en` · kind `tip` · 분야 **Guide** · 발행 `2026-12-20T14:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **8건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국민연금공단** — 보험료 금액 및 보험료율 — 기준소득월액 상한액·하한액 · https://nps.or.kr/pnsinfo/ntpsklg/getOHAF0038M0.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 연금보험료율 9.5%(사업장가입자는 본인과 사용자가 각각 절반씩 부담), 기준소득월액 2026.7.1.~2027.6.30. 최저 41만원·최고 659만원, 2026년부터 매년 0.5%p 인상되어 2033년 13% 적용, 기준소득월액은 매년 7월 정기결정 확인
  2. **국민연금공단** — 자주 묻는 질문 — 4대 보험료율('26.1월 기준) · https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0097M0.do?menuId=MN24001131 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 1월 기준 4대 보험료율 — 국민연금 9.5%(근로자 4.75%), 건강보험(노인장기요양보험 포함) 8.1348%(근로자 4.0674%), 고용보험 1.8%(근로자 0.9%), 산재보험 사용자 전액 부담 확인
  3. **국민건강보험공단** — 2026년도 보험료율 인상 안내 · https://www.nhis.or.kr/nhis/etc/20251204_banner_pop01.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 직장가입자 건강보험료율 7.19%(가입자·사용자 각 50% 부담), 장기요양보험료율 0.9448%, 외국인 지역가입자 평균보험료 158,630원(건강보험료 140,210원+장기요양보험료 18,420원) 확인
  4. **보건복지부** — 2026년도 장기요양보험료율 0.9448%(보도자료) · https://www.mohw.go.kr/board.es?act=view&bid=0027&list_no=1487817&mid=a10503010100 · 게시/기준 2025-11-04
     - 인용: 2026년도 장기요양보험료율 0.9448%(2025년 0.9182%), 건강보험료 대비 장기요양보험료율 13.14% 확인
  5. **국세청** — 세율 — 종합소득 과세표준과 기본세율 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7873&mi=2227 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 소득세 기본세율 8단계 — 1,400만원 이하 6%, 5,000만원 이하 15%, 8,800만원 이하 24%, 1억5천만원 이하 35%, 3억원 이하 38%, 5억원 이하 40%, 10억원 이하 42%, 10억원 초과 45% 확인
  6. **국가법령정보센터** — 소득세법 제50조(기본공제) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C50%EC%A1%B0&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제50조 제1항 — 종합소득이 있는 거주자에 대해 해당하는 사람 1명당 연 150만원을 곱한 금액을 기본공제(본인·배우자·부양가족)로 공제 확인
  7. **고용노동부** — 퇴직금 계산 · https://www.moel.go.kr/retirementpayCal.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직금 = 1일 평균임금 × 30일분 × 재직일수 ÷ 365, 평균임금은 퇴직 전 3개월 임금총액 ÷ 총일수, 연간 상여금·연차수당 3/12 가산, 평균임금이 통상임금보다 적으면 통상임금 기준 등 공식 계산 안내 확인
  8. **고용노동부** — 2026년 적용 최저임금 시간급 10,320원(보도자료) · https://moel.go.kr/news/enews/report/enewsView.do?news_seq=18144 · 게시/기준 2025-08-05
     - 인용: 2026년 적용 최저임금 시간급 10,320원(2025년 대비 290원·2.9% 인상), 월 환산액 2,156,880원(주 40시간·월 209시간 기준), 업종 구분 없이 모든 사업장에 동일 적용 확인

### 3. `korea-net-salary-severance-calculator-2026-th` — เงินเดือนสุทธิเกาหลี 2569 + เงินชดเชยการออกจากงาน (퇴직금): วิธีคำนวณประกันสังคมและภาษี

- URL: https://dpick.net/th/articles/korea-net-salary-severance-calculator-2026 · lang `th` · kind `tip` · 분야 **คู่มือแนะนำ** · 발행 `2026-12-20T14:50:00Z`
- 패치: `sourcesPatch` — `sources[]` **8건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국민연금공단** — 보험료 금액 및 보험료율 — 기준소득월액 상한액·하한액 · https://nps.or.kr/pnsinfo/ntpsklg/getOHAF0038M0.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 연금보험료율 9.5%(사업장가입자는 본인과 사용자가 각각 절반씩 부담), 기준소득월액 2026.7.1.~2027.6.30. 최저 41만원·최고 659만원, 2026년부터 매년 0.5%p 인상되어 2033년 13% 적용, 기준소득월액은 매년 7월 정기결정 확인
  2. **국민연금공단** — 자주 묻는 질문 — 4대 보험료율('26.1월 기준) · https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0097M0.do?menuId=MN24001131 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 1월 기준 4대 보험료율 — 국민연금 9.5%(근로자 4.75%), 건강보험(노인장기요양보험 포함) 8.1348%(근로자 4.0674%), 고용보험 1.8%(근로자 0.9%), 산재보험 사용자 전액 부담 확인
  3. **국민건강보험공단** — 2026년도 보험료율 인상 안내 · https://www.nhis.or.kr/nhis/etc/20251204_banner_pop01.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 2026년 직장가입자 건강보험료율 7.19%(가입자·사용자 각 50% 부담), 장기요양보험료율 0.9448%, 외국인 지역가입자 평균보험료 158,630원(건강보험료 140,210원+장기요양보험료 18,420원) 확인
  4. **보건복지부** — 2026년도 장기요양보험료율 0.9448%(보도자료) · https://www.mohw.go.kr/board.es?act=view&bid=0027&list_no=1487817&mid=a10503010100 · 게시/기준 2025-11-04
     - 인용: 2026년도 장기요양보험료율 0.9448%(2025년 0.9182%), 건강보험료 대비 장기요양보험료율 13.14% 확인
  5. **국세청** — 세율 — 종합소득 과세표준과 기본세율 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7873&mi=2227 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 소득세 기본세율 8단계 — 1,400만원 이하 6%, 5,000만원 이하 15%, 8,800만원 이하 24%, 1억5천만원 이하 35%, 3억원 이하 38%, 5억원 이하 40%, 10억원 이하 42%, 10억원 초과 45% 확인
  6. **국가법령정보센터** — 소득세법 제50조(기본공제) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C50%EC%A1%B0&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제50조 제1항 — 종합소득이 있는 거주자에 대해 해당하는 사람 1명당 연 150만원을 곱한 금액을 기본공제(본인·배우자·부양가족)로 공제 확인
  7. **고용노동부** — 퇴직금 계산 · https://www.moel.go.kr/retirementpayCal.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직금 = 1일 평균임금 × 30일분 × 재직일수 ÷ 365, 평균임금은 퇴직 전 3개월 임금총액 ÷ 총일수, 연간 상여금·연차수당 3/12 가산, 평균임금이 통상임금보다 적으면 통상임금 기준 등 공식 계산 안내 확인
  8. **고용노동부** — 2026년 적용 최저임금 시간급 10,320원(보도자료) · https://moel.go.kr/news/enews/report/enewsView.do?news_seq=18144 · 게시/기준 2025-08-05
     - 인용: 2026년 적용 최저임금 시간급 10,320원(2025년 대비 290원·2.9% 인상), 월 환산액 2,156,880원(주 40시간·월 209시간 기준), 업종 구분 없이 모든 사업장에 동일 적용 확인

### 4. `korea-online-shopping-foreigner-checklist` — 한국 살면서 쿠팡·롯데온 쇼핑할 때 외국인 체크포인트 (220V·KC·결제·배송)

- URL: https://dpick.net/articles/korea-online-shopping-foreigner-checklist · lang `ko` · kind `tip` · 분야 **쇼핑·추천템** · 발행 `2026-12-20T15:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한국전력공사** — (한국전력공사) 기본공급약관 제23조(전기공급방식, 공급전압 및 주파수) · https://www.law.go.kr/LSW/schlPubRulInfoR.do?schlPubRulSeq=2200000094103 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 한국전력공사 기본공급약관(시행 2021.6.25.) 제23조 — 주파수는 60헤르츠(Hz)를 표준주파수로 하고, 제56조 주택용 저압전력의 표준전압을 110V·220V·380V로 규정 확인
  2. **국가기술표준원** — 전기용품안전관리제도 및 대상품목 · https://www.kats.go.kr/content.do?cmsid=44 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 전기용품 및 생활용품 안전관리법에 따른 안전인증(출고 전·통관 전 모델별), 안전확인(2009.1.1 시행), 공급자적합성확인 제도와 KC마크, 구매대행 제품의 KC마크 표시 확인
  3. **국가기술표준원** — 안전관리대상 전기용품의 표시 · https://www.kats.go.kr/content.do?cmsid=227 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 안전인증·안전확인신고·공급자적합성확인 표시사항 — KC마크, 안전인증·안전확인신고 번호, 모델명, 제조업체명·수입업체명, A/S 연락처, 구매대행·병행수입 제품 표시 의무 확인
  4. **국가법령정보센터** — 전기용품 및 생활용품 안전관리법 제5조(안전인증) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C5%EC%A1%B0&lsNm=%EC%A0%84%EA%B8%B0%EC%9A%A9%ED%92%88+%EB%B0%8F+%EC%83%9D%ED%99%9C%EC%9A%A9%ED%92%88+%EC%95%88%EC%A0%84%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제5조 — 안전인증대상제품의 제조업자·수입업자는 출고 전 또는 통관 전에 모델별로 안전인증기관의 안전인증을 받아야 하고, 안전인증·안전확인·공급자적합성확인 대상 구분 확인
  5. **국가법령정보센터** — 출입국관리법 제31조(외국인등록) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C31%EC%A1%B0&lsNm=%EC%B6%9C%EC%9E%85%EA%B5%AD%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제31조 — 입국한 날부터 90일을 초과하여 체류하려는 외국인은 입국일부터 90일 이내에 체류지 관할 지방출입국·외국인관서의 장에게 외국인등록을 하여야 함을 확인

### 5. `korea-online-shopping-foreigner-checklist-en` — Shopping on Coupang & Lotte On in Korea: Foreigner Checklist for 220V, KC, Payment, and Delivery

- URL: https://dpick.net/en/articles/korea-online-shopping-foreigner-checklist · lang `en` · kind `tip` · 분야 **Guide** · 발행 `2026-12-20T15:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한국전력공사** — (한국전력공사) 기본공급약관 제23조(전기공급방식, 공급전압 및 주파수) · https://www.law.go.kr/LSW/schlPubRulInfoR.do?schlPubRulSeq=2200000094103 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 한국전력공사 기본공급약관(시행 2021.6.25.) 제23조 — 주파수는 60헤르츠(Hz)를 표준주파수로 하고, 제56조 주택용 저압전력의 표준전압을 110V·220V·380V로 규정 확인
  2. **국가기술표준원** — 전기용품안전관리제도 및 대상품목 · https://www.kats.go.kr/content.do?cmsid=44 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 전기용품 및 생활용품 안전관리법에 따른 안전인증(출고 전·통관 전 모델별), 안전확인(2009.1.1 시행), 공급자적합성확인 제도와 KC마크, 구매대행 제품의 KC마크 표시 확인
  3. **국가기술표준원** — 안전관리대상 전기용품의 표시 · https://www.kats.go.kr/content.do?cmsid=227 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 안전인증·안전확인신고·공급자적합성확인 표시사항 — KC마크, 안전인증·안전확인신고 번호, 모델명, 제조업체명·수입업체명, A/S 연락처, 구매대행·병행수입 제품 표시 의무 확인
  4. **국가법령정보센터** — 전기용품 및 생활용품 안전관리법 제5조(안전인증) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C5%EC%A1%B0&lsNm=%EC%A0%84%EA%B8%B0%EC%9A%A9%ED%92%88+%EB%B0%8F+%EC%83%9D%ED%99%9C%EC%9A%A9%ED%92%88+%EC%95%88%EC%A0%84%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제5조 — 안전인증대상제품의 제조업자·수입업자는 출고 전 또는 통관 전에 모델별로 안전인증기관의 안전인증을 받아야 하고, 안전인증·안전확인·공급자적합성확인 대상 구분 확인
  5. **국가법령정보센터** — 출입국관리법 제31조(외국인등록) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C31%EC%A1%B0&lsNm=%EC%B6%9C%EC%9E%85%EA%B5%AD%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제31조 — 입국한 날부터 90일을 초과하여 체류하려는 외국인은 입국일부터 90일 이내에 체류지 관할 지방출입국·외국인관서의 장에게 외국인등록을 하여야 함을 확인

### 6. `korea-online-shopping-foreigner-checklist-th` — ช้อป Coupang และ Lotte On ในเกาหลีแบบคนต่างชาติ: เช็ก 220V, KC, การชำระเงิน และการจัดส่งก่อนกดสั่ง

- URL: https://dpick.net/th/articles/korea-online-shopping-foreigner-checklist · lang `th` · kind `tip` · 분야 **คู่มือแนะนำ** · 발행 `2026-12-20T15:00:00Z`
- 패치: `sourcesPatch` — `sources[]` **5건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **한국전력공사** — (한국전력공사) 기본공급약관 제23조(전기공급방식, 공급전압 및 주파수) · https://www.law.go.kr/LSW/schlPubRulInfoR.do?schlPubRulSeq=2200000094103 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 한국전력공사 기본공급약관(시행 2021.6.25.) 제23조 — 주파수는 60헤르츠(Hz)를 표준주파수로 하고, 제56조 주택용 저압전력의 표준전압을 110V·220V·380V로 규정 확인
  2. **국가기술표준원** — 전기용품안전관리제도 및 대상품목 · https://www.kats.go.kr/content.do?cmsid=44 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 전기용품 및 생활용품 안전관리법에 따른 안전인증(출고 전·통관 전 모델별), 안전확인(2009.1.1 시행), 공급자적합성확인 제도와 KC마크, 구매대행 제품의 KC마크 표시 확인
  3. **국가기술표준원** — 안전관리대상 전기용품의 표시 · https://www.kats.go.kr/content.do?cmsid=227 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 안전인증·안전확인신고·공급자적합성확인 표시사항 — KC마크, 안전인증·안전확인신고 번호, 모델명, 제조업체명·수입업체명, A/S 연락처, 구매대행·병행수입 제품 표시 의무 확인
  4. **국가법령정보센터** — 전기용품 및 생활용품 안전관리법 제5조(안전인증) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C5%EC%A1%B0&lsNm=%EC%A0%84%EA%B8%B0%EC%9A%A9%ED%92%88+%EB%B0%8F+%EC%83%9D%ED%99%9C%EC%9A%A9%ED%92%88+%EC%95%88%EC%A0%84%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제5조 — 안전인증대상제품의 제조업자·수입업자는 출고 전 또는 통관 전에 모델별로 안전인증기관의 안전인증을 받아야 하고, 안전인증·안전확인·공급자적합성확인 대상 구분 확인
  5. **국가법령정보센터** — 출입국관리법 제31조(외국인등록) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C31%EC%A1%B0&lsNm=%EC%B6%9C%EC%9E%85%EA%B5%AD%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제31조 — 입국한 날부터 90일을 초과하여 체류하려는 외국인은 입국일부터 90일 이내에 체류지 관할 지방출입국·외국인관서의 장에게 외국인등록을 하여야 함을 확인

### 7. `korea-severance-pay-minimum-wage-calculator-en` — Korea Severance Pay & 2026 Minimum Wage Calculator Guide

- URL: https://dpick.net/en/articles/korea-severance-pay-minimum-wage-calculator · lang `en` · kind `tip` · 분야 **Guide** · 발행 `2026-12-20T15:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **7건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **고용노동부** — 퇴직금 계산 · https://www.moel.go.kr/retirementpayCal.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직금 = 1일 평균임금 × 30일분 × 재직일수 ÷ 365, 평균임금은 퇴직 전 3개월 임금총액 ÷ 총일수, 연간 상여금·연차수당 3/12 가산, 평균임금이 통상임금보다 적으면 통상임금 기준 등 공식 계산 안내 확인
  2. **고용노동부** — 자주 하는 질문 — 퇴직금 및 평균임금 산정공식 · https://moel.go.kr/faq/faqView.do?seqRepeat=89 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 근로자퇴직급여보장법 제8조에 따라 계속근로기간 1년에 30일분 이상의 평균임금을 퇴직금으로 지급, 평균임금은 산정사유 발생일 이전 3개월 임금총액 ÷ 총일수, 퇴직금 = 평균임금 × 30일분 × 계속근로일수 ÷ 365 공식 확인
  3. **국가법령정보센터** — 근로자퇴직급여 보장법 제8조(퇴직금제도의 설정 등) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C8%EC%A1%B0&lsNm=%EA%B7%BC%EB%A1%9C%EC%9E%90%ED%87%B4%EC%A7%81%EA%B8%89%EC%97%AC+%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제8조 제1항 — 퇴직금제도를 설정하려는 사용자는 계속근로기간 1년에 대하여 30일분 이상의 평균임금을 퇴직금으로 지급할 수 있는 제도를 설정하여야 함을 확인
  4. **고용노동부** — 2026년 적용 최저임금 시간급 10,320원(보도자료) · https://moel.go.kr/news/enews/report/enewsView.do?news_seq=18144 · 게시/기준 2025-08-05
     - 인용: 2026년 적용 최저임금 시간급 10,320원(2025년 대비 290원·2.9% 인상), 월 환산액 2,156,880원(주 40시간·월 209시간 기준), 업종 구분 없이 모든 사업장에 동일 적용 확인
  5. **최저임금위원회** — 2026년 적용 최저임금 고시(고용노동부 고시 제2025-47호) · https://www.minimumwage.go.kr/customer/notice/view.do?bultnId=4657 · 게시/기준 2025-11-07
     - 인용: 2025년 8월 5일 고용노동부 장관이 2026년 적용 최저임금을 시간급 10,320원으로 고시(제2025-47호)한 내용과 첨부 고시 확인
  6. **국세청** — 연말정산 종합 안내 — 퇴직소득의 이연 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7882&mi=2304 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직일 현재 연금계좌에 있거나 연금계좌로 지급되는 경우, 퇴직하여 지급받은 날부터 60일 이내에 연금계좌에 입금되는 경우 퇴직소득세를 연금외수령 전까지 원천징수하지 않으며 과세이연계좌신고서 절차를 제출하는 내용 확인
  7. **국가법령정보센터** — 소득세법 제48조(퇴직소득공제) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1026637437 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직소득공제 — 근속연수(1년 미만의 기간이 있는 경우 1년으로 봄)로 나누고 12를 곱한 환산급여에서 공제하는 방식 확인

### 8. `korea-severance-pay-minimum-wage-calculator-th` — คำนวณเงินชดเชย เกาหลี (퇴직금) + ค่าจ้างขั้นต่ำ 2569 และค่าจ้างวันหยุดรายสัปดาห์

- URL: https://dpick.net/th/articles/korea-severance-pay-minimum-wage-calculator · lang `th` · kind `tip` · 분야 **คู่มือแนะนำ** · 발행 `2026-12-20T15:20:00Z`
- 패치: `sourcesPatch` — `sources[]` **7건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **고용노동부** — 퇴직금 계산 · https://www.moel.go.kr/retirementpayCal.do · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직금 = 1일 평균임금 × 30일분 × 재직일수 ÷ 365, 평균임금은 퇴직 전 3개월 임금총액 ÷ 총일수, 연간 상여금·연차수당 3/12 가산, 평균임금이 통상임금보다 적으면 통상임금 기준 등 공식 계산 안내 확인
  2. **고용노동부** — 자주 하는 질문 — 퇴직금 및 평균임금 산정공식 · https://moel.go.kr/faq/faqView.do?seqRepeat=89 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 근로자퇴직급여보장법 제8조에 따라 계속근로기간 1년에 30일분 이상의 평균임금을 퇴직금으로 지급, 평균임금은 산정사유 발생일 이전 3개월 임금총액 ÷ 총일수, 퇴직금 = 평균임금 × 30일분 × 계속근로일수 ÷ 365 공식 확인
  3. **국가법령정보센터** — 근로자퇴직급여 보장법 제8조(퇴직금제도의 설정 등) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C8%EC%A1%B0&lsNm=%EA%B7%BC%EB%A1%9C%EC%9E%90%ED%87%B4%EC%A7%81%EA%B8%89%EC%97%AC+%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제8조 제1항 — 퇴직금제도를 설정하려는 사용자는 계속근로기간 1년에 대하여 30일분 이상의 평균임금을 퇴직금으로 지급할 수 있는 제도를 설정하여야 함을 확인
  4. **고용노동부** — 2026년 적용 최저임금 시간급 10,320원(보도자료) · https://moel.go.kr/news/enews/report/enewsView.do?news_seq=18144 · 게시/기준 2025-08-05
     - 인용: 2026년 적용 최저임금 시간급 10,320원(2025년 대비 290원·2.9% 인상), 월 환산액 2,156,880원(주 40시간·월 209시간 기준), 업종 구분 없이 모든 사업장에 동일 적용 확인
  5. **최저임금위원회** — 2026년 적용 최저임금 고시(고용노동부 고시 제2025-47호) · https://www.minimumwage.go.kr/customer/notice/view.do?bultnId=4657 · 게시/기준 2025-11-07
     - 인용: 2025년 8월 5일 고용노동부 장관이 2026년 적용 최저임금을 시간급 10,320원으로 고시(제2025-47호)한 내용과 첨부 고시 확인
  6. **국세청** — 연말정산 종합 안내 — 퇴직소득의 이연 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7882&mi=2304 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직일 현재 연금계좌에 있거나 연금계좌로 지급되는 경우, 퇴직하여 지급받은 날부터 60일 이내에 연금계좌에 입금되는 경우 퇴직소득세를 연금외수령 전까지 원천징수하지 않으며 과세이연계좌신고서 절차를 제출하는 내용 확인
  7. **국가법령정보센터** — 소득세법 제48조(퇴직소득공제) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1026637437 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 퇴직소득공제 — 근속연수(1년 미만의 기간이 있는 경우 1년으로 봄)로 나누고 12를 곱한 환산급여에서 공제하는 방식 확인

### 9. `korea-housing-acquisition-tax-calculator-en` — Korea Housing Acquisition Tax Calculator: 2026 Rates & First-Time Buyer Relief

- URL: https://dpick.net/en/articles/korea-housing-acquisition-tax-calculator · lang `en` · kind `tip` · 분야 **Guide** · 발행 `2026-12-20T15:25:00Z`
- 패치: `sourcesPatch` — `sources[]` **7건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국가법령정보센터** — 지방세법 제11조(부동산 취득의 세율) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031539161 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 주택 유상거래 취득세 표준세율 — 6억원 이하 1천분의 10, 6억원 초과 9억원 이하 (취득가액 × 2 ÷ 3억원 − 3)%, 9억원 초과 1천분의 30 확인
  2. **국가법령정보센터** — 지방세법 제13조의2(법인의 주택 취득 등 중과) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C13%EC%A1%B0%EC%9D%982&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제13조의2 제1항 — 법인 주택 취득에 중과기준세율의 100분의 400을 합한 세율, 1세대 2주택(조정대상지역)·3주택(조정대상지역 외)에 중과기준세율의 100분의 200을 합한 세율, 1세대 3주택 이상(조정대상지역)·4주택 이상(조정대상지역 외)에 100분의 400을 합한 세율 확인
  3. **국가법령정보센터** — 지방세법 제151조(지방교육세의 과세표준과 세율) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C151%EC%A1%B0&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 지방교육세 — 제11조제1항제8호 주택 유상거래는 해당 세율에 100분의 50을 곱한 세율을 적용해 산출한 금액의 100분의 20, 제13조의2 중과는 중과기준세율을 뺀 세율을 적용해 산출한 금액의 100분의 20 확인
  4. **국가법령정보센터** — 지방세특례제한법 제36조의3(생애최초 주택 구입에 대한 취득세 감면) · https://law.go.kr/LSW/lsLinkProc.do?joNo=003603&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 본인·배우자 주택 소유 사실이 없고 거주 목적·취득당시가액 12억원 이하 주택 유상거래, 2028년 12월 31일까지, 300만원 한도(전용 60㎡ 이하 공동주택·도시형생활주택·다가구·인구감소지역 주택)와 200만원 한도, 공동취득 합산 한도, 취득일부터 3년 이내 매각·증여·임대 시 추징 확인
  5. **국가법령정보센터** — 농어촌특별세법 제4조(비과세) · https://law.go.kr/LSW/lsLinkProc.do?joNo=000400&lsNm=%EB%86%8D%EC%96%B4%EC%B4%8C%ED%8A%B9%EB%B3%84%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제4조 제9호 — 대통령령으로 정하는 서민주택(농어촌특별세법 시행령 제4조에서 「주택법」 제2조제6호의 국민주택규모 이하로 정함)에 대한 취득세는 농어촌특별세를 부과하지 아니함 확인
  6. **국가법령정보센터** — 농어촌특별세법 제5조(과세표준과 세율) · https://www.law.go.kr/LSW/lsInfoR.do?efYd=20260512&lsiSeq=285905 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제5조 제1항 제6호 — 「지방세법」 제11조 및 제12조의 표준세율을 100분의 2로 적용하여 산출한 취득세액에 100분의 10을 곱해 농어촌특별세를 계산(표준세율 기준 0.2%)함을 확인
  7. **국가법령정보센터** — 주택법 제2조(정의) — 국민주택규모 · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C2%EC%A1%B0&lsNm=%EC%A3%BC%ED%83%9D%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제2조 제6호 — 국민주택규모는 주거전용면적이 1호 또는 1세대당 85제곱미터 이하인 주택(수도권을 제외한 도시지역이 아닌 읍·면 지역은 100제곱미터 이하) 확인

### 10. `korea-housing-acquisition-tax-calculator-th` — คำนวณภาษีโอนกรรมสิทธิ์บ้านเกาหลี 2569 — อัตรา 1~3% และลดหย่อนบ้านหลังแรก

- URL: https://dpick.net/th/articles/korea-housing-acquisition-tax-calculator · lang `th` · kind `tip` · 분야 **คู่มือแนะนำ** · 발행 `2026-12-20T15:25:00Z`
- 패치: `sourcesPatch` — `sources[]` **7건** 추가, `checkedAtKst` `2026-12-31 06:27 KST` 설정 (본문·이미지 무변경, 현재 sources 0건)
- 1차 출처(전부 curl HTTP 200·키워드 확인):
  1. **국가법령정보센터** — 지방세법 제11조(부동산 취득의 세율) · https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031539161 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 주택 유상거래 취득세 표준세율 — 6억원 이하 1천분의 10, 6억원 초과 9억원 이하 (취득가액 × 2 ÷ 3억원 − 3)%, 9억원 초과 1천분의 30 확인
  2. **국가법령정보센터** — 지방세법 제13조의2(법인의 주택 취득 등 중과) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C13%EC%A1%B0%EC%9D%982&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제13조의2 제1항 — 법인 주택 취득에 중과기준세율의 100분의 400을 합한 세율, 1세대 2주택(조정대상지역)·3주택(조정대상지역 외)에 중과기준세율의 100분의 200을 합한 세율, 1세대 3주택 이상(조정대상지역)·4주택 이상(조정대상지역 외)에 100분의 400을 합한 세율 확인
  3. **국가법령정보센터** — 지방세법 제151조(지방교육세의 과세표준과 세율) · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C151%EC%A1%B0&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 지방교육세 — 제11조제1항제8호 주택 유상거래는 해당 세율에 100분의 50을 곱한 세율을 적용해 산출한 금액의 100분의 20, 제13조의2 중과는 중과기준세율을 뺀 세율을 적용해 산출한 금액의 100분의 20 확인
  4. **국가법령정보센터** — 지방세특례제한법 제36조의3(생애최초 주택 구입에 대한 취득세 감면) · https://law.go.kr/LSW/lsLinkProc.do?joNo=003603&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 본인·배우자 주택 소유 사실이 없고 거주 목적·취득당시가액 12억원 이하 주택 유상거래, 2028년 12월 31일까지, 300만원 한도(전용 60㎡ 이하 공동주택·도시형생활주택·다가구·인구감소지역 주택)와 200만원 한도, 공동취득 합산 한도, 취득일부터 3년 이내 매각·증여·임대 시 추징 확인
  5. **국가법령정보센터** — 농어촌특별세법 제4조(비과세) · https://law.go.kr/LSW/lsLinkProc.do?joNo=000400&lsNm=%EB%86%8D%EC%96%B4%EC%B4%8C%ED%8A%B9%EB%B3%84%EC%84%B8%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제4조 제9호 — 대통령령으로 정하는 서민주택(농어촌특별세법 시행령 제4조에서 「주택법」 제2조제6호의 국민주택규모 이하로 정함)에 대한 취득세는 농어촌특별세를 부과하지 아니함 확인
  6. **국가법령정보센터** — 농어촌특별세법 제5조(과세표준과 세율) · https://www.law.go.kr/LSW/lsInfoR.do?efYd=20260512&lsiSeq=285905 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제5조 제1항 제6호 — 「지방세법」 제11조 및 제12조의 표준세율을 100분의 2로 적용하여 산출한 취득세액에 100분의 10을 곱해 농어촌특별세를 계산(표준세율 기준 0.2%)함을 확인
  7. **국가법령정보센터** — 주택법 제2조(정의) — 국민주택규모 · https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C2%EC%A1%B0&lsNm=%EC%A3%BC%ED%83%9D%EB%B2%95&mode=11 · 게시/기준 기준일 없음(상시 안내·법령 조문)
     - 인용: 제2조 제6호 — 국민주택규모는 주거전용면적이 1호 또는 1세대당 85제곱미터 이하인 주택(수도권을 제외한 도시지역이 아닌 읍·면 지역은 100제곱미터 이하) 확인

## URL 실측 검증

| # | HTTP | 형식 | 키워드 | 크기 | 페이지 제목 | URL |
|---|---|---|---|---|---|---|
| 1 | 200 | html | 일치 | 711,868B | NPS 국민연금공단 - 국민을 든든하게 연금을 튼튼하게 | https://nps.or.kr/pnsinfo/ntpsklg/getOHAF0038M0.do |
| 2 | 200 | html | 일치 | 795,379B | NPS 국민연금공단 - 국민을 든든하게 연금을 튼튼하게 | https://www.nps.or.kr/pnsinfo/ntpsklg/getOHAF0097M0.do?menuId=MN24001131 |
| 3 | 200 | html | 일치 | 6,783B | 2026년도 보험료율 인상 안내 | https://www.nhis.or.kr/nhis/etc/20251204_banner_pop01.do |
| 4 | 200 | html | 일치 | 121,587B | 2026년도 장기요양보험료율 0.9448% < 전체 < 보도자료 < 알림 : 힘이 되는 평생 친구, 보건복지 | https://www.mohw.go.kr/board.es?act=view&bid=0027&list_no=1487817&mid=a10503010100 |
| 5 | 200 | html | 일치 | 197,381B | 세율 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7873&mi=2227 |
| 6 | 200 | html | 일치 | 669,686B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C50%EC%A1%B0&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11 |
| 7 | 200 | html | 일치 | 58,521B | 퇴직금 계산 < 고용노동부 | https://www.moel.go.kr/retirementpayCal.do |
| 8 | 200 | html | 일치 | 247,568B | 고용노동부 | https://moel.go.kr/news/enews/report/enewsView.do?news_seq=18144 |
| 9 | 200 | html | 일치 | 306,003B |  | https://www.law.go.kr/LSW/schlPubRulInfoR.do?schlPubRulSeq=2200000094103 |
| 10 | 200 | html | 일치 | 26,934B | 국가기술표준원 > 정책 > 제품안전 > 전기용품 > 전기용품안전관리제도 및 대상품목 | https://www.kats.go.kr/content.do?cmsid=44 |
| 11 | 200 | html | 일치 | 26,103B | 국가기술표준원 > 정책 > 제품안전 > 전기용품 > 안전관리대상 전기용품의 표시 | https://www.kats.go.kr/content.do?cmsid=227 |
| 12 | 200 | html | 일치 | 137,962B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C5%EC%A1%B0&lsNm=%EC%A0%84%EA%B8%B0%EC%9A%A9%ED%92%88+%EB%B0%8F+%EC%83%9D%ED%99%9C%EC%9A%A9%ED%92%88+%EC%95%88%EC%A0%84%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 |
| 13 | 200 | html | 일치 | 291,831B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C31%EC%A1%B0&lsNm=%EC%B6%9C%EC%9E%85%EA%B5%AD%EA%B4%80%EB%A6%AC%EB%B2%95&mode=11 |
| 14 | 200 | html | 일치 | 250,095B | 고용노동부 | https://moel.go.kr/faq/faqView.do?seqRepeat=89 |
| 15 | 200 | html | 일치 | 112,032B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C8%EC%A1%B0&lsNm=%EA%B7%BC%EB%A1%9C%EC%9E%90%ED%87%B4%EC%A7%81%EA%B8%89%EC%97%AC+%EB%B3%B4%EC%9E%A5%EB%B2%95&mode=11 |
| 16 | 200 | html | 일치 | 38,623B | main / 최저임금위원회 | https://www.minimumwage.go.kr/customer/notice/view.do?bultnId=4657 |
| 17 | 200 | html | 일치 | 199,194B | 연말정산 종합 안내 | https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7882&mi=2304 |
| 18 | 200 | html | 일치 | 17,400B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1026637437 |
| 19 | 200 | html | 일치 | 18,652B | 국가법령정보센터 / 조문정보 | https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031539161 |
| 20 | 200 | html | 일치 | 502,449B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C13%EC%A1%B0%EC%9D%982&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 |
| 21 | 200 | html | 일치 | 502,449B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C151%EC%A1%B0&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%EB%B2%95&mode=11 |
| 22 | 200 | html | 일치 | 11,316B | 조문정보 / 국가법령정보센터 | https://law.go.kr/LSW/lsLinkProc.do?joNo=003603&lsNm=%EC%A7%80%EB%B0%A9%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 |
| 23 | 200 | html | 일치 | 9,593B | 조문정보 / 국가법령정보센터 | https://law.go.kr/LSW/lsLinkProc.do?joNo=000400&lsNm=%EB%86%8D%EC%96%B4%EC%B4%8C%ED%8A%B9%EB%B3%84%EC%84%B8%EB%B2%95&mode=11 |
| 24 | 200 | html | 일치 | 177,978B |  | https://www.law.go.kr/LSW/lsInfoR.do?efYd=20260512&lsiSeq=285905 |
| 25 | 200 | html | 일치 | 294,580B | 조문정보 / 국가법령정보센터 | https://www.law.go.kr/LSW/lsLinkProc.do?joLnkStr=%EC%A0%9C2%EC%A1%B0&lsNm=%EC%A3%BC%ED%83%9D%EB%B2%95&mode=11 |

검증 시각 2026-12-31 06:27 KST · 25/25 HTTP 200 · 25/25 키워드 일치 · 원본 bytes·sha256 기록은 JSON `urlVerification[]`.

## 컴플라이언스·검증

- 금지 언론사 0건 · 내부 명칭(한글 7종·영문 3종) 0건 · 엔터테인먼트/타임 계열 0건 · 가격 과장 표현 0건 · PII 0건 (JSON·MD 전체 스캔).
- 출처 호스트: `law.go.kr`, `moel.go.kr`, `nps.or.kr`, `www.kats.go.kr`, `www.law.go.kr`, `www.minimumwage.go.kr`, `www.moel.go.kr`, `www.mohw.go.kr`, `www.nhis.or.kr`, `www.nps.or.kr`, `www.nts.go.kr` — 전부 `.go.kr`/`.or.kr` 공공기관.
- `data/manifest.json` 무변경 · 라이브 `articles.json` SHA-256 스냅샷과 동일.

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님). 이번 10편은 `lang`(ko/en/th)과 로컬 경로를 함께 가진다 — `url` 필드가 각 언어의 canonical URL이다.
2. `sourcesPatch.sources[]`를 기사의 `sources` 필드에 병합하고 `checkedAtKst`를 `sourcesPatch.checkedAtKst`로 설정한다.
3. 기존 기사에는 `sources`·`checkedAtKst` 필드가 없다. 기사 페이지가 `sources[]`(organization·title·url·publishedDate·checkedAtKst·usedFor)와 `checkedAtKst`를 렌더링하는지 확인한다.
4. 반영 후 `data/manifest.json`은 개발 담당이 갱신한다(이 납품에서는 건드리지 않음).

## 참고(판단 기록)

- **net salary 3편 출처 성격**: 국민연금공단의 2026년 보험료율 9.5%·기준소득월액(2026.7.1~2027.6.30, 41만~659만원) 안내와 4대 보험료율 FAQ(2026.1 기준), 국민건강보험공단의 2026년 보험료율 인상 안내(건강보험 7.19%·장기요양 0.9448%), 보건복지부의 2026년도 장기요양보험료율 보도자료(0.9448%·건강보험료 대비 13.14%), 국세청 기본세율표(6~45%), 소득세법 제50조(기본공제 1명당 연 150만원), 고용노동부 퇴직금 계산기·2026년 최저임금 보도자료(10,320원·월 환산 2,156,880원)를 사용했다.
- **shopping 3편 출처 성격**: 한국전력공사 기본공급약관 제23조(표준주파수 60Hz·주택용 저압 표준전압 220V), 국가기술표준원 전기용품안전관리제도 및 대상품목·안전관리대상 전기용품의 표시(KC마크·인증번호·모델명), 전기용품 및 생활용품 안전관리법 제5조(안전인증), 출입국관리법 제31조(90일 이내 외국인등록)를 사용했다. 쿠팡·롯데온의 가입·결제 조건과 플러그 형태(C/F)는 공식 1차 문서로 확인되지 않아 출처에 넣지 않았고, 본문에도 제3자 안내 기준임을 밝히고 있다.
- **severance·minimum wage 2편 출처 성격**: 고용노동부 퇴직금 계산기·퇴직금 FAQ·2026년 최저임금 보도자료, 최저임금위원회 2026년 적용 최저임금 고시(고시 제2025-47호), 근로자퇴직급여 보장법 제8조(1년에 30일분 이상 평균임금), 국세청 퇴직소득의 이연(60일 이내 연금계좌), 소득세법 제48조(퇴직소득공제·근속연수 1년 미만 1년)를 사용했다.
- **housing 2편 출처 성격**: 지방세법 제11조(1주택 유상거래 1~3%), 제13조의2(다주택·법인 중과), 제151조(지방교육세), 지방세특례제한법 제36조의3(생애최초 200만~300만원 감면, 2028.12.31까지, 12억원 이하), 농어촌특별세법 제4조·제5조(국민주택규모 초과 시 표준세율 기준 0.2%), 주택법 제2조(국민주택규모 85㎡ 이하)를 사용했다.
- **한계**: 법령 조문과 상시 안내 페이지는 발행일이 없어 `publishedDate`를 null로 두고 `checkedAtKst`만 기록했다. 기사 본문의 모든 문장을 다루지 않고, 핵심 수치·요건·제도를 뒷받침하는 1차 공공 출처만 수록했다. 쇼핑 가이드의 결제·회원 제도는 플랫폼 정책이라 공공기관 출처 대상에서 제외했다.

