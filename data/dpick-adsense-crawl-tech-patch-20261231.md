# 디픽넷 애드센스 승인 대비 기술·크롤링 패치 스테이징 — robots.txt · sitemap.xml · ads.txt · llms.txt · 정책 페이지 (2026-12-31)

- **패치 데이터**: `data/dpick-adsense-crawl-tech-patch-20261231.json` (schema `dpick-patch/adsense-crawl-tech-pack-v1`)
- **생성 시각**: 2026-12-31 06:32 KST · **실측 시각**: 2026-12-31 06:23~06:31 KST (라이브 `v20261230a193`)
- **감사 연결**: `data/dpick-adsense-readiness-audit-20261231.json` (커밋 `f6e7e5ac`, SHA-256 `c229c69b…185df04`)
- **상태**: 스테이징 패치안 — **라이브 사이트·`data/articles.json`·`data/manifest.json` 무변경**. `robots.txt` 수정안 외에는 운영 배포(비공개 소스/빌드) 반영 필요.

## 0. 한눈에 보기

| 대상 | 라이브 실측 | 패치/판정 |
|---|---|---|
| `/robots.txt` | HTTP 200 · 1,321 B · Sitemap 지시문 3개 | **P0** 빈 `sitemap-timecapsule-intl.xml` 참조 1줄 삭제 → 1,265 B · Sitemap 2개 |
| `/sitemap.xml` | HTTP 200 · 840 URL(전부 200·중복 0) · 타임캡슐 **192개(22.9%)** | **P0** 192개 `<url>` 블록 제거 → **648 URL** · 192개는 **410 Gone+noindex** 권장 |
| `/ads.txt` | HTTP 200 · 139 B · `google.com, pub-5722243248301893, DIRECT, f08c47fec0942fa0` | **유효 · 변경 없음** (페이지 `ca-pub-5722243248301893` 일치) |
| `/llms.txt` | HTTP 200 · 194,198 B · 타임캡슐 문구 5곳·URL 1개 | **P1** 타임캡슐 참조 제거·기준일 갱신 |
| `/llms-full.txt` | HTTP 200 · 69,058 B · 타임캡슐 문구 22곳·URL 17개 · 사이트맵 1,030 URL 표기(실측 1,063) | **P2** 참조 제거·871 URL 로 정정 |
| 정책 페이지 7종 | `/about` `/privacy` `/terms` `/contact` `/robots.txt` `/ads.txt` `/sitemap.xml` **7/7 HTTP 200** (+ `/copyright` 200) | PII 0 · 실명 0 · 개인메일 0 · **보안문자 유지** |
| 절대 기준 | `data/manifest.json`·라이브 무변경 | 내부 명칭 0 · PII 0 · schema `dpick-patch/adsense-crawl-tech-pack-v1` |

## 1. 실측 스냅샷

- 라이브 빌드 마커: `v20261230a193` · `data/articles.json` `updatedAt` `2026-12-30T06:49:52Z` · **444편** · SHA-256 `d96da2589f161f51…`
- 측정 엔드포인트: `/robots.txt`, `/sitemap.xml`, `/sitemap-index.xml`, 상세 사이트맵 4종, `/sitemap-timecapsule-intl.xml`, `/ads.txt`, `/llms.txt`, `/llms-full.txt`, `/about`, `/privacy`, `/terms`, `/contact`, `/copyright`, `/assets/js/email-guard.js`, `/assets/js/config.js`, `/data/articles.json`, 홈 `/`
- 타임캡슐 192 URL: 전수 개별 요청으로 HTTP 상태·`meta robots`·canonical 확인

## 2. `robots.txt` 현황 및 수정안

### 2-1. 현황

- HTTP **200** · `text/plain; charset=utf-8` · **1,321 B** · 56줄 · SHA-256 `4141b0ff15d7a183c7c41b5bf1f190c15b101469b25c17e92b663fc779c797f0`
- `Cache-Control: public, max-age=14400` (측정 시 `cf-cache-status: HIT`) · ETag `c070284b0aca265521f7c4a6eb72b05c`
- User-agent 그룹 **10개** 전부 `Allow: /` + 운영자 전용 경로 `Disallow` 1줄(실측 HTTP 403)
- Sitemap 지시문 3개:
  - `https://dpick.net/sitemap.xml`
  - `https://dpick.net/sitemap-index.xml`
  - `https://dpick.net/sitemap-timecapsule-intl.xml`

### 2-2. 발견

| ID | 우선순위 | 내용 | 근거 | 권고 |
|---|---|---|---|---|
| ROB-1 | **P0** | 빈 국제 타임캡슐 사이트맵(0 URL) 참조 | 56번째 줄 `Sitemap: https://dpick.net/sitemap-timecapsule-intl.xml` — 해당 파일 HTTP 200·223 B·`<url>` 0개. `sitemap-index.xml` 에서는 이미 주석 처리 | **56번째 줄 삭제** |
| ROB-2 | P2 | 운영자 전용 경로 차단 정상 | 10개 그룹 모두 `Allow: /` + Disallow 1줄, 실측 403 | 변경 없음 |
| ROB-3 | P1 | 192개 URL 격리 시 `Disallow: /playground/timecapsule/` 추가 금지 | robots.txt 차단 시 크롤러가 noindex·410 신호를 읽지 못함 | 410 또는 noindex 메타로 처리 |

### 2-3. 수정안 (즉시 적용)

```diff
--- robots.txt (live)
+++ robots.txt (patch)
@@ -56 +55,0 @@
-Sitemap: https://dpick.net/sitemap-timecapsule-intl.xml
```

