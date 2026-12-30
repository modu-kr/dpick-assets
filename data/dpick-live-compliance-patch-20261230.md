# 디픽넷 라이브 컴플라이언스 정정 패치 — 2026-12-30

- **패치 데이터**: `data/dpick-live-compliance-patch-20261230.json` (schema `dpick-patch/live-compliance-v1`)
- **기준 스냅샷**: https://dpick.net/data/articles.json HTTP 200 · updatedAt `2026-12-30T00:57:21Z` · 기사 **439편** (조회 2026-12-30 12:57 KST)
- **축제 허브**: https://dpick.net/festival HTTP 200 · 카드 17장 실측
- **검증 시각**: 2026-12-30 13:10 KST
- **참고**: `https://dpick.net/api/articles`는 Cloudflare 챌린지로 curl HTTP 403(차단). 라이브 데이터는 사이트가 실제로 읽는 `/data/articles.json`(HTTP 200)으로 확인했다.
- **manifest.json 무변경**. 아래 `id`·`path` 기준으로 개발 담당이 반영한다(배열 인덱스는 스냅샷 이후 밀릴 수 있어 id 대조 필수).

## 한눈에 보기

| 항목 | 실측 |
|---|---|
| 금지 언론사명이 출처 메타에 남은 기사 | **18편** (해당 출처 엔트리 38건 제거안) |
| 본문 내 금지 언론사명 인용 | **2건** 치환안 (+ 선택 2건: 주최·주관사 명단 표기) |
| 본문·요약 내 '최저가' | **2편 · 4개 필드** 치환안 |
| 종료된 축제(/festival 카드) | **6편** 종료 안내·대체 축제 매핑 |
| checkedAtKst 날짜 누락 | **7편** (최상위 + 출처 44건) |
| checkedAtKst 자정 넘는 구간 표기 | **3편** |
| checkedAtKst 출처 시각 누락('YYYY-MM-DD KST') | **11편 · 167건** |
| checkedAtKst 출처 날짜만('YYYY-MM-DD') | **9편 · 163건** (시간 미기록, 보완 권장) |
| checkedAtKst ISO 8601(+09:00) 형식 | **92편** (최상위 56 + 출처만 36, 출처 엔트리 1,078건) |
| checkedAtKst 출처 누락(null) | **21건** (3편) |
| 교체·유지 출처 URL HTTP 200 검증 | **72개 중 70개 200**, 2개는 기존 출처 그대로(코레일 타임아웃·쿠팡 봇차단) |

## 1. 금지 언론사 출처 메타 정정 (18편)

`pressSourcePatches[]` — 각 항목에 `beforeSources`(라이브 원문) / `afterSources`(교체 후 전체 배열) / `applyPatch`(sources 전체 replace) / `removedPressSources`가 들어 있다.

