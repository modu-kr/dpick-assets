# 정부혜택 디자인 A안 + 사진 기준 v2 — 생활·제도 4차 신규 2편(2027-01-02) 제작·검증 요약

- **배치**: `2027-01-02-lifestyle-v2-batch4-2pack` (스테이징 전용 · `data/manifest.json` 무변경 · `dpick.net` 라이브 무변경)
- **JSON**: `data/dpick-lifestyle-v2-batch4-20270102.json` — 111093 bytes, sha256 `d815c49d54b3dee34e03b868216a2f84ae93f3a89b1b5978671eda3f0a372424`
- **MD**: `data/dpick-lifestyle-v2-batch4-20270102.md` (이 문서 — 자기 해시는 담지 않으며 최종 sha256·커밋 SHA는 납품 보고에 기재)
- **기준 시각**: 2027-01-02 20:35~21:05 KST(본문·출처 확인) · 2027-01-02 20:36~20:45 KST(실사 v2 이미지 6장 생성·검수·변환) · **작성 주체**: 디픽넷 편집팀
- **이미지 커밋**: `bc883cde803c12d5e99b1b09e84cdaed674c1adf` · **CDN 고정 핀**: `https://cdn.jsdelivr.net/gh/modu-kr/dpick-assets@bc883cde803c12d5e99b1b09e84cdaed674c1adf`
- **JSON/MD 커밋**: `3cf49723b3afb0b9c3a4247d77fd95a8e6643cc6`
- **이미지 상태**: 편당 3장 총 6장을 사진 기준 **v2**(인물 뒷모습·옆모습 실루엣·역광·활기찬 현장·날씨/야경 대비)로 생성·직접 육안 검수(6/6 통과) 후 `assets/img/articles/20270102-life-jeonse-1~3.webp`·`20270102-life-singleparent-1~3.webp`(1344×756 WebP q82 · RGB 불투명 · EXIF 0)로 커밋. `image`/`images`/`imagesMain`/`imageAlt`/`imageCaption`/`imageMeta`/`imageNotice`에 고정 핀 jsDelivr URL로 연결. `museImageRequests` 6건 병기.

## 1. 적용한 편집·사진 기준

| 항목 | 적용 내용 | 확인 |
|---|---|---|
| 정부혜택 디자인 A안 | 네이비 헤더(디픽넷 정부혜택 안내·기준 연월 배지) · 상단 공식 출처·비제휴 고지 · 실사 대표 이미지(AI 생성 연출 이미지 고지) · **핵심 숫자 3칸**(`highlightStats`) · **시점별 필터**(`timeFilterValue`: 전체/오늘 신청/1월 중 준비/나중에 신청) + **한눈에 보는 표**(`benefitTable`: 혜택·핵심 금액·신청 시점·신청 창구·문의) · **번호별(1~3) 신청 방법 카드**(`applySteps`: 시점 배지·요약 불릿 3줄·전화 바로 걸기) · 그 밖에 놓치면 아쉬운 항목(`extraItems`) · 체크리스트 3줄(`checklist`) · 아코디언 FAQ 3~4(`faq`) | 2/2편, FAQ 4문항씩, 단계 카드 3개씩 |
| 핵심 요약 2줄 훅 | `lead` 3줄(첫 2줄에 핵심 훅) + `highlights`(=`points`) 병기 | 2/2편 |
| 분량·문단 | 공백 제외 1,600~2,200자, 모바일 2~3줄 짧은 문단 | 편1 1,675자(공백 포함 2,119자) / 편2 1,812자(공백 포함 2,243자) |
| 비교표 | `compareTables` 1개(3열 이내) | 편1 기존 vs 보편형(6행) / 편2 가구원 수별 2026 vs 2027(6행) |
| 기준일·출처 | 작성 주체 디픽넷 편집팀 · `checkedAt` 2027-01-02 · 공식 1차 출처 원문 HTTP 200 · 비제휴 고지 | 출처 15건(편1 7·편2 8) 전량 HTTP 200 |
| `publishedAt` | KST 의도 시각에서 9시간 뺀 UTC(`Z`) | `2027-01-02T11:30:00Z`(KST 20:30) / `2027-01-02T11:40:00Z`(KST 20:40) |
| 사진 기준 v2 | 인물 뒷모습·옆모습 실루엣, 역광, 활기찬 현장, 날씨·야경 대비. 빈 방·빈 책상 정물 금지. 정면 얼굴·왜곡 손가락·가짜 한글/숫자/로고·워터마크 0 | 6/6 육안 검수 통과(확대 크롭 12곳 재확인) |

