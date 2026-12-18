#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="108"
SKILL_SLUG="ctr-exclusive-distribution-agency"
REPO_URL="https://github.com/vbc-official/ctr-exclusive-distribution-agency.git"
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
  printf '  - %s: %s\n' "Nhà cung cấp & Đại lý/NPP" "Thông tin pháp nhân, mô hình hợp tác (Mua đứt bán đoạn hay Đại lý hưởng hoa hồng)."
  printf '  - %s: %s\n' "Phạm vi độc quyền" "Khu vực địa lý (tỉnh/thành/miền), kênh phân phối (GT/MT/TMĐT), danh mục SKU độc quyền."
  printf '  - %s: %s\n' "Cam kết doanh số (Target)" "Doanh số tối thiểu theo tháng/quý/năm để duy trì quyền độc quyền."
  printf '  - %s: %s\n' "Chính sách chiết khấu & Thưởng" "Bảng giá bán buôn, tỷ lệ chiết khấu thương mại, thưởng đạt KPI (Rebate), hỗ trợ marketing."
  printf '  - %s: %s\n' "Quy tắc chống lấn vùng & Chấm dứt" "Chế tài khi bán sai khu vực, xử lý hàng tồn kho khi chấm dứt hợp đồng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng Đại lý hoặc Nhà phân phối độc quyền phân tách đúng bản chất pháp lý."
  printf '%s\n' "2. [ ] Phụ lục Phạm vi khu vực, Danh mục sản phẩm và Chỉ tiêu doanh số (KPI)."
  printf '%s\n' "3. [ ] Điều khoản chống bán lấn vùng, bảo vệ thương hiệu và điều kiện duy trì độc quyền."
  printf '%s\n' "4. [ ] Cơ chế xử lý công nợ và hàng tồn kho khi chấm dứt hợp đồng."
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
