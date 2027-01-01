# 디픽넷 `/welfare` 마감 잔존 + 계산기 26종 추가 결함 복붙 패치 팩 (2027-01-01) — v1.1.0

- **버전**: v1.1.0 — 독립 교차검수 수정요청 전량 반영 개정 v1.1.0 (2027-01-01) — P1 2(W-02 e1·W-05 2027 API 실측 재작성, 선행 53e74a39 의존 해소 확인) · P2 4(C-09 기준일 edit 추가, C-02 verify 입력 정정, NC-04 정합 확인, C-03 잔존 0 확인) · P3 4(C-05 인과·수수료 출처, C-06 법률번호, postCheck 표기, 내부 경로 제거). 항목 16 · edit 49 · data edit 22. 라이브·manifest.json 무변경(스테이징 문서 갱신 전용).
- **이전 판본**: v1.0.0 `d1770f52` (JSON f87b49b0579dd15b… · MD f9b4fa1afc2fe4bb…)
- **성격**: 스테이징 패치 명세(라이브·`data/manifest.json` 무변경).
- **생성**: 2027-01-01 13:20 KST · **기준 스냅샷**: 2027-01-01 12:58~13:04 KST (라이브 GET, 전부 HTTP 200) · 배포 힌트 `a193`
- **항목 수**: 16개 (P0 1 · P1 5 · P2 6 · P3 4) · edit 49건 · 데이터 edit 22건
- **적용 순서**: 2027 수치 동기화 팩 v1.1.0(`53e74a39`, NUM-01~22)을 각 항목 affected.liveUrls 범위로 먼저 → 이 팩(W-01~04 → C-01~C-10). C-06의 year-end-refund edit 1개만 NUM-20 적용 후 문장을 find로 갖는다. 53e74a39 선적용 시뮬레이션 49/49 일치.
- **검증 요약**: 모든 앵커·시뮬레이션 PASS

## 0. v1.1.0 개정 요약 — 독립 교차검수 수정요청 반영

| ID | 항목 | 처리 |
|---|---|---|
| P1-1 | W-02 e1 / W-05 | resolved — 2027-01-01 12:58 KST 라이브 API 실측( /api/public/welfare/smallbiz?size=100 → total 13·year 2027·builtAt 2027-01-01 04:50·revalidated true·13건 전부 모집 중) 기준으로 W-02 e1 소상공인 UL을 2027년 공고 대표 6건(마감 임박 순)으로 재작성, W-02 numbers·verify·evidence 갱신, noscript 요약 문단 수치 edit 추가(461·4,838·10,852·118 → 458·4,786·10,847·13). W-05는 정상 응답 fresh 4종과 간헐 SNAPSHOT 폴백 변형(?size=100&page=1)을 구분해 재진단하고 캐시 키 정규화 opsAction을 추가. |
| P1-2 | 선행 NUM 팩 의존 | resolved — 선행 2027 수치 동기화 팩은 v1.1.0(53e74a39, NUM-01~22, edit 305)로 수정·푸시됐다. 53e74a39를 항목별 affected 범위로 먼저 적용한 뒤 이 팩 49건을 순차 적용한 시뮬레이션이 49/49 일치. applyGuide.order·predecessorPack 갱신. NUM-02 v1.1.0이 C-03의 본문·메타·FAQ를 먼저 정리해 C-03은 남은 제목 6곳 1 edit로 축소. |
| P2-1 | C-09 기준일 | resolved — C-09에 기준일 edit 7건 추가 — calculators.js '기준일 2026-12-22'(NUM-02 선적용 후 8곳)·'계산 기준 (2026-12-22)'(4곳), /calc/pension-credit art-meta·calc-page-note·기준일·반올림 카드, /calc/card art-meta·calc-page-note. 시뮬레이션 후 calculators.js·pension-credit·card에 '기준일 2026-12-22' 0건(역사적 인용·datePublished/Modified는 유지). |
| P2-2 | C-02 verify | resolved — verify 입력을 '이직일 2027-01-15·3개월 12,000,000원·90일·8시간'으로 정정(실행 결과 60% 산정액 70,568원·1일 상한액 70,568원). 3개월 4,500,000원 입력은 60% 30,000원·하한 적용 68,480원임을 함께 명시. |
| P2-3 | NC-04 | resolved — 53e74a39 NUM-02 e5~e8이 상한액 기준 토글 UI·상태·바인딩을 제거하고 이직일 자동 적용으로 바꿨다. NC-04 문구를 '토글 제거로 문제 해소 — 정합 확인, 변경 없음'으로 정정. |
| P2-4 | C-03 /calc/unemployment 잔존 | resolved — 53e74a39 NUM-02 e15·e22가 calc-page-note와 기준일·반올림 카드의 '2026-12-22 기준'을 이미 2027-01-01로 치환한다. 선적용 시뮬레이션에서 '2026-12-22 기준' 0건(JSON-LD datePublished/dateModified 2곳만 유지) 확인 — 이 팩 추가 edit 없음. |
| P3-1 | C-05 문구 | resolved — C-05 e0·e1 문구를 고시 제13조⑤ 문언대로 '인증번호가 일치하지 않으면 통관목록·수입신고가 접수되지 않음 + DKX 제출이 어려우면 일반 수입신고 가능'으로 정밀화하고, 3,300원은 '배송대행사 공지 기준(업체·건별 다를 수 있음)'으로 출처(가지다 2026-12-29 공지)를 병기·출처 목록에 추가. |
| P3-2 | C-06 출처 | resolved — 조세특례제한법 제58조 개정 법률번호를 법률 제22152호(일부개정)로 통일(C-06 evidence와 sources 2곳의 타법개정 번호 표기를 제22152호로 수정). |
| P3-3 | applyGuide.postCheck | resolved — 외부 파일 참조를 'validation.testChecks의 입력→출력(및 MD §4.2)' 표기로 변경. |
| P3-4 | 내부 경로·스크립트명 | resolved — JSON note와 MD §1·§4.1·§10에 있던 내부 작업 경로·작업 스크립트명 표기를 제거하고, 검증 결과는 문서 안의 표(§4·validation)로만 안내한다(내부 명칭·PII·거주지명 0건 재스캔). |

## 1. 감사 요약과 패치 범위

2027-01-01 04:49~05:03 KST 읽기 전용 감사의 **W-01~06**(`/welfare` 마감 잔존)과 **C-01~10**(계산기 26종 추가 결함)을 복붙 가능한 before→after 편집으로 정리한 문서의 v1.1.0 개정판이다. 2027 수치 동기화 팩 v1.1.0(`53e74a39`)이 다룬 NUM-01~22와 겹치지 않는 **추가 결함만** 담았다(C-02·C-03·C-04·C-05·C-06·C-10은 제목에 NUM-xx 보완으로 표시).

| ID | 우선 | 영역 | 제목 | edit | 비고 |
|---|---|---|---|---|---|
| W-01 | P0 | 복지-장학금 | /welfare 장학금 카드 만료 16건이 '모집 중 · D-5/D-2'로 표시 — scholarships.json 마감 16건 반영 + scholarItems() 실시간 isOpen/dday 재계산 | 1 | 데이터 22건 |
| W-02 | P1 | 복지-장학금·소상공인 | /welfare <noscript> '대표 항목'에 만료 8건(장학금 5 + 소상공인 3) 잔존 — 2027-01-01 모집 중 6+13건으로 교체 | 3 |  |
| W-03 | P1 | 복지-소상공인 | /welfare/smallbiz/{id} 상세 경로가 404/503 — 소상공인 카드 13건(2027년 응답 기준) 진입 불가. detailHref를 공식 공고 URL(o.link)로 분기(임시조치) | 4 |  |
| W-04 | P2 | 복지-보조금24 | 보조금24 만료 1건(수산경영인회생자금, 119200000044)에 '마감' 배지 없음 + '모집 중만' 필터 통과 — period 끝 날짜 파싱 + 마감 배지 | 4 |  |
| W-05 | P2 | 복지-데이터 신선도 | 복지 API 4종 신선도 — 정상 응답은 2027-01-01 04:50 revalidated(소상공인 2027년 13건 모집 중)이나, 캐시 키 변형(?size=100&page=1)에서 2026 스냅샷 폴백(total 118·year 2026·builtAt 2026-12-27 14:41·snapshot=true)이 간헐 노출 | 0 | ops(편집 없음) |
| W-06 | P3 | 복지-장학금 상세 | 장학금 상세 페이지(/welfare/scholarship/{id}) D-day가 정적 HTML에 박혀 있음 — 04:55 재빌드로 현재(2027-01-01)는 정상, 내일부터 다시 1일씩 어긋남 | 0 | ops(편집 없음) |
| C-01 | P1 | 계산기-연말정산(고향사랑기부금) | 연말정산 환급액 계산기 고향사랑기부금 세액공제 — 20만원 초과분부터 36,000원 과소(상수 4,400,000이 1/10 오타, 44,000,000이 정답) | 1 |  |
| C-02 | P1 | 계산기-실업급여 | 실업급여 계산기 표·그래프가 Math.round를 써서 상한액 70,568.64원을 70,569원으로 표기 — 실제 지급액(floor 70,568원)과 1원 불일치 | 4 |  |
| C-03 | P1 | 계산기-실업급여(정적 본문) | /calc/unemployment 제목·headline 6곳의 '상한 68,100원' 잔존 — NUM-02 v1.1.0(53e74a39)이 본문·메타·FAQ를 정리한 뒤 남은 마지막 상한 표기 | 1 |  |
| C-04 | P2 | 계산기-병원비 | 병원비 계산기 — 1세 이상 6세 미만 아동 외래 본인부담률 70% 감경 미반영(3세 아동 의원 외래를 30%로 계산) | 7 |  |
| C-05 | P2 | 계산기-해외직구 관부가세 | /calc/customs-duty — 2027-01-01 시행 전자상거래물품 특별통관(전용 통관목록 DKX·일회용 인증번호) 안내 누락 | 2 |  |
| C-06 | P2 | 계산기-연말정산·카드 안내 | 2026-12-22 공포 세제개편(2027년 귀속) 안내 보강 — 출산·입양 세액공제 폐지, 카드 추가한도 300→200/200→100만원, 문화체육 총급여 제한 폐지, 고향사랑 권역별 공제율, 장기주택저당 실거주·배우자 임차자금 공제 | 2 |  |
| C-07 | P2 | 계산기-연봉 실수령 | 연봉 실수령액 계산기 — 과세대상 총급여 0원이어도 국민연금 기준소득월액 하한(41만원)을 적용해 연 246,000원을 공제, 연봉 0원 입력 시 월 실수령 −20,500원 | 1 |  |
| C-08 | P3 | 계산기-최저임금 | 최저시급 계산기 도넛 '월급 구성' 두 조각 합이 2,231,714원으로 대표 월급 2,236,300원과 4,586원 불일치(조각은 208.57시간, 대표값은 반올림 209시간) | 1 |  |
| C-09 | P3 | 계산기-연금저축·카드 제목 | 2027-01-01 기준 지난 시즌 문구·기준일 잔존 — 연금저축 계산기 '12월 31일 전에 넣으면'(H1·공유), 카드 계산기 제목 '12월 31일 전 확인할 금액', 연금저축 기본 귀속연도 2026 고정 + pension-credit·card 헤더·안내와 calculators.js 결과 주석의 '기준일 2026-12-22' | 15 |  |
| C-10 | P3 | 계산기-연봉·D-day·관부가세 | 잔여 정밀도 보완 — ① 연봉 계산기 건강보험료 월 상한(근로자 4,715,790원) 미반영 ② D-day '오늘 +1년'이 addDays(365)라 윤년 구간 1일 오차 ③ 관부가세 원 단위 반올림은 보류 | 3 |  |

## 2. 기준 스냅샷 (라이브 GET, 전부 HTTP 200)

| 파일 | 바이트 | SHA-256 |
|---|---|---|
| `https://dpick.net/welfare` (`welfare.html`) | 83,486 | `cd4a6a01d79e011fc071e979d4863bd86213fd55177f69d1af283be1908ee8d6` |
| `https://dpick.net/data/scholarships.json` (`scholarships.json`) | 5,647,653 | `5b167eaa6da220c8340717c5920404cad8112b6906cb2770c6eadcea7a4bf6b3` |
| `https://dpick.net/assets/js/calculators.js?v=20261230a193` (`calculators.js`) | 151,835 | `64a4f247e82b1eb1cf63d4deb525394245925585c55073813cc7c846b743f965` |
| `https://dpick.net/calc/year-end-refund/year-end-refund.js?v=20261230a193` (`year-end-refund.js`) | 96,520 | `4ec35cc1d51e035f601b602bdfe47821c384fbfc6e63c473b0fd34be6f99be63` |
| `https://dpick.net/assets/js/api-corners.js?v=20261230a193` (`api-corners.js`) | 9,243 | `c0058158efb282572a69661d221a84e33d3055c67b7f4fb690c0bdaa6f983b21` |
| `https://dpick.net/calc/unemployment` (`calc_unemployment.html`) | 75,561 | `3029fa836bdb3a54b0e644b4f51f6486297508e1366290c53183f04a8b9d3023` |
| `https://dpick.net/calc/medical-bill` (`calc_medical-bill.html`) | 103,866 | `7d2d4cdbfaa88ec39a9e005ade56c4e2bbb7a2feb8c6bb7192028c1c318d5206` |
| `https://dpick.net/calc/customs-duty` (`calc_customs-duty.html`) | 96,784 | `19bf6cef03d0bb63451f67a394d444e1b552c3146d927516f6bc7f02da16d47a` |
| `https://dpick.net/calc/year-end-refund` (`calc_year-end-refund.html`) | 70,092 | `033aebde6294f31905810f7a3122991cd90f214c68af3d6df8c21b4fb2230b02` |
| `https://dpick.net/calc/card` (`calc_card.html`) | 71,846 | `c207d68b9a325c50fabbe8589a01dedf5290031d1d9f87d0d4da906b7d32b630` |
| `https://dpick.net/calc/pension-credit` (`calc_pension-credit.html`) | 74,424 | `a49c7104ffa740c3ca2fe31b21cf3020559af2784bde4721b3b2aec88ca954e7` |
| `https://dpick.net/calc/dday` (`calc_dday.html`) | 77,351 | `b795cb8b0e73ebdb6efc69b87de3cfd03bb6e52dfe5cb64fd5c973f4c3843d59` |
| `https://dpick.net/calc/salary` (`calc_salary.html`) | 76,951 | `fc30ee1408c151c577de91094e873ee457e0d37514facef31fad4bed837b54d5` |
| `https://dpick.net/calc/minwage` (`calc_minwage.html`) | 69,967 | `969dacf206e38406ee1307e7277e790b9dc614f4c888ed95c4bb20dab2fabeb6` |