| # | 기사 id | 제거한 금지 출처(organization) | 교체 후 출처 | 비고 |
|---|---|---|---|---|
| 1 | `dpick-issue-20261229-10` | 서울경제 (1건) | 국립국악관현악단, KBS교향악단, 서울시립교향악단, 예술의전당 | 금지 언론사(서울경제) 출처 1건 삭제, 남은 2건(국립국악관현악단·KBS교향악단/서울시립교향악단)에 공식 공연 상세 URL  |
| 2 | `dpick-issue-20261229-09` | 문화일보, 서울경제, 이투데이 (3건) | 서울시, 서울시 정원도시 서울, 행정안전부, 롯데물산 | 금지 언론사(문화일보·이투데이·서울경제) 출처 3건 삭제 |
| 3 | `dpick-issue-20261229-04` | 전자신문 (1건) | LG전자 | 금지 언론사(전자신문) 출처 1건 삭제 |
| 4 | `dpick-issue-20261229-03` | 전자신문 (1건) | SK하이닉스 뉴스룸 | 금지 언론사(전자신문) 출처 1건 삭제 |
| 5 | `dpick-issue-20261229-01` | 전자신문 (1건) | 삼성전자 뉴스룸 | 금지 언론사(전자신문) 출처 1건 삭제 |
| 6 | `dpick-issue-20261228-u06` | 아시아경제 (2건) | 성남시 보도자료, 성남시의회, 경기일보, 투데이경제, 분당신문 | 금지 언론사(아시아경제) 출처 2건 삭제 |
| 7 | `dpick-issue-20261228-u08` | 아시아경제, 한국일보 (3건) | 대한민국 국회 보도자료, 헌법재판소 | 금지 언론사(한국일보 1·아시아경제 2) 출처 3건 삭제 |
| 8 | `dpick-issue-20261228-fun3-01` | SBS, 마이데일리, 스포츠동아, 이투데이, 한국일보 (6건) | 주최 방송사 공식 프로그램 페이지 | 출처 6건 전부 금지 언론사(마이데일리·이투데이·한국일보·스포츠동아) 또는 방송사 메타였다 |
| 9 | `dpick-issue-20261228-fun3-02` | 파이낸셜뉴스 (4건) | 위키트리, 행정안전부, 법제처 국가법령정보센터 | 금지 언론사(파이낸셜뉴스) 출처 4건 삭제 |
| 10 | `dpick-issue-20261228-fun3-03` | 노컷뉴스, 마이데일리, 스포츠동아, 이투데이 (4건) | 현대건설, 스포티비뉴스, 한국배구연맹(KOVO) | 금지 언론사(노컷뉴스·스포츠동아·이투데이·마이데일리) 출처 4건 삭제 |
| 11 | `dpick-issue-20261228-02` | 전자신문 (1건) | SmartThings 커뮤니티, SmartThings 커뮤니티, LG전자 고객지원 | 금지 언론사(전자신문) 출처 1건 삭제 |
| 12 | `dpick-issue-20261228-01` | 전자신문 (1건) | 샘모바일 | 금지 언론사(전자신문) 출처 1건 삭제 |
| 13 | `dpick-original-20261228-morning-briefing` | 세계일보, 전자신문, 파이낸셜뉴스 (3건) | 기상청, 기상청, 기상청, 에어코리아(한국환경공단), 한국철도공사(코레일), 경기도청, 경기일보, 디픽넷 | 금지 언론사(파이낸셜뉴스·전자신문·세계일보) 출처 3건 삭제 |
| 14 | `dpick-jan2027-06-seollal-2027-parcel-cutoff-packing` | 파이낸셜뉴스, 헬스코어데일리 (2건) | CJ대한통운 뉴스룸, 모다아울렛 공지, 우정사업본부·인터넷우체국, 공정거래위원회, 우주항공청 | 금지 언론사(파이낸셜뉴스·헬스코어데일리) 출처 2건 삭제 |
| 15 | `dpick-jan2027-08-health-checkup-cancer-screening-2027` | 아주경제 (1건) | 국민건강보험공단, 국민건강보험공단, 보건복지부, 국민건강보험공단, 국가법령정보센터, 국립암센터 국가암지식정보센터, 국민건강보험공단 | 금지 언론사(아주경제) 출처 1건 삭제 |
| 16 | `dpick-jan2027-04-seollal-gift-sets-budget` | 아주경제, 파이낸셜뉴스 (2건) | 신세계그룹 뉴스룸(이마트), CJ더마켓, 이마트 에브리데이, 고속버스·온라인 판매처 안내, 롯데마트 공식 온라인몰(롯데마트 제타) | 금지 언론사(파이낸셜뉴스·아주경제) 출처 2건 삭제 |
| 17 | `dpick-mag-20261225-1100-homigot-new-year-sunrise-festival-2027` | 노컷뉴스(포항CBS) (1건) | 포항문화재단, 포항문화재단, 포항문화재단, 포항시, 포항시, 포항시, 포항시, 한국관광공사, 한국관광공사, 한국천문연구원, 한국천문연구원, 경북매일, 경북매일 | 금지 언론사(노컷뉴스(포항CBS)) 출처 1건 삭제 |
| 18 | `dpick-mag-20261224-1900-best-plan-notice-2027` | 머니투데이 (1건) | 과학기술정보통신부, 과학기술정보통신부, 법제처 국가법령정보센터, 법제처 국가법령정보센터, 법제처 국가법령정보센터, 법제처 국가법령정보센터, 대한민국 정책브리핑, 과학기술정보통신부·한국정보통신진흥협회 | 금지 언론사(머니투데이) 출처 1건 삭제 |

### 1-1. 새로 연결·추가한 공식 출처 URL (전부 curl HTTP 200)

