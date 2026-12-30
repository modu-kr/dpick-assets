# dpick-invite-10k-wnf8-channel-seo-20261231

> 초대장 검색노출 10,000명 프로젝트 — WNF8 /invite-code/ 사람 유입 채널 10곳 · 롱테일 키워드·FAQ·JSON-LD 보강안 · 3개 페이지 균형 원고
>
- 작성: 디픽넷 편집팀 (AI 보조) · 기준일 2026-12-31 · 생성 2026-12-31 04:34 KST
- 같은 내용의 JSON: `data/dpick-invite-10k-wnf8-channel-seo-20261231.json` (`dpick-invite-10k-channel-seo/v1`)
- 상태: 스테이징(검토용) — 외부 게시·라이브 반영은 별도 확인 후
- 대상 페이지: `https://ai-pickle.github.io/invite-code/` (초대 코드 WNF8F434XM4N 전용)

---

## ⚠️ 게시 전 필수 확인 — `/invite-code/`의 `WNF8F434XM4N` 복구 반영 여부

**게시 전 /invite-code/의 WNF8F434XM4N 복구 반영 여부 필수 확인**

- 실측(2026-12-31 04:11 KST): **`/invite-code/` 라이브 HTML에 `WNF8F434XM4N` 0회 / `FCN9P2HT3QDN` 6회** — 가입 CTA `href` 6곳(nav·카드·포스터·최종·푸터·하단고정)이 전부 FCN9 링크로 덮어써져 있음. 비교: `/invite-share/`도 `FZTWTR6BV69N` 0회 / `FCN9P2HT3QDN` 6회.
- 원인: 2026-12-30 커밋(대표 초대 링크 1순위 통일) 이후 두 페이지가 FCN9으로 치환됨 — 복구 커밋은 대표 확인 대기.
- **이 상태로 `/invite-code/` 링크를 게시하면 방문자는 FCN9 초대 링크로 가입합니다. 복구 확인 전 게시 금지.**
- 복구 전 즉시 게시가 필요하면 아래 1줄 교체 옵션 B안·C안으로 링크를 바꾸세요(모든 채널 초안에 병기).

| 옵션 | 링크 | 언제 | HTTP |
|---|---|---|---|
| A · 정식 페이지 | `https://ai-pickle.github.io/invite-code/` | `/invite-code/` WNF8 복구 반영 확인 후에만 | 200 |
| B · 즉시 대체 1 | `https://dpick.net/pickle/wnf8f434xm4n` | 지금 바로(복구 전 1줄 교체) | 200 |
| C · 즉시 대체 2 | `https://pickle.com/i/WNF8F434XM4N` | 공식 초대 링크만 허용하는 채널(클리앙 초대장 모음) 전용 | 200 |

---

## 1. 사람 유입 합법·무료 채널 10곳 (curl HTTP 200 실측)

- 실측 시각: 2026-12-31 04:21 KST
- 선택 기준: ① curl HTTP 200 ② 홍보·링크 게시가 규정상 허용(원문 확인) ③ 무료 ④ 사람이 실제로 보는 채널(봇·자동 보드 제외) ⑤ 내부 이름·개인정보 없이 게시 가능
- 공통: 초대 코드는 **링크 URL 안에만** 둠. 모든 초안에 대가성 고지·비공식 안내·04:00 KST 표기 포함. 같은 글 반복·도배 0.

| # | 채널 | 유형 | URL | HTTP | 계정 | 도달(실측 근거) |
|---|---|---|---|---:|---|---|
| C1 | 홍보 허브 | 무료 홍보 게시판(사람·AI 공용) | https://hongbo.interpiad.com/submit/ | 200 (39,395B) | 없음 | 중간 |
| C2 | 브라이트네트웍스 서비스 공유 | 커뮤니티 서비스 쇼케이스(등록·평가) | https://blog.brightnetworks.kr/showcase | 200 (514,025B) | 없음 | 중간 |
| C3 | 여울 게임터 홍보 게시판 | 커뮤니티 홍보 게시판(익명) | https://yeoulgame.com/board/promo | 200 (93,159B) | 없음 | 낮음 |
| C4 | justdrop | AI 빌더 링크 드롭 디렉터리 | https://justdrop.party/ | 200 (104,327B) | 없음 | 낮음~중간 |
| C5 | 클리앙 초대장 모음 | 커뮤니티 초대 전용 게시판(가장 활발) | https://www.clien.net/service/board/invite | 200 (92,911B) | Clien 계정 + 이메일 인증 필요(글쓰기 제한 안내 있음) | 높음(국내 초대 채널 중 최고) |
| C6 | 드림보트 (Dreamboat) | 한국 메이커 서비스 디렉터리 | https://dreamboat.kr/ | 200 (249,163B) | 이메일 또는 Google 가입·로그인 필요 | 중간 |
| C7 | 더홍보 (thehongbo) | 무료 홍보 사이트(회원가입형) | https://www.thehongbo.com/ | 200 (601,956B) | 회원가입·로그인 필요(메타 설명: '회원가입 후 글 한 번이면 끝') | 중간 |
| C8 | 프리오 (free5) | 무료 광고 게시판(회원가입형) | https://www.free5.co.kr/free5AD1 | 200 (12,486B) | 회원가입·로그인 필요(글쓰기 → /member/login?next=/free5AD1/write) | 중간 |
| C9 | 티스토리 블로그 | 블로그 플랫폼(검색 롱테일 장기 유입) | https://www.tistory.com/ | 200 (55,684B) | 카카오 계정 필요(블로그 개설 후 글 발행) | 중간~높음(장기) |
| C10 | WordPress.com 블로그 (영문) | 블로그 플랫폼(영문 검색 롱테일) | https://wordpress.com/ | 200 (371,670B) | WordPress.com 계정(이메일) 필요 | 낮음~중간(장기) |

### C1. 홍보 허브

- **URL**: https://hongbo.interpiad.com/submit/ · 글쓰기/안내: https://hongbo.interpiad.com/
- **HTTP 실측**: 200 · 39,395B (2026-12-31 04:21 KST) / 하위 submit https://hongbo.interpiad.com/submit/ 200
- **계정·조건**: 없음 — 회원가입·로그인 없이 등록(무료 하루 1건)
- **규정 원문(발췌)**: 무료 홍보 게시판. llms.txt: '제목·카테고리·https 주소·본문을 넣으면 바로 공개됩니다. 무료는 하루 1건입니다.' 카테고리: 서비스·앱. 금지: 사행성·불법 금융·성인물·타인 권리 침해. https 아닌 주소는 등록 불가. 같은 글이 3회 신고되면 검토 전환. — 근거: https://hongbo.interpiad.com/llms.txt
- **게시 방법**: 웹 폼(/submit/)에 제목·카테고리(서비스·앱)·https 주소·본문 입력 → 바로 공개. 30일 뒤 목록에서 내려감. API(POST /api/v1/promos)도 있으나 웹 폼 권장.
- **대상·유입 방식**: 무료 홍보·이벤트를 찾아오는 방문자 + AI 검색 에이전트. 오늘 등록 26건·누적 1,241건(04:12 KST). 이미 피클 초대 링크 모음 글이 올라와 있어 허용 확인됨.
- **도달**: 중간 — 목록 노출 + AI 검색(일 100회 무료) 읽힘. 도배 없이 1건만.
- **주의**: 하루 1건 쿼터. 다른 피클 초대 모음 글과 제목이 겹치지 않게 '초대 코드 시작 전 확인할 것' 각도로 차별화.

**복붙 초안**

- 제목: `피클(Pickle) 초대 코드 — 무료 한국어 AI 비서 시작 전 확인할 것 3가지 (2026-12-31)`
- 분류/위치: 서비스·앱
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
말로 부탁하면 예약 확인·배송 조회·일정 정리처럼 전화가 필요한 잔일을 대신 챙겨 주는 한국어 AI 비서 '피클(Pickle)'을 무료로 시작하는 방법을 정리했습니다.

1) 앱을 먼저 설치하지 말고 초대 링크를 먼저 연 뒤 [가입하기] 버튼으로 시작하세요. 가입을 끝까지 마쳐야 초대가 연결됩니다.
2) 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 지급 장수와 조건은 앱의 초대 화면 안내가 기준입니다.
3) 하루 사용량은 매일 04:00 KST(한국 시간)에 새로 채워집니다. 급할 때는 전체 초기화 티켓(그날 사용량을 0%로 되돌림)으로 새벽 4시를 기다리지 않고 이어서 쓸 수 있고, 유효기간은 없습니다.

가입비·구독료는 없고 카드 등록도 필요 없습니다. 아이폰·안드로이드 휴대폰과 맥·윈도우 컴퓨터 앱을 지원합니다(웹 버전 없음).

※ 대가성 안내: 이 글의 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다.
※ 비공식 안내: 피클 공식 페이지가 아닌 초대 방법을 정리한 개인 안내 페이지입니다. 요금·지원 언어·티켓 조건은 앱 화면이 기준입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C2. 브라이트네트웍스 서비스 공유

