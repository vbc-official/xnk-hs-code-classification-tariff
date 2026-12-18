#!/usr/bin/env python3
"""Python runner and input validator for xnk-hs-code-classification-tariff."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
