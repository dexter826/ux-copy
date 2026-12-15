# Kỷ luật viết copy: mục đích, trùng lặp & độ súc tích

Tài liệu chứa các quy tắc **xuyên màn hình** — áp dụng cho mọi thành phần UI: khi nào nên viết, khi nào phải im lặng, viết bao nhiêu là đủ. Phân công với hai tài liệu còn lại:

- Công thức theo từng thành phần (nút, lỗi, dialog…): [component-patterns.md](./component-patterns.md)
- Ngữ pháp, typography và an toàn mã nguồn theo từng ngôn ngữ: [locale-and-code-rules.md](./locale-and-code-rules.md)

## Mục lục

1. [Purpose Gate](#1-purpose-gate)
2. [Một thông tin — một vị trí](#2-một-thông-tin--một-vị-trí)
3. [Bậc thang zero-copy](#3-bậc-thang-zero-copy)
4. [Khi nào giải thích — khi nào im lặng](#4-khi-nào-giải-thích--khi-nào-im-lặng)
5. [Ngân sách độ dài](#5-ngân-sách-độ-dài)
6. [Ma trận dấu câu](#6-ma-trận-dấu-câu)
7. [Từ cấm & từ thay thế](#7-từ-cấm--từ-thay-thế)
8. [Thời điểm & hành vi thông báo](#8-thời-điểm--hành-vi-thông-báo)
9. [Đại từ & xưng hô](#9-đại-từ--xưng-hô)
10. [Chọn kênh thông báo](#10-chọn-kênh-thông-báo)
11. [Động từ chuẩn song ngữ](#11-động-từ-chuẩn-song-ngữ)
12. [Copy cho trợ năng](#12-copy-cho-trợ-năng)
13. [Nguồn tham khảo](#13-nguồn-tham-khảo)

---

## 1. Purpose Gate

Mỗi chuỗi phải giúp người dùng **quyết định** hoặc **hành động**. Người dùng quét màn hình chứ không đọc — họ chỉ đọc khoảng 20–28% chữ trên trang (NN/g). Phần chữ không giúp họ chọn hoặc làm là chi phí nhận thức thuần túy, và còn làm chìm phần chữ quan trọng.

Trước khi thêm bất kỳ chuỗi nào, trả lời đủ 3 câu hỏi:

1. **Mục đích:** Chuỗi giúp người dùng làm hoặc quyết định điều gì mà giao diện chưa tự nói lên? Mục đích chuẩn của copy là một trong: mời gọi, hướng dẫn, cho phép, khuyến khích, ngăn cản, từ chối, xin lỗi (Podmajersky); hoặc nói theo NN/g: inform, influence, interact.
2. **Trùng lặp:** Thông tin này đã nằm ở một element khác trên màn hình chưa?
3. **Phương án ít chữ hơn:** Có cách nào giao diện tự giải thích được mà không cần thêm chữ không (xem [Bậc thang zero-copy](#3-bậc-thang-zero-copy))?

Quy tắc áp dụng:

- Chỉ viết khi (1) có mục đích thật, (2) chưa có ai nói, và (3) không còn phương án rẻ hơn.
- Mỗi chuỗi một mục đích chính duy nhất; chuỗi gánh hai mục đích thì tách thành hai chuỗi hoặc cắt bớt cho còn một.
- Chuỗi không qua gate thì **không tồn tại** — kể cả khi màn hình "trông trống". Màn hình dày lên dễ dàng hơn là mỏng đi, nên mặc định là viết ít, giải thích thêm là ngoại lệ phải chính đáng.

**Ví dụ đối chiếu:**

- Viết: `Xóa dự án sẽ xóa vĩnh viễn 12 tệp và 34 bình luận.` — giúp quyết định xóa hay không (nêu hậu quả + phạm vi).
- Không viết: `Quản lý cài đặt thanh toán của bạn tại đây.` — chỉ lặp lại tiêu đề "Cài đặt thanh toán" và chỉ dẫn vị trí hiển nhiên, không giúp quyết định nào.

---

## 2. Một thông tin — một vị trí

Mỗi thông tin chỉ xuất hiện ở **đúng một element** trên màn hình. Trùng lặp phình màn hình, làm chậm người đọc và nhân đôi chi phí dịch thuật khi bản địa hóa. Kiểm tra các cặp dễ trùng dưới đây trước khi coi bộ copy là hoàn tất:

| Cặp element | Quy tắc | Xử lý khi trùng |
| :--- | :--- | :--- |
| Tiêu đề ↔ Subtitle | Subtitle chỉ tồn tại khi có thông tin thật mà tiêu đề chưa nói (chu kỳ gia hạn, phạm vi áp dụng) | `[Xóa bỏ]` subtitle |
| Tiêu đề hộp thoại ↔ Mô tả | Mô tả nêu hậu quả và phạm vi ảnh hưởng; không diễn giải lại hành động đã có trong tiêu đề | Cắt phần lặp, giữ phần hậu quả |
| CTA ↔ Mô tả empty state | Mô tả nêu lý do hoặc giá trị bắt đầu; không diễn giải lại CTA | Cắt phần diễn giải CTA |
| Label ↔ Helper text | Helper chỉ khi có ràng buộc thật (định dạng, quyền riêng tư, hệ quả) | `[Xóa bỏ]` helper |
| Label ↔ Placeholder | Placeholder là mẫu giá trị hợp lệ; không diễn giải label | Đổi placeholder thành ví dụ định dạng |
| Tooltip ↔ Nhãn có chữ | Tooltip chỉ bổ sung nội dung không thấy được từ màn hình (phím tắt, hệ quả, vì sao) | Gỡ tooltip |
| Nút ↔ Tiêu đề hộp thoại | Nút trả lời trực tiếp câu hỏi của tiêu đề (call and response), không lặp nguyên văn | Viết lại nút theo hành động đích danh |

---

## 3. Bậc thang zero-copy

Chữ là phương án đắt nhất. Trước khi viết bất kỳ thông báo nào, đi từ nấc thấp nhất của bậc thang — chỉ lên nấc cao hơn khi nấc dưới không xử lý được:

1. **Giao diện tự giải thích:** state rõ ràng, đối tượng đích danh, điều khiển đặt đúng ngữ cảnh.
2. **Thao tác chạy luôn kèm `Hoàn tác`:** cho mọi hành động dễ đảo ngược; không chặn bằng hộp thoại xác nhận.
3. **Giá trị mặc định / ràng buộc đầu vào:** chặn lỗi từ nguồn (giới hạn min/max, chọn từ danh sách thay vì gõ tự do, validate định dạng ngay tại ô nhập).
4. **Khóa điều khiển kèm lý do ngắn:** nút `disabled` + tooltip/gợi ý 1 cụm từ tại chỗ, thay vì báo lỗi sau khi submit.
5. **Inline một câu tại điểm lỗi:** thông báo ngay dưới trường hoặc cạnh điều khiển.
6. **Message đầy đủ (banner / hộp thoại):** chỉ khi các nấc trên không còn khả thi.

Các mẫu zero-copy chuẩn:

- **Tự sửa rồi báo:** Nếu hệ thống tự khôi phục được, sửa xong mới báo `Đã tự khôi phục bản nháp.` — đừng báo lỗi cho chuyện người dùng không cần biết và không thể hành động (Microsoft).
- **Ẩn nửa sau của trạng thái:** Mô tả trạng thái BẬT của một tùy chọn; người dùng tự suy trạng thái TẮT (Apple) — không viết cả hai chiều.
- **Tần suất làm phẳng sắc thái:** Chuỗi xuất hiện càng thường xuyên càng phải ngắn và càng bớt sắc thái "vui"; câu dí dỏm gặp lần thứ mười thì thành khó chịu (Atlassian).

---

## 4. Khi nào giải thích — khi nào im lặng

- **Giải thích khi:** người dùng phải ra quyết định quan trọng; hành động khó hoặc bất khả đảo ngược; trạng thái bất ngờ (lỗi, mất dữ liệu); khái niệm xuất hiện lần đầu trong sản phẩm.
- **Im lặng khi:** điều hiển nhiên từ màn hình; thao tác lặp hằng ngày; thông tin người dùng vừa tự nhập xong; chuỗi chỉ để "cho đủ" — lời mọi thứ không cần thiết (Shopify: words aren't always necessary; Atlassian: chỉ nói điều người dùng cần biết tại thời điểm đó, không hơn).
- **Progressive disclosure tối đa 2 tầng** (NN/g): thiết kế vượt 2 tầng lộ thông tin thường giảm khả dụng. Cái người dùng cần thường xuyên phải lộ sẵn; nút `Hiển thị chi tiết` / `Show details` chỉ dùng khi **thật sự** có chi tiết thêm — không dùng để nhắc lại thông tin đã có (Microsoft).
- **Không giấu hậu quả bất khả đảo ngược** sau một tầng disclosure (Material): người dùng cần thấy hệ quả trước khi quyết định, nên hậu quả phải lộ ngay tại điểm hành động.
- **Lỗi phải hiếm:** thông báo lỗi xuất hiện thường xuyên là dấu hiệu design kém (Microsoft). Ưu tiên sửa luồng, thêm ràng buộc hoặc giá trị mặc định thay vì viết đẹp một thông báo lỗi sẽ lặp lại mãi.

---

## 5. Ngân sách độ dài

Ngân sách dưới đây là ngưỡng tham chiếu để rút gọn; vượt ngưỡng thì rút chính copy trước, không dựa vào `truncate` của CSS để giấu chữ.

| Thành phần | Ngân sách | Nguồn |
| :--- | :--- | :--- |
| Câu | ≤ 25 từ; ý chính đặt đầu câu | GOV.UK, Microsoft |
| Nút / CTA | 2–4 từ; tiếng Việt ≤ 20 ký tự (tab hẹp ≤ 12) | NN/g |
| Toast / snackbar | 1 dòng (~50 ký tự tiếng Việt); tối đa 2 dòng trên mobile và chỉ 1 nút hành động | Material |
| Tooltip | ≤ 2 câu ngắn | — |
| Empty state | Tiêu đề ≤ 50 ký tự; mô tả 1–2 câu | Atlassian |
| Body hộp thoại xác nhận | 1–2 câu | — |
| Thông báo phụ trợ của lỗi (supplemental instruction) | ≤ 3 câu | Microsoft |
| Alt text | ≤ 125 ký tự | Material |

Kỹ thuật rút gọn: bỏ từ bổ trợ rỗng (*rất, hoàn toàn, thực sự…*) (plainlanguage.gov); thay cụm dài bằng cụm ngắn (*để có thể* → *để*, *tại thời điểm hiện tại* → *hiện tại*); tiếng Việt khử danh hóa và động từ phụ rỗng theo [locale-and-code-rules.md](./locale-and-code-rules.md).

---

## 6. Ma trận dấu câu

| Element | Dấu chấm cuối | Ghi chú |
| :--- | :--- | :--- |
| Nút, label, tab, badge, tiêu đề, tên menu | Không | Atlassian, Windows |
| Tooltip, mô tả trường | Không khi là cụm từ; có khi là câu đầy đủ | — |
| Toast, thông báo lỗi, body, help text | Có khi là câu đầy đủ | — |

Quy tắc bổ sung:

- **Dấu `!`:** cấm trong thông báo lỗi; tối đa 1 mỗi màn hình và chỉ trong thông báo tích cực (Carbon, Atlassian, Windows). Chữ IN HOA toàn bộ tương đương với hét lên, không dùng cho câu chữ lỗi.
- **"Please" / "vui lòng":** mặc định bỏ. Chỉ giữ khi người dùng thật sự bất tiện hoặc hệ thống gây phiền toái (Windows, GOV.UK). Tương tự, "sorry" / "xin lỗi" chỉ khi có thiệt hại thật (mất dữ liệu, mất quyền truy cập), không dùng cho thời gian chờ thường nhật.
- **Typography riêng từng ngôn ngữ:** áp theo [locale-and-code-rules.md](./locale-and-code-rules.md) (tiếng Việt: ngoặc cong, `…`, không em-dash; tiếng Anh: contraction tự nhiên, Oxford comma nhất quán).

---

## 7. Từ cấm & từ thay thế

**Tiếng Anh** (Microsoft):

| Cấm | Thay bằng |
| :--- | :--- |
| error, failure | problem — hoặc mô tả trực tiếp hiện tượng |
| failed to | unable to / couldn't |
| illegal, invalid, bad | incorrect |
| abort, kill, terminate | stop |
| catastrophic, fatal | serious |

Kèm theo: không để lộ jargon lập trình, stack trace hay payload JSON thô lên giao diện (Shopify); các thán từ *Oops!, Uh-oh!* nghe thiếu chân thành trong ngữ cảnh lỗi (Apple); hài hước cấm dùng trên đường lỗi vì sẽ cũ rất nhanh khi người dùng gặp lại (NN/g).

**Tiếng Việt** — các mẫu câu cần thay thế:

| Mẫu cấm | Thay bằng |
| :--- | :--- |
| `Lỗi hệ thống! Thao tác thất bại.` | Mô tả hiện tượng + hướng xử lý: `Không lưu được thay đổi lúc này. Thử lại hoặc liên hệ hỗ trợ.` |
| `Dữ liệu không hợp lệ` | Nêu điều kiện còn thiếu: `Email cần đúng định dạng name@congty.vn.` |
| `Bạn đã nhập sai mật khẩu` | Khách quan, không đổ lỗi: `Mật khẩu không đúng. Kiểm tra rồi thử lại.` |
| `Đã xảy ra lỗi không xác định` | Nêu tác động + lối thoát khả thi, không bịa nguyên nhân |

Mã lỗi nội bộ chỉ xuất hiện dạng phụ trợ ở cuối câu `(Mã lỗi: {error_code})` hoặc sau nút `Hiển thị chi tiết`, luôn kèm câu giải thích bằng ngôn ngữ người — không thay thế câu giải thích chính.

### 7.1. Token kỹ thuật & artifact dev cần chặn

Quét từng chuỗi trước khi trả kết quả; gặp các mẫu dưới đây thì thay bằng ngôn ngữ người dùng hoặc chuyển vào phần phụ trợ:

| Nhóm | Mẫu cần chặn | Cách xử lý |
| :--- | :--- | :--- |
| Giá trị rỗng/lỗi lập trình | `undefined`, `null`, `NaN`, `[object Object]`, `TypeError`, `ReferenceError`, `ERR_*`, stack trace | Thay bằng hiện tượng + lối thoát; không bao giờ render giá trị thô |
| Dữ liệu thô | payload JSON, object/array stringify, `key=value` nội bộ, URL API, endpoint | Chỉ giữ khi người dùng cần sao chép để hỗ trợ; đặt dạng phụ trợ |
| Ghi chú dev/QA | `TODO`, `FIXME`, console log, nhãn debug, ghi chú ticket, mã feature flag, tên môi trường (`staging`, `prod`), codename nội bộ, build hash | Xóa khỏi chuỗi hiển thị; nếu là comment kỹ thuật trong code thì giữ nguyên và ghi vào đề xuất |
| Phiên bản nội bộ | `v2.4`, `build 1234`, `Updated in…`, changelog ngắn | Xóa khỏi UI; lịch sử thay đổi thuộc trang release note |
| Hạ tầng | `localhost`, `127.0.0.1`, tên server, tên service, tên bảng DB, tên queue/worker | Không đưa lên UI; mô tả kết quả người dùng thấy |

### 7.2. Phép thử cơ chế: kết quả, không phải cơ chế

Người dùng chỉ hành động được dựa trên thứ họ thấy và làm được. Câu mô tả hệ thống vận hành bên trong không giúp họ quyết định, lại dễ lỗi thời khi kiến trúc đổi. Trước khi giữ một câu, hỏi: *"Câu này nói người dùng thấy gì hoặc làm được gì?"* Nếu câu trả lời chỉ là "hệ thống làm gì bên trong" thì cắt hoặc viết lại thành kết quả.

- **Bỏ mô tả cơ chế:** *"Hệ thống sẽ đồng bộ lại khi bạn đăng nhập"*, *"Tệp được xử lý qua hàng đợi trong 5 phút"*, *"Dữ liệu được lưu trong bảng tạm"*, *"Đang gọi API…"*, *"Đang chạy migration…"*.
- **Viết thành kết quả/hành động:** *"Đăng nhập lại để đồng bộ thay đổi."*, *"Quay lại sau vài phút để tải tệp."*, *"Đang lưu thay đổi…"*.
- **Ngoại lệ:** giải thích ngắn nguyên nhân người dùng quan sát được (*"do mất kết nối mạng"*) hoặc chính sách họ cần biết để quyết định (*"Tệp tự xóa sau 30 ngày"*) — vẫn viết dưới dạng hệ quả với người dùng, không phải kiến trúc.
- **Loading:** dùng động từ người dùng (`Đang lưu…`, `Đang xuất báo cáo…`), không dùng tên bước kỹ thuật.

### 7.3. Ranh giới thuật ngữ: thuật ngữ miền hay tên implementation

Không phải mọi từ kỹ thuật đều là leak. Phép thử: *"Người dùng có cần biết từ này để hoàn thành việc hoặc hiểu trạng thái không?"*

- **Giữ thuật ngữ miền người dùng cần:** với sản phẩm dev-tool, `API`, `webhook`, `SSO`, `2FA`, `CSV`, `token`, `workspace` là từ người dùng phải đọc để làm việc. Giữ nguyên và định nghĩa ngắn ở lần xuất hiện đầu nếu là khái niệm mới.
- **Bỏ tên implementation:** tên service, lớp, bảng, hàng đợi, worker, cache, shard, migration, endpoint nội bộ — người dùng không hành động được dựa trên chúng.
- **Không dịch nửa vời:** nếu thuật ngữ miền đã quen, giữ nhất quán một dạng (không lúc `API key`, lúc `khóa API`, lúc `mã truy cập`); nếu bản địa hóa, dịch nhất quán toàn sản phẩm và ghi vào `ui-glossary.json`.

---

## 8. Thời điểm & hành vi thông báo

- **Thời điểm validate:** chỉ báo lỗi nhập liệu sau khi người dùng đã có ý định hoàn tất (rời trường sau khi đã gõ, hoặc khi submit). Bắt lỗi khi người dùng chưa kịp nhập gì là "chấm điểm bài thi trước khi học sinh làm bài" (NN/g) — pattern thù địch, cấm dùng.
- **Giữ nguyên input khi báo lỗi:** người dùng sửa tiếp trên dữ liệu của họ, không gõ lại từ đầu (Windows, NN/g). Ngoại lệ: trường mật khẩu.
- **Thì của động từ:**
  - Trạng thái đang chạy → hiện tại: `Đang xử lý…`, `Message sent` (Material). Cấm tương lai mơ hồ: `Thông báo của bạn sẽ được gửi`.
  - Việc đã xong ở tiêu đề → quá khứ ngắn: `Đã tải lên`, `Upload failed` (Atlassian).
  - Nhãn nút phản ánh trạng thái **sau khi bấm**: video đang phát hiện `Tạm dừng`, không `Pause` kiểu mô tả hiện trạng (NN/g).
- **Lệnh mở hộp thoại cần nhập thêm** kết thúc bằng `…` (`Xuất báo cáo…`) (NN/g).

- **Một thông báo một nguyên nhân:** nhiều nguyên nhân có thể xảy ra thì tách thành nhiều thông báo, mỗi cái một điều kiện (Microsoft).

---

## 9. Đại từ & xưng hô

- **Tiếng Anh:** gọi người dùng là "you". Dùng "we" chỉ khi chủ thể rõ ràng và cần nhận trách nhiệm; trong thông báo lỗi, "We're having trouble loading…" mơ hồ — ai đang gặp rắc rối là ai? → nêu hiện tượng trực tiếp: `Couldn't load content.` (Apple).
- **Giảm sở hữu:** khi nhãn đứng một mình vẫn rõ nghĩa thì bỏ "your": `Favorites`, không `Your Favorites` (Apple).
- **Tiếng Việt:** một kiểu xưng hô toàn sản phẩm (`bạn` hoặc `quý khách`), không trộn trong cùng màn hình; lược đại từ ngôi hai khi câu mệnh lệnh đã tự nhiên. Chi tiết theo [locale-and-code-rules.md](./locale-and-code-rules.md).

---

## 10. Chọn kênh thông báo

Chọn kênh theo mức chặn dòng làm việc của người dùng, không theo thói quen viết:

| Tình huống | Kênh |
| :--- | :--- |
| Quyết định quan trọng, thiệt hại lớn, bất khả đảo ngược | Hộp thoại (modal), nút mặc định là lựa chọn an toàn nhất |
| Lỗi nhập liệu | Inline ngay dưới trường |
| Trạng thái hệ thống ảnh hưởng màn hình hiện tại | Banner inline |
| Xác nhận thao tác tức thì, có thể bỏ lỡ | Toast + 1 hành động phụ (`Hoàn tác`) |
| Vấn đề có thể bỏ qua, không cần hành động ngay | Thông báo thụ động (passive notification) — không bật modal (Windows) |

Toast tự tắt nên không chứa lỗi cần đọc kỹ hay yêu cầu điền thông tin.

---

## 11. Động từ chuẩn song ngữ

Một hành vi một động từ, thống nhất toàn sản phẩm. Cặp chuẩn tiếng Anh (Carbon, NN/g):

| Chuẩn | Thay cho | Ghi chú |
| :--- | :--- | :--- |
| `Log in` | Sign in | Cặp `Log in` / `Sign up` phân biệt rõ hai chiều |
| `Sign up` | Register | — |
| `Back` | Previous | — |
| `Start` | Launch | — |
| `Run` | Execute | — |
| `Apply` | Save | Apply = lưu nhưng không đóng hộp thoại |
| `Move to trash` | Delete | Khi còn có thể khôi phục |
| `Add` / `Create` | — | Add = gắn đối tượng có sẵn; Create = tạo mới từ đầu |

Tiếng Việt: đối chiếu `ui-glossary.json` của project trước; khi chưa có glossary, dùng cặp mặc định `Đăng nhập` / `Đăng ký` / `Quay lại` / `Bắt đầu` / `Chạy` / `Lưu` / `Chuyển vào thùng rác`, và không trộn đồng nghĩa cho cùng một hành vi (`Xóa` không đổi thành `Gỡ bỏ` giữa các màn hình) vì người dùng sẽ tưởng đó là hai hành động khác nhau.

---

## 12. Copy cho trợ năng

- **Lỗi nhập liệu phải có chữ** (WCAG 3.3.1): màu, icon hay viền đỏ một mình không đủ — thông báo lỗi phải được mô tả bằng văn bản.
- **Gợi ý cách sửa khi biết** (WCAG 3.3.3): liệt kê giá trị hợp lệ hoặc nêu điều kiện (`Chọn một trong: January, February…`, `Bạn có ý là “{giá_trị}”?`). Một câu viết tốt thường thỏa cả hai tiêu chí trên.
- **Link text tự đứng được** (WCAG 2.4.4): trình đọc màn hình cho người dùng nhảy qua danh sách liên kết, nên mỗi nhãn phải tự mang nghĩa khi tách khỏi câu; cùng một đích đến dùng cùng một nhãn. Tránh `Bấm vào đây` / `Click here`.
- **Mức đọc hiểu:** nhắm trình độ trung học cơ sở trở xuống (NN/g yêu cầu Flesch-Kincaid lớp 7–8 hoặc thấp hơn cho thông báo lỗi; GOV.UK viết cho trình độ đọc tuổi 9). Tiếng Việt: câu ngắn, từ phổ thông, ưu tiên từ thuần Việt thay từ Hán Việt khó khi cả hai cùng nghĩa.
- **Cấu trúc trợ năng:** icon-only button bắt buộc `aria-label` dạng `[Động từ + Đối tượng]`; ảnh trang trí `alt=""`; alt ảnh nội dung mô tả thẳng nội dung, không mở đầu `Hình ảnh của…` / `Image of…` (công thức chi tiết: [component-patterns.md](./component-patterns.md), mục Trợ năng).

---

## 13. Nguồn tham khảo

Các quy tắc trong tài liệu này được đối chiếu và hợp nhất từ các chuẩn công khai sau:

- Microsoft Windows UX Guide (error messages) và Microsoft Writing Style Guide
- Nielsen Norman Group: UI Copy, The 3 I's of Microcopy, Error Message Guidelines, Error-Message Scoring Rubric, Progressive Disclosure, Four Dimensions of Tone
- Apple Human Interface Guidelines — Writing
- Google Material Design: communication guidance codelab, Material 2 Writing
- GOV.UK Content Design và A-to-Z style guide
- Atlassian Design System — Content guidelines
- IBM Carbon Design System — Content guidelines
- Shopify — Voice and tone (shopify.dev)
- plainlanguage.gov
- WCAG 2.2: 3.3.1 Error Identification, 3.3.3 Error Suggestion, 2.4.4 Link Purpose, 3.1.5 Reading Level
- Torrey Podmajersky, *Strategic Writing for UX*; Kinneret Yifrah, *Microcopy: The Complete Guide*