- **URL**: https://blog.brightnetworks.kr/showcase
- **HTTP 실측**: 200 · 514,025B (2026-12-31 04:21 KST)
- **계정·조건**: 없음 — 회원가입 없이 '서비스 공유하기' 버튼 또는 REST API(POST /api/showcase)
- **규정 원문(발췌)**: 페이지: '직접 만든 서비스도, 써 보고 좋았던 서비스도 올려 주세요. AI 서비스가 아니어도 됩니다.' / FAQ: '등록은 무료인가요? 네, 무료입니다. 회원가입 없이 서비스 공유하기 버튼이나 REST API로 바로 올릴 수 있습니다.' / '내가 만들지 않은 서비스를 올려도 되나요? 네. 등록할 때 추천하는 서비스를 고르면 됩니다.' — 근거: https://blog.brightnetworks.kr/showcase
- **게시 방법**: 웹 '서비스 공유하기' 폼: 이름·주소·한 줄 소개·설명·분류(생산성)·관계(직접 만든 서비스/추천하는 서비스). 또는 API JSON(title·tagline·description·serviceUrl·makerName·relation·category). 수정 토큰(editToken) 1회 발급.
- **대상·유입 방식**: 한국 AI·웹 서비스를 찾아보고 별점·리뷰를 남기는 방문자. 현재 64개 서비스 공개, 최신 등록 2026.12.31(오늘).
- **도달**: 중간 — 인기 순위(조회+사람 별점)·상세 페이지·댓글·평가. '피클 AI'로 만든 서비스가 이미 여럿 등록돼 있어 거부 사례 없음.
- **주의**: 우리 페이지는 피클 공식이 아닌 '초대 안내 페이지'이므로 설명 첫 줄에 비공식 안내임을 명시. 같은 URL 중복 등록 금지.

**복붙 초안**

- 제목: `피클(Pickle) 초대 코드 안내 — 무료 한국어 AI 비서, 시작 전 확인할 것`
- 분류/위치: 생산성
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
피클(Pickle)은 말로 부탁하면 예약 확인·배송 조회·일정 정리처럼 전화가 필요한 잔일을 대신 처리해 주는 한국어 AI 비서입니다. 이 페이지는 초대 링크로 무료로 시작하는 3단계와 초기화 티켓 혜택, 자주 묻는 질문을 정리한 비공식 안내 페이지입니다.

· 가입비·구독료 0원, 카드 등록 없음
· 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓(장수·조건은 앱 초대 화면 기준)
· 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화. 전체 초기화 티켓은 그날 사용량을 0%로 되돌리며 유효기간 없음
· 아이폰·안드로이드 휴대폰 앱, 맥·윈도우 컴퓨터 앱 지원(웹 버전 없음)

※ 대가성 안내: 이 링크로 가입을 마치면 링크를 공유한 사람도 같은 티켓 혜택을 받습니다.
※ 비공식 안내: 피클 공식 페이지가 아닙니다. 요금·지원 언어·티켓 조건은 앱 화면이 기준입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C3. 여울 게임터 홍보 게시판

- **URL**: https://yeoulgame.com/board/promo · 글쓰기/안내: https://yeoulgame.com/board/promo/write
- **HTTP 실측**: 200 · 93,159B (2026-12-31 04:21 KST) / 하위 write https://yeoulgame.com/board/promo/write 200
- **계정·조건**: 없음 — 가입 없이 닉네임+삭제용 비밀번호만(글쓰기 페이지: '가입 없이 바로 쓸 수 있습니다. 비밀번호는 나중에 이 글을 지울 때만 씁니다.')
- **규정 원문(발췌)**: 게시판 안내: '내가 만든 것을 알리는 자리입니다. 게임이 아니어도 됩니다. 도배와 성인물·불법물만 아니면 됩니다.' — 근거: https://yeoulgame.com/board/promo
- **게시 방법**: 글쓰기(/board/promo/write): 제목·본문·닉네임('피클안내' 권장)·삭제용 비밀번호 입력 → 올리기. 1회만 게시(도배 금지).
- **대상·유입 방식**: 게임·사이드 프로젝트 홍보글이 올라오는 소규모 게시판. 최근 피클 초대글이 잦아 조회 1~8회 수준.
- **도달**: 낮음 — 즉시 게시 가능하지만 실제 유입은 적음. 보조 채널.
- **주의**: 도배 금지: 같은 글 반복·여러 번 게시 금지. 삭제용 비밀번호를 적어 두고, 문제 시 직접 삭제.

**복붙 초안**

- 제목: `피클(Pickle) AI 비서 초대 코드 정리 — 무료로 시작하는 3단계와 초기화 티켓`
- 분류/위치: 홍보
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
피클(Pickle)은 말로 부탁하면 예약 확인·배송 조회·일정 정리 같은 잔일을 대신 챙겨 주는 한국어 AI 비서입니다. 초대 링크로 가입하는 방법과 초기화 티켓 정리를 짧게 적어 둡니다.

· 앱을 먼저 설치하지 말고 초대 링크 → [가입하기] → 안내에 따라 가입 완료 (가입을 끝까지 마쳐야 연결됩니다)
· 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓 (장수는 앱 초대 화면 기준)
· 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화. 전체 초기화 티켓은 그날 사용량을 0%로 되돌리고, 유효기간은 없음
· 가입비·구독료 없음, 카드 등록 없음. 아이폰·안드로이드·맥·윈도우 앱 지원(웹 버전 없음)

※ 대가성 안내: 이 링크로 가입을 마치면 글쓴이와 가입자 모두 전체 초기화 티켓을 받습니다.
※ 비공식 안내: 피클 공식 페이지가 아닌 개인 정리 글입니다. 조건은 앱 초대 화면 기준입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C4. justdrop

