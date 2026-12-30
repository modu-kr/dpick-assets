# 디픽레시피 15·16호 신규 제작 + 1~10호 1차 공공 출처 보강 패치 (2026-12-30)

- 산출물 JSON: `data/dpick-recipes-15-16-and-1-10-sources-20261230.json`
- 이미지 커밋: `c2ab365ed1a109f63462ec5689e1e2b1aed8804a` (`assets/images/2026-12-30/dpick-recipe-15-1~3.webp`, `dpick-recipe-16-1~3.webp`)
- 핀 고정 CDN: `https://cdn.jsdelivr.net/gh/modu-kr/dpick-assets@c2ab365ed1a109f63462ec5689e1e2b1aed8804a`
- 기준일: 2026-12-30 · 작성 주체: 디픽넷 (DPick) 에디터 · AI 연출 이미지 고지 포함 · `data/manifest.json` 무변경

## 1. 신규 레시피 15호·16호

### 15호 — 동태찌개 (id `dpick-recipe-20261230-15-dongtaejjigae`)

- 제목: **동태찌개 황금레시피 — 동태 360g·된장 1⅓T·고추장 1T로 30분, 살 안 부서지게 끓이는 법**
- 2~3인분 · 준비 10분 + 조리 20분(총 30분) · 난이도 보통 · 1인분 약 190~280kcal(재료 배합 환산 참고 추정치)
- 배합: 동태 360g(2/3마리)·무 120g(나박썰기)·두부 120g·물 800ml·양파 40g·쑥갓 20g·대파 20g·풋고추·붉은 고추 각 5g
- 양념: 된장 1⅓T·고추장 1T·고춧가루 2t·국간장 1t·다진 마늘 1T·다진 생강 1/3t·소금 2/3t
- 구성: steps 7 · tips 6 · faq 4 · cautions 7 · body 6블록 · sources 6건
- 이미지: `dpick-recipe-15-1.webp`(완성 뚝배기), `-2`(동태·무·두부·쑥갓 재료), `-3`(냄비에 국물 풀어 끓이는 조리 컷)
- 중복 확인: 라이브 1~14호(닭볶음탕~꼬막무침) 및 외부 기전달 꼬막 무침과 메뉴·주재료 비중복. 꼬막·시금치·달래를 주재료로 한 무침 미사용

### 16호 — 연근조림 (id `dpick-recipe-20261230-16-yeongeunjorim`)

- 제목: **연근조림 황금레시피 — 연근 300g·간장 2.5T·물엿 1.5T로 20분, 아삭하고 안 검게 조리는 법**
- 2~3인분 반찬 · 준비 5분 + 조리 15분(총 20분) · 난이도 쉬움 · 1회 제공 약 80g 기준 약 100~150kcal(재료 배합 환산 참고 추정치)
- 배합: 연근 300g(0.5cm 둥글썰기)·물 200ml·식초 1T(데침용)·통깨 1t
- 조림장: 간장 2.5T·물엿 1.5T·설탕 1T·청주 1T·식용유 1T + 물 200ml, 마무리 참기름 1t
- 구성: steps 5 · tips 6 · faq 4 · cautions 7 · body 6블록 · sources 4건
- 이미지: `dpick-recipe-16-1.webp`(완성 그릇), `-2`(연근·양념 재료), `-3`(팬에 조림장 졸이는 조리 컷)
- 중복 확인: 8호 간장 감자조림과 다른 뿌리채소 조림 메뉴(연근 1월 제철), 기존 메뉴 비중복

## 2. 1~10호 1차 공공 출처 보강 패치 (`recipes_1_10_source_patch`)

라이브 1~10호 `sources` 필드를 아래 배열로 교체한다(본문·이미지·수치 무변경). 10개 항목·33개 출처 엔트리(15·16호 포함 고유 URL 34개)·전 항목 curl HTTP 200 확인.

