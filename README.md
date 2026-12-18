# Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-hs-code-classification-tariff` | **Giấy phép:** MIT

Áp dụng 6 quy tắc tổng quát phân loại hàng hóa (GRI) để xác định mã HS Code 8 số chính xác, tra cứu biểu thuế MFN, thuế ưu đãi đặc biệt FTA và chính sách quản lý chuyên ngành.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi doanh nghiệp chuẩn bị nhập khẩu hoặc xuất khẩu mặt hàng mới chưa từng khai báo hải quan.
- Khi cần so sánh thuế suất nhập khẩu MFN với thuế suất ưu đãi đặc biệt theo các FTA (EVFTA, CPTPP, ATIGA, ACFTA, VKFTA, RCEP).
- Khi có tranh chấp hoặc nghi ngờ áp sai mã HS Code dẫn đến nguy cơ ấn định thuế và phạt chậm nộp.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-hs-code-classification-tariff` để thực hiện: Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Hệ thống hài hòa mô tả và mã hóa hàng hóa (HS) của Tổ chức Hải quan Thế giới (WCO) và Chú giải chi tiết HS.
- Thông tư 31/2022/TT-BTC về Danh mục hàng hóa xuất khẩu, nhập khẩu Việt Nam (8 chữ số).
- Nghị định 26/2023/NĐ-CP về Biểu thuế xuất khẩu, Biểu thuế nhập khẩu ưu đãi và các Nghị định biểu thuế FTA hiện hành.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tên thương mại & tên kỹ thuật** | Tên gọi tiếng Anh/tiếng Việt, model, công dụng chính của sản phẩm. |
| **Thành phần & cấu tạo** | Tỷ lệ phần trăm nguyên vật liệu (nhựa, kim loại, dệt may, hóa chất...) hoặc sơ đồ nguyên lý hoạt động. |
| **Tài liệu kỹ thuật (Catalogue/MSDS)** | Thông số kỹ thuật, công suất, kích thước, trạng thái vật lý (lỏng, bột, nguyên chiếc hay CKD). |
| **Thị trường xuất xứ & đích đến** | Nước xuất khẩu/nhập khẩu để xác định hiệp định FTA áp dụng và loại C/O tương ứng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Tên thương mại & tên kỹ thuật": "<Tên gọi tiếng Anh/tiếng Việt, model, công dụng c>",
  "Thành phần & cấu tạo": "<Tỷ lệ phần trăm nguyên vật liệu (nhựa, kim loại,>",
  "Tài liệu kỹ thuật (Catalogue/MSDS)": "<Thông số kỹ thuật, công suất, kích thước, trạng >",
  "Thị trường xuất xứ & đích đến": "<Nước xuất khẩu/nhập khẩu để xác định hiệp định F>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thu thập đặc tính kỹ thuật hàng hóa
  - Đọc kỹ catalogue, bảng thành phần hoặc MSDS để xác định bản chất vật liệu, chức năng cốt lõi và mức độ gia công.
  - Phân tách rõ hàng hóa là nguyên chiếc, bộ phận rời, hay bộ sản phẩm đóng gói bán lẻ.

### Bước 2: Áp dụng 6 quy tắc tổng quát GRI (General Rules for Interpretation)
  - Kiểm tra Quy tắc 1 (chú giải Phần, Chương và nội dung nhóm hàng) trước khi xét đến các quy tắc tiếp theo.
  - Nếu là hàng hỗn hợp, đa chức năng hoặc chưa hoàn chỉnh, áp dụng tuần tự Quy tắc 2, 3 (đặc trưng cơ bản), 4, 5 (bao bì) và 6 (phân nhóm 6-8 số).

### Bước 3: Đối chiếu Chú giải chi tiết HS và tiền lệ phân loại
  - Đọc Chú giải chi tiết của Chương/Nhóm dự kiến để loại trừ các trường hợp bị loại khỏi nhóm.
  - Tra cứu các Thông báo kết quả phân tích phân loại của Tổng cục Hải quan hoặc đề xuất xin Xác định trước mã số (Pre-ruling) nếu mặt hàng phức tạp.

### Bước 4: Tra cứu Biểu thuế và Chính sách mặt hàng
  - Xác định thuế suất NK thông thường, MFN, thuế suất FTA tương ứng với C/O dự kiến, thuế VAT (8% hoặc 10%), thuế TTĐB/BVMT (nếu có).
  - Kiểm tra mã HS có thuộc diện cấm XNK, giấy phép nhập khẩu, kiểm tra chất lượng, công bố hợp quy hay kiểm dịch hay không.

### Bước 5: Tổng hợp phương án mã HS và lập hồ sơ bảo vệ
  - Lập bảng so sánh 2-3 phương án mã HS gần nhất (nếu có vùng xám) kèm luận cứ kỹ thuật cho mã tối ưu.
  - Lưu trữ bộ tài liệu chứng minh mã HS để phục vụ thông quan và kiểm tra sau thông quan.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Luôn tuân thủ thứ tự GRI 1 -> 2 -> 3 -> 4 -> 5 -> 6; không nhảy cóc sang Quy tắc 3 khi Quy tắc 1 và Chú giải Chương đã định danh rõ.
- Thuế NK phải nộp = Trị giá tính thuế x Thuế suất NK (theo mã HS và C/O hợp lệ).
- Thuế GTGT (VAT) hàng NK = (Trị giá tính thuế + Thuế NK + Thuế TTĐB + Thuế BVMT) x Thuế suất VAT.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ dịch tên thương mại tiếng Anh sang tiếng Việt rồi tìm từ khóa trên Google mà bỏ qua Chú giải Phần/Chương.
- [!] Chọn mã HS có thuế suất thấp nhất (ví dụ 0%) thay vì mã đúng bản chất kỹ thuật, dẫn đến bị bác bỏ và truy thu thuế + phạt 20%.
- [!] Quên kiểm tra chính sách quản lý chuyên ngành (kiểm tra hiệu suất năng lượng, hợp quy CR, kiểm dịch) gắn theo mã HS 8 số.

### Checklist đầu ra bắt buộc
- [ ] Phiếu phân tích mã HS Code 8 số kèm lập luận chi tiết theo từng quy tắc GRI.
- [ ] Bảng tổng hợp thuế suất (MFN, các FTA liên quan, VAT, thuế khác) cho mã HS đề xuất.
- [ ] Danh mục yêu cầu kiểm tra chuyên ngành và giấy phép đi kèm mã HS.
- [ ] Bộ hồ sơ kỹ thuật (Catalogue, MSDS, hình ảnh) lưu trữ phục vụ giải trình hải quan.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-hs-code-classification-tariff.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-hs-code-classification-tariff` (Windows) hoặc `~/.gemini/config/plugins/xnk-hs-code-classification-tariff` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-hs-code-classification-tariff/` vào `.agents/skills/xnk-hs-code-classification-tariff` hoặc `.claude/skills/xnk-hs-code-classification-tariff`.

### Cấu trúc tệp trong Repository
```text
xnk-hs-code-classification-tariff/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-hs-code-classification-tariff/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