| 기사 id | organization | URL |
|---|---|---|
| `dpick-issue-20261229-10` | 국립국악관현악단 | https://www.ntok.go.kr/orchestra/pm/prfmng/performanceDetail.do?mi=21568&perfId=267215 |
| `dpick-issue-20261229-10` | KBS교향악단 | https://kbssymphony.org/ko/concerts/concerts_view.php?number=29617 |
| `dpick-issue-20261229-10` | 서울시립교향악단 | https://www.seoulphil.or.kr/perf/view?flag=list&langCd=ko&menuFlag=MFLG0001&perfNo=7675 |
| `dpick-issue-20261229-10` | 예술의전당 | https://www.sac.or.kr/site/main/show/show_view?SN=80599 |
| `dpick-issue-20261229-09` | 서울시 | https://www.seoul.go.kr/news/news_report.do?bbsNo=158&nttNo=472705 |
| `dpick-issue-20261229-09` | 서울시 정원도시 서울 | https://www.seoul.go.kr/story/sunrise/pc.html |
| `dpick-issue-20261229-09` | 행정안전부 | https://mois.go.kr/frt/bbs/type010/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000008&nttId=131841 |
| `dpick-issue-20261229-09` | 롯데물산 | https://www.lwt.co.kr/ko/thecountdown.do |
| `dpick-issue-20261229-04` | LG전자 | https://www.lge.co.kr/story/newsroom/236272 |
| `dpick-issue-20261229-03` | SK하이닉스 뉴스룸 | https://news.skhynix.com/en/mass-production-hbm4e/ |
| `dpick-issue-20261229-01` | 삼성전자 뉴스룸 | https://news.samsung.com/kr/%ec%82%bc%ec%84%b1%ec%a0%84%ec%9e%90-%ea%b3%a0%ed%9a%a8%ec%9c%a8-%ed%9e%88%ed%8a%b8%ed%8e%8c%ed%94%84-%eb%83%89%eb%82%9c%eb%b0%a9%ec%8b%9c%ec%8a%a4%ed%85%9c-ehs-%ec%98%ac%ec%9d%b8%ec%9b%90-2 |
| `dpick-issue-20261228-fun3-01` | 주최 방송사 공식 프로그램 페이지 | https://programs.sbs.co.kr/enter/2026entertainment/main |
| `dpick-issue-20261228-fun3-02` | 행정안전부 / 법제처 국가법령정보센터 | https://www.mois.go.kr/ · https://www.law.go.kr/법령/주민등록법 |
| `dpick-issue-20261228-fun3-03` | 현대건설 배구단 / 한국배구연맹 | https://hillstate.hdec.kr/ · https://www.kovo.co.kr/ |
| `dpick-issue-20261228-02` | SmartThings 커뮤니티 / LG전자 고객지원 | https://community.smartthings.com/t/introducing-smartthings-in-chatgpt-labs-try-it-and-help-shape-whats-next/312097 · https://www.lge.co.kr/support/software-SW20260818570001 |
| `dpick-issue-20261228-01` | 샘모바일 | https://www.sammobile.com/news/samsung-galaxy-store-app-ai-overviews/ |
| `dpick-jan2027-08-health-checkup-cancer-screening-2027` | 국민건강보험공단 | https://www.nhis.or.kr/nhis/together/wbhaea01000m01.do?mode=view&articleNo=11015825 |
| `dpick-jan2027-04-seollal-gift-sets-budget` | 롯데마트 공식 온라인몰 | https://www.lottemart.com/ |

## 2. 본문 내 금지 언론사명 인용 치환 (2건)

- **`dpick-issue-20261228-fun3-02` `body[0].p`**
  - 전: 파이낸셜뉴스가 국회 의원실을 통해 확보한 행안부의 '주민등록확인서비스 등 개편 방안 정책연구용역 과업 내용'에 따르면
  - 후: 국회 의원실을 통해 공개된 행안부의 '주민등록확인서비스 등 개편 방안 정책연구용역 과업 내용'에 따르면
- **`dpick-original-20261228-morning-briefing` `body[2].p`**
  - 전: 전자신문은 등기사항증명서와 건축물대장, 시세 등을 AI로 분석해 계약 전 위험 요소와 유의사항을 파악하는 서비스라고 소개했습니다.
  - 후: 경기도 안내에 따르면 등기사항증명서와 건축물대장, 시세 등을 AI로 분석해 계약 전 위험 요소와 유의사항을 파악하는 서비스입니다.