- 크기: 1,321 B → **1,265 B** · SHA-256 `4141b0ff15d7a183…` → `195cd0bad0e0cc02d7400a42cfad9aa3fdafa5b5342afda3204a25a7ec2d15d3`
- 적용 방법: 라이브 robots.txt(1,321 B·56줄)에서 **56번째 줄 1줄만 삭제**, 나머지 55줄 유지. 변경 부분은 **부록 B** 및 JSON `robotsTxt.patch.tailBefore`/`tailAfter`/`applyInstruction` 참조.
- 적용 메모: `robots.txt` 는 `max-age=14400` 캐시(측정 시 HIT) → 배포 직후 Cloudflare 캐시 purge 또는 최대 4시간 후 실측 확인. 배포 후 `Sitemap:` 줄이 `sitemap.xml`·`sitemap-index.xml` 2개인지 확인.

## 3. `sitemap.xml` 현황 및 타임캡슐 192 URL 제거안

### 3-1. 사이트맵 인덱스·하위 사이트맵

| 파일 | HTTP | URL 수 | 중복 | max lastmod | 크기 | SHA-256 |
|---|---:|---:|---:|---|---:|---|
| `sitemap.xml` | 200 | **840** | 0 | 2026-12-30 | 286,717 B | `7cb6c3fcb3ee3f8c…` |
| `sitemap-detail-groceries.xml` | 200 | 73 | 0 | 2026-12-24 | 11,936 B | `6f3e8f0c3c94ec2d…` |
| `sitemap-detail-scholarship.xml` | 200 | 22 | 0 | 2026-12-26 | 4,062 B | `60f4725f73f0730b…` |
| `sitemap-detail-realestate.xml` | 200 | 57 | 0 | 2026-12-29 | 10,327 B | `392a7c56460a71cc…` |
| `sitemap-detail-culture.xml` | 200 | 71 | 0 | 2026-12-29 | 11,873 B | `8220a25a2d1ab762…` |
| `sitemap-timecapsule-intl.xml` | 200 | **0** | 0 | — | 223 B | `83059a9b388fc618…` — 빈 urlset, `sitemap-index.xml` 에서 주석 처리 |

- `sitemap-index.xml` HTTP 200 · 840 B · 자식 5개(`sitemap.xml` + 상세 4종). 타임캡슐 인덱스 줄은 2026-12-30 주석 처리 상태.
- 상세 사이트맵 4종 합계 **223 URL** (f6e7e5ac 감사에서 223/223 HTTP 200 확인, 이번 실측은 파일 200·건수·중복·lastmod 재확인).

### 3-2. 타임캡슐 192 URL 라이브 실측

- `sitemap.xml` 840 URL 중 `https://dpick.net/playground/timecapsule/*` **192개 = 22.9%**
- 최근 날짜 페이지(MM-DD) **17개** + 연도별 과거 페이지(YYYY-MM-DD) **175개** (2016~2026년)
- 192/192 **HTTP 200** · `meta robots` = `index, follow, max-image-preview:large` (192/192 indexable) · self-canonical 192/192 · `x-robots-tag` 0
- 허브 `https://dpick.net/playground/timecapsule` = **HTTP 404**
- sitemap 블록: 192개 `<url>` 블록(ko·x-default `xhtml:link` 각 2줄), 블록 합계 77,505 B · `changefreq` monthly · `priority` 최근 0.8 / 과거 0.7 · lastmod 2026-12-27(175)·2026-12-26(17)

#### 날짜별 구성 (17개 날짜)

| 날짜(MM-DD) | 최근 페이지 | 과거 연도 페이지 수 | 연도 | 합계 |
|---|---:|---:|---|---:|
| 12-22 | ✓ | 8 | 2017~2024 | 9 |
| 12-23 | ✓ | 10 | 2016~2025 | 11 |
| 12-24 | ✓ | 10 | 2016~2025 | 11 |
| 12-25 | ✓ | 10 | 2016~2025 | 11 |
| 12-26 | ✓ | 10 | 2016~2025 | 11 |
| 12-27 | ✓ | 10 | 2016~2025 | 11 |
| 12-28 | ✓ | 10 | 2016~2025 | 11 |
| 12-29 | ✓ | 10 | 2016~2025 | 11 |
| 12-30 | ✓ | 10 | 2016~2025 | 11 |
| 12-31 | ✓ | 10 | 2016~2025 | 11 |
| 01-01 | ✓ | 11 | 2016~2026 | 12 |
| 01-02 | ✓ | 11 | 2016~2026 | 12 |
| 01-03 | ✓ | 11 | 2016~2026 | 12 |
| 01-04 | ✓ | 11 | 2016~2026 | 12 |
| 01-05 | ✓ | 11 | 2016~2026 | 12 |
| 01-06 | ✓ | 11 | 2016~2026 | 12 |
| 01-07 | ✓ | 11 | 2016~2026 | 12 |
| **합계** | **17** | **175** | | **192** |

### 3-3. 권장 처리안

| 처리 | 판정 | 색인 제거 속도 | 설명 |
|---|---|---|---|
| **sitemap 192개 제거 + HTTP 410 Gone(+noindex 메타)** | **권장(기본)** | 빠름 | 영구 비노출 확정에 맞는 가장 명확한 신호. 허브는 404 유지 |
| sitemap 제거 + 200 + `noindex, follow` | 대안(페이지를 계속 보여줘야 할 때만) | 중간 | canonical 은 self 유지. 410 보다 색인 제거가 느림 |
| 301 리다이렉트 | 현재 불가 | 빠름 | 대체 허브가 200 으로 존재할 때만. 현재 허브 `/playground/timecapsule` 은 404 이므로 301 대상 금지. 전용 허브가 복구되면 192개 → 허브 301 가능 |
| 404 | 비권장 | 중간 | 410 보다 약한 신호 |
| robots.txt `Disallow` | 금지 | 불가 | 크롤러가 noindex·410 을 읽지 못함 |

**적용 순서**

