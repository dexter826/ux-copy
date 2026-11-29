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
  or JSX/TSX/HTML copy in English or Vietnamese.
license: MIT
metadata:
  version: "2.0.0"
  author: "dexter826"
---

# ux-copy

Skill thiết kế, viết mới và rà soát nội dung giao diện (UX writing / microcopy) song ngữ Việt – Anh theo chuẩn thiết kế nội dung giao diện và thông lệ bản địa hóa sản phẩm hiện đại.

Mục tiêu của microcopy chuẩn không phải là viết văn cho hay, mà là giảm tải nhận thức để người dùng hiểu ngay hệ thống đang làm gì, điều gì vừa xảy ra và bước tiếp theo cần bấm gì — không bị chựng lại bởi câu chữ mơ hồ, máy móc hay dịch sát nghĩa từ tiếng Anh.

---

## Sáu nguyên tắc cốt lõi

Mọi văn bản hiển thị cho người dùng cuối cần đáp ứng đồng thời 6 tiêu chí:

1. **Rõ ràng (Clear):** Nói chính xác kết quả hoặc trạng thái; loại bỏ thuật ngữ kỹ thuật nội bộ, câu hiểu nước đôi và mã lỗi thô.
2. **Súc tích (Concise):** Dùng ít từ nhất mà vẫn trọn nghĩa; cắt hư từ, liên từ thừa và câu mào đầu rỗng.
3. **Nhất quán (Consistent):** Một khái niệm, đối tượng hoặc hành động chỉ dùng một thuật ngữ duy nhất toàn ứng dụng (ví dụ: đã chọn *Không gian làm việc* thì không chỗ khác lại gọi *Phòng làm việc*; đã chọn *Delete* thì không trộn *Remove* cho cùng một hành vi).
4. **Hướng hành động (Action-Oriented):** Giúp người dùng thấy rõ bước tiếp theo hoặc lối thoát khả thi ngay tại điểm họ đang đứng.
5. **Nhân văn & Đồng cảm (Human & Empathetic):** Viết như người hỗ trợ điềm tĩnh; không đổ lỗi, không phán xét và không dùng câu chữ máy móc.
6. **Tối thiểu & Có mục đích (Minimal & Purposeful):** Mỗi dòng chữ phải giúp người dùng ra một quyết định hoặc thực hiện một hành động. Người dùng quét màn hình chứ không đọc — chỉ đọc khoảng 20–28% chữ hiển thị — nên phần chữ thừa vừa tốn nhận thức của họ vừa che mờ phần chữ quan trọng. Khi nghi ngờ, cắt.

---

## Purpose Gate: cổng kiểm tra trước khi thêm chữ

Trước khi thêm bất kỳ chuỗi nào — kể cả khi viết mới — trả lời đủ 3 câu hỏi:

1. **Mục đích:** Chuỗi này giúp người dùng làm hoặc quyết định điều gì mà giao diện chưa tự nói lên?
2. **Trùng lặp:** Thông tin này đã nằm ở một element khác trên màn hình chưa (tiêu đề, nhãn, CTA, placeholder, tooltip)?
3. **Phương án ít chữ hơn:** Giao diện có tự giải thích được mà không cần thêm chữ không — thao tác chạy luôn kèm `Hoàn tác`, giá trị mặc định, khóa điều khiển kèm lý do, placeholder làm mẫu định dạng?

Chỉ viết khi câu 1 có mục đích thật, câu 2 trả lời *chưa ai nói*, và câu 3 không còn phương án rẻ hơn. Mặc định là viết ít; giải thích thêm là ngoại lệ phải chính đáng. Quy tắc chi tiết, ma trận chống trùng lặp, ngân sách độ dài, từ cấm và cách chọn kênh thông báo nằm ở [references/copy-discipline.md](./references/copy-discipline.md).

---

## Hai chế độ làm việc