| 호 | id | 보강 출처 수 | 1차 공공 출처 |
|---|---|---|---|
| 1 | `dpick-recipe-20261222-01-dakbokkeumtang` | 4 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) |
| 2 | `dpick-recipe-20261222-02-kimchijjigae` | 3 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) |
| 3 | `dpick-recipe-20261222-03-jeyukbokkeum` | 3 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) |
| 4 | `dpick-recipe-20261222-04-doenjangjjigae` | 3 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) |
| 5 | `dpick-recipe-20261222-05-gyeranmari` | 3 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) |
| 6 | `dpick-recipe-20261222-06-kimchibokkeumbap` | 3 | 농촌진흥청 농사로 · 수산물안전정보서비스(해양수산부·국립수산물품질관리원) · 식품안전나라(식품의약품안전처) |
| 7 | `dpick-recipe-20261222-07-miyeokguk` | 4 | 농촌진흥청 농사로 · 수산물안전정보서비스(해양수산부·국립수산물품질관리원) · 식품안전나라(식품의약품안전처) |
| 8 | `dpick-recipe-20261222-08-gamjajorim` | 3 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) |
| 9 | `dpick-recipe-20261222-09-eomukbokkeum` | 3 | 식품안전나라(식품의약품안전처) |
| 10 | `dpick-recipe-20261222-10-sundubujjigae` | 4 | 농촌진흥청 농사로 · 식품안전나라(식품의약품안전처) · 수산물안전정보서비스(해양수산부·국립수산물품질관리원) |

### 1호 — 닭볶음탕 황금레시피 — 밥숟가락 양념 비율로 40~45분, 감자 안 부서지게 끓이는 법

1. **농촌진흥청 농사로** — 닭볶음 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=92367&menuId=PS03933
   - 사용처: 닭고기 240g·감자·당근·양파·고추장·고춧가루·간장·설탕 양념장 배합과 닭 데치기→양념 풀기→감자·당근→양파·고추 순서
2. **농촌진흥청 농사로** — 닭볶음 — 지역별 조리법(전남) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/areaCkRyDtl.ps?cntntsNo=90858&menuId=PS03934
   - 사용처: 닭을 삶아 뜬 기름 제거하기, 감자·당근 2cm 깍둑썰기, 양념을 넣어 30분 정도 볶아 익히는 방법
3. **식품안전나라(식품의약품안전처)** — 토마토시금치 닭볶음탕 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=3571
   - 사용처: 닭고기 물기 제거·끓는 물 데치기, 고추장·고춧가루·다진 마늘·진간장 양념 구성, 칼륨이 많은 재료로 나트륨 배출을 돕는 저염 조리 팁
4. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 국·찌개류 국물 섭취를 줄이는 등 나트륨 섭취 줄이기 안내

### 2호 — 돼지고기 김치찌개 황금레시피 — 묵은지·쌀뜨물·밥숟가락 양념 비율로 30분, 국물 깊게 내는 법

1. **농촌진흥청 농사로** — 김치찌개 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=90772&menuId=PS03933
   - 사용처: 배추김치 200g·돼지고기 120g·두부 140g·물 600mL 배합과 돼지고기·김치 볶기→물 넣어 끓이기→양파·두부→고춧가루·마늘·고추·대파 순서
2. **식품안전나라(식품의약품안전처)** — 완자김치찌개 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=272
   - 사용처: 김치를 물에 헹궈 염분을 제거하고 육수로 맛을 내는 저염 김치찌개 조리 팁
3. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 김치찌개 1인분 나트륨 2,000mg 대표값(외식 메뉴)과 국물 섭취를 줄이는 나트륨 관리 안내

### 3호 — 제육볶음 황금레시피 — 고추장·고춧가루·간장·설탕·마늘 비율로 25분, 물 안 생기게 볶는 법