## 3. 항목별 패치 명세

### W-01 (P0) /welfare 장학금 카드 만료 16건이 '모집 중 · D-5/D-2'로 표시 — scholarships.json 마감 16건 반영 + scholarItems() 실시간 isOpen/dday 재계산

- **영향**: data/scholarships.json이 2026-12-26 빌드 값(isOpen·dday)을 그대로 담고 있어, 2027-01-01 기준 이미 끝난 장학금 16건이 허브에서 '모집 중 · D-2/D-5'로 보이고 기본(전체) 탭 첫 12장이 전부 만료 건으로 채워진다. 실제 모집 중 6건은 17~22번째로 밀리고 D-day도 D-61/D-64(실제 D-55/D-58)로 어긋난다. '모집 중만' 필터는 22건을 반환한다(정답 6건).
- **대상**: /welfare 인라인 JS scholarItems() + data/scholarships.json (+ scripts/build_scholarships.py)

| 항목 | before | after |
|---|---|---|
| isOpen=true 장학금 | 22건 (만료 16건 포함) | 6건 (만료 16건 isOpen=false) |
| meta.openCounts | college 11 · high 11 | college 4 · high 2 |
| high-1155 dday | 61 (D-61) | 55 (D-55) |
| college-315·321·322·323 · high-410 dday | 64 (D-64) | 58 (D-58) |
| 만료 16건 dday | 2 또는 5 | -4 (2026-12-28 종료 high-699·823) / -1 (2026-12-31 종료 14건) |
| 허브 '모집 중만' 결과 | 22건 | 6건 |

#### W-01 edit 0 — /welfare 인라인 JS scholarItems() — isOpen·isUpcoming·dday 실시간 재계산(배포만 하면 즉시 반영)

```text
// before (find)
          isOpen: it.isOpen, isUpcoming: it.isUpcoming, dday: it.dday,
```
```text
// after (replace)
          isOpen: it.end ? ((!it.start || DP.todayKst() >= it.start) && DP.todayKst() <= it.end) : null,
          isUpcoming: !!(it.start && DP.todayKst() < it.start),
          dday: ddayFromEnd(it.end),
```
- 메모: DP.todayKst()는 /assets/js/api-corners.js, ddayFromEnd()는 같은 IIFE에 이미 존재. 만료 16건은 isOpen=false → ddayBadge가 '마감'을 반환하고 정렬 rank 최하위로 내려간다. 모집 중 6건은 D-55/ D-58로 표시된다.

#### W-01 데이터 편집 — `data/scholarships.json` (기준 sha256 `5b167eaa6da220c8…`, 5,647,653 B)

- meta before: `{"builtAt": "2026-12-26 16:05 KST", "baseDate": "2026-12-26", "openCounts": {"college": 11, "high": 11}}` → after: `{"builtAt": "2027-01-01 KST (재계산)", "openCounts": {"college": 4, "high": 2}}`
- baseDate(원자료 수집일 2026-12-26)는 그대로 둔다. dday의 기준일만 2027-01-01로 재계산한다.

| level | index | id | end | isOpen | isUpcoming | dday |
|---|---|---|---|---|---|---|
| college | 0 | college-218 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 1 | college-324 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 2 | college-550 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 3 | college-586 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 4 | college-760 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 5 | college-1109 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 6 | college-1427 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 0 | high-699 | 2026-12-28 | True→False | False→False | 2→-4 |
| high | 1 | high-823 | 2026-12-28 | True→False | False→False | 2→-4 |
| high | 2 | high-76 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 3 | high-302 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 4 | high-605 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 5 | high-666 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 6 | high-776 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 7 | high-967 | 2026-12-31 | True→False | False→False | 5→-1 |
| high | 8 | high-1191 | 2026-12-31 | True→False | False→False | 5→-1 |
| college | 7 | college-315 | 2027-02-28 | True→True | False→False | 64→58 |
| college | 8 | college-321 | 2027-02-28 | True→True | False→False | 64→58 |
| college | 9 | college-322 | 2027-02-28 | True→True | False→False | 64→58 |
| college | 10 | college-323 | 2027-02-28 | True→True | False→False | 64→58 |
| high | 9 | high-1155 | 2027-02-25 | True→True | False→False | 61→55 |
| high | 10 | high-410 | 2027-02-28 | True→True | False→False | 64→58 |

적용 스크립트(예): 위 표의 `items`를 그대로 순회하며 `it.update(after)`하고, 이어서 `meta.builtAt`·`meta.openCounts`를 바꾼다.

#### W-01 근본 대책 — scripts/build_scholarships.py (사이트 생성기, 이 저장소 밖)

빌드 시점 고정값 대신 요청·빌드일 기준으로 isOpen·isUpcoming·dday·openCounts를 매일 재생성한다(또는 openCounts 삭제). A안(클라이언트 재계산)만으로 표시는 고쳐지지만 JSON의 dday·isOpen을 읽는 상세 페이지·검색 스니펫도 함께 정상화하려면 B안 병행을 권장.

```python
from datetime import date, datetime, timedelta, timezone
def recalc(it, today):
    s = date.fromisoformat(it['start']) if it.get('start') else None
    e = date.fromisoformat(it['end']) if it.get('end') else None
    it['isOpen'] = bool(s and e and s <= today <= e)
    it['isUpcoming'] = bool(s and today < s)
    it['dday'] = (e - today).days if e else None

today = datetime.now(timezone(timedelta(hours=9))).date()
for k in ('college', 'high'):
    for it in data[k]: recalc(it, today)
data['meta']['builtAt'] = today.isoformat() + ' KST'
data['meta']['openCounts'] = {k: sum(1 for it in data[k] if it['isOpen']) for k in ('college', 'high')}
```

- **확인 방법**: A안 적용 후 /welfare(2027-01-01 KST)에서 ① '모집 중만' 체크 시 결과 6건 ② 기본 전체 탭 첫 카드 'high-1155 · 모집 중 · D-55' ③ college-315/321/322/323 · high-410 '모집 중 · D-58' ④ 만료 16건 '마감' 배지 ⑤ 고등학생 탭 2건(high-1155·high-410), 대학생 탭 4건. B안(JSON) 적용 후에는 isOpen=true 6건·openCounts {college:4, high:2}·만료 16건 dday -1/-4.
- **메모**: W-01 데이터 22건의 before 값은 data/scholarships.json 라이브 원문에서 2027-01-01 05:1x KST에 직접 읽어 대조했다. dday 정의(end−baseDate)도 닫힌 3,150건 전수로 검증했다(3150/3150 일치).

### W-02 (P1) /welfare <noscript> '대표 항목'에 만료 8건(장학금 5 + 소상공인 3) 잔존 — 2027-01-01 모집 중 6+13건으로 교체

- **영향**: 자바스크립트 없이 크롤러·미리보기가 읽는 정적 요약(<noscript>)에 2026년에 끝난 장학금 5건과 소상공인 공고 3건이 그대로 노출되고, 요약 문단 수치(중앙부처 461·지자체 4,838·보조금24 10,852·소상공인 118건)도 현재 API 응답(458·4,786·10,847·13건)과 어긋난다. 검색·생성형 검색 스니펫이 만료 공고와 옛 수치를 대표 항목으로 인용할 수 있다.
- **대상**: /welfare HTML <noscript> 블록(장학금 대표 항목 UL, 소상공인 지원사업 대표 항목 UL)

| 항목 | before | after |
|---|---|---|
| 장학금 대표 항목 | 5건 전부 만료(college-218·324·550, high-699·76) | 6건 전부 모집 중(high-1155, college-315·321·322·323, high-410) |
| 소상공인 대표 항목 | 3건 전부 만료(소담스퀘어 당산·부산·대구) | 2027년 응답 13건 전부 모집 중(202703010100~202703011200·202716010100) 중 대표 6건 수록(마감 임박 순) |
| noscript 요약 문단 수치 | 중앙부처 461건·지자체 4,838건·보조금24 10,852건·소상공인 118건 | 중앙부처 458건·지자체 4,786건·보조금24 10,847건·소상공인 13건(2027년 공고) |
| 중앙부처·지자체·보조금24 대표 항목 | 변경 없음(만료 없음) | 변경 없음 |

#### W-02 edit 0 — /welfare <noscript> 장학금 대표 항목 UL 교체

```text
// before (find)
<ul style="margin:0 0 8px;padding-left:18px;line-height:1.7"><li><a href="/welfare/scholarship/college-218">박신양FUN장학회 장학생</a> — 대학생 · 2026-10-30~2026-12-31 · 100만원 자세한 사항은 첨부파일 또는 홈페이지 참고</li><li><a href="/welfare/scholarship/college-324">(재)한국장학재단 대학생 재능봉사 캠프</a> — 대학생 · 2026-11-01~2026-12-31 · (&#x27;26년) 멘토 활동지원금 45.3만 원</li><li><a href="/welfare/scholarship/college-550">경상북도 영주시청 귀농인 대학생 자녀 장학금</a> — 대학생 · 2026-01-01~2026-12-31 · 100만원 범위 내 귀농인 자녀 대학생에 장학금(입학금/등록금)지원 농가</li><li><a href="/welfare/scholarship/high-699">사단법인봉화군교육발전위원회 자격증장학금</a> — 고등학생 · 2026-04-15~2026-12-28 · 50만원</li><li><a href="/welfare/scholarship/high-76">(재)한국장학재단 고교 취업연계 장려금</a> — 고등학생 · 2026-06-22~2026-12-31 · 총 500만원 분할지급 재직인정기간 내 3개월 재직 시 200만원 지급 </li></ul>
```
```text
// after (replace)
<ul style="margin:0 0 8px;padding-left:18px;line-height:1.7"><li><a href="/welfare/scholarship/high-1155">현장실습 지원금</a> — 고등학생 · 2026-09-01~2027-02-25 · 현장실습 1일당 국고보조금 3만 원·교육청 재원 3만 원씩 최대 60일 지원(최대 360만 원)</li><li><a href="/welfare/scholarship/college-315">국가근로장학금</a> — 대학생 · 2026-03-01~2027-02-28 · (26년 시급단가) 교내근로 10320원·교외근로 12790원</li><li><a href="/welfare/scholarship/college-321">대학생 청소년교육지원장학금</a> — 대학생 · 2026-03-01~2027-02-28 · (&#x27;26년) 멘토링 활동시급 12790원</li><li><a href="/welfare/scholarship/college-322">대학생 청소년 AI 교육지원장학금</a> — 대학생 · 2026-03-01~2027-02-28 · (&#x27;26년) 멘토링 활동시급 18000원</li><li><a href="/welfare/scholarship/college-323">다문화 · 탈북(이주 · 북한배경)학생 멘토링장학금</a> — 대학생 · 2026-03-01~2027-02-28 · (&#x27;26년) 멘토링 활동시급 도시 14000원 농어촌 18000원</li><li><a href="/welfare/scholarship/high-410">학비지원금</a> — 고등학생 · 2026-03-01~2027-02-28 · 학비 감면 (입학금/수업료/학교운영지원비) 자세한 사항은 첨부파일 또는 홈페이지 참고</li></ul>
```
- 메모: 장학금 원문(이름·기간·지원내역)은 data/scholarships.json의 6건에서 그대로 가져와 ○·※ 기호와 중복 표기만 정리했다. 6건 모두 상세 페이지(/welfare/scholarship/{id})가 라이브 200이다.

#### W-02 edit 1 — /welfare <noscript> 소상공인 지원사업 대표 항목 UL 교체

```text
// before (find)
<ul style="margin:0 0 8px;padding-left:18px;line-height:1.7"><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202603010100" target="_blank" rel="noopener noreferrer">2026 디지털커머스 전문기관(소담스퀘어 in 당산)</a> — 한국중소벤처기업유통원 · 2025-12-31 ~ 2026-12-31</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202603010200" target="_blank" rel="noopener noreferrer">2026 디지털커머스 전문기관(소담스퀘어 in 부산)</a> — 한국중소벤처기업유통원 · 2025-12-31 ~ 2026-12-31</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202603010400" target="_blank" rel="noopener noreferrer">2026 디지털커머스 전문기관(소담스퀘어 in 대구)</a> — 한국중소벤처기업유통원 · 2025-12-31 ~ 2026-12-31</li></ul>
```
```text
// after (replace)
<ul style="margin:0 0 8px;padding-left:18px;line-height:1.7"><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202703010200" target="_blank" rel="noopener noreferrer">2027 소담상회 with LOTTE ON</a> — 한국중소벤처기업유통원 · 2026-12-30 ~ 2027-01-24</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202716010100" target="_blank" rel="noopener noreferrer">&#x27;27년 중소기업제품전용판매장(면세장)</a> — 한국중소벤처기업유통원 · 2026-09-01 ~ 2027-03-31</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202703010100" target="_blank" rel="noopener noreferrer">2027 소담상회 with 무신사</a> — 한국중소벤처기업유통원 · 2026-12-30 ~ 2027-12-31</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202703010300" target="_blank" rel="noopener noreferrer">2027 소담스퀘어 in 강원</a> — 한국중소벤처기업유통원 · 2027-01-01 ~ 2027-12-31</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202703010500" target="_blank" rel="noopener noreferrer">2027 소담스퀘어 in 당산</a> — 한국중소벤처기업유통원 · 2027-01-01 ~ 2027-12-31</li><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202703010600" target="_blank" rel="noopener noreferrer">2027 소담스퀘어 in 대구</a> — 한국중소벤처기업유통원 · 2027-01-01 ~ 2027-12-31</li></ul>
```
- 메모: 소상공인 2027년 응답 13건(202703010100~202703011200·202716010100)이 모두 2027-01-01 모집 중이다. '대표 항목' 자리에 마감 임박 순 대표 6건(소담상회 with LOTTE ON · 면세장 · 소담상회 with 무신사 · 소담스퀘어 강원·당산·대구)을 실었고, 나머지 7건(소담스퀘어)은 JS 소상공인 탭에서 전체 표시된다. 2026년 공고 202616050500은 2027년 목록에 없다. 제목·기간·기관은 API 원문을 그대로 옮겼다.

#### W-02 edit 2 — /welfare <noscript> 요약 문단 — API total 수치 갱신(중앙·지자체·보조금24·소상공인)

