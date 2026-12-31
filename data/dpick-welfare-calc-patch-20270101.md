# 디픽넷 `/welfare` 마감 잔존 + 계산기 26종 추가 결함 복붙 패치 팩 (2027-01-01)

- **성격**: 스테이징 패치 명세(추가 전용). 라이브 사이트(dpick.net)·`data/manifest.json` 무변경.
- **생성**: 2027-01-01 05:30 KST · **기준 스냅샷**: 2027-01-01 05:06~05:20 KST (라이브 GET, 전부 HTTP 200) · 배포 힌트 `a193`
- **항목 수**: 16개 (P0 1 · P1 5 · P2 6 · P3 4) · edit 50건 · 데이터 edit 22건
- **적용 순서**: 2027 수치 동기화 팩(`fef75746`, NUM-01~21) 먼저 → 이 팩(W-01~04 → C-01~C-10). C-06의 year-end-refund edit 1개만 NUM-20 적용 후 문장을 find로 갖는다.
- **검증 요약**: 모든 앵커·시뮬레이션 PASS

## 1. 감사 요약과 패치 범위

읽기 전용 감사(`tmpwork/dpick-welfare-calc-audit-20270101.md`, 2027-01-01 04:49~05:03 KST)의 **W-01~06**(`/welfare` 마감 잔존)과 **C-01~10**(계산기 26종 추가 결함)을 복붙 가능한 before→after 편집으로 정리했다. 이미 스테이징된 2027 수치 동기화 팩(`fef75746`)이 다룬 NUM-01~21과 겹치지 않는 **추가 결함만** 담았다(C-02·C-03·C-04·C-05·C-06·C-10은 제목에 NUM-xx 보완으로 표시).

| ID | 우선 | 영역 | 제목 | edit | 비고 |
|---|---|---|---|---|---|
| W-01 | P0 | 복지-장학금 | /welfare 장학금 카드 만료 16건이 '모집 중 · D-5/D-2'로 표시 — scholarships.json 마감 16건 반영 + scholarItems() 실시간 isOpen/dday 재계산 | 1 | 데이터 22건 |
| W-02 | P1 | 복지-장학금·소상공인 | /welfare <noscript> '대표 항목'에 만료 8건(장학금 5 + 소상공인 3) 잔존 — 2027-01-01 모집 중 6+1건으로 교체 | 2 |  |
| W-03 | P1 | 복지-소상공인 | /welfare/smallbiz/{id} 상세 경로가 404/503 — 소상공인 카드 100건 진입 불가. detailHref를 공식 공고 URL(o.link)로 분기(임시조치) | 4 |  |
| W-04 | P2 | 복지-보조금24 | 보조금24 만료 1건(수산경영인회생자금, 119200000044)에 '마감' 배지 없음 + '모집 중만' 필터 통과 — period 끝 날짜 파싱 + 마감 배지 | 4 |  |
| W-05 | P2 | 복지-데이터 신선도 | 허브 기준일·원자료 스냅샷 5일 경과 — 복지 API 4종 builtAt 2026-12-27 14:41(snapshot=true), smallbiz year=2026(모집 중 1/118건) | 0 | ops(편집 없음) |
| W-06 | P3 | 복지-장학금 상세 | 장학금 상세 페이지(/welfare/scholarship/{id}) D-day가 정적 HTML에 박혀 있음 — 04:55 재빌드로 현재(2027-01-01)는 정상, 내일부터 다시 1일씩 어긋남 | 0 | ops(편집 없음) |
| C-01 | P1 | 계산기-연말정산(고향사랑기부금) | 연말정산 환급액 계산기 고향사랑기부금 세액공제 — 20만원 초과분부터 36,000원 과소(상수 4,400,000이 1/10 오타, 44,000,000이 정답) | 1 |  |
| C-02 | P1 | 계산기-실업급여 | 실업급여 계산기 표·그래프가 Math.round를 써서 상한액 70,568.64원을 70,569원으로 표기 — 실제 지급액(floor 70,568원)과 1원 불일치 | 4 |  |
| C-03 | P1 | 계산기-실업급여(정적 본문) | /calc/unemployment 계산 예시 1의 68,100원 잔존 문구 3곳 교체 + 같은 페이지에 남은 제목·메타·FAQ·계산 방식·근거 카드의 '현행 68,100원/공포 전' 문구 보완 | 10 |  |
| C-04 | P2 | 계산기-병원비 | 병원비 계산기 — 1세 이상 6세 미만 아동 외래 본인부담률 70% 감경 미반영(3세 아동 의원 외래를 30%로 계산) | 7 |  |
| C-05 | P2 | 계산기-해외직구 관부가세 | /calc/customs-duty — 2027-01-01 시행 전자상거래물품 특별통관(전용 통관목록 DKX·일회용 인증번호) 안내 누락 | 2 |  |
| C-06 | P2 | 계산기-연말정산·카드 안내 | 2026-12-22 공포 세제개편(2027년 귀속) 안내 보강 — 출산·입양 세액공제 폐지, 카드 추가한도 300→200/200→100만원, 문화체육 총급여 제한 폐지, 고향사랑 권역별 공제율, 장기주택저당 실거주·배우자 임차자금 공제 | 2 |  |
| C-07 | P2 | 계산기-연봉 실수령 | 연봉 실수령액 계산기 — 과세대상 총급여 0원이어도 국민연금 기준소득월액 하한(41만원)을 적용해 연 246,000원을 공제, 연봉 0원 입력 시 월 실수령 −20,500원 | 1 |  |
| C-08 | P3 | 계산기-최저임금 | 최저시급 계산기 도넛 '월급 구성' 두 조각 합이 2,231,714원으로 대표 월급 2,236,300원과 4,586원 불일치(조각은 208.57시간, 대표값은 반올림 209시간) | 1 |  |
| C-09 | P3 | 계산기-연금저축·카드 제목 | 2027-01-01 기준 지난 시즌 문구 — 연금저축 계산기 '12월 31일 전에 넣으면'(H1·공유), 카드 계산기 제목 '12월 31일 전 확인할 금액' + 연금저축 기본 귀속연도가 2026으로 고정 | 8 |  |
| C-10 | P3 | 계산기-연봉·D-day·관부가세 | 잔여 정밀도 보완 — ① 연봉 계산기 건강보험료 월 상한(근로자 4,715,790원) 미반영 ② D-day '오늘 +1년'이 addDays(365)라 윤년 구간 1일 오차 ③ 관부가세 원 단위 반올림은 보류 | 3 |  |

