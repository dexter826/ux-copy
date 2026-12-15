---
name: ux-copy
description: >-
  Viết mới, rà soát, chuẩn hóa và dọn dẹp nội dung giao diện thừa (UX writing,
  microcopy và accessibility microcopy) cho cả tiếng Việt lẫn tiếng Anh trên văn
  bản thuần, Markdown, JSON i18n và mã nguồn UI (JSX/TSX/HTML). Hãy dùng skill
  này bất cứ khi nào người dùng soạn, dịch, kiểm tra, tinh giản hoặc sửa chữ
  trên giao diện — như nút bấm (CTA), thông báo lỗi, trạng thái trống (empty
  state), hộp thoại xác nhận/xóa, form validation, tooltip, `aria-label`/`alt`,
  loading/progress, onboarding, toast/banner hoặc chuỗi bản địa hóa — kể cả khi
  họ không nhắc trực tiếp tới "UX writing" hay "microcopy".
  Use this skill whenever the user writes, translates, audits, cleans up, or
  refactors UI microcopy, interface text, accessibility copy, i18n JSON strings,
  or JSX/TSX/HTML copy in English or Vietnamese. Not for marketing copy,
  landing pages, blog posts, help center articles, long-form docs, or
  lifecycle emails.
license: MIT
metadata:
  version: "2.1.0"
  author: "dexter826"
---

# ux-copy

Skill thiết kế, viết mới và rà soát nội dung giao diện (UX writing / microcopy) song ngữ Việt – Anh theo chuẩn thiết kế nội dung giao diện và thông lệ bản địa hóa sản phẩm hiện đại.

Mục tiêu của microcopy chuẩn không phải là viết văn cho hay, mà là giảm tải nhận thức để người dùng hiểu ngay hệ thống đang làm gì, điều gì vừa xảy ra và bước tiếp theo cần bấm gì — không bị chựng lại bởi câu chữ mơ hồ, máy móc hay dịch sát nghĩa.

## Ngoài phạm vi

Skill chỉ xử lý chữ trên giao diện sản phẩm. Không áp luật microcopy (câu ≤ 25 từ, cấm hài hước, ngân sách ký tự nút…) cho marketing, landing page, blog/SEO, help center, tài liệu dài hay email sản phẩm — các luật này chỉnh cho thông báo ngắn tại điểm tương tác. Gặp yêu cầu ngoài phạm vi, nói rõ ranh giới và chỉ áp phần an toàn (chính tả, thuật ngữ) nếu được yêu cầu.

---

## Sáu nguyên tắc cốt lõi

Mọi văn bản hiển thị cho người dùng cuối cần đáp ứng đồng thời 6 tiêu chí:

1. **Rõ ràng (Clear):** Nói chính xác kết quả hoặc trạng thái; loại bỏ thuật ngữ kỹ thuật nội bộ, câu hiểu nước đôi và mã lỗi thô.
2. **Súc tích (Concise):** Dùng ít từ nhất mà vẫn trọn nghĩa; cắt hư từ, liên từ thừa và câu mào đầu rỗng.
3. **Nhất quán (Consistent):** Một khái niệm, đối tượng hoặc hành động chỉ dùng một thuật ngữ toàn ứng dụng (đã chọn *Không gian làm việc* thì không chỗ khác gọi *Phòng làm việc*; *Delete* không trộn *Remove* cho cùng hành vi).
4. **Hướng hành động (Action-Oriented):** Giúp người dùng thấy rõ bước tiếp theo hoặc lối thoát khả thi ngay tại điểm họ đang đứng.
5. **Nhân văn & Đồng cảm (Human & Empathetic):** Viết như người hỗ trợ điềm tĩnh; không đổ lỗi, không phán xét và không dùng câu chữ máy móc.
6. **Tối thiểu & Có mục đích (Minimal & Purposeful):** Mỗi dòng chữ phải giúp người dùng ra quyết định hoặc hành động. Người dùng quét màn hình chứ không đọc — chỉ đọc khoảng 20–28% chữ hiển thị — nên chữ thừa vừa tốn nhận thức vừa che mờ phần quan trọng. Khi nghi ngờ, cắt.

---

## Purpose Gate: cổng kiểm tra trước khi thêm chữ

