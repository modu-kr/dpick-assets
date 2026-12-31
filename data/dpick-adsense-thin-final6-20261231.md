# 디픽넷 애드센스 승인 모드 — 잔여 <1,000자 얇은 글 6편 최종 보강·격리안 (2026-12-31)

- **파일**: `data/dpick-adsense-thin-final6-20261231.json` (schema `dpick-patch/adsense-thin-final6-v1`, kind `adsense-thin-final6-20261231`), 이 문서
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · `updatedAt` `2026-12-31T08:31:39Z` · 기사 **447편** (조회 2026-12-31 19:30 KST)
- **검증 시각**: 2026-12-31 19:30 KST · URL **22/22 HTTP 200**
- **상태**: 스테이징 · **라이브 `articles.json`·`data/manifest.json` 무변경**. 보강 1편은 같은 id로 `afterArticle` 교체, 나머지 5편은 `noindex, follow` + sitemap·llms 제외 권고(본문 수정 없음).
- **앞선 배치와의 관계**: 선행 보강 4편(`20261221-06·08·09`, `20261230-trend-02`)과 batch11(`20261220-07`)이 이미 스테이징돼 있어 이 팩에서 제외했다(교집합 0).

## 한눈에 보기

| # | 기사 id | kind | 분야 | 현재 글자(공백 제외) | 판정 | 요약 |
|---|---|---|---|---|---|---|
| 1 | `dpick-issue-20261230-trend-08` | original | IT·가전 | 663 | **보강 완료안** | 663 → **1,605**자(공백 포함 2,053) · 비교표 2 · FAQ 4 · 체크리스트 3 · 출처 7 |
| 2 | `dpick-original-20261220-morning-brief` | briefing | - | 807 | noindex·아카이브 권고 | 12월 20일 일간 브리핑 스냅샷 · 시리즈 11편 중복 |
| 3 | `dpick-issue-20261222-09` | issue | 문화·트렌드 | 882 | noindex·아카이브 권고 | 한강 크리스마스 마켓 12-27 종료 |
| 4 | `dpick-issue-20261228-fun3-03` | original | 스포츠·배구 | 895 | noindex·아카이브 권고 | 황연주 은퇴식 12-31 18시 — 진행·종료 |
| 5 | `dpick-issue-20261222-10` | issue | 공연·라이프스타일 | 977 | noindex·아카이브 권고 | 호두까기인형 3개 무대·제야음악회·송년음악회 12-31 종료 확인 |
| 6 | `dpick-issue-20261228-08` | original | 경제·정책 | 981 | noindex·아카이브 권고 | 28~31일 주간 경제 달력 — 12-31 08시 물가 발표로 기간 종료 |

## 선정 기준

- 2026-12-31 19:00 KST 라이브 재감사에서 남은 **비쇼핑 <1,000자 얇은 글 6편 전수**다(전체 <1,000자 23편 = 12-20 쇼핑 특가 12편(noindex 유지) + 반영 대기 5편 + 이 6편).
- 판단 기준: 고유 정보·상시/현행성이 있으면 보강, 시의성 종료·중복·이벤트성 단신이면 무리하게 늘리지 않고 noindex 격리·아카이브를 권고한다.
- 반영 후(반영 대기 5편 + 이 팩) **색인 가능한 비쇼핑 <1,000자 얇은 글 0편**: 색인 가능 얇은 글 0 · articles.json에 남는 <1,000자 17편은 전부 noindex(12-20 쇼핑 12 + 이 팩 권고 5).

## 1) 보강 완료안 — `dpick-issue-20261230-trend-08`

