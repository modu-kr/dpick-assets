# DPick i18n patch — 2026-12-20

Live base: `v20261220c15` dictionaries (`/assets/i18n/*.json`, 1,309 keys) + 2 newly added keys
(`카테고리 접기`, `필터 해제`) = **1,311 keys per language, identical key set across all 9 languages**.

## Files

| File | Keys | Description |
|---|---:|---|
| `en.json`, `ja.json`, `zh.json`, `th.json`, `lo.json`, `km.json`, `fr.json`, `ru.json`, `vi.json` | 1,311 each | Complete drop-in dictionaries for `/assets/i18n/{lang}.json` |
| `ko.json` | 1,311 | Korean source master (identity map `{key: key}`) — reference for key parity; the runtime does not fetch `ko.json` (Korean is the default/source language) |
| `glossary-for-api-tr.json` | — | Glossary + forbidden-translation rules for the `/api/tr` Worker prompt/post-processing |

## What this patch fixes

- **U-2 (EN mistranslations)** — `재테크 → Personal Finance` (was *Financial Technology*), `댓글순 → Most Commented`, `최근 본 글 → Recently Viewed`, `핫딜 → Hot Deal`, `더쿠 → Theqoo` (was *TheKu*), plus ~110 more EN corrections (brand spellings, unit/number errors, awkward literals).
- **U-3 (Korean remnants)** — All 94 keys added to live since the QA snapshot (`카테고리 더 보기`, `쿠팡 파트너스 추천 상품`, source filter names incl. all 33 boards/outlets, `에디터 글`, ranking/affiliate notices, keyword & calculator-compare UI) are carried and re-translated naturally in all 9 languages. Two keys still missing on live are added: `카테고리 접기` (category collapse toggle) and `필터 해제` (clear filter aria-label).
- **U-4 (57 missing keys in 8 languages)** — All 57 calculator descriptions / disclaimers / briefing notice / `더 보기` keys are now present and human-quality in `ja, zh, th, lo, km, fr, ru, vi` (and the EN values were corrected too).
- **Thai critical fixes (유나 @una78 review)** — zero `บาท` (all KRW = `วอน`), zero `วอนวอน`; 10x unit errors fixed (200만원→2 ล้านวอน, 2,000만원→20 ล้านวอน, 12억원→1.2 พันล้านวอน, etc.); `최대혜택가 → ราคารวมส่วนลดสูงสุด`; `체크포인트 → จุดสำคัญ`; source glyphs/proper nouns restored to `Bobaedream / Ppomppu / Theqoo / Clien …` (no `สมบัติ`, `โม้`, `แตก`); ranking `위` fixed to `อันดับ` (and glossary rule forbids `รถเก๋ง`).
- **Common numeric fixes** — KRW amounts corrected in EN/TH/VI and other languages (e.g., ISA 2,000만원 was 2 million, 12억원 was 120 million, 150만원 was 150,000, 7천만원 이하 300만원 was 300 million) and currency unit labels (`円/元/рублей/ວັນ` → `ウォン/韩元/вон/ວອນ`).

## How to apply

1. Copy the 9 language files to the site's `/assets/i18n/` (local dict wins over the CDN fallback in `i18n.js`).
2. Bump `VER` in `assets/js/i18n.js` (cache-bust `?v=`).
3. Optional: also copy them to `modu-kr/dpick-assets` `assets/i18n/` — `i18n.js` merges that CDN dict (local overrides CDN) as a fallback.
4. Wire `glossary-for-api-tr.json` into the `/api/tr` Worker prompt and post-check (forbidden strings in `forbid_th`).

## CDN

- jsDelivr: `https://cdn.jsdelivr.net/gh/modu-kr/dpick-assets@main/data/i18n-patch-20261220/{lang}.json`
- GitHub Pages: `https://modu-kr.github.io/dpick-assets/data/i18n-patch-20261220/{lang}.json`

---

## v2 (2026-12-20 23:55 KST) — round6 glossary patch 병합 + 확정형 고지 + 태국어 잔여 오류 정리