1. `sitemap.xml` 생성 로직에서 `/playground/timecapsule/` 192개 `<url>` 블록을 통째로 제거(각 블록의 ko·x-default `xhtml:link` 2줄 포함). 나머지 **648개** URL 유지.
2. 192개 URL 을 **HTTP 410 Gone** + 응답 HTML `<meta name="robots" content="noindex">` 로 전환. 페이지 유지가 필요하면 410 대신 200 + `noindex, follow`, sitemap 에서는 반드시 제거.
3. `robots.txt` 에 `/playground/timecapsule/` Disallow 를 추가하지 않는다.
4. `llms.txt`·`llms-full.txt` 참조도 함께 정리(5-2 참조).
5. 배포 후 `robots.txt`·`sitemap.xml` 캐시 purge, Search Console sitemap 재제출. URL 삭제 도구는 보조로만 사용.
6. 검증: `<loc>` 648개 · `playground/timecapsule` 0회 · 중복 0 · 192/192 410 또는 noindex · 허브 404.

```bash
curl -s https://dpick.net/sitemap.xml | grep -c '<loc>'                       # 기대: 648
curl -s https://dpick.net/sitemap.xml | grep -c 'playground/timecapsule'      # 기대: 0
curl -s https://dpick.net/robots.txt | grep -c 'Sitemap:'                    # 기대: 2
curl -s -o /dev/null -w '%{http_code}\n' https://dpick.net/playground/timecapsule/12-22  # 기대: 410 (또는 200 + noindex)
```

> 제거 대상 192 URL 전체 목록은 **부록 A** 및 JSON `sitemap.timecapsuleRemoval.urls` 에 수록(현재 라이브 sitemap.xml 기준 전수).

## 4. `ads.txt` 현황 및 승인 전/후 체크

### 4-1. 현황

```text
# 디픽넷 (DPick) ads.txt
# Google AdSense 게시자 ID: pub-5722243248301893
google.com, pub-5722243248301893, DIRECT, f08c47fec0942fa0
```

- HTTP **200** · `text/plain; charset=utf-8` · **139 B** · 리다이렉트 없음 · SHA-256 `72c7020bc82a1d033603f9437fdc611cbdecda4abb49f1f81bf68245f4fd8abd`
- `Cache-Control: public, max-age=0, must-revalidate` · ETag `e1cf0bcb7608f75a46f7f4cf623d126f`
- 레코드 1줄: `domain=google.com` · `publisherId=pub-5722243248301893` · `relationship=DIRECT` · `certificationAuthorityId=f08c47fec0942fa0`
- 홈 페이지 `ca-pub` 값 `ca-pub-5722243248301893` 와 **일치** · 홈 AdSense 스크립트 `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5722243248301893` 1회 존재
- **판정: 유효 — 변경 불필요(현행 유지)**. 개인정보·실명 0건(주석 2줄 + 게시자 레코드 1줄).
- 참고: `dpick.pages.dev/ads.txt` 도 200(리다이렉트 없음) → 중복 호스트 정리 시 301 권장.

### 4-2. 애드센스 승인 전 체크

- **ADS-PRE-1 (P1)** ads.txt 는 현행 그대로 유지(변경 0). 배포 시 예전 파일로 덮어쓰지 말 것. — *통과 기준: sha256 72c7020b… (139 B) 유지*
- **ADS-PRE-2 (P1)** `https://dpick.net/ads.txt` HTTP 200·`text/plain`·리다이렉트 없음 재확인. — *통과 기준: curl -I 200, location 없음*
- **ADS-PRE-3 (P1)** 게시자 ID `pub-5722243248301893` 가 AdSense 대시보드의 게시자 ID·페이지 `ca-pub-5722243248301893`·홈 AdSense 스크립트와 모두 일치하는지 확인. — *통과 기준: 3자 일치*
- **ADS-PRE-4 (P1)** AdSense 사이트 목록에 `dpick.net` 이 등록·소유권 확인됐는지 확인. — *통과 기준: 대시보드 사이트 상태 확인*
- **ADS-PRE-5 (P1)** `dpick.pages.dev/ads.txt` 가 200(리다이렉트 없음)으로 중복 응답 → 301 → dpick.net 으로 정리 권장(robots·sitemap·llms 동일). — *통과 기준: pages.dev 기술 파일 301*
- **ADS-PRE-6 (P1)** ads.txt 에 실명·개인 이메일·전화·기타 개인정보 0건인지 재확인(현재 주석 2줄 + google.com 레코드 1줄뿐). — *통과 기준: PII 0*

### 4-3. 애드센스 승인 후 체크

- **ADS-POST-1 (P1)** AdSense > 사이트 > ads.txt 상태가 '승인됨(Authorized)' 로 바뀌는지 확인(보통 24~48시간). — *통과 기준: Authorized*
- **ADS-POST-2 (P1)** ads.txt 내용·단일 google.com DIRECT 레코드 유지. 타사 판매자 줄·자동 생성 줄이 끼어들지 않게 고정. — *통과 기준: 파일 불변*
- **ADS-POST-3 (P1)** 모든 페이지에 `ca-pub-5722243248301893` 스크립트 1회 로드·광고 슬롯 정상·Policy Center 위반 0 확인. — *통과 기준: 정책 센터 0*
- **ADS-POST-4 (P2)** 월 1회 `/ads.txt`·`/robots.txt`·`/sitemap.xml`·`/llms.txt` HTTP 200·MIME·내용 재점검. — *통과 기준: 월간 점검 기록*

## 5. `llms.txt` / `llms-full.txt` 현황 및 체크

### 5-1. 현황

| 파일 | HTTP | 크기 | 줄 | 디픽 URL(고유) | 타임캡슐 언급 | 타임캡슐 URL(고유) | 기준일 |
|---|---:|---:|---:|---:|---:|---:|---|
| `llms.txt` | 200 | 194,198 B | 816 | 624 (590) | **5** | **1** | 2026-12-30 |
| `llms-full.txt` | 200 | 69,058 B | 545 | 338 (286) | **22** | **17** | 2026-12-30 |

- 두 파일 모두 `text/plain; charset=utf-8` · HTTP 200 · `max-age=0, must-revalidate` · 실명·전화·개인 이메일·거주지·내부 인명 **0건**.
- `llms.txt` 는 AdSense 승인 필수 파일은 아니지만 AI 검색·인용 유입용 공개 안내 문서.