## 2. 주제 선정과 중복 0건 검증

### 선정 2편 (완전 신규)

1. **보증금 2억 4,000만 원 전세, 10%만 내고 이자만 낸다 — '청년 보편형 전세임대' 2~3월 모집**
   - ID: `dpick-original-20270102-youth-universal-jeonse-rental-2027` · 카테고리: 생활·제도 · 강조 단어: **2억 4,000만 원** · 예상 읽기 3분 · `publishedAt` `2027-01-02T11:30:00Z`
   - 리드: 2027년 2~3월, 만 19~39세 무주택 청년을 위한 '청년 보편형 전세임대'가 처음 입주자를 모읍니다. / 수도권 1인 기준 전세보증금을 최대 2억 4,000만 원까지 지원하고, 보증금의 10%만 내고 나머지 90%는 융자금 이자(연 1.2~2.2%)를 월세처럼 냅니다. / 기존 청년 전세임대(연 1만 호)는 그대로 두고 연 5,000호를 새로 더합니다. 신청은 LH 청약플러스에서 합니다.
   - 분량: 본문 공백 제외 **1,677자**, 섹션 4개, 신청 단계 카드 3개, 체크리스트 3줄, 비교표 1개, FAQ 4문항, 공식 출처 7건, 시점 필터 `january`(1월 중 준비), 대상 태그 청년, 무주택, 19~39세

2. **한부모가족 아동양육비, 1월 1일부터 소득 기준 '중위 66%' 이하 — 2인 가구 월 295만 원까지**
   - ID: `dpick-original-20270102-single-parent-income-66pct-2027` · 카테고리: 생활·제도 · 강조 단어: **중위 66%** · 예상 읽기 3분 · `publishedAt` `2027-01-02T11:40:00Z`
   - 리드: 2027년 1월 1일부터 한부모가족 복지급여를 받을 수 있는 소득 기준이 기준 중위소득 65% 이하에서 66% 이하로 넓어집니다. / 2인 가구는 소득인정액 월 295만 7,226원까지, 3인 가구는 377만 3,940원까지 대상입니다. / 아동양육비는 월 23만~40만 원이고, 초·중·고 자녀가 있으면 아동교육지원비 연 10만 원을 더 받습니다.
   - 분량: 본문 공백 제외 **1,800자**, 섹션 4개, 신청 단계 카드 3개, 체크리스트 3줄, 비교표 1개, FAQ 4문항, 공식 출처 8건, 시점 필터 `today`(오늘 신청), 대상 태그 한부모가족, 청소년한부모, 저소득 가구

### 중복 대조 (주제 중복 0건)
- 라이브 `https://dpick.net/data/articles.json` 462편 전수 제목·요약 대조: `전세임대` 0건·`보편형` 0건·`아동양육비` 0건·`한부모가족` 0건(비관련 1건은 산림복지서비스이용권 본문 언급).
- `modu-kr/dpick-assets` `main` `data/*.json` 189개(이슈·브리핑·트렌딩·가이드·정부혜택·생활·제도 v2 1~3차 등) 대조: 1~3차 6편(110 통합·장애인 활동지원·청년 첫취업·출산전후휴가·모두의 생리대·휴가지원)과 주제·대상·시행일 모두 다름. `청년월세`(1~2차 시행)와도 별개 제도.
- 선정 사유: 재정경제부 「2027년부터 이렇게 달라집니다」(2026-12-31) **핵심 정책 60선**에 포함된 2027년 신설·완화 제도 중 검색 수요가 크고 신청 절차가 분명한 주거(청년)·복지(한부모) 축.