- **glossary-for-api-tr.json** (`version: 2026-12-20.2`): una(@una78) round6 패치를 병합했다.
  - `rules` 7 → 16 (수식 기호 보호, 여행 고유명사 공식 로마자, 연출 이미지 AI 고지, 확정형 제휴 고지, 금융·세무·쇼핑 용어, 한글/영문 잔존 금지 등 +9)
  - `keep_original_terms` 53 → 58 (`AREX`, `아이랄로`→Airalo, `티켓스`→Tiqets, `유후인노모리`→Yufuin no Mori, `위택스`→WeTax)
  - `fixed_terms` 22 → 93 (여행 2탄 30 + review-momo 41). `th_clean`이 있는 15개는 `th` 값으로 `th_clean`을 채택하고, 한글 괄호 표기는 `th_with_korean_gloss`에 보존했다.
  - 기존 `취득세`는 `ภาษีโอนกรรมสิทธิ์` 유지 + `forbid_th`에 `ภาษีการซื้อกิจการ`·`ภาษีการได้มา` 추가(충돌 확정).
  - 충돌 확정: 생애최초 감면 = `การยกเว้น/ลดหย่อนภาษีสำหรับผู้ซื้อบ้านหลังแรก` / 연출 이미지 = 상품 문맥(`연출 이미지`)과 여행 문맥(`참고용 연출 이미지`, `AI 연출 이미지`) 분리.
  - `postprocess` 추가: `th_replace` 11개, `guarded_th_replace` 1개, `preserve_tokens`(`^`, `≤`, `㎡`), `forbid_th_global` 21개. `i18n_key_replacements`·`decisions`도 함께 수록.
- **조건부 제휴 고지 → 확정형 교체 (9개 언어, 2키씩)**: th·en은 round6 `i18n_replacements` 값 그대로, `DPIC` 오타 제거. ja·zh·vi·fr·ru·lo·km도 같은 2키의 조건부 표현(`ことがあります`, `可能`, `có thể`, `peut`, `может`, `ອາດ`, `អាច`)을 확정형으로 바꿨다.
- **th.json 태국어 잔여 오류 69키 보정** (round2 A1~A9·B 목록 + round6 forbid에 걸리는 기존 debt 키):
  - `생애최초 감면`·`생애최초 감면액` → `การยกเว้น/ลดหย่อนภาษีสำหรับผู้ซื้อบ้านหลังแรก`, `생애최초*` → `บ้านหลังแรก*`
  - `취득세`·`취득세 (감면 후)`·`주택 취득세 계산기`·`주택 취득세`·`취득세 계산 결과`·`· 적용 취득세율` → `ภาษีโอนกรรมสิทธิ์*`
  - `· 6억원 이하 1% …` 수식 → `(ราคาซื้อ×2 ÷ 300 ล้านวอน − 3)%`, `쿠팡·G마켓…예스24·아이허브` → `…YES24 และ iHerb…`(TikTok 제거)
  - 계산기·금융 용어: `연봉 실수령액 계산기`→`เครื่องคำนวณเงินเดือนสุทธิ`, `실수령액`→`เงินรับสุทธิ`, `주휴수당`→`ค่าจ้างวันหยุดรายสัปดาห์`, `세금우대`→`ภาษีอัตราพิเศษ`, `소득공제`→`ค่าลดหย่อนภาษีเงินได้`, `전세대출`→`สินเชื่อจอนเซ (Jeonse loan)`, `국민연금`→`กองทุนบำเหน็จบำนาญแห่งชาติ (NPS)`, `4대보험`→`ประกันสังคม 4 ประเภท`, `물타기`→`การเฉลี่ยราคาหุ้น`, `퇴직소득세`→`ภาษีเงินได้จากการชดเชยการออกจากงาน`, `로켓배송`→`บริการจัดส่ง Rocket Delivery`, `핫딜`→`ดีลเด็ด` 등
  - 값에 한글 잔존 0건, `บาท`·`วอนวอน`·`DPIC` 0건, 키 1,311개(전 언어 동일) 유지.
- 변경 키 수: th.json 71 · en.json 2 · ja/zh/vi/fr/ru/lo/km 각 2. `ko.json`은 원문 키 기준 그대로.
