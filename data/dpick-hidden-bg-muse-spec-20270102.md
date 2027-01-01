# 디픽넷 놀이터 「관광지 숨은그림찾기」 1~10탄 배경 풀 — 뮤즈(Muse) 제작 스펙

- 문서 ID: `dpick-hidden-bg-muse-spec-20270102` (JSON: `data/dpick-hidden-bg-muse-spec-20270102.json`)
- 작성: DPick.net Editorial · 기준일: 2027-01-02 (KST)
- 상태: 스테이징 전용 (라이브 `dpick.net` · `data/manifest.json` 무변경, 배경 이미지 생성 없음)
- 연계: `data/dpick-hidden-props-unified-100-20270102.json` (투명 누끼 소품 100종)

## 1. 요청 목적과 이전 반려 사유 해소

랜덤 풀 방식(깨끗한 배경 + 투명 누끼 소품 100종)의 1~10탄 한국 관광지 배경을 **뮤즈(Muse)**에 바로 요청할 수 있는 프롬프트·배치 영역(`zones`)·난이도·톤 가이드다.

| 이전 반려 사유 | 이 스펙의 해소 방식 |
|---|---|
| 가로 비율(1344×756) 반려 | 전 단계 1248×1872 세로 2:3 고정 · globalSpec.resolution |
| 밀도 부족 반려 | densityBoosters·decoyEnvironmentElements로 3~4배 환경 디테일 명시 · 깨끗한 플레이트 유지 |
| 일러스트풍 반려 | COMMON_PREFIX·COMMON_NEG·tone으로 극사실 DSLR 사진 고정 |
| AI 티·흐림·왜곡 | 카메라 스펙(35mm f/5.6 ISO100) 명시, 네거티브에 왜곡·블러·과보정 포함, QC 체크리스트 |
| 텍스트·워터마크·간판 글자 | TEXT_RULE + 현판·간판 무문자 장면 프롬프트 + QC 확대 확인 |
| 얼굴 클로즈업 | PEOPLE_RULE — 원경 뒷모습 실루엣만 허용 |
| 정답이 너무 잘 보임 | 소품 크기 단계별 상한(폭 5.0~7.5%) + toneMatchGuide 위장 배치 + 고난도 구역 |

## 2. 글로벌 제작 규격

- **해상도**: `1248×1872` 세로 `2:3` 고정
- **톤**: 자연광이 살아 있는 극사실 DSLR·잡지급 실사 사진 (일러스트·애니·3D·수채화 금지)
- **빛**: 한 장에 자연광 방향 1개로 통일 — 모든 그림자·하이라이트·접지 음영 방향이 일치해야 함. 따뜻한/차가운 색온도 혼용 금지.
- **깨끗한 플레이트**: 배경에 풀 소품 100종과 중복되는 느슨한 단독 사물(우산·카메라·랜턴·주전자·모자·책·공구·장난감·과일·꽃 등)을 두지 않는다. 밀도는 고정 건축·하늘·식물·지형·붙박이 장식으로만 채운다.
- **인물**: 얼굴 클로즈업 0건. 아주 작은 원경 뒷모습·실루엣만 허용(화면 높이 3% 이하, 소프트 포커스). 식별 가능한 얼굴·근경 어린이 금지.
- **텍스트**: 글자·숫자·한글·한자·간판·현판·배너·포스터·메뉴판·로고·워터마크·타임스탬프·UI 0건. 건축 현판·간판은 무문자 풍화면이거나 화면 밖으로.
- **밀도**: 전경·중경·원경 3층위, 재질별 미세 질감 3~4배 (`densityBoosters`, `decoyEnvironmentElements`)
- **납품 이미지**: WebP q82~85 · RGB 100% 불투명 · sRGB · EXIF/GPS 0 · 250~650KB 권장 · 2:3 크롭
- **컷 수**: 단계당 4컷 — `bg-01.webp`(기본, `prompt`) + `bg-02~04.webp`(대체·변주, `altPrompt` 기반, 다른 시드/시간대)