## 2. 기준 스냅샷 (라이브 GET, 전부 HTTP 200)

| 파일 | 바이트 | SHA-256 |
|---|---|---|
| `https://dpick.net/welfare` (`welfare.html`) | 82,594 | `9443b601bc8b1254c6e7e14896c30435ae3a77142d4e14eff6e3eda4bd50ec03` |
| `https://dpick.net/data/scholarships.json` (`scholarships.json`) | 5,647,653 | `5b167eaa6da220c8340717c5920404cad8112b6906cb2770c6eadcea7a4bf6b3` |
| `https://dpick.net/assets/js/calculators.js?v=20261230a193` (`calculators.js`) | 151,835 | `64a4f247e82b1eb1cf63d4deb525394245925585c55073813cc7c846b743f965` |
| `https://dpick.net/calc/year-end-refund/year-end-refund.js?v=20261230a193` (`year-end-refund.js`) | 96,520 | `4ec35cc1d51e035f601b602bdfe47821c384fbfc6e63c473b0fd34be6f99be63` |
| `https://dpick.net/assets/js/api-corners.js?v=20261230a193` (`api-corners.js`) | 9,243 | `c0058158efb282572a69661d221a84e33d3055c67b7f4fb690c0bdaa6f983b21` |
| `https://dpick.net/calc/unemployment` (`calc_unemployment.html`) | 74,669 | `3b135c6893aef33c595de2e1fa95dd6db9a4cd4633476cf7498a4aee6bef64b8` |
| `https://dpick.net/calc/medical-bill` (`calc_medical-bill.html`) | 102,974 | `6be20e684f27ba4c4a7ef1d29230c38f28ca9cfee44a64e67bd93c883f3bc69d` |
| `https://dpick.net/calc/customs-duty` (`calc_customs-duty.html`) | 95,892 | `5c9fd3ca75441c5b29093564cf8347e889be4745ad28b347b0f77831ccccae07` |
| `https://dpick.net/calc/year-end-refund` (`calc_year-end-refund.html`) | 69,200 | `b8368798ee37de3dcf2e8b570566c643f72227df7ff72a9eb219b0160bcd9bdb` |
| `https://dpick.net/calc/card` (`calc_card.html`) | 70,954 | `d435257be4cd212983228081fd2490b6c7331b89abc3ce30050ba1fa143f2223` |
| `https://dpick.net/calc/pension-credit` (`calc_pension-credit.html`) | 73,532 | `ffceee3c18dc0cffa559ee2ba3afd7cb56dc3f5de629de8ea3288bd3d2e0c145` |
| `https://dpick.net/calc/dday` (`calc_dday.html`) | 76,459 | `e1a088ba87d1c907e43ad49bdb6b1510c3e6896d505ffbab8da2fd017ce627af` |
| `https://dpick.net/calc/salary` (`calc_salary.html`) | 76,059 | `11b93255e76dc3c828b76aff7ebffb41fc1df832de6678317364b6824d269524` |
| `https://dpick.net/calc/minwage` (`calc_minwage.html`) | 69,075 | `23e7d5d48096cb6ed5fc96b6bf18347cc8240fad23483a118c085b854d8856db` |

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

### W-02 (P1) /welfare <noscript> '대표 항목'에 만료 8건(장학금 5 + 소상공인 3) 잔존 — 2027-01-01 모집 중 6+1건으로 교체

- **영향**: 자바스크립트 없이 크롤러·미리보기가 읽는 정적 요약(<noscript>)에 2026년에 끝난 장학금 5건과 소상공인 공고 3건이 그대로 노출된다. 검색·생성형 검색 스니펫이 만료 공고를 대표 항목으로 인용할 수 있다.
- **대상**: /welfare HTML <noscript> 블록(장학금 대표 항목 UL, 소상공인 지원사업 대표 항목 UL)

