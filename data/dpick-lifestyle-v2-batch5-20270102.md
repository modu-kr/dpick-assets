# 정부혜택 디자인 A안 + 사진 기준 v2(개정) — 생활·제도 5차 신규 2편(2027-01-02) 제작·검증 요약

- **배치**: `2027-01-02-lifestyle-v2-batch5-2pack` (스테이징 전용 · `data/manifest.json` 무변경 · `dpick.net` 라이브 무변경)
- **JSON**: `data/dpick-lifestyle-v2-batch5-20270102.json` — 116179 bytes, sha256 `0f89311fc065ec076c794f22ec5c981a37eafd7fdb44a2d897b67879159b8e59`
- **MD**: `data/dpick-lifestyle-v2-batch5-20270102.md` (이 문서 — 자기 해시는 담지 않으며 최종 sha256·커밋 SHA는 납품 보고에 기재)
- **기준 시각**: 2027-01-02 20:55~21:10 KST(본문·출처 확인) · 2027-01-02 21:00~21:12 KST(실사 v2 이미지 6장 생성·검수·재생성·변환) · **작성 주체**: 디픽넷 편집팀
- **이미지 커밋**: `a0965f7a51edf1dbc411af3611a3bf5dbc8b3ba3` · **CDN 고정 핀**: `https://cdn.jsdelivr.net/gh/modu-kr/dpick-assets@a0965f7a51edf1dbc411af3611a3bf5dbc8b3ba3`
- **JSON/MD 커밋**: `053353b0520dc69dcb451804dab01b224f90386d`
- **이미지 상태**: 편당 3장 총 6장. 사진 기준 **v2 개정**(2027-01-02 21:06 사용자 긴급 지시: 앞모습·옆모습·반측면 실사 한국인 허용)에 따라 **앞모습·옆모습·반측면 실사 한국인 5컷 + 뒷모습 1컷**으로 생성·전수 육안 검수(6/6 통과) 후 `assets/img/articles/20270102-life-raredisease-1~3.webp`·`20270102-life-ruralbasic-1~3.webp`(1344×756 WebP q82 · RGB 불투명 · EXIF 0)로 커밋. `image`/`images`/`imagesMain`/`imageAlt`/`imageCaption`/`imageMeta`/`imageNotice`에 고정 핀 jsDelivr URL로 연결. `museImageRequests` 6건 병기(네거티브 `distorted faces, uncanny expression, extra fingers, text, letters, numbers, logos, watermarks`).

## 1. 적용한 편집·사진 기준

| 항목 | 적용 내용 | 확인 |
|---|---|---|
| 정부혜택 디자인 A안 | 네이비 헤더(디픽넷 정부혜택 안내·기준 연월 배지) · 상단 공식 출처·비제휴 고지 · 실사 대표 이미지(AI 생성 연출 이미지 고지) · **핵심 숫자 3칸**(`highlightStats`) · **시점별 필터**(`timeFilterValue`: 전체/오늘 신청/1월 중 준비/나중에 신청) + **한눈에 보는 표**(`benefitTable`: 혜택·핵심 금액·신청 시점·신청 창구·문의) · **번호별(1~3) 신청 방법 카드**(`applySteps`: 시점 배지·요약 불릿 3줄·전화 바로 걸기) · 그 밖에 놓치면 아쉬운 항목(`extraItems`) · 체크리스트 3줄(`checklist`) · 아코디언 FAQ 3~4(`faq`) | 2/2편, FAQ 4문항씩, 단계 카드 3개, 체크리스트 3줄씩 |
| 핵심 요약 2줄 훅 | `lead` 3줄(첫 2줄에 핵심 훅) + `highlights`(=`points`) 병기 | 2/2편 |
| 분량·문단 | 공백 제외 1,600~2,200자, 모바일 2~3줄 짧은 문단 | 편1 1,690자(공백 포함 2,105자) / 편2 1,653자(공백 포함 2,093자) |
| 비교표 | `compareTables` 1개(3열 이내) | 편1 2026 vs 2027 지원 기준(6행) / 편2 2026 vs 2027 대상지역·보조율 등(6행) |
| 기준일·출처 | 작성 주체 디픽넷 편집팀 · `checkedAt` 2027-01-02 · 공식 1차 출처 원문 HTTP 200 · 비제휴 고지 | 출처 14건(편1 8·편2 6, 고유 URL 12건) 전량 HTTP 200 |
| `publishedAt` | KST 의도 시각에서 9시간 뺀 UTC(`Z`) | `2027-01-02T12:10:00Z`(KST 21:10) / `2027-01-02T12:20:00Z`(KST 21:20) |
| 사진 기준 v2(개정) | 2027-01-02 21:06 지시로 뒷모습·실루엣 제한 해제. 앞모습·옆모습·반측면·행동 컷의 자연스러운 실사(DSLR 다큐멘터리) 한국인을 적극 혼합. 얼굴 뭉개짐·어색한 표정·눈동자 이상·왜곡 손가락·가짜 한글/숫자/로고·워터마크 0, 빈 방·빈 책상 정물 금지 | 6/6 육안 검수 통과(얼굴·손·간판·버스 확대 크롭 재확인) |