```text
// before (find)
한국장학재단 장학금 3,172건(대학생 1,944건·고등학생 1,228건), 복지로 중앙부처 복지서비스 461건, 지자체 복지서비스 4,838건, 행정안전부 보조금24 10,852건, 소상공인 지원사업 118건을 공공데이터포털(data.go.kr) 공개 데이터로 정리했습니다.
```
```text
// after (replace)
한국장학재단 장학금 3,172건(대학생 1,944건·고등학생 1,228건), 복지로 중앙부처 복지서비스 458건, 지자체 복지서비스 4,786건, 행정안전부 보조금24 10,847건, 소상공인 지원사업 13건(2027년 공고)을 공공데이터포털(data.go.kr) 공개 데이터로 정리했습니다.
```
- 메모: 수치는 2027-01-01 12:58~12:59 KST 각 API 응답의 total(중앙부처 458·지자체 4,786·보조금24 10,847·소상공인 13). 장학금 3,172건(대학생 1,944·고등학생 1,228)은 data/scholarships.json counts 그대로다.

- **확인 방법**: 치환 후 /welfare HTML을 태그 제거 없이 검색: noscript 안 ① scholarship/college-218·324·550, high-699·76, sprBizCd=202603010100/200/400 0건 ② scholarship/high-1155, college-315·321·322·323, high-410 각 1건 ③ sprBizCd=202703010200·202716010100·202703010100·202703010300·202703010500·202703010600 각 1건(202616050500 0건) ④ 요약 문단이 '중앙부처 복지서비스 458건, 지자체 복지서비스 4,786건, 행정안전부 보조금24 10,847건, 소상공인 지원사업 13건(2027년 공고)'인지 확인.
- **메모**: noscript 요약은 빌드 시점에 정적 생성되므로 원천적으로는 생성기에서 '빌드일 기준 isOpen'과 API total로 뽑아야 재발하지 않는다(W-01 B안과 같은 처리). 소상공인 대표 6건은 2027년 응답 13건 중 마감 임박 순으로 골랐다.

### W-03 (P1) /welfare/smallbiz/{id} 상세 경로가 404/503 — 소상공인 카드 13건(2027년 응답 기준) 진입 불가. detailHref를 공식 공고 URL(o.link)로 분기(임시조치)

- **영향**: 허브 detailHref()가 모든 종류를 /welfare/{kind}/{id}로 보내는데 소상공인 상세 페이지가 불안정하다(2026년 ID 404, 2027년 ID도 2027-01-01 13:04 KST 재확인 시 13건 중 8건 200·5건 503, sitemap.xml에 welfare/smallbiz/ 0건). 허브 소상공인 카드 13건(2027년 응답 기준, SNAPSHOT 폴백 변형은 118건)의 제목 링크·'상세 보기'·카드 클릭이 깨지거나 간헐 503으로 떨어진다.
- **대상**: /welfare 인라인 JS detailHref()·cardHtml()·카드 클릭 핸들러 + (근본) smallbiz 상세 정적 페이지 생성기·sitemap

| 항목 | before | after |
|---|---|---|
| 깨진 카드 링크 | smallbiz 적재 13건 전부 /welfare/smallbiz/{id} (2026년 ID 404 · 2027년 ID 13건 중 5건 503) | 공식 공고 URL(fanfandaero.kr …?sprtBizCd={id}, 13/13 link 존재) |
| smallbiz 상세 URL | 불안정 — 2027-01-01 13:04 KST 13건 중 8건 200(x-dp-seo-detail 1)·5건 503(2302 B, retry-after 300), 2026년 ID 404 | 0건(임시조치) 또는 13건 정적 생성(근본) |

#### W-03 edit 0 — /welfare 인라인 JS detailHref() — smallbiz는 공식 공고 URL로 분기(fallback /welfare?tab=smallbiz)

```text
// before (find)
      if (o.kind === "scholar") return "/welfare/scholarship/" + encodeURIComponent(id);
      return "/welfare/" + encodeURIComponent(o.kind) + "/" + encodeURIComponent(id);
```
```text
// after (replace)
      if (o.kind === "scholar") return "/welfare/scholarship/" + encodeURIComponent(id);
      // W-03: 소상공인 상세 정적 페이지(/welfare/smallbiz/{id})가 아직 없어 공식 공고 원문으로 연결
      if (o.kind === "smallbiz") return DP.safeUrl(o.link) || "/welfare?tab=smallbiz";
      return "/welfare/" + encodeURIComponent(o.kind) + "/" + encodeURIComponent(id);
```

#### W-03 edit 1 — /welfare 인라인 JS cardHtml() — smallbiz footer: 깨진 '상세 보기' 버튼 제거, '공고 원문 ↗'으로 변경

```text
// before (find)
      var link = DP.safeUrl(o.link);
      var foot = '<a class="ap-btn ap-btn-sm" href="' + esc(detailHref(o)) + '" data-detail="' + esc(o.key) + '">상세 보기</a>' +
        (link ? '<a class="ap-btn ap-btn-sm ap-btn-primary" href="' + esc(link) + '" target="_blank" rel="noopener nofollow">공식 안내 ↗</a>' : "");
```
```text
// after (replace)
      var link = DP.safeUrl(o.link);
      var isExt = o.kind === "smallbiz";
      var foot = (isExt ? "" : '<a class="ap-btn ap-btn-sm" href="' + esc(detailHref(o)) + '" data-detail="' + esc(o.key) + '">상세 보기</a>') +
        (link ? '<a class="ap-btn ap-btn-sm ap-btn-primary" href="' + esc(link) + '" target="_blank" rel="noopener nofollow">' + (isExt ? "공고 원문 ↗" : "공식 안내 ↗") + '</a>' : "");
```

#### W-03 edit 2 — /welfare 인라인 JS cardHtml() — smallbiz 제목 링크 새 창 + noopener

```text
// before (find)
        '<h3 class="ap-card-title"><a href="' + esc(detailHref(o)) + '">' + esc(o.title) + "</a></h3>" +
```
```text
// after (replace)
        '<h3 class="ap-card-title"><a href="' + esc(detailHref(o)) + '"' + (isExt ? ' target="_blank" rel="noopener nofollow"' : '') + '>' + esc(o.title) + "</a></h3>" +
```

#### W-03 edit 3 — /welfare 인라인 JS 카드 클릭 핸들러 — smallbiz 카드 클릭은 새 창으로 공식 공고 열기

```text
// before (find)
        if (card && !ev.target.closest("a,button")) { location.href = card.getAttribute("data-href"); return; }
```
```text
// after (replace)
        if (card && !ev.target.closest("a,button")) { var h = card.getAttribute("data-href"); if (card.getAttribute("data-kind") === "smallbiz") { window.open(h, "_blank", "noopener"); } else { location.href = h; } return; }
```

#### 운영 조치

- 근본 해결(권장): 동적/정적 상세 페이지 생성이 13건 모두 안정적으로 200을 반환하도록 고친 뒤(/welfare/smallbiz/{id}, sitemap.xml 등록) 위 detailHref 분기를 되돌려 /welfare/smallbiz/{id}로 복원한다. 2027-01-01 13:04 KST 기준 동적 상세 렌더러(x-dp-seo-detail)가 13건 중 8건만 200, 5건은 503이다.
- 임시조치(위 edits)만 적용할 때는 smallbiz 카드가 외부 공고 원문(fanfandaero.kr)으로 바로 나가므로 허브 체류·내부링크가 줄어든다. 상세 페이지가 13건 모두 안정화되기 전까지만 유지 권장.

- **확인 방법**: 치환 후 /welfare 소상공인 탭(또는 전체 탭 하단)에서 카드 클릭·제목 링크 href가 https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd={id}인지 확인. data-href에도 같은 외부 URL이 들어가고, '상세 보기' 버튼은 smallbiz 카드에만 사라진다. 장학금·중앙부처·지자체·보조금24 카드는 기존 /welfare/{kind}/{id} 그대로.
- **메모**: detailHref() 반환값은 cardHtml의 data-href·제목 href·(비-smallbiz) 상세 보기 버튼 3곳에만 쓰인다. smallbiz는 link가 13/13 존재하지만 만약을 위해 fallback /welfare?tab=smallbiz를 둔다.

### W-04 (P2) 보조금24 만료 1건(수산경영인회생자금, 119200000044)에 '마감' 배지 없음 + '모집 중만' 필터 통과 — period 끝 날짜 파싱 + 마감 배지

- **영향**: 보조금24 항목에는 start·end 필드가 없어 openFromPeriod()가 null을 반환한다. ddayBadge()는 scholar·smallbiz만 배지 처리하므로 이 건은 배지 없이 남고, filtered()의 '모집 중만'은 isOpen===false만 제외하므로 null인 만료 건이 통과한다(2026-12-10 만료).
- **대상**: /welfare 인라인 JS welfareItems()·openFromPeriod()·ddayBadge()

| 항목 | before | after |
|---|---|---|
| 만료 보조금24 건 | isOpen null · 배지 없음 · '모집 중만' 통과 | isOpen false · '마감' 배지 · '모집 중만' 제외 |
| period 파싱 성공 건 | 0/50 | 1/50 (119200000044: 2026.1.1.~2026.12.10. → 2026-01-01~2026-12-10) |

#### W-04 edit 0 — /welfare 인라인 JS — openFromPeriod() 앞에 parsePeriodRange() 추가

```text
// before (find)
    function openFromPeriod(period, start, end) {
```
```text
// after (replace)
    function parsePeriodRange(period) {
      var ms = String(period || "").match(/20\d\d[.\-\/]\d{1,2}[.\-\/]\d{1,2}/g);
      if (!ms || !ms.length) return { start: "", end: "" };
      function iso(s) { var p = s.split(/[.\-\/]/); return p[0] + "-" + ("0" + p[1]).slice(-2) + "-" + ("0" + p[2]).slice(-2); }
      return { start: iso(ms[0]), end: iso(ms[ms.length - 1]) };
    }
    function openFromPeriod(period, start, end) {
```
- 메모: 정규식은 4자리 연도가 있는 날짜 범위만 잡는다(예: '2026.1.1.~2026.12.10.'). '5.1.~5.31.' 같은 월·일만 있는 반복 신청 문구는 무시한다.

#### W-04 edit 1 — /welfare 인라인 JS welfareItems() — benefit24의 end 없음 → period에서 start·end 보정

```text
// before (find)
      return src.items.map(function (it) {
        var obj = {
```
```text
// after (replace)
      return src.items.map(function (it) {
        var pr = (kind === "benefit24" && !it.end) ? parsePeriodRange(it.period) : null;
        var pStart = it.start || (pr && pr.start) || "";
        var pEnd = it.end || (pr && pr.end) || "";
        var obj = {
```

#### W-04 edit 2 — /welfare 인라인 JS welfareItems() — 보정한 start·end로 isOpen·dday 계산

```text
// before (find)
          period: it.period || "", start: it.start || "", end: it.end || "",
          isOpen: openFromPeriod(it.period, it.start, it.end), isUpcoming: false, dday: ddayFromEnd(it.end),
```
```text
// after (replace)
          period: it.period || "", start: pStart, end: pEnd,
          isOpen: openFromPeriod(it.period, pStart, pEnd), isUpcoming: false, dday: ddayFromEnd(pEnd),
```

#### W-04 edit 3 — /welfare 인라인 JS ddayBadge() — 보조금24 만료(isOpen===false)에 '마감' 배지

```text
// before (find)
    function ddayBadge(o) {
      if (o.kind !== "scholar" && o.kind !== "smallbiz") return "";
```
```text
// after (replace)
    function ddayBadge(o) {
      if (o.kind === "benefit24" && o.isOpen === false) return '<span class="ap-badge">마감</span>';
      if (o.kind !== "scholar" && o.kind !== "smallbiz") return "";
```

- **확인 방법**: 치환 후 /welfare 보조금24 탭에서 '수산경영인회생자금' 카드에 '마감' 배지가 보이고, '모집 중만' 체크 시 그 카드가 사라진다(나머지 49건 유지). 콘솔에서 isOpen===null인 benefit24 항목이 0건.
- **메모**: period가 '2026.1.1.~2026.12.10.' 형태라 파싱 결과는 start 2026-01-01, end 2026-12-10이다. 필터·배지 모두 isOpen false로 동작한다.

### W-05 (P2) 복지 API 4종 신선도 — 정상 응답은 2027-01-01 04:50 revalidated(소상공인 2027년 13건 모집 중)이나, 캐시 키 변형(?size=100&page=1)에서 2026 스냅샷 폴백(total 118·year 2026·builtAt 2026-12-27 14:41·snapshot=true)이 간헐 노출

- **영향**: 정상 응답 4종은 2027-01-01 기준으로 갱신돼 있다(중앙부처 458·지자체 4,786·보조금24 10,847·소상공인 13건, builtAt 2027-01-01 04:50(지자체 08:53), revalidated true). 다만 같은 API를 다른 캐시 키(?size=100&page=1)로 부르면 2026-12-27 14:41 스냅샷(SNAPSHOT, smallbiz year=2026·total 118)이 간헐 반환된다(2027-01-01 08:53 KST 교차검수 관측). 이 폴백이 페이지에 실리면 허브 기준일이 2026-12-27로 내려가고 소상공인 탭이 2026년 공고(모집 중 1/118건)로 바뀐다. 캐시 키 정규화·폴백 재수집으로 정상 응답만 쓰도록 고정해야 한다.
- **대상**: 공공데이터 수집·스냅샷 파이프라인·엣지 캐시 키(운영 이슈, 허브 코드 아님)

| 항목 | before | after |
|---|---|---|
| API meta.builtAt(정상 응답) | 폴백 변형: 2026-12-27 14:41 (snapshot=true) | 정상 응답 확인: 2027-01-01 04:50(지자체 08:53), revalidated true |
| smallbiz year / 모집 중 | 폴백: year=2026 · 1/118건(202616050500) / 정상: year=2027 · 13/13건(2027-01-01 기준) | 정상 응답(2027) 고정 — 폴백(SNAPSHOT) 차단 |
| scholarships baseDate | 2026-12-26 | 원자료 갱신 시 함께 |

#### 운영 조치