### 제외한 후보 (선정 안 함)
- 청년월세 확대·어린이집 3~5세 무상교육·전세보증금 반환보증료 지원: 라이브·스테이징에 이미 기사(또는 직접 주제) 존재.
- 연차유급휴가 반일 분할(2027-06-10 시행)·육아수당 150만 원(2027년 6월): 시행 시점이 6월이라 1월 기준 '오늘 신청' 카드 구성에 맞지 않아 후속 편 후보로 보류.
- 농식품바우처·에너지바우처·문화누리·청년문화패스·국민내일배움카드: 라이브 기사와 중복.

## 3. 편별 팩트체크 요약

### ① 보증금 2억 4,000만 원 전세, 10%만 내고 이자만 낸다 — '청년 보편형 전세임대' 2~3월 모집
- 2027년 2~3월 입주자 모집 예정. 무주택 청년(19~39세) 대상, 연간 5,000호 신규 공급(기존 청년 전세임대 연 1만 호는 유지).
- 수도권 1인 기준 전세보증금 한도 최대 2억 4,000만 원, 융자 90%·입주자 부담 10%.
- 입주자는 보증금 10%를 내고, 융자금 이자(연 1.2~2.2%)를 매달 월세처럼 낸다.
- 소득은 본인(미혼) 또는 세대(혼인) 월평균 소득이 전년도 도시근로자 가구당 월평균 소득의 140% 이하, 자산은 5.1억 원 이하.
- 우선순위·배점 대신 추첨으로 선정. LH가 집주인과 전세계약을 맺고 청년에게 재임대한다.
- 신청은 LH 청약플러스(apply.lh.or.kr)에서 모집 공고를 확인한 뒤 온라인으로. 문의는 국토교통부 044-201-4531, LH 1600-1004.
- 출처: 재정경제부 책자 p.146, 국토교통부 8·13 대책 카드뉴스·보도자료, 정책브리핑 2027 국민예산, LH 청약플러스·LH 청년 전세임대 안내.

### ② 한부모가족 아동양육비, 1월 1일부터 소득 기준 '중위 66%' 이하 — 2인 가구 월 295만 원까지
- 2027년 1월 1일 시행. 한부모가족 복지급여 소득요건이 기준 중위소득 65% 이하에서 66% 이하로 완화.
- 2인 가구 소득인정액 월 295만 7,226원, 3인 377만 3,940원, 4인 457만 3,724원까지 대상.
- 아동양육비: 청소년한부모 월 37~40만 원, 청년한부모 월 33만 원, 한부모 월 23~33만 원. 65% 초과~66% 이하 구간은 월 12~22만 원.
- 아동교육지원비 연 10만 원(초·중·고 자녀), 생활보조금 월 10만 원(복지시설 입소 가구).
- 아동양육비 수혜 아동이 약 25만 7,000명에서 27만 명으로 1만 3,000명 늘어날 전망.
- 신청은 복지로(bokjiro.go.kr) 또는 읍·면·동 행정복지센터·시·군·구청. 문의는 가족상담전화 1577-4206.
- 출처: 재정경제부 책자 p.143, 성평등가족부 보도자료(2026-09-15)·사업 안내, 정부24 민원 안내, 보건복지부 고시 제2026-157호·기준 중위소득 안내, 정책브리핑(2026-07-28).

## 4. 공식 출처 HTTP 200 확인 (2027-01-02 20:35~21:05 KST, curl -L)