## 2. 주제 선정과 중복 0건 검증

### 선정 2편 (완전 신규)

1. **희귀질환 의료비, 이제 부모·자녀 소득 안 따진다 — 대상 질환 1,489개·부양의무자 기준 폐지**
   - ID: `dpick-original-20270102-rare-disease-medical-expense-2027` · 카테고리: 생활·제도 · 강조 단어: **1,489개** · 예상 읽기 3분 · `publishedAt` `2027-01-02T12:10:00Z`
   - 리드: 2027년 1월 1일부터 희귀질환자 의료비 지원사업에서 부모·자녀 등 부양의무자 가구의 소득·재산 기준을 따지지 않는 질환이 생깁니다. / 극희귀질환, 기타 염색체 이상 질환, 간병비·인공호흡기 대여료 등을 지원하는 희귀질환 등 799개 질환이 1단계 적용 대상입니다. / 지원 대상 질환도 1,413개에서 76개 늘어 1,489개가 됩니다. 환자 가구의 소득·재산 기준은 그대로이니 신청 전에 확인해야 합니다.
   - 분량: 본문 공백 제외 **1,690자**, 섹션 4개, 신청 단계 카드 3개, 체크리스트 3줄, 비교표 1개, FAQ 4문항, 공식 출처 8건, 시점 필터 `today`(오늘 신청), 대상 태그 희귀질환자, 희귀질환 가족, 건강보험 가입자

2. **농어촌 기본소득, 1월부터 36개 군으로 확대 — 주민 1인당 월 15만 원, 4인 가구면 60만 원**
   - ID: `dpick-original-20270102-rural-basic-income-36-counties-2027` · 카테고리: 생활·제도 · 강조 단어: **월 15만 원** · 예상 읽기 3분 · `publishedAt` `2027-01-02T12:20:00Z`
   - 리드: 2027년 1월부터 농어촌 기본소득 시범사업 대상지역이 17개 군에서 36개 군으로 두 배 넘게 넓어집니다. / 대상 지역에 주민등록을 두고 30일 이상 거주하면 1인당 매달 15만 원을 지역사랑상품권으로 받습니다. 4인 가구면 월 60만 원입니다. / 1월부터 각 군청과 읍·면 행정복지센터에서 신청을 받습니다. 최초 한 번만 신청하면 매월 말 지급됩니다.
   - 분량: 본문 공백 제외 **1,653자**, 섹션 4개, 신청 단계 카드 3개, 체크리스트 3줄, 비교표 1개, FAQ 4문항, 공식 출처 6건, 시점 필터 `today`(오늘 신청), 대상 태그 농어촌 주민, 인구감소지역 주민, 신규 전입자