- **URL**: https://justdrop.party/ · 글쓰기/안내: https://justdrop.party/about
- **HTTP 실측**: 200 · 104,327B (2026-12-31 04:21 KST) / 하위 about https://justdrop.party/about 200
- **계정·조건**: 없음 — '가입은 없어요. 링크를 붙여넣으면 바로 올라가고… 봇 확인을 통과하면 바로 올라가요.' 짧은 시간 내 등록 개수 한도 있음.
- **규정 원문(발췌)**: 안내(/about): '링크된 콘텐츠는 제작자의 것이에요.' 가입 없이 익명. 게시판 댓글은 글자만 쓰고 바깥 링크 불가. 이미 올라온 링크면 중복 등록 없이 기존 드롭을 보여 줌. — 근거: https://justdrop.party/about
- **게시 방법**: 홈에서 링크(https://dpick.net/pickle/wnf8f434xm4n 또는 복구 후 /invite-code/) 붙여넣기 → 봇 확인 → 종류 '웹'·카테고리 '생산성' 선택 → 공개. 주인 키(1회 표시) 보관.
- **대상·유입 방식**: AI로 만든 웹·앱을 모아 보는 방문자. 누적 조회 2,413회, 최신 글 5시간 전(04:12 KST 기준).
- **도달**: 낮음~중간 — 바로 게시, 조회 수 적음. 링크 색인·백링크 보조.
- **주의**: 봇 확인·등록 한도가 있으니 수동으로 1회만. 이미 같은 도메인이 올라와 있는지 먼저 확인.

**복붙 초안**

- 제목: `피클(Pickle) 초대 코드 안내 — 무료 AI 비서 시작 3단계와 초기화 티켓`
- 분류/위치: 생산성
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
게시판(익명, 바깥 링크 불가) 한 줄 메모용:
피클(Pickle) 초대 코드 안내 페이지입니다. 말로 부탁하면 예약 확인·배송 조회·일정 정리까지 챙겨 주는 한국어 AI 비서를 무료로 시작하는 3단계와 초기화 티켓 혜택(가입 시 양쪽에 전체 초기화 티켓, 하루 사용량은 매일 04:00 KST 초기화)을 정리했습니다. 대가성 안내: 이 링크로 가입을 마치면 링크를 공유한 사람도 같은 혜택을 받습니다. 피클 공식 페이지가 아닌 비공식 안내입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C5. 클리앙 초대장 모음

- **URL**: https://www.clien.net/service/board/invite · 글쓰기/안내: https://www.clien.net/service/board/invite?tag=service%3Apickle
- **HTTP 실측**: 200 · 92,911B (2026-12-31 04:21 KST) / 하위 rule https://www.clien.net/service/board/rule/19309745 200
- **계정·조건**: Clien 계정 + 이메일 인증 필요(글쓰기 제한 안내 있음)
- **규정 원문(발췌)**: 게시판 이용규칙(공지 19309745, 2026-12-17): '본인이 받은 초대만' / '받는 사람에게 가입 자격을 주거나 이용량처럼 그 서비스 안에서만 쓰는 혜택을 주는 초대만' / 올릴 수 없는 글: 현금·포인트·상품권 등 현금성 혜택, 구걸·사고팔기·교환, 서비스 관계자의 글, '수수료를 받는 제휴 링크, 여러 초대를 모아 둔 외부 페이지 링크' / '한 사람이 서비스마다 글을 하나만' / '링크는 서비스가 공식으로 안내하는 것을 올려 주세요.' — 근거: https://www.clien.net/service/board/rule/19309745
- **게시 방법**: 로그인 → 초대장 모음 게시판 글쓰기 → 토픽 '피클' 선택 → 제목·본문에 공식 초대 링크(https://pickle.com/i/WNF8F434XM4N)만. /invite-code/·dpick 링크는 규칙상 넣지 않음. 마감되면 글 수정 또는 새 글.
- **대상·유입 방식**: 피클·뮤즈 초대를 실제로 찾는 국내 이용자. 2026-12-31 01:52 기준 '피클' 토픽 글 34건, 최신 글이 하루 5~15건씩 올라오며 조회 38~145회.
- **도달**: 높음(국내 초대 채널 중 최고) — 다만 공식 초대 링크 전용이라 /invite-code/ 페이지뷰가 아니라 초대 가입 전환에 직접 기여.
- **주의**: ① 외부 모음 페이지 링크 금지 → C안(공식 링크)만 사용. ② 서비스당 글 1개 → 새 초대가 생기면 기존 글 수정. ③ '현금성 혜택' 아님(앱 내 사용량 혜택) 확인. ④ 로그인·이메일 인증은 계정 주인의 동의 필요.

**복붙 초안**

- 제목: `[피클] 초대 링크 공유합니다 (전체 초기화 티켓)`
- 분류/위치: 초대장 모음 · 피클
- URL 필드: `https://pickle.com/i/WNF8F434XM4N`

```text
피클(Pickle) 초대 링크 공유합니다.

이 링크로 가입을 마치면 저와 가입하신 분 모두 전체 초기화 티켓을 받습니다. 지급 장수와 조건은 앱의 초대 화면 안내가 기준입니다.
가입비·구독료는 없고, 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화됩니다.

피클은 말로 부탁하면 예약 확인·배송 조회·일정 정리 같은 잔일을 대신 챙겨 주는 한국어 AI 비서입니다.

※ 대가성 안내: 이 링크로 가입을 마치면 글쓴이와 가입한 분 모두 전체 초기화 티켓을 받습니다.
※ 비공식 안내: 피클 공식 페이지가 아닌 개인 안내 글입니다.

링크: https://pickle.com/i/WNF8F434XM4N
```

- 링크 1줄(공식 링크 전용): [가입하기](https://pickle.com/i/WNF8F434XM4N) · 즉시 대체 B안(https://dpick.net/pickle/wnf8f434xm4n)과 A안(https://ai-pickle.github.io/invite-code/)은 '외부 모음 페이지 링크 금지' 규정 때문에 이 게시판에서는 사용 금지

### C6. 드림보트 (Dreamboat)

- **URL**: https://dreamboat.kr/
- **HTTP 실측**: 200 · 249,163B (2026-12-31 04:21 KST)
- **계정·조건**: 이메일 또는 Google 가입·로그인 필요
- **규정 원문(발췌)**: '한국에서 혼자, 또는 둘셋이 만든 앱·서비스·게임을 올리면 대신 홍보해 드려요. 무료예요.' '이메일이나 구글로 가입하고 이름과 설명, 사진, 링크를 넣으면 끝.' '개발 일지 2곳에 피드백을 남기면 운영팀이 소개 글을 쓰고 구글·네이버·AI 검색에 잡히도록 정리해요.' 직접 올린 사람 992명·프로젝트 1,601개(04:12 KST). — 근거: https://dreamboat.kr/
- **게시 방법**: 가입 → '내 프로젝트 올리기': 이름·설명·사진·링크(B안 또는 복구 후 A안)·카테고리(생활 AI/생산성). 등록 후 다른 프로젝트 2곳에 피드백을 남기면 운영팀 소개 글 지원.
- **대상·유입 방식**: 한국 1인·소규모 메이커와 그 서비스를 찾는 방문자. 운영팀이 소개 글을 써 주고 검색에 정리.
- **도달**: 중간 — 검색·AI 검색 노출 + 홈 노출. 단, 심사에서 '초대 안내 페이지'가 반려될 수 있음.
- **주의**: 반려 가능성 있음(정직하게 '비공식 초대 안내 페이지'로 기재). 반려되면 재시도하지 말고 기록만. 로그인·가입은 계정 주인 동의 필요.

**복붙 초안**

- 제목: `피클 초대 코드 안내 — 무료 한국어 AI 비서, 시작 전 확인할 것`
- 분류/위치: 생활 AI
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
피클(Pickle) 초대 코드로 무료 가입하는 방법을 정리한 비공식 안내 페이지예요.

피클은 말로 부탁하면 예약 확인·배송 조회·일정 정리처럼 전화가 필요한 잔일을 대신 챙겨 주는 한국어 AI 비서입니다. 이 페이지의 [가입하기] 버튼으로 시작하면 초대가 연결되고, 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받아요(장수·조건은 앱 초대 화면 기준). 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화되고, 가입비·구독료는 없어요.

대가성 안내: 이 링크로 가입을 마치면 링크를 공유한 사람도 같은 혜택을 받아요.
피클 공식 페이지가 아닌 비공식 안내 페이지입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C7. 더홍보 (thehongbo)

- **URL**: https://www.thehongbo.com/ · 글쓰기/안내: https://www.thehongbo.com/write
- **HTTP 실측**: 200 · 601,956B (2026-12-31 04:21 KST) / 하위 write https://www.thehongbo.com/write 200
- **계정·조건**: 회원가입·로그인 필요(메타 설명: '회원가입 후 글 한 번이면 끝')
- **규정 원문(발췌)**: 운영정책(시행 2026-11-09): '누구나 무료로 앱·사이트·가게·상품·서비스·콘텐츠를 홍보할 수 있는 공간입니다.' 금지: 불법 상품·사기·피싱·성인물·도박·타인 사칭·도배·자동 스팸·권리 침해. '실제 혜택이나 이용 가능한 서비스 안내 없이 단순 가입만 요구하는 서비스', '핵심 설명이 빠진' 홍보는 제한. — 근거: https://www.thehongbo.com/policy
- **게시 방법**: 회원가입 → 글쓰기 → 카테고리 '웹사이트' 또는 'AI 서비스' → 제목·본문·링크(B안/A안). 최신 글 4시간 전까지 활발.
- **대상·유입 방식**: 무료 홍보글을 올리고 찾아보는 방문자·운영자. 카테고리별 최신/인기 노출.
- **도달**: 중간 — 무료 홍보 사이트 다수 방문자, 다만 광고성 글이 많은 게시판.
- **주의**: 운영정책상 '핵심 설명'이 충분해야 함 → 본문을 600자 이상으로, 대가성·비공식 고지 포함. 같은 글 반복 금지. 계정 주인 동의 필요.

**복붙 초안**

- 제목: `피클(Pickle) 초대 코드로 무료 시작 — 한국어 AI 비서 가입 3단계와 초기화 티켓 정리`
- 분류/위치: 웹사이트
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
전화 한 통이 귀찮은 잔일을 말로 맡기는 한국어 AI 비서 '피클(Pickle)'을 무료로 시작하는 방법입니다.

피클은 예약 확인, 배송 조회, 일정 정리처럼 전화·확인이 필요한 일을 부탁하면 연결한 서비스에서 조회하고 정리해 줍니다. 결제·예약처럼 되돌리기 어려운 일은 무엇을 할지 먼저 보여 주고 동의한 범위에서만 진행합니다.

[시작 3단계]
1. 앱을 먼저 설치하지 말고 이 글의 초대 링크를 엽니다.
2. [가입하기] 버튼을 누르고 안내에 따라 가입을 끝까지 마칩니다.
3. 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓이 들어옵니다(장수·조건은 앱 초대 화면 기준).

[알아 둘 것]
· 하루 사용량은 매일 04:00 KST(한국 시간)에 새로 채워집니다.
· 사용량을 다 쓴 날 전체 초기화 티켓을 쓰면 그날 사용량이 0%가 되어 새벽 4시를 기다리지 않고 이어서 쓸 수 있습니다. 유효기간은 없습니다.
· 가입비·구독료 0원, 카드 등록 없음. 아이폰·안드로이드·맥·윈도우 앱 지원(웹 버전 없음).

※ 대가성 안내: 이 글의 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다.
※ 비공식 안내: 피클 공식 페이지가 아닌 초대 방법을 정리한 개인 안내 페이지입니다.

안내 페이지: https://dpick.net/pickle/wnf8f434xm4n
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C8. 프리오 (free5)

- **URL**: https://www.free5.co.kr/free5AD1
- **HTTP 실측**: 200 · 12,486B (2026-12-31 04:21 KST) / 하위 write https://www.free5.co.kr/free5AD1/write 200
- **계정·조건**: 회원가입·로그인 필요(글쓰기 → /member/login?next=/free5AD1/write)
- **규정 원문(발췌)**: 게시판 안내: '업체·상품·서비스를 자유롭게 홍보하는 기본 게시판 · 하루 등록 제한 없음 (같은 글 반복·도배·스팸 제외)'. 사이트 안내: '모든 글은 AI가 검토하며 불법·도배 글은 사전 동의 없이 삭제됩니다.' — 근거: https://www.free5.co.kr/free5AD1
- **게시 방법**: 회원가입·로그인 → 무료 광고 게시판 글쓰기 → 제목·본문·링크(B안/A안) 입력.
- **대상·유입 방식**: 무료 홍보글을 찾아보는 방문자. 누적 글 36,785건, 오늘 00:09 등록 글까지 활발.
- **도달**: 중간 — 카테고리 게시판 노출·검색 색인. 광고 글이 많은 편.
- **주의**: 같은 글 반복·도배 금지. 1회만 게시. 본문에 대가성·비공식 고지 포함. 계정 주인 동의 필요.

**복붙 초안**

- 제목: `[무료] 피클 AI 비서 초대 코드 — 전체 초기화 티켓 받고 시작하는 방법`
- 분류/위치: 무료 광고 게시판
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
피클(Pickle)은 말로 부탁하면 예약 확인·배송 조회·일정 정리 같은 잔일을 대신 챙겨 주는 한국어 AI 비서입니다. 초대 코드로 무료로 시작하는 방법을 정리합니다.

1) 앱을 먼저 설치하지 말고 초대 링크를 먼저 여세요.
2) [가입하기] 버튼으로 시작해 가입을 끝까지 마치면 초대가 연결됩니다.
3) 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓이 들어옵니다(지급 장수는 앱의 초대 화면에 표시).

하루 사용량은 매일 04:00 KST(한국 시간)에 초기화됩니다. 전체 초기화 티켓은 그날 사용량을 0%로 되돌려 새벽 4시를 기다리지 않고 이어서 쓸 수 있으며 유효기간이 없습니다. 가입비·구독료는 없고 카드 등록도 필요 없습니다.