### 선택 정리 — 주최·주관사 명단에 남은 언론사명 2건 (사실 정보, 문자열 검출 대응용)

- **`dpick-festival-20261226-batch1-seoul-gangnam-eyes-media-winter-festa`** — 본문·표에 주관사 명단으로 '중앙일보'가 남아 있음(언론사 인용은 아니나 문자열 검출기에서 금지 언론사명으로 잡힘). 주관사 표기에서 해당 사명만 빼고 나머지 주관사·후원사는 유지.
  - `body[0].list[1]`: '주최는 강남아이즈이며 WTC Seoul, CJ CGV, 중앙일보, 현대퓨처넷, 인벤트파트너스가 주관합니다.' → '주최는 강남아이즈이며 WTC Seoul, CJ CGV, 현대퓨처넷, 인벤트파트너스가 주관합니다.'
  - `benefitTable.rows[4].value`: '강남아이즈 / WTC Seoul, CJ CGV, 중앙일보, 현대퓨처넷, 인벤트파트너스' → '강남아이즈 / WTC Seoul, CJ CGV, 현대퓨처넷, 인벤트파트너스'
- **`dpick-festival-20261224-01-winter-open-festivals`** — '청계천의 빛' 주최 표기에 '경향신문사'가 남아 있음(사실 정보). 문자열 검출 대응으로 주최 표기만 간략화하고 주관·문의는 유지.
  - `body[1].list[4]`: '주최 경향신문사·주관 2026 청계천의 빛 조직위원회, 문의 02-904-1159' → '주관 2026 청계천의 빛 조직위원회, 문의 02-904-1159'
  - `sources[7].usedFor`: '청계천의 빛 12회 기간·시간·장소·무료·주최 경향신문사·문의 02-904-1159·프로그램(트리·포토존·꿈빛기차·꿈 영상)' → '청계천의 빛 12회 기간·시간·장소·무료·문의 02-904-1159·프로그램(트리·포토존·꿈빛기차·꿈 영상)'

### 유지하는 고유 명칭(언론사 인용 아님)

- `dpick-issue-20261229-10`: **KBS교향악단**(악단 고유 명칭) — 본문·출처에 유지. 문자열 검출기를 쓴다면 `KBS교향악단`은 예외 처리 필요.
- `dpick-issue-20261228-fun3-01`: **SBS 연예대상·SBS 프리즘타워**(행사·장소 고유 명칭), `dpick-issue-20261228-fun3-03`: **SBS스포츠 해설위원**(직함) — 본문 유지.
- `dpick-issue-20261228-fun3-01`은 공식 출처가 주최 방송사 프로그램 페이지(URL 200)뿐이라, 도메인까지 차단하는 검출기라면 예외 허용 또는 비공개 전환을 결정해야 한다(`flags.needsPolicyDecision`).

## 3. '최저가' 치환 (2편 · 4개 필드)

| 기사 id | 필드 | 전 | 후 |
|---|---|---|---|
| `dpick-mag-20261228-1300-bldc-hair-dryer-10-quality-comparison-2026` | `points[3]` | 최저가: 파테크 PD-L9350 49,900원 | 구입가격 하한: 파테크 PD-L9350 49,900원 (2026년 6월 온라인 공식 판매처 기준 시험 구입가 — 실제 판매 가격은 판매처에서 확인) |
| `dpick-mag-20261228-1300-bldc-hair-dryer-10-quality-comparison-2026` | `benefitTable.rows[3].label` | 최저가 | 구입가격 하한 |
| `dpick-mag-20261227-1900-portable-tv-5-quality-comparison-2026` | `points[3]` | 최저가: 와이드뷰 GTWV320FHDQDC 399,000원(32인치 FHD) | 구입가격 하한: 와이드뷰 GTWV320FHDQDC 399,000원(32인치 FHD) (2026년 3월 기준 시험 구입가 — 실제 판매 가격은 판매처에서 확인) |
| `dpick-mag-20261227-1900-portable-tv-5-quality-comparison-2026` | `benefitTable.rows[3].label` | 최저가 | 구입가격 하한 |

## 4. 종료된 축제 6편 (/festival 카드 기준, 2026-12-30 현재)