### 5-2. 발견 및 수정안

- **LLMS-1 (P1) llms.txt 에 타임캡슐 문구 5곳·타임캡슐 날짜 URL 1개(12-26 예시) 참조 잔존**
  - 근거: 151번째 줄 섹션 제목, 154번째 줄 '찾는 질문' 문구, 155번째 줄 대표 URL 설명, 165~168번째 줄 '타임캡슐 — 1년 전·10년 전 오늘의 기록' 항목 전체, 167번째 줄 예시 URL https://dpick.net/playground/timecapsule/12-26
  - 권고: 타임캡슐 관련 문구·날짜 URL 참조를 제거하거나 '운영 종료' 로 중립화. 나머지 놀이터 도구 목록은 유지. 기준일도 빌드 기준일로 갱신.
- **LLMS-2 (P2) llms-full.txt 에 타임캡슐 참조 22곳·날짜 URL 17개 잔존 + 사이트맵 URL 수 표기 불일치(1,030 URL)**
  - 근거: 타임캡슐 표 행 1개, 도구 번호 목록 4번 항목, '타임캡슐 17개 날짜별 페이지' 섹션과 17개 URL 목록, FAQ 10번 항목. 머리말 '사이트맵: https://dpick.net/sitemap.xml (1030 URL, 2026-12-30 기준)' 은 실측(메인 840 + 상세 223 = 1,063 URL)과 불일치.
  - 권고: 타임캡슐 항목·17개 URL·FAQ 10번을 제거하고 번호를 다시 매긴다. 사이트맵 URL 수는 192개 제거 후 메인 648 + 상세 223 = 871 로 갱신하거나 숫자 표기를 뺀다. 기준일 갱신.
- **LLMS-3 (P2) 기준일 2026-12-30 고정**
  - 근거: 두 파일 모두 '기준일: 2026-12-30 (KST)'
  - 권고: 빌드마다 자동 갱신되는 기준일로 교체.

**권장 수정**

- `llms.txt` — **타임캡슐 문구·섹션 제거**: 151·154·155번째 줄의 '타임캡슐' 표현을 빼고, 165~168번째 줄 타임캡슐 항목 블록(날짜 URL 예시 포함)을 삭제. '17개 날짜 페이지' 언급 삭제.
- `llms-full.txt` — **타임캡슐 표·목록·섹션·FAQ 제거**: 표의 타임캡슐 행 삭제, 도구 번호 목록 4번 항목 삭제 후 4~15번 재번호, '타임캡슐 17개 날짜별 페이지' 섹션(17개 URL) 삭제, FAQ 10번 삭제 후 재번호.
- `llms.txt · llms-full.txt` — **머리말 갱신**: 기준일을 빌드 기준일로 갱신. llms-full 머리말 사이트맵 URL 수(1030 URL)를 871 URL(메인 648 + 상세 223)로 고치거나 숫자를 뺀다.
- `llms.txt · llms-full.txt` — **PII·내부 명칭 재확인**: 수정 후 실명·전화·개인 이메일·거주지·내부 인명·팀명 0건인지 스캔.

### 5-3. 승인 전/후 체크

- **LLMS-PRE-1 (P1)** 타임캡슐 문구·URL 참조 제거(5곳/1개 → 0, 22곳/17개 → 0). — *통과 기준: grep -ciE '타임캡슐|timecapsule' llms.txt llms-full.txt = 0*
- **LLMS-PRE-2 (P2)** 기준일·사이트맵 URL 수 표기를 실측과 일치시킨다. — *통과 기준: 871 URL 또는 숫자 생략, 기준일=빌드일*
- **LLMS-PRE-3 (P2)** llms.txt·llms-full.txt HTTP 200·text/plain·리다이렉트 없음 유지. — *통과 기준: 200*
- **LLMS-PRE-4 (P1)** 공개 문서에 실명·개인 이메일·전화·거주지·내부 인명 0건 재확인. — *통과 기준: 스캔 0*
- **LLMS-PRE-5 (P2)** 초대 랜딩 Q&A 등 공개 안내 문구는 유지하되 대가성 고지·공식 페이지 아님 표시가 있는지 확인. — *통과 기준: 고지 유지*
- **LLMS-POST-1 (P2)** 빌드마다 llms.txt·llms-full.txt 가 자동 갱신되는지 확인하고, 타임캡슐 격리 상태가 유지되는지 월 1회 점검. — *통과 기준: 타임캡슐 참조 0*
- **LLMS-POST-2 (P2)** llms 문서 링크 중 404·리다이렉트 대상이 없는지 분기별 점검. — *통과 기준: 깨진 링크 0*

## 6. 정책 페이지 7종 최종 확인표

기준: f6e7e5ac 감사 기준 7종(`/about`·`/privacy`·`/terms`·`/contact`·`/robots.txt`·`/ads.txt`·`/sitemap.xml`) + 보조 `/copyright`. 실측 2026-12-31 06:24~06:30 KST.

