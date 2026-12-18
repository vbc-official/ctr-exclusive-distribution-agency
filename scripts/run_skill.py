#!/usr/bin/env python3
"""Python runner and input validator for ctr-exclusive-distribution-agency."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "108",
  "slug": "ctr-exclusive-distribution-agency",
  "title": "Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực",
  "description": "Soạn thảo Hợp đồng đại lý thương mại hoặc Hợp đồng nhà phân phối độc quyền theo khu vực địa lý/kênh bán hàng, kiểm soát chỉ tiêu doanh số (KPI), chống bán phá giá, chống bán lấn vùng và tuân thủ Luật Cạnh tranh.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Nhà cung cấp & Đại lý/NPP",
      "detail": "Thông tin pháp nhân, mô hình hợp tác (Mua đứt bán đoạn hay Đại lý hưởng hoa hồng)."
    },
    {
      "field": "Phạm vi độc quyền",
      "detail": "Khu vực địa lý (tỉnh/thành/miền), kênh phân phối (GT/MT/TMĐT), danh mục SKU độc quyền."
    },
    {
      "field": "Cam kết doanh số (Target)",
      "detail": "Doanh số tối thiểu theo tháng/quý/năm để duy trì quyền độc quyền."
    },
    {
      "field": "Chính sách chiết khấu & Thưởng",
      "detail": "Bảng giá bán buôn, tỷ lệ chiết khấu thương mại, thưởng đạt KPI (Rebate), hỗ trợ marketing."
    },
    {
      "field": "Quy tắc chống lấn vùng & Chấm dứt",
      "detail": "Chế tài khi bán sai khu vực, xử lý hàng tồn kho khi chấm dứt hợp đồng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân biệt bản chất pháp lý: Nhà phân phối vs Đại lý thương mại",
      "actions": [
        "Nhà phân phối (Distributor): Mua hàng từ Nhà cung cấp và tự bán cho khách hàng, tự chịu rủi ro hàng tồn và công nợ (quyền sở hữu hàng đã chuyển).",
        "Đại lý thương mại (Agent): Nhận hàng từ Bên giao đại lý, bán đúng giá/quy định và hưởng thù lao hoa hồng (quyền sở hữu hàng vẫn thuộc Bên giao đại lý)."
      ]
    },
    {
      "stepTitle": "Thiết lập điều kiện Độc quyền gắn với KPI doanh số",
      "actions": [
        "Xác định rõ phạm vi độc quyền (tỉnh/khu vực/kênh) và các trường hợp ngoại lệ (ví dụ: khách hàng Key Account toàn quốc do Nhà cung cấp trực tiếp phục vụ).",
        "Cài đặt cơ chế 'Mất quyền độc quyền': Nếu NPP không đạt >= 80% chỉ tiêu doanh số trong 02 quý liên tiếp, Nhà cung cấp có quyền thu hồi quyền độc quyền hoặc bổ nhiệm thêm NPP khác."
      ]
    },
    {
      "stepTitle": "Kiểm soát Giá bán lẻ đề xuất (MSRP) và Chống bán lấn vùng",
      "actions": [
        "Sử dụng thuật ngữ 'Giá bán lẻ đề xuất (MSRP)' và chính sách trần chiết khấu/khuyến mãi phù hợp Luật Cạnh tranh 2018 thay vì ép giá cứng nhắc.",
        "Quy định mã định danh/số lô trên bao bì để truy vết hàng bán lấn vùng và áp dụng chế tài cắt thưởng, giảm chiết khấu hoặc chấm dứt hợp đồng."
      ]
    },
    {
      "stepTitle": "Quy định Chính sách công nợ, Hỗ trợ Marketing và Bảo hộ nhãn hiệu",
      "actions": [
        "Quy định hạn mức công nợ tối đa (Credit Limit) và yêu cầu bảo lãnh ngân hàng hoặc đặt cọc nếu cần.",
        "Cấp quyền sử dụng nhãn hiệu, hình ảnh sản phẩm có giới hạn trong thời gian hợp đồng; nghiêm cấm NPP tự ý đăng ký tên miền hoặc nhãn hiệu của Nhà cung cấp."
      ]
    },
    {
      "stepTitle": "Thiết kế điều khoản Chấm dứt và Mua lại hàng tồn kho",
      "actions": [
        "Quy định thời gian báo trước khi chấm dứt (30-60 ngày) và nghĩa vụ bàn giao danh sách điểm bán (nếu là Đại lý).",
        "Thỏa thuận rõ phương án xử lý hàng tồn kho còn hạn sử dụng (NPP được bán xả trong 60 ngày hay Nhà cung cấp mua lại với giá chiết khấu)."
      ]
    }
  ],
  "rules": [
    "Thưởng doanh số (Rebate) = Doanh số thực tế đạt được (đã thanh toán đủ, trừ hàng trả lại) x Tỷ lệ % thưởng theo bậc.",
    "Lưu ý Luật Cạnh tranh 2018: Tránh điều khoản 'cấm tuyệt đối bán dưới giá X' một cách thô cứng; thay vào đó quản lý bằng chính sách hỗ trợ marketing, cấp quyền phân phối và quy chuẩn hiển thị thương hiệu.",
    "Hợp đồng đại lý phải quy định rõ thời điểm chuyển giao tiền bán hàng và trách nhiệm bồi thường nếu đại lý làm mất mát hàng ký gửi."
  ],
  "pitfalls": [
    "Nhầm lẫn thuật ngữ giữa 'Đại lý' và 'Nhà phân phối' dẫn đến sai bản chất hóa đơn (xuất hóa đơn bán hàng vs phiếu xuất kho hàng gửi bán đại lý) và sai trách nhiệm thuế.",
    "Trao quyền độc quyền vĩnh viễn không gắn điều kiện doanh số tối thiểu, khiến thị trường bị đóng băng nếu NPP yếu kém.",
    "Không có điều khoản cấm NPP tự ý đăng ký bảo hộ nhãn hiệu hoặc tên miền thương hiệu của Nhà cung cấp."
  ],
  "checklist": [
    "Hợp đồng Đại lý hoặc Nhà phân phối độc quyền phân tách đúng bản chất pháp lý.",
    "Phụ lục Phạm vi khu vực, Danh mục sản phẩm và Chỉ tiêu doanh số (KPI).",
    "Điều khoản chống bán lấn vùng, bảo vệ thương hiệu và điều kiện duy trì độc quyền.",
    "Cơ chế xử lý công nợ và hàng tồn kho khi chấm dứt hợp đồng."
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
