#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "251",
  "slug": "xnk-hs-code-classification-tariff",
  "title": "Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi",
  "description": "Áp dụng 6 quy tắc tổng quát phân loại hàng hóa (GRI) để xác định mã HS Code 8 số chính xác, tra cứu biểu thuế MFN, thuế ưu đãi đặc biệt FTA và chính sách quản lý chuyên ngành.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Tên thương mại & tên kỹ thuật",
      "detail": "Tên gọi tiếng Anh/tiếng Việt, model, công dụng chính của sản phẩm."
    },
    {
      "field": "Thành phần & cấu tạo",
      "detail": "Tỷ lệ phần trăm nguyên vật liệu (nhựa, kim loại, dệt may, hóa chất...) hoặc sơ đồ nguyên lý hoạt động."
    },
    {
      "field": "Tài liệu kỹ thuật (Catalogue/MSDS)",
      "detail": "Thông số kỹ thuật, công suất, kích thước, trạng thái vật lý (lỏng, bột, nguyên chiếc hay CKD)."
    },
    {
      "field": "Thị trường xuất xứ & đích đến",
      "detail": "Nước xuất khẩu/nhập khẩu để xác định hiệp định FTA áp dụng và loại C/O tương ứng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thu thập đặc tính kỹ thuật hàng hóa",
      "actions": [
        "Đọc kỹ catalogue, bảng thành phần hoặc MSDS để xác định bản chất vật liệu, chức năng cốt lõi và mức độ gia công.",
        "Phân tách rõ hàng hóa là nguyên chiếc, bộ phận rời, hay bộ sản phẩm đóng gói bán lẻ."
      ]
    },
    {
      "stepTitle": "Áp dụng 6 quy tắc tổng quát GRI (General Rules for Interpretation)",
      "actions": [
        "Kiểm tra Quy tắc 1 (chú giải Phần, Chương và nội dung nhóm hàng) trước khi xét đến các quy tắc tiếp theo.",
        "Nếu là hàng hỗn hợp, đa chức năng hoặc chưa hoàn chỉnh, áp dụng tuần tự Quy tắc 2, 3 (đặc trưng cơ bản), 4, 5 (bao bì) và 6 (phân nhóm 6-8 số)."
      ]
    },
    {
      "stepTitle": "Đối chiếu Chú giải chi tiết HS và tiền lệ phân loại",
      "actions": [
        "Đọc Chú giải chi tiết của Chương/Nhóm dự kiến để loại trừ các trường hợp bị loại khỏi nhóm.",
        "Tra cứu các Thông báo kết quả phân tích phân loại của Tổng cục Hải quan hoặc đề xuất xin Xác định trước mã số (Pre-ruling) nếu mặt hàng phức tạp."
      ]
    },
    {
      "stepTitle": "Tra cứu Biểu thuế và Chính sách mặt hàng",
      "actions": [
        "Xác định thuế suất NK thông thường, MFN, thuế suất FTA tương ứng với C/O dự kiến, thuế VAT (8% hoặc 10%), thuế TTĐB/BVMT (nếu có).",
        "Kiểm tra mã HS có thuộc diện cấm XNK, giấy phép nhập khẩu, kiểm tra chất lượng, công bố hợp quy hay kiểm dịch hay không."
      ]
    },
    {
      "stepTitle": "Tổng hợp phương án mã HS và lập hồ sơ bảo vệ",
      "actions": [
        "Lập bảng so sánh 2-3 phương án mã HS gần nhất (nếu có vùng xám) kèm luận cứ kỹ thuật cho mã tối ưu.",
        "Lưu trữ bộ tài liệu chứng minh mã HS để phục vụ thông quan và kiểm tra sau thông quan."
      ]
    }
  ],
  "rules": [
    "Luôn tuân thủ thứ tự GRI 1 -> 2 -> 3 -> 4 -> 5 -> 6; không nhảy cóc sang Quy tắc 3 khi Quy tắc 1 và Chú giải Chương đã định danh rõ.",
    "Thuế NK phải nộp = Trị giá tính thuế x Thuế suất NK (theo mã HS và C/O hợp lệ).",
    "Thuế GTGT (VAT) hàng NK = (Trị giá tính thuế + Thuế NK + Thuế TTĐB + Thuế BVMT) x Thuế suất VAT."
  ],
  "pitfalls": [
    "Chỉ dịch tên thương mại tiếng Anh sang tiếng Việt rồi tìm từ khóa trên Google mà bỏ qua Chú giải Phần/Chương.",
    "Chọn mã HS có thuế suất thấp nhất (ví dụ 0%) thay vì mã đúng bản chất kỹ thuật, dẫn đến bị bác bỏ và truy thu thuế + phạt 20%.",
    "Quên kiểm tra chính sách quản lý chuyên ngành (kiểm tra hiệu suất năng lượng, hợp quy CR, kiểm dịch) gắn theo mã HS 8 số."
  ],
  "checklist": [
    "Phiếu phân tích mã HS Code 8 số kèm lập luận chi tiết theo từng quy tắc GRI.",
    "Bảng tổng hợp thuế suất (MFN, các FTA liên quan, VAT, thuế khác) cho mã HS đề xuất.",
    "Danh mục yêu cầu kiểm tra chuyên ngành và giấy phép đi kèm mã HS.",
    "Bộ hồ sơ kỹ thuật (Catalogue, MSDS, hình ảnh) lưu trữ phục vụ giải trình hải quan."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