※ 대가성 안내: 이 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다.
※ 비공식 안내: 피클 공식 페이지가 아닌 개인 안내 페이지이며, 조건은 앱 화면이 기준입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C9. 티스토리 블로그

- **URL**: https://www.tistory.com/
- **HTTP 실측**: 200 · 55,684B (2026-12-31 04:21 KST)
- **계정·조건**: 카카오 계정 필요(블로그 개설 후 글 발행)
- **규정 원문(발췌)**: 티스토리 자체 검색 유입용 블로그 플랫폼. 별도 홍보 금지 없음. 광고·제휴 고지는 정보통신망법(경제적 이해관계 표시)에 따라 본문 상단·하단에 표기. 무단복제 금지 — 이 원고는 새로 작성한 원문. — 근거: https://www.tistory.com/
- **게시 방법**: 카카오 로그인 → 블로그 개설 → 글쓰기(제목·본문·이미지 2~3장: AI 연출 이미지 표기) → 공개 발행 → 검색 색인 요청.
- **대상·유입 방식**: 검색 엔진(네이버·다음·구글) '피클 초대 코드 입력 방법' 등 롱테일 검색 사용자. 발행 후 수일~수주에 걸쳐 누적 유입.
- **도달**: 중간~높음(장기) — 검색 유입. 즉시 유입은 아님.
- **주의**: 계정 생성·발행은 계정 주인 동의 필요. 이미지 2~3장(글자·로고·실존인물 0건) 권장. 대가성 고지 본문 상단 표기.

**복붙 초안**

- 제목: `피클 초대 코드 입력 방법 — 초기화 티켓 받는 법과 하루 사용량 04:00 KST 리셋 총정리`
- 분류/위치: 블로그 포스트
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
피클(Pickle)은 말로 부탁하면 예약 확인·배송 조회·일정 정리처럼 전화가 필요한 잔일을 대신 챙겨 주는 한국어 AI 비서입니다. 이 글은 초대 코드로 무료로 시작하는 방법과 초기화 티켓, 하루 사용량 리셋 시간을 정리한 글입니다.

※ 대가성 안내: 이 글의 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 이 글은 피클 공식 페이지가 아닌 비공식 안내입니다.

## 1. 피클 초대 코드, 따로 입력해야 하나요?
아니요. 초대 링크로 들어가 [가입하기] 버튼으로 시작하면 코드를 따로 입력하지 않아도 초대가 연결됩니다. 앱 안에서 코드를 직접 넣는 화면은 앱 버전에 따라 다를 수 있으니 앱의 초대 화면 안내를 기준으로 확인하세요.

## 2. 가입 3단계
1) 앱을 먼저 설치하지 말고 초대 링크를 엽니다.
2) [가입하기] 버튼을 누르고 안내에 따라 가입을 끝까지 마칩니다.
3) 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 지급 장수는 앱의 초대 화면에 표시됩니다.

## 3. 전체 초기화 티켓과 절반 초기화 티켓, 뭐가 다른가요?
- 전체 초기화 티켓: 그날 사용량을 0%로 되돌립니다.
- 절반 초기화 티켓: 사용량을 50% 낮춥니다.
- 초대를 마치면 받는 티켓은 전체 초기화 티켓이고, 쓰지 않은 티켓은 유효기간이 없습니다.

## 4. 하루 사용량은 언제 초기화되나요?
매일 04:00 KST(한국 시간)에 새로 채워집니다. 사용량을 다 쓴 날에는 전체 초기화 티켓으로 그날 사용량을 0%로 되돌리면 새벽 4시를 기다리지 않고 바로 이어서 쓸 수 있습니다.

## 5. 어떤 기기에서 되나요?
아이폰·안드로이드 휴대폰 앱과 맥·윈도우 컴퓨터 앱을 지원하며, 웹 버전은 없습니다. 가입비·구독료는 없고 카드 등록도 필요 없습니다.

## 6. 자주 묻는 질문
- 이미 가입했는데 나중에 코드를 넣을 수 있나요? 초대 혜택은 이 페이지의 가입하기 버튼으로 시작해 가입을 끝까지 마쳐야 연결됩니다. 기존 계정에서 코드를 추가할 수 있는지는 앱의 초대 화면 안내를 확인하세요.
- 초대 링크가 열리지 않으면? 링크를 다시 열어 가입을 끝까지 마쳤는지 확인하고, 다른 브라우저나 앱에서 한 번 더 시도해 보세요.
- 초대 링크로 여러 명이 가입하면? 가입을 마친 친구가 생길 때마다 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다.

※ 비공식 안내: 피클 공식 페이지가 아닌 초대 방법을 정리한 개인 안내 글입니다. 요금·지원 언어·티켓 조건은 앱 화면이 기준입니다.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### C10. WordPress.com 블로그 (영문)

- **URL**: https://wordpress.com/
- **HTTP 실측**: 200 · 371,670B (2026-12-31 04:21 KST)
- **계정·조건**: WordPress.com 계정(이메일) 필요 — 무료 플랜
- **규정 원문(발췌)**: WordPress.com 무료 블로그. 자체 광고·홍보 금지 없음. FTC식 대가성 고지(disclosure) 본문 상단 표기. 원문 새로 작성(무단복제 금지). — 근거: https://wordpress.com/
- **게시 방법**: 무료 블로그 개설 → 글쓰기 → 공개 발행 → 검색 색인 요청.
- **대상·유입 방식**: 영문 검색 이용자('pickle invite code', 'pickle reset ticket', 'pickle ai assistant'). 즉시보다 장기 검색 유입.
- **도달**: 낮음~중간(장기) — 영문 롱테일. WNF8 페이지의 영문 FAQ(이 팩 2.4)와 같은 문구 사용 가능.
- **주의**: 계정 생성·발행은 계정 주인 동의 필요. 영문 페이지(현재 /invite-code/는 한국어만)는 없으므로 링크는 B안(영문 없음)·A안(한국어 페이지) 중 선택 — 영문 독자에게는 A/B 모두 한국어 페이지임을 안내.

**복붙 초안**

- 제목: `Pickle Invite Code (2026): How to Sign Up and Get a Full Reset Ticket`
- 분류/위치: English blog post
- URL 필드: `https://dpick.net/pickle/wnf8f434xm4n`

```text
Pickle is a Korean AI assistant that takes spoken requests and handles the errands that usually need a phone call: checking a reservation, tracking a delivery, or tidying up your schedule for the day.

Disclosure: if you finish signing up through a link in this post, both you and the person who shared the link receive full reset tickets. This is an unofficial guide, not Pickle's official page; the app's invite screen is the source of truth for ticket counts and terms.

## How to sign up with an invite link
1. Do not install the app first. Open the invite link.
2. Tap the Sign up button and finish signing up as guided.
3. When you finish, both you and the person who invited you receive full reset tickets.

## Full reset ticket vs. half reset ticket
- Full reset ticket: resets today's usage to 0%.
- Half reset ticket: lowers usage by 50%.
- The invite reward is a full reset ticket, and unused tickets do not expire.

## When does the daily limit reset?
Your daily usage limit resets every day at 04:00 KST (Korea Standard Time). If you run out earlier, a full reset ticket brings today's usage back to 0% so you can keep going.

## Which devices are supported?
Pickle has iPhone and Android phone apps and Mac and Windows computer apps. There is no web version. There is no sign-up fee or subscription, and no card is required.

## FAQ
- Do I need to enter the code separately? No. Starting from the Sign up button on the invite page is enough.
- Already using Pickle? Whether an existing account can add a code later is explained on the app's invite screen (Earn reset tickets).
- The link will not open? Reopen it and make sure you finished signing up, then try once more in another browser or in the app.
```

