#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="111"
SKILL_SLUG="ctr-kol-koc-booking-law2026"
REPO_URL="https://github.com/vbc-official/ctr-kol-koc-booking-law2026.git"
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
  printf '  - %s: %s\n' "Nhãn hàng/Agency & KOL/KOC" "Thông tin pháp nhân thuê, thông tin cá nhân/công ty chủ quản của KOL/KOC, MST cá nhân, các kênh MXH chính thức."
  printf '  - %s: %s\n' "Sản phẩm & Hồ sơ pháp lý" "Tên sản phẩm, giấy công bố sản phẩm/giấy xác nhận nội dung quảng cáo (nếu là mỹ phẩm, TPCN)."
  printf '  - %s: %s\n' "Hạng mục sản xuất (Deliverables)" "Số lượng video/bài viết/phiên livestream, thời lượng, nền tảng đăng tải, thời gian giữ bài."
  printf '  - %s: %s\n' "Thù lao & Thuế TNCN" "Phí cứng (Booking fee), hoa hồng Affiliate (nếu có), cơ chế khấu trừ 10% thuế TNCN tại nguồn."
  printf '  - %s: %s\n' "Quyền sử dụng hình ảnh & Độc quyền" "Thời hạn nhãn hàng được chạy quảng cáo (Paid Ads/Spark Ads), danh sách ngành hàng/đối thủ cạnh tranh không hợp tác."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hợp đồng Booking KOL/KOC tuân thủ Luật Quảng cáo 75/2025/QH15 và Luật Bảo vệ NTD 2023."
  printf '%s\n' "2. [ ] Phụ lục Scope công việc (Deliverables), lịch trình duyệt bài và quy định gắn nhãn quảng cáo."
  printf '%s\n' "3. [ ] Điều khoản Usage Rights (chạy quảng cáo), Exclusivity (độc quyền ngành hàng) và Morality Clause."
  printf '%s\n' "4. [ ] Cam kết cung cấp hồ sơ pháp lý sản phẩm và quy định khấu trừ thuế TNCN 10%."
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