Trước khi viết hoặc sửa, xác định rõ ngữ cảnh ngôn ngữ mục tiêu (`vi`, `en`, hoặc song ngữ `vi + en`) và chọn đúng chế độ dưới đây:

### 1. Chế độ viết mới (Draft Mode)

Áp dụng khi người dùng mô tả màn hình, tính năng, luồng lỗi hoặc yêu cầu sinh microcopy từ đầu.

1. **Xác định thông số đầu vào:** Ngôn ngữ đích (`vi` / `en`), thành phần UI (nút, lỗi, modal, form, empty state…), ngữ cảnh cảm xúc (Success / Error / Warning / Informative) và khả năng hoàn tác.
2. **Kiểm kê tối thiểu — chỉ viết đúng những gì được yêu cầu:** Liệt kê bộ chuỗi cho đúng các state/element trong đề bài. Với từng chuỗi, đi từ phương án ít chữ nhất lên (bậc thang zero-copy): giao diện tự giải thích → thao tác chạy luôn kèm `Hoàn tác` → giá trị mặc định/ràng buộc đầu vào → nhãn hoặc inline một câu → message đầy đủ. Chuỗi nằm ngoài yêu cầu mà thấy sản phẩm nên có (toast, biến thể lỗi, tiêu đề màn hình…) **không trộn vào bộ copy chính** — ghi cuối tài liệu vào mục *Gợi ý mở rộng*, tối đa 3 mục, mỗi mục một dòng kèm lý do một câu.
3. **Áp dụng công thức có điều kiện:** Đối chiếu bảng tra cứu bên dưới; phần đánh dấu *tùy chọn* chỉ viết khi đúng điều kiện của nó, không viết cho đủ. Đọc [references/component-patterns.md](./references/component-patterns.md) khi cần mẫu chi tiết theo thành phần; đọc [references/copy-discipline.md](./references/copy-discipline.md) khi phải quyết định thêm/bỏ một chuỗi hoặc chọn kênh thông báo.
4. **Kiểm tra chéo song ngữ (nếu xuất cả `vi` và `en`):** Đảm bảo hai bản khớp cùng một thuật ngữ, cùng mức độ khẩn trương nhưng tự nhiên theo ngữ pháp bản địa — không dịch word-by-word. Nếu project có file `ui-glossary.json` ở thư mục gốc thì đối chiếu và theo ánh xạ thuật ngữ đó.

### 2. Chế độ rà soát & sửa (Audit & Refactor Mode)

Áp dụng khi người dùng đưa bảng copy, file Markdown, JSON i18n hoặc mã nguồn UI (JSX/TSX/HTML).

1. **Đọc toàn bộ tệp trước khi sửa:** Nhận diện khung i18n (`{var}`, `{{var}}`, `%s`, ICU, `<Trans>`), quy ước dấu nháy của codebase và ngôn ngữ của từng chuỗi (`vi` hay `en`) để tránh áp nhầm chuẩn tiếng Việt lên chuỗi tiếng Anh và ngược lại.
2. **Rà soát theo 4 tầng ưu tiên:**
   - **Tầng 1 – An toàn mã nguồn & i18n:** Giữ nguyên tên key, props, cú pháp biểu thức, placeholder biến và mã lỗi nội bộ (nếu dùng cho log/hỗ trợ); tránh ghép mảnh chuỗi động trong code; chỉ tự xóa thuộc tính text thừa an toàn, không tự xóa key i18n hay cả cụm component.
   - **Tầng 2 – Cấu trúc, tinh giản & Accessibility:** Đánh giá *xóa bỏ trước khi viết lại (Subtract Before Rewriting)* để cắt chữ/chỉ dẫn/tooltip lặp thừa; khắc phục nút mơ hồ, lỗi cụt lủn, modal xóa hỏi chung chung, empty state cụt đường; bổ sung `aria-label`/nhãn liên kết có nghĩa và giữ độ dài vừa không gian hẹp.
   - **Tầng 3 – Ngữ pháp & giọng điệu:** Đưa về thể chủ động, khử danh hóa nặng nề, bỏ khung dẫn sáo rỗng, chỉnh đúng sắc thái theo ngữ cảnh; đối chiếu `ui-glossary.json` của project (nếu có) để giữ thuật ngữ thống nhất.
   - **Tầng 4 – Typography & định dạng locale:** Chuẩn hóa Sentence Case, dấu ba chấm `…`, ngoặc kép, dấu gạch ngang, ngày/giờ và phân cách số đúng ngôn ngữ hiển thị.