- 제목: "1.2L 책상 위에서 2,000억 파라미터 AI"…에이서 베리톤 RA110 국내 출시
- URL: https://dpick.net/articles/dpick-issue-20261230-trend-08 · kind `original` · 분야 **IT·가전**
- 본문: **663자 → 1605자**(공백 제외), 2053자(공백 포함) · 문단 블록 1개(소제목 7) · readMinutes 6
- 구성: 첫 2줄 훅 → 소제목 7개 → 비교표 2개 → 체크리스트(cautions) 3줄 → FAQ 4문항
- 비교표: 「에이서 베리톤 RA110 주요 사양 한눈에」 9행×3열 / 「2,000억 파라미터, 어떤 조건의 숫자인가」 5행×3열
- 기준일: `2026-12-31 19:30 KST` · 기존 이미지 경로 유지 (`/assets/img/articles/dpick-issue-20261230-trend-08-1.webp` + 2장)
- 추가한 필드: `subtitle`, `byline`, `categoryLabel`, `checkedAt`, `checkedAtKst`, `faq`, `disclosure`
- 핵심 사실 정리: ① 에이서 국내 보도자료(12-29) 기준 128GB LPDDR5X 4채널·최대 96GB 그래픽 메모리 할당·1TB M.2 PCIe SSD·슬롯 2개·160×160×47mm·최대 40Gbps USB4 2개·2.5GbE·Wi-Fi 7·BT 5.4·에이서 센스 프로·2027년 1월 6~9일 오픈 마켓 사전예약(가격 미공개). ② AMD 공식 사양 기준 16코어 32스레드·라데온 8060S 40CU·NPU 최대 50TOPS·전체 최대 126TOPS·FP16 최대 60TFLOPS·부스트 5.1GHz·L2 16MB+L3 64MB·기본 TDP 55W·cTDP 45~120W·256비트 LPDDR5x 최대 128GB. ③ Acer Newsroom(5-29) 글로벌 발표는 저장장치 최대 2TB로 소개 — 국내 구성(1TB)과 차이를 본문에 병기.
- 조건부 수치 표기: 2,000억 파라미터를 4비트로 압축해도 가중치만 이론상 약 100GB(93GiB)로 96GB 그래픽 메모리 할당 한도를 넘는다는 점을 본문·표·체크리스트·FAQ에 명시.
- 출처(전부 curl HTTP 200, 2026-12-31 19:30 KST):
  - 뉴스와이어 (에이서 보도자료) — 에이서, AMD 라이젠 AI 맥스+ 395 탑재 '베리톤 RA110 AI 미니 워크스테이션' 국내 출시 · https://www.newswire.co.kr/newsRead.php?no=1050403
  - Acer Newsroom — Acer Unveils Comprehensive Lineup of Veriton Workstations and Desktops · https://news.acer.com/acer-unveils-comprehensive-lineup-of-veriton-workstations-and-desktops
  - AMD — AMD Ryzen™ AI Max+ 395 — 제품 사양 · https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-max-plus-395.html
  - AMD — AMD Ryzen™ AI MAX+ 395 Processor: Breakthrough AI Performance in Thin and Light · https://www.amd.com/en/blogs/2025/amd-ryzen-ai-max-395-processor-breakthrough-ai-.html
  - Microsoft — Copilot+ PC 공식 페이지 · https://www.microsoft.com/ko-kr/windows/copilot-plus-pcs
  - ELEC4 (전기신문) — 에이서, AI 미니 워크스테이션 '베리톤 RA110' 국내 출시 · https://elec4.co.kr/contents/article_detail?article_idx=39159
  - This Is Game — 2,000억 파라미터 AI 로컬 실행, 에이서 베리톤 RA110 국내 출시 · https://www.thisisgame.com/articles/434823

## 2) noindex·아카이브 권고 5편

### 2-1. `dpick-original-20261220-morning-brief` — 12월 20일 오늘의 이슈·알뜰 특가 핵심 3줄 요약

- kind `briefing` · 분야 - · 현재 글자 **807자**(공백 제외) · 발행 2026-12-19T23:30:00Z
- **판정**: 12월 20일 하루짜리 일간 브리핑 스냅샷으로 시의성이 끝났고, 같은 아침 브리핑 시리즈가 12-21~12-31에 11편 중복 존재한다. sources·checkedAtKst·cautions·faq가 모두 없어 보강보다 noindex·아카이브가 맞다.
- **처리**: noindex,follow 메타 + sitemap.xml/llms.txt 제외(아카이브) — articles.json 본문·메타는 수정하지 않음
- 권고: robots `noindex, follow` · sitemap.xml에서 제외 (2026-12-31 19:18 KST 실측: 현재 포함 1건) · llms.txt·llms-full.txt 목록에서 제외 권장 · HTTP 200 유지 · self-canonical 유지 (410·404·리다이렉트 아님)
- 선택 UI: 상세 상단에 '지난 날짜의 아침 브리핑' 안내와 최신 아침 브리핑(dpick-original-20261231-morning-briefing) 링크 1개
- **근거**:
  - 제목과 본문이 2026-12-20 08:40 KST 기준 일간 스냅샷이다(publishedAt 2026-12-19T23:30:00Z → 12-20 08:30 KST 공개). 2026-12-31 기준 11일 지난 정보.
  - 같은 아침 브리핑 시리즈가 라이브에 11편 있다: 구형 briefing 3편(12-20·12-21·12-22) + 신형 kind original 8편(12-24~12-31, sources·checkedAtKst 포함). 최신 12-31 브리핑(dpick-original-20261231-morning-briefing)이 같은 역할을 하고, 이 기사는 시리즈 중 가장 오래됐다.
  - 본문 가격·딜 수치가 12-20 기준으로 고정돼 있다: 아마존 에어팟 5세대 $89, 에어팟 프로 3 $149, 마샬 액톤 3 $149.99, G마켓 AULA F87Pro V2 49,900원, 버거킹 버거 2개 5,000원 등. 환율과 프로모션이 끝나 현재와 맞지 않는다.
  - sources 0건 · checkedAtKst 없음 · cautions 0 · faq 0 (2026-12-31 라이브 articles.json 필드 실측).
  - 일간 브리핑은 구조상 보강해도 다음 날 다시 낡는다 — 보강하지 않고 색인에서 격리한다.
