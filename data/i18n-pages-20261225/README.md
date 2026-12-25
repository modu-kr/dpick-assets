# dpick.net 5개 페이지(+기사 상세) 다국어 미번역 제거 패키지 — 2026-12-25

대상: `https://dpick.net` 라이브 `v20261225a66-1` · `/` · `/community` · `/deals` · `/ranking` · `/original` · `/articles/*`(UI 라벨)
언어: `i18n.js` 지원 9개(`en, ja, zh, th, lo, km, fr, ru, vi`) + `ko` 원문.

## 먼저 볼 파일
| 파일 | 내용 |
|---|---|
| `MAPPING_TABLE.md` / `MAPPING_TABLE.json` | 원문·위치·현재 상태·제안 키명·패치 포인트 전수 매핑 |
| `SCAN_REPORT.md` / `scan_stats.json` | 페이지×언어별 라이브 렌더 잔존 한글·`data-tr-missing` 실측 |
| `PATCH_POINTS.md` | 지니 전달용 코드 패치 포인트 (`i18n.js` RX 18종, `app.js` 하드코딩 줄번호) |
| `patches/by_pack/{lang}.*.patch.json` | **드롭인 패치** — 해당 언어·팩 JSON에 그대로 병합 |
| `patches/{lang}.patch.json` | 통합 팩(모든 팩 키 합본, 언어별 1파일) |
| `patches/templates/` | 동적 문구 규칙 18종: `rules.json`(정규식) + `{lang}.rules.json`(언어별 템플릿) |
| `check_untranslated.py` | 미번역 자동 탐지(CI/로컬) — 아래 "검증" |
| `catalog_ui.json` | 스캔된 페이지별 UI 원문 카탈로그(체크리스트 E5 입력) |
| `check_report_before.json` / `check_report_after.json` | 패치 전/후 탐지 결과 |

## 적용 방법 (지니)
1. `patches/by_pack/{lang}.ui.patch.json` → `/assets/i18n/{lang}/ui.json`에 병합 (9개 언어, 각 244키 — 신규 UI + 브랜드 표기 누락 11키 + 공용 위젯용 home 118키 포함).
2. `patches/by_pack/{zh,km,fr,ru}.home.patch.json` → `{lang}/home.json` (118키, 빈 팩 채움).
3. `patches/by_pack/{lang}.articles-index.patch.json` → `{lang}/articles-index.json` (98키 = 신규 매거진 50편 제목·요약, 9개 언어).
4. `patches/by_pack/{zh,km,fr,ru}.articles.patch.json` → `{lang}/articles.json` (3,829키, 빈 팩 채움 — 기사 본문).
5. `patches/templates/{lang}.rules.json` + `rules.json` → `i18n.js`의 `RX`/`RULES_TXT`에 18개 규칙 추가(코드 스니펫은 `PATCH_POINTS.md`).

- 모든 패치는 `{"한국어 원문": "번역문"}` 평탄 DICT이며, 빈 값 0·플레이스홀더 불일치 0·금지 브랜드(Deficnet/DPIC 등) 0으로 검수했다.
- 패치 키는 누적형(기존 키 유지)이므로 기존 팩에 덮어쓰기 병합하면 된다.
- `patches/{lang}.patch.json` 통합 팩은 검수·일괄 적용용이며, 실제 배포는 `by_pack`(팩별 배치)을 권장한다. 통합 팩을 `ui.json`에 넣으면 페이지별 로드 용량이 커진다.

## 검증
```bash
# 패치 전(라이브 상태) — 25,021 errors (E1 키누락 15,887 + E5 카탈로그 미커버 9,134)
python3 check_untranslated.py --packs live/i18n --catalog catalog_ui.json --out check_report_before.json

# 패치 후 — 0 errors, 132 warnings(번역문 내 고유명사·URL 등 잔존 한글 경고)
python3 check_untranslated.py --packs live/i18n --patches patches/by_pack --catalog catalog_ui.json --out check_report_after.json
```
탐지 항목: E1 키 누락 · E2 빈 값 · E3 플레이스홀더 불일치 · E4 금지 브랜드 · E5 카탈로그 미커버 · W1 잔존 한글(경고). E가 1건이라도 있으면 종료코드 1.
`--packs` 폴더 레이아웃은 라이브 수집본 그대로 `{lang}.{pack}.json` (pack: `ui, home, articles-index, articles`)이다. `--live https://dpick.net` 으로 직접 받을 수도 있다(Cloudflare 403 시 `--packs` 사용).

## 규모 요약
| 패치 | 키 수 | 언어 |
|---|---:|---|
| `ui` | 244 | 9개 전부 |
| `home` | 118 | zh, km, fr, ru |
| `articles-index` | 98 | 9개 전부 |
| `articles` | 3,829 | zh, km, fr, ru |
| 템플릿 규칙 | 18 | 9개 전부 |

- 라이브 스캔: 6개 화면 × 9개 언어 렌더 → 고유 잔존 문자열 710개. UI 219(기존 팩 갭 44 + 신규 106 + 템플릿 샘플 68 + `한국어` 1), 매거진 제목 34·요약 42·alt 180, 외부 피드·상품 151, 기사 본문 84(1편 기준).
- 번역 제외(의도): 외부 커뮤니티 글·상품명·출처 필터·해시태그, 기사 상세 본문, `한국어` 원어 표기.

## 남은 것(범위 밖, 별도 트랙)
- 12-24~25 신규 매거진 50편의 **기사 본문**(제목·요약은 이번 패치로 커버) — `articles` 팩이 12-23 이전 3,829키만 보유.
- `/data/ranking100.json`의 상품별 자유 문구(상품명·메모)는 규칙으로 대부분 커버되나 상품별 신규 문구는 미커버 가능.
- 사전 재생성: 기존 팩(next)은 `i18n` 빌드 스크립트에서 이 패치를 합쳐야 다음 배포에도 유지된다(이 패키지는 드롭인 JSON + 코드 스니펫만 제공).

## 게시 위치
`modu-kr/dpick-assets` → `data/i18n-pages-20261225/` (다른 파일·`manifest.json` 건드리지 않는 신규 경로).
검증 커밋·jsDelivr URL은 이 파일 하단 "게시 검증" 문단 참고.

## 게시 검증
- 저장소: `modu-kr/dpick-assets` · 경로 `data/i18n-pages-20261225/` (신규 경로, 기존 파일·`manifest.json` 무변경)
- 패키지 게시 커밋(검증 기준): `50620943c7683bb9e091bec2f64ab39c08647511` (56개 파일)
- jsDelivr 커밋 고정 URL HTTP 200 + SHA-256 일치 확인:
  - `https://cdn.jsdelivr.net/gh/modu-kr/dpick-assets@50620943c7683bb9e091bec2f64ab39c08647511/data/i18n-pages-20261225/README.md`
  - `.../MAPPING_TABLE.md`, `.../check_untranslated.py`, `.../patches/stats.json`, `.../patches/templates/rules.json`,
    `.../patches/en.patch.json`, `.../patches/zh.patch.json`, `.../patches/by_pack/zh.articles.patch.json`, `.../patches/by_pack/en.ui.patch.json`
- 이 README 갱신 커밋은 패키지 커밋의 자식이며, 파일 내용은 동일하다(README만 변경).