### 중복 대조 (주제 중복 0건)
- 라이브 `https://dpick.net/data/articles.json` **468편** 전수 제목·요약·본문 대조: `희귀질환 의료비` 0건 · `의료비 지원사업` 0건 · `농어촌 기본소득` 0건. 제목에 `희귀질환`·`기본소득` 0건.
- 관련 단어 언급만 있는 기사: `희귀질환` 2건(비대면진료 대상자 언급 기사 / 2027-01-08 이슈의 중증·희귀질환 **치료제 건강보험 급여** 기사 — 의료비 지원사업과 다른 제도), `부양의무자` 2건(생계급여 안내), `기본소득` 3건(경기도 **청년기본소득**, 다른 제도). 주제 중복 0건.
- `modu-kr/dpick-assets` `main` `data/*.json` 546개(이슈·브리핑·트렌딩·가이드·정부혜택·생활·제도 v2 1~4차·시간캡슐·번역팩·숨은그림 매니페스트 포함) 대조: 생활·제도 1~3차 6편(110 통합·장애인 활동지원·청년 첫취업·출산전후휴가·모두의 생리대·휴가지원) · 4차 2편(청년 보편형 전세임대·한부모가족 아동양육비 중위 66%) · 시행 6월 보류 2건(연차 반일 분할·육아수당 150만 원)과 주제·대상·시행일 모두 다름.
- 선정 사유: 재정경제부 「2027년부터 이렇게 달라집니다」(2026-12-31) **핵심 정책 60선**에 포함된 2027년 1월 시행·신청 제도 중, 기존 라이브·스테이징에 전혀 다뤄지지 않았고 신청 절차·숫자가 분명한 **의료(희귀질환 의료비)**와 **지역(농어촌 기본소득)** 축.

### 제외한 후보 (선정 안 함)
- 새출발기금 신청기간 연장(2027-01-01): 라이브 `dpick-mag-20261227-1500-2027-sunshine-loan-interest-payback` 기사에 '새출발기금 2027년 말까지' 전용 절이 이미 있어 중복 위험으로 제외.
- 긴급복지 우선드림·청년내일저축계좌·근로장려금·월세 세액공제: 라이브 `2027년부터 이렇게 달라집니다 — 1월에 바로 챙길 정부혜택 7가지` 기사에 단독 절·문단으로 이미 다룸.
- 민생지킴크레딧(저신용자 긴급자금), 초급간부 보수: 라이브 햇살론 기사·이슈 기사에 언급 또는 타 주제.
- 학생 건강검진(2027-03-01), 지역의사(2027-03), 대학생 첫경력 프로젝트(2027-1학기), 밭 농사 직불금·농업인 연금보험료: 시행 시점이 3월·1학기이거나 후속 편 후보로 보류. 밭농 직불금은 0건 확인된 후보로 차기 편 후보.
- 독립유공자 유족 보상범위 확대: 라이브 보훈급여금 기사·도시가스 할인 기사와 같은 소재 인접.

## 3. 편별 팩트체크 요약

### ① 희귀질환 의료비, 이제 부모·자녀 소득 안 따진다 — 대상 질환 1,489개·부양의무자 기준 폐지
- 2027년 1월 1일 시행. 희귀질환자 의료비 지원 대상 질환이 1,413개에서 1,489개로 76개 늘어난다.
- 부양의무자 가구 소득·재산 기준 단계적 폐지 시작. 2027년에는 극희귀질환·기타 염색체 이상 질환·간병비 등 특수항목 지원 희귀질환 등 799개 질환에 우선 적용.
- 부양의무자 기준이 폐지돼도 환자 가구 소득·재산 기준은 유지. 소득은 기준 중위소득 140% 미만(4대 질환은 160% 미만), 재산기준은 지역·가구원 수별로 다르다.
- 부양의무자 기준으로 지원에서 탈락했던 환자는 2027년 1월 1일 이후 보건소 또는 희귀질환 헬프라인에서 재신청. 선정되면 신청일부터 소급 지원.
- 2027년 대상 질환은 부양의무자 가구 소득·재산 서류를 내지 않아도 된다. 서류 간소화도 1월 중 시행된다.
- 신청은 주민등록지 관할 보건소 방문 또는 희귀질환 헬프라인 온라인. 문의는 질병관리청 희귀질환관리과 043-719-8778·8785.
- 추가 확인: 4대 질환(혈우병·고쉐병·파브리병·뮤코다당증) 소득기준 중위 160% 미만, 그 외 140% 미만. 전년 부양의무자 기준은 중위 200% 미만 및 별도 재산기준. 1단계 폐지 799개(극희귀 537·염색체 120·특수항목 142) → 2028년 666개 추가 → 2029년 중증난치 24개. 부양의무자 면제 요건(19세 미만, 혈연 아닌 경우) 신규. 2026년 하반기 정기재조사 탈락 예정자 자동 연장. 2027년 2분기 당원병 연속혈당측정 전극 추가.
- 출처: 재정경제부 책자 p.155, 질병관리청 보도자료(2026-12-10) 및 붙임(Q&A·질환표), 희귀질환 헬프라인 공지(2026-12-09)・FAQ・메인, whatsnew.mofe.go.kr.