- 엣지 캐시 키 정규화: /api/public/welfare/smallbiz?size=100 과 ?size=100&page=1 이 다른 캐시 항목으로 저장돼 SNAPSHOT 폴백이 섞여 나온다. 쿼리 정규화 또는 SNAPSHOT 응답을 정상 응답으로 덮어쓰기해 정상 2027 응답만 제공되게 한다.
- 복지 API 4종 스냅샷 폴백 응답(snapshot=true)이 남아 있는지 확인하고 재수집. 허브 기준일은 setStats()가 불러온 자료의 최신 builtAt/baseDate를 보여주므로 정상 응답이면 2027-01-01로 표시된다.
- W-01 B안(scripts/build_scholarships.py 일일 재계산)과 함께 배포하면 기준일·D-day·모집 중 표시가 매일 자동으로 맞는다.

- **확인 방법**: 정상 응답 4종 meta.builtAt 2027-01-01 04:50 이상·revalidated true, smallbiz year 2027·13건. x-dp-cache가 SNAPSHOT인 응답이 다시 관측되지 않는지 확인. /welfare 소상공인 탭 13건·'모집 중만' 13건, 허브 하단 기준일 2027-01-01.
- **메모**: 코드 결함이 아닌 수집·캐시 운영 이슈. 위 edits 없음(허브 코드는 정상 동작). v1.0.0의 '4종 2026-12-27 스냅샷 고정·smallbiz year=2026' 진단은 폴백 변형 관측을 정상 응답으로 오인한 것이라 v1.1.0에서 정정했다.

### W-06 (P3) 장학금 상세 페이지(/welfare/scholarship/{id}) D-day가 정적 HTML에 박혀 있음 — 04:55 재빌드로 현재(2027-01-01)는 정상, 내일부터 다시 1일씩 어긋남

- **영향**: 감사 중 04:55 KST 재빌드로 상세 22건이 정상화됐다(college-218 마감, college-315/321/322/323 D-58, high-1155 D-55, high-410 D-58). 그러나 배지·D-day가 정적 HTML에 구워져 있어 매일 재빌드하지 않으면 2027-01-02부터 1일씩 어긋난다(허브 W-01과 같은 뿌리).
- **대상**: 장학금 상세 정적 페이지 생성기(이 저장소 밖)

| 항목 | before | after |
|---|---|---|
| 상세 배지 D-day | 2027-01-01 05:03 재확인 기준 정상(D-55·D-58·마감) | 매일 재빌드 또는 클라이언트 계산으로 유지 |

#### 운영 조치

- W-01 B안(scripts/build_scholarships.py 일일 재계산)이 돌면 상세 페이지 생성도 같은 날짜 기준으로 다시 빌드하도록 묶는다.
- 또는 상세 템플릿에서 배지에 data-start·data-end 속성을 넣고 허브 api-corners.js의 DP.todayKst()로 D-day를 다시 그리게 한다(허브 scholarItems() 재계산과 같은 로직).

- **확인 방법**: 다음 날(2027-01-02) 상세 페이지 D-day가 실제(end−today)와 1일 이내로 일치하는지 표본 6건 확인.
- **메모**: 감사 보고서 §W-06(참고) 항목. 2027-01-01 현재는 정상이라 긴급 패치는 불필요.

### C-01 (P1) 연말정산 환급액 계산기 고향사랑기부금 세액공제 — 20만원 초과분부터 36,000원 과소(상수 4,400,000이 1/10 오타, 44,000,000이 정답)

- **영향**: computeHometown()의 20만원 초과 구간 상수 4,400,000이 44,000,000의 1/10 오타다. 20만원 경계에서 값이 불연속(200,000원→130,909 / 200,001원→94,909)이고, 300,000원 109,909(정답 145,909), 100만원 214,909(250,909), 2,000만원 3,064,909(3,100,909)로 36,000원씩 작다.
- **대상**: year-end-refund.js L813 computeHometown()

| 항목 | before | after |
|---|---|---|
| 20만원 초과 구간 상수 | 4,400,000 | 44,000,000 |
| 고향사랑기부금 300,000원 세액공제 | 109,909원 | 145,909원 |
| 1,000,000원 | 214,909원 | 250,909원 |
| 20,000,000원 | 3,064,909원 | 3,100,909원 |
| 300,000원 특별재난(30%) | 124,909원 | 160,909원 |

#### C-01 edit 0 — year-end-refund.js L813 computeHometown() — 20만원 초과 구간 상수

```text
// before (find)
    else credit = Math.floor((100000000 + 4400000 + (d - 200000) * (disaster ? 30 : 15) * 11) / 1100);
```
```text
// after (replace)
    else credit = Math.floor((100000000 + 44000000 + (d - 200000) * (disaster ? 30 : 15) * 11) / 1100);
```
- 메모: 100,000×100/110 = 100,000,000/1100, 100,000×40% = 44,000,000/1100, 초과분×15%×1.1 = (d-200000)×15×11/1100. 2027년 귀속(권역별 50%·25%)은 이 계산기(2026년 귀속) 대상이 아니다.

- **확인 방법**: computeHometown(amount,false)가 100,000→90,909 / 150,000→110,909 / 200,000→130,909 / 200,001→130,909 / 300,000→145,909 / 1,000,000→250,909 / 20,000,000→3,100,909, computeHometown(300,000,true)→160,909 인지 확인.
- **메모**: 20만원 경계 연속성 확인: 수정 전 200,000→130,909 / 200,001→94,909(불연속), 수정 후 200,001→130,909(연속).

### C-02 (P1) 실업급여 계산기 표·그래프가 Math.round를 써서 상한액 70,568.64원을 70,569원으로 표기 — 실제 지급액(floor 70,568원)과 1원 불일치

- **영향**: 상한액·60% 산정액을 Math.round로 표시해 상한 70,568.64원이 70,569원으로 보이지만, 실제 1일 구직급여일액(dailyBenefit)은 Math.floor로 70,568원이다. 같은 결과 표 안에서 '상한액 70,569원 / 1일 구직급여일액 70,568원'이 나란히 표시된다. NUM-02 적용 후에도 그대로 남는다.
- **대상**: calculators.js id="unemployment" render() — 그래프 2곳(L1499·L1501) + 결과 표 2곳(L1507·L1509)

| 항목 | before | after |
|---|---|---|
| 1일 상한액 표기 | 70,569원 (Math.round(70,568.64)) | 70,568원 (Math.floor — dailyBenefit과 일치) |
| 60% 산정액 표기(상한 구간) | 70,569원 | 70,568원 |

#### C-02 edit 0 — calculators.js id="unemployment" 그래프 — 60% 산정액 text

```text
// before (find)
{ label: "60% 산정액", value: r.benefit60, color: COLORS[0], text: won(Math.round(r.benefit60)) },
```
```text
// after (replace)
{ label: "60% 산정액", value: r.benefit60, color: COLORS[0], text: won(Math.floor(r.benefit60)) },
```

#### C-02 edit 1 — calculators.js id="unemployment" 그래프 — 상한액 text (NUM-02에서 label이 '1일 상한액'으로 바뀌어도 이 find는 그대로 일치)

```text
// before (find)
value: r.upperDaily, color: COLORS[2], text: won(Math.round(r.upperDaily)) },
```
```text
// after (replace)
value: r.upperDaily, color: COLORS[2], text: won(Math.floor(r.upperDaily)) },
```
- 메모: label은 건드리지 않아 NUM-02 적용 전(현행/개정 상한액)과 적용 후(1일 상한액) 모두 같은 find가 일치한다.

#### C-02 edit 2 — calculators.js id="unemployment" 결과 표 — 60% 산정액

```text
// before (find)
'<tr><td>60% 산정액</td><td>' + won(Math.round(r.benefit60)) + '</td></tr>' +
```
```text
// after (replace)
'<tr><td>60% 산정액</td><td>' + won(Math.floor(r.benefit60)) + '</td></tr>' +
```

#### C-02 edit 3 — calculators.js id="unemployment" 결과 표 — 상한액

```text
// before (find)
'<tr><td>상한액 (' + esc(r.upperRegimeApplied) + ')</td><td>' + won(Math.round(r.upperDaily)) + '</td></tr>' +
```
```text
// after (replace)
'<tr><td>상한액 (' + esc(r.upperRegimeApplied) + ')</td><td>' + won(Math.floor(r.upperDaily)) + '</td></tr>' +
```

- **확인 방법**: NUM-02(53e74a39) 적용 후 이직일 2027-01-15·3개월 12,000,000원·90일·8시간 기본 입력에서 1일 구직급여일액 70,568원, 그래프 '60% 산정액 70,568원', '1일 상한액 70,568원', 표 '60% 산정액 70,568원 / 상한액 (2027년 시행령(확정)) 70,568원'으로 모두 일치하는지 확인. (3개월 4,500,000원 입력은 60% 산정액 30,000원·하한 적용 68,480원이 정답이다.)
- **메모**: 하한액·적용 1일 급여는 이미 exact 값(68,480원 / Math.floor)이라 변경 없음. r.lowerDaily 하한 그래프의 Math.round는 68,480 정수라 영향 없음(그대로 둠).

### C-03 (P1) /calc/unemployment 제목·headline 6곳의 '상한 68,100원' 잔존 — NUM-02 v1.1.0(53e74a39)이 본문·메타·FAQ를 정리한 뒤 남은 마지막 상한 표기

- **영향**: 2027 수치 동기화 팩 v1.1.0(53e74a39)의 NUM-02가 계산 예시 1·메타 설명·FAQ·계산 방식·근거 카드·기준일을 2027년 기준으로 이미 정리했다. 그러나 <title>·og:title·og:image:alt·twitter:title·twitter:image:alt·JSON-LD Article.headline 6곳은 '2027 실업급여 모의계산기 — 하한 68,480원·상한 68,100원·소정급여일수'로 남아, 같은 페이지 메타 설명의 '상한 70,568원(확정, 대통령령 제37052호)'과 모순된다.
- **대상**: /calc/unemployment 정적 HTML <title>·og·twitter·JSON-LD headline 6곳

| 항목 | before | after |
|---|---|---|
| 제목(tag·og·twitter·headline 6곳) | 하한 68,480원·상한 68,100원·소정급여일수 | 하한 68,480원·상한 70,568원·소정급여일수 |
| 계산 예시 1·메타·FAQ·계산 방식·근거 카드 | v1.0.0 시점 68,100원·공포 전 잔존 | NUM-02 v1.1.0(53e74a39)이 이미 2027년 기준으로 치환 — 이 팩 추가 편집 없음 |
| 잔존 '68,100'(적용 후) | 4곳(v1.0.0 기준) | 3곳 — 모두 2026년 이전 이직 문맥(입력표 종전 시행령·계산 방식·근거 카드 부칙) |

#### C-03 edit 0 — /calc/unemployment 제목·headline 6곳 일괄 — '상한 68,100원'을 '상한 70,568원'으로

```text
// before (find)
2027 실업급여 모의계산기 — 하한 68,480원·상한 68,100원·소정급여일수
```
```text
// after (replace)
2027 실업급여 모의계산기 — 하한 68,480원·상한 70,568원·소정급여일수
```
- 메모: 발생 6곳 모두 치환: <title>, og:title, og:image:alt, twitter:title, twitter:image:alt, JSON-LD Article.headline. NUM-02 v1.1.0 적용 전후 모두 같은 find가 일치한다.

- **확인 방법**: NUM-02 v1.1.0(53e74a39) → 이 edit 순서로 적용 후 /calc/unemployment에서 <title>이 '2027 실업급여 모의계산기 — 하한 68,480원·상한 70,568원·소정급여일수 | 디픽넷'이고 '상한 68,100원' 0건. '68,100'은 3곳(입력표 '종전 시행령(68,100원)', 계산 방식 '2027-01-01 전 이직 68,100원', 근거 카드 부칙 '종전 68,100원')만 남으며 모두 2026년 이전 이직 문맥. '공포 전' 0건, '2026-12-22 기준' 0건. 예시 1 '하한액 68,480원 / 상한액 70,568원' 확인.
- **메모**: v1.0.0의 C-03 edit 10건 중 9건(예시 1 3문장, 메타 설명, FAQ, 계산 방식 3줄, 근거 카드)은 53e74a39 NUM-02 v1.1.0이 같은 내용으로 이미 치환해 find가 사라졌다. 남은 1건(제목·headline 6곳)만 이 팩에서 치환한다. NUM-02 e31이 출처 링크의 '시행령 개정 입법예고' 항목도 시행령 제68조 개정 링크로 교체했다.

### C-04 (P2) 병원비 계산기 — 1세 이상 6세 미만 아동 외래 본인부담률 70% 감경 미반영(3세 아동 의원 외래를 30%로 계산)

- **영향**: 국민건강보험법 시행령 별표 2 제3호 다목: 1세 이상 6세 미만 아동이 외래진료를 받으면 본인이 부담할 비용의 부담률이 70%로 경감된다(의원 30→21%, 병원 40→28%, 종합병원 50→35%, 읍·면 병원 35→24.5%, 종합 45→31.5%). 그러나 환자 구분이 일반/임신부/1세 미만 영유아뿐이고 '계산 범위 밖'에도 적혀 있지 않아 3세 아동의 의원 외래(총액 100,000원)를 30,000원으로 계산한다(정답 21,000원).
- **대상**: /calc/medical-bill 인라인 calc()·환자 구분 select·근거 카드·상급종합 안내

| 항목 | before | after |
|---|---|---|
| 의원 외래 본인부담률(아동) | 30% | 21% (부담률×0.7) |
| 병원(동 지역) | 40% | 28% |
| 병원(읍·면) | 35% | 24.5% |
| 종합병원(동 지역) | 50% | 35% |
| 종합병원(읍·면) | 45% | 31.5% |
| 급여 100,000원·의원 외래 아동 | 30,000원 | 21,000원 |

#### C-04 edit 0 — /calc/medical-bill 환자 구분 select — 1세 이상 6세 미만 옵션 추가

```text
// before (find)
              <option value="infant">1세 미만 영유아</option>
```
```text
// after (replace)
              <option value="infant">1세 미만 영유아</option>
              <option value="child6">1세 이상 6세 미만 아동</option>
```

#### C-04 edit 1 — /calc/medical-bill 환자 구분 hint

```text
// before (find)
<span class="hint">임신부와 1세 미만 영유아는 외래 본인부담률이 낮습니다.</span>
```
```text
// after (replace)
<span class="hint">임신부, 1세 미만 영유아, 1세 이상 6세 미만 아동은 외래 본인부담률이 낮습니다.</span>
```

#### C-04 edit 2 — /calc/medical-bill 입력 항목 표 — 환자 구분

