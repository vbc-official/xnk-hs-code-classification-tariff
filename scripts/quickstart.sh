#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="251"
SKILL_SLUG="xnk-hs-code-classification-tariff"
REPO_URL="https://github.com/vbc-official/xnk-hs-code-classification-tariff.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Tên thương mại & tên kỹ thuật" "Tên gọi tiếng Anh/tiếng Việt, model, công dụng chính của sản phẩm."
  printf '  - %s: %s\n' "Thành phần & cấu tạo" "Tỷ lệ phần trăm nguyên vật liệu (nhựa, kim loại, dệt may, hóa chất...) hoặc sơ đồ nguyên lý hoạt động."
  printf '  - %s: %s\n' "Tài liệu kỹ thuật (Catalogue/MSDS)" "Thông số kỹ thuật, công suất, kích thước, trạng thái vật lý (lỏng, bột, nguyên chiếc hay CKD)."
  printf '  - %s: %s\n' "Thị trường xuất xứ & đích đến" "Nước xuất khẩu/nhập khẩu để xác định hiệp định FTA áp dụng và loại C/O tương ứng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Phiếu phân tích mã HS Code 8 số kèm lập luận chi tiết theo từng quy tắc GRI."
  printf '%s\n' "2. [ ] Bảng tổng hợp thuế suất (MFN, các FTA liên quan, VAT, thuế khác) cho mã HS đề xuất."
  printf '%s\n' "3. [ ] Danh mục yêu cầu kiểm tra chuyên ngành và giấy phép đi kèm mã HS."
  printf '%s\n' "4. [ ] Bộ hồ sơ kỹ thuật (Catalogue, MSDS, hình ảnh) lưu trữ phục vụ giải trình hải quan."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