3. **Đọc tài liệu chuyên sâu khi đụng code hoặc locale:** Đọc [references/locale-and-code-rules.md](./references/locale-and-code-rules.md) trước khi chỉnh sửa file JSX/TSX/JSON i18n hoặc kiểm tra typography; sau khi sửa JSON i18n, chạy `scripts/validate_i18n.py` để xác minh key và placeholder (xem mục Định dạng đầu ra).

---

## Giọng điệu theo ngữ cảnh (Voice & Tone)

Bảng dưới là giọng mặc định cho sản phẩm chưa định nghĩa brand voice. Nếu sản phẩm đã có giọng nói/tone map riêng (playful, hướng trẻ em, game…), ưu tiên theo đó và chỉ mượn cấu trúc sắc thái theo ngữ cảnh:

| Ngữ cảnh | Sắc thái | Quy tắc viết | Ví dụ chuẩn (`vi` / `en`) |
| :--- | :--- | :--- | :--- |
| **Success** | Tích cực vừa phải | Xác nhận việc đã xong; tránh cảm thán quá đà (*"Tuyệt vời!"*, *"Awesome!"*) | `Đã lưu thay đổi` / `Changes saved` |
| **Error** | Điềm tĩnh, đồng cảm | Nêu hiện tượng khách quan + nguyên nhân ngắn + lối thoát; không đổ lỗi người dùng | `Không lưu được tệp do mất mạng. Kiểm tra kết nối rồi thử lại.` / `Couldn't save file because you're offline. Check your connection and try again.` |
| **Warning** | Rõ ràng, dứt khoát | Nêu thẳng hậu quả trước hành động khó hoặc không thể đảo ngược | `Xóa dự án sẽ xóa vĩnh viễn mọi nhiệm vụ bên trong.` / `Deleting this project permanently removes all its tasks.` |
| **Informative** | Trung tính, khách quan | Nêu thẳng thông tin cần biết để ra quyết định; không thêm thắt văn hoa | `Báo cáo cập nhật mỗi 15 phút.` / `Reports refresh every 15 minutes.` |

---

## Tra cứu nhanh mẫu thành phần UI

Ký hiệu: **★ = phần bắt buộc**; *(…)* = phần tùy chọn, chỉ viết khi đúng điều kiện ở cột cuối. Chi tiết công thức, ngoại lệ và cặp đối chiếu Đúng/Sai cho cả hai ngôn ngữ xem tại [references/component-patterns.md](./references/component-patterns.md); lý do chi tiết và ví dụ đối chiếu của từng quy tắc xem tại [references/copy-discipline.md](./references/copy-discipline.md).