```text
// before (find)
<th scope="row">환자 구분</th><td>일반 / 임신부 / 1세 미만 영유아 · 외래에만 적용</td>
```
```text
// after (replace)
<th scope="row">환자 구분</th><td>일반 / 임신부 / 1세 미만 영유아 / 1세 이상 6세 미만 아동 · 외래에만 적용(아동은 부담률의 70%)</td>
```

#### C-04 edit 3 — /calc/medical-bill 인라인 calc() — patientType 허용 목록에 child6 추가

```text
// before (find)
var patientType = (inp.patientType === "pregnant" || inp.patientType === "infant") ? inp.patientType : "general";
```
```text
// after (replace)
var patientType = (inp.patientType === "pregnant" || inp.patientType === "infant" || inp.patientType === "child6") ? inp.patientType : "general";
```

#### C-04 edit 4 — /calc/medical-bill 인라인 calc() — child6면 일반환자 부담률(읍·면 포함)×0.7

```text
// before (find)
        var rate;
        if (institution === "clinic") rate = RATES.outpatient.clinic[patientType];
        else if (institution === "hospital") rate = patientType === "general" ? (rural ? 35 : 40) : RATES.outpatient.hospital[patientType];
        else rate = patientType === "general" ? (rural ? 45 : 50) : RATES.outpatient.general[patientType];
        copayRatePct = rate;
        benefitCopay = benefitTotal * rate / 100;
```
```text
// after (replace)
        var rate;
        var baseType = patientType === "child6" ? "general" : patientType;
        if (institution === "clinic") rate = RATES.outpatient.clinic[baseType];
        else if (institution === "hospital") rate = baseType === "general" ? (rural ? 35 : 40) : RATES.outpatient.hospital[baseType];
        else rate = baseType === "general" ? (rural ? 45 : 50) : RATES.outpatient.general[baseType];
        if (patientType === "child6") rate = Math.round(rate * 0.7 * 100) / 100;
        copayRatePct = rate;
        benefitCopay = benefitTotal * rate / 100;
```
- 메모: baseType을 general로 두고 읍·면 가산(35%/45%)까지 반영한 뒤 0.7을 곱해 24.5%/31.5%도 맞춘다. Math.round(…×100)/100으로 부동소수점 오차(예: 45×0.7=31.499999999999996)를 없애 copayRatePct가 21·28·24.5·35·31.5로 깔끔하게 표시된다.

#### C-04 edit 5 — /calc/medical-bill 기준과 근거 카드 — 외래 본인부담률 카드에 아동 70% 추가

```text
// before (find)
임신부는 10/20/30/40%, 1세 미만 영유아는 5/10/15/20%로 낮아집니다.
```
```text
// after (replace)
임신부는 10/20/30/40%, 1세 미만 영유아는 5/10/15/20%로 낮아집니다. 1세 이상 6세 미만 아동이 외래진료를 받으면 본인부담률의 70%가 적용됩니다(의원 21%, 병원 28%, 종합병원 35%, 읍·면 병원 24.5%·종합병원 31.5% — 국민건강보험법 시행령 별표 2 제3호다목).
```

#### C-04 edit 6 — /calc/medical-bill 상급종합병원 안내 문구 — 아동 70% 미반영 사실 명시

```text
// before (find)
임신부는 40%, 1세 미만 영유아는 20%가 적용됩니다.</div>'
```
```text
// after (replace)
임신부는 40%, 1세 미만 영유아는 20%가 적용됩니다. 1세 이상 6세 미만 아동의 부담률 70% 감경은 상급종합병원의 진찰료 전액 구조와 적용 관계가 확정되지 않아 이 계산에 반영하지 않았습니다.</div>'
```

- **선택 보완(이 팩 미포함)**: 2027-01-01 시행 연 300회 초과 외래 90%(301회째부터, 18세 미만 아동·임산부·산정특례 등 예외)는 NUM-13이 안내문만 추가했고 계산 입력에는 없다. 반영하려면 '연간 외래진료 횟수' 입력을 추가해 301회째부터 benefitCopay = benefitTotal × 0.9로 계산·배너 표시하는 별도 패치가 필요하다(감사 C-04 ②, 선택).
- **확인 방법**: 치환 후 /calc/medical-bill에서 환자 구분 '1세 이상 6세 미만 아동' 선택 시: 의원(동·읍면) 21%, 병원 동 28%·읍면 24.5%, 종합병원 동 35%·읍면 31.5%; 급여 100,000원·의원 → 급여 본인부담금 21,000원. 기존 일반·임신부·1세 미만 결과는 변하지 않는다.
- **메모**: 상급종합병원 외래는 '진찰료 전액 + (총액−진찰료)×60%' 구조라 70% 감경 적용 관계가 별도 확인 필요해 미반영(안내 문구로 명시). 치과·한의원·보건의료원은 기관 선택지에 없어 범위 밖. 1세 미만 영유아·임신부 계산은 기존 그대로.

### C-05 (P2) /calc/customs-duty — 2027-01-01 시행 전자상거래물품 특별통관(전용 통관목록 DKX·일회용 인증번호) 안내 누락

- **영향**: 2026-12-31로 기존 통관목록(936) 거래유형 A 유예가 끝나 2027-01-01 신고분부터 전자상거래물품(직구·구매대행·배송대행)은 전용 통관목록(DKX)으로 제출해야 하고 개인통관고유부호·주문별 6자리 일회용 인증번호 검증이 적용된다. 인증번호가 일치하지 않으면 통관목록·수입신고가 접수되지 않고(관세청고시 제2026-51호 제13조⑤), DKX 제출이 어려우면 일반 수입신고를 할 수 있다. 일반 수입신고로 가면 미국 발송 200달러 면세 특례 대신 150달러 기준이 적용되고 일반통관 수수료(배송대행사 공지 기준 3,300원, 업체·건별로 다를 수 있음)가 붙을 수 있다. 계산기의 '미국 목록통관 200달러' 로직 자체는 유효하지만 이 안내가 어디에도 없다.
- **대상**: /calc/customs-duty 인라인 render() 결과 메시지 + '꼭 확인하세요' 목록

| 항목 | before | after |
|---|---|---|
| 기존 통관목록(936) 전자상거래 신고 | 안내 없음(2026-12-31까지 유예) | 2027-01-01부터 불가 → 전용 통관목록(DKX) |
| 일회용 인증번호(6자리) | 안내 없음 | 주문별 6자리, 2026-08-28 이후 개인통관고유부호 발급·변경·갱신·재발급자부터 순차 적용 |
| 일반 수입신고 이용 시 미국발 면세 | 200달러 특례 그대로 안내 | 150달러 기준 + 일반통관 수수료(배송대행사 공지 기준 3,300원, 업체별 차이 있음) 가능 |

#### C-05 edit 0 — /calc/customs-duty render() — 목록통관 선택 시 2027 특별통관 안내 배너 추가

```text
// before (find)
    if (r.fromUS && r.clearance === "list") {
      html += '<div class="msg">미국에서 보낸 목록통관 특송물품은 200달러까지 면세입니다(한·미 FTA 특송 특례). 일반 수입신고나 목록통관 배제 품목은 150달러 기준입니다.</div>';
    }
```
```text
// after (replace)
    if (r.fromUS && r.clearance === "list") {
      html += '<div class="msg">미국에서 보낸 목록통관 특송물품은 200달러까지 면세입니다(한·미 FTA 특송 특례). 일반 수입신고나 목록통관 배제 품목은 150달러 기준입니다.</div>';
    }
    if (r.clearance === "list") {
      html += '<div class="msg">2027-01-01 신고분부터 전자상거래물품(직구·구매대행·배송대행)은 기존 통관목록(936) 대신 전용 통관목록(DKX)으로 제출해야 합니다. 개인통관고유부호와 주문별 6자리 일회용 인증번호가 일치하지 않으면 통관목록·수입신고가 접수되지 않으며(관세청고시 제2026-51호 제13조⑤, 인증번호는 2026-08-28 이후 개인통관고유부호를 발급·변경·갱신·재발급한 사람부터 순차 적용), DKX 제출이 어려우면 일반 수입신고를 할 수 있습니다. 일반 수입신고로 가면 미국 발송 200달러 면세 대신 150달러 기준이 적용되고 일반통관 수수료(배송대행사 공지 기준 3,300원, 업체·건별로 다를 수 있음)가 붙을 수 있습니다(관세청 2026-12-23 공지).</div>';
    }
```
- 메모: 미국 발송+목록통관인 경우 기존 200달러 안내 바로 아래에 이 배너가 이어 붙는다. 그 외 국가 목록통관에서도 같은 규정이 적용되므로 clearance==='list' 전체에 표시한다.

#### C-05 edit 1 — /calc/customs-duty '꼭 확인하세요' — 2027 전자상거래 특별통관 항목 추가

```text
// before (find)
<li>이 계산 결과는 참고용 추정치이며 세무·법률 자문이 아닙니다. 실제 세액은 관세청 해외직구물품 예상세액 조회나 관세청 고객지원센터(125)에서 확인하세요.</li>
```
```text
// after (replace)
<li>2027년 1월 1일 신고분부터 전자상거래물품(직구·구매대행·배송대행)은 기존 통관목록(936) 대신 전용 통관목록(DKX)으로 제출해야 하며, 개인통관고유부호와 주문별 6자리 일회용 인증번호가 일치해야 통관목록·수입신고가 접수됩니다(관세청고시 제2026-51호 제13조⑤·2026-12-23 공지, 인증번호는 2026-08-28 이후 개인통관고유부호를 발급·변경·갱신·재발급한 사람부터 순차 적용). DKX 제출이 어려우면 일반 수입신고를 할 수 있고, 이때 미국 발송 200달러 면세 대신 150달러 기준이 적용되며 일반통관 수수료(배송대행사 공지 기준 3,300원, 업체·건별로 다를 수 있음)가 붙을 수 있습니다.</li><li>이 계산 결과는 참고용 추정치이며 세무·법률 자문이 아닙니다. 실제 세액은 관세청 해외직구물품 예상세액 조회나 관세청 고객지원센터(125)에서 확인하세요.</li>
```

- **확인 방법**: 치환 후 /calc/customs-duty에서 목록통관(기본값) 선택 시 결과 상단 메시지에 'DKX'·'2027-01-01 신고분부터' 배너 표시(미국 선택 시 200달러 안내 + 배너 2개). 일반 수입신고 선택 시 배너 없음. '꼭 확인하세요' 목록에 새 항목 표시.
- **메모**: 계산 로직·면세 한도(미국 목록통관 200달러)는 그대로 유효하다. 일회용 인증번호는 전자상거래 전용 통관플랫폼 개통 이후 개인통관고유부호를 발급·변경·갱신·재발급한 사람부터 순차 적용(고시 부칙 제2조③)이라 '모든 사람에게 2027-01-01부터 즉시 의무'로 쓰지 않았다. P3-1에 따라 '인증 누락 → 일반 수입신고 전환'이라는 인과를 고시 제13조⑤ 문언대로 '일치하지 않으면 접수되지 않음 + DKX 제출이 어려우면 일반 수입신고 가능'으로 정밀화했고, 3,300원은 배송대행사 공지 기준임을 병기했다.

### C-06 (P2) 2026-12-22 공포 세제개편(2027년 귀속) 안내 보강 — 출산·입양 세액공제 폐지, 카드 추가한도 300→200/200→100만원, 문화체육 총급여 제한 폐지, 고향사랑 권역별 공제율, 장기주택저당 실거주·배우자 임차자금 공제

- **영향**: NUM-20은 월세 한도·부양가족 소득요건·대중교통 40% 폐지만 안내한다. 같은 2026-12-22 공포 개정의 나머지 항목(출산·입양 세액공제 폐지, 카드 추가한도 축소, 문화체육 30% 총급여 제한 폐지, 고향사랑기부금 지방우대권역별 공제율, 장기주택저당차입금 실거주 요건, 주택임차자금 원리금 배우자 각자 공제)이 빠져 있어, 2027년 귀속 연말정산(2028년 초)을 준비하는 사용자가 개정 내용을 절반만 알게 된다.
- **대상**: /calc/year-end-refund '꼭 확인하세요' li(NUM-20 치환 문장 끝에 추가) + /calc/card '2026년 귀속 공제율' 카드 span 끝에 추가

| 항목 | before | after |
|---|---|---|
| 출산·입양 세액공제(첫째 30만·둘째 50만·셋째 70만원) | 유지 | 2027-01-01 이후 출산·입양분부터 폐지 |
| 신용카드 등 추가공제 한도 | 총급여 7천만원 이하 300만원·초과 200만원 | 200만원·100만원(100만원씩 축소) |
| 문화체육 사용분 30% | 총급여 7천만원 이하만 | 총급여 제한 없이 적용 |
| 고향사랑기부금 권역별 공제율(10~20만원 / 20만원 초과) | 40% / 15% | 3·4권역 50% / 4권역 25%(시행령 권역 확정 전) |

#### C-06 edit 0 — /calc/year-end-refund '꼭 확인하세요' — NUM-20 치환 문장 끝에 2027년 귀속 개정 보강(적용 순서: NUM-20 먼저)

> 적용 순서: **NUM-20 먼저 적용 후** 이 edit 적용.

```text
// before (find)
2026년 12월 22일 공포된 개정(월세액 한도 1,400만원, 부양가족 기본공제 소득요건 300만원·총급여 750만원, 대중교통 40% 추가공제 폐지)은 2027년 귀속(2028년 초 연말정산)부터 적용됩니다. 2027년 1~2월에 하는 2026년 귀속 연말정산에는 종전 규정이 적용되므로 이 계산기는 2026년 요율(국민연금 4.75%·장기요양 13.14%·고용보험 0.9%)로 계산합니다.
```
```text
// after (replace)
2026년 12월 22일 공포된 개정(월세액 한도 1,400만원, 부양가족 기본공제 소득요건 300만원·총급여 750만원, 대중교통 40% 추가공제 폐지)은 2027년 귀속(2028년 초 연말정산)부터 적용됩니다. 2027년 1~2월에 하는 2026년 귀속 연말정산에는 종전 규정이 적용되므로 이 계산기는 2026년 요율(국민연금 4.75%·장기요양 13.14%·고용보험 0.9%)로 계산합니다. 같은 개정으로 출산·입양 세액공제(첫째 30만·둘째 50만·셋째 이상 70만원)는 2027년 1월 1일 이후 출산·입양분부터 폐지되고, 신용카드 등 추가공제 한도는 총급여 7천만원 이하 200만원·초과 100만원으로 100만원씩 줄며(전통시장·문화체육 사용분, 문화체육 30%는 총급여 제한 없이 적용), 고향사랑기부금은 지방우대권역별로 공제율이 갈립니다(3·4권역 10~20만원 50%, 4권역 20만원 초과 25% — 시행령에서 권역 확정 전). 장기주택저당차입금은 실거주 요건, 주택임차자금 원리금 상환액은 주거를 달리하는 배우자도 각자 공제(부부 합산 400만원)로 바뀝니다.
```
- 메모: find는 현재 라이브가 아니라 NUM-20 적용 후 문장과 정확히 일치한다. NUM-20을 먼저 적용한 뒤 이 edit를 적용한다(둘을 합친 최종 문장은 MD 참고).

