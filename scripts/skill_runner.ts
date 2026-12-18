import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