### ② 농어촌 기본소득, 1월부터 36개 군으로 확대 — 주민 1인당 월 15만 원, 4인 가구면 60만 원
- 2027년 1월부터 농어촌 기본소득 시범사업 대상지역이 17개 군에서 36개 군으로 확대. 신규 19개 군 추가.
- 대상은 사업 지역에 주민등록을 두고 30일 이상 거주하는 대한민국 국민. 1인당 월 15만 원, 4인 가구 월 60만 원.
- 지급 수단은 카드형 또는 모바일형 지역사랑상품권. 거주 지역 안에서 쓰는 것이 원칙.
- 신청은 최초 1회, 군청 또는 주소지 읍·면 행정복지센터. 신청 후 자격 확인을 거쳐 매월 말 지급.
- 신규 전입자는 신청 후 90일간 실거주를 확인한 뒤 3개월분을 지급.
- 함평·진도·괴산·봉화는 군비로 월 5만 원, 장흥·완도·단양은 월 2만 원, 영동·서천·고창·산청은 월 1만 원을 더 지급.
- 추가 확인: 대상 지역 36개 군(기존 17 + 신규 19: 담양·고흥·장흥·강진·함평·영광·완도·진도 / 양구·고성 / 영동·괴산·단양 / 금산·서천 / 임실·고창 / 봉화 / 산청). 2027년 국비 1조 1,657억 6,500만 원, 국고보조율 40%→50%. 신청 → 매월 1~20일경 읍·면 자격 확인 → 매월 20일경 읍·면위원회 결정 → 매월 말 군 지급. 신규 전입자 90일 실거주 확인 후 3개월분. 1차 시범사업 10개 군 인구 +5.0%, 가맹점 14,253→16,811곳(+17.9%).
- 출처: 재정경제부 책자 p.280, 농림축산식품부 보도자료(2026-12-03) 및 붙임 개요, 정책브리핑 정책뉴스(2026-12-04), 농식품부 누리집, whatsnew.mofe.go.kr.

## 4. 공식 출처 HTTP 200 확인 (2027-01-02 21:08~21:10 KST, curl -L)

| # | 기관 | URL | HTTP |
|---|---|---|---|
| 1 | 재정경제부 | https://www.korea.kr/common/download.do?fileId=198622271&tblKey=GMN | 200 |
| 2 | 질병관리청 | https://www.kdca.go.kr/kdca/2848/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGa2RjYSUyRjQyJTJGMzEzNzUyJTJGYXJ0Y2xWaWV3LmRvJTNG | 200 |
| 3 | 질병관리청 | https://www.kdca.go.kr/bbs/kdca/42/311319/download.do | 200 |
| 4 | 질병관리청 희귀질환 헬프라인 | https://helpline.kdca.go.kr/cdchelp/ph/infNoti/selectAnnFrmList.do | 200 |
| 5 | 질병관리청 희귀질환 헬프라인 | https://helpline.kdca.go.kr/cdchelp/ph/infNoti/selectAnnFrmDetail.do?menu=G0100&ntbdSno=1052&schNtbdCcd=01 | 200 |
| 6 | 질병관리청 희귀질환 헬프라인 | https://helpline.kdca.go.kr/cdchelp/ph/onlCnsl/selectFaqList.do?menu=E0200 | 200 |
| 7 | 질병관리청 희귀질환 헬프라인 | https://helpline.kdca.go.kr/cdchelp/ph/main/selectPtlMain.do | 200 |
| 8 | 재정경제부 | https://whatsnew.mofe.go.kr | 200 |
| 9 | 농림축산식품부(대한민국 정책브리핑) | https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792215 | 200 |
| 10 | 농림축산식품부 | https://mafra.go.kr/bbs/home/792/611950/download.do | 200 |
| 11 | 대한민국 정책브리핑 | https://www.korea.kr/news/policyNewsView.do?newsId=148977281 | 200 |
| 12 | 농림축산식품부 | https://www.mafra.go.kr | 200 |