### 공통 프롬프트 접두어 (모든 단계 `musePrompt.prompt` 앞에 포함됨)

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing.
```

### 공통 네거티브 프롬프트 (모든 단계 공통)

```text
illustration, painting, anime, cartoon, watercolor, sketch, 3D render, CGI, digital art, over-processed HDR, oversaturated colors, blurry, out of focus, low resolution, motion blur, distorted architecture, warped straight lines, melted details, oversmooth plastic textures, text, letters, numbers, Korean hangul, hanja, signage, signboards, plaques, banners, labels, logos, brand marks, watermarks, signatures, license plates, UI elements, timestamps, close-up faces, portraits, recognizable people, children, foreground tourists, selfies, floating objects, cutout stickers, collage, heavy vignette, excessive lens flare, tilted horizon, borders, frames, split screen, duplicate objects
```

## 3. 1~10탄 관광지 목록과 중복 대조

| 단계 | 관광지 | 영문 | 지역 | 난이도 | 정답 수 | 소품 최장변 상한 |
|---|---|---|---|---|---|---|
| 1 | 경복궁 근정전 | Geunjeongjeon Hall, Gyeongbokgung Palace | 서울특별시 종로구 | beginner (Lv.1) | 4 | 폭 7.5% |
| 2 | 전주 한옥마을 | Jeonju Hanok Village | 전라북도 전주시 완산구 | beginner (Lv.2) | 4 | 폭 7.5% |
| 3 | 부산 감천문화마을 | Gamcheon Culture Village, Busan | 부산광역시 사하구 | beginner (Lv.3) | 4 | 폭 7.5% |
| 4 | 경주 첨성대 | Cheomseongdae Observatory, Gyeongju | 경상북도 경주시 | standard (Lv.4) | 5 | 폭 6.5% |
| 5 | 제주 성산일출봉 | Seongsan Ilchulbong, Jeju | 제주특별자치도 서귀포시 성산읍 | standard (Lv.5) | 5 | 폭 6.5% |
| 6 | 북촌 한옥마을 | Bukchon Hanok Village, Seoul | 서울특별시 종로구 | standard (Lv.6) | 5 | 폭 6.5% |
| 7 | 수원 화성 | Suwon Hwaseong Fortress | 경기도 수원시 팔달구 | challenge (Lv.7) | 6 | 폭 5.5% |
| 8 | 안동 하회마을 | Hahoe Folk Village, Andong | 경상북도 안동시 풍천면 | challenge (Lv.8) | 6 | 폭 5.5% |
| 9 | 여수 오동도·해상케이블카 | Odongdo Island & Marine Cable Car, Yeosu | 전라남도 여수시 수정동 | advanced (Lv.9) | 7 | 폭 5.0% |
| 10 | 순천만 습지 | Suncheonman Wetland | 전라남도 순천시 | advanced (Lv.10) | 7 | 폭 5.0% |

- 출처: data/dpick-hidden-v2-kr-tour-guide-20261231.md의 승인된 한국 관광지 1~10탄 목록을 그대로 사용.
- 11~20탄 대조: 11~20탄 전체 10곳 대조 완료 — 20곳 전수 중복 0건. 11~20탄 10곳(경포해변·설악산·명동·N서울타워·광장시장·동궁과 월지·해운대 블루라인파크·한강공원·남이섬·송도 센트럴파크)을 1~10탄 10곳과 전수 대조했다.

## 4. 난이도 밴드와 `zones.json` 설계

| 단계 | 밴드 | 정답 수 | 소품 최장변 범위(폭 기준) | 최소 이격 |
|---|---|---|---|---|
| 1~3 | beginner | 4 | 4.0%~7.5% | 12% |
| 4~6 | standard | 5 | 3.5%~6.5% | 10% |
| 7~8 | challenge | 6 | 3.0%~5.5% | 9% |
| 9~10 | advanced | 7 | 3.0%~5.0% | 8% |

- targetCount는 해당 단계에서 랜덤 풀 소품 중 뽑아 배치할 정답 수. 소품 최장변은 1248px 폭 기준 비율이며 합성 시 각 PNG의 alpha bbox 최장변 실측값으로 정규화한다 — 풀 A 50종은 약 410px(80% 정규화), 풀 B 50종은 440~474px(92% 정규화)이므로 고정 410px 환산을 쓰지 않고 소품별 실측 bbox로 목표 픽셀을 계산한다. 크기 범위는 단계별 하한(minPropLongAxisPctOfWidth)~상한(maxPropLongAxisPctOfWidth)이며, approved v3(1탄·14탄)는 정답 5개 고정이었으나 랜덤 풀은 개수를 4→7개로 단계별로 늘리고 크기를 줄이는 새 기준을 쓴다. 환산: 목표_긴변_px = pct/100 × 1248px, 소품_스케일 = 목표_긴변_px / alpha_bbox_긴변_px. 11~20 납품 zones.json의 minScale/maxScale 배율은 1.0 = 긴변 96px@1248w 기준이며 scale = pct × 0.13로 변환한다. beginner 상한 7.5%는 승인 14탄 최대 실측 7.37%를 넘지 않도록 맞췄다.
- 좌표계(11~20 납품 스키마): `xn, yn, wn, hn` 0~1 소수(좌상단 원점, x 오른쪽, y 아래) + `x, y, w, h` px(1248×1872). 구버전 호환용 `rectNorm [x,y,w,h]` 0~1000 정수와 `rectPx [x0,y0,x1,y1]`을 함께 기록한다.
- 스케일(11~20 납품 스키마): `minScale`·`maxScale` 배율 — 1.0 = 긴변 96px@1248w. 변환식 `scale = propScalePctOfWidth × 0.13` (예: 6.0~7.5% → 0.78~0.975). 존별 배율 상한은 단계 상한 이하로 클램핑했다.
- 변환식: `xn = rectNorm[0]/1000`, `x = round(xn×1248)`, `y = round(yn×1872)` 등. 배경 4장은 `backgrounds[4]`(`bg-01.webp`~`bg-04.webp`) 배열로 기록하며 각 항목에 safe/forbidden 존과 placementRules를 둔다.
- `zones.json` 위치: `assets/playground/hidden-v2/kr-tour-{NN}-{slug}/zones.json` (단계별 `zonesJsonFile` 값 그대로, 11~20 납품과 동일 경로)
- 배치 규칙: `rotationDegRange -12~+12`, `onePropPerZonePreferred true`, 접지 그림자 방향은 `lightDirection`과 일치, `clampToSafeZone true`, `avoidForbiddenZones true`. 7~10탄은 여유 존 1곳을 추가했다(6→7곳·7→8곳).
- 템플릿(1단계 예시)은 JSON의 `zonesJsonTemplateStage1`, 스키마는 `zonesJsonSchema`(schemaVersion 2.0) 참조.

## 5. 단계별 뮤즈 요청 팩

### 1. 경복궁 근정전 (Geunjeongjeon Hall, Gyeongbokgung Palace) — `kr-tour-01-geunjeongjeon`

- **지역**: 서울특별시 종로구 · **난이도**: beginner Lv.1 · 정답 4개 · 크기 4.0~7.5%
- **구도**: 근정전 정면 마당에서 낮은 눈높이(약 1.4m), 중앙 돌계단 축을 약간 왼쪽에 둔 대칭 구도
- **프레이밍**: 상단 1/4에 겹처마 지붕과 단청, 중단에 2층 월대와 중앙 계단, 하단 1/3에 화강암 마당·품계석 배열
- **빛/시점**: 늦은 오후 16:00~17:00 무렵 따뜻한 자연광 · 늦가을~초겨울(맑은 날, 나무 잎은 적게) · 빛 방향 `upper-left`
- **팔레트**: 따뜻한 회갈색 화강암, 먹회색 기와, 단청 청록·주홍 포인트, 연한 하늘색 (`#C3BBA9`, `#A69D8B`, `#8F8776`, `#6E6658`, `#3F5F5A`, `#9A4A32`, `#DCE6EF`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Geunjeongjeon Hall of Gyeongbokgung Palace in Seoul, viewed from the lower granite courtyard with the two-tier stone terrace and central staircase rising in the middle of the frame. Warm late-afternoon sunlight rakes in from the upper left across grey-beige granite flagstones with crisp joints and mottled weathering. The dark tiled hip-and-gable roof with painted dancheong eaves fills the top quarter, its wooden plaque completely blank with no lettering. Carved stone balustrades, a row of small blank rank stones, weathered stone terrace blocks and a dark bronze brazier add layered mid-ground detail. A couple of tiny distant visitors from behind near the far left terrace edge, soft focus. Dense 3-4x environmental detail: individual roof tiles, chipped stone edges, moss in the joints, long natural shadows across the pavement, clean empty foreground flagstones with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Geunjeongjeon Hall of Gyeongbokgung Palace from a three-quarter front-left angle: the two-tier stone terrace and the sweeping grey tiled hip-and-gable roof with dancheong painted eaves as the clear main landmark filling the upper half of the frame, broad granite flagstone courtyard and rank stones in the foreground, pale early-morning blue sky. Cool soft light from the right, long quiet shadows across the stones. All plaques, doors and signboards are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one or two tiny distant visitors seen from behind far across the courtyard. Extremely dense 3-4x texture in granite joints, roof tiles, dancheong paint and weathered wood; clean foreground flagstones with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 기와 골 한 장씩 구분되는 처마 지붕 · 화강암 판석 이음새·풍화 자국·이끼 · 월대 난간 동자와 석조 장식 · 품계석 줄과 마당의 원근감 · 단청 색 띠와 기둥 결 · 청동 화로(무문자)와 계단 측면

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 기와 끝 망와 장식 · 석조 난간 기둥 머리 · 마당의 갈라진 판석 · 계단 모서리 풍화면 · 월대 하부 그늘진 석재 틈

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-courtyard-left` | 마당 왼쪽 화강암 판석(햇살) | [55, 700, 310, 235] | 0.055,0.7,0.31,0.235 | 7.29 | 화강암 판석 바닥 | `#C3BBA9` | sunlit | daily, stationery, sports, toy | daily-03-purple-folding-umbrella, stationery-03-yellow-tape-measure, sports-02-pingpong-paddle, toy-04-paper-pinwheel | 6.0~7.5 | 0.78~0.975 |
| `z2-courtyard-right-shade` | 마당 오른쪽 그늘 판석 | [630, 730, 300, 215] | 0.63,0.73,0.3,0.215 | 6.45 | 화강암 판석(월대 그늘) | `#8B8577` | shade | camping, kitchen, accessory, daily | camping-01-brass-lantern, camping-03-red-thermos, daily-02-brass-desk-bell, accessory-05-brass-keys | 6.0~7.5 | 0.78~0.975 |
| `z3-stair-base-left` | 계단 왼쪽 석조 측벽 | [110, 520, 200, 150] | 0.11,0.52,0.2,0.15 | 3.0 | 화강암 계단 측면 | `#A69D8B` | soft | stationery, retro, tool | stationery-04-brass-compass, retro-03-pocket-watch, tool-03-wood-screwdriver | 5.0~7.0 | 0.65~0.91 |
| `z4-terrace-balustrade-right` | 월대 오른쪽 난간 하단 | [600, 455, 265, 140] | 0.6,0.455,0.265,0.14 | 3.71 | 석조 난간·석대 | `#B7AE9D` | soft | accessory, instrument, craft_sewing | accessory-01-pearl-brooch, accessory-03-leather-wristwatch, instrument-03-silver-flute, craft-button-gold-01 | 4.5~6.5 | 0.585~0.845 |
| `z5-rank-stone-left-mid` | 품계석 앞쪽 모서리(왼쪽 중단) | [330, 560, 140, 130] | 0.33,0.56,0.14,0.13 | 1.82 | 작은 석조 블록 | `#9A9282` | soft | toy, daily, board_puzzle | toy-01-wooden-spinning-top, daily-04-hand-mirror, game-rubik-cube-01 | 4.5~6.0 | 0.585~0.78 |
| `z6-terrace-corner-right-mid` | 월대 모서리 오른쪽 중단 | [520, 600, 210, 120] | 0.52,0.6,0.21,0.12 | 2.52 | 월대 측면 석재·화로 주변 | `#8F8776` | shade | seasonal_memorial, flora_nature, food_dessert | season-bell-gold-01, nature-acorn-01, food-macaron-berry-01 | 4.5~6.0 | 0.585~0.78 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-roof` | 하늘·지붕 능선 | [0, 0, 1000, 270] | 0.0,0.0,1.0,0.27 | 부양 불가 영역, 랜드마크 실루엣 보존 |
| `f2-central-plaque-door` | 중앙 어칸·현판 | [395, 300, 190, 175] | 0.395,0.3,0.19,0.175 | 현판 무문자 원칙 및 랜드마크 핵심부 |
| `f3-central-axis` | 중앙 진입 축 | [380, 725, 235, 260] | 0.38,0.725,0.235,0.26 | 시선 유도 축·원근 중심 보존 |

**톤 매칭 가이드**

- 위장(blend): 황동·청동 계열 소품은 따뜻한 석재 위에서 잘 위장됨 / 먹회색·갈색 레트로 소품은 월대 그늘(z2·z6)에 잘 어울림 / 나무 도구·악기는 단청 기둥 색과 조화
- 대비(pop): 보라 우산·빨간 보온병·파란 카라비너는 회갈색 마당에서 강한 대비 → 입문~보통 난이도용 / 노란 줄자·빨간 스테이플러는 햇살 받는 z1에서 눈에 띔
- 회피(avoid): 흰색·민트색 소품을 밝은 판석(z1) 정면에 두면 과도하게 도드라짐 / 금색 별·황금 장신구는 강한 햇살 반사가 있는 z1보다 그늘 z6 권장

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-01-geunjeongjeon/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-01-geunjeongjeon/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-01-geunjeongjeon/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-01-geunjeongjeon/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-01-geunjeongjeon/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-01-geunjeongjeon-bg-20270102.json`

### 2. 전주 한옥마을 (Jeonju Hanok Village) — `kr-tour-02-jeonju-hanok`

