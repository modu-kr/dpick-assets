# 🇻🇳 dpick.net 越南语 /vi/ 检索扩充 第一批 落地页数据包 — 스테이징

- **packId**: `dpick-vi-expansion-pack1-20270101` · **schema**: `dpick-pack/vi-expansion-pack1-v1` · **version** 1.1.0
- **개정**: 교차검수 지적 P1-1·P2-1~5·P3-1~7 반영 개정 (2027-01-01)
- **생성**: 2027-01-01 04:55 KST · **기준일**: 2027-01-01 · **상태**: staging-only
- **근거**: 다국어 SEO 실측 감사(tmpwork/dpick-i18n-seo-audit-20261231.md) P0-1(다국어 검색 확장) — ja·zh 다음 우선순위인 베트남어(/vi/) 확장 1차 팩 스테이징
- **라이브**: 무변경. `dpick.net`·`data/manifest.json` 무변경, `modu-kr/dpick-assets` main에 두 파일만 추가하는 스테이징 커밋.
- **짝 파일**: `data/dpick-vi-expansion-pack1-20270101.json` (schema `dpick-pack/vi-expansion-pack1-v1`)
- **스냅샷**: 라이브 빌드 마커 `v20261230a193`, 2027-01-01 04:21~04:25 KST GET 확인

## 1. 한눈에

| 항목 | 수 |
|---|---:|
| newViPages | 6 |
| guideDrafts | 5 |
| livingCostSpec | 1 |
| existingPagesToPatch | 18 |
| sitemapNewBlocks | 6 |
| sitemapPatchedBlocks | 18 |
| footerLinksSwitched | 6 |
| footerLinksPending | 3 |
| homeHubCards | 6 |

| 신규 vi URL | title(자) | ≤60 | description(자) | ≤155 | 본문 글자 | 표 | FAQ | 출처 |
|---|---:|---|---:|---|---:|---:|---:|---:|
| `/vi/esim-korea` | 53 | OK | 141 | OK | 11983 | 2 | 7 | 28 |
| `/vi/incheon-airport-to-seoul` | 59 | OK | 140 | OK | 15403 | 3 | 7 | 13 |
| `/vi/korea-convenience-store-guide` | 60 | OK | 134 | OK | 11810 | 3 | 7 | 12 |
| `/vi/korea-shopping-tax-refund` | 56 | OK | 147 | OK | 14085 | 4 | 7 | 12 |
| `/vi/korea-grand-sale-2027` | 59 | OK | 154 | OK | 8133 | 3 | 8 | 7 |
| `/vi/calc/living-cost` (스펙) | 58 | OK | 154 | OK | — | — | 8 | 45 |

## 2. 규격과 주의

- **hreflang**: 기존 규격 그대로 `vi`. `<html lang="vi">` · `og:locale` `vi_VN` · `og:locale:alternate` `ko_KR`, `en_US`, `th_TH` · JSON-LD `inLanguage` `vi-VN`
- **title 접미**: 신규 vi 페이지는 `| DPick.net` (감사 P2-1 라틴권 규칙). 기존 `/vi/` 홈 제목(111자)은 이번에 손대지 않는다.
- **x-default**: ko URL 유지(감사 P2-2 결정 대기와 무관).
- **날짜**: 신규 vi 페이지 `datePublished`·`dateModified` = `2027-01-01T00:00:00+09:00`, `isBasedOn`에 ko 원본 URL.
- **이미지**: 기존 실사 WebP 재사용(신규 이미지 0), 12개 URL 전수 200 확인. Article JSON-LD 이미지는 200이 확인된 단일 경로로 넣었다.
- **내부링크**: 이 팩에서 vi 페이지가 생기는 6개 URL과 `/vi/`만 연결한다. vi가 없는 `korea-transport`·`korea-travel-insurance`·`start-korea`는 404를 막기 위해 한국어 URL 유지.
- **컴플라이언스**: 가격 단정 표현·금지 주제 계열·거주지명·PII·내부 명칭 0건(검사어 목록은 JSON `verification.compliance`). 영문 검사어 Gwangju·gjcity는 원문 상속 공공기관 출처 1건만 예외로 명시. 제휴 고지(eSIM·생활비 페이지만 제휴 링크) 문구 유지, 그랜드세일·공항·편의점·세금환급은 "제휴 링크 없음" 명시.
- **언어 품질**: 베트남어 문안은 en·ko 원문 사실을 그대로 옮겼고 금액은 베트남식 표기(`35.000 won`, `1.000.000 won`, 소수 `1,5GB`)를 썼다.

## 3. 가이드 5종 초안 (vi)

### 3-1. `/vi/esim-korea` — Hướng dẫn eSIM Hàn Quốc