| 기사 id | 종료일 | 근거 | 대체 축제 후보 |
|---|---|---|---|
| `dpick-festival-20261226-batch2-daejeon-totojeul-food-festa` | 2026-12-26 | 축제 기간 2026-08-14~2026-12-26(매주 금·토), 폐막식 12-26 18:00 | dpick-festival-20261226-batch1-chungcheong-jecheon-winter-kingdom-festival (충청권 대체 — 2027-01-30까지 운영) / dpick-mag-20261226-2300-2027-january-winter-festivals-4 (1월 겨울축제 4곳 일정(평창·홍천 1/8, 화천 1/9, 태백산 1/30)) |
| `dpick-festival-20261226-batch2-jeonbuk-imsil-santa-festival` | 2026-12-27 | 축제 기간 2026-12-25~2026-12-27 3일간(10:00~17:00). 단, 경관 조명·트리는 2027년 2월 하순까지 유지 | dpick-festival-20261226-batch2-jeonnam-hampyeong-winter-light-festival (호남권 대체 — 2026-12-31까지) / dpick-mag-20261227-1700-2027-january-free-winter-food-festivals-4 (1월 무료 먹거리 축제(무안 숭어 1/23 등)) |
| `dpick-festival-20261226-batch2-gyeongnam-geoje-salmgyeoproad` | 2026-12-28 | 축제 기간 2026-12-23~2026-12-28 6일간(14:00~20:00) | dpick-festival-20261226-batch3-busan-haeundae-light-festival (영남권 대체 — 2027-01-10까지) / dpick-mag-20261228-1100-2027-winter-festivals-yeongyang-cheorwon-daegwallyeong (영양 꽁꽁축제 1/8 등 1~2월 겨울축제 3곳) |
| `dpick-festival-20261226-batch1-seoul-gangnam-eyes-media-winter-festa` | 2026-12-27 | 축제 기간 2026-12-03~2026-12-27 25일간(매일 12:00~22:00) | dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden (수도권 대체 — 2027-03-14까지) / dpick-issue-20261229-09 (서울 새해맞이·광화문 카운트다운·롯데월드타워 불꽃쇼(12/31~1/1)) |
| `dpick-festival-20261226-batch1-gangwon-gangneung-christmas-winter-festival` | 2026-12-27 | 축제 기간 2026-12-23~2026-12-27 5일간. 단, 월화거리·안목해변·강릉역 트리·경관조명은 2027-01-09까지 유지 | dpick-mag-20261228-1100-2027-winter-festivals-yeongyang-cheorwon-daegwallyeong (강원권 대체 — 대관령 눈꽃축제 1/29, 철원 한탄강 1/16) / dpick-festival-20261222-01-hwacheon-sancheoneo (화천 산천어축제 2027-01-09~01-31) |
| `dpick-mag-20261224-2100-seoul-christmas-winter-festival` | 2026-12-27 | 크리스마스 연휴 특화 일정 다수 종료(로맨틱 한강 마켓·서울식물원 야간개장 ~12-27, DDP 12-31, 광화문 2027-01-10, 서울빛초롱 2027-01-31, 서울광장 스케이트장 2027-02-09까지 운영) | dpick-issue-20261229-09 (서울 새해맞이·광화문 카운트다운·롯데월드타워 불꽃쇼(12/31~1/1)) / dpick-festival-20261226-batch1-gyeonggi-morningcalm-five-color-light-garden (아침고요수목원 오색별빛정원전(~2027-03-14)) |

각 항목의 `recommendedPatch`: `festivalStatus:"ended"`·`festivalEndedOn` 필드 추가(프론트에서 '종료' 뱃지 표시 권장), 제목 접두 `[종료] `, 요약 첫 문장에 종료 안내, `points` 맨 앞 종료 안내 추가. 필드 미반영 시에도 제목·요약 안내만으로 오인 방지 가능.

- **함께 정리 권장(시점 어긋남)**: `dpick-festival-20261224-01-winter-open-festivals` — 제목·요약이 '오늘(12월 24일) 열려 있는' 기준으로 고정돼 12/30 현재에는 시점이 어긋남(12곳 중 대천겨울바다사랑·울산 성남동 눈꽃·청계천의 빛·서울라이트 DDP 등 종료). 제목 제안: 「2026년 12월 24일 기준 열려 있던 전국 겨울 축제 12곳 — 기간·장소·입장료 총정리」
- /festival 허브에는 1~2월 축제 매거진 3편(`dpick-mag-20261226-2300-2027-january-winter-festivals-4`, `dpick-mag-20261227-1700-2027-january-free-winter-food-festivals-4`, `dpick-mag-20261228-1100-2027-winter-festivals-yeongyang-cheorwon-daegwallyeong`)이 아직 편입되지 않았다. 대체 축제 후보로도 쓰이니 허브 편입 권장.