Trước khi thêm bất kỳ chuỗi nào — kể cả khi viết mới — trả lời đủ 3 câu hỏi:

1. **Mục đích:** Chuỗi này giúp người dùng làm hoặc quyết định điều gì mà giao diện chưa tự nói lên?
2. **Trùng lặp:** Thông tin này đã nằm ở một element khác trên màn hình chưa (tiêu đề, nhãn, CTA, placeholder, tooltip)?
3. **Phương án ít chữ hơn:** Giao diện có tự giải thích được mà không cần thêm chữ không — thao tác chạy luôn kèm `Hoàn tác`, giá trị mặc định, khóa điều khiển kèm lý do, placeholder làm mẫu định dạng?

Chỉ viết khi câu 1 có mục đích thật, câu 2 trả lời *chưa ai nói*, và câu 3 không còn phương án rẻ hơn. Mặc định viết ít; giải thích thêm là ngoại lệ phải chính đáng. Quy tắc chi tiết, ma trận chống trùng lặp, ngân sách độ dài, từ cấm và cách chọn kênh nằm ở [references/copy-discipline.md](./references/copy-discipline.md).

---

## Hai chế độ làm việc

Trước khi viết hoặc sửa, xác định rõ ngữ cảnh ngôn ngữ mục tiêu (`vi`, `en`, hoặc song ngữ `vi + en`) và chọn đúng chế độ dưới đây:

### 1. Chế độ viết mới (Draft Mode)

Áp dụng khi người dùng mô tả màn hình, tính năng, luồng lỗi hoặc yêu cầu sinh microcopy từ đầu.

1. **Xác định thông số:** Ngôn ngữ đích (`vi` / `en`), thành phần UI, ngữ cảnh cảm xúc (Success / Error / Warning / Informative) và khả năng hoàn tác.
2. **Kiểm kê tối thiểu:** Chỉ viết đúng các state/element được yêu cầu, đi từ bậc thang zero-copy (giao diện tự giải thích → chạy luôn kèm `Hoàn tác` → giá trị mặc định/ràng buộc đầu vào → nhãn hoặc inline một câu → message đầy đủ). Chuỗi ngoài yêu cầu mà sản phẩm nên có **không trộn vào bộ copy chính** — ghi cuối tài liệu ở mục *Gợi ý mở rộng*, tối đa 3 mục, mỗi mục một dòng kèm lý do một câu.
3. **Áp dụng công thức có điều kiện:** Đối chiếu bảng tra cứu bên dưới; phần *tùy chọn* chỉ viết khi đúng điều kiện. Đọc [references/component-patterns.md](./references/component-patterns.md) khi cần mẫu chi tiết; đọc [references/copy-discipline.md](./references/copy-discipline.md) khi quyết định thêm/bỏ chuỗi hoặc chọn kênh thông báo.
4. **Kiểm tra chéo song ngữ (nếu xuất cả `vi` và `en`):** Hai bản khớp cùng thuật ngữ, cùng mức khẩn trương nhưng tự nhiên theo ngữ pháp bản địa — không dịch word-by-word. Có `ui-glossary.json` ở thư mục gốc thì theo ánh xạ đó.

### 2. Chế độ rà soát & sửa (Audit & Refactor Mode)

Áp dụng khi người dùng đưa bảng copy, file Markdown, JSON i18n hoặc mã nguồn UI (JSX/TSX/HTML).

1. **Đọc toàn bộ tệp trước khi sửa:** Nhận diện khung i18n (`{var}`, `{{var}}`, `%s`, ICU, `<Trans>`), quy ước dấu nháy của codebase và ngôn ngữ từng chuỗi để không áp nhầm chuẩn `vi` lên chuỗi `en` và ngược lại.
2. **Rà soát theo 4 tầng ưu tiên:**
   - **Tầng 1 – An toàn mã nguồn & i18n:** Giữ nguyên key, props, cú pháp biểu thức, placeholder và mã lỗi nội bộ (nếu dùng cho log/hỗ trợ); không ghép mảnh chuỗi động; chỉ tự xóa thuộc tính text thừa an toàn, không tự xóa key i18n hay cả cụm component.
   - **Tầng 2 – Cấu trúc, tinh giản & Accessibility:** *Subtract Before Rewriting* — cắt chữ/chỉ dẫn/tooltip lặp thừa, sửa nút mơ hồ, lỗi cụt lủn, modal xóa hỏi chung chung, empty state cụt đường; bổ sung `aria-label`/nhãn liên kết có nghĩa và giữ độ dài vừa không gian hẹp.
   - **Tầng 3 – Ngữ pháp & giọng điệu:** Thể chủ động, khử danh hóa, bỏ khung dẫn sáo rỗng, chỉnh sắc thái theo ngữ cảnh; đối chiếu `ui-glossary.json` nếu có.
   - **Tầng 4 – Typography & locale:** Sentence Case, `…`, ngoặc kép, gạch ngang, ngày/giờ và phân cách số đúng ngôn ngữ hiển thị.