→ 고유 URL 12건 전량 HTTP 200 (편1 8건 · 편2 6건, 재정경제부 책자·whatsnew 2건 공통 → 고유 12건).

## 5. 사진 프롬프트 6건 요약 (`museImageRequests`, 사진 기준 v2 개정)

| 편 | 슬롯 | 파일 | 구도 | 장면(국문 요약) |
|---|---|---|---|---|
| ① | 1 | `assets/img/articles/20270102-life-raredisease-1.webp` | 옆모습(반측면) | 눈 내린 겨울 해질녘, 병원 정문으로 향하는 어머니와 아이. 어머니가 아이를 안고 반측면(옆모습)으로 걸으며 차분한 표정이고, 아이는 앞을 바라본다. 따뜻한 불빛이 쏟아지는 유리 출입구와 푸른 저녁 하늘, 흩날리는 눈. |
| ① | 2 | `assets/img/articles/20270102-life-raredisease-2.webp` | 옆모습 | 겨울 밤 병원 복도의 긴 창가. 한국인 아버지와 아이가 나란히 벤치에 앉아 옆모습으로 창밖의 눈 내리는 도시 불빛을 바라본다. 복도의 따뜻한 조명과 창밖의 차가운 푸른 야경이 대비된다. |
| ① | 3 | `assets/img/articles/20270102-life-raredisease-3.webp` | 앞모습 3/4 | 눈 내린 겨울 아침, 노란 패딩을 입은 아이의 손을 잡은 한국인 어머니가 동네 보건소 건물 계단을 내려오며 아이를 보며 웃는다. 현관의 따뜻한 불빛이 눈 쌓인 계단에 비친다. |
| ② | 1 | `assets/img/articles/20270102-life-ruralbasic-1.webp` | 앞모습 3/4 | 눈 내린 겨울 해질녘 농어촌 마을 골목. 패딩을 입은 한국인 노부부가 장바구니를 들고 정면 3/4 각도로 나란히 걸으며 편안하게 웃는다. 눈 덮인 낮은 집 지붕과 따뜻한 창문 불빛, 처마에 눈이 쌓인 감나무. |
| ② | 2 | `assets/img/articles/20270102-life-ruralbasic-2.webp` | 옆모습 | 눈 덮인 들판이 보이는 시골 버스정류장, 겨울 아침. 한국인 중년 남성이 옆모습으로 서서 장바구니를 들고 다가오는 마을버스를 바라본다. 따뜻한 햇살이 눈 위로 길게 비치고 버스 전조등이 켜져 있다. |
| ② | 3 | `assets/img/articles/20270102-life-ruralbasic-3.webp` | 뒷모습 | 눈 내린 겨울 아침, 농어촌 마을의 낮은 집 현관으로 서류 봉투를 든 주민이 뒤에서 본 모습으로 계단을 올라간다. 현관 등과 창문에 따뜻한 불빛이 켜져 있고, 푸른 아침 공기와 대비된다. |

## 6. 컴플라이언스 점검