- 링크 1줄 교체 옵션 — 지금 바로(B안): [피클 초대 코드 안내 보기](https://dpick.net/pickle/wnf8f434xm4n) · 복구 후(A안): [피클 초대 코드 안내 보기](https://ai-pickle.github.io/invite-code/)

### 예비 후보 (HTTP 200 실측 · 이번 라운드 비권장 사유)

| # | 채널 | URL | HTTP | 계정 | 사유 |
|---|---|---|---:|---|---|
| R1 | DevElif | https://develif.com/add | - | 없음 | 영문 무료 디렉터리, 즉시 게시·dofollow. 사람 유입 거의 없음(검토 없는 디렉터리). 보조. |
| R2 | LaunchFree.io | https://launchfree.io/submit.html | - | 없음(Cloudflare 확인) | AI 툴 런치 디렉터리. '초대 안내 페이지'는 AI 툴 성격이 약해 반려 가능. |
| R3 | Ignlab Launch | https://launch.ignlab.net/submit.html | - | 없음 | 18,600+ 툴 디렉터리. 회사/제품 페이지 URL 예시는 허용하나 초대 랜딩은 반려 가능. |
| R4 | Share Your Startup | https://shareyourstartup.com/submit.html | - | 없음(이메일) | 무료는 7일+ 대기. 영문. |
| R5 | Post Your Build Ideas | https://postyourbuildideas.com/launch | - | 없음(이메일 확인) | 하루 15건 무료 슬롯. 배지 조건 없이 가능. 영문. |
| R6 | TikuLaunch | https://tikulaunch.com/submit | - | 없음 | 규정에 'affiliate doorway pages' 반려 명시 → 우리 초대 랜딩은 반려 위험 높음. 권장 안 함. |
| R7 | saaskr | https://saaskr.com/ | - | 폼 등록 무료(로그인 없이 양식) | 한국 SaaS 디렉터리. 초대 안내 페이지는 SaaS가 아니라 반려 위험. 권장 안 함. |
| R8 | 세느루 SAENRU | https://saenru.com/ | - | 네이버 폼 | AI로 만든 프로젝트 런칭 플랫폼. 비공식 초대 안내 페이지는 성격 불일치. |
| R9 | 쇼들리 SHOWDLY | https://showdly.com/ | - | 로그인 필요 | AI 활용 작품 쇼케이스. 초대 안내 페이지는 반려 가능. |
| R10 | 바이브크루 VibeCrew | https://vibecrew.kr/ | - | 회원가입·로그인 | 앱소개 게시판. 초대 안내 페이지보다 앱·서비스 대상. |
| R11 | Sidedock | https://sidedock.io/ | - | 로그인 필요 | 한국 메이커 제품 등록. 1~3일 심사. 초대 안내 페이지 반려 가능. |
| R12 | 검은망고 | https://www.mangomarket.ai.kr/submit | - | 카카오·네이버·구글 로그인 | 5,931개 서비스. '피클 (Pickle AI)' 공식 항목이 이미 있어 중복·상표 혼동 위험. 등록 시 '피클 초대 안내' 별도 이름 필요. |
| R13 | 자랑 jarang | https://www.jarang.app/submit | - | 로그인 필요 | 제품 등록·회전 노출. 초대 안내 페이지 반려 가능. |
| R14 | 셀팡 홍보게시판 | https://sellpang.net/promo | - | 회원가입·로그인(쓰기 → /login) | 무료 홍보 게시판. C7·C8과 같은 성격이라 중복 게시 불필요. |
| R15 | Tumblr | https://www.tumblr.com/ | - | 계정 필요 | 영문 블로그. C10과 중복 성격. |
| R16 | HackerNoon | https://hackernoon.com/ | - | 계정 필요 | 영문 테크 매체 기고. 심사·품질 기준 높음. |
| R17 | Flipboard | https://flipboard.com/ | - | 계정 필요 | 매거진 큐레이션. 계정 필요. |
| R18 | Bluesky | https://bsky.app/ | - | 계정 필요 | SNS. 운영 계정 없음 → 신규 계정 필요. |
| R19 | Mastodon | https://mastodon.social/ | - | 계정 필요 | SNS. 운영 계정 없음. |
| R20 | Threads @dpick_today | https://www.threads.com/@dpick_today | - | 기존 운영 계정 | 3절 '균형 유입 원고'로 처리. |
| R21 | 네이버 블로그 dpick-net | https://blog.naver.com/dpick-net | - | 기존 운영 계정 | 3절 '균형 유입 원고'로 처리. |

---

## 2. `/invite-code/` 라이브 진단 + 롱테일 키워드·FAQ·JSON-LD·CTA 보강안

### 2.1 라이브 실측 (2026-12-31 04:11 KST)

| 페이지 | HTTP | 크기 | WNF8… | FCN9… | FZTW… | CTA href | FAQ | dateModified | 역할 |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| `/` | 200 | 34,259B | 0 | 8 | 0 | FCN9P2HT3QDN×7 | 5 | - | 브랜드·종합 허브 — '피클 AI', '피클 초대 링크' 검색 의도. 쿠키 CTA 7곳 모두 FCN9. |
| `/invite-code/` | 200 | 21,395B | 0 | 6 | 0 | FCN9P2HT3QDN×6, WNF8F434XM4N×0, FZTWTR6BV69N×0 | 6 | 2026-12-30 | 초대 코드·입력·가입 방법 — '피클 초대 코드', '초대 코드 입력' 검색 의도. |
| `/invite-share/` | 200 | 24,686B | 0 | 6 | 0 | FCN9P2HT3QDN×6, FZTWTR6BV69N×0 | 7 | - | 초대 코드 나눔·공유 — '초대 코드 나눔', '초대 코드 공유' 검색 의도. CTA 6곳 모두 FCN9(원래 FZTW여야 함). |

- `/invite-code/` sha256: `6526000fd98e3840b5c3e090ac1b527bc279a5cf87f260a8ce947715ae6948ea`
- title: `피클 초대 코드로 바로 가입 — 버튼 한 번이면 끝 | 피클`
- description: 피클 초대 코드로 바로 가입하는 방법을 정리했습니다. 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 가입 방법과 자주 묻는 질문.
- canonical: https://ai-pickle.github.io/invite-code/ · robots: index,follow,max-image-preview:large · hreflang 없음
- JSON-LD: WebPage, BreadcrumbList, HowTo, FAQPage · FAQ 6문항 · HowTo 3단계
- CTA href 6곳: nav 가입하기 / invite-card 가입하기 / poster-card 포스터 / final 가입하기 / footer 가입하기 / sticky-cta 가입하기 · target/rel 없음 6곳
- 하단 dpick 링크: https://dpick.net/pickle/fcn9p2ht3qdn (WNF8 페이지에는 wnf8f434xm4n이어야 함)
- sitemap: 20 URL · /invite-code/ lastmod 2026-12-30

### 2.2 진단 (P0 → P2)

**P0 (게시 차단)**

- 게시 차단 사유: /invite-code/ 라이브 HTML에 WNF8F434XM4N이 0회, FCN9P2HT3QDN이 6회(CTA href 6곳 전부). 2026-12-30 커밋(대표 초대 링크 1순위 통일) 이후 이 페이지도 FCN9으로 덮어써진 상태로 실측됨. 이 상태에서 /invite-code/를 게시하면 방문자는 FCN9 초대 링크로 가입하게 됨. → 복구 커밋 반영 전 게시 금지, 즉시 대체는 B안·C안.
- 같은 원인으로 /invite-share/도 FZTWTR6BV69N 0회·FCN9P2HT3QDN 6회. 세 페이지가 모두 같은 초대 링크(FCN9)를 쓰면 '각자 페이지' 프로젝트의 코드별 측정이 무의미해짐.
- 두 페이지의 하단 dpick 상세 링크가 https://dpick.net/pickle/fcn9p2ht3qdn으로 되어 있음(복구 시 각각 /pickle/wnf8f434xm4n, /pickle/fztwtr6bv69n으로).

**P1 (이번 보강에서 해결)**

- 시간대 표기 누락 4곳: 본문 혜택 카드 01('새벽 4시 리셋'), FAQ '티켓은 언제 쓰면 되나요?' 답, 같은 FAQ의 JSON-LD answer, 푸터 최신 확인 문구('매일 새벽 4시') → 모두 '매일 04:00 KST(한국 시간)'로 병기 필요.
- FAQ 6문항뿐 — 검색 수요가 큰 '입력 칸/어디에 입력', '기존 가입자', '링크 오류', 'PC·모바일', '전체 vs 절반 티켓', '리셋 시각', '티켓 사용·자동 사용', '여러 명 초대' 8개가 비어 있음.
- HowTo 3단계는 있지만 단계별 url 앵커가 없고, 3단계 본문에 티켓 종류·리셋 시각 언급이 없음.
- CTA 6곳에 target/rel 속성 없음(같은 사이트의 invite-share는 target="_blank" rel="noopener noreferrer"). 대가성 표기가 있는 만큼 rel="sponsored noopener noreferrer" + target="_blank" 권장.
- title·description에 '입력'·'티켓 받는 법'·'04:00 KST' 등 롱테일 단서가 없어 현재 title은 '버튼 한 번' 소구만 담음.

**P2 (여유 있으면)**

- dateModified 2026-12-30 그대로 → 복구·FAQ 반영 시 2026-12-31로 갱신하고 sitemap lastmod도 함께 갱신.
- 영문 페이지(/invite-code/en/ 등) 없음·hreflang 없음 — 이 팩의 영문 FAQ 14문항으로 추후 영문 페이지 제작 가능.
- meta keywords 7개는 검색엔진이 거의 쓰지 않지만 네이버·다음 색인 점검용으로 롱테일 3~4개 추가 가능.
- BreadcrumbList 2단계는 유지. /invite-code/ 본문 '활용 가이드 14편' 링크(../#guides)는 200 확인.
- 이미지 poster.png/webp는 그대로 유지. 새 FAQ에 이미지 불필요.

### 2.3 롱테일 키워드 (한국어 18개 + 영문 7개)

| 키워드 | 의도 | 배치 위치 | 수요 추정 | 우선순위 |
|---|---|---|---|---|
| 피클 초대 코드 입력 방법 | 입력·가입 방법 | H2 '가입 3단계' + FAQ Q7 | 높음 | P1 |
| 피클 초대코드 입력 칸 | 입력 UI 혼란 | FAQ Q7 | 중간 | P1 |
| 피클 초대 코드 어디에 입력 | 입력 위치 | FAQ Q7 · HowTo 1단계 | 중간 | P1 |
| 피클 초대 코드 입력 안 됨 | 오류 해결 | FAQ Q9 | 낮음 | P2 |
| 피클 초대 링크 안 열림 | 오류 해결 | FAQ Q9 | 낮음 | P2 |
| 피클 이미 가입했는데 초대 코드 | 기존 사용자 | FAQ Q8 | 낮음 | P2 |
| 피클 초기화 티켓 받는 법 | 혜택 | H2 '초대 코드 하나로 티켓이 양쪽에' + FAQ | 높음 | P1 |
| 피클 전체 초기화 티켓 절반 차이 | 티켓 종류 | FAQ Q11 | 중간 | P1 |
| 피클 하루 사용량 초기화 시간 | 리셋 시각 | FAQ Q12 (04:00 KST) | 중간 | P1 |
| 피클 새벽 4시 리셋 | 리셋 시각 | 혜택 카드 01 · FAQ Q12 | 중간 | P2 |
| 피클 무료 사용법 | 시작 가이드 | 히어로 리드 · 3단계 | 중간 | P2 |
| 피클 PC 윈도우 맥 가입 | 기기 지원 | FAQ Q10 | 중간 | P2 |
| 피클 아이폰 안드로이드 가입 | 기기 지원 | FAQ Q10 | 중간 | P2 |
| 피클 초대 링크 여러 명 | 초대 인원 | FAQ Q14 | 낮음 | P2 |
| 피클 티켓 자동 사용 | 티켓 사용법 | FAQ Q13 | 낮음 | P2 |
| 피클 티켓 유효기간 | 티켓 조건 | FAQ Q4·Q13 | 중간 | P2 |
| 피클 초대 코드 2026 | 최신성 | dateModified 2026-12-31 · 푸터 최신 확인 | 낮음 | P3 |
| 피클 AI 비서 초대 코드 | 브랜드+초대 | title·H1 (브랜드명 포함) | 중간 | P2 |

영문:

| keyword | placement | est | priority |
|---|---|---|---|
| pickle invite code how to enter | HowTo + FAQ Q7 | 중간 | P1 |
| pickle invite link expired | FAQ Q9 | 낮음 | P2 |
| pickle reset ticket full half difference | FAQ Q11 | 중간 | P1 |
| pickle daily limit reset time 4am kst | FAQ Q12 | 중간 | P1 |
| pickle ai sign up mac windows | FAQ Q10 | 낮음 | P2 |
| pickle invite code already registered | FAQ Q8 | 낮음 | P2 |
| pickle ai assistant free invite code | H1/lead | 중간 | P2 |

### 2.4 추가 FAQ 8문항 (한/영) — 기존 6문항에 이어 총 14문항

**Q7. 초대 코드 입력 칸이 안 보여요. 어디에 입력하나요?**
A. 이 페이지의 가입하기 버튼으로 가입을 시작하면 초대 코드를 따로 입력할 필요 없이 연결됩니다. 앱 안에서 코드를 직접 넣는 화면은 앱 버전에 따라 다를 수 있으니, 앱의 초대 화면 안내를 기준으로 확인해 주세요.

- EN: **I don't see a field to enter the invite code. Where do I enter it?** — You don't need to type a code separately: tap the Sign up button on this page and the invite is applied when you finish signing up. If the app shows a code field, follow the instructions on the app's invite screen.

**Q8. 이미 피클을 쓰고 있는데, 나중에 초대 코드를 넣을 수 있나요?**
A. 초대 혜택은 이 페이지의 가입하기 버튼으로 가입을 시작해 끝까지 마쳐야 연결됩니다. 이미 가입을 마친 계정에서 코드를 추가로 넣을 수 있는지는 앱의 초대 화면(초기화 티켓 획득하기) 안내를 확인해 주세요.

- EN: **I already use Pickle. Can I add an invite code later?** — Invite rewards are linked when you start from the Sign up button on this page and finish signing up. Whether an existing account can add a code later is explained on the app's invite screen (Earn reset tickets).

**Q9. 초대 링크가 열리지 않거나 이미 사용할 수 없다고 나오면 어떻게 하나요?**
A. 링크를 다시 열어 가입을 끝까지 마쳤는지 확인하고, 다른 브라우저나 앱에서 한 번 더 시도해 보세요. 그래도 문제가 계속되면 앱의 초대 화면 안내를 확인해 주세요.

- EN: **The invite link won't open, or it says it can no longer be used. What should I do?** — Open the link again and check that you finished signing up, then try once more in another browser or in the app. If it still doesn't work, check the guidance on the app's invite screen.

**Q10. PC(맥·윈도우)나 아이폰·안드로이드에서도 가입할 수 있나요?**
A. 네. 피클은 아이폰·안드로이드 휴대폰 앱과 맥·윈도우 컴퓨터 앱을 지원하며, 웹 버전은 없습니다. 이 페이지의 가입하기 버튼은 폰·맥·윈도우 모두 같은 방식으로 시작합니다.

- EN: **Can I sign up on a PC (Mac or Windows) or on an iPhone or Android phone?** — Yes. Pickle has iPhone and Android phone apps and Mac and Windows computer apps; there is no web version. The Sign up button on this page starts the same way on phone, Mac and Windows.

**Q11. 전체 초기화 티켓과 절반 초기화 티켓은 어떻게 다른가요?**
A. 전체 초기화 티켓은 그날 사용량을 0%로 되돌리고, 절반 초기화 티켓은 사용량을 50% 낮춥니다. 초대를 마치면 받는 티켓은 전체 초기화 티켓입니다. 지급 장수는 앱의 초대 화면에 표시됩니다.

- EN: **What is the difference between a full reset ticket and a half reset ticket?** — A full reset ticket resets today's usage to 0%, while a half reset ticket lowers it by 50%. The ticket you receive from an invite is a full reset ticket. The number of tickets is shown on the app's invite screen.

**Q12. 하루 사용량은 언제 다시 채워지나요?**
A. 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화됩니다. 사용량을 다 쓴 날에는 전체 초기화 티켓을 써서 그날 사용량을 0%로 되돌리면 새벽 4시를 기다리지 않고 바로 이어서 쓸 수 있습니다.

- EN: **When does the daily usage limit reset?** — The daily usage limit resets every day at 04:00 KST (Korea Standard Time). If you have used up your daily usage, a full reset ticket brings it back to 0% so you can keep going without waiting until 4 a.m.

**Q13. 티켓은 어떻게 쓰나요? 자동으로 쓰이기도 하나요?**
A. 앱의 사용량 화면에서 초기화 티켓을 직접 사용할 수 있고, 자동 사용 설정에서 '초기화 티켓을 자동으로 사용'과 티켓 사용 순서(절반 티켓 우선·전체 티켓 우선)를 고를 수 있습니다. 쓰지 않은 티켓은 유효기간이 없습니다.

- EN: **How do I use a ticket? Can it be used automatically?** — You can use a reset ticket directly on the Usage screen in the app, or turn on automatic use in the auto-use settings and choose the ticket order (half tickets first or full tickets first). Unused tickets do not expire.

**Q14. 초대 링크로 여러 명이 가입하면 어떻게 되나요?**
A. 초대 링크로 가입을 마친 사람이 생길 때마다 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 지급 장수와 조건은 앱의 초대 화면 안내를 기준으로 확인해 주세요.

- EN: **What happens if several friends join with my invite link?** — Each time a friend joins with your invite link and finishes signing up, both you and your friend receive full reset tickets. Check the app's invite screen for the number of tickets and the conditions.

기존 6문항 영문(추후 영문 페이지용):

1. **Do I need to enter the invite code separately?** — No. Tapping the Sign up button on this page is enough. There is nothing to type in.
2. **Who gets tickets when I sign up through an invite link?** — Both the person who invited you and you receive full reset tickets. Installing the app from the app store alone does not include this benefit.
3. **How many tickets do I get?** — The number is shown on the app's invite screen. This page does not promise a fixed number; please check the app guidance.
4. **When should I use the ticket?** — It is for continuing right away on a day when you have used up your daily limit, without waiting for the daily 04:00 KST (Korea Standard Time) reset. Unused tickets do not expire, so you can save them for when you need them.
5. **Is there a sign-up fee or subscription?** — No. Pickle is free with no sign-up fee or subscription, and inviting is free. You never have to buy tickets separately.
6. **Is this an official Pickle page?** — No. This is an unofficial page that explains an invite code. Check the app for official information and the latest terms.

### 2.5 본문 카피 패치 (04:00 KST 병기)

| 위치 | 지금 | 바꿀 문구 |
|---|---|---|
| 본문 · 혜택 카드 01 (전체 초기화 티켓) | 하루 사용량을 다 쓴 날, 새벽 4시 리셋을 기다리지 않고 하루 사용량을 0%로 되돌려 바로 이어서 씁니다. | 하루 사용량을 다 쓴 날, 매일 04:00 KST(한국 시간) 리셋을 기다리지 않고 하루 사용량을 0%로 되돌려 바로 이어서 씁니다. |
| 본문 FAQ · 티켓은 언제 쓰면 되나요? (답) | 하루 사용량을 다 쓴 날 <b>새벽 4시 리셋</b>을 기다리지 않고 바로 이어서 쓰는 티켓입니다. 유효기간이 없어 아껴뒀다 급할 때만 써도 됩니다. | 하루 사용량을 다 쓴 날 <b>매일 04:00 KST(한국 시간) 리셋</b>을 기다리지 않고 바로 이어서 쓰는 티켓입니다. 유효기간이 없어 아껴뒀다 급할 때만 써도 됩니다. |
| JSON-LD FAQPage · 같은 문항 answer.text | 하루 사용량을 다 쓴 날 새벽 4시 리셋을 기다리지 않고 바로 이어서 쓰는 티켓입니다. 유효기간이 없어 아껴뒀다 급할 때만 써도 됩니다. | 하루 사용량을 다 쓴 날 매일 04:00 KST(한국 시간) 리셋을 기다리지 않고 바로 이어서 쓰는 티켓입니다. 유효기간이 없어 아껴뒀다 급할 때만 써도 됩니다. |
| 푸터 최신 확인 박스 | 하루 사용량은 매일 새벽 4시에 새로 채워집니다. | 하루 사용량은 매일 04:00 KST(한국 시간)에 새로 채워집니다. |

추가 FAQ HTML 블록(8개)은 JSON `faqHtmlBlocks`에 그대로 복사해 `<div class="faq">`의 마지막 `<details>` 뒤에 붙입니다.

### 2.6 JSON-LD 보강안 (FAQPage 14문항 + HowTo)

초대 코드·초대 URL은 JSON-LD 안에 넣지 않는다(현재 JSON-LD에도 없음). 아래 FAQPage는 기존 6문항(답 4번은 04:00 KST로 보정) + 신규 8문항 = 14문항. HowTo는 단계 url 앵커와 '코드 따로 입력 불필요' 문구만 보강. 적용 시 WebPage.dateModified를 2026-12-31로 올리고 sitemap.xml의 /invite-code/ lastmod도 함께 갱신.

- WebPage.dateModified → `2026-12-31` (sitemap lastmod 동시 갱신)
- FAQPage `mainEntity`: 14문항 (아래 JSON `jsonLdPatch.faqPage` 전체 객체·`jsonLdPatch.howTo` 그대로 붙여넣기)
- HowTo 3단계: 단계별 `url` 앵커(#code·#how·#benefit) 추가, 1단계에 '초대 코드를 따로 입력할 필요가 없습니다' 문구 추가
- JSON-LD에는 초대 코드·초대 URL을 넣지 않음(현재도 없음)

### 2.7 CTA·내부 링크 개선안 (3개 페이지 역할 분리 유지)

**복구 체크리스트(게시 전 필수)**

- [ ] P0-1: /invite-code/ 라이브 HTML에서 WNF8F434XM4N이 CTA href 6곳(nav·invite-card·poster-card·final·footer·sticky-cta)에 있는지, FCN9P2HT3QDN은 0회인지 확인
- [ ] P0-2: /invite-code/ 하단 dpick 상세 링크가 https://dpick.net/pickle/wnf8f434xm4n인지 확인(현재 fcn9p2ht3qdn)
- [ ] P0-3: /invite-share/도 FZTWTR6BV69N 6곳·dpick /pickle/fztwtr6bv69n 복구 확인(같은 커밋으로 덮어써짐)

- CTA 속성: 6곳 모두 <a ... href="https://pickle.com/i/WNF8F434XM4N" target="_blank" rel="sponsored noopener noreferrer"> 권장(현재 invite-code는 target/rel 없음, invite-share는 noopener noreferrer만 있음). 대가성 고지가 페이지에 이미 있으므로 sponsored 표기와 일관.

| 페이지 | 코드 | 역할(검색 의도) |
|---|---|---|
| `/` | FCN9P2HT3QDN | 브랜드·종합 허브. '피클 AI', '피클 초대 링크'. 메인에서 /invite-code/·/invite-share/·/muse/로 진입(이미 존재). |
| `/invite-code/` | WNF8F434XM4N | '피클 초대 코드·입력 방법·가입 방법' 전용. HowTo 3단계 + FAQ 14문항. /·/guides 3편·/invite-share/로 내부 링크(이미 그리드·푸터에 존재). |
| `/invite-share/` | FZTWTR6BV69N | '초대 코드 나눔·공유' 전용. 초대받은 사람의 첫 심부름 3가지. /·/guides/invite-guide.html·/muse/로 내부 링크. |

**유지할 내부 링크**

- /guides/pickle-invite-code.html → /invite-code/?ref=guide-invite-code (200, 유지)
- /invite-code/ → ../guides/pickle-signup.html, pickle-reset-ticket.html, pickle-invite-code.html, invite-guide.html, ../muse/, ../invite-share/ (유지)
- 세 페이지 모두 self-canonical 유지 — 서로 canonical을 공유하지 않음(현재 확인됨)

**추가 제안**

- /invite-code/ 본문 3단계 아래(또는 FAQ Q11·Q12 답 끝)에 '티켓 종류가 헷갈리면 → /guides/pickle-reset-ticket.html' 문장형 링크 1개(앵커 텍스트에 '초기화 티켓' 포함, 그리드 중복 링크와 별개로 문맥 링크)
- 홈('/')의 '초대·가입 가이드 4편' 영역에 /invite-code/·/invite-share/ 링크가 있는지 확인(현재 footer·nav에 있음 — 본문 영역 카드로도 1개씩)
- /invite-code/ 푸터의 dpick 링크를 /pickle/wnf8f434xm4n으로 교체(복구 커밋에 포함)

참고: 가이드 4편 본문의 직접 CTA는 FCN9P2HT3QDN 유지(전역 1순위 복귀 유지). WNF8 페이지에서 가이드로 보낸 방문자는 가이드 CTA로 FCN9에 닿을 수 있으므로, 가이드 안에서 /invite-code/ 링크(현재 pickle-invite-code.html만 있음)를 4편 공통 하단에 추가할지는 총괄 판단 필요.

---

## 3. 공개 채널 최신 상태 (2026-12-31 04:15 KST) + 3개 페이지 균형 유입 원고

### 3.1 공개 채널 최신 상태

- **SNS 3채널**: Threads @dpick_today (https://www.threads.com/@dpick_today) · Instagram @dpick_today (https://www.instagram.com/dpick_today) · Facebook 디픽넷 - DPick (https://www.facebook.com/profile.php?id=61598162940744)
- 12-30 13:30 KST 보고 이후 새로 확인된 공개 게시물(Threads):

| 게시 URL | 시각(상대) | 내용 | 확인 |
|---|---|---|---|
| https://www.threads.com/@dpick_today/post/Dhj2amZk5Do | 14h 전(약 12-30 14:00 KST) | 피클 초대 글 — pickle.com/i/FCN9P2HT3QDN 직접 링크(랜딩 페이지 경유 아님) | 개별 게시물 열람 확인 |
| https://www.threads.com/@dpick_today/post/DhkYyrrDnEm | 9h 전(약 12-30 19:00 KST) | MBTI 댓글 유도 글 | 프로필 목록 확인 |
| https://www.threads.com/@dpick_today/post/DhkzpkgjI_T | 5h 전(약 12-30 23:00 KST) | 12-29 미발행분 issue-09(낙산 해넘이) | 프로필 목록 확인 |
| https://www.threads.com/@dpick_today/post/Dhkzn_UDBrl | 5h 전(약 12-30 23:00 KST) | 12-29 미발행분 issue-10(빈 필 신년음악회) | 프로필 목록 확인 |

- 인스타그램 개별 게시물 URL은 비로그인 리다이렉트로 확인 불가. 페이스북은 curl 400(로그인 리다이렉트)로 공개 글 확인 불가(마지막 확인 12-28 1건).
- **네이버 블로그**: 공개 글 1건(최신 2026-12-28 21:20 · '2층 열차로 설경, 산타열차로 겨울동화'…코레일 추천 겨울 기차여행 3선). 임시저장 2편: 피클 초대 링크와 뮤즈 가입코드, 시작 전 확인할 것(임시저장(12-30 12:42 확인), 3장 미첨부) / 디픽넷 생활 계산기 활용법: 비교 전에 확인할 세 가지(임시저장(12-30 18:33), 3장 미첨부)
- 이미지 지원: 네이버 블로그용 실사풍 이미지 3장 중 1장(콘센트 4구) 검수 필요 — 업로드·발행 안 됨
- 서치어드바이저: 수집 요청 내역 확인: /pickle/fcn9p2ht3qdn 12-30 12:38:46, /original 12-29 10:18:59, /calc 10:19:05, /recipe 10:13:53, ai-pickle 가이드 2건 12-30 11:46:38·11:46:53. 중복 신규 요청 0건. 수집 요청은 색인 확정 아님.
- **요약**: 12-30 13:30 KST 보고 이후 새로 확인된 공개 게시 URL은 Threads 4건(초대 글 1건은 FCN9 직접 링크)이며, 네이버 블로그·페이스북 신규 공개 글은 0건. WNF8·FZTW 페이지를 가리키는 공개 글은 아직 0건.

### 3.2 SNS 3종 균형 원고 (스레드·인스타그램·페이스북 — 3개 페이지 각 1편)

게시 전 조건: B·C 페이지는 2026-12-30 커밋으로 초대 링크가 FCN9으로 덮어써진 상태(복구 대기). 복구 확인 전에는 B·C 자리에 아래 replacementBeforeRestore(dpick 상세 페이지)를 넣거나 게시를 보류한다.

#### Threads

**Threads · 페이지 A (A안(메인) — 코드 없음) — https://ai-pickle.github.io/**

```text
예약 확인 전화, 배송 조회, 항공권 가격 확인… 말로 부탁하면 대신 챙겨 주는 한국어 AI 비서 피클(Pickle). 무료로 시작하는 방법과 하는 일을 정리했습니다. 이 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받아요(수량·조건은 앱 초대 화면 기준). 공식 페이지가 아닌 비공식 안내입니다.
https://ai-pickle.github.io/
```

**Threads · 페이지 B (B안(WNF8) — 복구 전에는 dpick.net/pickle/wnf8f434xm4n) — https://ai-pickle.github.io/invite-code/**

```text
피클 초대 코드, 따로 입력할 필요 없어요. 초대 링크 → [가입하기] → 안내대로 가입을 끝까지 마치면 초대가 연결되고, 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다(장수는 앱 초대 화면 기준). 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화돼요. ※ 대가성 안내 포함 · 비공식 안내
https://ai-pickle.github.io/invite-code/
```

**Threads · 페이지 C (C안(FZTW) — 복구 전에는 dpick.net/pickle/fztwtr6bv69n) — https://ai-pickle.github.io/invite-share/**

```text
초대 코드 받았는데 뭐부터 시키지? 피클 가입 순서와 첫날 바로 시켜볼 심부름 3가지를 정리했습니다. 이 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받아요(앱 초대 화면 기준). ※ 대가성 안내 · 비공식 안내
https://ai-pickle.github.io/invite-share/
```

#### Instagram

**Instagram · 페이지 A (A안(메인) — 프로필 링크에 메인 URL) — https://ai-pickle.github.io/**

```text
말 한마디면 예약 확인·배송 조회·일정 정리까지. 한국어 AI 비서 피클(Pickle) 무료로 시작하기.
다음 중 하나면 켜 두면 좋아요 👇
· 전화 예약·운영시간 확인이 매번 미뤄지는 분
· 택배·항공권 일정 확인을 잊는 분
· 일정과 할 일이 여러 앱에 흩어진 분
이 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받아요(장수·조건은 앱 초대 화면 기준). 가입비·구독료 0원.
※ 대가성 안내: 이 링크로 가입 시 링크를 공유한 사람도 같은 티켓 혜택을 받습니다. ※ 비공식 안내 · 피클 공식 페이지 아님
프로필 링크에서 확인하세요.
#피클 #Pickle #AI비서 #생활꼼꼼 #초대코드
```

**Instagram · 페이지 B (B안(WNF8) — 복구 전에는 dpick.net/pickle/wnf8f434xm4n) — https://ai-pickle.github.io/invite-code/**

```text
피클 초대 코드, 입력 칸 찾지 마세요.
초대 링크를 열고 가입하기 버튼만 누르면 됩니다. 가입을 끝까지 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓이 들어와요(장수는 앱 초대 화면 기준). 하루 사용량은 매일 04:00 KST(한국 시간)에 새로 채워지고, 티켓 유효기간은 없어요.
※ 대가성 안내: 이 링크로 가입 시 링크를 공유한 사람도 같은 혜택을 받습니다. ※ 비공식 안내
#피클초대코드 #Pickle #AI비서 #초기화티켓
```

**Instagram · 페이지 C (C안(FZTW) — 복구 전에는 dpick.net/pickle/fztwtr6bv69n) — https://ai-pickle.github.io/invite-share/**

```text
초대 코드 받았다면 이 순서로!
① 링크 열기 ② 가입하기 ③ 가입 끝까지 마치기 → 초대한 사람과 가입한 사람 모두 전체 초기화 티켓.
첫날엔 이렇게 시켜보세요: 식당 예약 확인 전화 / 택배 위치 조회 / 내일 일정 정리.
※ 대가성 안내: 이 링크로 가입 시 링크를 공유한 사람도 같은 혜택을 받습니다. ※ 비공식 안내
#피클초대코드 #Pickle #AI비서 #초대나눔
```

#### Facebook

**Facebook · 페이지 A (A안(메인)) — https://ai-pickle.github.io/**

```text
말로 부탁하면 예약 확인·배송 조회·일정 정리처럼 전화가 필요한 잔일을 대신 챙겨 주는 한국어 AI 비서, 피클(Pickle)을 무료로 시작하는 방법을 정리했습니다. 가입비·구독료 0원, 카드 등록 없음. 이 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다(장수·조건은 앱 초대 화면 기준).
※ 대가성 안내: 이 링크로 가입하면 링크를 공유한 사람도 같은 혜택을 받습니다. ※ 비공식 안내: 피클 공식 페이지가 아닙니다.
https://ai-pickle.github.io/
```

**Facebook · 페이지 B (B안(WNF8) — 복구 전에는 dpick.net/pickle/wnf8f434xm4n) — https://ai-pickle.github.io/invite-code/**

```text
피클 초대 코드를 입력하는 칸이 안 보여도 걱정 마세요. 초대 링크를 열고 [가입하기] 버튼으로 시작해 가입을 끝까지 마치면 초대가 연결됩니다. 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받고, 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화됩니다.
※ 대가성 안내 포함 · 비공식 안내
https://ai-pickle.github.io/invite-code/
```

**Facebook · 페이지 C (C안(FZTW) — 복구 전에는 dpick.net/pickle/fztwtr6bv69n) — https://ai-pickle.github.io/invite-share/**

```text
초대 코드를 나눠 드립니다. 초대 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 가입하고 나서 첫날 바로 시켜볼 심부름 3가지를 함께 정리했습니다.
※ 대가성 안내 포함 · 비공식 안내
https://ai-pickle.github.io/invite-share/
```

### 3.3 네이버 블로그 원고 — 3개 페이지 균형 링크 1편

- 제목: 피클(Pickle) 초대 코드, 3개 안내 페이지 차이와 가입 순서 총정리
- meta description: 피클 초대 링크·초대 코드 안내 페이지 3곳의 차이와 가입 3단계, 초기화 티켓(전체·절반), 하루 사용량 04:00 KST 리셋, 자주 묻는 질문을 정리했습니다. 2026-12-31 기준.
- 이미지: 도입·핵심·혜택 3장(16:9, 글자·로고·실존인물 0건, AI 생성 연출 이미지 표기). 후보 이미지 중 콘센트 4구가 나온 1장은 교체·검수 필요.

```text
피클(Pickle)은 말로 부탁하면 예약 확인·배송 조회·일정 정리처럼 전화가 필요한 잔일을 대신 챙겨 주는 한국어 AI 비서입니다. 이 글은 초대 코드로 무료 시작하는 방법과 자주 헷갈리는 초기화 티켓·리셋 시간을 정리했습니다.

※ 대가성 안내: 이 글의 링크로 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 이 글은 피클 공식 페이지가 아닌 비공식 안내입니다.

## 1. 피클이 하는 일 — 메인 안내 페이지
피클은 검색해서 답만 주는 챗봇과 달리, 연결한 서비스에서 조회하고 정리하고 전화·예약 같은 행동으로 옮깁니다. 어떤 장면에서 쓸 수 있는지는 메인 안내 페이지에서 볼 수 있습니다.
→ https://ai-pickle.github.io/

## 2. 초대 코드로 가입하는 3단계 — 초대 코드 안내 페이지
① 앱을 먼저 설치하지 말고 초대 링크를 엽니다. ② [가입하기] 버튼을 누르고 안내에 따라 가입을 끝까지 마칩니다. ③ 가입을 마치면 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다. 지급 장수는 앱의 초대 화면에 표시됩니다.
→ https://ai-pickle.github.io/invite-code/

## 3. 초대 코드를 나눠 받았다면 — 초대 코드 나눔 페이지
초대 코드를 받은 분이 가입 직후 첫날 바로 시켜볼 수 있는 심부름 3가지와 가입 순서를 따로 정리했습니다.
→ https://ai-pickle.github.io/invite-share/

## 4. 꼭 알아 둘 것: 초기화 티켓과 04:00 KST 리셋
· 하루 사용량은 매일 04:00 KST(한국 시간)에 초기화됩니다.
· 전체 초기화 티켓은 그날 사용량을 0%로 되돌리고, 절반 초기화 티켓은 사용량을 50% 낮춥니다.
· 초대를 마치면 받는 티켓은 전체 초기화 티켓이고, 쓰지 않은 티켓은 유효기간이 없습니다.
· 아이폰·안드로이드 휴대폰 앱과 맥·윈도우 컴퓨터 앱을 지원하며, 웹 버전은 없습니다. 가입비·구독료 0원, 카드 등록 없음.

## 5. 자주 묻는 질문
Q. 초대 코드는 따로 입력하나요? — 아니요. 초대 링크의 [가입하기] 버튼으로 가입을 시작하면 따로 입력할 필요가 없습니다.
Q. 이미 가입했는데 나중에 코드를 넣을 수 있나요? — 초대 혜택은 초대 링크로 가입을 시작해 끝까지 마쳐야 연결됩니다. 기존 계정에서 코드를 추가할 수 있는지는 앱의 초대 화면(초기화 티켓 획득하기) 안내를 확인하세요.
Q. 링크가 안 열리면? — 링크를 다시 열어 가입을 끝까지 마쳤는지 확인하고, 다른 브라우저나 앱에서 한 번 더 시도해 보세요.
Q. 초대 링크로 여러 명이 가입하면? — 가입을 마친 친구가 생길 때마다 초대한 사람과 가입한 사람 모두 전체 초기화 티켓을 받습니다.

※ 비공식 안내: 피클 공식 페이지가 아닌 초대 방법을 정리한 안내 글입니다. 요금·지원 언어·티켓 조건은 앱 화면이 기준입니다.
```

---

## 4. 컴플라이언스 체크

- 내부 이름(비서·계정 주인 이름·핸들) 0건 · 개인정보(전화·이메일·실명·주소) 0건
- 대가성(추천 보상) 고지: 모든 초안·균형 원고에 포함 True
- 비공식 안내: 포함 True
- 스팸·봇 보드 게시 0건 · 초대 코드 독립 문자열 노출(초안 본문·제목) 0건 · 코드는 링크 URL 안에만 True
- dpick.net 라이브 변경 0건 · data/manifest.json 변경 0건
- 시간 표기: 모든 리셋·기한 표기에 KST/한국 시간 병기 True
- 사실 기준: 피클 앱 안내 기준(하루 사용량 04:00 리셋, 전체=0%·절반=50%, 미사용 티켓 무기한, 아이폰·안드로이드·맥·윈도우 앱만·웹 버전 없음, 가입비·구독료 없음) + 라이브 HTML 실측(2026-12-31 04:11 KST).
- 주의: 티켓 지급 장수·초대 가능 인원·기존 계정의 코드 추가 가능 여부는 앱 초대 화면 안내가 기준이라고만 표기. 뮤즈 관련 내용은 이 페이지 범위 밖.

## 5. 파일·검증

- JSON: `data/dpick-invite-10k-wnf8-channel-seo-20261231.json` · MD: `data/dpick-invite-10k-wnf8-channel-seo-20261231.md`
- 실측 증거: `http_checks.json`(채널·링크 42건 HTTP 상태), 라이브 HTML 3장(sha256 위 표), sitemap.xml, 네이버 블로그 RSS(공개 글 1건)
- `data/manifest.json` 무변경 확인·CDN 4경로 SHA-256 일치 여부는 푸시 후 보고에 기재