3. **Đọc tài liệu chuyên sâu khi đụng code hoặc locale:** Đọc [references/locale-and-code-rules.md](./references/locale-and-code-rules.md) trước khi sửa JSX/TSX/JSON i18n hoặc kiểm tra typography; sau khi sửa JSON i18n chạy `scripts/validate_i18n.py` (xem Định dạng đầu ra).

---

## Giọng điệu theo ngữ cảnh (Voice & Tone)

Bảng dưới là giọng mặc định cho sản phẩm chưa có brand voice. Sản phẩm đã định nghĩa giọng riêng (playful, trẻ em, game…) thì ưu tiên theo đó và chỉ mượn cấu trúc sắc thái:

| Ngữ cảnh | Sắc thái | Quy tắc viết | Ví dụ chuẩn (`vi` / `en`) |
| :--- | :--- | :--- | :--- |
| **Success** | Tích cực vừa phải | Xác nhận việc đã xong; tránh cảm thán quá đà (*"Tuyệt vời!"*, *"Awesome!"*) | `Đã lưu thay đổi` / `Changes saved` |
| **Error** | Điềm tĩnh, đồng cảm | Nêu hiện tượng khách quan + nguyên nhân ngắn + lối thoát; không đổ lỗi người dùng | `Không lưu được thay đổi do mất kết nối mạng. Kiểm tra kết nối rồi thử lại.` / `Couldn't save your changes because you're offline. Check your connection and try again.` |
| **Warning** | Rõ ràng, dứt khoát | Nêu thẳng hậu quả trước hành động khó hoặc không thể đảo ngược | `Xóa dự án sẽ xóa vĩnh viễn mọi nhiệm vụ bên trong.` / `Deleting this project permanently removes all its tasks.` |
| **Informative** | Trung tính, khách quan | Nêu thẳng thông tin cần biết để ra quyết định; không thêm thắt văn hoa | `Báo cáo cập nhật mỗi 15 phút.` / `Reports refresh every 15 minutes.` |

---

## Tra cứu nhanh mẫu thành phần UI

Ký hiệu: **★ = phần bắt buộc**; *(...)* = phần tùy chọn, chỉ viết khi đúng điều kiện ở cột cuối. Công thức đầy đủ, ngoại lệ và cặp Đúng/Sai: [references/component-patterns.md](./references/component-patterns.md); lý do từng quy tắc: [references/copy-discipline.md](./references/copy-discipline.md).