- **지역**: 전라북도 전주시 완산구 · **난이도**: beginner Lv.2 · 정답 4개 · 크기 4.0~7.5%
- **구도**: 한옥 마당 안에서 눈높이로 장독대·평상·툇마루 너머 기와지붕을 바라보는 구도(골목은 왼쪽 끝에만 살짝)
- **프레이밍**: 상단에 겹겹이 오르는 기와지붕, 중단에 회벽·목 창살 담장과 장독대, 하단에 젖은 화강암 마당 판석·나무 평상
- **빛/시점**: 이른 아침 07:30~08:30 부드러운 사광 · 봄 또는 초가을(맑은 날) · 빛 방향 `upper-right`
- **팔레트**: 따뜻한 목재 갈색, 회색 기와, 회벽 베이지, 장독 갈색, 처마 그늘 (`#7F7A70`, `#8A5B37`, `#B3A387`, `#6F4A2F`, `#5B5E63`, `#D8C9AE`, `#B5523B`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. A traditional hanok courtyard in Jeonju Hanok Village seen from the yard: a row of brown glazed onggi jars on a low stone platform in the right middle ground, a weathered wooden bench, a low stone-and-plaster wall, a wooden veranda and dark lattice windows, with layered curved grey giwa tile roofs rising across the upper half of the frame; only a narrow glimpse of the lane opens at the far left. Soft early-morning sunlight from the upper right, gentle shadows on damp granite flagstones. All doors, plaques, walls and signs are completely blank with no lettering. No close-up faces and no people near the camera; at most one tiny distant blurred figure from behind at the far doorway. Rich 3-4x detail in tile ridges, wood grain, plaster cracks, jar glazes and stone paving; clean empty foreground courtyard stones with no loose objects. Vertical 2:3 portrait.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Jeonju Hanok Village courtyard in overcast late-afternoon light after rain: a row of brown glazed onggi jars on a low stone platform, a weathered wooden bench, beige plaster-and-stone walls with dark wooden lattice windows, and layered curved grey giwa tile roofs as the main landmark across the upper-middle of the frame; wet flagstones reflect warm window light. All doors, plaques, walls and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant blurred figure from behind near the far doorway. Extremely dense 3-4x detail in tile ridges, jar glazes, plaster cracks and wet stone; clean foreground paving with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 겹겹이 포개진 기와지붕 곡선 · 목 창살과 문살 결 · 회벽 균열과 흙손 자국 · 장독 유약 반사와 돌단 · 골목 돌길 이음새와 이끼 · 화분·덩굴 식물

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 기와 끝 망와 · 장독 뚜껑 손잡이 · 평상 나무못과 결 · 담장 하단의 돌 조각 · 처마 서까래 끝

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-alley-paving-left` | 골목 돌길 왼쪽 | [50, 690, 320, 250] | 0.05,0.69,0.32,0.25 | 8.0 | 오래된 화강암 돌길 | `#7F7A70` | soft | daily, kitchen, accessory | daily-01-wooden-hanger, kitchen-03-blue-enamel-mug, accessory-05-brass-keys | 6.0~7.5 | 0.78~0.975 |
| `z2-wooden-bench-right` | 나무 평상 오른쪽 | [640, 690, 300, 210] | 0.64,0.69,0.3,0.21 | 6.3 | 나무 평상 판자 | `#8A5B37` | sunlit | stationery, retro, accessory | stationery-05-wood-clipboard, retro-02-cassette-tape, accessory-02-horn-rimmed-glasses | 6.0~7.5 | 0.78~0.975 |
| `z3-jar-platform-right-mid` | 장독대 오른쪽 중단 | [640, 500, 300, 160] | 0.64,0.5,0.3,0.16 | 4.8 | 장독 받침 돌단 | `#7D5A44` | soft | kitchen, food_dessert, tableware_cooking | kitchen-05-brass-mortar-pestle, food-croissant-01, tableware-teapot-01 | 5.0~7.0 | 0.65~0.91 |
| `z4-low-wall-base-left-mid` | 낮은 돌담 하단 왼쪽 중단 | [80, 520, 240, 150] | 0.08,0.52,0.24,0.15 | 3.6 | 회벽·돌담 하단 | `#B3A387` | soft | flora_nature, craft_sewing, toy, sea_travel | travel-seashell-01, craft-thimble-brass-01, toy-01-wooden-spinning-top | 5.0~6.5 | 0.65~0.845 |
| `z5-hanok-doorstep-center` | 한옥 문턱/툇마루 중단 | [360, 430, 260, 120] | 0.36,0.43,0.26,0.12 | 3.12 | 목재 문턱·툇마루 | `#6F4A2F` | shade | instrument, office_study, board_puzzle | instrument-04-wood-metronome, office-globe-mini-01, game-chess-knight-01 | 4.5~6.0 | 0.585~0.78 |
| `z6-veranda-edge-right-upper` | 툇마루 끝 오른쪽 상단 | [650, 350, 290, 130] | 0.65,0.35,0.29,0.13 | 3.77 | 나무 툇마루 끝 | `#7A5334` | soft | tableware_cooking, bath_beauty, seasonal_memorial | tableware-fork-01, bath-perfume-bottle-01, season-giftbox-red-01 | 4.5~6.0 | 0.585~0.78 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-roof` | 하늘·기와지붕 상단 | [0, 0, 1000, 320] | 0.0,0.0,1.0,0.32 | 부양 불가·지붕 곡선 보존 |
| `f2-alley-center` | 골목 원근 중심 | [380, 560, 250, 380] | 0.38,0.56,0.25,0.38 | 원경 보행자·시선 축 보존 |

**톤 매칭 가이드**

- 위장(blend): 갈색 목재·황동 소품은 평상과 툇마루에서 위장 / 회색·흰빛 소품은 회벽·돌담 하단에서 위장
- 대비(pop): 빨간 립스틱·빨간 실타래·노란 포스티잇은 회벽과 돌길에서 강한 대비
- 회피(avoid): 어두운 검정 소품을 처마 그늘(z5)에 두면 실루엣이 뭉개짐

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-02-jeonju-hanok/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-02-jeonju-hanok/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-02-jeonju-hanok/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-02-jeonju-hanok/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-02-jeonju-hanok/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-02-jeonju-hanok-bg-20270102.json`

### 3. 부산 감천문화마을 (Gamcheon Culture Village, Busan) — `kr-tour-03-gamcheon`

- **지역**: 부산광역시 사하구 · **난이도**: beginner Lv.3 · 정답 4개 · 크기 4.0~7.5%
- **구도**: 계단 아래에서 위쪽 골목을 올려다보는 눈높이 세로 구도
- **프레이밍**: 상단에 겹겹이 쌓인 파스텔 지붕과 작은 창문, 중단에 계단참과 담장, 하단에 콘크리트 계단과 화분
- **빛/시점**: 맑은 오전 09:30~10:30 · 봄~가을(맑은 날) · 빛 방향 `upper-left`
- **팔레트**: 파스텔 민트·하늘·겨자·코랄 외벽, 회색 콘크리트 계단, 짙은 창틀 (`#CFC9BD`, `#A9C7B8`, `#E3C36B`, `#C98A76`, `#7FA7C9`, `#B9B3A6`, `#5E7E9A`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Gamcheon Culture Village in Busan, a steep hillside maze of stacked small houses painted faded mint, sky blue, mustard, coral and cream, seen from the lower concrete stairway looking up, vertical 2:3. Concrete steps with chipped edges and a painted curb rise in the foreground, potted plants and small green shrubs line the steps, flat rooftops with railings, water tanks and tangled cables fill the mid-ground, a narrow glimpse of the harbor and distant hills in the upper right. Bright clear morning sunlight from the upper left, crisp shadows. Every wall is blank: no murals with text, no lettering, no signs. A tiny distant silhouette of a resident from behind on the far stairs. Dense 3-4x detail in peeling paint, stair joints, window frames, pipes and potted leaves; clean foreground steps with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Gamcheon Culture Village hillside in golden-hour light, seen from a small rooftop terrace looking down the stepped alleys: stacked pastel houses with mint, sky-blue, mustard and coral walls and small blank windows as the clear landmark across the upper frame, concrete stairways and painted curbs in the foreground, warm light from the right. All walls, windows, doors and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant silhouette from behind far down the steps. Extremely dense 3-4x detail in chipped paint, concrete steps, metal railings and roof tiles; clean foreground landings with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 지붕·창문·배관이 겹겹이 쌓인 층위 · 콘크리트 계단 모서리와 도장 벗겨짐 · 화분·덩굴 식물 · 담장 페인트 질감과 얼룩 · 옥상 물탱크·난간·전선

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 계단 난간 볼트 · 옥상 물탱크 · 벽면 배수관 · 화분 받침 · 지붕 위 작은 환풍구

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-stairs-left` | 콘크리트 계단 왼쪽 | [50, 700, 310, 240] | 0.05,0.7,0.31,0.24 | 7.44 | 콘크리트 계단 디딤판 | `#CFC9BD` | sunlit | daily, toy, sports | daily-05-green-watering-can, toy-02-red-toy-train, sports-05-mini-skateboard | 6.0~7.5 | 0.78~0.975 |
| `z2-terrace-roof-right-mid` | 옥상 바닥 오른쪽 중단 | [650, 520, 290, 180] | 0.65,0.52,0.29,0.18 | 5.22 | 파스텔 옥상 바닥 | `#D9C9A8` | sunlit | kitchen, camping, bath_beauty | kitchen-02-wood-whisk, camping-02-folding-steel-cup, bath-rubber-duck-01 | 5.0~7.0 | 0.65~0.91 |
| `z3-painted-wall-left-mid` | 노란 외벽 하단 왼쪽 중단 | [70, 470, 250, 190] | 0.07,0.47,0.25,0.19 | 4.75 | 페인트 외벽 하단 | `#E3C36B` | soft | accessory, stationery, craft_sewing | accessory-04-silk-scarf, stationery-01-red-stapler, craft-spool-red-01 | 5.0~7.0 | 0.65~0.91 |
| `z4-stair-landing-center` | 계단참 중단 | [370, 560, 250, 190] | 0.37,0.56,0.25,0.19 | 4.75 | 콘크리트 계단참 | `#B9B3A6` | soft | food_dessert, tableware_cooking, board_puzzle | food-donut-pink-01, tableware-plate-blue-01, game-dice-red-01 | 5.0~6.5 | 0.65~0.845 |
| `z5-painted-curb-right-lower` | 코랄색 계단 턱 오른쪽 하단 | [650, 720, 290, 200] | 0.65,0.72,0.29,0.2 | 5.8 | 페인트 콘크리트 턱 | `#C98A76` | soft | flora_nature, seasonal_memorial, electronics_gadget | nature-rose-head-pink-01, season-snowglobe-01, tech-earbuds-case-01 | 5.0~6.5 | 0.65~0.845 |
| `z6-balcony-rail-left-upper` | 발코니 난간 턱 왼쪽 상단 | [120, 320, 230, 130] | 0.12,0.32,0.23,0.13 | 2.99 | 발코니 난간 상판 | `#7FA7C9` | sunlit | office_study, sea_travel | office-sticky-note-yellow-01, travel-binoculars-black-01 | 4.0~5.5 | 0.52~0.715 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky` | 하늘 | [0, 0, 1000, 240] | 0.0,0.0,1.0,0.24 | 부양 불가 |
| `f2-sea-gap` | 항구 바다 원경 | [430, 330, 150, 220] | 0.43,0.33,0.15,0.22 | 원경 초점 보존 |
| `f3-distant-houses` | 원경 언덕 집들 | [620, 330, 380, 180] | 0.62,0.33,0.38,0.18 | 배경 층위 보존 |

**톤 매칭 가이드**

- 위장(blend): 회색·베이지 소품은 콘크리트 계단에서 위장 / 파란 소품은 하늘·파란 외벽과 조화
- 대비(pop): 빨간 소품·노란 소품은 파스텔 벽에서 강한 대비 / 보라 우산은 코랄 턱 위에서 눈에 띔
- 회피(avoid): 파스텔 외벽과 같은 색의 큰 소품은 윤곽이 사라짐

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-03-gamcheon/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-03-gamcheon/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-03-gamcheon/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-03-gamcheon/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-03-gamcheon/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-03-gamcheon-bg-20270102.json`

### 4. 경주 첨성대 (Cheomseongdae Observatory, Gyeongju) — `kr-tour-04-cheomseongdae`

- **지역**: 경상북도 경주시 · **난이도**: standard Lv.4 · 정답 5개 · 크기 3.5~6.5%
- **구도**: 첨성대 왼쪽 대각선 앞에서 약간 올려다보는 눈높이 세로 구도
- **프레이밍**: 상단 중앙에 첨성대 상부와 맑은 하늘, 중단에 27단 화강암 몸체와 초석, 하단에 보리밭·흙길
- **빛/시점**: 가을 늦은 오후 15:30~16:30 황금빛 사광 · 가을(황금빛 들녘) · 빛 방향 `upper-left`
- **팔레트**: 황금빛 초록 들녘, 회백색 화강암, 갈색 흙길, 연한 가을 하늘 (`#9AA15A`, `#B6AD9C`, `#A7A094`, `#8B9A55`, `#C9C4B4`, `#DCE6EF`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Cheomseongdae stone observatory in Gyeongju, the 7th-century granite bottle-shaped tower centered slightly left in the upper middle of the frame, its 27 tiers of granite blocks sharply defined. A golden-green barley field surrounds the base, crossed by a pale gravel path at the lower right; soft golden late-afternoon sunlight comes from the upper left, casting long gentle shadows across the grass and the stone. Distant low hills and a few pine trees on the horizon under a pale clear sky. Vertical 2:3 portrait composition, no people near camera, no signage, no plaque lettering. Extremely dense natural texture: individual grass blades, weathered granite seams, pebbles on the path, subtle stone moss; clean empty field and path foreground with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Cheomseongdae Observatory in Gyeongju from the front-right at sunrise: the full rounded granite tower body in clear view in the upper-middle of the frame, soft pink-gold light from the left, dew on the golden barley field, a gravel path and low stone bench in the foreground. All plaques and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant figure from behind on the far path. Extremely dense 3-4x detail in granite block joints, field stalks, gravel and stone weathering; clean foreground grass and gravel with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 첨성대 화강암 27단 줄눈과 풍화 · 보리밭 이삭 한 올 한 올 · 흙길 자갈과 바퀴 자국 · 초석 주변 잡초와 이끼 · 원경 소나무·낮은 능선

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 첨성대 남쪽 사다리 돌출부 · 들녘 돌멩이 · 흙길 경계 돌 · 마른 풀 포기

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-field-left` | 보리밭 왼쪽 하단 | [50, 730, 310, 220] | 0.05,0.73,0.31,0.22 | 6.82 | 보리밭 흙·작물 사이 | `#9AA15A` | sunlit | flora_nature, food_dessert, toy | nature-acorn-01, food-banana-01, toy-01-wooden-spinning-top | 5.5~6.5 | 0.715~0.845 |
| `z2-gravel-path-right` | 자갈 흙길 오른쪽 하단 | [650, 770, 290, 170] | 0.65,0.77,0.29,0.17 | 4.93 | 밝은 자갈 흙길 | `#B6AD9C` | sunlit | sports, camping, tool | sports-03-silver-stopwatch, camping-04-blue-carabiner, tool-04-spirit-level | 5.5~6.5 | 0.715~0.845 |
| `z3-observatory-base-right` | 첨성대 초석 오른쪽 | [620, 460, 320, 140] | 0.62,0.46,0.32,0.14 | 4.48 | 화강암 초석·기단 | `#A7A094` | soft | craft_sewing, stationery, accessory | craft-safety-pin-01, stationery-02-feather-fountain-pen, accessory-01-pearl-brooch | 4.5~6.0 | 0.585~0.78 |
| `z4-field-mid-left` | 보리밭 왼쪽 중단 | [70, 480, 250, 170] | 0.07,0.48,0.25,0.17 | 4.25 | 들녘 풀밭 | `#8B9A55` | soft | flora_nature, seasonal_memorial, bath_beauty | nature-feather-blue-01, season-paper-crane-01, bath-perfume-bottle-01 | 5.0~6.5 | 0.65~0.845 |
| `z5-stone-bench-center` | 돌 의자/석대 중단 | [360, 600, 250, 130] | 0.36,0.6,0.25,0.13 | 3.25 | 오래된 화강암 석대 | `#9A9384` | soft | retro, board_puzzle, office_study | retro-03-pocket-watch, game-domino-01, office-binder-clip-01 | 5.0~6.5 | 0.65~0.845 |
| `z6-low-wall-right-mid` | 낮은 돌담 오른쪽 중단 | [650, 620, 290, 130] | 0.65,0.62,0.29,0.13 | 3.77 | 낮은 화강암 담장 상단 | `#8F8878` | soft | tableware_cooking, electronics_gadget, sea_travel | tableware-fork-01, tech-usb-drive-01, travel-starfish-orange-01 | 4.5~6.0 | 0.585~0.78 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky` | 하늘 | [0, 0, 1000, 260] | 0.0,0.0,1.0,0.26 | 부양 불가 |
| `f2-observatory-body` | 첨성대 몸체 | [390, 190, 230, 330] | 0.39,0.19,0.23,0.33 | 랜드마크 형태 보존·줄눈 훼손 금지 |
| `f3-center-path` | 중앙 진입 흙길 | [390, 735, 200, 245] | 0.39,0.735,0.2,0.245 | 시선 축 보존 |

**톤 매칭 가이드**

- 위장(blend): 회색 돌·황동 소품은 화강암 초석과 석대에서 위장 / 갈색·노란 소품은 황금빛 들녘에서 위장
- 대비(pop): 파란 가위·빨간 소품은 초록 들녘에서 강한 대비 / 빨간 종이학은 어두운 돌담보다 풀숲에 두면 은은
- 회피(avoid): 초록 식물 소품을 풀숲 중앙에 두면 배경과 융합되어 과도하게 어려움

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-04-cheomseongdae/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-04-cheomseongdae/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-04-cheomseongdae/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-04-cheomseongdae/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-04-cheomseongdae/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-04-cheomseongdae-bg-20270102.json`

### 5. 제주 성산일출봉 (Seongsan Ilchulbong, Jeju) — `kr-tour-05-seongsan`

- **지역**: 제주특별자치도 서귀포시 성산읍 · **난이도**: standard Lv.5 · 정답 5개 · 크기 3.5~6.5%
- **구도**: 일출봉 서쪽 잔디 산책로에서 눈높이로 동쪽 능선을 바라보는 세로 구도
- **프레이밍**: 좌상단에 성산일출봉 분화구 능선, 우중단에 푸른 바다, 하단에 현무암 돌밭·잔디·나무 울타리
- **빛/시점**: 일출 직후 07:00~08:00 부드러운 아침 햇살 · 봄(유채·새싹) 또는 초가을 · 빛 방향 `upper-right`
- **팔레트**: 검은 현무암, 초록 잔디, 푸른 바다, 회색 자갈길, 낡은 나무 울타리 (`#4D4A46`, `#7C9654`, `#8B6C4A`, `#B0A693`, `#5C5852`, `#5F8FA8`, `#D9E8EF`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Seongsan Ilchulbong tuff cone on Jeju Island rising in the upper left above a bright green coastal meadow, its steep vegetated cliffs and layered volcanic rock clearly visible. In the foreground black basalt rock clusters, a weathered wooden fence on the right and a pale pebble path; on the right side calm blue sea reaching a soft horizon. Fresh early-morning sunlight from the upper right with a gentle sunrise glow, dew on the grass. Vertical 2:3 portrait composition, no people near the camera, no signage, no lettering. Extremely rich natural texture: porous basalt holes, individual grass blades, weathered fence wood grain, small pebbles, distant sea sparkle; clean foreground rocks and path with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Seongsan Ilchulbong on Jeju in late-afternoon warm side light from the left: the green tuff cone ridge with its crater rim clearly visible in the upper-left, deeper blue sea on the right, black basalt rocks, grass slope and an old wooden fence in the foreground. All plaques and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant silhouette from behind on the far ridge path. Extremely dense 3-4x detail in basalt pores, grass blades, weathered fence wood and sea sparkle; clean foreground grass and pebble path with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 현무암 구멍과 부서진 면 · 잔디·들풀 한 포기씩 · 나무 울타리 결·못·풍화 · 자갈 밭 알갱이 · 바다 수평선과 잔물결

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 현무암 바위 틈 · 울타리 말뚝 · 잔디 사이 작은 돌 · 해안 절벽 풀

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-basalt-left` | 현무암 돌밭 왼쪽 하단 | [50, 700, 320, 250] | 0.05,0.7,0.32,0.25 | 8.0 | 검은 현무암 바위 면 | `#4D4A46` | soft | camping, tool, retro | camping-01-brass-lantern, tool-02-brass-wrench, retro-01-vintage-film-camera | 5.5~6.5 | 0.715~0.845 |
| `z2-grass-slope-left-mid` | 잔디 비탈 왼쪽 중단 | [70, 490, 260, 180] | 0.07,0.49,0.26,0.18 | 4.68 | 푸른 잔디 비탈 | `#7C9654` | sunlit | flora_nature, sports, toy | nature-rose-head-pink-01, sports-01-badminton-shuttlecock, toy-05-rocking-horse | 5.0~6.5 | 0.65~0.845 |
| `z3-wooden-fence-right-lower` | 나무 울타리 오른쪽 하단 | [650, 700, 300, 240] | 0.65,0.7,0.3,0.24 | 7.2 | 낡은 나무 울타리·풀밭 | `#8B6C4A` | soft | daily, kitchen, tableware_cooking | daily-01-wooden-hanger, kitchen-04-silver-ladle, tableware-plate-blue-01 | 5.5~6.5 | 0.715~0.845 |
| `z4-pebble-path-center` | 자갈 산책로 중앙 하단 | [385, 720, 235, 200] | 0.385,0.72,0.235,0.2 | 4.7 | 밝은 자갈 흙길 | `#B0A693` | sunlit | accessory, office_study, board_puzzle | accessory-03-leather-wristwatch, office-paperclip-red-01, game-playing-card-01 | 5.0~6.5 | 0.65~0.845 |
| `z5-stone-wall-center-mid` | 돌담 모서리 중단 | [350, 520, 240, 150] | 0.35,0.52,0.24,0.15 | 3.6 | 현무암 돌담 | `#5C5852` | soft | craft_sewing, bath_beauty, seasonal_memorial | craft-spool-red-01, bath-comb-wood-01, season-lantern-red-01 | 5.0~6.0 | 0.65~0.78 |
| `z6-grass-terrace-right-mid` | 잔디 턱 오른쪽 중단 | [660, 470, 290, 190] | 0.66,0.47,0.29,0.19 | 5.51 | 해안 잔디 터 | `#8FA35C` | sunlit | food_dessert, electronics_gadget, sea_travel | food-strawberry-01, tech-usb-drive-01, travel-luggage-tag-01 | 5.0~6.5 | 0.65~0.845 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-horizon` | 하늘·해안 수평선 | [0, 0, 1000, 270] | 0.0,0.0,1.0,0.27 | 부양 불가·수평선 보존 |
| `f2-tuff-cone` | 일출봉 분화구 절벽면 | [150, 120, 520, 320] | 0.15,0.12,0.52,0.32 | 랜드마크 핵심부 보존 |
| `f3-ocean-right` | 바다 수면 오른쪽 중단 | [620, 300, 380, 150] | 0.62,0.3,0.38,0.15 | 수면 반사·수평선 보존 |

**톤 매칭 가이드**

- 위장(blend): 검은 현무암 위 검은색·짙은 남색 소품은 위장 / 초록 소품은 잔디 비탈에서 위장 / 갈색 목재 소품은 울타리 옆에서 위장
- 대비(pop): 빨간 립스틱·빨간 종이학·은색 USB는 검은 돌밭에서 강한 대비 / 흰색 소품은 초록 잔디에서 도드라짐
- 회피(avoid): 하늘색·바다색 소품을 바다 경계에 두면 배경에 묻힘

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-05-seongsan-ilchulbong/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-05-seongsan-ilchulbong/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-05-seongsan-ilchulbong/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-05-seongsan-ilchulbong/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-05-seongsan-ilchulbong/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-05-seongsan-ilchulbong-bg-20270102.json`

### 6. 북촌 한옥마을 (Bukchon Hanok Village, Seoul) — `kr-tour-06-bukchon`

- **지역**: 서울특별시 종로구 · **난이도**: standard Lv.6 · 정답 5개 · 크기 3.5~6.5%
- **구도**: 가파른 돌계단 골목 꼭대기에서 아래로 내려다보며 겹겹이 낮아지는 기와지붕과 먼 도심을 조망하는 높은 시점
- **프레이밍**: 상단에 계단식으로 낮아지는 기와지붕과 먼 도심 스카이라인, 좌우에 한옥 담장·대문, 하단에 젖은 화강암 돌계단
- **빛/시점**: 이른 오전 08:00~09:00 따뜻한 사광 · 봄~가을(맑은 날) · 빛 방향 `upper-left`
- **팔레트**: 회색 기와, 회벽·화강암 담장, 목재 대문, 먼 도심의 연회색 빌딩 (`#918B80`, `#BCAE95`, `#7A5232`, `#A89D89`, `#5C5348`, `#A79F90`, `#C9D6E3`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. A steep stone stair-alley in Bukchon Hanok Village, Seoul, seen from an elevated viewpoint at the top of the steps looking down over stacked grey giwa tile roofs toward a faint modern Seoul skyline in the far upper background (plain low city buildings only, no towers and no broadcast mast). A weathered wooden gate, plaster-and-stone hanok walls, granite blocks and a small planting ledge frame the descending steps. Warm soft morning sunlight from the upper left. Every wall, gate plaque and door is blank with no lettering or signs. No close-up faces; at most one tiny distant blurred figure from behind far down the steps. Extremely dense 3-4x detail in roof tile rows, plaster texture, granite blocks, wood grain and plant leaves; clean empty foreground stone steps with no loose objects. Vertical 2:3 portrait.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Bukchon Hanok Village steep stair-alley after light rain from the top of the steps looking down: wet grey cobblestones reflecting soft overcast light, layered giwa tile roofs stepping down toward a faint plain city skyline with no towers and no broadcast mast, plaster-and-stone hanok walls, a weathered wooden gate and granite steps in the foreground. All walls, gates, plaques and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant blurred figure from behind far down the slope. Extremely dense 3-4x detail in wet cobblestones, roof tiles, plaster and wooden lattice; clean foreground steps with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 내려가는 기와지붕 리듬 · 회벽·화강암 담장 블록 · 목 대문 못·경첩·결 · 돌계단 마모면 · 화분·담쟁이 식물

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 기와 끝 망와 · 담장 기단석 · 대문 문고리(무문자) · 계단 옆 배수 홈

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-cobble-alley-left` | 골목 돌바닥 왼쪽 하단 | [50, 700, 330, 240] | 0.05,0.7,0.33,0.24 | 7.92 | 오래된 화강암 골목 바닥 | `#918B80` | soft | daily, accessory, retro | daily-02-brass-desk-bell, accessory-05-brass-keys, retro-04-brass-compass | 5.5~6.5 | 0.715~0.845 |
| `z2-hanok-wall-right-mid` | 한옥 담장 하단 오른쪽 중단 | [650, 500, 300, 180] | 0.65,0.5,0.3,0.18 | 5.4 | 회벽·화강암 담장 하단 | `#BCAE95` | soft | stationery, craft_sewing, bath_beauty | stationery-01-red-stapler, craft-yarn-ball-pink-01, bath-lipstick-red-01 | 5.0~6.5 | 0.65~0.845 |
| `z3-wooden-gate-step-right-lower` | 나무 대문 석계단 오른쪽 하단 | [650, 720, 300, 210] | 0.65,0.72,0.3,0.21 | 6.3 | 대문 앞 화강암 계단 | `#7A5232` | soft | kitchen, tableware_cooking, board_puzzle | kitchen-03-blue-enamel-mug, tableware-mug-ceramic-01, game-dice-red-01 | 5.5~6.5 | 0.715~0.845 |
| `z4-planting-ledge-left-mid` | 화분 선반 왼쪽 중단 | [70, 480, 250, 190] | 0.07,0.48,0.25,0.19 | 4.75 | 돌 선반·화분 옆 | `#A89D89` | soft | flora_nature, toy, seasonal_memorial | nature-pinecone-01, toy-03-windup-robot, season-giftbox-red-01 | 5.0~6.5 | 0.65~0.845 |
| `z5-eave-ledge-left-upper` | 처마 끝 선반 왼쪽 상단 | [90, 330, 260, 130] | 0.09,0.33,0.26,0.13 | 3.38 | 기와 처마·목 선반 | `#5C5348` | shade | instrument, office_study, electronics_gadget | instrument-04-wood-metronome, office-globe-mini-01, tech-earbuds-case-01 | 4.5~6.0 | 0.585~0.78 |
| `z6-stone-step-center-lower` | 돌계단 중앙 하단 | [380, 720, 240, 190] | 0.38,0.72,0.24,0.19 | 4.56 | 화강암 계단 | `#A79F90` | soft | food_dessert, sports, camping | food-croissant-01, sports-03-silver-stopwatch, camping-05-brass-whistle | 5.0~6.5 | 0.65~0.845 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-skyline` | 하늘·먼 스카이라인 | [0, 0, 1000, 300] | 0.0,0.0,1.0,0.3 | 부양 불가·원경 보존 |
| `f2-alley-perspective` | 골목 원근 중심 | [360, 540, 260, 160] | 0.36,0.54,0.26,0.16 | 원경 보행자·시선 축 보존 |

**톤 매칭 가이드**

- 위장(blend): 회색·갈색 소품은 돌바닥과 기와 처마에서 위장 / 베이지 소품은 회벽 담장에서 위장
- 대비(pop): 빨간 스테이플러·파란 에나멜 머그·빨간 립스틱은 회벽에서 강한 대비
- 회피(avoid): 짙은 회색 소품을 처마 그늘(z5)에 두면 윤곽이 사라짐

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-06-bukchon-hanok/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-06-bukchon-hanok/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-06-bukchon-hanok/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-06-bukchon-hanok/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-06-bukchon-hanok/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-06-bukchon-hanok-bg-20270102.json`

### 7. 수원 화성 (Suwon Hwaseong Fortress) — `kr-tour-07-suwon-hwaseong`

- **지역**: 경기도 수원시 팔달구 · **난이도**: challenge Lv.7 · 정답 6개 · 크기 3.0~5.5%
- **구도**: 성벽 아래 잔디 해자 쪽에서 성벽을 오른쪽 위로 올려다보는 세로 구도
- **프레이밍**: 오른쪽에 곡선으로 뻗은 성벽과 여장, 중단 왼쪽에 성벽 하단과 소나무, 하단에 마른 잔디와 흙길
- **빛/시점**: 늦가을 오후 15:30~16:30 따뜻한 사광 · 늦가을(마른 잔디·단풍 소나무) · 빛 방향 `upper-left`
- **팔레트**: 회갈색 화강암 성벽, 붉은 벽돌 여장, 마른 잔디, 짙은 소나무 잎 (`#A49A63`, `#9D9484`, `#8D6F58`, `#938A7B`, `#5E6B4A`, `#D8D2C4`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Suwon Hwaseong Fortress, a long curving stone-and-brick fortress wall sweeping from the lower right toward the upper left, its crenellated brick parapet and granite block courses crisply detailed. In the upper left distance a traditional Korean pavilion roof silhouette, its signboard blank with no lettering; old pine trees frame the right edge. Below the wall a dry autumn grass moat and a dirt path fill the lower left. Warm late-afternoon sunlight from the upper left highlights the rough granite faces and long mortar joints. Vertical 2:3 portrait composition, no people near the camera, no signs, no plaque lettering. Extremely dense 3-4x texture in individual stone blocks, brick rows, dry grass stalks, pine needles; clean foreground grass and path with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Suwon Hwaseong Fortress wall seen from below at clear midday with cool bright light from the right: the long curved grey stone wall with brick battlements and the gate pavilion roof as the clear landmark across the upper half of the frame, dry grass slope and granite base stones in the foreground, crisp blue sky. All plaques, pavilion boards and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant figure from behind on the wall path. Extremely dense 3-4x detail in granite blocks, brick courses, roof tiles and dry grass; clean foreground grass and stone with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 성벽 화강암 블록 이음새·풍화 · 붉은 벽돌 여장 줄눈 · 마른 잔디·억새 포기 · 소나무 껍질·바늘 · 성벽 하단 잡초와 이끼

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 여장 총안 모서리 · 성벽 배수 홈 · 성벽 하단 깬 돌 · 마른 풀 포기

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-dry-grass-left-lower` | 마른 잔디 해자 왼쪽 하단 | [50, 740, 310, 210] | 0.05,0.74,0.31,0.21 | 6.51 | 마른 잔디·흙 | `#A49A63` | sunlit | camping, flora_nature, tool | camping-03-red-thermos, nature-acorn-01, tool-03-wood-screwdriver | 4.5~5.5 | 0.585~0.715 |
| `z2-wall-face-right-mid` | 성벽 석면 오른쪽 중단 | [650, 460, 300, 200] | 0.65,0.46,0.3,0.2 | 6.0 | 화강암 성벽면 | `#9D9484` | sunlit | accessory, stationery, craft_sewing | accessory-02-horn-rimmed-glasses, stationery-04-brass-compass, craft-button-gold-01 | 4.5~5.5 | 0.585~0.715 |
| `z3-brick-parapet-right-lower` | 벽돌 여장 하단 오른쪽 하단 | [650, 690, 300, 220] | 0.65,0.69,0.3,0.22 | 6.6 | 붉은 벽돌 여장 면 | `#8D6F58` | soft | daily, retro, board_puzzle | daily-01-wooden-hanger, retro-02-cassette-tape, game-domino-01 | 4.5~5.5 | 0.585~0.715 |
| `z4-wall-base-left-mid` | 성벽 하단 왼쪽 중단 | [70, 500, 250, 180] | 0.07,0.5,0.25,0.18 | 4.5 | 화강암 기단석 | `#938A7B` | soft | kitchen, tableware_cooking, office_study | kitchen-01-cast-iron-kettle, tableware-fork-01, office-globe-mini-01 | 4.5~5.5 | 0.585~0.715 |
| `z5-stone-step-center-lower` | 석계단 중앙 하단 | [370, 790, 250, 160] | 0.37,0.79,0.25,0.16 | 4.0 | 성벽 앞 석계단 | `#A79F90` | soft | sports, toy, bath_beauty | sports-01-badminton-shuttlecock, toy-01-wooden-spinning-top, bath-comb-wood-01 | 4.5~5.5 | 0.585~0.715 |
| `z6-wall-ledge-center-mid` | 성벽 중단 선반 | [360, 560, 250, 160] | 0.36,0.56,0.25,0.16 | 4.0 | 성벽 바깥 석재 선반 | `#8F8878` | soft | food_dessert, seasonal_memorial, electronics_gadget | food-macaron-berry-01, season-bell-gold-01, tech-alarm-clock-red-01 | 4.0~5.5 | 0.52~0.715 |
| `z7-center-stone-terrace` | 성벽 앞 중앙 석재 터 | [340, 420, 300, 130] | 0.34,0.42,0.3,0.13 | 3.9 | 화강암 성벽 앞 판석 | `#A69C8B` | sunlit | retro, office_study, bath_beauty | retro-03-pocket-watch, office-globe-mini-01, bath-comb-wood-01 | 4.0~5.5 | 0.52~0.715 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky` | 하늘 | [0, 0, 1000, 280] | 0.0,0.0,1.0,0.28 | 부양 불가 |
| `f2-pavilion` | 전각 지붕 실루엣 | [200, 100, 600, 300] | 0.2,0.1,0.6,0.3 | 랜드마크 실루엣·현판 보존 |
| `f3-pine-canopy` | 소나무 수관 | [700, 60, 300, 320] | 0.7,0.06,0.3,0.32 | 수관 형태 보존 |
| `f4-gate-opening` | 중앙 성문 통로 | [390, 720, 200, 60] | 0.39,0.72,0.2,0.06 | 시선 축 보존 |

**톤 매칭 가이드**

- 위장(blend): 회색·갈색 소품은 석벽·벽돌에서 위장 / 황동 소품은 따뜻한 햇살 받는 석면에서 위장
- 대비(pop): 빨간 보온병·파란 소품은 마른 잔디에서 강한 대비 / 노란 포스티잇·주황 불가사리는 벽돌 여장에서 눈에 띔
- 회피(avoid): 붉은 벽돌과 비슷한 붉은 갈색 소품은 여장 위에서 위장되므로 고난도에 권장

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-07-suwon-hwaseong/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-07-suwon-hwaseong/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-07-suwon-hwaseong/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-07-suwon-hwaseong/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-07-suwon-hwaseong/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-07-suwon-hwaseong-bg-20270102.json`

### 8. 안동 하회마을 (Hahoe Folk Village, Andong) — `kr-tour-08-hahoe`

- **지역**: 경상북도 안동시 풍천면 · **난이도**: challenge Lv.8 · 정답 6개 · 크기 3.0~5.5%
- **구도**: 넓은 마당에서 초가집과 느티나무를 바라보는 눈높이 세로 구도
- **프레이밍**: 상단에 초가 지붕과 흰 회벽, 오른쪽에 커다란 느티나무, 중단에 돌담·장독대, 하단에 모래 마당과 흙길
- **빛/시점**: 오후 16:00~17:00 부드러운 황금빛 · 늦여름~초가을(짚 지붕 선명) · 빛 방향 `upper-left`
- **팔레트**: 황금빛 짚지붕, 모래 마당, 흙벽, 회색 돌담, 장독 갈색 (`#CBB894`, `#8F8672`, `#8A5F43`, `#7E5A36`, `#B99A5E`, `#6E7F4E`, `#D6C7A6`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Hahoe Folk Village in Andong, traditional thatched-roof houses with thick golden straw roofs and pale earth-and-plaster walls, wide sandy yard in the foreground, earthenware jars on a stone platform, a low granite wall and a huge old zelkova tree at the right edge, distant river bend and low hills behind. Soft golden late-afternoon sunlight from the upper left, long gentle shadows on the sand. Vertical 2:3 portrait composition, no people near the camera, no signs, no lettering on any gate or plaque. Extremely dense 3-4x texture in individual straw bundles, woven roof edges, sand ripples, clay jars, stone blocks and tree bark; clean foreground sand with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Hahoe Folk Village yard in hazy morning light from the right with thin mist near the river: the thatched-roof house and its earthen walls as the clear landmark in the upper-middle, a great old zelkova tree canopy on the right, a sandy yard, a jar platform and a wooden veranda in the foreground. All plaques, doors and signs are blank with no lettering, no text, no logos and no watermarks. No close-up faces and no people near the camera — at most one tiny distant figure from behind far across the yard. Extremely dense 3-4x detail in thatch strands, mud wall texture, tree bark, jar glazes and sand ripples; clean foreground sand with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 초가 지붕 짚 단위·새끼줄 · 모래 마당 자국과 결 · 장독 유약·뚜껑 · 돌담 블록과 이끼 · 느티나무 껍질·가지

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 초가 용마루 새끼줄 · 장독 뚜껑 손잡이 · 돌담 모서리 돌 · 모래 마당 밟힌 자국

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-sandy-yard-left` | 모래 마당 왼쪽 하단 | [50, 700, 330, 240] | 0.05,0.7,0.33,0.24 | 7.92 | 고운 모래 마당 | `#CBB894` | sunlit | daily, toy, sports | daily-04-hand-mirror, toy-04-paper-pinwheel, sports-04-red-referee-whistle | 4.5~5.5 | 0.585~0.715 |
| `z2-stone-wall-right-mid` | 돌담 하단 오른쪽 중단 | [650, 500, 300, 180] | 0.65,0.5,0.3,0.18 | 5.4 | 화강암 돌담 하단 | `#8F8672` | soft | stationery, craft_sewing, accessory | stationery-05-wood-clipboard, craft-thimble-brass-01, accessory-01-pearl-brooch | 4.0~5.5 | 0.52~0.715 |
| `z3-jar-platform-right-lower` | 장독대 돌단 오른쪽 하단 | [650, 710, 300, 210] | 0.65,0.71,0.3,0.21 | 6.3 | 장독 받침 돌단 | `#8A5F43` | soft | kitchen, tableware_cooking, food_dessert | kitchen-02-wood-whisk, tableware-plate-blue-01, food-banana-01 | 4.5~5.5 | 0.585~0.715 |
| `z4-veranda-left-mid` | 툇마루 끝 왼쪽 중단 | [70, 480, 250, 190] | 0.07,0.48,0.25,0.19 | 4.75 | 나무 툇마루 | `#7E5A36` | shade | instrument, retro, board_puzzle | instrument-02-ukulele, retro-05-rotary-telephone, game-chess-knight-01 | 4.5~5.5 | 0.585~0.715 |
| `z5-gate-step-center-mid` | 대문 문턱 중단 | [360, 520, 240, 120] | 0.36,0.52,0.24,0.12 | 2.88 | 흙벽 대문 앞 나무 문턱 | `#6D4A2E` | soft | bath_beauty, office_study, seasonal_memorial | bath-perfume-bottle-01, office-binder-clip-01, season-paper-crane-01 | 4.0~5.5 | 0.52~0.715 |
| `z6-sandy-path-center-lower` | 모래 흙길 중앙 하단 | [380, 750, 240, 160] | 0.38,0.75,0.24,0.16 | 3.84 | 모래 흙길 | `#BDA87F` | soft | camping, electronics_gadget, flora_nature | camping-05-brass-whistle, tech-earbuds-case-01, nature-feather-blue-01 | 4.0~5.5 | 0.52~0.715 |
| `z7-center-plaster-wall-base` | 흙벽 하단 중앙 | [340, 340, 300, 170] | 0.34,0.34,0.3,0.17 | 5.1 | 흙벽·회벽 하단 | `#B8A98C` | shade | stationery, instrument, food_dessert | stationery-02-feather-fountain-pen, instrument-05-maracas, food-banana-01 | 4.0~5.5 | 0.52~0.715 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-river` | 하늘·강 원경 | [0, 0, 1000, 280] | 0.0,0.0,1.0,0.28 | 부양 불가·원경 보존 |
| `f2-thatch-roof` | 초가 지붕 상단 | [200, 100, 600, 220] | 0.2,0.1,0.6,0.22 | 랜드마크 형태 보존 |
| `f3-zelkova-tree` | 느티나무 수관 | [700, 60, 300, 340] | 0.7,0.06,0.3,0.34 | 고목 형태 보존 |
| `f4-center-walkway` | 중앙 마당 동선 | [380, 650, 240, 100] | 0.38,0.65,0.24,0.1 | 시선 축 보존 |

**톤 매칭 가이드**

- 위장(blend): 황금빛·갈색 소품은 짚지붕·모래 마당에서 위장 / 회색 소품은 돌담에서 위장
- 대비(pop): 빨간 선물상자·빨간 소품은 모래 마당에서 강한 대비 / 분홍 마카롱은 흙벽 앞에서 은은하게
- 회피(avoid): 모래색과 같은 베이지 소품은 모래 마당 한가운데에서 과도하게 위장

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-08-hahoe/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-08-hahoe/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-08-hahoe/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-08-hahoe/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-08-hahoe/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-08-hahoe-bg-20270102.json`

### 9. 여수 오동도·해상케이블카 (Odongdo Island & Marine Cable Car, Yeosu) — `kr-tour-09-odongdo`

- **지역**: 전라남도 여수시 수정동 · **난이도**: advanced Lv.9 · 정답 7개 · 크기 3.0~5.0%
- **구도**: 섬 안쪽 산책로에서 바다 쪽으로 트인 지점, 눈높이 세로 구도
- **프레이밍**: 상단에 해상케이블카가 지나는 하늘과 바다, 좌측에 동백나무 숲, 중단에 돌계단·바닥, 하단에 나무 데크 산책로
- **빛/시점**: 맑은 오전 09:00~10:00 · 겨울~초봄(동백꽃 만개) · 빛 방향 `upper-left`
- **팔레트**: 나무 데크 갈색, 동백 짙은 초록과 빨간 꽃, 회색 바위, 푸른 바다 (`#8F6F4D`, `#8E8878`, `#6A655C`, `#8A6845`, `#486B3C`, `#5F8FA8`, `#C24A4A`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Odongdo Island in Yeosu: the Yeosu Marine Cable Car is the clear landmark — large white-and-blue gondola cabins with red accent stripes, fully visible mid-size on taut steel cables crossing the upper third of the frame from a tall lattice pylon on the left ridge toward the island station, all cabins plain with no lettering or logos. Below, a weathered wooden boardwalk leads through a dense evergreen camellia grove with red blossoms, stone steps on the left, a rocky shore and calm blue sea opening on the right. Bright clear morning sunlight from the upper left filtering through leaves, dappled shadows on the boardwalk. No people near the camera, no close-up faces; no signage, no lettering anywhere. Extremely dense 3-4x texture in boardwalk planks and nails, camellia leaf gloss, rock surfaces, sea sparkle and cushion moss; clean foreground boardwalk with no loose objects. Vertical 2:3 portrait.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Odongdo Island path in soft overcast light with a misty sea and wet boardwalk: the Yeosu Marine Cable Car gondola cabins, large and clearly visible mid-size on taut steel cables crossing the upper third of the frame below a tall lattice pylon, camellia grove and rocky shore beside the wooden boardwalk, plain cabins with no lettering or logos. No lettering, no text, no signage, no logos and no watermarks anywhere. No close-up faces and no people near the camera — at most one tiny distant silhouette from behind far along the path. Extremely dense 3-4x detail in wet deck planks, camellia leaves, rock moss and seawater sheen; clean foreground boardwalk with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 데크 판자 결·못·마모 · 동백 잎 광택과 꽃 · 바위 이끼·균열 · 바다 잔물결·빛 반사 · 돌계단 이음새

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 데크 난간 볼트 · 바위 틈 조약돌 · 갯바위 표면 지의류 반점 · 이끼 낀 돌

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-boardwalk-left` | 나무 데크 왼쪽 하단 | [50, 720, 330, 220] | 0.05,0.72,0.33,0.22 | 7.26 | 나무 데크 판자 | `#8F6F4D` | soft | sea_travel, daily, food_dessert | travel-binoculars-black-01, daily-03-purple-folding-umbrella, food-donut-pink-01 | 4.0~5.0 | 0.52~0.65 |
| `z2-stone-steps-left-mid` | 돌계단 왼쪽 중단 | [70, 480, 250, 200] | 0.07,0.48,0.25,0.2 | 5.0 | 돌계단 디딤판 | `#8E8878` | soft | accessory, stationery, craft_sewing | accessory-03-leather-wristwatch, stationery-03-yellow-tape-measure, craft-spool-red-01 | 4.0~5.0 | 0.52~0.65 |
| `z3-rock-right-lower` | 바닷가 바위 오른쪽 하단 | [650, 720, 300, 200] | 0.65,0.72,0.3,0.2 | 6.0 | 회색 해안 바위 | `#6A655C` | sunlit | camping, kitchen, tool | camping-02-folding-steel-cup, kitchen-05-brass-mortar-pestle, tool-01-red-hammer | 4.0~5.0 | 0.52~0.65 |
| `z4-wooden-railing-right-mid` | 나무 난간 오른쪽 중단 | [660, 510, 290, 180] | 0.66,0.51,0.29,0.18 | 5.22 | 나무 난간 상판 | `#8A6845` | soft | instrument, retro, office_study | instrument-03-silver-flute, retro-02-cassette-tape, office-paperclip-red-01 | 3.5~5.0 | 0.455~0.65 |
| `z5-camellia-bush-base-center` | 동백나무 아래 중앙 하단 | [385, 690, 235, 190] | 0.385,0.69,0.235,0.19 | 4.46 | 흙·낙엽·동백 뿌리 주변 | `#486B3C` | shade | flora_nature, seasonal_memorial, bath_beauty | nature-feather-blue-01, season-snowglobe-01, bath-perfume-bottle-01 | 4.0~5.0 | 0.52~0.65 |
| `z6-stone-path-center-mid` | 돌산책로 중단 | [370, 520, 250, 140] | 0.37,0.52,0.25,0.14 | 3.5 | 화강암 산책로 바닥 | `#A39A88` | soft | tableware_cooking, electronics_gadget, board_puzzle | tableware-fork-01, tech-usb-drive-01, game-playing-card-01 | 3.5~5.0 | 0.455~0.65 |
| `z7-shore-edge-lower-center` | 갯바위 가장자리 중앙 최하단 | [385, 890, 235, 70] | 0.385,0.89,0.235,0.07 | 1.65 | 낮은 해안 바위·모래 경계 | `#7C766A` | soft | craft_sewing, food_dessert, toy | craft-safety-pin-01, food-banana-01, toy-02-red-toy-train | 3.5~4.5 | 0.455~0.585 |
| `z8-eye-level-stone-ledge-center-upper` | 중앙 상단 난간 아래 석재 턱 | [430, 430, 220, 80] | 0.43,0.43,0.22,0.08 | 1.76 | 화강암 난간 하부 턱 | `#8C877B` | soft | retro, instrument, office_study | retro-02-cassette-tape, instrument-03-silver-flute, office-binder-clip-01 | 3.5~5.0 | 0.455~0.65 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-cable` | 하늘·케이블카 동선 | [0, 0, 1000, 300] | 0.0,0.0,1.0,0.3 | 부양 불가·케이블카 원경 보존 |
| `f2-ocean-horizon` | 바다 수평선 | [0, 300, 1000, 120] | 0.0,0.3,1.0,0.12 | 수평선·수면 반사 보존 |
| `f3-camellia-canopy` | 동백나무 수관 | [60, 150, 360, 280] | 0.06,0.15,0.36,0.28 | 수관·꽃 보존 |

**톤 매칭 가이드**

- 위장(blend): 갈색 소품은 데크·난간에서 위장 / 회색 소품은 돌계단·바위에서 위장 / 초록 소품은 동백 숲에서 위장
- 대비(pop): 빨간 소품은 동백꽃과 어울려 자연스럽게 섞임(고난도) / 노란·파란 소품은 데크 위에서 강한 대비
- 회피(avoid): 빨간 소품을 빨간 동백꽃 바로 옆에 두면 찾기 어려움(난도 상승)

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-09-odongdo/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-09-odongdo/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-09-odongdo/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-09-odongdo/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-09-odongdo/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-09-odongdo-bg-20270102.json`

### 10. 순천만 습지 (Suncheonman Wetland) — `kr-tour-10-suncheonman`

- **지역**: 전라남도 순천시 · **난이도**: advanced Lv.10 · 정답 7개 · 크기 3.0~5.0%
- **구도**: 탐방로 입구 데크에서 갈대밭 S자 물길을 내려다보는 눈높이 세로 구도
- **프레이밍**: 상단에 멀리 낮은 산과 맑은 하늘, 중단에 황금빛 갈대밭과 S자 나무 데크, 하단에 데크 판자와 갯벌 물길
- **빛/시점**: 늦은 오후 16:30~17:30 황금빛 역광 · 겨울(황금빛 갈대·맑은 공기) · 빛 방향 `upper-left`
- **팔레트**: 황금빛 갈대, 갈색 나무 데크, 짙은 갯벌, 연한 겨울 하늘 (`#8D7452`, `#B39A5E`, `#6E6353`, `#8A6E4C`, `#A89058`, `#C9B77E`, `#D9E4EC`)

**뮤즈 프롬프트 (그대로 붙여넣기)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Suncheonman Wetland, an S-shaped weathered wooden boardwalk winding through vast golden reed beds, shallow tidal mudflat and narrow water channels glinting in the late-afternoon sun, distant low hills and a pale clear sky. Golden late-afternoon light from the upper left backlights the reed plumes, long shadows across the boardwalk planks and wooden posts. A few tiny distant birds in flight. Vertical 2:3 portrait composition, no people near the camera, no signage, no information boards, no lettering. Extremely dense 3-4x texture in individual reed stalks and fluffy plumes, weathered boardwalk planks, rope railings, cracked mud and water reflections; clean foreground boardwalk with no loose objects.
```

**대체 프롬프트 (반려 시/다양성용)**

```text
Ultra-photorealistic editorial travel photograph, vertical portrait composition 2:3 (final 1248 x 1872), captured on a full-frame DSLR with a 35mm lens at f/5.6, ISO 100, natural daylight only, tack-sharp edge to edge, deep realistic shadow detail, true-to-life color science, subtle fine film grain, magazine-quality framing. Suncheonman Wetland at sunrise with soft mist rising from the water channels and pale pink light from the right: the S-curved wooden boardwalk leading into the reed beds as the clear landmark, golden reed plumes, mudflat edges and shallow water channels in the foreground, distant low hills under a pale sky. No lettering, no text, no signage, no logos and no watermarks anywhere. No close-up faces and no people near the camera — at most one tiny distant figure from behind far on the boardwalk. Extremely dense 3-4x detail in reed stalks, wet wood planks, mudflat ripples and water reflections; clean foreground boardwalk with no loose objects. Vertical 2:3 portrait.
```

**네거티브**: 위 `공통 네거티브 프롬프트` 그대로 사용.

**밀도 부스터**: 갈대 줄기·이삭·바람 결 · 데크 판자 결·못·마모 · 갯벌 균열·물길 반사 · 나무 난간 밧줄 · 원경 능선·철새

**자연 위장 요소(환경 디테일, 풀 소품 아님)**: 데크 난간 말뚝 · 갈대 포기 사이 갯벌 · 물길 경계 진흙 · 떨어진 갈대 잎

| 존 | 배치 영역 | rectNorm [x,y,w,h] | xn,yn,wn,hn | 면적% | 바닥/재질 | 톤 | 빛 | 추천 카테고리 | 예시 소품 | 크기(폭%) | 배율(min~max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z1-boardwalk-left` | 나무 데크 왼쪽 하단 | [50, 720, 330, 210] | 0.05,0.72,0.33,0.21 | 6.93 | 나무 데크 판자 | `#8D7452` | soft | daily, camping, sea_travel | daily-05-green-watering-can, camping-04-blue-carabiner, travel-passport-blue-01 | 3.5~5.0 | 0.455~0.65 |
| `z2-reed-edge-left-mid` | 갈대밭 경계 왼쪽 중단 | [70, 480, 260, 200] | 0.07,0.48,0.26,0.2 | 5.2 | 갈대 줄기·갯벌 경계 | `#B39A5E` | sunlit | flora_nature, food_dessert, bath_beauty, sea_travel | travel-seashell-01, food-croissant-01, bath-rubber-duck-01 | 4.0~5.0 | 0.52~0.65 |
| `z3-mudflat-right-lower` | 갯벌 오른쪽 하단 | [650, 730, 300, 190] | 0.65,0.73,0.3,0.19 | 5.7 | 젖은 갯벌 | `#6E6353` | soft | sea_travel, craft_sewing, tool | travel-starfish-orange-01, craft-button-gold-01, tool-04-spirit-level | 3.5~5.0 | 0.455~0.65 |
| `z4-wooden-railing-right-mid` | 나무 난간 오른쪽 중단 | [660, 510, 290, 180] | 0.66,0.51,0.29,0.18 | 5.22 | 나무 난간 상판 | `#8A6E4C` | soft | accessory, stationery, board_puzzle | accessory-02-horn-rimmed-glasses, stationery-04-brass-compass, game-domino-01 | 3.5~4.5 | 0.455~0.585 |
| `z5-boardwalk-landing-center` | 데크 계단참 중앙 하단 | [380, 700, 240, 180] | 0.38,0.7,0.24,0.18 | 4.32 | 나무 데크 계단참 | `#917654` | soft | kitchen, tableware_cooking, retro | kitchen-03-blue-enamel-mug, tableware-teapot-01, retro-03-pocket-watch | 3.5~5.0 | 0.455~0.65 |
| `z6-reed-clump-center-mid` | 갈대 포기 중앙 중단 | [370, 520, 250, 130] | 0.37,0.52,0.25,0.13 | 3.25 | 갈대 포기 아래 흙 | `#A89058` | sunlit | office_study, seasonal_memorial, electronics_gadget | office-globe-mini-01, season-paper-crane-01, tech-usb-drive-01 | 3.5~4.5 | 0.455~0.585 |
| `z7-mudflat-edge-bottom-center` | 갯벌 가장자리 중앙 최하단 | [380, 890, 240, 70] | 0.38,0.89,0.24,0.07 | 1.68 | 젖은 갯벌 경계 | `#756C5B` | soft | sports, toy, instrument | sports-01-badminton-shuttlecock, toy-04-paper-pinwheel, instrument-04-wood-metronome | 3.0~4.5 | 0.39~0.585 |
| `z8-right-reed-bank-upper` | 오른쪽 갈대밭 상단 둔덕 | [580, 320, 300, 170] | 0.58,0.32,0.3,0.17 | 5.1 | 갈대·풀둔덕 | `#B79F63` | sunlit | flora_nature, craft_sewing, bath_beauty | nature-pinecone-01, craft-safety-pin-01, bath-soap-bar-pink-01 | 3.5~5.0 | 0.455~0.65 |

**금지 구역**

| id | 영역 | rectNorm | xn,yn,wn,hn | 사유 |
|---|---|---|---|---|
| `f1-sky-hills` | 하늘·원경 능선 | [0, 0, 1000, 300] | 0.0,0.0,1.0,0.3 | 부양 불가·원경 보존 |
| `f2-boardwalk-vanish` | S자 데크 소실점 | [440, 420, 130, 90] | 0.44,0.42,0.13,0.09 | 시선 축 보존 |

**톤 매칭 가이드**

- 위장(blend): 황금빛·갈색 소품은 갈대밭과 데크에서 위장 / 짙은 회색·갈색 소품은 갯벌에서 위장
- 대비(pop): 파란 카라비너·빨간 소품은 황금 갈대밭에서 강한 대비 / 빨간 종이학은 갯벌 어두운 면에서 도드라짐
- 회피(avoid): 노란·베이지 소품은 갈대 이삭과 같은 색이라 고난도에서만 사용

**납품 경로**: bg-01 `assets/playground/hidden-v2/kr-tour-10-suncheonman/bg-01.webp` · bg-02 `assets/playground/hidden-v2/kr-tour-10-suncheonman/bg-02.webp` · bg-03 `assets/playground/hidden-v2/kr-tour-10-suncheonman/bg-03.webp` · bg-04 `assets/playground/hidden-v2/kr-tour-10-suncheonman/bg-04.webp` · zones `assets/playground/hidden-v2/kr-tour-10-suncheonman/zones.json` · 메타 `data/dpick-hidden-v2-kr-tour-10-suncheonman-bg-20270102.json`

## 6. 검수 체크리스트

- [ ] 해상도 1248×1872, 세로 2:3, RGB 100% 불투명, EXIF 0, WebP q82~85
- [ ] 극사실 DSLR·잡지급 실사풍 — 일러스트/애니/3D/수채화 티 0건
- [ ] 자연광 방향 1개로 통일, 그림자·하이라이트 방향 일치
- [ ] 글자·숫자·한글·한자·간판·현판·로고·워터마크·타임스탬프 0건 (확대 육안 확인)
- [ ] 얼굴 클로즈업·정면 인물 0건, 원경 뒷모습만 허용
- [ ] 건축선·수평선 왜곡 0건, 좌우 대칭 건축물은 직선 확인
- [ ] 배경 밀도 3~4배 — 전경·중경·원경 3층위와 재질 미세 질감 확인
- [ ] 깨끗한 플레이트 — 풀 소품 100종과 동일한 느슨한 사물 0건
- [ ] safePlacementZones(단계별 6~7곳 — 9·10탄은 7곳, 7~10탄은 여유 존 1곳 포함) 모두 소품을 얹었을 때 접지면·원근·광원이 자연스러운지 확인
- [ ] forbiddenZones(하늘·수평선·현판·인물 축) 침범 0건
- [ ] zones.json의 xn/yn/wn/hn 0~1 범위·x/y/w/h px 일치·상호 겹침 0건 자체 검증

## 7. 파일 네이밍·커밋 규칙

- 이미지: `assets/playground/hidden-v2/kr-tour-{NN}-{slug}/bg-{NN}.webp (bg-01.webp~bg-04.webp, 단계당 4장)`
- 구 명칭(참고): `kr-tour-{NN}-{slug}-bg.webp / -bg-alt.webp (초안 명칭, v3에서 bg-01/bg-02로 대체)`
- zones: `assets/playground/hidden-v2/kr-tour-{NN}-{slug}/zones.json` (dpick-hidden-bg-zones/2.0 — 11~20 납품 zones.json과 동일 스키마(backgrounds[4], xn/yn/wn/hn, x/y/w/h, minScale/maxScale))
- 메타: `data/dpick-hidden-v2-kr-tour-{NN}-{slug}-bg-20270102.json`
- 추가 전용. 기존 hidden-v2 샘플·data/manifest.json·라이브 dpick.net 무변경.

> 이 문서는 뮤즈 제작 요청용 스펙이다. 여기서 배경 이미지를 직접 생성하지 않는다.
