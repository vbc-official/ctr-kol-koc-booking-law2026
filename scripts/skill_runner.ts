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
