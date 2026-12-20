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