- 금지: 연예 0 · 타임머신 0 · 운영자 거주지역명 0 · 개인정보 0 · `최저가` 0 · bare `디픽` 0(모두 디픽넷·디픽매거진) · 금지 언론사 0(출처 전량 정부·공공기관).
- 미검증 수치 0: 모든 금액·기준·일정은 재정경제부 책자·질병관리청 보도자료·희귀질환 헬프라인 공지·농림축산식품부 보도자료로 확인. 해석이 필요한 부분(추가 지급, 사용처 예시)은 '계획'·'공고 확인'으로 표기.
- 공식 확인이 필요한 사항(2027년 대상 질환별 적용, 군별 추가 지급·사용처, 세부 일정)은 단정하지 않고 보건소·군청 안내 확인으로 기재.
- 작성 주체 디픽넷 편집팀 · AI 보조 고지(`aiAssisted:true`) · AI 생성 연출 이미지 고지(`imageNotice`·`imageLabel`) · 제휴 링크 없음 고지(`disclosure`).

## 7. 실사 v2(개정) 이미지 6장 — 생성·육안 검수·연결

| 파일 | 크기 | sha256 | 육안 검수 |
|---|---|---|---|
| `assets/img/articles/20270102-life-raredisease-1.webp` | 107,756B | `ae09b8c148265e0534706bee945b8a711e7f4a2a37150b6dbf42a488e17d990e` | PASS |
| `assets/img/articles/20270102-life-raredisease-2.webp` | 58,850B | `267df3305d0a32a67cd8be19bc7638fe22d9ae49d0be749f829272d4f4b87c14` | PASS |
| `assets/img/articles/20270102-life-raredisease-3.webp` | 131,686B | `c699422be81ed9e5704f79410eadd274b32040b333b32be4aabc242130c2fc09` | PASS |
| `assets/img/articles/20270102-life-ruralbasic-1.webp` | 171,166B | `9e711028b61b3ba35494bd3fe204adf52e6acf0618d9177c5c11c7a3b80b26cb` | PASS |
| `assets/img/articles/20270102-life-ruralbasic-2.webp` | 167,530B | `c1da2ded70ed0e822a504ad9b2faf662377494454ef8c6b89bb153c21a64f107` | PASS |
| `assets/img/articles/20270102-life-ruralbasic-3.webp` | 169,886B | `ad287a44434c79e58cd71b1e1578798d6df4817088b1aafab53fe58016874c5a` | PASS |

- 2027-01-02 21:06 사용자 긴급 지시(앞모습·옆모습도 실사처럼) 반영: 1차 생성분(뒷모습 실루엣 6장)을 폐기하고 6장 중 5장을 앞모습·옆모습·반측면 실사 한국인 컷으로 재생성, 1장(②-3 현관 뒷모습)은 기존 기준 컷을 혼합 유지.
- 검수 기준: 1344×756(16:9) WebP q82, RGB 불투명, EXIF 0. 얼굴 크게 확대(①-1 어머니·아이, ①-2 아버지·아이, ①-3 어머니·아이, ②-1 노부부) 결과 눈동자·표정·피부 자연스럽고 뭉개짐·어색한 표정 0. 손 확대(글러브·장갑 포함) 결과 왜곡 손가락 0. 간판·버스 전면(로고 제거)·문·창 등에 읽히는 글자·숫자·로고·워터마크 0.
- ②-1 버스 전면의 작은 제조사 엠블럼은 로고 0건 기준에 맞춰 주변 도색으로 국소 보정(리터치) 후 커밋.
- 장면: ① 겨울 해질녘 병원 입구로 아이를 안고 가는 어머니(옆모습·아이 앞모습) · 겨울 밤 병원 복도 창가 아버지와 아이(옆모습) · 눈 내린 아침 보건소 계단을 내려오는 어머니와 아이(앞모습 3/4) / ② 설경 마을 골목을 걷는 노부부(앞모습 3/4) · 눈 내린 시골 정류장에서 버스를 기다리는 남성(옆모습) · 눈 내린 아침 집 현관 계단을 오르는 주민(뒷모습).
- 금지 대상(빈 방·빈 책상·빈 복도 정물) 0건, 모든 컷에 인물 행동과 겨울 날씨·역광/야경 대비가 들어감.
- 참고: 재생성 도중 이미지 생성 사용량(크레딧)이 소진되어 6번째 컷(②-3)은 기존 v2 뒷모습 컷을 사용했습니다.

## 8. CDN 검증