#### C-06 edit 1 — /calc/card '기준과 근거' 2026년 귀속 공제율 카드 — 2027년 귀속 개정 안내 덧붙임

```text
// before (find)
(조세특례제한법 제126조의2, 2025.12.23 개정, 2028년 12월 31일까지 사용분).
```
```text
// after (replace)
(조세특례제한법 제126조의2, 2025.12.23 개정, 2028년 12월 31일까지 사용분). 2027년 귀속부터는 대중교통 40% 추가공제가 폐지되어 결제수단별 공제로 흡수되고, 신용카드 등 추가공제 한도는 총급여 7,000만원 이하 200만원·초과 100만원으로 100만원씩 줄며(전통시장·문화체육 사용분), 문화체육 사용분 30%는 총급여 제한 없이 적용됩니다(조세특례제한법 제126조의2, 법률 제22152호, 2026-12-22 공포).
```
- 메모: 이 카드는 2026년 귀속 공제율 설명이므로 2026년 계산은 그대로 두고 2027년 귀속 변경만 안내로 덧붙인다.

- **확인 방법**: NUM-20 + 위 edit 후 /calc/year-end-refund에서 '출산·입양 세액공제'·'200만원·초과 100만원'·'4권역 20만원 초과 25%' 문구 확인. /calc/card에서 '2027년 귀속부터는 대중교통 40% 추가공제가 폐지' 문구 확인. 계산 결과 숫자(2026년 귀속)는 변하지 않는다.
- **메모**: 두 계산기 모두 2026년 귀속(2027년 1~2월 연말정산)용이라 세율·한도 계산은 바꾸지 않고 안내만 보강한다.

### C-07 (P2) 연봉 실수령액 계산기 — 과세대상 총급여 0원이어도 국민연금 기준소득월액 하한(41만원)을 적용해 연 246,000원을 공제, 연봉 0원 입력 시 월 실수령 −20,500원

- **영향**: pensionBase = Math.min(6590000, Math.max(410000, …)) 때문에 gross(과세대상 총급여)=0이어도 기준소득월액 410,000원이 잡혀 국민연금 246,000원/년이 공제된다. 연봉 5,000만·비과세 5,000만 입력 시 연 실수령이 49,754,000원(정답 50,000,000원)으로 틀리고, 연봉 0원 입력 시 월 실수령이 −20,500원으로 표시된다.
- **대상**: calculators.js id="salary" calc() — pensionBase 계산

| 항목 | before | after |
|---|---|---|
| 연봉 0원 → 월 실수령 | -20,500원 | 0원 |
| 연봉 50,000,000·비과세 50,000,000 → 연 실수령 | 49,754,000원 | 50,000,000원 |
| 국민연금(과세대상 총급여 0원) | 246,000원 | 0원 |

#### C-07 edit 0 — calculators.js id="salary" calc() — gross<=0이면 pensionBase 0

```text
// before (find)
        var pensionBase = Math.min(6590000, Math.max(410000, Math.floor(monthlyTaxable / 1000) * 1000));
```
```text
// after (replace)
        var pensionBase = gross <= 0 ? 0 : Math.min(6590000, Math.max(410000, Math.floor(monthlyTaxable / 1000) * 1000));
```

- **확인 방법**: 치환 후 /calc/salary에서 ① 연봉 0원 → 월 실수령 0원, 4대보험 0원 ② 연봉 5,000만·월 비과세 500만(연 6,000만 상한)으로 비과세를 연봉과 같게(월 4,166,667원) 넣었을 때 연 실수령 50,000,000원 ③ 일반 기본값(연봉 5,000만·비과세 20만·부양가족 1)은 NUM-01 적용 후 월 3,519,829원 그대로.
- **메모**: gross>0인 일반 입력에는 영향 없다(기존 계산 그대로). healthMonthly·ltcMonthly는 gross=0이면 이미 0이라 추가 가드 불필요.

### C-08 (P3) 최저시급 계산기 도넛 '월급 구성' 두 조각 합이 2,231,714원으로 대표 월급 2,236,300원과 4,586원 불일치(조각은 208.57시간, 대표값은 반올림 209시간)

- **영향**: 도넛 '월급 구성'은 기본급 hourly×weekHours×365/7/12(208.57시간 기준 1,859,762원) + 주휴수당 371,952원 = 2,231,714원인데, 대표 월급은 반올림 209시간 기준 2,236,300원이다. 4,586원 차이로 조각 합이 중심값(224만)·대표 월급과 맞지 않는다.
- **대상**: calculators.js id="minwage" donut() 데이터 2조각

| 항목 | before | after |
|---|---|---|
| 도넛 기본급(208.57h) | 1,859,762원 | 1,864,348원 (monthlyPay − 반올림 주휴수당) |
| 도넛 주휴수당 | 371,952.38원 | 371,952원(반올림) |
| 도넛 조각 합 | 2,231,714원 | 2,236,300원 (209시간 대표 월급과 일치) |

#### C-08 edit 0 — calculators.js id="minwage" donut() — 두 조각을 monthlyPay 기준으로 맞춤

```text
// before (find)
          '<div style="margin-top:16px">' + donut([
            { label: "기본급 (근로시간분)", value: hourly * weekHours * 365 / 7 / 12, color: COLORS[0] },
            { label: "주휴수당", value: monthlyAllowance, color: COLORS[1] }
          ], "월급 구성", numShort(monthlyPay)) + '</div>' +
```
```text
// after (replace)
          '<div style="margin-top:16px">' + donut([
            { label: "기본급 (근로시간분)", value: monthlyPay - Math.round(monthlyAllowance), color: COLORS[0] },
            { label: "주휴수당", value: Math.round(monthlyAllowance), color: COLORS[1] }
          ], "월급 구성", numShort(monthlyPay)) + '</div>' +
```

- **확인 방법**: 치환 후 /calc/minwage 기본값(시급 10,700·8시간·주 5일·개근)에서 도넛 조각 1,864,348원 + 371,952원 = 2,236,300원. 주휴수당 타일(371,952원)과도 일치. 주 15시간 미만(주휴 0)에서는 기본급 = monthlyPay 그대로.
- **메모**: 표·타일의 주휴수당(월 환산)은 won()이 반올림해 371,952원으로 표시되므로 도넛 반올림값과도 일치한다.

### C-09 (P3) 2027-01-01 기준 지난 시즌 문구·기준일 잔존 — 연금저축 계산기 '12월 31일 전에 넣으면'(H1·공유), 카드 계산기 제목 '12월 31일 전 확인할 금액', 연금저축 기본 귀속연도 2026 고정 + pension-credit·card 헤더·안내와 calculators.js 결과 주석의 '기준일 2026-12-22'

- **영향**: 2027-01-01 현재 연금저축·IRP 세액공제 계산기 H1이 '12월 31일 전에 넣으면 얼마 돌려받나', 카드 공제 계산기 <title>·og·twitter·headline(6곳)이 '2026년 귀속, 12월 31일 전 확인할 금액'이라 지난 시즌 문구로 보인다. 또한 연금저축 계산기 기본 귀속연도가 2026(is-active·state)이라 2027-01-01 이후 납입분은 2027년 탭이 최신인데도 2026년이 선택된 채 열린다. 또한 /calc/pension-credit·/calc/card 헤더 '기준일 2026-12-22', 두 페이지의 계산 안내 문구, calculators.js 결과 주석의 '기준일 2026-12-22'(10곳)·'계산 기준 (2026-12-22)'(5곳)가 2027-01-01 기준에 맞지 않는다.
- **대상**: /calc/pension-credit H1·공유·예시·활용·입력표·헤더 기준일 + /calc/card SEO 제목 6곳·헤더 기준일 + calculators.js id="pension-credit" 기본 상태·버튼·결과 주석·기준일

| 항목 | before | after |
|---|---|---|
| 연금저축 H1·공유 제목 | 연금저축·IRP 세액공제 계산기 — 12월 31일 전에 넣으면 얼마 돌려받나 | 연금저축·IRP 세액공제 계산기 — 2027년 납입분 세액공제·환급액 |
| 연금저축 기본 귀속연도 | 2026 (state.taxYear "2026", 2026 버튼 is-active) | 2027 (state.taxYear "2027", 2027 버튼 is-active) |
| 카드 계산기 SEO 제목 6곳 | 연말정산 카드 공제 계산기 — 2026년 귀속, 12월 31일 전 확인할 금액 | 연말정산 카드 공제 계산기 — 2026년 귀속, 2027년 1~2월 연말정산 |
| 기준일 표기(pension-credit·card 헤더, calculators.js 결과 주석) | 기준일 2026-12-22 — 헤더 2곳 + calculators.js 10곳(NUM-18 적용 후에도 잔존) | 기준일 2027-01-01 — calculators.js는 NUM-02가 실업급여 2곳을 먼저 처리하고 남은 8곳 치환 |
| 계산 기준 제목(calculators.js) | 계산 기준 (2026-12-22) 5곳 | 계산 기준 (2027-01-01) 5곳 — NUM-02가 퇴직금 1곳을 먼저 처리하고 남은 4곳 치환 |
| pension-credit·card 계산 안내 문구 | 입력값과 2026-12-22 기준 공개된 법령·요율 / 기준일·반올림 2026-12-22 기준 | 2027-01-01 기준 |

#### C-09 edit 0 — calculators.js id="pension-credit" — 기본 상태 연도 2027

```text
// before (find)
      var state = { taxYear: "2026", incomeType: "earned_only" };
```
```text
// after (replace)
      var state = { taxYear: "2027", incomeType: "earned_only" };
```

#### C-09 edit 1 — calculators.js id="pension-credit" — 귀속 연도 버튼 is-active를 2027로

```text
// before (find)
<button type="button" data-v="2026" class="is-active">2026년</button><button type="button" data-v="2027">2027년</button>
```
```text
// after (replace)
<button type="button" data-v="2026">2026년</button><button type="button" data-v="2027" class="is-active">2027년</button>
```

#### C-09 edit 2 — calculators.js id="pension-credit" 결과 주석 — 연도 고정 문구 제거

```text
// before (find)
'<p class="result-note">· 2026년은 납입분 기준이며 12월 31일까지 실제 입금(계좌 반영)돼야 해당 과세기간 납입으로 인정됩니다.
```
```text
// after (replace)
'<p class="result-note">· 선택한 귀속 연도의 납입분 기준이며 12월 31일까지 실제 입금(계좌 반영)돼야 해당 과세기간 납입으로 인정됩니다.
```

#### C-09 edit 3 — /calc/pension-credit H1 + 공유 제목(2곳) — 시즌 문구 교체

```text
// before (find)
연금저축·IRP 세액공제 계산기 — 12월 31일 전에 넣으면 얼마 돌려받나
```
```text
// after (replace)
연금저축·IRP 세액공제 계산기 — 2027년 납입분 세액공제·환급액
```
- 메모: 발생 2곳 모두 치환: H1(calcPageTitle) + 공유 버튼 data-share-title.

#### C-09 edit 4 — /calc/pension-credit 계산 예시 1 마무리 문장

```text
// before (find)
연금저축 600만 + IRP 300만을 12월 31일 전에 넣으면 지방세 포함 148만 5,000원을 아낄 수 있습니다.
```
```text
// after (replace)
연금저축 600만 + IRP 300만을 2026년 안에 넣으면 지방세 포함 148만 5,000원을 아낄 수 있습니다.
```

#### C-09 edit 5 — /calc/pension-credit 이렇게 활용하세요 — 첫 항목

```text
// before (find)
12월 31일 전에 계좌 입금(반영)까지 마쳐야 2026년 납입으로 인정됩니다.
```
```text
// after (replace)
해당 과세기간(1월 1일~12월 31일)에 계좌 입금(반영)까지 마쳐야 그해 납입으로 인정됩니다. 2027년 귀속 납입분은 2027년 12월 31일까지 입금하면 됩니다.
```

#### C-09 edit 6 — /calc/pension-credit 입력 항목 표 — 귀속 연도 기본값

```text
// before (find)
기본값 2026 · 2027년은 1월 1일 이후 납입분부터 청년 퇴직연금 15% 적용 / 선택: 2026년 · 2027년
```
```text
// after (replace)
기본값 2027 · 2026년은 12월 31일까지 납입분, 2027년은 1월 1일 이후 납입분부터 청년 퇴직연금 15% 적용 / 선택: 2026년 · 2027년
```

#### C-09 edit 7 — /calc/card SEO 제목 6곳 일괄 — '12월 31일 전 확인할 금액' 교체

```text
// before (find)
연말정산 카드 공제 계산기 — 2026년 귀속, 12월 31일 전 확인할 금액
```
```text
// after (replace)
연말정산 카드 공제 계산기 — 2026년 귀속, 2027년 1~2월 연말정산
```
- 메모: 발생 6곳 모두 치환: <title>, og:title, og:image:alt, twitter:title, twitter:image:alt, JSON-LD Article.headline. 카드 계산기의 H1('내 카드 사용액으로 얼마 돌려받을까')은 시즌 문구가 없어 그대로.

#### C-09 edit 8 — calculators.js 결과 주석·공통 as-of 안내 — '기준일 2026-12-22' 일괄 치환(NUM-02 선적용 후 남은 8곳)

```text
// before (find)
기준일 2026-12-22
```
```text
// after (replace)
기준일 2027-01-01
```
- 메모: 발생 8곳 모두 치환(replaceAll): pension-credit·cartax·electricity(연납)·esim-data 2곳·parental-leave·severance·공통 as-of 안내. NUM-02 e11·e12가 실업급여 주석 2곳을 먼저 치환하므로 NUM 적용 전(10곳)과 후(8곳) 모두 같은 find가 일치한다.

#### C-09 edit 9 — calculators.js 계산 기준 제목 — '계산 기준 (2026-12-22)' 일괄 치환(NUM-02 선적용 후 남은 4곳)