| # | 경로 | 페이지 역할 | HTTP | 응답 크기 | 최종 갱신일 | PII | 보안문자 | 판정 |
|---:|---|---|---:|---:|---|---:|---|---|
| 1 | `/about` | 서비스 소개(소개·수집 출처·저작권 및 운영 원칙·광고 및 제휴 안내·면책) | **200** | 58,511 B | 2026-12-27 | 0 | 해당 없음(페이지에 이메일 버튼 없음) | 통과 |
| 2 | `/privacy` | 개인정보처리방침(제3자 쿠키·맞춤형 광고 안내) | **200** | 45,199 B | 2026-12-27 (시행 2026-12-22) | 0 | 유지 — '이메일 보기 (보안문자 확인)' + email-guard.js | 통과 |
| 3 | `/terms` | 이용약관(제7조 광고 및 제휴 포함) | **200** | 42,134 B | 2026-12-27 (시행 2026-12-01) | 0 | 유지 — '이메일 보기(보안문자 확인)' + email-guard.js | 통과 |
| 4 | `/contact` | 문의하기(이메일 문의·문의 유형별 안내·운영 정보) | **200** | 36,485 B | — | 0 | 유지 — canvas 보안문자(email-guard.js 200·16,951 B), 평문 이메일 0 | 통과 |
| 5 | `/robots.txt` | 크롤링 정책(robots.txt) | **200** | 1,321 B | — | 0 | 해당 없음 | 통과 |
| 6 | `/ads.txt` | AdSense 게시자 승인(ads.txt) | **200** | 139 B | — | 0 | 해당 없음 | 통과 |
| 7 | `/sitemap.xml` | 사이트맵(sitemap.xml) | **200** | 286,717 B | 2026-12-30 | 0 | 해당 없음 | 통과 |
| + | `/copyright` | 저작권·게시 중단 안내(보조) | **200** | 70,263 B | 2026-12-27 | 0 | 해당 없음(평문 이메일 0 · '문의하기 페이지의 이메일 보기 버튼' 안내) | 통과(참고 메모) |

### 6-1. ‘제휴/광고 고지’ · ‘편집 원칙’ 위치

- 두 항목은 **독립 URL 페이지가 아니라** 기존 정책 페이지 안의 섹션으로 제공된다. 별도 경로 `/disclosure`·`/editorial`·`/ethics`·`/advertising`·`/ad-policy`·`/editorial-policy` 는 **HTTP 404** 확인. AdSense 필수 페이지 충족에는 문제 없음.

| 구분 | 경로 | 섹션 | 확인 내용 |
|---|---|---|---|
| 제휴·광고 고지 | `/about` | 광고 및 제휴 안내 | Google AdSense 광고·쿠팡 파트너스·링크프라이스·클룩·티켓츠·아이랄로·트립닷컴·알리익스프레스 제휴마케팅 수수료 고지, 광고·제휴 영역 표시, 광고주가 콘텐츠를 결정하지 않음. |
| 제휴·광고 고지 | `/privacy` | §3 쿠키 및 유사 기술 · §4 제3자 서비스 및 광고 | Google AdSense 제3자 쿠키·이전 방문 기록 기반 맞춤형 광고·Google 광고 설정에서 거부 안내, 쿠팡 파트너스·Cloudflare 고지. |
| 제휴·광고 고지 | `/terms` | 제7조 (광고 및 제휴) | 제3자 광고·제휴마케팅 수수료 고지, 거래 당사자 아님 명시. |
| 제휴·광고 고지 | `/contact` | 문의 유형별 안내 — 광고·제휴 | 광고·제휴 문의 안내. |
| 편집 원칙 | `/about` | 저작권 및 운영 원칙 | 자체 콘텐츠와 외부 커뮤니티 링크 피드 구분, 제목·출처·원문 링크만 표시, 본문·댓글·AI 요약 저장·재게시 금지, 이미지 미리보기 원칙, 성인·혐오·불법·개인정보 노출 자동 필터. |
| 편집 원칙 | `/copyright` | 1~6장 | 디픽넷이 보여 주는 것·화제 이슈 묶음·외부 이미지 미리보기 5원칙·저작권과 책임·게시 중단/썸네일 숨김 요청·사이트 수집 제외 요청·온라인 문의 접수. |
| 편집 원칙 | `/terms` | 제5조 (저작권 및 원문 권리) | 원문 권리 존중·게시 중단 절차. |

### 6-2. PII·보안문자 재확인

- 대상: /about, /privacy, /terms, /contact, /copyright, /robots.txt, /ads.txt, /llms.txt, /llms-full.txt, /sitemap.xml, /sitemap-index.xml, /assets/js/config.js
- 결과: **실명 0 · 전화 0 · 개인 이메일 0 · 거주지명 0 · 내부 인명·팀명 0 · 평문 문의 이메일 0**
- 보안문자 **유지**: `/contact`·`/privacy`·`/terms` 에 `이메일 보기 (보안문자 확인)` 버튼 + `email-guard.js`(16,951 B, HTTP 200). 문의 이메일은 `config.js` 의 `contactEmailObf`(XOR+base64)로만 존재.
- `/privacy` §4에 Google AdSense 제3자 쿠키·맞춤형 광고·Google 광고 설정 거부 안내 확인.

### 6-3. 잔여 참고(P1·P2)

- f6e7e5ac P1: 홈 푸터 문구가 오리지널 디픽매거진·AI 이미지 고지와 표현이 어긋남(약관 제5조에는 오리지널 언급 있음) — 이 패치 범위 밖, 별도 카피 수정 권장.
- f6e7e5ac P1: /copyright 템플릿 플레이스홀더 `{{CONTACT_EMAIL}}` 비JS 노출 가능(P2).

## 7. 애드센스 승인 전/후 통합 체크리스트

### 승인 전 (심사 중)