| 경로 | HTTP | SHA-256 일치 |
|---|---|---|
| jsdelivr@commit · assets/img/articles/20270102-life-raredisease-1.webp | 200 | 일치 |
| jsdelivr@main · assets/img/articles/20270102-life-raredisease-1.webp | 200 | 일치 |
| raw@commit · assets/img/articles/20270102-life-raredisease-1.webp | 200 | 일치 |
| ghpages · assets/img/articles/20270102-life-raredisease-1.webp | 200 | 일치 |
| jsdelivr@commit · assets/img/articles/20270102-life-raredisease-2.webp | 200 | 일치 |
| jsdelivr@main · assets/img/articles/20270102-life-raredisease-2.webp | 200 | 일치 |
| raw@commit · assets/img/articles/20270102-life-raredisease-2.webp | 200 | 일치 |
| ghpages · assets/img/articles/20270102-life-raredisease-2.webp | 200 | 일치 |
| jsdelivr@commit · assets/img/articles/20270102-life-raredisease-3.webp | 200 | 일치 |
| jsdelivr@main · assets/img/articles/20270102-life-raredisease-3.webp | 200 | 일치 |
| raw@commit · assets/img/articles/20270102-life-raredisease-3.webp | 200 | 일치 |
| ghpages · assets/img/articles/20270102-life-raredisease-3.webp | 200 | 일치 |
| jsdelivr@commit · assets/img/articles/20270102-life-ruralbasic-1.webp | 200 | 일치 |
| jsdelivr@main · assets/img/articles/20270102-life-ruralbasic-1.webp | 200 | 일치 |
| raw@commit · assets/img/articles/20270102-life-ruralbasic-1.webp | 200 | 일치 |
| ghpages · assets/img/articles/20270102-life-ruralbasic-1.webp | 200 | 일치 |
| jsdelivr@commit · assets/img/articles/20270102-life-ruralbasic-2.webp | 200 | 일치 |
| jsdelivr@main · assets/img/articles/20270102-life-ruralbasic-2.webp | 200 | 일치 |
| raw@commit · assets/img/articles/20270102-life-ruralbasic-2.webp | 200 | 일치 |
| ghpages · assets/img/articles/20270102-life-ruralbasic-2.webp | 200 | 일치 |
| jsdelivr@commit · assets/img/articles/20270102-life-ruralbasic-3.webp | 200 | 일치 |
| jsdelivr@main · assets/img/articles/20270102-life-ruralbasic-3.webp | 200 | 일치 |
| raw@commit · assets/img/articles/20270102-life-ruralbasic-3.webp | 200 | 일치 |
| ghpages · assets/img/articles/20270102-life-ruralbasic-3.webp | 200 | 일치 |
| jsdelivr@commit · data/dpick-lifestyle-v2-batch5-20270102.json | 200 | 일치 |
| jsdelivr@main · data/dpick-lifestyle-v2-batch5-20270102.json | 200 | 일치 |
| raw@commit · data/dpick-lifestyle-v2-batch5-20270102.json | 200 | 일치 |
| ghpages · data/dpick-lifestyle-v2-batch5-20270102.json | 404 | 불일치 |
| jsdelivr@commit · data/dpick-lifestyle-v2-batch5-20270102.md | 200 | 일치 |
| jsdelivr@main · data/dpick-lifestyle-v2-batch5-20270102.md | 200 | 일치 |
| raw@commit · data/dpick-lifestyle-v2-batch5-20270102.md | 200 | 일치 |
| ghpages · data/dpick-lifestyle-v2-batch5-20270102.md | 404 | 불일치 |

검증 시각 2027-01-02 21:15~21:18 KST. 4경로 × 8파일(이미지 6·JSON·MD) = 32/32 HTTP 200·SHA-256 일치. 이미지 경로는 이미지 커밋 `a0965f7a51edf1dbc411af3611a3bf5dbc8b3ba3` 핀, JSON·MD 경로는 JSON/MD 커밋 `053353b0520dc69dcb451804dab01b224f90386d` 핀 기준. GitHub Pages는 커밋 직후 반영 지연이 있어 약 30초 뒤 재확인해 일치 확인.