```text
// before (find)
계산 기준 (2026-12-22)
```
```text
// after (replace)
계산 기준 (2027-01-01)
```
- 메모: 발생 4곳 모두 치환(replaceAll): pension-credit·cartax·esim-data·parental-leave. NUM-02 e10이 퇴직금 제목 1곳을 먼저 치환한다. 코드 주석 '// 11~15. 신규 계산기 5종 (2026-12-22 기준)'과 법률 공포일 인용은 그대로 둔다.

#### C-09 edit 10 — /calc/pension-credit art-meta — 헤더 기준일

```text
// before (find)
<span>기준일 2026-12-22</span>
```
```text
// after (replace)
<span>기준일 2027-01-01</span>
```
- 메모: 발생 1곳. datePublished·dateModified(2026-12-22T…)와 '법률 제22151호, 2026-12-22 공포' 인용은 그대로 둔다.

#### C-09 edit 11 — /calc/pension-credit 페이지 하단 기준 문구

```text
// before (find)
입력값과 2026-12-22 기준 공개된 법령·요율
```
```text
// after (replace)
입력값과 2027-01-01 기준 공개된 법령·요율
```

#### C-09 edit 12 — /calc/pension-credit 기준과 근거 카드 — 기준일·반올림

```text
// before (find)
<strong>기준일·반올림</strong><span>2026-12-22 기준
```
```text
// after (replace)
<strong>기준일·반올림</strong><span>2027-01-01 기준
```
- 메모: 발생 1곳. FAQ의 '2026-12-22 기준 시행령 공포 전이다'는 법률 공포일 시점 서술이라 유지한다.

#### C-09 edit 13 — /calc/card art-meta — 헤더 기준일

```text
// before (find)
<span>기준일 2026-12-22</span>
```
```text
// after (replace)
<span>기준일 2027-01-01</span>
```
- 메모: 발생 1곳. datePublished·dateModified(2026-12-22T…)는 그대로 둔다.

#### C-09 edit 14 — /calc/card 페이지 하단 기준 문구

```text
// before (find)
입력값과 2026-12-22 기준 공개된 법령·요율
```
```text
// after (replace)
입력값과 2027-01-01 기준 공개된 법령·요율
```

- **확인 방법**: 치환 후 /calc/pension-credit 열면 '2027년' 버튼이 활성화되고 결과가 2027년 기준(청년 체크박스 표시, ISA 전환 경고 문구 표시)으로 계산됨. H1·공유 제목에 '12월 31일 전' 0건. /calc/card <title>이 '2026년 귀속, 2027년 1~2월 연말정산 | 디픽넷'이고 '12월 31일 전' 0건. 2026년 탭 클릭 시 기존 2026년 계산 그대로. pension-credit·card 헤더에 '기준일 2026-12-22' 0건(기준일 2027-01-01), pension-credit의 calc-page-note·기준일·반올림 카드와 card의 calc-page-note 모두 2027-01-01 기준(pension-credit FAQ의 '2026-12-22 기준 시행령 공포 전' 1곳은 법률 공포일 시점 역사 서술이라 유지), calculators.js에 '기준일 2026-12-22'·'계산 기준 (2026-12-22)' 0건.
- **메모**: 기본값 변경으로 2027년 탭의 경고문(생산적금융 ISA 전환 추가한도 등)이 기본 노출되지만 계산 결과·안내 모두 2027년 기준으로 맞다. v1.0.0에서는 기준일 '2026-12-22'가 NUM-18 일괄 치환 대상이라고 적었으나 NUM-18 e8의 affected는 10개 계산기뿐이라 pension-credit·card·calculators.js는 치환되지 않는다. v1.1.0에서 기준일 edit 7건을 추가했다. datePublished/dateModified(ISO)와 '법률 제22151호·제22152호, 2026-12-22 공포' 인용, 코드 주석은 역사적 사실이라 유지한다.

### C-10 (P3) 잔여 정밀도 보완 — ① 연봉 계산기 건강보험료 월 상한(근로자 4,715,790원) 미반영 ② D-day '오늘 +1년'이 addDays(365)라 윤년 구간 1일 오차 ③ 관부가세 원 단위 반올림은 보류

- **영향**: ① 월 보수가 약 1억 3,117만원을 넘으면 건강보험료가 월 4,715,790원(근로자 부담)에서 상한으로 묶여야 하는데 계산기는 계속 선형으로 부과한다(상한 적용 대상자에게 과대 표시). ② /calc/dday 프리셋 '오늘 +1년'이 addDays(t, 365)라 2028-02-29 같은 윤년 구간에서 실제 1년 뒤(2028-02-29→2029-02-28 등)와 1일 어긋날 수 있다(같은 스크립트에 addYears가 이미 있음). ③ 관세·부가세 Math.round(원 단위)는 고지서 10원 미만 절사와 소액 차이가 나지만, 페이지가 이미 '계산 범위 밖 — 징수최저한·끝수 처리는 반영하지 않았습니다'라고 고지하고 있어 이번 팩에서는 보류한다.
- **대상**: calculators.js id="salary" 건강보험료 계산 + id="dday" 프리셋(별도 인라인 스크립트) + /calc/customs-duty(보류)

| 항목 | before | after |
|---|---|---|
| 건강보험료 월 상한(근로자) | 상한 없음 | 4,715,790원 (보수월액보험료 9,431,580원의 1/2, 2027년 1월분부터) |
| 월 보수 상한 도달 기준 | — | 약 131,176,000원 초과(4,715,790 ÷ 3.595%) |
| D-day '오늘 +1년' | addDays(t, 365) | addYears(t, 1) |

#### C-10 edit 0 — calculators.js id="salary" — 건강보험료 월 상한 4,715,790원(근로자 부담)

```text
// before (find)
        var healthMonthly = floor10(monthlyTaxable * 0.03595);
```
```text
// after (replace)
        var healthMonthly = Math.min(4715790, floor10(monthlyTaxable * 0.03595));
```
- 메모: 장기요양보험료는 기존대로 healthMonthly × 13.90%로 계산되므로 상한 적용 시 함께 상한이 걸린다. 월 보수 1억 3,117만원 이하(대부분 사용자)는 결과 변화 없음.

#### C-10 edit 1 — calculators.js id="salary" 안내 패널 — 상한 문구 추가

```text
// before (find)
· 건강보험 3.595% (총 7.19%의 1/2)<br>
```
```text
// after (replace)
· 건강보험 3.595% (총 7.19%의 1/2) · 월 보수월액보험료 상한 근로자 4,715,790원(2027년 1월분부터, 보건복지부고시 제2026-280호)<br>
```

#### C-10 edit 2 — /calc/dday 프리셋 — '오늘 +1년'을 addYears(t, 1)로

```text
// before (find)
      { d: addDays(t, 365), l: "오늘 +1년" }
```
```text
// after (replace)
      { d: addYears(t, 1), l: "오늘 +1년" }
```
- 메모: addYears(s, n)는 같은 인라인 스크립트 L441에 이미 정의되어 있다(1주년 계산에 사용 중). 2월 29일 기준 점검 결과 addYears('2028-02-29',1) → '2029-02-28'.

- **선택 보완(이 팩 미포함)**: ③ 관부가세 원 단위 반올림(calc/customs-duty L541·542·545)을 10원 미만 절사로 바꾸는 안은 근거(고지서 끝수 처리) 확인 전까지 보류. 페이지 '계산 범위 밖' 고지와도 현재 일치한다.
- **확인 방법**: ① /calc/salary에 연봉 2,000,000,000원(월 1.67억)·비과세 0 입력 시 건강보험 월 표시가 4,715,790원을 넘지 않는지 확인(연간 56,589,480원). 연봉 5,000만원 일반 입력은 기존과 동일. ② /calc/dday 프리셋 '오늘 +1년' 값이 오늘(2027-01-01) 기준 2028-01-01인지, 시스템 날짜를 2028-02-29로 두면 2029-02-28인지 확인.
- **메모**: 상한 기준: 고시 제2조 1호 '직장가입자의 보수월액보험료 9,431,580원'은 가입자+사업주 합계, 근로자 부담은 1/2인 4,715,790원(2호 소득월액·지역 상한과 같은 값).

## 4. 검증 결과

### 4.1 앵커 실측

- 라이브 스냅샷(2027-01-01 12:58~13:04 KST)에서 발견: **48/49** (C-06 edit 0은 NUM-20 적용 후 문장 기준으로 1건 보류)
- 2027 수치 동기화 팩 v1.1.0(53e74a39, NUM-01~22)을 항목별 affected 범위로 먼저 적용한 뒤 순차 치환: **49/49** 일치 (대상 14파일에 적용된 NUM edit 68건)
- 앵커 검사 산출물: `anchor_check.json` (본 검증에서 생성)
- 참고: 53e74a39 NUM-02가 C-03의 예시 1·메타·FAQ·계산 방식·근거 카드 9건을 같은 내용으로 먼저 치환해 C-03은 제목 6곳 1 edit로 축소됐다. NUM-02 적용 후 /calc/unemployment에 '2026-12-22 기준' 0건(P2-4 해소).

### 4.2 시뮬레이션 검산 (quickjs로 실제 코드 실행)

| 항목 | 내용 | 결과 |
|---|---|---|
| C-01 | computeHometown 경계값 100,000→90,909 / 200,000→130,909 / 200,001→130,909 / 300,000→145,909 / 1,000,000→250,909 / 20,000,000→3,100,909 / 특별재난 300,000→160,909 (수정 전: 200,001→94,909, 300,000→109,909) | PASS |
| C-02 | 상한 구간(3개월 12,000,000원·90일·2027-01-15 이직): 수정 전 그래프·표 70,569원 → 수정 후 70,569원 0건·70,568원 일치. 3개월 4,500,000원 입력은 60% 30,000원·하한 68,480원 | PASS |
| C-04 | child6 부담률: 의원 21%(21,000원)·병원 28/읍면 24.5%·종합 35/읍면 31.5%, 일반·1세 미만 불변 | PASS |
| C-05 | customs render(): US+목록통관 메시지 2개(DKX 배너 포함), CN+목록통관 DKX, US+일반수입신고 DKX 없음 (수정 전 US+목록통관 1개) | PASS |
| C-07 | 연봉 0원 → 월 실수령 0원(수정 전 −20,500원), 연봉 5,000만·비과세 전액 → 연 50,000,000원(수정 전 49,754,000원) | PASS |
| C-08 | 도넛 조각 dasharray: 기본급 83.37% 조각 비율로 변경, 조각 합 2,236,300원(수정 전 2,231,714원) | PASS |
| C-09 | 기본 상태 2027년 탭: 2027년 경고문 표시(수정 전 없음), 2026년 클릭 시 경고 없음·환급 1,155,000원 동일 | PASS |
| C-10 | 연봉 2,000,000,000원: 건강보험 월 4,715,790원·연 56,589,480원 상한 적용(수정 전 월 5,991,660원) | PASS |
| W-01 | 허브 scholarItems 시뮬레이션: isOpen 6건, 상위 6건 high-1155 D-55 + college-315/321/322/323·high-410 D-58, 만료 16건 '마감', 모집 중만 6건(대학 4·고등 2), 전체 탭 첫 카드 high-1155 | PASS |
| W-03 | smallbiz 13건 detailHref = 공식 공고 URL(fanfandaero) 13/13, 장학금은 /welfare/scholarship/{id} 유지 | PASS |
| W-04 | 119200000044: start 2026-01-01·end 2026-12-10·isOpen false·'마감' 배지, 모집 중만 49건(제외됨) | PASS |
| C-03 잔존 | 53e74a39 선적용 후 '공포 전' 0건, '2026-12-22 기준' 0건, '68,100' 3곳(모두 2026년 이전 이직자 설명), 제목 6곳 70,568원 치환, 예시 1 70,568원 확인 | PASS |
| C-09 기준일 | 시뮬레이션 후 calculators.js '기준일 2026-12-22' 0·'계산 기준 (2026-12-22)' 0, pension-credit·card 헤더 기준일 2027-01-01, card '2026-12-22 기준' 0 | PASS |
| W-02 noscript | 만료 0건, 장학금 6건·소상공인 대표 6건 각 1건, 요약 문단 458·4,786·10,847·13건 | PASS |
| 정적 C-06 | 시뮬레이션 파일 문구 검사 | PASS |
| 정적 C-09 | 시뮬레이션 파일 문구 검사 | PASS |
| 정적 C-10_dday | 시뮬레이션 파일 문구 검사 | PASS |
| 정적 C-04 | 시뮬레이션 파일 문구 검사 | PASS |
| 정적 W-02 | 시뮬레이션 파일 문구 검사 | PASS |

### 4.3 오염 문자·개인정보 스캔

문서(JSON+MD) 생성 후 전체 재스캔. 토큰 문자열은 문서에 남기지 않는다.

| 범주 | 검사 토큰 수 | 적중 |
|---|---|---|
| internalNames | 14 | 0 |
| priceSuperlative | 7 | 0 |
| forbiddenTopic | 4 | 0 |
| residenceLocality | 5 | 0 |
| aiWording | 4 | 0 |
| PII(email/phone/RRN) | 3종 | 0/0/0 |

## 5. 무변경 확인 항목

- **NC-01** `https://dpick.net/welfare/scholarship/college-315` — 2027-01-01 05:1x KST 200. 감사 중 04:55 재빌드 후 배지가 정상(마감 16건, college-315·321·322·323 D-58, high-1155 D-55, high-410 D-58). 현재 시점 변경 불필요(W-06 참고).
- **NC-02** `https://dpick.net/welfare <noscript> 중앙부처·지자체·보조금24 대표 항목` — 만료 없음 — 중앙부처 4건·지자체 4건은 기간 필드가 없고, 보조금24 3건(근로·자녀장려금, 주택금융공사 월세자금보증, 귀어 창업 및 주택구입 지원)은 반복·수시 신청 안내라 만료 표시 없음. 변경 없음.
- **NC-03** `calculators.js id="unemployment" 하한액·적용 1일 급여 표기` — 하한 68,480원은 정수이고 dailyBenefit은 이미 Math.floor — 변경 없음(C-02는 benefit60·upperDaily 표시만).
- **NC-04** `calculators.js id="unemployment" NUM-02 상한 선택 버튼` — 2027 수치 동기화 팩 v1.1.0(53e74a39)의 NUM-02 e5~e8이 '2027년 상한액 기준' 토글 UI·state.upperRegime·bindSegGroup 바인딩을 제거하고 이직일로 자동 적용(sep >= '2027-01-01')하도록 바꿨다. v1.0.0이 '눌러도 숫자가 안 바뀌는 버튼이 남는다'고 적은 문제는 해소됐다(시뮬레이션 확인: 토글 없음, 2027-01-15 이직 70,568원 / 2026년 이직은 종전 68,100원). 변경 없음.
- **NC-05** `https://dpick.net/calc/customs-duty 면세 한도 로직` — 미국 목록통관 200달러·일반 150달러 계산 로직은 유효 — 변경 없음. C-05는 안내 배너·목록 항목 추가만.
- **NC-06** `https://dpick.net/calc/year-end-refund 계산 결과(2026년 귀속)` — 2026년 귀속 요율·한도 계산은 그대로(2027년 귀속 개정은 안내 문장으로만 추가). NUM-20 문장 끝에 C-06이 덧붙는다.
- **NC-07** `https://dpick.net/calc/medical-bill 임신부·1세 미만 영유아·일반` — 기존 환자 구분 계산 결과 불변(시뮬레이션: 의원 일반 30%·30,000원, 1세 미만 5%·5,000원).
- **NC-08** `https://dpick.net/calc/customs-duty 관세·부가세 원 단위 Math.round` — C-10 ③ 선택 항목 — 페이지가 '계산 범위 밖: 징수최저한·끝수 처리는 반영하지 않았습니다'라고 이미 고지하고 있어 보류.