| Thành phần | Công thức cốt lõi | Quy tắc chốt & điều kiện viết phần tùy chọn |
| :--- | :--- | :--- |
| **Button & CTA** | ★`[Động từ] + [Đối tượng]` | Phản ánh đúng trạng thái sau khi bấm (`Lưu thay đổi` / `Save changes`); tránh `OK`, `Gửi`, `Submit`; lệnh mở hộp thoại cần nhập thêm kết thúc `…`. |
| **Error Message** | ★`[Chuyện gì xảy ra]` + *(`[Lý do ngắn]`)* + *(`[Cách xử lý]`)* | Lý do chỉ viết khi biết rõ nguyên nhân, không bịa; bỏ cách xử lý nếu bước tiếp theo đã hiển nhiên tại chỗ lỗi. Không đổ lỗi; không phơi mã lỗi làm nội dung chính (đặt dạng phụ); "liên hệ hỗ trợ" chỉ là phương án sau phương án tự phục vụ. |
| **Empty State** | ★`[Hiện trạng]` + *(`[Giá trị/mục đích]`)* + ★`[CTA bắt đầu]` | Mô tả chỉ khi có thông tin mới (lý do, lợi ích cụ thể); bỏ khi CTA đã tự giải thích. Phân biệt trống ban đầu (gợi tạo mới) với trống do lọc/tìm kiếm (gợi `Xóa bộ lọc`). |
| **Destructive Dialog** | ★`Xóa {tên}?` + *(`[Hậu quả]`)* + ★`[Nút an toàn] / [Nút phá hủy đích danh]` | Hậu quả 1–2 câu; bỏ khi trùng nghĩa tiêu đề và hành động có thể hoàn tác (khi đó cân nhắc bỏ modal, dùng Undo). Tránh *"Bạn có chắc không?"*; nút an toàn nói rõ kết quả (`Giữ lại` / `Keep`), nút phá hủy lặp đúng động từ + đối tượng (`Xóa dự án` / `Delete project`). |
| **Form & Inline Error** | ★`Label` độc lập + `Placeholder mẫu` + ★`Lỗi nêu điều kiện thiếu` | Helper text chỉ khi có ràng buộc thật (định dạng, quyền riêng tư); placeholder chỉ làm mẫu giá trị, không thay label. Không bắt lỗi khi người dùng chưa kịp nhập; giữ nguyên input khi báo lỗi. |
| **Tooltip** | *(`[Thông tin bổ sung giúp ra quyết định]`)* | Chỉ thêm khi nội dung không thấy được từ màn hình (phím tắt, hệ quả, vì sao); tuyệt đối không lặp nguyên văn nhãn nút hoặc tiêu đề đã hiện. Không cần tooltip thì không tạo. |
| **Loading & Progress** | ★`[Động từ đang diễn ra]…` | Luôn thì hiện tại; kèm ước lượng thời gian/số bước chỉ khi tác vụ kéo dài hơn vài giây (`Đang nhập 12/40 tệp…`). |
| **Onboarding** | ★`1 màn hình = 1 bước logic + 1 hành động chính` | Bộc lộ thông tin theo từng bước (progressive disclosure), không dồn nhiều khái niệm một lúc. |
| **404 / Ngoại tuyến** | ★`[Hiện trạng]` + ★`[Việc người dùng có thể làm ngay]` | Xem mẫu chi tiết tại [references/component-patterns.md](./references/component-patterns.md) (mục 12). |

**Một thông tin — một vị trí:** mỗi thông tin chỉ xuất hiện ở đúng một element trên màn hình. Trước khi coi bộ copy là hoàn tất, kiểm tra các cặp dễ trùng: mô tả empty state ↔ CTA, subtitle ↔ tiêu đề, helper text ↔ label/placeholder, tooltip ↔ nhãn có chữ, nút ↔ tiêu đề hộp thoại (nút *trả lời* câu hỏi của tiêu đề, không nhắc lại nguyên văn). Cặp nào trùng thì cắt phần yếu hơn, không viết lại cho hoa mỹ.

---

## Tóm tắt quy chuẩn ngôn ngữ & An toàn mã nguồn

Chi tiết đầy đủ nằm ở [references/locale-and-code-rules.md](./references/locale-and-code-rules.md). Nắm 5 nguyên tắc ranh giới sau để không mắc lỗi chéo:

1. **Không trộn quy tắc Việt – Anh:**
   - Tiếng Việt ưu tiên câu chủ động, bỏ khung dẫn sáo rỗng, khử danh hóa rỗng (*thực hiện cấu hình* → *cấu hình*), Sentence Case (không Title Case kiểu Anh), ngoặc kép cong `“` `”`, ba chấm đơn `…`, en-dash `–`, **tránh em-dash `—`**, không dấu phẩy trước *và*, định dạng `DD/MM/YYYY`, `HH:mm`, `1.000.000`, `0,5`.
   - Tiếng Anh ưu tiên câu chủ động ngắn, Sentence case hiện đại, contraction tự nhiên (*Couldn't*, *You're*) khi giọng văn thân thiện, dấu câu và số/ngày theo chuẩn tiếng Anh (`1,000.00`, `0.5`, `MMM D, YYYY` hoặc `YYYY-MM-DD`). Không ép định dạng `0,5` hay `DD/MM/YYYY` lên UI tiếng Anh.
2. **Tuyệt đối không phá cú pháp code:** Không đổi dấu nháy của cú pháp JS/TS/JSON/HTML (`"`, `'`, `` ` ``) thành `“` `”`, và không đổi spread operator `...` trong code thành `…`. Chỉ chuẩn hóa typography bên trong phần chữ hiển thị cho người dùng (và tôn trọng escape JSON/ESLint của dự án).
3. **Bảo toàn biến, thẻ i18n & không ghép chuỗi:** Nếu dự án đang dùng `{{count}}`, `{count, plural, ...}`, `%s` hoặc `<Link>...</Link>`, giữ nguyên định dạng biến đó; khi viết mới chưa gắn framework thì dùng `{tên_biến}` / `{variable}`. Tuyệt đối không ghép mảnh câu bằng `+` hoặc nội suy tách rời kiểu `"Có " + n + " mục"` làm gãy trật tự từ và hỏng số ít/nhiều khi dịch.
4. **Không đưa nội dung nội bộ ra giao diện & dọn dẹp an toàn:** Loại bỏ ghi chú dev, nhật ký thay đổi, lời bình hội thoại hay từ khóa kỹ thuật thô bị render lên UI. Trong file code/copy, được phép bỏ chuỗi hoặc thuộc tính text dư thuần giao diện (như `title` lặp nhãn nút có chữ), nhưng chỉ **đề xuất** chứ không tự xóa key JSON i18n hay cả thẻ component JSX trừ khi người dùng yêu cầu rõ.
5. **Accessibility & Kiểm soát độ dài UI:** Bổ sung `aria-label` dạng `[Động từ + Đối tượng]` cho icon button, dùng `alt=""` cho ảnh trang trí, đặt nhãn liên kết tự mang ngữ nghĩa (tránh *Bấm vào đây*), và giữ nhãn ngắn gọn cho nút/tab/badge hẹp vì tiếng Việt thường dài hơn tiếng Anh.

---

## Định dạng đầu ra & Tự kiểm tra

### Độ sâu đầu ra mặc định: ngắn

Báo cáo và bản tóm tắt mặc định ở mức tối thiểu mà người đọc vẫn kiểm soát được hết thay đổi: họ cần rà kết quả, không cần đọc quá trình tư duy.

- Bảng đối chiếu: ghi lý do tối đa 1 câu ngắn cho mỗi mục không tự hiểu; các sửa cùng loại gộp thành một dòng kèm số lượng.
- Không in ra: checklist tự kiểm, danh sách "những gì được giữ nguyên", prelude meta (chế độ/phạm vi/tầng rà soát) — tối đa 1 dòng bối cảnh nếu thật sự cần.
- Bộ copy viết mới: bảng copy + giả định ngắn + câu hỏi cần chốt; phần *Gợi ý mở rộng* tối đa 3 mục.
- Bản phân tích đầy đủ (từng thay đổi theo tầng, bảng thuật ngữ mở rộng, lý do dài) chỉ xuất khi người dùng yêu cầu "giải thích chi tiết".

**Ví dụ format ngắn** (sửa 8 trong 16 chuỗi của `vi.json`, trong đó 5 chuỗi cùng lỗi Title Case):

```markdown
Đã sửa 8/16 chuỗi trong vi.json. JSON hợp lệ, 16/16 key và biến giữ nguyên (validate_i18n.py: PASS).

| Key | Bản gốc | Bản đề xuất | Ghi chú |
| :--- | :--- | :--- | :--- |
| workspace.pageTitle | Quản Lý Không Gian Làm Việc Của Bạn | Quản lý không gian làm việc | Sentence case |
| deleteModal.title | Bạn có chắc chắn không? | Xóa dự án? | Hỏi đích danh đối tượng |
| deleteModal.cancelBtn | Hủy bỏ | Giữ lại | Nút an toàn nói rõ kết quả |

(+5 chuỗi sửa Sentence case cùng lỗi; +1 chuỗi đổi định dạng số/ngày theo locale vi)

Cần team chốt: `Workspace` đang dịch lẫn "Không gian làm việc" / "Nhóm" ở 2 key — đề xuất thống nhất "Không gian làm việc".
```

### Định dạng đầu ra theo tình huống

- **Khi viết mới (Draft Mode):** Nhóm theo màn hình hoặc thành phần (`Tiêu đề`, `Mô tả`, `CTA chính`, `CTA phụ`, `Lỗi`), nêu rõ tên biến `{...}` và ghi chú nhanh giả định nếu có (ví dụ: giả sử hành động không thể hoàn tác); phần *Gợi ý mở rộng* tách riêng cuối tài liệu.
- **Khi rà soát văn bản/bảng copy:** Xuất bảng đối chiếu 4 cột `Vị trí | Bản gốc | Bản đề xuất | Lý do & quy tắc áp dụng` ở độ sâu mặc định nêu trên. *(Chuỗi dư thừa nên bỏ hẳn thay vì viết lại thì ghi `[Xóa bỏ]` / `[Remove]` ở cột Bản đề xuất.)*
- **Khi sửa trực tiếp file code / JSON i18n:** Chỉnh trực tiếp file đích, rồi chạy `python scripts/validate_i18n.py <file_gốc> <file_đã_sửa>` (thêm `--locale vi` nếu là bản tiếng Việt) và đính kèm một dòng kết quả PASS/FAIL; tóm tắt các nhóm thay đổi kèm danh sách thuật ngữ cần thống nhất và đề xuất dọn dẹp (nếu phát hiện) — mỗi đề xuất một dòng.

### Danh sách tự kiểm trước khi trả kết quả

Đối chiếu thầm toàn bộ danh sách này trước khi trả kết quả; **không in danh sách và các dấu tích ra output**.

- [ ] Mỗi chuỗi đã qua Purpose Gate: có mục đích riêng, không trùng thông tin đã có ở element khác, không còn phương án ít chữ hơn?
- [ ] Không có chuỗi nào tự vẽ thêm ngoài yêu cầu; phần vẽ thêm (nếu có) nằm trong *Gợi ý mở rộng* tối đa 3 mục?
- [ ] Ngôn ngữ (`vi` / `en`) có dùng đúng chuẩn ngữ pháp, typography và định dạng số/ngày của riêng ngôn ngữ đó không?
- [ ] Đã loại bỏ (hoặc đề xuất `[Xóa bỏ]`) các câu chữ lặp tiêu đề/nhãn, chỉ dẫn thao tác hiển nhiên và thuộc tính `title` thừa chưa?
- [ ] Các nút bấm, hộp thoại xác nhận, `aria-label` (icon button) và nhãn liên kết có nêu rõ hành động/đích đến thay vì chữ chung chung không?
- [ ] Thông báo lỗi có đủ hiện trạng + lý do ngắn (nếu biết) + hướng xử lý mà không đổ lỗi người dùng chưa?
- [ ] Toàn bộ thuật ngữ nhất quán, độ dài nhãn vừa cho nút/tab hẹp khi chuyển giữa `en` và `vi` chưa?
- [ ] Khi sửa code hoặc i18n JSON, cấu trúc key, props, biến động, cặp thẻ JSX có còn hợp lệ và tránh nối chuỗi thủ công không? (JSON i18n đã chạy `scripts/validate_i18n.py`?)