## 5. checkedAtKst 보정안

표준: `YYYY-MM-DD HH:MM KST` (같은 날 구간은 `YYYY-MM-DD HH:MM~HH:MM KST` 허용)

### 5-1. 날짜 누락(최상위 + sources) — 7편

| 기사 id | 전 | 후 | 출처 엔트리 수 |
|---|---|---|---|
| `dpick-festival-20261226-batch2-daejeon-totojeul-food-festa` | `05:00 KST` | `2026-12-26 05:00 KST` | 7 |
| `dpick-festival-20261226-batch2-jeonbuk-imsil-santa-festival` | `05:00 KST` | `2026-12-26 05:00 KST` | 5 |
| `dpick-festival-20261226-batch2-gyeongnam-geoje-salmgyeoproad` | `05:00 KST` | `2026-12-26 05:00 KST` | 4 |
| `dpick-festival-20261226-batch2-jeonnam-hampyeong-winter-light-festival` | `05:00 KST` | `2026-12-26 05:00 KST` | 7 |
| `dpick-festival-20261226-batch3-jeju-vicheollin-winter-flower-festival` | `04:35 KST` | `2026-12-26 04:35 KST` | 6 |
| `dpick-festival-20261226-batch3-busan-haeundae-light-festival` | `04:35 KST` | `2026-12-26 04:35 KST` | 8 |
| `dpick-festival-20261226-batch3-gyeongbuk-buncheon-santa-village` | `04:35 KST` | `2026-12-26 04:35 KST` | 7 |

### 5-2. 자정 넘는 구간 표기 — 3편

- `dpick-recipe-20261222-08-gamjajorim`: `2026-12-22 23:53~2026-12-23 00:02 KST` → `2026-12-22 23:53 KST`
- `dpick-recipe-20261222-09-eomukbokkeum`: `2026-12-22 23:53~2026-12-23 00:02 KST` → `2026-12-22 23:53 KST`
- `dpick-recipe-20261222-10-sundubujjigae`: `2026-12-22 23:53~2026-12-23 00:02 KST` → `2026-12-22 23:53 KST`

### 5-3. 출처 시각 누락('YYYY-MM-DD KST') — 11편 · 167건

- `dpick-original-20261229-productive-finance-isa-2027`: `2026-12-30 KST` → `2026-12-30 04:05 KST` (7건)
- `dpick-hobby-20261225-05-winter-home-training-running-gear`: `2026-12-25 KST` → `2026-12-25 21:00 KST` (24건)
- `dpick-hobby-20261225-04-urban-sketching-beginner-kit`: `2026-12-25 KST` → `2026-12-25 21:00 KST` (13건)
- `dpick-hobby-20261225-03-hand-drip-coffee-beginner`: `2026-12-25 KST` → `2026-12-25 21:00 KST` (21건)
- `dpick-hobby-20261225-02-winter-night-phone-photography`: `2026-12-25 KST` → `2026-12-25 21:00 KST` (17건)
- `dpick-hobby-20261225-01-winter-indoor-gardening`: `2026-12-25 KST` → `2026-12-25 21:00 KST` (13건)
- `dpick-original-20261225-recommend-homecafe-appliances-compare`: `2026-12-25 KST` → `2026-12-25 19:56 KST` (21건)
- `dpick-original-20261225-clothing-care-compare`: `2026-12-25 KST` → `2026-12-25 04:45 KST` (7건)
- `dpick-original-20261225-parking-cma-isa-2027`: `2026-12-25 KST` → `2026-12-25 04:45 KST` (13건)
- `dpick-original-20261225-air-purifier-humidifier-compare`: `2026-12-25 KST` → `2026-12-25 04:45 KST` (8건)
- `dpick-original-20261224-recommend-heating-mat-compare`: `2026-12-24 KST` → `2026-12-24 20:53 KST` (23건)

### 5-4. 출처 날짜만('YYYY-MM-DD') — 9편 · 163건 (시간 미기록)