## 6. 미확인·보류

- **1세 이상 6세 미만 아동의 상급종합병원 외래 70% 경감 적용 관계** (미반영) — 상급종합병원 외래는 진찰료 전액 + (요양급여비용−진찰료)×60% 구조다. 별표 2 제3호다목은 상급종합병원도 열거하지만 진찰료 전액 부분에 70%를 곱하는지가 문언상 명확하지 않아 이번 패치에서는 미반영(안내 문구로 명시).
- **고향사랑기부금 지방우대권역 확정** (시행령 대기) — 2027년 귀속부터 1·2권역 / 3권역 / 4권역별 공제율(40%·50%, 15%·25%)이 갈리지만 개별 지자체 권역은 시행령에서 정한다. C-06은 안내 문장에 '시행령에서 권역 확정 전'으로 표기했다.
- **일회용 인증번호 의무 적용 시점** (단계 적용) — 고시 부칙 제2조③에 따라 전자상거래 전용 통관플랫폼 개통 이후 개인통관고유부호를 발급·변경·갱신·재발급한 사람부터 적용된다. C-05 문구는 이 단계 적용을 그대로 적었다(2028년 전체 대상은 관세청 FAQ 기준).
- **2027-01-01 시행 연 300회 초과 외래 90% 계산 반영** (선택(미반영)) — NUM-13이 안내문만 추가했고 계산 입력·분기 없음. C-04 optionalFollowUp 참고.
- **장기요양보험료 상한 별도 고시 여부** (현행 유지) — 장기요양보험료는 건강보험료×13.90% 구조여서 건강보험료 상한 적용 시 함께 상한이 걸리도록 두었다(별도 고시 확인 필요 시 후속).

## 7. 가드레일

- 라이브 사이트(dpick.net)·data/articles.json·data/manifest.json 무변경. 이 팩은 modu-kr/dpick-assets main의 스테이징 문서 2개(data/dpick-welfare-calc-patch-20270101.json·.md)만 v1.1.0으로 갱신한다.
- 각 항목의 find가 적용 시점 라이브와 다르면 그 항목만 건너뛰고 보고한다(이미 다른 배포가 반영했거나 문구가 바뀐 경우).
- 수치는 1차 공식 출처(법령·고시·공고·공단 안내·라이브 실측)로 확인한 값만 after에 넣었다. 미확정·해석 필요 항목은 unconfirmed/optionalFollowUp으로 분리하고 단정하지 않았다.
- 개인정보·내부 명칭·금지 표현·거주지명 0건. 외부에 공개된 공식 기관 명칭·법령 번호만 인용한다.
- W-01 데이터 edits의 before 값은 라이브 scholarships.json 원문에서 읽은 값이며, 16건 만료 판정은 2027-01-01 KST 기준이다.

## 8. 적용 가이드

- **order**: ① 2027 수치 동기화 팩 v1.1.0(53e74a39, NUM-01~22)을 각 항목 affected.liveUrls 범위로 먼저 적용 → ② 이 팩 W-01(데이터·scholarItems) → W-02~04 → C-01~C-10. 53e74a39 선적용 시뮬레이션에서 이 팩 edit 49건 전부 일치(49/49). C-06의 /calc/year-end-refund edit 1건은 NUM-20 치환 후 문장을 find로 갖는다(appliesAfter: NUM-20).
- **checkBeforeApply**: 각 edit.find가 현재 라이브에 존재하는지 먼저 확인한다. 없으면 그 edit만 건너뛰고 보고한다(NUM-02·NUM-18 등 다른 배포가 먼저 반영된 경우 정상). 53e74a39를 먼저 적용했다면 이 팩의 모든 find가 일치해야 정상이다.
- **multipleOccurrences**: count가 1 초과인 edit는 note에 적은 대로 전역 치환(replaceAll)한다: C-03 e0(6곳), C-09 e3(2곳)·e7(6곳)·e8(8곳, NUM 적용 전 10곳)·e9(4곳, NUM 적용 전 5곳).
- **rebuild**: 정적 페이지 HTML·인라인 스크립트는 생성기/템플릿에서, /assets/js/calculators.js는 id 블록에서, year-end-refund.js는 원본 모듈에서 수정 후 재빌드·배포한다. 캐시 버전 쿼리(현재 v=20261230a193)를 갱신한다.
- **dataPatch**: W-01 dataEdits는 data/scholarships.json(sha256 5b167eaa…)에 적용한다. 16건 isOpen false, 22건 dday 재계산, meta.openCounts {college:4, high:2}, meta.builtAt 갱신. 근본은 scripts/build_scholarships.py 일일 재계산(B안).
- **postCheck**: 항목별 verify 문장을 라이브에서 검색하고, C-01·C-02·C-04·C-07·C-08·C-09·C-10은 validation.testChecks의 입력→출력(및 MD §4.2)으로 대조한다. /welfare는 모집 중만 6건·첫 카드 high-1155 D-55, 소상공인 탭 13건 확인.

## 9. 출처

- 공공데이터포털 — 한국장학재단_학자금지원정보(대학생·고등학생) 파일데이터 — scholarships.json의 원천(2026-11-10 수집) (2026-11-10) https://www.data.go.kr/data/15028252/fileData.do
- 국가법령정보센터 — 조세특례제한법 제58조제1항(2026년 기부분, 시행 2026.6.2 법률 제21738호): 10만원 이하 ×110분의 100 / 10만원 초과 20만원 이하 10만원×110분의 100 + (기부금-10만원)×40/100 / 20만원 초과 2천만원 이하 10만원×110분의 100 + 10만원×40/100 + (기부금-20만원)×15/100(특별재난 30/100) https://www.law.go.kr/lsLinkProc.do?efYd=20261208&joNo=005800&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
- 국가법령정보센터 — 고용보험법 시행령 제68조제1항(대통령령 제37052호, 2026-12-31 공포) — 1일 상한 = 기초일액 117,614.4원×60% = 70,568.64원 → 원 미만 절사 70,568원 https://www.law.go.kr/법령/고용보험법시행령/(37052,20261231)
- 국가법령정보센터 — 고용보험법 시행령 제68조제1항(대통령령 제37052호, 2026-12-31 공포, 2027-01-01 시행) — 기초일액 상한 117,614.4원(= 최저임금 10,700×8×1.374), 1일 상한 70,568원(70,568.64원). 부칙 제2조: 2027-01-01 전 이직자는 종전 113,500원·68,100원 https://www.law.go.kr/법령/고용보험법시행령/(37052,20261231)
- 법제처 국가법령정보센터 — 국민건강보험법 시행령 [별표 2] <2026-09-15 개정> 제3호다목1): 1세 이상 6세 미만인 가입자 또는 피부양자가 상급종합병원·종합병원·병원·의원·치과의원·한의원·보건의료원에서 외래진료를 받는 경우 본인이 부담할 비용의 부담률의 100분의 70에 해당하는 금액 https://www.law.go.kr/LSW/flDownload.do?flSeq=169270945
- 법제처 국가법령정보센터 — 국민건강보험법 시행령 제19조(시행 2027-01-01, 대통령령 제37051호) — 별표 2 위임 https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031662849
- 관세청 — 「전자상거래물품의 특별통관에 관한 고시」 관세청고시 제2026-51호(2026-08-21 일부개정, 시행 2026-08-24) 제13조(주문·배송대행 요청 단계 검증 — 주문 건별 일회용 인증번호와 개인 통관고유부호 제출·일치 검증), 부칙 제2조③(제13조제2항 후단은 전자상거래 전용 통관플랫폼 개통 이후 개인 통관고유부호를 발급·변경·갱신·재발급한 사람부터 적용), 제20조(특송물품통관 — 전자상거래물품 통관목록 별지 제1호서식) https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000284188
- 관세청(한국관세사회 전재) — 「(관세청) 전자상거래물품 통관목록 사용 안내」(2026-12-23 공지, 2026-12-28 게시): 2027-01-01부터 기존 통관목록(936)을 이용한 전자상거래물품(거래유형 A) 신고 불가, 전용 통관목록(DKX) 제출(어려우면 일반 수입신고 가능), 개인물품(C2C)·회사용(B2B)은 기존 936 이용 가능 (2026-12-23) https://www.krcaa.or.kr/_Document/Notify/N20101V.aspx?MenuCode=N20101&SEQ=20062
- 관세청 UNI-PASS — 전자상거래물품 통관목록 사용 안내(2026-12-23) — unipass 공지 (2026-12-23) https://unipass.customs.go.kr/ecb/dmst/custsppt/NtarMtCtr/openECB0107007Q.do?ntarId=2026122312
- 배송대행사 공지(가지다) — 「전자상거래 통관 제도 시행에 따른 신청서 작성 방법 및 유의사항 안내」(2026-12-29): 인증정보 누락 시 일반통관 전환 가능, 일반통관 수수료 3,300원 별도 청구 안내(업체·건별 상이) (2026-12-29) https://gajida.net/service/announcements?noticeId=809
- 국가법령정보센터 — 조세특례제한법 제58조①(시행 2027-01-01, 법률 제22152호(일부개정), 2026-12-22): 3권역 10~20만원 50%, 4권역 10~20만원 50%, 4권역 20만원 초과 25%(15% 유지 3권역). 지방우대권역은 시행령에서 정함 https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1025814561
- 국가법령정보센터 — 소득세법 일부개정(법률 제22151호, 2026-12-22, 시행 2027-01-01) 개정이유 — 제50조① 기본공제 소득요건 300만원·총급여 750만원, 세대주 배우자의 주택임차자금 차입금 원리금 상환액 소득공제 추가 https://www.law.go.kr/lsRvsRsnListP.do?lsId=001565
- 세금공원(박재영 세무사) — 출산·입양 자녀세액공제 삭제(소득세법 §59의2③), 신용카드 추가공제 한도 300→200/200→100만원, 문화체육 30% 총급여 제한 폐지, 장기주택저당차입금 세대주 실거주 요건(2026-12-22 공포, 2027-01-01 시행) https://tax-park.co.kr/432/
- 국가법령정보센터 — 소득세법 제59조의3①(법률 제22151호, 2026-12-22 공포, 2027-01-01 시행) — 2027년 납입분부터 청년 퇴직연금 15% 적용, 2027년 귀속이 최신 https://www.law.go.kr/lsRvsRsnListP.do?lsId=001565
- 국가법령정보센터 — 보건복지부고시 제2026-280호 「월별 건강보험료액의 상한과 하한에 관한 고시」(2026-12-28, 시행 2027-01-01): 제2조 1호 직장가입자 보수월액보험료 9,431,580원, 2호 직장가입자 소득월액 보험료 및 지역가입자 월별 보험료 4,715,790원. 부칙 제2조: 2027년 1월분 보험료부터 적용 https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000290764
- 국가법령정보센터 — 고용보험법 시행령 제68조제1항(대통령령 제37052호, 2026-12-31 공포, 2027-01-01 시행) — 기초일액 상한 = 이직일 최저임금×8시간×1.374, 1일 상한 70,568원(70,568.64원) (2026-12-31) https://www.law.go.kr/법령/고용보험법시행령/(37052,20261231)
- 국가법령정보센터 — 조세특례제한법 제58조①(고향사랑기부금 세액공제) — 2026년 기부분 10만원×110분의 100 + (10만원 초과~20만원)×40% + (20만원 초과)×15%(특별재난 30%) https://www.law.go.kr/lsLinkProc.do?efYd=20261208&joNo=005800&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
- 국가법령정보센터 — 조세특례제한법 제58조①(시행 2027-01-01, 법률 제22152호 일부개정) — 지방우대권역별 공제율: 1·2권역 10~20만원 40%·20만원 초과 15%, 3·4권역 10~20만원 50%, 4권역 20만원 초과 25%(3권역 15%) https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1025814561
- 보건복지부 — 월별 건강보험료액의 상한과 하한에 관한 고시 (보건복지부고시 제2026-280호, 2026-12-28, 시행 2027-01-01) — 직장가입자 보수월액보험료 9,431,580원, 소득월액·지역 4,715,790원, 2027년 1월분부터 적용 https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000290764
- 관세청 — 전자상거래물품의 특별통관에 관한 고시 (관세청고시 제2026-51호, 2026-08-21 일부개정, 시행 2026-08-24) 제13조·제20조·부칙 제2조 https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000284188
- e-나라지표/국가법령정보센터 — 고용노동부고시 제2026-60호(2026-08-05) 2027년 적용 최저임금 10,700원·월 환산 2,236,300원(209시간) (2026-08-05) https://www.moel.go.kr/news/enews/report/enewsView.do?news_seq=19744

## 10. 검증 방법

- 이 문서의 §4 검증 결과는 2027-01-01 12:58~13:04 KST 라이브 스냅샷 14파일에 2027 수치 동기화 팩 v1.1.0(53e74a39)을 항목별 affected 범위로 먼저 적용하고 이 팩 49건을 순차 적용한 시뮬레이션 결과다.
- edit별 find 일치 수·앵커 검사 결과는 JSON `validation.beforeAnchorCheck`와 각 항목 verify에, 계산기 실행값·/welfare 시뮬레이션·잔존 스캔 값은 `validation.testChecks`·`validation.welfareSimChecks`에 수록했다.
