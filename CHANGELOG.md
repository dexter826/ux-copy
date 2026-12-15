# Nhật ký thay đổi (Changelog)

Tất cả thay đổi đáng chú ý của dự án được ghi lại trong tệp này.

Định dạng tuân theo [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) và quy ước phiên bản [Semantic Versioning](https://semver.org/).

## [2.1.0] - 2026-12-15

### Thêm mới

- Bộ quy tắc chống leak nội dung kỹ thuật trong [copy-discipline.md](./skills/ux-copy/references/copy-discipline.md) mục 7.1–7.3: checklist token/artifact dev (`undefined`, `null`, `NaN`, `[object Object]`, `ERR_*`, `TypeError`, stack trace, JSON thô, `localhost`, feature flag, ticket ID, build hash), phép thử cơ chế (chỉ nói kết quả người dùng thấy, không mô tả hàng đợi/API/migration) và ranh giới thuật ngữ miền so với tên implementation.
- Mục **Ngoài phạm vi** trong [SKILL.md](./skills/ux-copy/SKILL.md) và câu loại trừ trong `description`: không áp luật microcopy cho marketing, landing page, blog/SEO, help center, tài liệu dài hay email sản phẩm.
- File mẫu [ui-glossary.example.json](./skills/ux-copy/assets/ui-glossary.example.json) và liên kết từ [locale-and-code-rules.md](./skills/ux-copy/references/locale-and-code-rules.md) mục 4.
- Bộ trigger eval 20 query (10 should / 10 should-not, gồm near-miss marketing, blog, help center, dịch tài liệu, sửa build) trong [evals/trigger-evals.json](./evals/trigger-evals.json).
- Ba eval mới trong [evals/evals.json](./evals/evals.json): audit tech-leak/mô tả cơ chế trên [TechLeakBillingPanel.tsx](./evals/files/TechLeakBillingPanel.tsx), từ chối áp luật microcopy cho landing page, và đối chiếu thuật ngữ theo [ui-glossary.json](./evals/files/ui-glossary.json).
- Bộ test hồi quy cho `validate_i18n.py` trong [tests/test_validate_i18n.py](./tests/test_validate_i18n.py) với fixture ICU plural/select, template literal, placeholder và duplicate key.

### Thay đổi

- `validate_i18n.py`: xử lý đúng ICU `select`/`selectordinal`/`number`/`date`/`time` (hết false FAIL khi dịch text trong nhánh `select`), bắt thay đổi `${var}`, thêm chế độ audit một file, phát hiện duplicate key, và `--locale en` cảnh báo plural thiếu nhánh `one`/`other` thay vì bỏ qua.
- Đồng bộ ví dụ chuẩn: câu offline tiếng Việt thống nhất giữa [SKILL.md](./skills/ux-copy/SKILL.md) và [component-patterns.md](./skills/ux-copy/references/component-patterns.md); ví dụ lỗi tiếng Anh không rõ nguyên nhân bỏ "We" mơ hồ.
- Cắt phần "Tóm tắt quy chuẩn" lặp ý trong [SKILL.md](./skills/ux-copy/SKILL.md) thành đoạn pointer ngắn; nén bảng tra cứu và định dạng đầu ra, giảm còn ~14,7K ký tự (từ 17,0K) mà vẫn giữ bảng chọn thành phần, Purpose Gate và danh sách tự kiểm.
- Viết lại các chỉ dẫn "tuyệt đối"/"Không bao giờ" thành quy tắc kèm lý do (vỡ cú pháp, gãy dịch, trùng lặp); giữ nguyên các luật "cấm" thuộc nội dung copy.
- Thêm hai mục tự kiểm về tech-leak/mô tả cơ chế và phạm vi ngoài microcopy.
- Nâng version lên 2.1.0 trong SKILL.md và toàn bộ manifest phân phối.

## [2.0.0] - 2026-11-29

### Thêm mới

- Tài liệu tham chiếu [copy-discipline.md](./skills/ux-copy/references/copy-discipline.md): Purpose Gate (mục đích – trùng lặp – phương án ít chữ hơn), ma trận chống trùng lặp "một thông tin – một vị trí", bậc thang zero-copy, quy tắc khi nào giải thích/khi nào im lặng, ngân sách độ dài, ma trận dấu câu, từ cấm EN/VI, thời điểm validate và giữ nguyên input, chọn kênh thông báo theo mức chặn, động từ chuẩn và quy tắc copy trợ năng — hợp nhất từ ~30 nguồn chuẩn công khai (NN/g, Microsoft, Apple, Material, GOV.UK, Atlassian, Carbon, Shopify, plainlanguage.gov, WCAG 2.2, Podmajersky, Yifrah).
- Script [scripts/validate_i18n.py](./skills/ux-copy/scripts/validate_i18n.py): xác minh JSON hợp lệ, cấu trúc key, kiểu dữ liệu leaf và placeholder (`{{var}}`, `{var}`, ICU plural, `%s`/`%d`) sau khi sửa file i18n; `--locale vi` cảnh báo nhánh plural thừa không cần thiết.
- Hai kịch bản kiểm thử mới: hộp thoại gỡ thành viên có thể hoàn tác (tối thiểu hóa bộ chuỗi) và kỷ luật helper text (không thêm chữ khi thiếu ràng buộc thật); kèm expectation chống phình chữ và độ sâu báo cáo ngắn cho eval 0–3.

### Thay đổi

- Nguyên tắc cốt lõi nâng từ 5 lên 6 với nguyên tắc mới *Tối thiểu & Có mục đích*; Purpose Gate trở thành bước kiểm tra bắt buộc trước khi thêm bất kỳ chuỗi nào.
- Draft Mode bổ sung bước *Kiểm kê tối thiểu*: chỉ viết đúng bộ chuỗi được yêu cầu theo bậc thang zero-copy; chuỗi ngoài yêu cầu tách vào mục *Gợi ý mở rộng* tối đa 3 mục thay vì trộn vào bộ copy chính.
- Công thức thành phần trong bảng tra cứu đánh dấu phần bắt buộc (★) và tùy chọn kèm điều kiện bỏ; bổ sung pattern 404/Ngoại tuyến, hộp thoại phi phá hủy (call and response, nút mặc định an toàn nhất), thời điểm validate, giữ nguyên input và quy tắc chọn kênh thông báo.
- *Subtract Before Rewriting* áp dụng cho cả viết mới: 5 dấu hiệu thừa trong cleanup trở thành rào chắn khi sinh chuỗi mới.
- "Liên hệ hỗ trợ" trong thông báo lỗi chuyển thành phương án sau phương án tự phục vụ, không còn là hành động duy nhất được đề xuất.
- Độ sâu đầu ra mặc định là ngắn: lý do tối đa một câu cho mỗi mục không tự hiểu, sửa cùng loại gộp một dòng, không in checklist tự kiểm hay danh sách các mục giữ nguyên; bản phân tích đầy đủ chỉ xuất khi người dùng yêu cầu.
- Tiếng Anh bổ sung quy tắc tránh "we" mơ hồ trong lỗi, cặp từ cấm Microsoft và giảm sở hữu; tiếng Việt bổ sung mẫu câu nhóm lỗi cần thay thế và quy tắc "vui lòng"/"xin lỗi".
- Nâng version lên 2.0.0 trong SKILL.md và toàn bộ manifest phân phối (thay đổi hành vi đầu ra mặc định).

## [1.2.0] - 2026-11-24

### Thêm mới

- Bộ manifest phân phối dạng plugin (`plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`, `.antigravity-plugin/plugin.json`) cho phép cài trực tiếp repository như một plugin trên Claude Code, Codex và Antigravity, kèm section cài đặt mới trong `README.md`.
- Rule **ICU plural tiếng Việt**: bản `vi` chỉ cần nhánh `other`, không copy nhánh `one` từ bản `en` ([locale-and-code-rules.md](./skills/ux-copy/references/locale-and-code-rules.md)).
- **Ngân sách độ dài mềm** cho thành phần hẹp: nút/tab ≤ 20 ký tự (tab hẹp ≤ 12), toast 1 dòng, tooltip ≤ 2 câu, tiêu đề empty state ≤ 50 ký tự ([component-patterns.md](./skills/ux-copy/references/component-patterns.md)).
- Caveat **brand voice** trong [SKILL.md](./skills/ux-copy/SKILL.md): bảng Voice & Tone là mặc định, sản phẩm có giọng nói riêng thì ưu tiên theo đó.
- Caveat **chống over-correction khi audit tiếng Việt**: codebase đã nhất quán một kiểu typography thì đề xuất chuyển cả sản phẩm, không tự sửa lẻ từng chuỗi ([locale-and-code-rules.md](./skills/ux-copy/references/locale-and-code-rules.md)).
- Hỗ trợ tùy chọn **`ui-glossary.json`** ở thư mục gốc project: Draft/Audit đối chiếu ánh xạ thuật ngữ để giữ nhất quán xuyên phiên làm việc.
- Đưa `designs/` vào `.gitignore` của repository.

### Thay đổi

- Sửa 2 ví dụ toast tiếng Việt dùng em-dash trong [component-patterns.md](./skills/ux-copy/references/component-patterns.md) — chuyển sang dấu chấm kết câu + nút `Hoàn tác` riêng, khớp lại quy tắc "tránh em-dash" trong tiếng Việt của chính skill.
- Nới rule nút verb-only: nhãn `Đăng ký` hợp lệ khi đối tượng đã hiển nhiên từ ngữ cảnh màn hình ([component-patterns.md](./skills/ux-copy/references/component-patterns.md)).
- Loại bỏ tên dự án ngoài "Quote Exchange" khỏi sơ đồ tệp trong [README.md](./README.md).
- Nâng version lên 1.2.0 trong [SKILL.md](./skills/ux-copy/SKILL.md) và toàn bộ manifest phân phối.

## [1.1.0] - 2026-11-11

### Thêm mới

- Bổ sung quy trình **Copy Cleanup có kiểm soát** (*Subtract Before Rewriting*) trong [SKILL.md](./skills/ux-copy/SKILL.md), [component-patterns.md](./skills/ux-copy/references/component-patterns.md) và [locale-and-code-rules.md](./skills/ux-copy/references/locale-and-code-rules.md): đánh dấu `[Xóa bỏ]` / `[Remove]` với chuỗi lặp thừa, cho phép gỡ thuộc tính text thừa an toàn và tách danh sách đề xuất cho key i18n hoặc khối JSX phức tạp.
- Bổ sung quy chuẩn **Accessibility Microcopy** (`aria-label` cho icon button, `alt` cho ảnh nội dung/trang trí, nhãn liên kết tự mang nghĩa) trong [component-patterns.md](./skills/ux-copy/references/component-patterns.md).
- Bổ sung quy tắc **Cấm ghép chuỗi động trong code** (`"..." + count + "..."`) vào [locale-and-code-rules.md](./skills/ux-copy/references/locale-and-code-rules.md) và hướng dẫn kiểm soát **giới hạn độ dài / text expansion Việt–Anh** cho nút/tab hẹp vào [component-patterns.md](./skills/ux-copy/references/component-patterns.md).
- Thêm kịch bản kiểm thử số 3 (`eval id: 3`) cùng tệp mẫu [BillingSettingsCard.tsx](./evals/files/BillingSettingsCard.tsx) trong [evals/evals.json](./evals/evals.json).

### Thay đổi

- Nâng `metadata.version` của skill lên `1.1.0` và cập nhật danh sách tự kiểm tra đầu ra trong [SKILL.md](./skills/ux-copy/SKILL.md).
- Cập nhật danh sách tính năng và sơ đồ tệp trong [README.md](./README.md).

## [1.0.0] - 2026-11-11

### Thêm mới

- Tạo skill `ux-copy` ([SKILL.md](./skills/ux-copy/SKILL.md)) hỗ trợ 2 chế độ **Viết mới (Draft)** và **Rà soát & Sửa (Audit/Refactor)** cho nội dung giao diện song ngữ Việt – Anh.
- Tách tài liệu tham chiếu [component-patterns.md](./skills/ux-copy/references/component-patterns.md) (8+ mẫu thành phần UI, Do's & Don'ts) và [locale-and-code-rules.md](./skills/ux-copy/references/locale-and-code-rules.md) (quy chuẩn ngữ pháp/typography riêng cho `vi` và `en`, an toàn cú pháp JSX/TSX/JSON i18n).
- Bổ sung bộ kiểm thử trong [evals/evals.json](./evals/evals.json) cùng dữ liệu mẫu (`vi.json`, `WorkspaceDangerModal.tsx`).
- Hoàn thiện tài liệu và cấu hình repository: [README.md](./README.md), [LICENSE](./LICENSE) (MIT), `.gitignore` và `.gitattributes`.
- Đóng gói và phát hành bản `v1.0.0` kèm gói `ux-copy.skill`.

[2.1.0]: https://github.com/dexter826/ux-copy/releases/tag/v2.1.0
[2.0.0]: https://github.com/dexter826/ux-copy/releases/tag/v2.0.0
[1.2.0]: https://github.com/dexter826/ux-copy/releases/tag/v1.2.0
[1.0.0]: https://github.com/dexter826/ux-copy/releases/tag/v1.0.0