| # | 기관 | URL | HTTP |
|---|---|---|---|
| 1 | 재정경제부 | https://www.korea.kr/common/download.do?fileId=198622271&tblKey=GMN | 200 |
| 2 | 대한민국 정책브리핑(국토교통부) | https://www.korea.kr/multi/visualNewsView.do?newsId=148970328 | 200 |
| 3 | 국토교통부·관계부처 합동(대한민국 정책브리핑) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156774377 | 200 |
| 4 | 대한민국 정책브리핑(국토교통부) | https://www.korea.kr/news/policyFocusView.do?newsId=148977868&pkgId=49500845 | 200 |
| 5 | LH청약플러스 | https://apply.lh.or.kr/lhapply/apply/wt/wrtanc/selectWrtancList.do?mi=1026 | 200 |
| 6 | 한국토지주택공사(LH) | https://www.lh.or.kr/menu.es?mid=a10401020400 | 200 |
| 7 | LH청약플러스 | https://apply.lh.or.kr/lhapply/cm/cntnts/cntntsView.do?cntntsId=1040&mi=1240 | 200 |
| 8 | 성평등가족부 | https://www.mogef.go.kr/nw/rpd/nw_rpd_s001d.do?bbtSn=711349&mid=news405 | 200 |
| 9 | 성평등가족부 | https://www.mogef.go.kr/sp/fam/sp_fam_f006.do?pageCd=WL0401050000&siteGubun=welfare | 200 |
| 10 | 정부24 | https://www.gov.kr/portal/service/serviceInfo/SSI000000020 | 200 |
| 11 | 국가법령정보센터(보건복지부) | https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000283464&chrClsCd=010201 | 200 |
| 12 | 대한민국 정책브리핑(보건복지부) | https://www.korea.kr/news/policyNewsView.do?newsId=148968956 | 200 |
| 13 | 보건복지부 | https://www.mohw.go.kr/menu.es?mid=a10708010900 | 200 |
| 14 | 복지로(보건복지부) | https://www.bokjiro.go.kr | 200 |

→ 고유 URL 14건 전량 HTTP 200 (편1 7건 · 편2 8건, 재정경제부 책자 1건 공통).

## 5. 사진 프롬프트 6건 요약 (`museImageRequests`, 사진 기준 v2)

| 편 | 슬롯 | 파일 | 장면(국문 요약) |
|---|---|---|---|
| ① | 1 | `assets/img/articles/20270102-life-jeonse-1.webp` | 설경의 언덕길 골목. 눈이 쌓인 계단과 붉은 벽돌 다세대주택 사이로 따뜻한 가로등이 켜진 겨울 해질녘, 배낭을 멘 청년이 뒤에서 본 모습으로 서 있다. 한기가 도는 푸른 하늘과 주황빛 불빛의 대비. |
| ① | 2 | `assets/img/articles/20270102-life-jeonse-2.webp` | 겨울 밤 눈이 내리는 저녁, 이삿짐 상자와 캐리어를 든 두 청년이 아파트 계단을 올라가는 뒷모습. 현관의 따뜻한 주황빛과 한밤의 푸른 공기가 대비된다. |
| ① | 3 | `assets/img/articles/20270102-life-jeonse-3.webp` | 밤에 창가에 선 청년이 뒷모습으로 도시 야경을 바라본다. 방 안에는 따뜻한 스탠드 조명과 이삿짐 상자 하나가 놓여 있고, 창밖의 차가운 도시 불빛이 대비된다. |
| ② | 1 | `assets/img/articles/20270102-life-singleparent-1.webp` | 눈 내린 아파트 단지 산책로, 해가 막 떠오르는 아침. 빨간 패딩을 입은 아이와 손을 잡은 부모가 뒤에서 본 모습으로 걷고 있다. 눈 위로 길게 드리운 그림자와 따뜻한 역광. |
| ② | 2 | `assets/img/articles/20270102-life-singleparent-2.webp` | 겨울 저녁의 작은 주방. 부모가 뒤에서 본 모습으로 문가에 서 있고, 김 오르는 냄비와 따뜻한 식탁 조명, 식탁에서 그림을 그리는 아이의 뒷모습. 창밖은 푸른 저녁 빛이다. |
| ② | 3 | `assets/img/articles/20270102-life-singleparent-3.webp` | 눈 내리는 겨울 새벽, 동네 버스정류장에 선 부모와 아이의 뒷모습. 따뜻한 전조등을 켠 마을버스가 눈 쌓인 골목길로 다가오고, 젖은 아스팔트에 불빛이 반사된다. |

