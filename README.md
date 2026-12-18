# Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-exclusive-distribution-agency` | **Giấy phép:** MIT

Soạn thảo Hợp đồng đại lý thương mại hoặc Hợp đồng nhà phân phối độc quyền theo khu vực địa lý/kênh bán hàng, kiểm soát chỉ tiêu doanh số (KPI), chống bán phá giá, chống bán lấn vùng và tuân thủ Luật Cạnh tranh.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhà sản xuất hoặc nhà nhập khẩu bổ nhiệm Nhà phân phối (mua đứt bán đoạn) hoặc Đại lý (bán hưởng hoa hồng) tại một tỉnh/khu vực.
- Cần cấp quyền phân phối độc quyền có điều kiện (gắn với cam kết doanh số tối thiểu hàng quý/năm).
- Cần kiểm soát chính sách giá bán, ngăn chặn bán lấn vùng (Cross-border/Cross-region) hoặc bán phá giá trên sàn TMĐT.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-exclusive-distribution-agency` để thực hiện: Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại 36/2005/QH11 (Mục 5 Chương II: Đại lý thương mại, Điều 166-177).
- Luật Cạnh tranh 23/2018/QH14 (lưu ý tránh thỏa thuận ấn định giá bán lại mang tính hạn chế cạnh tranh trái luật).
- Bộ luật Dân sự 2015 và Luật Sở hữu trí tuệ (quyền sử dụng nhãn hiệu khi phân phối).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Nhà cung cấp & Đại lý/NPP** | Thông tin pháp nhân, mô hình hợp tác (Mua đứt bán đoạn hay Đại lý hưởng hoa hồng). |
| **Phạm vi độc quyền** | Khu vực địa lý (tỉnh/thành/miền), kênh phân phối (GT/MT/TMĐT), danh mục SKU độc quyền. |
| **Cam kết doanh số (Target)** | Doanh số tối thiểu theo tháng/quý/năm để duy trì quyền độc quyền. |
| **Chính sách chiết khấu & Thưởng** | Bảng giá bán buôn, tỷ lệ chiết khấu thương mại, thưởng đạt KPI (Rebate), hỗ trợ marketing. |
| **Quy tắc chống lấn vùng & Chấm dứt** | Chế tài khi bán sai khu vực, xử lý hàng tồn kho khi chấm dứt hợp đồng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nhà cung cấp & Đại lý/NPP": "<Thông tin pháp nhân, mô hình hợp tác (Mua đứt bá>",
  "Phạm vi độc quyền": "<Khu vực địa lý (tỉnh/thành/miền), kênh phân phối>",
  "Cam kết doanh số (Target)": "<Doanh số tối thiểu theo tháng/quý/năm để duy trì>",
  "Chính sách chiết khấu & Thưởng": "<Bảng giá bán buôn, tỷ lệ chiết khấu thương mại, >",
  "Quy tắc chống lấn vùng & Chấm dứt": "<Chế tài khi bán sai khu vực, xử lý hàng tồn kho >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân biệt bản chất pháp lý: Nhà phân phối vs Đại lý thương mại
  - Nhà phân phối (Distributor): Mua hàng từ Nhà cung cấp và tự bán cho khách hàng, tự chịu rủi ro hàng tồn và công nợ (quyền sở hữu hàng đã chuyển).
  - Đại lý thương mại (Agent): Nhận hàng từ Bên giao đại lý, bán đúng giá/quy định và hưởng thù lao hoa hồng (quyền sở hữu hàng vẫn thuộc Bên giao đại lý).

### Bước 2: Thiết lập điều kiện Độc quyền gắn với KPI doanh số
  - Xác định rõ phạm vi độc quyền (tỉnh/khu vực/kênh) và các trường hợp ngoại lệ (ví dụ: khách hàng Key Account toàn quốc do Nhà cung cấp trực tiếp phục vụ).
  - Cài đặt cơ chế 'Mất quyền độc quyền': Nếu NPP không đạt >= 80% chỉ tiêu doanh số trong 02 quý liên tiếp, Nhà cung cấp có quyền thu hồi quyền độc quyền hoặc bổ nhiệm thêm NPP khác.

### Bước 3: Kiểm soát Giá bán lẻ đề xuất (MSRP) và Chống bán lấn vùng
  - Sử dụng thuật ngữ 'Giá bán lẻ đề xuất (MSRP)' và chính sách trần chiết khấu/khuyến mãi phù hợp Luật Cạnh tranh 2018 thay vì ép giá cứng nhắc.
  - Quy định mã định danh/số lô trên bao bì để truy vết hàng bán lấn vùng và áp dụng chế tài cắt thưởng, giảm chiết khấu hoặc chấm dứt hợp đồng.

### Bước 4: Quy định Chính sách công nợ, Hỗ trợ Marketing và Bảo hộ nhãn hiệu
  - Quy định hạn mức công nợ tối đa (Credit Limit) và yêu cầu bảo lãnh ngân hàng hoặc đặt cọc nếu cần.
  - Cấp quyền sử dụng nhãn hiệu, hình ảnh sản phẩm có giới hạn trong thời gian hợp đồng; nghiêm cấm NPP tự ý đăng ký tên miền hoặc nhãn hiệu của Nhà cung cấp.

### Bước 5: Thiết kế điều khoản Chấm dứt và Mua lại hàng tồn kho
  - Quy định thời gian báo trước khi chấm dứt (30-60 ngày) và nghĩa vụ bàn giao danh sách điểm bán (nếu là Đại lý).
  - Thỏa thuận rõ phương án xử lý hàng tồn kho còn hạn sử dụng (NPP được bán xả trong 60 ngày hay Nhà cung cấp mua lại với giá chiết khấu).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thưởng doanh số (Rebate) = Doanh số thực tế đạt được (đã thanh toán đủ, trừ hàng trả lại) x Tỷ lệ % thưởng theo bậc.
- Lưu ý Luật Cạnh tranh 2018: Tránh điều khoản 'cấm tuyệt đối bán dưới giá X' một cách thô cứng; thay vào đó quản lý bằng chính sách hỗ trợ marketing, cấp quyền phân phối và quy chuẩn hiển thị thương hiệu.
- Hợp đồng đại lý phải quy định rõ thời điểm chuyển giao tiền bán hàng và trách nhiệm bồi thường nếu đại lý làm mất mát hàng ký gửi.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nhầm lẫn thuật ngữ giữa 'Đại lý' và 'Nhà phân phối' dẫn đến sai bản chất hóa đơn (xuất hóa đơn bán hàng vs phiếu xuất kho hàng gửi bán đại lý) và sai trách nhiệm thuế.
- [!] Trao quyền độc quyền vĩnh viễn không gắn điều kiện doanh số tối thiểu, khiến thị trường bị đóng băng nếu NPP yếu kém.
- [!] Không có điều khoản cấm NPP tự ý đăng ký bảo hộ nhãn hiệu hoặc tên miền thương hiệu của Nhà cung cấp.

### Checklist đầu ra bắt buộc
- [ ] Hợp đồng Đại lý hoặc Nhà phân phối độc quyền phân tách đúng bản chất pháp lý.
- [ ] Phụ lục Phạm vi khu vực, Danh mục sản phẩm và Chỉ tiêu doanh số (KPI).
- [ ] Điều khoản chống bán lấn vùng, bảo vệ thương hiệu và điều kiện duy trì độc quyền.
- [ ] Cơ chế xử lý công nợ và hàng tồn kho khi chấm dứt hợp đồng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-exclusive-distribution-agency.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-exclusive-distribution-agency` (Windows) hoặc `~/.gemini/config/plugins/ctr-exclusive-distribution-agency` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-exclusive-distribution-agency/` vào `.agents/skills/ctr-exclusive-distribution-agency` hoặc `.claude/skills/ctr-exclusive-distribution-agency`.

### Cấu trúc tệp trong Repository
```text
ctr-exclusive-distribution-agency/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-exclusive-distribution-agency/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