| ID | 우선순위 | 영역 | 할 일 | 통과 기준 |
|---|---|---|---|---|
| PRE-01 | **P0** | robots.txt | 빈 `sitemap-timecapsule-intl.xml` 참조 1줄 제거(robotsTxt.patch), `sitemap.xml`·`sitemap-index.xml` 2줄 유지. | 실서비스 200, Sitemap 줄 2개, sitemap-timecapsule-intl 0회, CF 캐시 purge 후 확인 |
| PRE-02 | **P0** | sitemap.xml | 한국어 타임캡슐 192개 `<url>` 블록 제거(ko·x-default xhtml:link 포함), 나머지 648개 유지. | `<loc>` 648개, `playground/timecapsule` 0회, 중복 0, XML 유효, HTTP 200 |
| PRE-03 | **P0** | 타임캡슐 192 URL | 192개 URL 을 HTTP 410 Gone(+noindex 메타)으로 전환(페이지 유지 필요 시 200+noindex, follow). robots.txt Disallow 추가 금지. | 192/192 410 또는 noindex, 허브 /playground/timecapsule 404 유지, GSC sitemap 재제출 |
| PRE-04 | **P0** | llms.txt | llms.txt·llms-full.txt 의 타임캡슐 문구·날짜 URL 참조 제거(5/1 → 0, 22/17 → 0), 기준일·사이트맵 URL 수 갱신. | grep 0/0, HTTP 200 |
| PRE-05 | **P1** | ads.txt | 현행 유지(변경 0). `pub-5722243248301893` = 페이지 `ca-pub-5722243248301893`, 200·no redirect·text/plain, AdSense 대시보드 게시자 ID 일치 확인. | 3자 일치·파일 불변 |
| PRE-06 | **P1** | 정책 페이지 7종 | 7/7 HTTP 200 · PII 0 · 보안문자 유지 · privacy 의 AdSense 제3자 쿠키·맞춤형 광고·거부 안내 유지 재확인. | 확인표 7/7 200 |
| PRE-07 | **P1** | 중복 호스트 | dpick.pages.dev 의 /ads.txt·/robots.txt·/sitemap.xml·/llms.txt 가 200 으로 응답 → 301 → dpick.net 규칙 추가. | 4경로 301 |
| PRE-08 | **P1** | PII 재확인 | 정책·기술 파일·llms 에 실명·전화·개인 이메일·거주지·내부 인명 0건 재확인. | 스캔 0건 |
| PRE-09 | **P2** | /copyright | `{{CONTACT_EMAIL}}` 플레이스홀더 비JS 노출 제거(서버 치환 또는 fallback 기본 표시). | 라이브 HTML 평문 플레이스홀더 0 |
| PRE-10 | **P2** | Search Console | 도메인 속성 확인·sitemap-index.xml 제출·192개 URL 색인 제거 모니터링. | 제출 완료·색인 감소 확인 |

### 승인 후

| ID | 우선순위 | 영역 | 할 일 | 통과 기준 |
|---|---|---|---|---|
| POST-01 | **P1** | ads.txt | AdSense > 사이트 > ads.txt 상태 '승인됨(Authorized)' 확인(최대 24~48시간). | Authorized |
| POST-02 | **P1** | ads.txt | ads.txt 내용·단일 google.com DIRECT 레코드 불변 유지, 타 줄 추가 금지. | 파일 불변 |
| POST-03 | **P1** | AdSense | `ca-pub-5722243248301893` 스크립트 1회 로드·광고 슬롯 정상·Policy Center 위반 0. | 정책 센터 0 |
| POST-04 | **P1** | sitemap·색인 | sitemap 648 유지, 타임캡슐 192 색인 잔존 0 확인(4~6주), lastmod·llms 기준일 빌드마다 갱신. | 색인 0 |
| POST-05 | **P1** | 정책 페이지 | 광고·제휴 파트너 변경 시 개인정보처리방침 최종 업데이트 갱신, 제휴 고지 배너·링크 앞 유지. | 고지 유지 |
| POST-06 | **P2** | 정기 점검 | 월 1회 robots.txt·ads.txt·sitemap.xml·llms.txt·정책 페이지 200·MIME·PII 0·플레이스홀더 0 점검. | 월간 기록 |

## 8. 적용 순서

- 1) robots.txt: 56번째 줄(Sitemap: https://dpick.net/sitemap-timecapsule-intl.xml) 1줄만 삭제. 나머지 55줄 유지.
- 2) sitemap.xml 생성 로직에서 타임캡슐 192 URL 블록 제거 → 648 URL.
- 3) 192 URL 을 410 Gone(+noindex) 또는 200+noindex 로 전환. robots.txt Disallow 추가 금지. 허브 404 유지.
- 4) llms.txt·llms-full.txt 타임캡슐 참조·기준일·사이트맵 URL 수 정리.
- 5) robots.txt·sitemap.xml Cloudflare 캐시 purge, Search Console sitemap 재제출.
- 6) ads.txt 는 건드리지 않는다. 정책 페이지 7종+PII·보안문자 최종 재확인.

## 9. 절대 기준 준수

- `data/manifest.json` 무변경(푸시 시 blob SHA 동일 확인) · 라이브 `articles.json` 무변경(444편·`updatedAt` 유지)
- 내부 명칭 0건(인명·팀명·브랜드 별칭) · PII 0건(실명·전화·개인 이메일·거주지)
- JSON schema `dpick-patch/adsense-crawl-tech-pack-v1`

## 10. 한계

- 192 URL 목록은 2026-12-31 06:23~06:31 KST 라이브 sitemap.xml 기준 전수다. 배포 전 sitemap 이 재생성됐다면 `/playground/timecapsule/` 패턴으로 다시 추출해 건수를 맞춰야 한다.
- sitemap.xml 생성·페이지 응답 전환은 비공개 소스(_worker.js/빌드)의 코드 변경이 필요하다. 이 패치는 데이터 레벨 명세와 robots.txt 1줄 삭제 지침(tailBefore/tailAfter·unifiedDiff·적용 후 SHA-256)을 제공한다.
- AdSense 계정 측 게시자 ID·ads.txt 승인 상태는 공개 엔드포인트로 확인할 수 없어 대시보드 확인 항목으로 분리했다.
- 상세 사이트맵 4종의 개별 URL 200 은 f6e7e5ac 감사에서 223/223 확인됐고, 이번 실측은 4개 파일 HTTP 200·URL 수·중복 0·lastmod 를 재확인했다.
- 법적 판단·AdSense 정책 최종 판정은 운영자·AdSense 심사 결과에 따른다.

---

## 부록 A. 제거 대상 타임캡슐 192 URL 전체 목록 (라이브 `sitemap.xml` 기준)