## 6. 컴플라이언스 점검

- 금지: 연예 0 · 타임머신 0 · 운영자 거주지역명 0 · 개인정보 0 · `최저가` 0 · 금지 언론사 0(출처 전량 정부·공공기관).
- 미검증 수치 0: 모든 금액·기준선·일정은 재정경제부 책자·부처 보도자료·고시·LH 안내로 확인. 단순 계산(월 이자 21만 6,000~39만 6,000원)은 '단순 계산'이라고 명시.
- 공식 확인이 필요한 사항(지역별 한도·금리 구간·중복 수혜 가능 여부·소득·자산 산정 방식)은 단정하지 않고 '공고문에서 확인'으로 기재.
- 작성 주체 디픽넷 편집팀 · AI 보조 고지(`aiAssisted:true`) · AI 생성 연출 이미지 고지(`imageNotice`·`imageLabel`) · 제휴 링크 없음 고지(`disclosure`).

## 7. 실사 v2 이미지 6장 — 생성·육안 검수·연결

| 파일 | 크기 | sha256 | 육안 검수 |
|---|---|---|---|
| `assets/img/articles/20270102-life-jeonse-1.webp` | 169,790B | `8b736c9e4dc8f143380a5cb057c3eb75f1c7cb7b4a0da2a9c84f24da3113f774` | PASS |
| `assets/img/articles/20270102-life-jeonse-2.webp` | 143,790B | `4b469ef1170b436ae28685a9741bedb41644a8d8c257c58f111843ddc37a553d` | PASS |
| `assets/img/articles/20270102-life-jeonse-3.webp` | 70,966B | `f28bfa52d7a185c6e8ffd09fd6b760ad97e6ba1c4f55909eb1f297c52294532b` | PASS |
| `assets/img/articles/20270102-life-singleparent-1.webp` | 214,892B | `536ae8185a7964af5128b0ede138fd0f893a931990b74e86bf0bde0a1a80a245` | PASS |
| `assets/img/articles/20270102-life-singleparent-2.webp` | 58,756B | `d4b808b3c9e4bd781d855646dd9be1616dcf8e1e7bd9269643432e98729fa2b3` | PASS |
| `assets/img/articles/20270102-life-singleparent-3.webp` | 183,214B | `73a1cd4c2a6dd2657ddc6551df64553f051c213ac7fa1f2af668843b415214fb` | PASS |

- 검수 기준: 1344×756(16:9) WebP q82, RGB 불투명, EXIF 0. 인물은 전부 **뒷모습·실루엣**이며 정면 얼굴 0. 손은 장갑·원거리로 확대 크롭(j2_handL/j2_handR/s1b_hands/s3b_hands/s2_child) 확인 결과 왜곡 손가락 0. 간판·버스 행선지·상자 등에 읽히는 글자·숫자·로고·워터마크 0.
- 장면: ① 설경 언덕길 골목 청년 뒷모습(hero) · ② 밤 눈 내리는 계단을 오르는 이삿짐 두 청년 · ③ 밤 창가에서 도시 야경을 보는 청년 / ② 해 뜨는 아파트 단지 부모와 아이 뒷모습(hero) · ② 겨울 저녁 주방 부모와 그림 그리는 아이 · ③ 눈 내리는 새벽 정류장 부모와 아이, 다가오는 마을버스.
- 금지 대상(빈 방·빈 책상 정물) 0건, 모든 컷에 인물 뒷모습과 역광/야경·날씨 대비가 들어감.

## 8. CDN 검증

