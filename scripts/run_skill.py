#!/usr/bin/env python3
"""Python runner and input validator for ctr-kol-koc-booking-law2026."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "111",
  "slug": "ctr-kol-koc-booking-law2026",
  "title": "Soạn thảo Hợp đồng thuê KOL/KOC tuân thủ Luật Quảng cáo 75/2025/QH15",
  "description": "Soạn thảo Hợp đồng hợp tác/booking KOL, KOC, Influencer livestream hoặc đăng tải nội dung quảng cáo tuân thủ Luật Quảng cáo sửa đổi 75/2025/QH15 (hiệu lực 01/01/2026), kiểm soát kịch bản, nghĩa vụ gắn nhãn quảng cáo, xác minh sản phẩm và bảo vệ hình ảnh nhãn hàng.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Nhãn hàng/Agency & KOL/KOC",
      "detail": "Thông tin pháp nhân thuê, thông tin cá nhân/công ty chủ quản của KOL/KOC, MST cá nhân, các kênh MXH chính thức."
    },
    {
      "field": "Sản phẩm & Hồ sơ pháp lý",
      "detail": "Tên sản phẩm, giấy công bố sản phẩm/giấy xác nhận nội dung quảng cáo (nếu là mỹ phẩm, TPCN)."
    },
    {
      "field": "Hạng mục sản xuất (Deliverables)",
      "detail": "Số lượng video/bài viết/phiên livestream, thời lượng, nền tảng đăng tải, thời gian giữ bài."
    },
    {
      "field": "Thù lao & Thuế TNCN",
      "detail": "Phí cứng (Booking fee), hoa hồng Affiliate (nếu có), cơ chế khấu trừ 10% thuế TNCN tại nguồn."
    },
    {
      "field": "Quyền sử dụng hình ảnh & Độc quyền",
      "detail": "Thời hạn nhãn hàng được chạy quảng cáo (Paid Ads/Spark Ads), danh sách ngành hàng/đối thủ cạnh tranh không hợp tác."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện tuân thủ Luật Quảng cáo 75/2025/QH15",
      "actions": [
        "Nhãn hàng cam kết cung cấp đầy đủ tài liệu chứng minh nguồn gốc, chất lượng sản phẩm (phiếu công bố, kiểm nghiệm, giấy phép quảng cáo) cho KOL/KOC kiểm chứng trước khi phát hành.",
        "KOL/KOC cam kết đã trực tiếp trải nghiệm/tìm hiểu thông tin sản phẩm theo quy định đối với người chuyển tải sản phẩm quảng cáo và gắn nhãn/thông báo rõ nội dung được tài trợ/quảng cáo."
      ]
    },
    {
      "stepTitle": "Quy định Quy trình duyệt Kịch bản (Brief) và Nội dung phát hành",
      "actions": [
        "Lập lộ trình duyệt 03 bước: Duyệt ý tưởng/kịch bản (Script) -> Duyệt bản dựng (Demo video) -> Đăng tải chính thức (On-air).",
        "Nghiêm cấm các tuyên bố công dụng sai sự thật (ví dụ: quảng cáo thực phẩm chức năng như thuốc chữa bệnh) và quy định số lần chỉnh sửa (thường 02 lần miễn phí)."
      ]
    },
    {
      "stepTitle": "Thiết lập quyền sử dụng hình ảnh (Usage Rights) và Chạy quảng cáo",
      "actions": [
        "Làm rõ nhãn hàng được quyền chia sẻ lại video trên các kênh chính thức của nhãn hàng và sử dụng mã quảng cáo (Spark Ads/Whitelisting) trong thời hạn bao lâu (ví dụ: 03-06 tháng).",
        "Quy định KOL/KOC không được ẩn, xóa bài viết hoặc tắt bình luận trái phép trong thời hạn cam kết giữ bài (thường 06-12 tháng)."
      ]
    },
    {
      "stepTitle": "Cài đặt Điều khoản Đạo đức (Morality Clause) và Xử lý khủng hoảng",
      "actions": [
        "Cho phép nhãn hàng đơn phương chấm dứt ngay hợp đồng, yêu cầu gỡ bài và hoàn trả thù lao nếu KOL/KOC dính bê bối vi phạm pháp luật, phát ngôn phản cảm hoặc bị cơ quan chức năng xử phạt gây ảnh hưởng uy tín thương hiệu.",
        "Quy định điều khoản không hợp tác với đối thủ cạnh tranh trực tiếp (Exclusivity) trong khoảng thời gian cụ thể trước và sau khi đăng bài."
      ]
    },
    {
      "stepTitle": "Hoàn thiện cơ chế Thanh toán, Thuế TNCN và Cam kết KPI (nếu có)",
      "actions": [
        "Chia đợt thanh toán: 50% sau khi ký hợp đồng/duyệt demo, 50% sau khi đăng bài/hoàn thành livestream và cung cấp báo cáo chỉ số (Insights).",
        "Ghi rõ nghĩa vụ khấu trừ 10% thuế TNCN tại nguồn đối với thu nhập từ 2 triệu đồng/lần trở lên (nếu ký trực tiếp với cá nhân không có pháp nhân)."
      ]
    }
  ],
  "rules": [
    "Nghĩa vụ bắt buộc theo Luật Quảng cáo 75/2025/QH15: Người chuyển tải sản phẩm quảng cáo phải thông báo rõ ràng cho người tiêu dùng biết nội dung là quảng cáo/tài trợ (gắn tag #QuangCao / #Ad / Paid Partnership).",
    "Khấu trừ thuế TNCN tại nguồn: Doanh nghiệp trả thu nhập >= 2.000.000 VNĐ/lần cho cá nhân KOL/KOC không có hợp đồng lao động phải khấu trừ 10% thuế TNCN và cấp chứng từ khấu trừ thuế.",
    "Quy tắc bồi thường vi phạm đạo đức/pháp luật: Hoàn trả 100% phí đã nhận + phạt vi phạm (8% theo LTM hoặc thỏa thuận dân sự) nếu vi phạm điều khoản Morality Clause."
  ],
  "pitfalls": [
    "Để KOL/KOC tự do nói quá công dụng sản phẩm (nhất là mỹ phẩm, thực phẩm bảo vệ sức khỏe) mà không kiểm duyệt kịch bản, khiến cả nhãn hàng và KOL bị phạt nặng.",
    "Không tách bạch phí sản xuất nội dung và phí bản quyền chạy quảng cáo (Paid Ads), dẫn đến tranh chấp khi nhãn hàng lấy video của KOL chạy ads.",
    "Thanh toán 100% trước khi KOL đăng bài hoặc quên khấu trừ 10% thuế TNCN khiến chi phí không được tính vào chi phí hợp lý khi quyết toán thuế."
  ],
  "checklist": [
    "Hợp đồng Booking KOL/KOC tuân thủ Luật Quảng cáo 75/2025/QH15 và Luật Bảo vệ NTD 2023.",
    "Phụ lục Scope công việc (Deliverables), lịch trình duyệt bài và quy định gắn nhãn quảng cáo.",
    "Điều khoản Usage Rights (chạy quảng cáo), Exclusivity (độc quyền ngành hàng) và Morality Clause.",
    "Cam kết cung cấp hồ sơ pháp lý sản phẩm và quy định khấu trừ thuế TNCN 10%."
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
