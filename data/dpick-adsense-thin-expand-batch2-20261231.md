# 디픽넷 애드센스 승인 모드 — <1,000자 짧은 기사 고독창성 보강안 2차 (2026-12-31)

- **보강안 파일**: `data/dpick-adsense-thin-expand-batch2-20261231.json` (schema `dpick-patch/adsense-thin-expand-v1`, kind `adsense-thin-expand-batch2`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-30T06:49:52Z` · 기사 **444편** (조회 2026-12-31 05:01 KST)
- **검증 시각**: 2026-12-31 08:59 KST · 출처 URL **38/38 HTTP 200**
- **상태**: 스테이징 보강안 — **라이브 `articles.json`·`data/manifest.json` 무변경**. 개발 담당이 `id` 대조 후 `afterArticle`로 교체 반영한다.
- **1차와의 관계**: 기보강 4편(`#122`)과 1차 보강 5편(`cfc22724`, `trend-01·03·04·05·09`)을 제외한 중복 0건의 다음 5편.

## 한눈에 보기

| # | 기사 id | 분야 | 전 글자(공백 제외) | 후 글자(공백 제외 / 포함) | 비교표 | FAQ | 체크리스트 | 출처(200) |
|---|---|---|---|---|---|---|---|---|
| 1 | `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket` | 정부혜택·제도 | 424 | **1938** / 2472 | 2 | 4 | 3 | 8 |
| 2 | `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village` | 축제·겨울 | 426 | **1882** / 2397 | 2 | 4 | 3 | 6 |
| 3 | `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden` | 축제·겨울 | 431 | **1820** / 2378 | 2 | 4 | 3 | 6 |
| 4 | `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance` | 경제·재테크 | 447 | **1831** / 2319 | 2 | 4 | 3 | 8 |
| 5 | `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027` | 정부혜택·제도 | 452 | **1879** / 2427 | 2 | 4 | 3 | 10 |

## 선정 기준과 제외 목록

- 라이브 444편 중 본문(공백 제외) **<1,000자 162편**을 전수 식별했다.
- **제외(기보강 4편, `#122`)**: `dpick-issue-20261230-trend-02`, `dpick-issue-20261221-06`, `dpick-issue-20261221-08`, `dpick-issue-20261221-09`
- **제외(1차 보강 `cfc22724` 5편)**: `dpick-issue-20261230-trend-01`, `dpick-issue-20261230-trend-03`, `dpick-issue-20261230-trend-04`, `dpick-issue-20261230-trend-05`, `dpick-issue-20261230-trend-09`
- **제외(12-20 쇼핑 특가 12편)**: `dpick-shop-20261220-01-happyhwan`, `dpick-shop-20261220-02-zenu-coffee`, `dpick-shop-20261220-03-emart-tangerine`, `dpick-shop-20261220-04-gmarket-spam`, `dpick-shop-20261220-05-vivre-cleaner`, `dpick-shop-20261220-06-gap-slipper`, `dpick-shop-20261220-07-hanam-jjukkumi`, `dpick-shop-20261220-08-vitaminc`, `dpick-shop-20261220-09-comet-roll`, `dpick-shop-20261220-10-airpods5`, `dpick-shop-20261220-11-iherb-goldc`, `dpick-shop-20261220-12-seoneulhan-dialogue`
- **제외(`trend-08` 해외 기업 출처뿐)**: `dpick-issue-20261230-trend-08`
- **제외(엔터테인먼트·타임 계열)**: <1,000자 목록에 해당 기사 0건
- **제외(행사 종료·종료 당일)**: `dpick-festival-20261226-batch2-jeonbuk-imsil-santa-festival`, `dpick-festival-20261226-batch3-jeju-vicheollin-winter-flower-festival`, `dpick-festival-20261226-batch2-gyeongnam-geoje-salmgyeoproad`, `dpick-festival-20261226-batch1-seoul-gangnam-eyes-media-winter-festa`, `dpick-festival-20261226-batch1-gangwon-gangneung-christmas-winter-festival`, `dpick-festival-20261226-batch2-daejeon-totojeul-food-festa` — 12/26~12/31 사이에 끝나 보강해도 검색 유입이 남지 않는 축제 기사
- **선정 기준**: "디픽매거진 글 적은 순" 우선순위에 따라, 위 제외 대상을 뺀 공백 제외 <1,000자 기사 중 **글자 수가 짧은 순 5편**을 골랐다. 5편 모두 1차 공공/공식 출처(`.go.kr`/`.or.kr` 중심, 아침고요수목원은 운영 주체 공식 홈페이지)의 URL이 전부 curl HTTP 200으로 확인됐다.
- **선정 보완 사유**: 5순위 해운대 빛축제(451자, 1월 10일까지 진행)를 두고 6순위 전세대출(452자)을 선정한 이유는 겨울·빛 축제 분야가 이미 2편 포함된 반면, 전세대출은 2027년 1월 1일 시행을 앞둔 금융 정책으로 연중 검색 수요가 꾸준해 분야 균형과 검색 지속성을 우선했기 때문이다.
- **참고 메모**: #1·#4는 기존 라이브 기사와 소재가 일부 가까울 수 있으나, 이번 보강은 기존 id·URL·이미지를 유지한 본문 확장안이며 라이브 기존 기사는 변경하지 않는다. 유사 기사 각도 정리는 라이브 반영 단계에서 별도로 검토한다.
- **차순위 보류**: `dpick-festival-20261226-batch3-busan-haeundae-light-festival`(451자), `dpick-mag-20261226-1500-thailand-entry-tdac-fee-2027`(473자), `dpick-mag-20261225-1100-homigot-new-year-sunrise-festival-2027`(474자), `dpick-mag-20261226-1700-new-year-2027-open-hospital-pharmacy-egen`(477자), `dpick-mag-20261224-1500-winter-cold-illness-guide`(483자), `dpick-mag-20261226-2300-2027-january-winter-festivals-4`(490자), `dpick-mag-20261226-1300-japan-tax-refund-2026`(491자), `dpick-mag-20261226-0900-2027-tax-reform-yearend`(492자), `dpick-mag-20261226-1100-2027-employment-insurance-income-basis`(499자), `dpick-mag-20261224-1400-christmas-highway-traffic-forecast`(499자), `dpick-festival-20261226-batch2-jeonnam-hampyeong-winter-light-festival`(500자), `dpick-mag-20261224-1800-chilgapsan-ice-fountain-festival-2027`(501자)
- **참고**: 신정 연휴 문 여는 병원·약국(E-Gen) 원고는 공식 사이트 `e-gen.or.kr`이 이 환경에서 응답하지 않아(HTTP 000) 출처 200 검증이 불가해 이번 5편에서 뺐다.

## 기사별 보강 내용

### 1. `dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket` — 2027년 1학기 국가장학금, 1월 7일 18시 마감…10구간이 가~마 5구간으로

- URL: https://dpick.net/articles/dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket · kind `original` · 분야 **정부혜택·제도**
- 본문: **424자 → 1938자**(공백 제외), 2472자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2027학년도 1학기 국가장학금 1차 신청 일정」 5행×3열 / 「2027년 학자금 지원구간 5구간 개편과 Ⅰ유형 연간 단가」 6행×4열
- 기준일: `2026-12-31 04:57 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-mag-20261226-1900-2027-national-scholarship-jan7-5bracket-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 한국장학재단 — 한국장학재단 — [보도자료] 2027년 1학기 국가장학금 1차 신청 개시 (2026-12-02) · https://www.kosaf.go.kr/ko/info.do?mode=view&pg=press01_02&seqNo=21553
  - 한국장학재단 — 한국장학재단 — 2027년 1학기 국가장학금 1차 신청 일정 및 신청매뉴얼 안내 (공지, 2026-11-20) · https://www.kosaf.go.kr/ko/notice.do?mode=view&seqNo=21508
  - 교육부 — 교육부 — 신청은 미리! 등록금 걱정은 멀리! 2027학년도 1학기 국가장학금 신청하세요 (보도자료, 2026-11-23) · https://www.moe.go.kr/boardCnts/viewRenew.do?boardID=294&boardSeq=107785&lev=0&m=020402
  - 대한민국 정책브리핑(국민소통실) — 대한민국 정책브리핑 — 지방국립대 전액 장학금도, 예비 신입생도! 내년 국가장학금 신청 (카드뉴스, 2026-11-25) · https://www.korea.kr/multi/visualNewsView.do?newsId=148976437
  - 한국장학재단 — 한국장학재단 — 지방 국립대학 전액장학금 안내(30개교·지원구간·추가지원금) · https://www.kosaf.go.kr/ko/scholar.do?pg=scholarship05_12_19&naviParam=JH,02,07,01
  - 한국장학재단 — 한국장학재단 — 학자금 지원구간 개편 안내 (공지, 2026-11-23) · https://www.kosaf.go.kr/ko/notice.do?mode=view&seqNo=21521
  - 한국장학재단 — 한국장학재단 — 2027년 학자금 지원구간 경곗값 확인 · https://www.kosaf.go.kr/ko/tuition.do?pg=tuition04_09_07&naviParam=JH,01,10,00
  - 한국장학재단 — 한국장학재단 — 국가근로장학금 안내(2027년 1학기 1차 신청기간·선발요건·지원유형) · https://www.kosaf.go.kr/ko/scholar.do?pg=scholarship05_04_01&naviParam=JH,03,01,08

### 2. `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village` — 봉화 분천산타마을 2월 14일까지…핀란드 공인 산타·사계절 썰매장, 입장 무료

- URL: https://dpick.net/articles/dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village · kind `festival` · 분야 **축제·겨울**
- 본문: **426자 → 1882자**(공백 제외), 2397자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026~2027 한겨울 분천산타마을 한눈에」 8행×2열 / 「분천산타마을 교통편 비교」 3행×3열
- 기준일: `2026-12-31 04:57 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 경상북도 — 경상북도 보도자료 — 봉화 분천산타마을 19일 개장, 핀란드 공인 산타와 58일간 겨울동화 (2026-12-18) · https://www.gb.go.kr/page/10107/10004.do?boardMngNo=12&boardNo=1658311&importUrl=%2Fboard%2Fview.do&pageDtlOrdrNo=1
  - 봉화군 — 봉화군청 문화관광 — 한겨울 분천산타마을 · https://www.bonghwa.go.kr/tour/contents.do?mid=0203000000
  - 봉화군 — 봉화군청 공지사항 — 분천산타마을 운영기간 마을 교통통제 안내 (2026-12-16) · https://www.bonghwa.go.kr/portal/board/post/view.do?bcIdx=100&idx=204858&mid=0201010000
  - 한국관광공사 — 대한민국 구석구석 여행기사 — 기차 타고 떠나는 국내 크리스마스 여행 (2026-12) · https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=ba404a6e-cec7-4a33-b183-feefd1eea97f
  - 한국관광공사 — 대한민국 구석구석 여행지 — 분천 산타마을 · https://korean.visitkorea.or.kr/detail/ms_detail.do?cotid=4a0e8546-5629-421a-85c8-17e951f83b80
  - 봉화축제관광재단 — 봉화축제관광재단 — 분천산타마을 축제소개 · https://bhftf.or.kr/bbs/content.php?co_id=bhf3_m1

### 3. `dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden` — 가평 아침고요수목원 오색별빛정원전…3월 14일까지, 어른 11,000원·토요일은 밤 11시까지

- URL: https://dpick.net/articles/dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden · kind `festival` · 분야 **축제·겨울**
- 본문: **431자 → 1820자**(공백 제외), 2378자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「아침고요수목원 오색별빛정원전 한눈에」 7행×2열 / 「입장료 비교(원)」 4행×4열
- 기준일: `2026-12-31 04:57 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 아침고요수목원 — 아침고요수목원 공식 홈페이지 · https://www.morningcalm.co.kr/
  - 아침고요수목원 — 아침고요수목원 이용안내 · https://www.morningcalm.co.kr/use/use01.php
  - 아침고요수목원 — 아침고요수목원 오시는 길 · https://www.morningcalm.co.kr/about/about03.php
  - 한국관광공사 — 대한민국 구석구석 — 올겨울 가장 로맨틱한 엔딩을 위한 전국 빛 축제 명소 9 (여행기사) · https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=3249c70b-2825-4d4e-87aa-ad3751ac88c4
  - 경기도 — 경기도 뉴스포털 — “겨울밤이 더 아름다운 곳”…경기도 빛 명소 4선 (2026-12-04) · https://gnews.gg.go.kr/news/news_detail.do?number=202612040900047141C049&s_code=C401
  - 경기관광플랫폼 — 경기관광플랫폼 — 아침고요수목원 (2026-11-10 수정) · https://ggtour.or.kr/travel-info/tourism-info/72501c42-746a-11ee-b910-0242ac120002

### 4. `dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance` — 2027년 1월 15일 연말정산 간소화 개통…초등 저학년 피아노 학원비도 15% 돌려받는다

- URL: https://dpick.net/articles/dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance · kind `original` · 분야 **경제·재테크**
- 본문: **447자 → 1831자**(공백 제외), 2319자(공백 포함) · 문단 블록 8개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2026년 귀속 연말정산 주요 일정」 8행×2열 / 「2026년 귀속 달라진 공제·비과세」 5행×3열
- 기준일: `2026-12-31 04:57 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-mag-20261226-2100-2027-yearend-academy-fee-night-allowance-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 국세청 — 국세청 — [보도참고자료] 연말정산 꼼꼼하게 챙겨서 혜택으로 돌려받으세요 (2026-12-16) · https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1356780
  - 국세청 — 국세청 — [보도참고자료] 연말정산을 더 편리하게, 일괄제공 서비스 이용 안내 (2026-12-02) · https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1356610
  - 국세청 — 국세청 — 2026년 귀속 연말정산 종합 안내 · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238938&mi=2304
  - 국세청 — 국세청 — 연말정산 종합 안내: 교육비 세액공제(공제대상·한도·9세 미만 예능학원 수강료) · https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=239024&mi=2304
  - 대한민국 정책브리핑 — 대한민국 정책브리핑 — 올해 달라진 연말정산 혜택…초2 피아노 학원비도 공제될까? (2026-12-16) · https://www.korea.kr/news/policyNewsView.do?newsId=148978036
  - 법제처 국가법령정보센터 — 법제처 국가법령정보센터 — 소득세법 제59조의4(특별세액공제, 제3항 제1호 마목) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=005904&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11
  - 법제처 국가법령정보센터 — 법제처 국가법령정보센터 — 소득세법 제12조(비과세소득, 제3호 더목 생산직 연장·야간·휴일근로수당) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=001200&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95&mode=11
  - 법제처 국가법령정보센터 — 법제처 국가법령정보센터 — 소득세법 시행령 제118조의6(교육비 세액공제, 제8~10항 신설) · https://www.law.go.kr/LSW/lsLinkProc.do?joNo=011806&lsNm=%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95+%EC%8B%9C%ED%96%89%EB%A0%B9&mode=11

### 5. `dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027` — 1월 1일부터 1주택자 전세대출 보증 80→70%…2억 빌리면 보증 1억 6,000만→1억 4,000만 원

- URL: https://dpick.net/articles/dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027 · kind `original` · 분야 **정부혜택·제도**
- 본문: **452자 → 1879자**(공백 제외), 2427자(공백 포함) · 문단 블록 9개(소제목 8) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 8개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「2027년 1월 1일부터 달라지는 전세대출 보증 기준」 6행×3열 / 「비거주 1주택자 제한 대상 3요건」 3행×3열
- 기준일: `2026-12-31 08:59 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-mag-20261225-0900-jeonse-loan-guarantee-ratio-2027-1.webp` 외 1장)
- 출처(전부 curl HTTP 200):
  - 금융위원회 — 금융위원회 보도자료 — 수도권 23만호+α 추가 공급, 주택 공급 촉진 및 청년 등 실수요자 금융지원 강화 (2026-08-13) · https://www.fsc.go.kr/no010101/87517
  - 금융위원회 — 금융위원회 카드뉴스 — [부동산 시장 안정을 위한 금융 종합대책 2] 일관된 수요 관리기조, 청년 등 실수요자 금융지원 강화 (2026-08-13) · https://www.fsc.go.kr/no040101/?cnId=3374
  - 금융위원회 — 금융위원회 카드뉴스 — [부동산 시장 안정을 위한 금융 종합대책 3] 투기적 목적의 비거주 1주택자 전세대출 신규취급·만기연장 제한 (2026-08-20) · https://fsc.go.kr/no040101?cnId=3387
  - 대한민국 정책브리핑 — 대한민국 정책브리핑 — 일관된 수요 관리기조, 청년 등 실수요자 금융지원 강화 (금융위원회, 2026-08-14) · https://www.korea.kr/multi/visualNewsView.do?newsId=148970085
  - 대한민국 정책브리핑 — 대한민국 정책브리핑 — 투기적 목적의 비거주 1주택자, 전세대출 신규취급·만기연장 제한 (금융위원회, 2026-08-21) · https://www.korea.kr/multi/visualNewsView.do?newsId=148970396
  - 주택도시보증공사(HUG) — 주택도시보증공사(HUG) 공지사항 — 「’26.8.13 대책」 전세대출보증 관련 조치 시행 (2026-12-18) · https://www.khug.or.kr/khmb/m/cc/nn/ccnn000002.jsp?idx=38832&tabIdx=1
  - 금융감독원 — 금융감독원 세칙 제·개정 예고 — 은행업감독업무시행세칙 개정 사전예고(안) (2026-12-11, 의견제출 2026-12-31) · https://www.fss.or.kr/fss/job/lrgRegItnPrvntc/view.do?lrgSlno=4585&menuNo=200489&pageIndex=2
  - 금융위원회 — 금융위원회 첨부 PDF — 부동산 시장 안정을 위한 금융 종합대책(금융위원회) (2026-08-13) · https://www.fsc.go.kr/comm/getFile?srvcId=BBSTY1&upperNo=87517&fileTy=ATTACH&fileNo=3
  - 금융위원회 — 금융위원회 행정지도 PDF — 주택담보대출에 대한 리스크 관리 기준 (2026-08-28 게시) · https://better.fsc.go.kr/fsc_new/file/displayFile.do?filePath=%2F2026%2F08%2F28&orgFileName=260813_%EC%A3%BC%ED%83%9D%EB%8B%B4%EB%B3%B4%EB%8C%80%EC%B6%9C%EC%97%90+%EB%8C%80%ED%95%9C+%EB%A6%AC%EC%8A%A4%ED%81%AC+%EA%B4%80%EB%A6%AC+%EA%B8%B0%EC%A4%80+%ED%96%89%EC%A0%95%EC%A7%80%EB%8F%84.pdf&sysFileName=9150b4d6f5564462ab5cf218254697e9.pdf
  - 금융감독원 — 금융감독원 세칙 제·개정 예고 — 상호금융업감독업무시행세칙 개정 사전예고(안) (2026-12-11, 의견제출 2026-12-31) · https://www.fss.or.kr/fss/job/lrgRegItnPrvntc/view.do?lrgSlno=4587&menuNo=200489&pageIndex=2

## 검증

- **1차 출처 URL**: 38개 고유 URL 전부 **HTTP 200** (2026-12-31 08:59 KST)
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII(휴대전화·주민번호·개인 이메일) 0 · 내부 경로 0
- **본문 길이 조건**: 5편 모두 공백 제외 1,820~1,938자, 공백 포함 2,319~2,472자 (1,800~2,500자)
- **구조 조건**: 5편 모두 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 한 줄 최대 82자 · 첫 블록 2줄 훅
- **`data/manifest.json` 무변경** (별도 검증 기록 참조)

## 개발 반영 방법

1. `articles[]`에서 `id`로 라이브 기사를 찾는다(배열 인덱스 아님).
2. `afterArticle` 객체로 해당 기사를 통째로 교체한다(필드 단위 패치가 아니라 전체 교체).
3. `checkedAtKst`·`faq`·`cautions`·`compareTables`는 기존 스키마 필드 그대로다. `cautions` 3줄이 체크리스트다.
4. 라이브 반영 후 `manifest.json`은 개발 담당이 갱신한다(이 보강안에서는 건드리지 않음).