| Thành phần | Công thức cốt lõi | Quy tắc chốt & điều kiện viết phần tùy chọn |
| :--- | :--- | :--- |
| **Button & CTA** | ★`[Động từ] + [Đối tượng]` | Nêu đúng kết quả sau khi bấm (`Lưu thay đổi` / `Save changes`); tránh `OK`, `Gửi`, `Submit`; lệnh mở hộp thoại cần nhập thêm kết thúc `…`. |
| **Error Message** | ★`[Chuyện gì xảy ra]` + *(`[Lý do ngắn]`)* + *(`[Cách xử lý]`)* | Chỉ nêu lý do khi biết chắc; bỏ cách xử lý nếu bước tiếp theo đã hiện ngay tại chỗ lỗi. Không đổ lỗi; mã lỗi chỉ để phụ trợ; "liên hệ hỗ trợ" xếp sau phương án tự phục vụ. |
| **Empty State** | ★`[Hiện trạng]` + *(`[Giá trị/mục đích]`)* + ★`[CTA bắt đầu]` | Mô tả chỉ khi có thông tin mới; bỏ khi CTA đã tự giải thích. Trống ban đầu gợi tạo mới; trống do lọc gợi `Xóa bộ lọc`. |
| **Destructive Dialog** | ★`Xóa {tên}?` + *(`[Hậu quả]`)* + ★`[Nút an toàn] / [Nút phá hủy đích danh]` | Hậu quả 1–2 câu; bỏ nếu trùng tiêu đề và hành động hoàn tác được (khi đó cân nhắc Undo thay modal). Tránh *"Bạn có chắc không?"*; nút an toàn nói kết quả (`Giữ lại` / `Keep`), nút phá hủy lặp động từ + đối tượng (`Xóa dự án` / `Delete project`). |
| **Form & Inline Error** | ★`Label` độc lập + `Placeholder mẫu` + ★`Lỗi nêu điều kiện thiếu` | Helper chỉ khi có ràng buộc thật; placeholder chỉ làm mẫu, không thay label. Chỉ validate sau khi người dùng định hoàn tất; giữ nguyên input khi báo lỗi. |
| **Tooltip** | *(`[Thông tin bổ sung giúp ra quyết định]`)* | Chỉ thêm khi nội dung không thấy từ màn hình (phím tắt, hệ quả, vì sao); không lặp nguyên văn nhãn nút/tiêu đề vì tooltip sẽ chỉ đọc lại điều người dùng vừa thấy. Không cần thì không tạo. |
| **Loading & Progress** | ★`[Động từ đang diễn ra]…` | Thì hiện tại; thêm ước lượng thời gian/số bước khi tác vụ kéo dài hơn vài giây (`Đang nhập 12/40 tệp…`). Không gọi tên bước kỹ thuật. |
| **Onboarding** | ★`1 màn hình = 1 bước logic + 1 hành động chính` | Lộ thông tin theo từng bước (progressive disclosure), không dồn nhiều khái niệm một lúc. |
| **404 / Ngoại tuyến** | ★`[Hiện trạng]` + ★`[Việc người dùng làm được ngay]` | Mẫu chi tiết: [references/component-patterns.md](./references/component-patterns.md) mục 12. |

**Một thông tin — một vị trí:** mỗi thông tin chỉ xuất hiện ở đúng một element. Trước khi coi bộ copy hoàn tất, kiểm tra các cặp dễ trùng: empty state ↔ CTA, subtitle ↔ tiêu đề, helper ↔ label/placeholder, tooltip ↔ nhãn có chữ, nút ↔ tiêu đề hộp thoại (nút *trả lời* câu hỏi của tiêu đề, không nhắc lại nguyên văn). Trùng thì cắt phần yếu hơn, không viết lại cho hoa mỹ.

---

## Ngôn ngữ & an toàn mã nguồn

Đọc [references/locale-and-code-rules.md](./references/locale-and-code-rules.md) trước khi sửa JSX/TSX/JSON i18n hoặc kiểm tra typography. Ba ranh giới cần giữ: không trộn chuẩn `vi` và `en`; không phá cú pháp code (dấu nháy phân cách, spread `...`, placeholder); không ghép chuỗi động trong code. Quy tắc chặn token kỹ thuật, phép thử cơ chế và ranh giới thuật ngữ miền nằm ở [references/copy-discipline.md](./references/copy-discipline.md) mục 7.1–7.3.

---

## Định dạng đầu ra & Tự kiểm tra

### Độ sâu đầu ra mặc định: ngắn

Báo cáo và bản tóm tắt mặc định ở mức tối thiểu mà người đọc vẫn kiểm soát được hết thay đổi: họ cần rà kết quả, không cần đọc quá trình tư duy.

- Bảng đối chiếu: lý do tối đa 1 câu ngắn cho mỗi mục không tự hiểu; sửa cùng loại gộp một dòng kèm số lượng.
- Không in ra: checklist tự kiểm, danh sách "giữ nguyên", prelude meta (chế độ/phạm vi/tầng rà soát) — tối đa 1 dòng bối cảnh nếu cần.
- Bộ copy viết mới: bảng copy + giả định ngắn + câu hỏi cần chốt; *Gợi ý mở rộng* tối đa 3 mục.
- Bản phân tích đầy đủ (từng thay đổi theo tầng, bảng thuật ngữ, lý do dài) chỉ xuất khi người dùng yêu cầu "giải thích chi tiết".