| 항목 | before | after |
|---|---|---|
| 장학금 대표 항목 | 5건 전부 만료(college-218·324·550, high-699·76) | 6건 전부 모집 중(high-1155, college-315·321·322·323, high-410) |
| 소상공인 대표 항목 | 3건 전부 만료(소담스퀘어 당산·부산·대구) | 1건 모집 중(202616050500 '26년 중소기업제품전용판매장(면세장), ~2027-03-31) |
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
<ul style="margin:0 0 8px;padding-left:18px;line-height:1.7"><li><a href="https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd=202616050500" target="_blank" rel="noopener noreferrer">&#x27;26년 중소기업제품전용판매장(면세장)</a> — 한국중소벤처기업유통원 · 2026-09-01 ~ 2027-03-31</li></ul>
```
- 메모: 소상공인 118건 중 2027-01-01 현재 모집 중은 202616050500 1건뿐이다. 나머지 117건은 모두 end<=2026-12-31. W-05(2027년 공고 수집 재개) 후 빌드 스크립트에서 자동 재생성되면 이 수동 교체는 덮어써져도 좋다.

- **확인 방법**: 치환 후 /welfare HTML을 태그 제거 없이 검색: noscript 안 ① scholarship/college-218·324·550, high-699·76, sprBizCd=202603010100/200/400 0건 ② scholarship/high-1155, college-315·321·322·323, high-410 각 1건 ③ sprBizCd=202616050500 1건.
- **메모**: noscript 요약은 빌드 시점에 정적 생성되므로 원천적으로는 scripts/build_*에서 '빌드일 기준 isOpen'으로 뽑아야 재발하지 않는다(W-01 B안과 같은 처리).

### W-03 (P1) /welfare/smallbiz/{id} 상세 경로가 404/503 — 소상공인 카드 100건 진입 불가. detailHref를 공식 공고 URL(o.link)로 분기(임시조치)

- **영향**: 허브 detailHref()가 모든 종류를 /welfare/{kind}/{id}로 보내는데 소상공인 상세 정적 페이지가 없어(202603010100·202616050500·202601020000 04:51 404 → 05:03~05:20 404/503, sitemap.xml에 welfare/smallbiz/ 0건) 허브 소상공인 카드의 제목 링크·'상세 보기'·카드 클릭이 전부 깨진다. 허브 적재 100건(원자료 118건)이 전부 해당.
- **대상**: /welfare 인라인 JS detailHref()·cardHtml()·카드 클릭 핸들러 + (근본) smallbiz 상세 정적 페이지 생성기·sitemap

| 항목 | before | after |
|---|---|---|
| 깨진 카드 링크 | smallbiz 적재 100건 전부 /welfare/smallbiz/{id} (404/503) | 공식 공고 URL(fanfandaero.kr …?sprtBizCd={id}, 100/100 link 존재) |
| smallbiz 상세 URL | 404/503 (2026-12-31 확인) | 0건(임시조치) 또는 118건 정적 생성(근본) |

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

- 근본 해결(권장): 정적 상세 페이지 생성 대상에 smallbiz 118건 추가 — /welfare/smallbiz/{id}.html, central 상세 템플릿의 smallbiz 분기(purpose·target·period·region·type·stage) 사용, sitemap.xml에 118 URL 등록(현재 0건). 그 뒤 위 detailHref 분기를 되돌려 /welfare/smallbiz/{id}로 복원.
- 임시조치(위 edits)만 적용할 때는 smallbiz 카드가 외부 공고 원문(fanfandaero.kr)으로 바로 나가므로 허브 체류·내부링크가 줄어든다. 상세 페이지 생성 전까지만 유지 권장.

- **확인 방법**: 치환 후 /welfare 소상공인 탭(또는 전체 탭 하단)에서 카드 클릭·제목 링크 href가 https://fanfandaero.kr/portal/v2/preSprtBizPbancDetail.do?sprtBizCd={id}인지 확인. data-href에도 같은 외부 URL이 들어가고, '상세 보기' 버튼은 smallbiz 카드에만 사라진다. 장학금·중앙부처·지자체·보조금24 카드는 기존 /welfare/{kind}/{id} 그대로.
- **메모**: detailHref() 반환값은 cardHtml의 data-href·제목 href·(비-smallbiz) 상세 보기 버튼 3곳에만 쓰인다. smallbiz는 link가 100/100 존재하지만 만약을 위해 fallback /welfare?tab=smallbiz를 둔다.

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

### W-05 (P2) 허브 기준일·원자료 스냅샷 5일 경과 — 복지 API 4종 builtAt 2026-12-27 14:41(snapshot=true), smallbiz year=2026(모집 중 1/118건)

- **영향**: 복지로 중앙부처·지자체·보조금24·소상공인 API 응답이 2026-12-27 14:41 스냅샷으로 고정되어 허브 기준일이 2026-12-27로 표시된다. smallbiz 원자료 year=2026, 118건 중 2027-01-01 모집 중은 1건뿐이라 소상공인 탭이 사실상 전멸이다(2026-12-31 종료 13건 포함 99건이 12-31 이하 종료).
- **대상**: 공공데이터 수집·스냅샷 파이프라인(운영 이슈, 허브 코드 아님) + 수집기 smallbiz year=2027

| 항목 | before | after |
|---|---|---|
| API meta.builtAt | 2026-12-27 14:41 (snapshot=true, ttl=86400) | 2027-01-01 이후 수집 시각으로 갱신 |
| smallbiz year / 모집 중 | year=2026 · 1/118건(202616050500) | year=2027 공고 수집 후 재계산 |
| scholarships baseDate | 2026-12-26 | 원자료 갱신 시 함께 |

#### 운영 조치

- smallbiz 수집기 year=2026 고정을 2027년 공고 수집으로 전환(2026년 118건은 마감 이력으로 보존). 2027-01-01 현재 모집 중 1건뿐이라 수집기 미전환 시 소상공인 탭이 사실상 빈 화면이 된다.
- 복지 API 4종 스냅샷 재수집(snapshot=false 또는 builtAt 갱신) 후 ttl 86400 재계산. 허브 기준일은 setStats()가 불러온 자료의 최신 builtAt/baseDate를 보여주므로 스냅샷을 갱신하면 자동으로 오늘 날짜로 바뀐다.
- W-01 B안(scripts/build_scholarships.py 일일 재계산)과 함께 배포하면 기준일·D-day·모집 중 표시가 매일 자동으로 맞는다.

- **확인 방법**: 수집 갱신 후 /welfare 하단 기준일이 2027-01-01 이상인지, 소상공인 탭 '모집 중만' 결과가 1건 초과인지 확인. API 응답 meta.builtAt·snapshot 값 확인.
- **메모**: 코드 결함이 아닌 수집·운영 이슈. 위 edits 없음(허브 코드는 정상 동작).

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

- **확인 방법**: NUM-02 적용 후 이직일 2027-01-15·3개월 4,500,000원·8시간 기본 입력에서 1일 구직급여일액 70,568원, 그래프 '60% 산정액 70,568원', '1일 상한액 70,568원', 표 '60% 산정액 70,568원 / 상한액 (2027년 시행령(확정)) 70,568원'으로 모두 일치하는지 확인.
- **메모**: 하한액·적용 1일 급여는 이미 exact 값(68,480원 / Math.floor)이라 변경 없음. r.lowerDaily 하한 그래프의 Math.round는 68,480 정수라 영향 없음(그대로 둠).

### C-03 (P1) /calc/unemployment 계산 예시 1의 68,100원 잔존 문구 3곳 교체 + 같은 페이지에 남은 제목·메타·FAQ·계산 방식·근거 카드의 '현행 68,100원/공포 전' 문구 보완

- **영향**: NUM-02가 계산기 코드와 9개 본문을 고쳐도 계산 예시 1의 '현행 상한 68,100원보다 높음 / 하한액 68,480원 / 상한액 68,100원 / 개정안 공포 시 달라질 수 있음' 3문장이 남아 확정된 70,568원과 모순된다. 같은 페이지 제목·메타(11곳)·FAQ(JSON-LD+본문 2곳)·계산 방식 3줄·근거 카드에도 '상한 68,100원(개정안 70,568원)'·'공포 전'이 남아 있어 재스캔에서 함께 확인했다.
- **대상**: /calc/unemployment 정적 HTML(계산 예시 1, <title>·메타, FAQ JSON-LD+본문, 계산 방식, 기준과 근거)

| 항목 | before | after |
|---|---|---|
| 계산 예시 1 하한 문구 | 68,480원 (현행 상한 68,100원보다 높음) | 68,480원 (2027년 상한 70,568원 이하) |
| 계산 예시 1 요약 | 하한액 68,480원 / 상한액 68,100원 | 하한액 68,480원 / 상한액 70,568원 |
| 제목(tag·og·twitter·headline 6곳) | 하한 68,480원·상한 68,100원·소정급여일수 | 하한 68,480원·상한 70,568원·소정급여일수 |
| 메타 설명(5곳) | 하한 68,480원·현행 상한 68,100원(개정안 70,568원)으로 | 하한 68,480원·상한 70,568원으로 |

#### C-03 edit 0 — /calc/unemployment 계산 예시 1 — 하한 문구(감사 C-03)

```text
// before (find)
하한액 = 10,700 × 8시간 × 80% = 68,480원 (현행 상한 68,100원보다 높음)
```
```text
// after (replace)
하한액 = 10,700 × 8시간 × 80% = 68,480원 (2027년 상한 70,568원 이하)
```

#### C-03 edit 1 — /calc/unemployment 계산 예시 1 — 요약 하한/상한(감사 C-03)

```text
// before (find)
하한액 68,480원 / 상한액 68,100원
```
```text
// after (replace)
하한액 68,480원 / 상한액 70,568원
```

#### C-03 edit 2 — /calc/unemployment 계산 예시 1 — 마무리 문장(감사 C-03)

```text
// before (find)
2027년에는 하한이 현행 상한보다 높아 8시간 근무자는 임금과 무관하게 하루 68,480원이 적용됩니다(개정안 공포 시 상한 적용으로 달라질 수 있음).
```
```text
// after (replace)
2027년 1월 1일 이후 이직한 8시간 근무자는 68,480원~70,568원 구간에서 지급됩니다(고용보험법 시행령 제68조제1항, 대통령령 제37052호, 2026-12-31 공포). 이 예시는 60% 산정액이 60,000원이라 하한 68,480원이 적용됩니다.
```

#### C-03 edit 3 — /calc/unemployment 제목·headline 6곳 일괄(보완 — NUM-02·C-03 후 재스캔)

```text
// before (find)
2027 실업급여 모의계산기 — 하한 68,480원·상한 68,100원·소정급여일수
```
```text
// after (replace)
2027 실업급여 모의계산기 — 하한 68,480원·상한 70,568원·소정급여일수
```
- 메모: 발생 6곳 모두 치환: <title>, og:title, og:image:alt, twitter:title, twitter:image:alt, JSON-LD Article.headline.

#### C-03 edit 4 — /calc/unemployment 메타 설명 5곳 일괄(보완)

```text
// before (find)
하한 68,480원·현행 상한 68,100원(개정안 70,568원)으로
```
```text
// after (replace)
하한 68,480원·상한 70,568원으로
```
- 메모: 발생 5곳 모두 치환: meta description, og:description, twitter:description, JSON-LD WebApplication.description, Article.description.

#### C-03 edit 5 — /calc/unemployment FAQ(JSON-LD + 본문) 2곳 일괄(보완)

```text
// before (find)
1일 소정근로시간 8시간 기준 하한액은 2027년 최저임금 10,700원×8시간×80% = 68,480원입니다. 현행 상한액 68,100원보다 하한이 380원 높아, 고용보험법 제46조②에 따라 8시간 근무자는 임금 수준과 무관하게 하루 68,480원을 받습니다. 상한을 최저임금에 연동하는 시행령 개정안이 공포되면 상한이 하루 약 70,568원으로 올라갑니다(2026-12-22 기준 공포 전).
```
```text
// after (replace)
1일 소정근로시간 8시간 기준 하한액은 2027년 최저임금 10,700원×8시간×80% = 68,480원이고, 상한액은 기초일액 117,614.4원×60% = 70,568원입니다(고용보험법 시행령 제68조제1항, 대통령령 제37052호, 2026-12-31 공포·2027-01-01 시행). 2027-01-01 이후 이직한 8시간 근무자는 68,480원~70,568원 구간에서 지급됩니다.
```
- 메모: 발생 2곳 모두 치환: FAQPage JSON-LD acceptedAnswer.text + 본문 <details><p>.

#### C-03 edit 6 — /calc/unemployment 계산 방식 — 기초일액 상한 줄(보완)

```text
// before (find)
— 현행 113,500원 / 개정안(2027-01-01 이후 이직·공포 시) 117,614.4원(= 10,700×8×1.374)
```
```text
// after (replace)
— 2027-01-01 이후 이직 117,614.4원(= 10,700×8×1.374) / 2026년 이전 이직 113,500원
```

#### C-03 edit 7 — /calc/unemployment 계산 방식 — 60% 산정액 줄(보완)

```text
// before (find)
min(기초일액, 상한) × 60% (현행 상한 68,100원, 개정안 70,568.64원)
```
```text
// after (replace)
min(기초일액, 상한) × 60% (2027년 1일 상한 70,568.64원, 2026년 이전 이직 68,100원)
```

#### C-03 edit 8 — /calc/unemployment 계산 방식 — 1일 구직급여일액 줄(보완)

```text
// before (find)
2027년 현행 상한에서는 하한이 상한보다 높아 8시간 근무자는 모두 68,480원
```
```text
// after (replace)
2027년 1월 1일 이후 이직자는 60% 산정액과 하한(68,480원) 중 큰 금액을 받으며, 상한은 70,568원입니다
```

#### C-03 edit 9 — /calc/unemployment 기준과 근거 카드 — 시행령 개정안(공포 전) 카드 교체(보완)

```text
// before (find)
<strong>고용보험법 시행령 개정안(고용노동부공고 제2026-446호, 2026-09-22 입법예고)</strong><span>상한 최저임금 연동(공포 전)</span>
```
```text
// after (replace)
<strong>고용보험법 시행령 제68조제1항(대통령령 제37052호, 2026-12-31 공포, 2027-01-01 시행)</strong><span>기초일액 상한 = 이직일 최저임금×8시간×1.374(2027년 117,614.4원), 1일 상한 70,568원. 2027-01-01 전 이직자는 종전 113,500원·68,100원</span>
```

- **확인 방법**: NUM-02 + 위 edits 후 /calc/unemployment에서 '68,100'이 남는 곳은 4곳(입력표 '2026년 이전 이직 (68,100원)', 계산 방식 '2026년 이전 이직 68,100원', 근거 카드 '종전 113,500원·68,100원', 확인 필요 목록 '기초일액 113,500원·상한 68,100원')뿐이고 모두 2026년 이전 이직자 설명인지 확인. '공포 전' 0건. 예시 1 '하한액 68,480원 / 상한액 70,568원' 확인(시뮬레이션 결과 수록).
- **메모**: 뒤 7개 edit은 감사 보고서 C-03이 지목한 예시 1 3문장 외에 같은 페이지 잔존 문구를 재스캔해 추가한 보완이다(감사 C-03 범위 안의 같은 결함). 출처 링크 목록의 '고용보험법 시행령 개정안 입법예고' 링크는 역사 자료로 남겨 두었다.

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

- **영향**: 2026-12-31로 기존 통관목록(936) 거래유형 A 유예가 끝나 2027-01-01 신고분부터 전자상거래물품(직구·구매대행·배송대행)은 전용 통관목록(DKX)으로 제출해야 하고 개인통관고유부호·주문별 6자리 일회용 인증번호 검증이 적용된다. 인증이 빠지면 일반 수입신고로 전환되어 미국 발송 200달러 면세 특례 대신 150달러 기준이 적용되고 관세사 통관수수료(약 3,300원)가 붙을 수 있다. 계산기의 '미국 목록통관 200달러' 로직 자체는 유효하지만 이 안내가 어디에도 없다.
- **대상**: /calc/customs-duty 인라인 render() 결과 메시지 + '꼭 확인하세요' 목록

| 항목 | before | after |
|---|---|---|
| 기존 통관목록(936) 전자상거래 신고 | 안내 없음(2026-12-31까지 유예) | 2027-01-01부터 불가 → 전용 통관목록(DKX) |
| 일회용 인증번호(6자리) | 안내 없음 | 주문별 6자리, 2026-08-28 이후 개인통관고유부호 발급·변경·갱신·재발급자부터 순차 적용 |
| 일반 수입신고 전환 시 미국발 면세 | 200달러 특례 그대로 안내 | 150달러 기준 + 통관수수료(관세사 약 3,300원) 가능 |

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
      html += '<div class="msg">2027-01-01 신고분부터 전자상거래물품(직구·구매대행·배송대행)은 기존 통관목록(936) 대신 전용 통관목록(DKX)으로 제출해야 합니다. 개인통관고유부호와 주문별 6자리 일회용 인증번호 검증이 적용되며(2026-08-28 이후 개인통관고유부호를 발급·변경·갱신·재발급한 사람부터 순차), 인증이 빠지면 일반 수입신고로 전환되어 미국 발송 200달러 면세 대신 150달러 기준이 적용되고 통관수수료(관세사 약 3,300원)가 붙을 수 있습니다(관세청 고시 제2026-51호·2026-12-23 공지).</div>';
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
<li>2027년 1월 1일 신고분부터 전자상거래물품(직구·구매대행·배송대행)은 기존 통관목록(936) 대신 전용 통관목록(DKX)으로 제출해야 하며, 개인통관고유부호와 주문별 6자리 일회용 인증번호가 검증됩니다(관세청 고시 제2026-51호·2026-12-23 공지, 인증번호는 2026-08-28 이후 개인통관고유부호 발급·변경·갱신·재발급자부터 순차 적용). 전용 통관목록을 내기 어려우면 일반 수입신고를 할 수 있고, 이때 미국 발송 200달러 면세 대신 150달러 기준이 적용되며 관세사 통관수수료(약 3,300원)가 붙을 수 있습니다.</li><li>이 계산 결과는 참고용 추정치이며 세무·법률 자문이 아닙니다. 실제 세액은 관세청 해외직구물품 예상세액 조회나 관세청 고객지원센터(125)에서 확인하세요.</li>
```

- **확인 방법**: 치환 후 /calc/customs-duty에서 목록통관(기본값) 선택 시 결과 상단 메시지에 'DKX'·'2027-01-01 신고분부터' 배너 표시(미국 선택 시 200달러 안내 + 배너 2개). 일반 수입신고 선택 시 배너 없음. '꼭 확인하세요' 목록에 새 항목 표시.
- **메모**: 계산 로직·면세 한도(미국 목록통관 200달러)는 그대로 유효하다. 일회용 인증번호는 전자상거래 전용 통관플랫폼 개통 이후 개인통관고유부호를 발급·변경·갱신·재발급한 사람부터 순차 적용(고시 부칙 제2조③)이라 '모든 사람에게 2027-01-01부터 즉시 의무'로 쓰지 않았다.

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

### C-09 (P3) 2027-01-01 기준 지난 시즌 문구 — 연금저축 계산기 '12월 31일 전에 넣으면'(H1·공유), 카드 계산기 제목 '12월 31일 전 확인할 금액' + 연금저축 기본 귀속연도가 2026으로 고정

- **영향**: 2027-01-01 현재 연금저축·IRP 세액공제 계산기 H1이 '12월 31일 전에 넣으면 얼마 돌려받나', 카드 공제 계산기 <title>·og·twitter·headline(6곳)이 '2026년 귀속, 12월 31일 전 확인할 금액'이라 지난 시즌 문구로 보인다. 또한 연금저축 계산기 기본 귀속연도가 2026(is-active·state)이라 2027-01-01 이후 납입분은 2027년 탭이 최신인데도 2026년이 선택된 채 열린다.
- **대상**: /calc/pension-credit H1·공유·예시·활용·입력표 + /calc/card SEO 제목 6곳 + calculators.js id="pension-credit" 기본 상태·버튼·결과 주석

| 항목 | before | after |
|---|---|---|
| 연금저축 H1·공유 제목 | 연금저축·IRP 세액공제 계산기 — 12월 31일 전에 넣으면 얼마 돌려받나 | 연금저축·IRP 세액공제 계산기 — 2027년 납입분 세액공제·환급액 |
| 연금저축 기본 귀속연도 | 2026 (state.taxYear "2026", 2026 버튼 is-active) | 2027 (state.taxYear "2027", 2027 버튼 is-active) |
| 카드 계산기 SEO 제목 6곳 | 연말정산 카드 공제 계산기 — 2026년 귀속, 12월 31일 전 확인할 금액 | 연말정산 카드 공제 계산기 — 2026년 귀속, 2027년 1~2월 연말정산 |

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

- **확인 방법**: 치환 후 /calc/pension-credit 열면 '2027년' 버튼이 활성화되고 결과가 2027년 기준(청년 체크박스 표시, ISA 전환 경고 문구 표시)으로 계산됨. H1·공유 제목에 '12월 31일 전' 0건. /calc/card <title>이 '2026년 귀속, 2027년 1~2월 연말정산 | 디픽넷'이고 '12월 31일 전' 0건. 2026년 탭 클릭 시 기존 2026년 계산 그대로.
- **메모**: 연금저축 계산기 결과 주석의 '기준일 2026-12-22'는 NUM-18 기준일 일괄 치환 대상(계산기 페이지 공통)이라 이 팩에서 별도 편집하지 않았다. 기본값 변경으로 2027년 탭의 경고문(생산적금융 ISA 전환 추가한도 등)이 기본 노출되지만 계산 결과·안내 모두 2027년 기준으로 맞다.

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

- 라이브 스냅샷에서 발견: **49/50** (C-06 edit 0은 NUM-20 적용 후 문장 기준으로 1건 보류)
- 2027 수치 동기화 팩(NUM-01~21, 우리 대상 파일 해당 48건) 적용 후 순차 치환: **50/50** 일치
- 앵커 검사 상세: `tmp/welfare-calc-patch-20270101/anchor_check.json`
- 참고: NUM-02 edit 13·NUM-10 edit 2는 NUM 팩 내부에서 다른 edit로 이미 치환되어 0건 매칭(우리 앵커와 무관, 비차단).

### 4.2 시뮬레이션 검산 (quickjs로 실제 코드 실행)

| 항목 | 내용 | 결과 |
|---|---|---|
| C-01 | computeHometown 경계값 100,000→90,909 / 200,000→130,909 / 200,001→130,909 / 300,000→145,909 / 1,000,000→250,909 / 20,000,000→3,100,909 / 특별재난 300,000→160,909 (수정 전: 200,001→94,909, 300,000→109,909) | PASS |
| C-02 | 상한 구간(3개월 30,000,000·90일·2027-01-15 이직): 수정 전 그래프·표 70,569원 → 수정 후 70,569원 0건·70,568원 일치 | PASS |
| C-04 | child6 부담률: 의원 21%(21,000원)·병원 28/읍면 24.5%·종합 35/읍면 31.5%, 일반·1세 미만 불변 | PASS |
| C-05 | customs render(): US+목록통관 메시지 2개(DKX 배너 포함), CN+목록통관 DKX, US+일반수입신고 DKX 없음 (수정 전 US+목록통관 1개) | PASS |
| C-07 | 연봉 0원 → 월 실수령 0원(수정 전 −20,500원), 연봉 5,000만·비과세 전액 → 연 50,000,000원(수정 전 49,754,000원) | PASS |
| C-08 | 도넛 조각 dasharray: 기본급 83.37% 조각 비율로 변경, 조각 합 2,236,300원(수정 전 2,231,714원) | PASS |
| C-09 | 기본 상태 2027년 탭: 2027년 경고문 표시(수정 전 없음), 2026년 클릭 시 경고 없음·환급 1,155,000원 동일 | PASS |
| C-10 | 연봉 2,000,000,000원: 건강보험 월 4,715,790원·연 56,589,480원 상한 적용(수정 전 월 5,991,660원) | PASS |
| W-01 | 허브 scholarItems 시뮬레이션: isOpen 6건, 상위 6건 high-1155 D-55 + college-315/321/322/323·high-410 D-58, 만료 16건 '마감', 모집 중만 6건(대학 4·고등 2), 전체 탭 첫 카드 high-1155 | PASS |
| W-03 | smallbiz 100건 detailHref = 공식 공고 URL(fanfandaero) 100/100, 장학금은 /welfare/scholarship/{id} 유지 | PASS |
| W-04 | 119200000044: start 2026-01-01·end 2026-12-10·isOpen false·'마감' 배지, 모집 중만 49건(제외됨) | PASS |
| C-03 잔존 | 시뮬레이션 후 '공포 전' 0건, '68,100' 4곳(모두 2026년 이전 이직자 설명), 예시 1 70,568원 치환 확인 | PASS |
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
- **NC-04** `calculators.js id="unemployment" NUM-02 상한 선택 버튼` — NUM-02 적용 후 state.upperRegime 기본값 'amended' — 2027년 이직에 'legacy' 버튼을 눌러도 amendedApplies = sep >= '2027-01-01' 로 70,568원 적용(감사 재확인 결과 동작 문제 없음). 변경 없음.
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

- 라이브 사이트(dpick.net)·data/articles.json·data/manifest.json 무변경. 이 팩은 modu-kr/dpick-assets main에 추가 전용 커밋한 스테이징 문서 2개뿐이다.
- 각 항목의 find가 적용 시점 라이브와 다르면 그 항목만 건너뛰고 보고한다(이미 다른 배포가 반영했거나 문구가 바뀐 경우).
- 수치는 1차 공식 출처(법령·고시·공고·공단 안내·라이브 실측)로 확인한 값만 after에 넣었다. 미확정·해석 필요 항목은 unconfirmed/optionalFollowUp으로 분리하고 단정하지 않았다.
- 개인정보·내부 명칭·금지 표현·거주지명 0건. 외부에 공개된 공식 기관 명칭·법령 번호만 인용한다.
- W-01 데이터 edits의 before 값은 라이브 scholarships.json 원문에서 읽은 값이며, 16건 만료 판정은 2027-01-01 KST 기준이다.

## 8. 적용 가이드

- **order**: ① 2027 수치 동기화 팩(fef75746, NUM-01~21) 먼저 적용 → ② 이 팩 W-01(데이터·scholarItems) → W-02~04 → C-01~C-10. C-06의 /calc/year-end-refund edit 1개만 NUM-20 적용 후 문장을 find로 갖는다(그 외 전 edit는 NUM-01~21 적용 전·후 모두 같은 find가 일치 — 시뮬레이션 확인).
- **checkBeforeApply**: 각 edit.find가 현재 라이브에 존재하는지 먼저 확인한다. 없으면 그 edit만 건너뛰고 보고한다(NUM-02·NUM-18 등 다른 배포가 먼저 반영된 경우 정상).
- **multipleOccurrences**: count가 1 초과인 edit는 note에 적은 대로 전역 치환(replaceAll)한다: C-03 e3(6곳)·e4(5곳)·e5(2곳), C-09 e3(2곳)·e7(6곳).
- **rebuild**: 정적 페이지 HTML·인라인 스크립트는 생성기/템플릿에서, /assets/js/calculators.js는 id 블록에서, year-end-refund.js는 원본 모듈에서 수정 후 재빌드·배포한다. 캐시 버전 쿼리(현재 v=20261230a193)를 갱신한다.
- **dataPatch**: W-01 dataEdits는 data/scholarships.json(sha256 5b167eaa…)에 적용한다. 16건 isOpen false, 22건 dday 재계산, meta.openCounts {college:4, high:2}, meta.builtAt 갱신. 근본은 scripts/build_scholarships.py 일일 재계산(B안).
- **postCheck**: 항목별 verify 문장을 라이브에서 검색하고, C-01·C-02·C-04·C-07·C-08·C-09·C-10은 test_results.json의 입력→출력으로 대조한다. /welfare는 모집 중만 6건·첫 카드 high-1155 D-55 확인.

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
- 국가법령정보센터 — 조세특례제한법 제58조①(시행 2027-01-01, 법률 제22159호, 2026-12-22): 3권역 10~20만원 50%, 4권역 10~20만원 50%, 4권역 20만원 초과 25%(15% 유지 3권역). 지방우대권역은 시행령에서 정함 https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1025814561
- 국가법령정보센터 — 소득세법 일부개정(법률 제22151호, 2026-12-22, 시행 2027-01-01) 개정이유 — 제50조① 기본공제 소득요건 300만원·총급여 750만원, 세대주 배우자의 주택임차자금 차입금 원리금 상환액 소득공제 추가 https://www.law.go.kr/lsRvsRsnListP.do?lsId=001565
- 세금공원(박재영 세무사) — 출산·입양 자녀세액공제 삭제(소득세법 §59의2③), 신용카드 추가공제 한도 300→200/200→100만원, 문화체육 30% 총급여 제한 폐지, 장기주택저당차입금 세대주 실거주 요건(2026-12-22 공포, 2027-01-01 시행) https://tax-park.co.kr/432/
- 국가법령정보센터 — 소득세법 제59조의3①(법률 제22151호, 2026-12-22 공포, 2027-01-01 시행) — 2027년 납입분부터 청년 퇴직연금 15% 적용, 2027년 귀속이 최신 https://www.law.go.kr/lsRvsRsnListP.do?lsId=001565
- 국가법령정보센터 — 보건복지부고시 제2026-280호 「월별 건강보험료액의 상한과 하한에 관한 고시」(2026-12-28, 시행 2027-01-01): 제2조 1호 직장가입자 보수월액보험료 9,431,580원, 2호 직장가입자 소득월액 보험료 및 지역가입자 월별 보험료 4,715,790원. 부칙 제2조: 2027년 1월분 보험료부터 적용 https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000290764
- 국가법령정보센터 — 고용보험법 시행령 제68조제1항(대통령령 제37052호, 2026-12-31 공포, 2027-01-01 시행) — 기초일액 상한 = 이직일 최저임금×8시간×1.374, 1일 상한 70,568원(70,568.64원) (2026-12-31) https://www.law.go.kr/법령/고용보험법시행령/(37052,20261231)
- 국가법령정보센터 — 조세특례제한법 제58조①(고향사랑기부금 세액공제) — 2026년 기부분 10만원×110분의 100 + (10만원 초과~20만원)×40% + (20만원 초과)×15%(특별재난 30%) https://www.law.go.kr/lsLinkProc.do?efYd=20261208&joNo=005800&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
- 국가법령정보센터 — 조세특례제한법 제58조①(시행 2027-01-01, 법률 제22159호) — 지방우대권역별 공제율: 1·2권역 10~20만원 40%·20만원 초과 15%, 3·4권역 10~20만원 50%, 4권역 20만원 초과 25%(3권역 15%) https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1025814561
- 보건복지부 — 월별 건강보험료액의 상한과 하한에 관한 고시 (보건복지부고시 제2026-280호, 2026-12-28, 시행 2027-01-01) — 직장가입자 보수월액보험료 9,431,580원, 소득월액·지역 4,715,790원, 2027년 1월분부터 적용 https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000290764
- 관세청 — 전자상거래물품의 특별통관에 관한 고시 (관세청고시 제2026-51호, 2026-08-21 일부개정, 시행 2026-08-24) 제13조·제20조·부칙 제2조 https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000284188
- e-나라지표/국가법령정보센터 — 고용노동부고시 제2026-60호(2026-08-05) 2027년 적용 최저임금 10,700원·월 환산 2,236,300원(209시간) (2026-08-05) https://www.moel.go.kr/news/enews/report/enewsView.do?news_seq=19744

## 10. 재현·검증 파일

- 작업 폴더: `tmp/welfare-calc-patch-20270101/` — `live/`(라이브 스냅샷), `sim/`(NUM 팩+이 팩 적용 시뮬), `patch_defs.py`, `verify_anchors.py`(`anchor_check.json`), `compute_checks.py`(`test_results.json`), `welfare_checks.py`(`welfare_tests.json`), `build_pack.py`, `push_pack.py`, `verify_cdn.py`
- 감사 원문: `tmpwork/dpick-welfare-calc-audit-20270101.md` · 감사 증거: `scratch/welfare-calc-audit-20270101/`