- `dpick-original-20261227-living-tip`: `2026-12-27` (18건) · 발행 시각 참고 2026-12-27 12:30 KST
- `dpick-original-20261227-winter-electricity-bill-calculator`: `2026-12-27` (14건) · 발행 시각 참고 2026-12-27 09:30 KST
- `dpick-original-20261227-2027-holidays-annual-leave`: `2026-12-27` (11건) · 발행 시각 참고 2026-12-27 09:00 KST
- `dpick-original-20261226-recommend-rechargeable-sensor-light-compare`: `2026-12-26` (24건) · 발행 시각 참고 2026-12-26 19:30 KST
- `dpick-original-20261226-living-tip`: `2026-12-26` (27건) · 발행 시각 참고 2026-12-26 12:30 KST
- `dpick-original-20261225-living-tip`: `2026-12-25` (14건) · 발행 시각 참고 2026-12-25 12:30 KST
- `dpick-original-20261224-lunch-tip`: `2026-12-24` (20건) · 발행 시각 참고 2026-12-24 12:30 KST
- `dpick-original-20261223-lunch-tip`: `2026-12-23` (24건) · 발행 시각 참고 2026-12-23 12:30 KST
- `dpick-original-20261222-lunch-tip`: `2026-12-22` (11건) · 발행 시각 참고 2026-12-22 12:30 KST
- 임의의 시각을 만들지 말고, 재편집 시 HH:MM을 보완한다(원 취재 시각 확인 불가 시 유지).

### 5-5. ISO 8601(+09:00) 형식 — 92편 (최상위 56 · 출처만 36, 출처 엔트리 1078건)

규칙: `2026-12-30T06:45:28+09:00` → `2026-12-30 06:45 KST` (초 버림). 전체 id·변환값은 JSON `checkedAtKstPatches.iso8601Format`의 `topLevelItems`(최상위 56편 전부)와 `sourceOnlyItems`(최상위는 이미 표준, sources만 ISO인 36편)에 있다. 예: `dpick-mag-20270120-0900-dog-meat-ban-end-legal-2027` `2026-12-30T06:45:28+09:00` → `2026-12-30 06:45 KST`.

### 5-6. 그 밖

- sources[].checkedAtKst null: 21건 · 3편 — `dpick-original-20261225-pickle-assistant-usage-guide`(6), `dpick-original-20261225-pickle-agent-invite-guide`(6), `dpick-original-20261222-morning-briefing`(9)
- 최상위 checkedAtKst 미보유: 148편 (구 형식 글: {'tip': 26, 'original': 5, 'pick': 1, 'issue': 35, 'briefing': 3, 'shop': 49, 'travel': 29}) — 소급 생성 불필요.

## 6. URL 검증 결과

- 패치 후 sources에 남는 URL **72개** 중 **70개 HTTP 200**(curl -L, 2026-12-30 13:10 KST).
- 200이 아닌 2개는 **기존 출처를 그대로 둔 것**이며 새로 교체한 URL이 아니다:
  - `https://info.korail.com/info/selectBbsNttView.do?bbsNo=199&integrDeptCode=&key=911&nttNo=2…` → 000 (timeout from this environment; existing source, unchanged) (사용: `dpick-original-20261228-morning-briefing`)
  - `https://www.coupang.com/…` → 403 (bot protection; existing source, unchanged; loads in browser) (사용: `dpick-jan2027-04-seollal-gift-sets-budget`)
- 전체 URL별 상태·최종 URL·바이트 수는 JSON `urlVerification[]` 참조.

## 7. 개발 반영 순서 제안

1. `pressSourcePatches[]`: 각 id의 `sources`를 `afterSources`로 교체하고, `bodyTextEdits`가 있는 2편은 본문 치환. `optionalOrganizerTextEdits` 2편은 검출기 정책에 따라 적용.
2. `lowestPricePatches[]`: `points[3]`·`benefitTable.rows[3].label` 치환.
3. `endedFestivalPatches[]`: `festivalStatus`·`festivalEndedOn` 추가 + 제목/요약 종료 안내, /festival 카드 '종료' 표시. 대체 축제 링크 연결.
4. `checkedAtKstPatches`: 5-1~5-3·5-5 일괄 정규화(스크립트 매핑 가능) 후 재배포.
5. 반영 후 재검증: 금지 언론사명(예외 고유명칭 제외) 0건, '최저가' 0건, 종료 축제 6편 종료 표시, checkedAtKst 표준 형식 100%.