- **원본**: `https://dpick.net/esim-korea` · `https://dpick.net/en/esim-korea` · `https://dpick.net/th/esim-korea` (ko·en·th)
- **meta title** (53자): eSIM Hàn Quốc 2026: giá và cách kích hoạt | DPick.net
- **meta description** (141자): So sánh eSIM Airalo 5GB/7 ngày 10 USD và Ubigi 10GB/7 ngày 12 USD với SIM sân bay 7 ngày 35.000 won. Giới hạn tốc độ, số 010 và cách cài đặt.
- **keywords**: eSIM Hàn Quốc, SIM Hàn Quốc, thẻ dữ liệu Hàn Quốc, Airalo Hàn Quốc, Ubigi Hàn Quốc, SIM sân bay Incheon, giá eSIM Hàn Quốc, MVNO Hàn Quốc
- **H1**: So sánh eSIM Hàn Quốc 2026 — giá 5GB/7 ngày và cách kích hoạt
- **요약(art-summary)**: Chúng tôi đã so sánh các phương án internet tại Hàn Quốc tính đến ngày 21 tháng 12 năm 2026 dựa trên trang chính thức: eSIM Airalo và Ubigi, SIM trả trước tại sân bay của SKT, KT, LG U+ và gói MVNO tháng dành cho người nước ngoài. Chỉ cần dữ liệu thì chọn eSIM; cần số 010 Hàn Quốc thì chọn sản phẩm của nhà mạng tại sân bay.
- **핵심 포인트 6개** / **섹션 5개** / **표 2개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 28개**
- **본문 구조**:
  - `sec-choose` — Nên chọn loại nào? (문단, 문단, 문단, 표, 안내, 안내)
  - `sec-esim` — Airalo và Ubigi — giá và giới hạn tốc độ (문단, 문단, 문단)
  - `sec-airport` — Ba nhà mạng tại sân bay — khi bạn cần số 010 (문단, 문단, 문단)
  - `sec-install` — Danh sách kiểm tra cài đặt và kích hoạt (체크리스트)
  - `sec-mvno` — Gói MVNO tháng cho lưu trú dài — cần thẻ cư trú (ARC) (표, 문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/vi/esim-korea#faq`, `inLanguage` `vi-VN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, vi 페이지 한글 토큰 0 목표).
- **관련 vi 가이드**: [Sân bay Incheon đến Seoul — chọn phương tiện theo giờ hạ cánh](/vi/incheon-airport-to-seoul) / [Cửa hàng tiện lợi Hàn Quốc — T-money và hoàn thuế ngay tại quầy](/vi/korea-convenience-store-guide) / [Hướng dẫn hoàn thuế mua sắm Hàn Quốc — Olive Young và miễn thuế](/vi/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 ngày ưu đãi cho khách quốc tế](/vi/korea-grand-sale-2027)
- **관련 vi 계산기**: [Tính chi phí sinh hoạt một tháng ở Hàn Quốc](/vi/calc/living-cost)
- **공식 출처**: 28개 — JSON `guides[0].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-2. `/vi/incheon-airport-to-seoul` — Hướng dẫn sân bay Incheon → Seoul

- **원본**: `https://dpick.net/incheon-airport-to-seoul` · `https://dpick.net/en/incheon-airport-to-seoul` · `https://dpick.net/th/incheon-airport-to-seoul` (ko·en·th)
- **meta title** (59자): Sân bay Incheon đến Seoul: chọn phương tiện nào | DPick.net
- **meta description** (140자): Tàu AREX Express 13.000 won (43–51 phút), tất cả ga 4.750 won, xe buýt sân bay 17.000 won, taxi và xe buýt đêm N6000. Chọn theo giờ hạ cánh.
- **keywords**: sân bay Incheon đến Seoul, AREX, tàu sân bay Incheon, xe buýt sân bay Incheon, taxi sân bay Incheon, xe buýt đêm Incheon, giá vé AREX, giao thông Incheon
- **H1**: Sân bay Incheon đến Seoul — chọn phương tiện nào theo giờ hạ cánh (AREX, xe buýt, taxi, xe đêm)
- **요약(art-summary)**: Cách vào Seoul tốt nhất phụ thuộc vào giờ bạn hạ cánh, lượng hành lý và nơi bạn ở. Tàu AREX Express giá 13.000 won cho người lớn, mất 43 phút đến Nhà ga T1 và 51 phút đến T2; tàu dừng tất cả ga giá 4.750 won từ ga Seoul đến T1 nếu dùng thẻ giao thông. Xe buýt limousine sân bay giá 17.000 won vào trung tâm Seoul, xe buýt đêm N6000, N6002, N6701 và N6703 chạy từ 23:40 đến 04:50. Taxi mở cửa từ 4.800 won, phụ thu đêm 20–40% từ 22:00 đến 04:00, và giá cố định vào Seoul là 70.000–95.000 won. Dựa trên thông tin chính thức của AREX và sân bay Incheon kiểm tra ngày 22 tháng 12 năm 2026.
- **핵심 포인트 6개** / **섹션 7개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 13개**
- **본문 구조**:
  - `sec-overview` — Nhìn nhanh (문단, 문단, 표, 안내)
  - `sec-by-time` — Chọn theo giờ hạ cánh (목록)
  - `sec-arex` — AREX Express và tàu dừng tất cả ga — khác nhau gì và mua vé thế nào (문단, 문단, 문단)
  - `sec-bus` — Xe buýt limousine sân bay — tuyến, giá, thanh toán (문단, 문단, 문단)
  - `sec-taxi` — Taxi — giá đồng hồ, phụ thu đêm, giá cố định theo vùng (문단, 문단, 문단, 표, 안내)
  - `sec-night` — Đến muộn — xe buýt đêm và tính toán chuyến tàu cuối (문단, 문단, 표, 안내)
  - `sec-after-landing` — Ba việc cần làm ngay sau khi hạ cánh (목록, 안내)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/vi/incheon-airport-to-seoul#faq`, `inLanguage` `vi-VN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, vi 페이지 한글 토큰 0 목표).
- **관련 vi 가이드**: [So sánh eSIM Hàn Quốc — giá và cách kích hoạt](/vi/esim-korea) / [Cửa hàng tiện lợi Hàn Quốc — mua và nạp T-money, hoàn thuế ngay](/vi/korea-convenience-store-guide) / [Hướng dẫn hoàn thuế mua sắm Hàn Quốc — Olive Young, miễn thuế](/vi/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 ngày ưu đãi cho khách quốc tế](/vi/korea-grand-sale-2027)
- **관련 vi 계산기**: [Tính chi phí sinh hoạt một tháng ở Hàn Quốc](/vi/calc/living-cost)
- **공식 출처**: 13개 — JSON `guides[1].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-3. `/vi/korea-convenience-store-guide` — Hướng dẫn cửa hàng tiện lợi Hàn Quốc và T-money

- **원본**: `https://dpick.net/korea-convenience-store-guide` · `https://dpick.net/en/korea-convenience-store-guide` · `https://dpick.net/th/korea-convenience-store-guide` (ko·en·th)
- **meta title** (60자): Cửa hàng tiện lợi Hàn Quốc: T-money và hoàn thuế | DPick.net
- **meta description** (134자): Mua gì ở CU, GS25, 7-Eleven: cơm nắm, sữa chuối, T-money 3.000 won và hoàn thuế ngay từ 15.000 won. Cách nạp thẻ và hạn mức hoàn thuế.
- **keywords**: cửa hàng tiện lợi Hàn Quốc, CU GS25 7-Eleven, T-money mua ở đâu, nạp T-money, hoàn thuế cửa hàng tiện lợi, T-money Travel Card, đồ ăn tiện lợi Hàn Quốc, mẹo du lịch Hàn Quốc
- **H1**: Cửa hàng tiện lợi Hàn Quốc — mua gì ở CU, GS25, 7-Eleven, T-money và hoàn thuế ngay tại quầy
- **요약(art-summary)**: Hầu hết cửa hàng tiện lợi Hàn Quốc mở 24 giờ, nên dù đến muộn bạn cũng có thể giải quyết trong một lần ghé: nước, đồ ăn nhẹ, đồ vệ sinh cá nhân và thẻ giao thông. Cả nước có hơn 50.000 cửa hàng tiện lợi, và ba chuỗi chính CU, GS25, 7-Eleven vận hành khoảng 2.000 cửa hàng có hoàn thuế ngay tại quầy (Tax Refund), tập trung ở khu du lịch như Seoul, Jeju và Busan. Hướng dẫn này không có tài trợ thương hiệu hay liên kết tiếp thị liên kết, dùng nguồn chính thức và ngành kiểm tra đến ngày 22 tháng 12 năm 2026.
- **핵심 포인트 6개** / **섹션 5개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 7개** / **주의 6개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-first-day` — Năm việc nên xử lý ở cửa hàng tiện lợi trong ngày đầu (문단, 목록)
  - `sec-tmoney` — Cách mua và nạp T-money (문단, 문단, 표, 안내, 표, 안내, 표, 안내)
  - `sec-refund` — Hoàn thuế ngay tại quầy — từ 15.000 won ở cửa hàng tiện lợi (문단, 문단, 문단)
  - `sec-payment` — Thanh toán, mẹo thực tế và cửa hàng tự động (문단, 문단)
  - `sec-brands` — Về thương hiệu và nhãn hiệu (문단)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/vi/korea-convenience-store-guide#faq`, `inLanguage` `vi-VN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, vi 페이지 한글 토큰 0 목표).
- **관련 vi 가이드**: [Hướng dẫn hoàn thuế mua sắm Hàn Quốc — Olive Young, miễn thuế](/vi/korea-shopping-tax-refund) / [Sân bay Incheon đến Seoul — chọn phương tiện theo giờ hạ cánh](/vi/incheon-airport-to-seoul) / [Korea Grand Sale 2027 — 53 ngày ưu đãi cho khách quốc tế](/vi/korea-grand-sale-2027) / [So sánh eSIM Hàn Quốc — giá và cách kích hoạt](/vi/esim-korea)
- **관련 vi 계산기**: [Tính chi phí sinh hoạt một tháng ở Hàn Quốc](/vi/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[2].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-4. `/vi/korea-shopping-tax-refund` — Hướng dẫn mua sắm và hoàn thuế Hàn Quốc

- **원본**: `https://dpick.net/korea-shopping-tax-refund` · `https://dpick.net/en/korea-shopping-tax-refund` · `https://dpick.net/th/korea-shopping-tax-refund` (ko·en·th)
- **meta title** (56자): Hoàn thuế Hàn Quốc: Olive Young và miễn thuế | DPick.net
- **meta description** (147자): Hoàn thuế VAT tại Hàn Quốc: hoàn ngay từ 15.000 won, tối đa 1.000.000 won mỗi lần, 5.000.000 won mỗi kỳ lưu trú. Olive Young, miễn thuế và hạn mức.
- **keywords**: hoàn thuế Hàn Quốc, hoàn thuế mua sắm Hàn Quốc, hoàn thuế VAT Hàn Quốc, Olive Young hoàn thuế, cửa hàng miễn thuế Hàn Quốc, hạn mức hoàn thuế, mua sắm Hàn Quốc, Tax Refund Hàn Quốc
- **H1**: Hướng dẫn hoàn thuế mua sắm Hàn Quốc — Olive Young, cửa hàng miễn thuế và hạn mức hoàn ngay
- **요약(art-summary)**: Có ba cách chính để lấy lại VAT khi mua sắm tại Hàn Quốc: hoàn ngay được trừ tại cửa hàng, hoàn thuế thông thường được yêu cầu ở trung tâm thành phố hoặc tại sân bay trước khi rời đi, và cửa hàng miễn thuế nơi không thu thuế từ đầu. Hoàn thuế ngay áp dụng từ 15.000 won đến dưới 1.000.000 won mỗi lần mua, tối đa 5.000.000 won mỗi kỳ lưu trú, và hàng mua ở cửa hàng miễn thuế không đủ điều kiện hoàn thuế. Dựa trên Tổng cục Du lịch Hàn Quốc, Cơ quan Hải quan Hàn Quốc, thông tin pháp luật quốc gia và thông báo của CJ Olive Young kiểm tra đến ngày 22 tháng 12 năm 2026.
- **핵심 포인트 6개** / **섹션 6개** / **표 4개** / **체크리스트 1묶음(6항목)** / **FAQ 7개** / **주의 7개** / **공식 출처 12개**
- **본문 구조**:
  - `sec-eligible` — Ai được hoàn thuế và trong bao lâu (문단, 문단)
  - `sec-immediate` — Hoàn thuế ngay — được trừ tại quầy thanh toán (문단, 문단, 문단, 표, 안내)
  - `sec-general` — Hoàn thuế thông thường — trung tâm thành phố, sân bay, hòm thư, điện thoại (문단, 문단, 표, 안내)
  - `sec-dutyfree` — Cửa hàng miễn thuế và hoàn thuế — khác nhau thế nào? (표, 안내, 문단, 문단, 문단)
  - `sec-oliveyoung` — Mua sắm tại Olive Young — những điều cần biết (문단, 문단, 문단, 표, 안내)
  - `sec-checklist` — Danh sách kiểm tra trước khi mua sắm (체크리스트)
- **FAQPage JSON-LD**: 7문항, `@id` `https://dpick.net/vi/korea-shopping-tax-refund#faq`, `inLanguage` `vi-VN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, vi 페이지 한글 토큰 0 목표).
- **관련 vi 가이드**: [Cửa hàng tiện lợi Hàn Quốc — mua và nạp T-money, hoàn thuế ngay](/vi/korea-convenience-store-guide) / [Sân bay Incheon đến Seoul — chọn phương tiện theo giờ hạ cánh](/vi/incheon-airport-to-seoul) / [Korea Grand Sale 2027 — 53 ngày ưu đãi cho khách quốc tế](/vi/korea-grand-sale-2027) / [So sánh eSIM Hàn Quốc — giá và cách kích hoạt](/vi/esim-korea)
- **관련 vi 계산기**: [Tính chi phí sinh hoạt một tháng ở Hàn Quốc](/vi/calc/living-cost)
- **공식 출처**: 12개 — JSON `guides[3].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

### 3-5. `/vi/korea-grand-sale-2027` — Korea Grand Sale 2027

- **원본**: `https://dpick.net/korea-grand-sale-2027` · `https://dpick.net/en/korea-grand-sale-2027` · `https://dpick.net/th/korea-grand-sale-2027` (ko·en·th)
- **meta title** (59자): Korea Grand Sale 2027: 53 ngày ưu đãi cho khách | DPick.net
- **meta description** (154자): Korea Grand Sale 2027 từ 23-12-2026 đến 13-02-2027, 53 ngày, dành cho khách quốc tế. Ưu đãi vé máy bay, lưu trú, mua sắm, ẩm thực và Trung tâm Myeongdong.
- **keywords**: Korea Grand Sale 2027, Korea Grand Sale, ưu đãi du lịch Hàn Quốc, trung tâm chào đón Myeongdong, mua sắm Hàn Quốc 2027, Tết Seollal Hàn Quốc, sự kiện du lịch Hàn Quốc, giảm giá khách quốc tế Hàn Quốc
- **H1**: Korea Grand Sale 2027 — hướng dẫn 53 ngày ưu đãi cho khách quốc tế (23-12-2026 – 13-02-2027)
- **요약(art-summary)**: Korea Grand Sale 2027 diễn ra từ ngày 23 tháng 12 năm 2026 (thứ Tư) đến ngày 13 tháng 2 năm 2027 (thứ Bảy), tổng cộng 53 ngày. Đây là lễ hội mua sắm, văn hóa và du lịch dành cho khách quốc tế, với ưu đãi ở vé máy bay và giao thông, lưu trú, mua sắm, ăn uống, làm đẹp và sức khỏe, trải nghiệm, và dịch vụ tiện ích. Chủ đề đặc biệt của năm 2027 là ẩm thực.
- **핵심 포인트 6개** / **섹션 3개** / **표 3개** / **체크리스트 0묶음(0항목)** / **FAQ 8개** / **주의 8개** / **공식 출처 7개**
- **본문 구조**:
  - `sec-facts` — Thông tin sự kiện (kiểm tra 2026-12-22) (표)
  - `sec-benefits` — Nhóm ưu đãi và nơi kiểm tra (표, 안내)
  - `sec-welcome` — So sánh trung tâm chào đón — trung tâm chính Myeongdong và trung tâm lưu động (표)
- **FAQPage JSON-LD**: 8문항, `@id` `https://dpick.net/vi/korea-grand-sale-2027#faq`, `inLanguage` `vi-VN`
- **JSON-LD 구성**(`jsonLd`): `articleFaqGraph` = `@context`+`@graph`[Article `#article`, FAQPage `#faq`] + 별도 `breadcrumbList`(`#breadcrumb`). Article `author`/`publisher` = `DPick.net (DPick)` (한글 법인 표기 제거, vi 페이지 한글 토큰 0 목표).
- **관련 vi 가이드**: [Sân bay Incheon đến Seoul — chọn phương tiện theo giờ hạ cánh](/vi/incheon-airport-to-seoul) / [So sánh eSIM Hàn Quốc — giá và cách kích hoạt](/vi/esim-korea) / [Hướng dẫn hoàn thuế mua sắm Hàn Quốc — Olive Young, miễn thuế](/vi/korea-shopping-tax-refund) / [Cửa hàng tiện lợi Hàn Quốc — mua và nạp T-money, hoàn thuế ngay](/vi/korea-convenience-store-guide)
- **관련 vi 계산기**: [Tính chi phí sinh hoạt một tháng ở Hàn Quốc](/vi/calc/living-cost)
- **공식 출처**: 7개 — JSON `guides[4].sources`에 이름·URL·확인 시각(원문 en 페이지에서 그대로 옮김).

## 4. `/vi/calc/living-cost` 로컬라이즈 스펙

- **페이지 유형**: `guide-article template (/calc/<slug> SSR article, same template as /en/calc/living-cost and /th/calc/living-cost; no interactive input widget in SSR — verified 2027-01-01 KST)`
- **meta title** (58자): Chi phí sinh hoạt Hàn Quốc 2026 và chuyển tiền | DPick.net
- **meta description** (154자): Chi phí sống Hàn Quốc theo tài liệu chính thức 21-12-2026: lương tối thiểu 2.156.880 won/tháng, 4 loại bảo hiểm, điện·gas·nước, tiền thuê phòng trọ Seoul.
- **keywords**: chi phí sinh hoạt Hàn Quốc, chi phí sống Hàn Quốc, lương tối thiểu Hàn Quốc 2026, tiền thuê phòng trọ Seoul, 4 loại bảo hiểm Hàn Quốc, chuyển tiền Hàn Quốc về Việt Nam, máy tính chi phí sinh hoạt Hàn Quốc
- **H1**: Hướng dẫn chi phí sinh hoạt·chuyển tiền Hàn Quốc 2026 — từ lương còn lại bao nhiêu
- **요약**: Dành cho người nước ngoài làm việc và sống tại Hàn Quốc, tổng hợp cơ cấu chi phí sinh hoạt tháng theo tài liệu chính thức ngày 21 tháng 12 năm 2026: lương tối thiểu năm 2026 là 2.156.880 won/tháng, tỷ lệ 4 loại bảo hiểm khấu trừ từ lương, tiền điện·gas thành phố·nước·giao thông, tiền thuê phòng trọ Seoul và phí, hạn mức chuyển tiền từ Hàn Quốc.
- **JSON-LD**(`jsonLd`): `articleFaqGraph` = Article(`#article`, `inLanguage` `vi-VN`, `isBasedOn` ko 원본) + FAQPage(`#faq`, 8문항) + 별도 `breadcrumbList`(`#breadcrumb`)
- **UI 문자열(vi) 34개** — 템플릿 크롬: langbar 라벨(`Ngôn ngữ` / `Tiếng Việt`), breadcrumb(`Trang chủ DPick`), 배지, kicker, `Cập nhật`, `Biên tập DPick`, `8 phút đọc`, `Chia sẻ`·`Đã sao chép liên kết`·복사 실패 문구, `Điểm chính`, 제휴 링크 라벨·CTA·안내, `Vui lòng kiểm tra`, `Câu hỏi thường gặp`, `Nguồn chính thức`, `Hướng dẫn hay đi kèm`, `Máy tính liên quan`, `Về trang chủ DPick`, footer 제목, 이미지 alt·AI 고지, 오류 문구, 새 창 문구. JSON `livingCost.uiStrings`.
- **본문 번역 재사용**: Bản dịch tiếng Việt phần thân bài (tiêu đề·dẫn nhập·điểm chính·bảng·đoạn văn·câu trả lời FAQ·nguồn) đã có trong từ điển vi (khóa ko → giá trị vi). Khi phát hành SSR /vi/calc/living-cost, dùng nguyên các giá trị đó và dựng các mục theo tiêu đề trong bodySectionKeys.
  - 원문 키 목록: `tmpwork/pages-i18n-20261225/live/i18n/vi.calculators.json + vi.ui.json (ko key → vi value)`
  - 커버리지: Ko living-cost 414 text node 가시 텍스트 중 397개(95.9%) 키 일치 확인 (2027-01-01). 미일치는 언어 라벨(ไทย/English), 퍼센트 숫자, 서비스 고유명사(WireBarley·Hanpass·E9pay·SentBe), 링크 제목 2건뿐.
  - 섹션 제목(ko→vi, 12개): 한 달 생활비 계산 순서→Thứ tự tính chi phí sinh hoạt tháng / 2026년 최저임금과 급여 공제→Lương tối thiểu 2026 và khấu trừ lương / 주거비 — 월세·관리비·보증금→Chi phí nhà ở — tiền thuê·phí quản lý·tiền đặt cọc / 전기·가스·수도·휴대폰·교통→Điện·gas·nước·điện thoại·giao thông / 해외송금 — 수수료보다 최종 수취액→Chuyển tiền nước ngoài — số tiền nhận cuối cùng quan trọng hơn phí / 월급 250만원·서울 원룸 가정 예시→Ví dụ giả định lương tháng 2.5 triệu won·phòng trọ Seoul / 공식 확인처→Nơi xác nhận chính thức / 꼭 확인하세요→Vui lòng kiểm tra / 자주 묻는 질문→Câu hỏi thường gặp / 공식 출처→Nguồn chính thức / 관련 계산기→Máy tính liên quan / 함께 보면 좋은 가이드→Hướng dẫn hay đi kèm
- **FAQPage JSON-LD 8문항**: Q1~Q5·Q8은 원문 사실 그대로. Q6은 태국 노선 전용 문구를 베트남 독자용 일반 사실로 교체, Q7은 태국 국적 기준 문장을 제거해 국적 특정 없는 일반 안내로 수정(아래 주의).
- **⚠ 베트남 노선 주의**: Phần chuyển tiền nước ngoài trong thân bài ko·en·th là số liệu dành riêng cho tuyến Hàn Quốc→Thái Lan (E9pay chuyển vào tài khoản Thái Lan 5.000 won/lần, Shinhan Bank chuyển tiền 100 baht, tỷ giá baht Thái phiên thứ 764 của KB…). Độc giả tiếng Việt cần tuyến Hàn Quốc→Việt Nam. Từ điển vi (vi.calculators.json) hiện đã dịch nguyên phần tuyến Thái Lan sang tiếng Việt (có chữ baht và số liệu Thái Lan) — tuyệt đối không phát hành nguyên các mục đó cho /vi/.
  - 재사용 가능한 확인 사실: Hanpass: phí từ miễn phí đến tối đa 5.000 won/lần (khác theo quốc gia và phương thức nhận, xem trong ứng dụng), trung bình khoảng 3 phút, không phí trung gian·nhận tiền / WireBarley: theo báo cáo 08-09-2026, chuyển từ Hàn Quốc từ 500.000 won được miễn phí, dưới 500.000 won tối đa 5.000 won; từ Hàn Quốc chuyển đến Trung Quốc·Thái Lan·Ấn Độ xử lý thời gian thực (báo cáo) / SentBe: người nước ngoài và người quốc tịch Hàn Quốc không cư trú hạn mức 5.000 USD/lần · 50.000 USD/năm / Wise: không thể chuyển trực tiếp từ tài khoản ngân hàng won Hàn Quốc ra ngoại tệ / Chi phí chuyển tiền gồm 3 phần: phí + chênh lệch tỷ giá (spread) + phí nhận tiền → so sánh số tiền nhận cuối cùng·tỷ giá hiệu quả
  - 발행 전 재확인: Xác nhận lại trang phí·hạn mức·tỷ giá chính thức của từng dịch vụ (Hanpass·WireBarley·E9pay·SentBe·ngân hàng) cho tuyến Hàn Quốc→Việt Nam trước khi phát hành, và thay bảng tuyến Thái Lan trong thân bài vi bằng số liệu tuyến Việt Nam / Chưa có số liệu phí/hạn mức tuyến Việt Nam của E9pay / Chưa có số liệu phí/tỷ giá tuyến Việt Nam của từng ngân hàng (Kỳ 764 của KB là theo baht Thái nên phải xóa) / Thay 4 nguồn chỉ dùng cho tuyến Hàn Quốc→Thái Lan đã tách sang excludedThailandSources (WireBarley Thailand·Hanpass Thailand·tỷ giá baht Thái của KB·Shinhan 100 baht) bằng trang chính thức tuyến Việt Nam, và thay cả bảng chuyển tiền trong thân bài
  - 상태: FAQ Q6 và meta description của vi chỉ viết bằng các sự thật chung đã xác nhận. Chưa điền số liệu tuyến Việt Nam thì không phát hành bảng chuyển tiền trong thân bài vi, và không dịch nguyên bảng giá ko/en/th để dùng.
- **관련 vi 가이드 5개**: [So sánh eSIM Hàn Quốc — giá và cách kích hoạt](/vi/esim-korea) / [Sân bay Incheon đến Seoul — chọn phương tiện theo giờ hạ cánh](/vi/incheon-airport-to-seoul) / [Cửa hàng tiện lợi Hàn Quốc — mua và nạp T-money, hoàn thuế ngay](/vi/korea-convenience-store-guide) / [Hướng dẫn hoàn thuế mua sắm Hàn Quốc — Olive Young, miễn thuế](/vi/korea-shopping-tax-refund) / [Korea Grand Sale 2027 — 53 ngày ưu đãi cho khách quốc tế](/vi/korea-grand-sale-2027)
- **관련 vi 계산기 0개**: 없음(vi 계산기 페이지 신설 전까지 비움)
- **주의 문구 5개**·**공식 출처 45개**(원문 상속, 베트남 노선 수치 아님). 태국 노선 전용 출처 4건은 `excludedThailandSources`로 분리(베트남 노선 발행 전 VI-1 재확인 필요).

## 5. 반영 스니펫

### 5-1. 신규 vi 페이지 `<head>` (canonical + hreflang)

```html
<!-- /vi/esim-korea -->
<link rel="canonical" href="https://dpick.net/vi/esim-korea" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea" />
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/esim-korea" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />
<!-- /vi/incheon-airport-to-seoul -->
<link rel="canonical" href="https://dpick.net/vi/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/incheon-airport-to-seoul" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/incheon-airport-to-seoul" />
<!-- /vi/korea-convenience-store-guide -->
<link rel="canonical" href="https://dpick.net/vi/korea-convenience-store-guide" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-convenience-store-guide" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-convenience-store-guide" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-convenience-store-guide" />
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/korea-convenience-store-guide" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-convenience-store-guide" />
<!-- /vi/korea-shopping-tax-refund -->
<link rel="canonical" href="https://dpick.net/vi/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/korea-shopping-tax-refund" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-shopping-tax-refund" />
<!-- /vi/korea-grand-sale-2027 -->
<link rel="canonical" href="https://dpick.net/vi/korea-grand-sale-2027" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/korea-grand-sale-2027" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/korea-grand-sale-2027" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/korea-grand-sale-2027" />
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/korea-grand-sale-2027" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/korea-grand-sale-2027" />
<!-- /vi/calc/living-cost -->
<link rel="canonical" href="https://dpick.net/vi/calc/living-cost" />
<link rel="alternate" hreflang="ko" href="https://dpick.net/calc/living-cost" />
<link rel="alternate" hreflang="th" href="https://dpick.net/th/calc/living-cost" />
<link rel="alternate" hreflang="en" href="https://dpick.net/en/calc/living-cost" />
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/calc/living-cost" />
<link rel="alternate" hreflang="x-default" href="https://dpick.net/calc/living-cost" />
```

### 5-2. 기존 ko·en·th 18개 페이지에 추가할 줄

- 각 페이지 `<head>`의 `x-default` 줄 **바로 앞**에 1줄 삽입 (`headExistingPagesAddViLine`, 18건):

```html
<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/<slug>" />
```

- 예시(`https://dpick.net/esim-korea`):
  - 앞: `<link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea" />`
  - 추가: `<link rel="alternate" hreflang="vi" href="https://dpick.net/vi/esim-korea" />`

### 5-3. sitemap.xml — 신규 vi 블록 6개

```xml
<url>
    <loc>https://dpick.net/vi/esim-korea</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
    <xhtml:link rel="alternate" hreflang="ko" href="https://dpick.net/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://dpick.net/th/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://dpick.net/en/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="vi" href="https://dpick.net/vi/esim-korea"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://dpick.net/esim-korea"/>
  </url>
<!-- 나머지 5개는 JSON snippets.sitemapNewViBlocks.blocks -->
```

- 블록 목록: `https://dpick.net/vi/esim-korea`, `https://dpick.net/vi/incheon-airport-to-seoul`, `https://dpick.net/vi/korea-convenience-store-guide`, `https://dpick.net/vi/korea-shopping-tax-refund`, `https://dpick.net/vi/korea-grand-sale-2027`, `https://dpick.net/vi/calc/living-cost`
- 기존 ko·th·en 18개 블록에는 `x-default` 줄 앞에 `<xhtml:link rel="alternate" hreflang="vi" href="https://dpick.net/vi/<slug>"/>` 1줄 추가 + lastmod `2027-01-01` 권장. sitemap.xml 및 sitemap-index.xml의 sitemap.xml lastmod를 2027-01-01로 갱신.

### 5-4. 언어 전환 바 (`mp-langbar`)

- 신규 vi 페이지(예: esim-korea):

```html
<nav class="mp-langbar" aria-label="Ngôn ngữ"><a href="/esim-korea" hreflang="ko" lang="ko">한국어</a><a href="/th/esim-korea" hreflang="th" lang="th">ไทย</a><a href="/en/esim-korea" hreflang="en" lang="en">English</a><a href="/vi/esim-korea" hreflang="vi" lang="vi" aria-current="page">Tiếng Việt</a></nav>
```

- 기존 페이지에는 `</nav>` 앞에 `<a href="/vi/<slug>" hreflang="vi" lang="vi">Tiếng Việt</a>` 1줄 추가. ja·zh 팩이 함께 들어오면 그 링크를 vi 앞에 둔다.
- ⚠ 그랜드세일 페이지는 전용 템플릿이라 `mp-langbar`가 없다(실측). vi 그랜드세일 페이지에 신설하고 기존 3개 언어 페이지에도 함께 넣어야 한다.

### 5-5. `/vi/` footer-guides (로컬라이즈 href)

```html
<nav class="footer-guides" aria-label="Nội dung·hướng dẫn DPick.net">
        <span class="fg-title">Nội dung DPick.net</span>
        <a href="/playground">Sân chơi</a>
        <a href="/recipe">Công thức</a>
        <a href="/hobby">Sở thích</a>
        <a href="/festival">Lễ hội</a>
        <a href="/vi/korea-grand-sale-2027">Korea Grand Sale 2027</a>
        <a href="/pickle">Lời mời Pickle · Muse</a>
      </nav>
      <nav class="footer-guides" aria-label="Hướng dẫn nước ngoài·đời sống Hàn Quốc">
        <span class="fg-title">Hướng dẫn nước ngoài·đời sống Hàn Quốc</span>
        <a href="/vi/calc/living-cost">Tính chi phí sinh hoạt một tháng ở Hàn Quốc</a>
        <a href="/vi/esim-korea">So sánh eSIM Hàn Quốc</a>
        <a href="/korea-transport">Sân bay Incheon → Seoul: giao thông·thẻ giao thông</a>
        <a href="/korea-travel-insurance">Bảo hiểm du lịch Hàn Quốc</a>
        <a href="/start-korea">Danh sách kiểm tra 90 ngày đầu tại Hàn Quốc</a>
        <a href="/vi/incheon-airport-to-seoul">Hướng dẫn đi từ sân bay Incheon đến Seoul</a>
        <a href="/vi/korea-shopping-tax-refund">Mua sắm·hoàn thuế Hàn Quốc</a>
        <a href="/vi/korea-convenience-store-guide">Hướng dẫn cửa hàng tiện lợi Hàn Quốc</a>
      </nav>
```

- `fg-title` 섹션 제목 2줄(`Nội dung DPick.net`·`Hướng dẫn nước ngoài·đời sống Hàn Quốc`)을 포함해 라이브 `/vi/` footer와 같은 구조다(2027-01-01 확인). 통째 교체용으로 써도 제목이 사라지지 않는다.
- 치환 6건: `/calc/living-cost`→`/vi/calc/living-cost` / `/esim-korea`→`/vi/esim-korea` / `/incheon-airport-to-seoul`→`/vi/incheon-airport-to-seoul` / `/korea-shopping-tax-refund`→`/vi/korea-shopping-tax-refund` / `/korea-convenience-store-guide`→`/vi/korea-convenience-store-guide` / `/korea-grand-sale-2027`→`/vi/korea-grand-sale-2027`
- 유지(2차 팩 대기) 3건: `/korea-transport`(Sân bay Incheon → Seoul: giao thông·thẻ giao thông) / `/korea-travel-insurance`(Bảo hiểm du lịch Hàn Quốc) / `/start-korea`(Danh sách kiểm tra 90 ngày đầu tại Hàn Quốc)
- 라벨 수정: `/incheon-airport-to-seoul` "Sân bay Seoul → Seoul hướng dẫn du lịch"→"Hướng dẫn đi từ sân bay Incheon đến Seoul" / `/korea-shopping-tax-refund` "Hàn Quốc Mua sắm/Hoàn thuế"→"Mua sắm·hoàn thuế Hàn Quốc" / `/korea-transport` "Giao thông·thẻ giao thông sân bay Incheon→Seoul"→"Sân bay Incheon → Seoul: giao thông·thẻ giao thông"

### 5-6. `/vi/` 홈 "Hướng dẫn du lịch·đời sống Hàn Quốc" 허브 섹션

```html
<section class="container section-block vi-guide-hub" id="viGuideHub" aria-labelledby="viGuideHubTitle">
      <div class="section-head">
        <h2 class="section-title" id="viGuideHubTitle">Hướng dẫn du lịch·đời sống Hàn Quốc</h2>
        <p class="section-desc">Hướng dẫn tiếng Việt về nhập cảnh, giao thông, internet, mua sắm, hoàn thuế và chi phí sinh hoạt tại Hàn Quốc.</p>
      </div>
      <div class="vi-guide-grid">
        <a class="vi-guide-card" href="/vi/incheon-airport-to-seoul"><strong>Sân bay Incheon → Seoul</strong><span>Chọn AREX, xe buýt sân bay, taxi và xe đêm theo giờ hạ cánh</span></a>
        <a class="vi-guide-card" href="/vi/esim-korea"><strong>So sánh eSIM Hàn Quốc</strong><span>Giá, giới hạn tốc độ và cách kích hoạt Airalo, Ubigi và SIM sân bay</span></a>
        <a class="vi-guide-card" href="/vi/korea-convenience-store-guide"><strong>Cửa hàng tiện lợi Hàn Quốc</strong><span>Mua gì ở CU·GS25·7-Eleven, mua và nạp T-money, hoàn thuế ngay</span></a>
        <a class="vi-guide-card" href="/vi/korea-shopping-tax-refund"><strong>Mua sắm·hoàn thuế Hàn Quốc</strong><span>Olive Young, cửa hàng miễn thuế, hoàn thuế ngay và hạn mức</span></a>
        <a class="vi-guide-card" href="/vi/korea-grand-sale-2027"><strong>Korea Grand Sale 2027</strong><span>53 ngày ưu đãi (đến 13-02-2027) và Trung tâm chào đón Myeongdong</span></a>
        <a class="vi-guide-card" href="/vi/calc/living-cost"><strong>Tính chi phí sinh hoạt Hàn Quốc</strong><span>Lương tối thiểu, 4 loại bảo hiểm, tiền thuê, điện nước và chuyển tiền</span></a>
      </div>
    </section>
```

- 위치: `/vi/ home — inside <main>, after the feed and before <footer class="site-footer">`
- CSS: `.vi-guide-hub .vi-guide-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px} .vi-guide-card{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:16px;background:var(--card,#fff);border:1px solid var(--line,#e5e7eb);text-decoration:none} .vi-guide-card strong{font-size:16px} .vi-guide-card span{font-size:13px;color:var(--muted,#6b7280)} (기존 홈 카드 토큰에 맞춰 조정)`
- 홈 언어 전환 바(감사 P2-3): `<nav class="mp-langbar" aria-label="Ngôn ngữ"><a href="/" hreflang="ko" lang="ko">한국어</a><a href="/th/" hreflang="th" lang="th">ไทย</a><a href="/en/" hreflang="en" lang="en">English</a><a href="/vi/" hreflang="vi" lang="vi" aria-current="page">Tiếng Việt</a></nav>`

## 6. 검증

- **title ≤60·description ≤155**: /vi/esim-korea 53/141, /vi/incheon-airport-to-seoul 59/140, /vi/korea-convenience-store-guide 60/134, /vi/korea-shopping-tax-refund 56/147, /vi/korea-grand-sale-2027 59/154, /vi/calc/living-cost 58/154
- **JSON-LD**: Article·BreadcrumbList·FAQPage 6개 페이지 모두 생성, FAQ 문항 수 /vi/esim-korea:7, /vi/incheon-airport-to-seoul:7, /vi/korea-convenience-store-guide:7, /vi/korea-shopping-tax-refund:7, /vi/korea-grand-sale-2027:8, /vi/calc/living-cost:8
- **hreflang**: 신규 6개 + 기존 패치 18개, 코드 순서 `ko·th·en·vi·x-default` (ja·zh 팩 반영 시 ja·zh를 vi 앞에) — 역방향 누락 0 구조.
- **금지어**: 0건 0 (가격 단정·내부 명칭 19개, 금지 주제 계열 9개, 거주지명 5개 검사)
- **거주지명(영문)**: Gwangju·gjcity 검사 1건 — `livingCost.sources[8]` Gwangju City(공공기관 출처, 라이브 `/en/calc/living-cost` 상속) 1건만 예외로 명시. 거주지 노출 아님.
- **PII**: 이메일 0·휴대전화 0·주민번호 0
- **검사 범위**: 발행될 vi 문안 전체(가이드 5종 메타·본문·표·FAQ·출처 이름 + living-cost 스펙 + vi 스니펫 라벨) (75968자)
- **CDN 일치**: 푸시 후 raw@commit·jsDelivr@commit·jsDelivr@main·GitHub Pages 4경로 sha256 일치, `manifest.json` sha256 불변 확인 → `push_result.json`·`cdn_verification.json`

### 발견·수정 권장 (이 팩 범위 밖)

- 기존 en/ko 가이드 3종(incheon-airport-to-seoul, korea-convenience-store-guide, korea-shopping-tax-refund)과 /en/calc/living-cost의 Article JSON-LD image URL이 중복 경로(/assets/img/articles/assets/img/…)로 404다. 이 팩의 vi JSON-LD는 200인 단일 경로로 넣었다. 기존 페이지 수정은 이 팩 범위 밖(발행 시 함께 고칠 것을 권장).
- 그랜드세일 페이지는 mp-langbar 컴포넌트가 없다(전용 템플릿, 실측 2027-01-01).
- ko/en/th living-cost 본문의 해외송금 수치는 한국→태국 노선 전용이다 — vi 사전(vi.calculators.json)도 이 태국 노선 문장을 그대로 베트남어로 번역해 두었다. vi로 발행하기 전에 베트남 노선 공식 수치로 교체해야 한다(livingCost.corridorNote).
- 실측 2027-01-01: /vi/ 홈 footer는 이미 베트남어 번역이 있으나 href 9개가 한국어 URL이고, 그중 /incheon-airport-to-seoul 라벨이 "Sân bay Seoul → Seoul hướng dẫn du lịch"로 잘못 번역돼 있다(인천공항→서울). snippets.footer.labelFixes에 수정 라벨을 넣었다.

## 7. 열린 것

- **VI-1** living-cost 해외송금 섹션 베트남 노선 수치 재확인(공식 페이지) — ['Xác nhận lại trang phí·hạn mức·tỷ giá chính thức của từng dịch vụ (Hanpass·WireBarley·E9pay·SentBe·ngân hàng) cho tuyến Hàn Quốc→Việt Nam trước khi phát hành, và thay bảng tuyến Thái Lan trong thân bài vi bằng số liệu tuyến Việt Nam', 'Chưa có số liệu phí/hạn mức tuyến Việt Nam của E9pay', 'Chưa có số liệu phí/tỷ giá tuyến Việt Nam của từng ngân hàng (Kỳ 764 của KB là theo baht Thái nên phải xóa)', 'Thay 4 nguồn chỉ dùng cho tuyến Hàn Quốc→Thái Lan đã tách sang excludedThailandSources (WireBarley Thailand·Hanpass Thailand·tỷ giá baht Thái của KB·Shinhan 100 baht) bằng trang chính thức tuyến Việt Nam, và thay cả bảng chuyển tiền trong thân bài']
- **VI-2** korea-transport · korea-travel-insurance · start-korea 3종 vi 확장은 2차 팩 — 이번 footer·허브는 404 방지를 위해 이 3개 링크를 한국어 URL로 유지한다.
- **VI-3** ja·zh·vi 확장 팩 hreflang 교차 — ja·zh·vi 세 팩이 같은 사이트맵에 함께 들어오면 각 페이지 hreflang·사이트맵 순서를 ko·th·en·ja·zh·vi·x-default로 맞춘다. 단독 반영 시에는 각 팩의 vi(또는 ja·zh) 줄만 추가.
- **VI-4** 그랜드세일 전용 템플릿에 mp-langbar 없음 — vi 그랜드세일 페이지에 언어 전환 컴포넌트를 신설하고 기존 ko/en/th 그랜드세일 페이지에도 추가.
- **VI-5** 기존 3개 가이드 + living-cost Article image URL 중복 경로 404 — 이 팩의 vi 이미지 URL은 200 확인. 기존 페이지는 별도 패치 필요.
- **VI-6** sitemap.xml lastmod·sitemap-index 갱신 — 신규 6개 + 수정 18개 블록 lastmod 2027-01-01, sitemap-index의 sitemap.xml lastmod 2027-01-01.
- **VI-7** /vi/ 홈 footer 라벨 오역 수정 — snippets.footer.labelFixes 참조 — /incheon-airport-to-seoul 라벨을 "Hướng dẫn đi từ sân bay Incheon đến Seoul"로.
- **VI-8** vi body 사전의 태국 노선 송금 문장 교체 — vi.calculators.json의 한국→태국 송금 문장(바트·E9pay 태국·신한 100바트)은 vi 페이지에 그대로 쓰지 말고 베트남 노선으로 교체.