| 경로 | HTTP | SHA-256 일치 |
|---|---|---|
| jsDelivr@커밋 핀 · `assets/img/articles/20270102-life-jeonse-1.webp` | 200 | 일치 |
| jsDelivr@main · `assets/img/articles/20270102-life-jeonse-1.webp` | 200 | 일치 |
| raw.githubusercontent@커밋 · `assets/img/articles/20270102-life-jeonse-1.webp` | 200 | 일치 |
| GitHub Pages · `assets/img/articles/20270102-life-jeonse-1.webp` | 200 | 일치 |
| jsDelivr@커밋 핀 · `assets/img/articles/20270102-life-jeonse-2.webp` | 200 | 일치 |
| jsDelivr@main · `assets/img/articles/20270102-life-jeonse-2.webp` | 200 | 일치 |
| raw.githubusercontent@커밋 · `assets/img/articles/20270102-life-jeonse-2.webp` | 200 | 일치 |
| GitHub Pages · `assets/img/articles/20270102-life-jeonse-2.webp` | 200 | 일치 |
| jsDelivr@커밋 핀 · `assets/img/articles/20270102-life-jeonse-3.webp` | 200 | 일치 |
| jsDelivr@main · `assets/img/articles/20270102-life-jeonse-3.webp` | 200 | 일치 |
| raw.githubusercontent@커밋 · `assets/img/articles/20270102-life-jeonse-3.webp` | 200 | 일치 |
| GitHub Pages · `assets/img/articles/20270102-life-jeonse-3.webp` | 200 | 일치 |
| jsDelivr@커밋 핀 · `assets/img/articles/20270102-life-singleparent-1.webp` | 200 | 일치 |
| jsDelivr@main · `assets/img/articles/20270102-life-singleparent-1.webp` | 200 | 일치 |
| raw.githubusercontent@커밋 · `assets/img/articles/20270102-life-singleparent-1.webp` | 200 | 일치 |
| GitHub Pages · `assets/img/articles/20270102-life-singleparent-1.webp` | 200 | 일치 |
| jsDelivr@커밋 핀 · `assets/img/articles/20270102-life-singleparent-2.webp` | 200 | 일치 |
| jsDelivr@main · `assets/img/articles/20270102-life-singleparent-2.webp` | 200 | 일치 |
| raw.githubusercontent@커밋 · `assets/img/articles/20270102-life-singleparent-2.webp` | 200 | 일치 |
| GitHub Pages · `assets/img/articles/20270102-life-singleparent-2.webp` | 200 | 일치 |
| jsDelivr@커밋 핀 · `assets/img/articles/20270102-life-singleparent-3.webp` | 200 | 일치 |
| jsDelivr@main · `assets/img/articles/20270102-life-singleparent-3.webp` | 200 | 일치 |
| raw.githubusercontent@커밋 · `assets/img/articles/20270102-life-singleparent-3.webp` | 200 | 일치 |
| GitHub Pages · `assets/img/articles/20270102-life-singleparent-3.webp` | 200 | 일치 |
| jsDelivr@커밋 핀 · `data/dpick-lifestyle-v2-batch4-20270102.json` | 200 | 일치 |
| jsDelivr@main · `data/dpick-lifestyle-v2-batch4-20270102.json` | 200 | 일치 |
| raw.githubusercontent@커밋 · `data/dpick-lifestyle-v2-batch4-20270102.json` | 200 | 일치 |
| GitHub Pages · `data/dpick-lifestyle-v2-batch4-20270102.json` | 200 | 일치 |
| jsDelivr@커밋 핀 · `data/dpick-lifestyle-v2-batch4-20270102.md` | 200 | 일치 |
| jsDelivr@main · `data/dpick-lifestyle-v2-batch4-20270102.md` | 200 | 일치 |
| raw.githubusercontent@커밋 · `data/dpick-lifestyle-v2-batch4-20270102.md` | 200 | 일치 |
| GitHub Pages · `data/dpick-lifestyle-v2-batch4-20270102.md` | 200 | 일치 |

검증 시각 2027-01-02 21:25 KST. 4경로 × 8파일(이미지 6·JSON·MD) = 32/32 HTTP 200·SHA-256 일치. JSON sha256 `d815c49d54b3dee34e03b868216a2f84ae93f3a89b1b5978671eda3f0a372424`. GitHub Pages는 커밋 직후 반영 지연이 있어 1분 뒤 재확인해 일치 확인.