- 발견 결함: sources 0건 / checkedAtKst 없음 / cautions·faq 없음
- 확인 URL:
  - [200] 디픽넷 — 12월 20일 오늘의 이슈·알뜰 특가 핵심 3줄 요약 (본 기사) (https://dpick.net/articles/dpick-original-20261220-morning-brief, 2026-12-20)
  - [200] 디픽넷 — 12월 31일 목요일 아침 … (최신 아침 브리핑) (https://dpick.net/articles/dpick-original-20261231-morning-briefing, 2026-12-31)
- 대체 링크: 최신 아침 브리핑 (12월 31일) https://dpick.net/articles/dpick-original-20261231-morning-briefing

### 2-2. `dpick-issue-20261222-09` — 12m 트리에 회전목마까지…모레 개막 '한강 크리스마스 마켓'과 체험형 연말 문화

- kind `issue` · 분야 문화·트렌드 · 현재 글자 **882자**(공백 제외) · 발행 2026-12-22T08:00:00Z
- **판정**: 제목이 가리키는 한강 크리스마스 마켓이 12-27에 끝났다(오늘 12-31보다 4일 앞섬). 끝난 행사 예고 기사라 보강하지 않고 noindex·아카이브를 권고한다.
- **처리**: noindex,follow 메타 + sitemap.xml/llms.txt 제외(아카이브) — articles.json 본문·메타는 수정하지 않음
- 권고: robots `noindex, follow` · sitemap.xml에서 제외 (2026-12-31 19:18 KST 실측: 현재 포함 1건) · llms.txt·llms-full.txt 목록에서 제외 권장 · HTTP 200 유지 · self-canonical 유지 (410·404·리다이렉트 아님)
- 선택 UI: 상세 상단에 '종료된 행사(2026-12-27)' 안내 배지. 다음 시즌 행사 기사가 생기면 링크
- **근거**:
  - 기사 제목 '모레 개막'의 대상 행사(2026 로맨틱 한강 크리스마스 마켓)는 2026-12-24~12-27 뚝섬한강공원에서 열리고 12-27에 끝났다. 2026-12-31 기준 4일 지났다.
  - 공식 행사 페이지(12월 27일 일요일까지), 서울시 펀서울(2026-12-24~2026-12-27, 13:00~21:00), 서울시 보도자료(2026-12-21, 12.24~27)가 모두 같은 종료일을 적고 있다.
  - 본문 운영시간(오후 1시~9시)은 공식 행사 페이지 접근성 안내(14:00~21:00)와 서로 다르다. 이미 끝난 행사라 정정·보강 가치가 없다.
  - sources 0 · checkedAtKst 없음 · cautions 0 · faq 0 · imageNotice 없음(라이브 articles.json 실측).
  - 다음 겨울 시즌에 새 기사로 쓰는 편이 맞다 — 이 기사는 늘리지 않는다.
- 발견 결함: sources 0건 / checkedAtKst 없음 / cautions·faq 없음 / imageNotice 없음 / 본문 운영시간이 공식 안내와 불일치
- 확인 URL:
  - [200] 2026 로맨틱 한강 크리스마스 마켓 공식 홈페이지 — 2026 로맨틱 한강 크리스마스 마켓 (https://www.hangangchristmas.co.kr/)
  - [200] 서울시 펀서울 — 2026 로맨틱한강 크리스마스 마켓 (festacode=415) (https://festival.seoul.go.kr/festival/main/festivalView.do?festacode=415)
  - [200] 서울특별시 — 더 풍성해진 한강 크리스마스 마켓 이브날 개막… 12m 대형 트리·회전목마 선보여 (2026-12-21 보도자료) (https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472610, 2026-12-21)

### 2-3. `dpick-issue-20261228-fun3-03` — '기록의 여왕' 황연주, 31일 수원서 마지막 인사…22시즌 마침표

- kind `original` · 분야 스포츠·배구 · 현재 글자 **895자**(공백 제외) · 발행 2026-12-28T13:40:00Z
- **판정**: 12-31 18시 은퇴식 예고 단신으로, 오늘 19시 기준 행사가 진행 중·종료 단계다. 인물 중심 이벤트성 기사라 보강하지 않고 noindex·아카이브를 권고한다.
- **처리**: noindex,follow 메타 + sitemap.xml/llms.txt 제외(아카이브) — articles.json 본문·메타는 수정하지 않음
- 권고: robots `noindex, follow` · sitemap.xml에서 제외 (2026-12-31 19:18 KST 실측: 현재 포함 1건) · llms.txt·llms-full.txt 목록에서 제외 권장 · HTTP 200 유지 · self-canonical 유지 (410·404·리다이렉트 아님)
- 선택 UI: 상세 상단에 '종료된 행사(2026-12-31)' 안내
- **근거**:
  - 기사 발행(12-28 22:40 KST) 때 예고한 은퇴식이 2026-12-31 18:00 수원체육관 현대건설-한국도로공사전(경기 19:00 시작)에서 열린다. 12-31 19시 기준 이미 진행 중·종료 단계다.
  - 제목 '31일 수원서 마지막 인사'와 본문 '경기 전 오후 6시 팬 사인회…'는 예고 문구다. 2027-01-01 이후 독자에게는 지난 행사 안내가 된다.
  - 인물 중심 이벤트성 단신(은퇴식)으로 시의성이 끝나면 재방문 가치가 낮다. 통산 기록만 떼어 새 기사를 쓰는 것은 별개로 하더라도, 이 기사를 늘려 살리는 것은 무의미하다.
  - 기존 sources 3건 중 1건은 url이 빈 문자열이고, 나머지 2건은 구단·연맹 홈페이지 루트 URL이어서 근거 문서로 약하다.
  - sources 3 · checkedAtKst 있음 · cautions 0 · faq 0(라이브 articles.json 실측).
- 발견 결함: sources 1건 url 빈 문자열 / sources 2건이 홈페이지 루트 URL / cautions·faq 없음
- 확인 URL:
  - [200] 현대건설 배구단 — 현대건설 배구단 공식 홈페이지 (https://hillstate.hdec.kr/)
  - [200] 한국배구연맹(KOVO) — KOVO 공식 홈페이지 (https://www.kovo.co.kr/)

### 2-4. `dpick-issue-20261222-10` — '어른용'부터 '40주년'까지 골라 보는 호두까기인형…연말 제야음악회·송년 무대 매진 행렬

- kind `issue` · 분야 공연·라이프스타일 · 현재 글자 **977자**(공백 제외) · 발행 2026-12-22T09:00:00Z
- **판정**: 기사에 담긴 호두까기인형 3개 무대와 제야음악회·송년음악회가 모두 12-31 밤까지 끝난다. 공연 종료가 확인돼 보강하지 않고 noindex·아카이브를 권고한다.
- **처리**: noindex,follow 메타 + sitemap.xml/llms.txt 제외(아카이브) — articles.json 본문·메타는 수정하지 않음
- 권고: robots `noindex, follow` · sitemap.xml에서 제외 (2026-12-31 19:18 KST 실측: 현재 포함 1건) · llms.txt·llms-full.txt 목록에서 제외 권장 · HTTP 200 유지 · self-canonical 유지 (410·404·리다이렉트 아님)
- 선택 UI: 상세 상단에 '종료된 공연(2026년 12월)' 안내
- **근거**:
  - 국립발레단 <호두까기인형>은 2026-12-11~12-27 예술의전당 오페라극장에서 공연하고 끝났다(국립발레단 공식 공연 페이지·서울예술정보 SPAC).
  - 유니버설발레단 <호두까기인형>(국내 초연 40주년)은 2026-12-17~12-30 세종문화회관 대극장에서 끝났다(세종문화회관 공연목록).
  - 서울발레시어터 <호두까기인형> 전국 투어는 2026-11-13~12-25(제주 12-11~12, 마포 12-18~20, 여수 12-24~25)로 공개 일정 기준 종료됐다.
  - 예술의전당 제야음악회는 12-31 22:00 콘서트홀, 국립창극단 <2026 송년음악회-어질더질>은 12-31 19:30 국립극장 해오름극장으로 오늘 밤 공연이다. 자정이 지나면 기사에 담긴 5개 공연이 모두 종료된다.
  - 제목 '골라 보는 호두까기인형…매진 행렬'은 예매 안내성 시점 기사라 1월 1일 이후 작동하지 않는다.
  - sources 0 · checkedAtKst 없음 · cautions 0 · faq 0 · imageNotice 없음(라이브 articles.json 실측).
  - 연말 공연 정보는 매년 갱신되는 소재다 — 보강보다 다음 시즌에 새 기사로 쓰는 편이 맞다.
- 발견 결함: sources 0건 / checkedAtKst 없음 / cautions·faq 없음 / imageNotice 없음
- 확인 URL:
  - [200] 국립발레단 — 호두까기인형 The Nutcracker — 공연 정보 (http://www.korean-national-ballet.kr/ko/performance/view?id=1476)
  - [200] 서울예술정보 SPAC(서울문화재단) — 2026 예술의전당 & 국립발레단 호두까기인형 (https://spac.sfac.or.kr/artwork/EXT/237/)
  - [200] 세종문화회관 — 2026년 12월 공연일정 목록 (https://www.sejongpac.or.kr/portal/performance/performance/performListData.do?edate=2026-12-31&listType=2&menuNo=200320&pageIndex=1&sdate=2026-12-01&searchCnd=1&searchSort=1&viewType=CONTBODY)
  - [200] 예술의전당 — 우리금융그룹과 함께하는 2026 예술의전당 제야음악회 (보도자료) (https://www.sac.or.kr/site/main/board/pressrelease/319760, 2026-12-09)
  - [200] 문화체육관광부 — 국립창극단 <2026 송년음악회-어질더질> — 문화예술공연 (https://www.mcst.go.kr/site/s_culture/culture/cultureView.jsp?pSeq=76566)

### 2-5. `dpick-issue-20261228-08` — 이번 주(28~31일) 경제 달력…30일 산업활동동향·31일 연간 물가와 '2027년 달라지는 것'

- kind `original` · 분야 경제·정책 · 현재 글자 **981자**(공백 제외) · 발행 2026-12-27T23:30:00Z
- **판정**: 이번 주(28~31일) 주간 경제 달력 기사로, 예고한 마지막 지표(12월·연간 소비자물가)가 12-31 08:00에 발표돼 기간이 끝났다. 보강하지 않고 noindex·아카이브를 권고한다.
- **처리**: noindex,follow 메타 + sitemap.xml/llms.txt 제외(아카이브) — articles.json 본문·메타는 수정하지 않음
- 권고: robots `noindex, follow` · sitemap.xml에서 제외 (2026-12-31 19:18 KST 실측: 현재 포함 1건) · llms.txt·llms-full.txt 목록에서 제외 권장 · HTTP 200 유지 · self-canonical 유지 (410·404·리다이렉트 아님)
- 선택 UI: 상세 상단에 '지난 주간 일정(2026-12-28~12-31)' 안내와 12-31 아침 브리핑 링크
- **근거**:
  - 제목 '이번 주(28~31일) 경제 달력'의 대상 기간이 2026-12-31로 끝난다. 기사에서 예고한 마지막 지표 '2026년 12월 및 연간 소비자물가동향'이 12-31 08:00에 발표됐다(12월 전년동월비 2.9%, 연간 2.7%, 국가데이터처).
  - 같은 날 재정경제부가 '2027년부터 이렇게 달라집니다'(정책 변경 350건)를 발간해 기사에서 예고한 마지막 일정도 끝났다.
  - 29일 한국은행 기업경기조사·가중평균금리, 30일 11월 산업활동동향 등 예고한 지표도 모두 발표 완료돼 본문의 '발표된다·주목' 서술이 현재 시제로 맞지 않는다.
  - 기존 sources 3건 모두 url이 빈 문자열이다(라이브 articles.json 실측).
  - sources 3 · checkedAtKst 있음 · cautions 0 · faq 0.
  - 주간 달력 기사는 발행일이 지나면 제목부터 지난 기사가 된다. 다음 주기 기사는 발행 당일~익일에만 색인을 유지하는 규칙 검토를 권장한다.
- 발견 결함: sources 3건 모두 url 빈 문자열 / cautions·faq 없음
- 확인 URL:
  - [200] 국가데이터처 — 2026년 12월 및 연간 소비자물가동향 (보도자료, 게시일 2026-12-31) (https://www.mods.go.kr/board.es?act=view&bid=213&list_no=448762&mid=a10301010000, 2026-12-31)
  - [200] 대한민국 정책브리핑 — 2027년 일상 속 내 생활을 바꿀 혜택, 새해 달라지는 정책 350건을 한눈에 (재정경제부, 2026-12-31) (https://www.korea.kr/briefing/pressReleaseView.do?newsId=156796205, 2026-12-31)
  - [200] KDI 경제교육·정보센터 — 2027년 일상 속 내 생활을 바꿀 혜택, 새해 달라지는 정책 350건을 한눈에 (경제정책자료) (https://eiec.kdi.re.kr/policy/materialView.do?num=292393, 2026-12-31)
- 대체 링크: 12월 31일 아침 브리핑 (12월 물가 2.9%·연간 2.7% 포함) https://dpick.net/articles/dpick-original-20261231-morning-briefing

## 검증

- **URL**: 22개 고유 URL 전부 **HTTP 200** (2026-12-31 19:30 KST, curl -L). 표의 `http` 값과 `urlVerification` 배열 대조 완료.
- **컴플라이언스 스캔(ERRORS 0)**: 금지 언론사/매체명 0 · 엔터테인먼트·타임 계열 0 · 거주지역명 0 · 가격 과장 표현 0 · PII 0 · 내부 경로 0 · 내부 명칭 0
- **본문 길이 조건**: 공백 제외 1605자, 공백 포함 2053자 (목표 1,500~1,900 / 1,900~2,300)
- **구조 조건**: 비교표 2개 · 체크리스트 3줄 · FAQ 4문항 · 소제목 7개 · 한 줄 최대 76자(82자 이하, 한 줄 1~2문장) · 첫 블록 2줄 훅
- **출처 구성**: 에이서 국내 보도자료(뉴스와이어 배포), Acer Newsroom(글로벌 발표), AMD 공식 제품 사양·블로그, Microsoft Copilot+ PC 공식 페이지, 국내 보도 2건(교차 확인)
- **`data/manifest.json` 무변경** (푸시 전후 SHA-256 동일)

## 개발 반영 방법

1. dpick-issue-20261230-trend-08: articles[]에서 id로 찾아 afterArticle로 기사 객체를 통째로 교체한다(배열 인덱스 아님).
2. noindex 권고 5편: 상세 페이지 robots 메타를 noindex, follow로 렌더하고 sitemap.xml·llms.txt에서 해당 id를 제외한다. articles.json 본문은 그대로 둔다.
3. 반영 후 라이브 articles.json 재생성·manifest.json 갱신은 배포 권한자가 한다(이 파일은 manifest를 건드리지 않는다).
4. `afterArticle`의 `cautions` 3줄이 체크리스트이고 `compareTable`은 `compareTables[0]`과 같은 값이다. `image`·`images`·`imageAlt`·`imageCaption`·`imageNotice`는 라이브 값을 유지했다.
5. noindex 권고 5편은 articles.json을 건드리지 않는다. 상세 렌더 단계의 robots 메타와 sitemap·llms 생성 목록에서만 제외한다(12-20 쇼핑 특가 12편과 같은 격리 방식).

## 한계

- 라이브 사이트·data/articles.json·data/manifest.json 무변경(읽기 전용 감사·스테이징).
- 에이서 한국 공식 제품 페이지(acer.com/kr-ko)는 이 환경에서 curl 000(연결 실패)으로 열리지 않아 출처에서 제외했다. 같은 사양은 에이서 국내 보도자료(뉴스와이어)와 Acer Newsroom·AMD 공식 사양으로 확인했다.
- 4비트 가중치 용량(약 100GB·93GiB)은 2,000억×0.5바이트 단순 환산값이며 실제 필요 메모리는 모델 구조·문맥 길이·추론 엔진에 따라 달라진다.
- noindex 권고 5편의 종료·발표 확인은 2026-12-31 19:00~19:30 KST 공식 페이지 실측 기준이다.