```text
https://dpick.net/playground/timecapsule/12-22
https://dpick.net/playground/timecapsule/12-23
https://dpick.net/playground/timecapsule/12-24
https://dpick.net/playground/timecapsule/12-25
https://dpick.net/playground/timecapsule/12-26
https://dpick.net/playground/timecapsule/12-27
https://dpick.net/playground/timecapsule/12-28
https://dpick.net/playground/timecapsule/12-29
https://dpick.net/playground/timecapsule/12-30
https://dpick.net/playground/timecapsule/12-31
https://dpick.net/playground/timecapsule/01-01
https://dpick.net/playground/timecapsule/01-02
https://dpick.net/playground/timecapsule/01-03
https://dpick.net/playground/timecapsule/01-04
https://dpick.net/playground/timecapsule/01-05
https://dpick.net/playground/timecapsule/01-06
https://dpick.net/playground/timecapsule/01-07
https://dpick.net/playground/timecapsule/2024-12-22
https://dpick.net/playground/timecapsule/2023-12-22
https://dpick.net/playground/timecapsule/2022-12-22
https://dpick.net/playground/timecapsule/2021-12-22
https://dpick.net/playground/timecapsule/2020-12-22
https://dpick.net/playground/timecapsule/2019-12-22
https://dpick.net/playground/timecapsule/2018-12-22
https://dpick.net/playground/timecapsule/2017-12-22
https://dpick.net/playground/timecapsule/2025-12-23
https://dpick.net/playground/timecapsule/2024-12-23
https://dpick.net/playground/timecapsule/2023-12-23
https://dpick.net/playground/timecapsule/2022-12-23
https://dpick.net/playground/timecapsule/2021-12-23
https://dpick.net/playground/timecapsule/2020-12-23
https://dpick.net/playground/timecapsule/2019-12-23
https://dpick.net/playground/timecapsule/2018-12-23
https://dpick.net/playground/timecapsule/2017-12-23
https://dpick.net/playground/timecapsule/2016-12-23
https://dpick.net/playground/timecapsule/2025-12-24
https://dpick.net/playground/timecapsule/2024-12-24
https://dpick.net/playground/timecapsule/2023-12-24
https://dpick.net/playground/timecapsule/2022-12-24
https://dpick.net/playground/timecapsule/2021-12-24
https://dpick.net/playground/timecapsule/2020-12-24
https://dpick.net/playground/timecapsule/2019-12-24
https://dpick.net/playground/timecapsule/2018-12-24
https://dpick.net/playground/timecapsule/2017-12-24
https://dpick.net/playground/timecapsule/2016-12-24
https://dpick.net/playground/timecapsule/2025-12-25
https://dpick.net/playground/timecapsule/2024-12-25
https://dpick.net/playground/timecapsule/2023-12-25
https://dpick.net/playground/timecapsule/2022-12-25
https://dpick.net/playground/timecapsule/2021-12-25
https://dpick.net/playground/timecapsule/2020-12-25
https://dpick.net/playground/timecapsule/2019-12-25
https://dpick.net/playground/timecapsule/2018-12-25
https://dpick.net/playground/timecapsule/2017-12-25
https://dpick.net/playground/timecapsule/2016-12-25
https://dpick.net/playground/timecapsule/2025-12-26
https://dpick.net/playground/timecapsule/2024-12-26
https://dpick.net/playground/timecapsule/2023-12-26
https://dpick.net/playground/timecapsule/2022-12-26
https://dpick.net/playground/timecapsule/2021-12-26
https://dpick.net/playground/timecapsule/2020-12-26
https://dpick.net/playground/timecapsule/2019-12-26
https://dpick.net/playground/timecapsule/2018-12-26
https://dpick.net/playground/timecapsule/2017-12-26
https://dpick.net/playground/timecapsule/2016-12-26
https://dpick.net/playground/timecapsule/2025-12-27
https://dpick.net/playground/timecapsule/2024-12-27
https://dpick.net/playground/timecapsule/2023-12-27
https://dpick.net/playground/timecapsule/2022-12-27
https://dpick.net/playground/timecapsule/2021-12-27
https://dpick.net/playground/timecapsule/2020-12-27
https://dpick.net/playground/timecapsule/2019-12-27
https://dpick.net/playground/timecapsule/2018-12-27
https://dpick.net/playground/timecapsule/2017-12-27
https://dpick.net/playground/timecapsule/2016-12-27
https://dpick.net/playground/timecapsule/2025-12-28
https://dpick.net/playground/timecapsule/2024-12-28
https://dpick.net/playground/timecapsule/2023-12-28
https://dpick.net/playground/timecapsule/2022-12-28
https://dpick.net/playground/timecapsule/2021-12-28
https://dpick.net/playground/timecapsule/2020-12-28
https://dpick.net/playground/timecapsule/2019-12-28
https://dpick.net/playground/timecapsule/2018-12-28
https://dpick.net/playground/timecapsule/2017-12-28
https://dpick.net/playground/timecapsule/2016-12-28
https://dpick.net/playground/timecapsule/2025-12-29
https://dpick.net/playground/timecapsule/2024-12-29
https://dpick.net/playground/timecapsule/2023-12-29
https://dpick.net/playground/timecapsule/2022-12-29
https://dpick.net/playground/timecapsule/2021-12-29
https://dpick.net/playground/timecapsule/2020-12-29
https://dpick.net/playground/timecapsule/2019-12-29
https://dpick.net/playground/timecapsule/2018-12-29
https://dpick.net/playground/timecapsule/2017-12-29
https://dpick.net/playground/timecapsule/2016-12-29
https://dpick.net/playground/timecapsule/2025-12-30
https://dpick.net/playground/timecapsule/2024-12-30
https://dpick.net/playground/timecapsule/2023-12-30
https://dpick.net/playground/timecapsule/2022-12-30
https://dpick.net/playground/timecapsule/2021-12-30
https://dpick.net/playground/timecapsule/2020-12-30
https://dpick.net/playground/timecapsule/2019-12-30
https://dpick.net/playground/timecapsule/2018-12-30
https://dpick.net/playground/timecapsule/2017-12-30
https://dpick.net/playground/timecapsule/2016-12-30
https://dpick.net/playground/timecapsule/2025-12-31
https://dpick.net/playground/timecapsule/2024-12-31
https://dpick.net/playground/timecapsule/2023-12-31
https://dpick.net/playground/timecapsule/2022-12-31
https://dpick.net/playground/timecapsule/2021-12-31
https://dpick.net/playground/timecapsule/2020-12-31
https://dpick.net/playground/timecapsule/2019-12-31
https://dpick.net/playground/timecapsule/2018-12-31
https://dpick.net/playground/timecapsule/2017-12-31
https://dpick.net/playground/timecapsule/2016-12-31
https://dpick.net/playground/timecapsule/2026-01-01
https://dpick.net/playground/timecapsule/2025-01-01
https://dpick.net/playground/timecapsule/2024-01-01
https://dpick.net/playground/timecapsule/2023-01-01
https://dpick.net/playground/timecapsule/2022-01-01
https://dpick.net/playground/timecapsule/2021-01-01
https://dpick.net/playground/timecapsule/2020-01-01
https://dpick.net/playground/timecapsule/2019-01-01
https://dpick.net/playground/timecapsule/2018-01-01
https://dpick.net/playground/timecapsule/2017-01-01
https://dpick.net/playground/timecapsule/2016-01-01
https://dpick.net/playground/timecapsule/2026-01-02
https://dpick.net/playground/timecapsule/2025-01-02
https://dpick.net/playground/timecapsule/2024-01-02
https://dpick.net/playground/timecapsule/2023-01-02
https://dpick.net/playground/timecapsule/2022-01-02
https://dpick.net/playground/timecapsule/2021-01-02
https://dpick.net/playground/timecapsule/2020-01-02
https://dpick.net/playground/timecapsule/2019-01-02
https://dpick.net/playground/timecapsule/2018-01-02
https://dpick.net/playground/timecapsule/2017-01-02
https://dpick.net/playground/timecapsule/2016-01-02
https://dpick.net/playground/timecapsule/2026-01-03
https://dpick.net/playground/timecapsule/2025-01-03
https://dpick.net/playground/timecapsule/2024-01-03
https://dpick.net/playground/timecapsule/2023-01-03
https://dpick.net/playground/timecapsule/2022-01-03
https://dpick.net/playground/timecapsule/2021-01-03
https://dpick.net/playground/timecapsule/2020-01-03
https://dpick.net/playground/timecapsule/2019-01-03
https://dpick.net/playground/timecapsule/2018-01-03
https://dpick.net/playground/timecapsule/2017-01-03
https://dpick.net/playground/timecapsule/2016-01-03
https://dpick.net/playground/timecapsule/2026-01-04
https://dpick.net/playground/timecapsule/2025-01-04
https://dpick.net/playground/timecapsule/2024-01-04
https://dpick.net/playground/timecapsule/2023-01-04
https://dpick.net/playground/timecapsule/2022-01-04
https://dpick.net/playground/timecapsule/2021-01-04
https://dpick.net/playground/timecapsule/2020-01-04
https://dpick.net/playground/timecapsule/2019-01-04
https://dpick.net/playground/timecapsule/2018-01-04
https://dpick.net/playground/timecapsule/2017-01-04
https://dpick.net/playground/timecapsule/2016-01-04
https://dpick.net/playground/timecapsule/2026-01-05
https://dpick.net/playground/timecapsule/2025-01-05
https://dpick.net/playground/timecapsule/2024-01-05
https://dpick.net/playground/timecapsule/2023-01-05
https://dpick.net/playground/timecapsule/2022-01-05
https://dpick.net/playground/timecapsule/2021-01-05
https://dpick.net/playground/timecapsule/2020-01-05
https://dpick.net/playground/timecapsule/2019-01-05
https://dpick.net/playground/timecapsule/2018-01-05
https://dpick.net/playground/timecapsule/2017-01-05
https://dpick.net/playground/timecapsule/2016-01-05
https://dpick.net/playground/timecapsule/2026-01-06
https://dpick.net/playground/timecapsule/2025-01-06
https://dpick.net/playground/timecapsule/2024-01-06
https://dpick.net/playground/timecapsule/2023-01-06
https://dpick.net/playground/timecapsule/2022-01-06
https://dpick.net/playground/timecapsule/2021-01-06
https://dpick.net/playground/timecapsule/2020-01-06
https://dpick.net/playground/timecapsule/2019-01-06
https://dpick.net/playground/timecapsule/2018-01-06
https://dpick.net/playground/timecapsule/2017-01-06
https://dpick.net/playground/timecapsule/2016-01-06
https://dpick.net/playground/timecapsule/2026-01-07
https://dpick.net/playground/timecapsule/2025-01-07
https://dpick.net/playground/timecapsule/2024-01-07
https://dpick.net/playground/timecapsule/2023-01-07
https://dpick.net/playground/timecapsule/2022-01-07
https://dpick.net/playground/timecapsule/2021-01-07
https://dpick.net/playground/timecapsule/2020-01-07
https://dpick.net/playground/timecapsule/2019-01-07
https://dpick.net/playground/timecapsule/2018-01-07
https://dpick.net/playground/timecapsule/2017-01-07
https://dpick.net/playground/timecapsule/2016-01-07
```

## 부록 B. `robots.txt` 수정안 — 변경 부분(꼬리)

삭제 전(56번째 줄까지, 끝부분):

```text
Sitemap: https://dpick.net/sitemap.xml
Sitemap: https://dpick.net/sitemap-index.xml
Sitemap: https://dpick.net/sitemap-timecapsule-intl.xml
```

삭제 후(55줄, 끝부분):

```text
Sitemap: https://dpick.net/sitemap.xml
Sitemap: https://dpick.net/sitemap-index.xml
```

- 그 밖의 1~53번째 줄은 라이브 원문 그대로 유지한다(변경 0).
- 결과: 1,265 B · 55줄 · SHA-256 `195cd0bad0e0cc02d7400a42cfad9aa3fdafa5b5342afda3204a25a7ec2d15d3`