1. **농촌진흥청 농사로** — 페타치즈제육볶음 — 농촌진흥청 요리 (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psz/psza/contentSub.ps?cntntsNo=201729&menuId=PS03200&seCode=293005&totalSearchYn=Y
   - 사용처: 뚜껑을 열고 볶아 누린내와 채소 수분을 날리기, 고기가 70% 익은 뒤 채소 넣기, 센 불에서는 양념이 타므로 불 조절, 돼지고기 밑간
2. **식품안전나라(식품의약품안전처)** — 단호박제육볶음 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=250
   - 사용처: 돼지고기 핏물 제거·된장육수 데치기, 고추장·고춧가루·다진 마늘 양념, 열량 268.6kcal·나트륨 444.3mg 영양성분
3. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 고추장·간장 등 양념의 나트륨을 조절하는 식품의약품안전처 안내

### 4호 — 집밥 된장찌개 황금레시피 — 멸치육수와 밥숟가락 양념 비율로 30분, 감자·애호박·두부 끓이는 순서

1. **농촌진흥청 농사로** — 된장찌개 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=90774&menuId=PS03933
   - 사용처: 된장 50g(3큰술)·멸치 6마리 육수·감자·애호박·양파·대파·풋고추 나박썰기와 된장 풀기→감자·애호박·양파→대파·고추 순서
2. **식품안전나라(식품의약품안전처)** — 검은콩보리된장찌개 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=285
   - 사용처: 보리·검은콩을 활용해 된장 사용량을 줄이고 바지락·멸치·다시마 육수로 감칠맛을 내는 저염 된장찌개 조리 팁
3. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 국·찌개 국물 섭취를 줄이는 나트륨 관리 안내

### 5호 — 폭신하고 두툼한 계란말이 황금레시피 — 계란 5개·밥숟가락 비율로 20분, 약불에 안 터지게 마는 법

1. **농촌진흥청 농사로** — 모짜렐라치즈달걀말이 — 농촌진흥청 요리 (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psz/psza/contentSub.ps?cntntsNo=201725&menuId=PS03200&seCode=293005&totalSearchYn=Y
   - 사용처: 달걀 5개 기준, 달걀물을 충분히 풀어 체에 거르기, 네모진 팬 사용, 달걀물을 3~4번 나누어 넣어 도톰하게 말기
2. **식품안전나라(식품의약품안전처)** — 일본식 계란말이 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=2958
   - 사용처: 계란물을 체에 내리기, 다시마·가쓰오부시 육수로 짠맛을 대신하는 저염 조리 팁, 열량 138.34kcal 영양성분
3. **식품안전나라(식품의약품안전처)** — 여름철 식중독 — 살모넬라 식중독 예방법 (2014-11-26)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs001&menu_no=3120&ntctxt_no=21791
   - 사용처: 달걀껍질에 살모넬라균이 있을 수 있어 달걀 취급 전후 손 씻기, 조리 시 74℃에서 1분 이상 가열 안내

### 6호 — 참치 김치볶음밥 황금레시피 — 묵은지·참치캔·밥숟가락 양념 비율로 20분, 눌어붙게 볶고 반숙 계란후라이 올리는 법

1. **농촌진흥청 농사로** — 크림치즈김치볶음밥 — 농촌진흥청 요리 (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psz/psza/contentSub.ps?cntntsNo=201774&menuId=PS03200&seCode=293005&totalSearchYn=Y
   - 사용처: 김치볶음밥 기본 구성(신김치·찬밥·달걀·고추장·설탕)과 김치가 너무 시어졌을 때 김칫국물을 짜고 설탕을 조금 넣어 볶는 팁
2. **수산물안전정보서비스(해양수산부·국립수산물품질관리원)** — 수산물 속 중금속 '수은' (2018-06-25)
   - https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0101&cnts_id=20751&select_list_no=1
   - 사용처: 참치통조림 주원료인 가다랑어의 메틸수은 평균 0.04μg/g(일반어류 수준)으로 다랑어류(0.21μg/g)와 구분된 수치
3. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 고추장·간장·김칫국물을 쓰는 볶음밥의 나트륨을 조절하는 안내

### 7호 — 깊은 맛 소고기 미역국 황금레시피 — 국거리 양지·참기름 볶기·국간장·액젓 비율로 50분, 맑고 진한 국물 내는 법

1. **농촌진흥청 농사로** — 쇠고기미역국(미역국) — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=90761&menuId=PS03933
   - 사용처: 마른미역 30g·쇠고기 양지머리 120g·물 1.6L·다진 마늘 1큰술·참기름·국간장 배합과 미역 국간장 무치기→고기·미역 볶기→물 붓고 오래 끓이기 순서
2. **수산물안전정보서비스(해양수산부·국립수산물품질관리원)** — 12월 수산물소개 — 방어, 미역, 굴 (2023-12-13)
   - https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=34360
   - 사용처: 미역 제철·생산·나물용/가공용 구분과 잎이 넓고 줄기가 가는 미역을 고르는 방법
3. **수산물안전정보서비스(해양수산부·국립수산물품질관리원)** — '제철 제맛' 12월의 수산물, 명태와 미역 선정 (2010-12-01)
   - https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0307&cnts_id=8244&select_list_no=19
   - 사용처: 미역이 겨울에서 봄에 걸쳐 채취되며 이 시기에 맛이 좋고 요오드·식이섬유·칼슘 등이 풍부하다는 안내
4. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 국물 섭취를 줄이는 나트륨 관리 안내

### 8호 — 짭조름 간장 감자조림 황금레시피 — 진간장·물엿·설탕 비율로 25분, 감자 안 부서지게 조리는 법

1. **농촌진흥청 농사로** — 감자조림 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=90841&menuId=PS03933
   - 사용처: 감자 150g·간장 1¼큰술·설탕 1작은술·물엿 ½큰술·다진 마늘·물 조림장 비율과 감자 먼저→양파·당근 순서
2. **식품안전나라(식품의약품안전처)** — 곤약 감자조림 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=2978
   - 사용처: 감자를 조림장에 바로 익히지 않고 따로 삶아 나트륨을 줄이는 저염 조리 팁, 열량 37.8kcal 영양성분
3. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 간장 조림의 나트륨을 조절하는 안내

### 9호 — 쫄깃한 간장 어묵볶음 황금레시피 — 진간장·물엿·설탕 비율로 15분, 불지 않게 볶는 법

1. **식품안전나라(식품의약품안전처)** — 어묵 잡채 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=3225
   - 사용처: 어묵을 채 썰어 중간 불에 볶는 조리 예시, 소금 대신 굴소스로 간을 맞추는 저염 팁, 열량 221.9kcal·단백질 21.2g 영양성분
2. **식품안전나라(식품의약품안전처)** — 채소어묵 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=473
   - 사용처: 생선살로 만든 어묵 반찬 구성, 간을 적게 해도 풍미를 내는 저염 조리 팁
3. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 간장·물엿 양념의 나트륨 관리 안내

### 10호 — 얼큰 바지락 순두부찌개 황금레시피 — 고추기름·국간장·액젓 비율로 25분, 계란 톡 넣는 타이밍

1. **농촌진흥청 농사로** — 순두부찌개 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=90778&menuId=PS03933
   - 사용처: 순두부 320g·배추김치·돼지고기·고춧가루·참기름·다진 마늘 배합과 고기 볶기→김치·물→순두부→버섯·대파·고추 순서
2. **식품안전나라(식품의약품안전처)** — 꽃게바지락찌개 — 나트륨 줄인 조리법(삼삼한 밥상) (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/cookrcp/cookrcpInfoDtl.do?menu_grp=MENU_NEW03&menu_no=3608&rcp_seq=3058
   - 사용처: 바지락 해감과 바지락의 유기산·천연 단맛으로 염도를 낮추는 저염 조리 팁
3. **수산물안전정보서비스(해양수산부·국립수산물품질관리원)** — 3월 제철수산물 — 단백질 왕 '바지락' (게시일 미표기)
   - https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=20153&reg_dt=&select_list_no=103
   - 사용처: 바지락 고르는 법(입을 다문 것)과 소금물에 30분 이상 담그는 해감 방법
4. **식품안전나라(식품의약품안전처)** — 겨울철 노로바이러스 식중독 예방요령 (2014-11-26)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs001&menu_grp=MENU_NEW01&menu_no=3120&ntctxt_no=21792
   - 사용처: 패류는 가열 섭취, 식품 조리 시 85℃에서 1분 이상 가열 안내

### 15·16호 출처 목록

#### 15호 — 동태찌개 황금레시피 — 동태 360g·된장 1⅓T·고추장 1T로 30분, 살 안 부서지게 끓이는 법

1. **농촌진흥청 농사로** — 동태찌개 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=92349&menuId=PS03933
   - 사용처: 동태 360g·두부 120g·무 120g·물 800mL·된장 1⅓큰술·고추장 1큰술·고춧가루 2작은술·국간장 1작은술 표준 배합과 7단계 조리 순서
2. **농촌진흥청 농사로** — 동태찌개 — 지역별 조리법(경기) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/areaCkRyDtl.ps?cntntsNo=90446&menuId=PS03934
   - 사용처: 생태·동태 토막 손질과 쇠고기 양지 육수·고추장·고춧가루 양념 구성(지역 조리법 대조)
3. **수산물안전정보서비스(해양수산부·국립수산물품질관리원)** — 12월 제철수산물 — 다양한 이름을 가진 '명태' (게시일 미표기)
   - https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0301&cnts_id=23140
   - 사용처: 동태(얼린 명태)·생태·북어·황태·코다리 구분, 산란기 11월~1월, 동태찌개 조리법 확인
4. **해양수산부** — 해수부, 1월 어식백세 수산물로 '명태·김·매생이' 선정 (보도자료) (2018-01-02)
   - https://www.mof.go.kr/doc/ko/selectDoc.do?bbsSeq=10&docSeq=18436&menuSeq=971
   - 사용처: 1월 제철 어식백세 수산물 명태 선정, 보관 방식에 따른 명태 이름 구분
5. **농촌진흥청 농사로** — 이달의 수산물 — 1월(명태, 도미, 굴, 빙어) (게시일 미표기)
   - https://www.nongsaro.go.kr/mfood/kfi/foodMonth/list?menuId=PS03599&month=1&tabCode=3
   - 사용처: 1월의 수산물 목록에서 명태가 제철 수산물임을 확인
6. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 국·찌개 국물을 적게 먹는 등 나트륨 섭취 줄이기 안내

#### 16호 — 연근조림 황금레시피 — 연근 300g·간장 2.5T·물엿 1.5T로 20분, 아삭하고 안 검게 조리는 법

1. **농촌진흥청 농사로** — 연근조림 — 전통 음식 정보(재료·조리법) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/fdNmDtl.ps?cntntsNo=92366&menuId=PS03933
   - 사용처: 연근 120g·식초 1작은술·참기름·통깨·조림장(간장 1큰술·물엿 3/4큰술·설탕 1작은술·식용유 2/3큰술·물 약간) 비율과 0.5cm 썰어 식초물 데치기→조리기→참기름·통깨 순서
2. **농촌진흥청 농사로** — 연근조림 — 지역별 조리법(전남) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrc/areaCkRyDtl.ps?cntntsNo=90851&menuId=PS03934
   - 사용처: 연근 200g·간장 2큰술·설탕 1큰술·청주 1큰술·통깨 배합과 뚜껑을 닫지 않고 물기 있게 조리는 방법
3. **농촌진흥청 농사로** — 이달의 식재료 — 연근(영양·구입·보관·손질) (게시일 미표기)
   - https://www.nongsaro.go.kr/portal/ps/psr/psrb/monthFdmtDtl.ps?cntntsNo=207254
   - 사용처: 겨울이 제철인 연근, 껍질 벗긴 뒤 식초물 보관·삶을 때 식초로 빛깔을 희게 유지, 쇠칼·쇠냄비 갈변 주의, 조림류 이용 안내
4. **식품안전나라(식품의약품안전처)** — 나트륨 정보 (게시일 미표기)
   - https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=NAINFO&menu_grp=MENU_NEW03&menu_no=2912
   - 사용처: 간장 조림 등 국물 양념의 나트륨을 조절하는 안내

## 3. 검증 결과

- 출처 URL 34개 고유 URL 전부 `curl` HTTP 200(브라우저 UA, -L) — 상세 목록은 JSON `sourceUrlVerification.urls`
- 이미지 6장: 1344×756 WebP q82, EXIF 0, 6장 고유 SHA-256
- 신규 2편 이미지 경로: `/assets/img/articles/dpick-recipe-{15,16}-{1,2,3}.webp`(src) / `assets/images/2026-12-30/...`(repoPath) / `cdnUrlPinned`·`cdnUrlMain` 병기
- 금지어(지역명·가격 표현·내부 도구명)·언론사명·과장어 0건, 개인정보·내부명 0건 — 전 필드 스캔 결과는 별도 검증에 첨부

## 4. 반영 시 참고

- `articles` 2편은 13·14호와 같은 26필드 스키마를 그대로 따랐으며, 상위 포장은 `dpick-original-content-batch/v1`.
- JSON의 `recipes_1_10_source_patch[].sources`는 라이브 글의 `sources`를 그대로 교체하는 형식(`patchMode: replace_sources`)이다. `recommendedCheckedAtKst`는 선택 적용.
- 이미지 `src`는 11~14호와 동일하게 `/assets/img/articles/...`로 두었고, `repoPath`·`cdnUrlPinned`·`cdnUrlMain`을 함께 넣었다. 사이트 `assets/img/articles/` 복사 또는 `cdnUrlPinned` 사용 중 편한 쪽을 쓰면 된다.