**Ví dụ format ngắn** (sửa 8 trong 16 chuỗi của `vi.json`, 5 chuỗi cùng lỗi Title Case):

```markdown
Đã sửa 8/16 chuỗi trong vi.json. JSON hợp lệ, 16/16 key và biến giữ nguyên (validate_i18n.py: PASS).

| Key | Bản gốc | Bản đề xuất | Ghi chú |
| :--- | :--- | :--- | :--- |
| workspace.pageTitle | Quản Lý Không Gian Làm Việc Của Bạn | Quản lý không gian làm việc | Sentence case |
| deleteModal.title | Bạn có chắc chắn không? | Xóa dự án? | Hỏi đích danh đối tượng |

(+6 chuỗi sửa cùng loại: 5 Sentence case, 1 định dạng số/ngày)
Cần team chốt: `Workspace` đang dịch lẫn "Không gian làm việc" / "Nhóm" — đề xuất "Không gian làm việc".
```

### Định dạng đầu ra theo tình huống

- **Draft:** nhóm theo màn hình/thành phần, nêu rõ biến `{...}` và giả định ngắn nếu có.
- **Audit văn bản/bảng copy:** bảng 4 cột `Vị trí | Bản gốc | Bản đề xuất | Lý do & quy tắc áp dụng`; chuỗi bỏ hẳn ghi `[Xóa bỏ]` / `[Remove]` ở cột Bản đề xuất.
- **Sửa trực tiếp code / JSON i18n:** chỉnh file đích, chạy `python scripts/validate_i18n.py <file_gốc> <file_đã_sửa>` (thêm `--locale vi` cho bản tiếng Việt; một file thì bỏ `<file_gốc>`) và đính kèm một dòng PASS/FAIL; tóm tắt nhóm thay đổi, thuật ngữ cần thống nhất và đề xuất dọn dẹp — mỗi đề xuất một dòng.

### Danh sách tự kiểm trước khi trả kết quả

Đối chiếu thầm toàn bộ danh sách này trước khi trả kết quả; **không in danh sách và các dấu tích ra output**.

- [ ] Mỗi chuỗi đã qua Purpose Gate (có mục đích riêng, không trùng element khác, không còn phương án ít chữ hơn); không vẽ thêm chuỗi ngoài yêu cầu — phần thêm nằm trong *Gợi ý mở rộng* tối đa 3 mục?
- [ ] Ngôn ngữ (`vi` / `en`) có dùng đúng chuẩn ngữ pháp, typography và định dạng số/ngày của riêng ngôn ngữ đó không?
- [ ] Không lọt token kỹ thuật (`undefined`, `null`, `NaN`, `[object Object]`, `ERR_*`, `TypeError`, stack trace, JSON thô), ghi chú dev/QA hay tên bước nội bộ; câu chữ nói kết quả người dùng thấy, không mô tả cơ chế (`copy-discipline.md` mục 7.1–7.2)?
- [ ] Yêu cầu có nằm ngoài phạm vi microcopy (marketing, landing, blog, help center, tài liệu dài, email sản phẩm) và đã nói rõ ranh giới thay vì áp nhầm luật không?
- [ ] Đã loại bỏ (hoặc đề xuất `[Xóa bỏ]`) các câu chữ lặp tiêu đề/nhãn, chỉ dẫn thao tác hiển nhiên và thuộc tính `title` thừa chưa?
- [ ] Các nút bấm, hộp thoại xác nhận, `aria-label` (icon button) và nhãn liên kết có nêu rõ hành động/đích đến thay vì chữ chung chung không?
- [ ] Thông báo lỗi có đủ hiện trạng + lý do ngắn (nếu biết) + hướng xử lý mà không đổ lỗi người dùng chưa?
- [ ] Toàn bộ thuật ngữ nhất quán, độ dài nhãn vừa cho nút/tab hẹp khi chuyển giữa `en` và `vi` chưa?
- [ ] Khi sửa code hoặc i18n JSON, key, props, biến động, cặp thẻ JSX còn hợp lệ và không nối chuỗi thủ công? (JSON i18n đã chạy `scripts/validate_i18n.py`?)
