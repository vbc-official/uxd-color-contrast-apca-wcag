# Accessible Color Palettes Validated Against WCAG 2.2 and APCA (Thiết kế bảng màu đạt chuẩn tương phản WCAG 2.2 và APCA)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-color-contrast-apca-wcag` | **License:** MIT

- **EN:** Builds and audits UI color palettes that satisfy WCAG 2.2 AA/AAA contrast ratios and APCA perceptual lightness contrast (Lc) across text, icons, borders, and focus indicators.
- **VI:** **Thiết kế bảng màu đạt chuẩn tương phản WCAG 2.2 và APCA** - Xây dựng và kiểm toán bảng màu UI đáp ứng tỷ lệ tương phản WCAG 2.2 AA/AAA và độ tương phản cảm nhận APCA (Lc) cho văn bản, biểu tượng, đường viền và vòng focus.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Accessible Color Palettes Validated Against WCAG 2.2 and APCA** (**Thiết kế bảng màu đạt chuẩn tương phản WCAG 2.2 và APCA**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing a new brand or product palette and verifying every text/background pairing before handoff.
- Remediating accessibility audit failures on muted input hint text, disabled states, or brand-colored buttons.
- Calibrating dark mode or tinted surfaces where traditional WCAG 2.x ratios mispredict perceived legibility.

**Sample Prompts (EN / VI):**
- *"Use `uxd-color-contrast-apca-wcag` to execute Accessible Color Palettes Validated Against WCAG 2.2 and APCA for my current project."*
- *"Áp dụng skill `uxd-color-contrast-apca-wcag` (Thiết kế bảng màu đạt chuẩn tương phản WCAG 2.2 và APCA) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Accessible Color Palettes Validated Against WCAG 2.2 and APCA."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Contrast is determined by foreground-background luminance pairs, never by a single color in isolation.
- Use WCAG 2.2 (4.5:1 normal text, 3:1 large text/UI components) for legal compliance and APCA (Lc) for true perceptual legibility.
- Never rely on color alone to convey status, error, or selection; pair hue with icons, labels, or pattern differences.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Brand Primary & Accent Colors** | Base hex/OKLCH values for primary, secondary, and semantic status hues. |
| **Compliance Target** | Required standard (WCAG 2.2 AA, WCAG 2.2 AAA, and/or APCA Lc targets). |
| **Surface Modes** | All background surfaces (default canvas, elevated card, tinted banner, dark mode surfaces). |
| **Component Inventory** | Text sizes/weights, icon buttons, form borders, badges, and focus rings. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Brand Primary & Accent Colors": "<Base hex/OKLCH values for primary, secondary, an>",
  "Compliance Target": "<Required standard (WCAG 2.2 AA, WCAG 2.2 AAA, an>",
  "Surface Modes": "<All background surfaces (default canvas, elevate>",
  "Component Inventory": "<Text sizes/weights, icon buttons, form borders, >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Generate Perceptually Uniform Color Ramps
  - Build 10-to-12 step ramps (50-950) in OKLCH or LCH color space so equal step numbers share consistent perceived lightness across hues.
  - Reserve mid-range steps (400-600) for accents/borders and extreme steps (50-100, 800-950) for high-contrast text and surfaces.

### Step 2: Evaluate Every Foreground-Background Pair
  - Compute both WCAG 2.2 relative luminance ratio and APCA Lc score for all text, icon, and border tokens against their intended surfaces.
  - Flag failing pairs such as white text on bright yellow/cyan/orange brand buttons or light gray placeholders.

### Step 3: Calibrate Non-Text UI Components & Focus Rings
  - Ensure input borders, toggle tracks, and active icons achieve at least 3:1 contrast against adjacent backgrounds (WCAG 1.4.11).
  - Design focus indicators with >= 3:1 contrast against both the element and surrounding canvas, using double-ring offsets when needed.

### Step 4: Verify Color-Vision Deficiency (CVD) Resilience
  - Simulate deuteranopia, protanopia, and tritanopia across status badges, charts, and diff views.
  - Add redundant shape, icon, or text cues wherever green/red or blue/purple distinctions carry meaning.

### Step 5: Publish Contrast Matrix & Automated Guardrails
  - Document an approved pairing matrix (which text step can sit on which surface step) for designers and developers.
  - Integrate automated contrast checks into Figma or CI token builds to block regressions.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- WCAG 2.2 AA: >= 4.5:1 for normal text (< 18pt / 24px, or < 14pt / 18.67px bold); >= 3.0:1 for large text and non-text UI boundaries.
- WCAG 2.2 AAA: >= 7.0:1 for normal text; >= 4.5:1 for large text.
- APCA Targets: Lc >= 75 for body copy, Lc >= 60 for content text/headings, Lc >= 45 for large display/bold UI labels, Lc >= 30 for placeholders/icons.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using pure white (#FFFFFF) text on vibrant brand greens, oranges, or yellows where WCAG passes marginally or fails badly.
- [!] Making input borders #E5E7EB on #FFFFFF (approx. 1.25:1), leaving form fields invisible to low-vision users.
- [!] Applying opacity (e.g., rgba white 40%) without checking the resulting blended contrast on tinted surfaces.

### Verification Checklist
- [ ] OKLCH-calibrated color ramp specification across neutral, brand, and semantic palettes.
- [ ] Contrast compliance matrix showing WCAG 2.2 ratio and APCA Lc for every approved semantic pairing.
- [ ] CVD simulation report confirming zero color-only state or chart dependencies.
- [ ] Focus-ring and input-border specification meeting >= 3:1 non-text contrast.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-color-contrast-apca-wcag.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-color-contrast-apca-wcag` (Windows) or `~/.gemini/config/plugins/uxd-color-contrast-apca-wcag` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-color-contrast-apca-wcag/` into `.agents/skills/uxd-color-contrast-apca-wcag` or `.claude/skills/uxd-color-contrast-apca-wcag`.

### Repository Layout / Cấu trúc tệp
```text
uxd-color-contrast-apca-wcag/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-color-contrast-apca-wcag/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
