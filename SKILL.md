---
name: uxd-color-contrast-apca-wcag
description: >-
  Use when: Designing a new brand or product palette and verifying every text/background pairing before handoff. Builds and audits UI color palettes that satisfy WCAG 2.2 AA/AAA contrast ratios and APCA perceptual lightness contrast (Lc) across text, icons, borders, and focus indicators. Produces: OKLCH-calibrated color ramp specification across neutral, brand, and semantic palettes. | Kích hoạt khi cần: Thiết kế bảng màu đạt chuẩn tương phản WCAG 2.2 và APCA - Xây dựng và kiểm toán bảng màu UI đáp ứng tỷ lệ tương phản WCAG 2.2 AA/AAA và độ tương phản cảm nhận APCA (Lc) cho văn bản, biểu tượng, đường viền và vòng focus..
---

# Accessible Color Palettes Validated Against WCAG 2.2 and APCA (Thiết kế bảng màu đạt chuẩn tương phản WCAG 2.2 và APCA)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-color-contrast-apca-wcag`
> **VI Summary:** Xây dựng và kiểm toán bảng màu UI đáp ứng tỷ lệ tương phản WCAG 2.2 AA/AAA và độ tương phản cảm nhận APCA (Lc) cho văn bản, biểu tượng, đường viền và vòng focus.

## 1. When to Use / Khi nào kích hoạt
- Designing a new brand or product palette and verifying every text/background pairing before handoff.
- Remediating accessibility audit failures on muted input hint text, disabled states, or brand-colored buttons.
- Calibrating dark mode or tinted surfaces where traditional WCAG 2.x ratios mispredict perceived legibility.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Contrast is determined by foreground-background luminance pairs, never by a single color in isolation.
- Use WCAG 2.2 (4.5:1 normal text, 3:1 large text/UI components) for legal compliance and APCA (Lc) for true perceptual legibility.
- Never rely on color alone to convey status, error, or selection; pair hue with icons, labels, or pattern differences.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Brand Primary & Accent Colors** | Base hex/OKLCH values for primary, secondary, and semantic status hues. |
| **Compliance Target** | Required standard (WCAG 2.2 AA, WCAG 2.2 AAA, and/or APCA Lc targets). |
| **Surface Modes** | All background surfaces (default canvas, elevated card, tinted banner, dark mode surfaces). |
| **Component Inventory** | Text sizes/weights, icon buttons, form borders, badges, and focus rings. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- WCAG 2.2 AA: >= 4.5:1 for normal text (< 18pt / 24px, or < 14pt / 18.67px bold); >= 3.0:1 for large text and non-text UI boundaries.
- WCAG 2.2 AAA: >= 7.0:1 for normal text; >= 4.5:1 for large text.
- APCA Targets: Lc >= 75 for body copy, Lc >= 60 for content text/headings, Lc >= 45 for large display/bold UI labels, Lc >= 30 for placeholders/icons.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using pure white (#FFFFFF) text on vibrant brand greens, oranges, or yellows where WCAG passes marginally or fails badly.
- [!] Making input borders #E5E7EB on #FFFFFF (approx. 1.25:1), leaving form fields invisible to low-vision users.
- [!] Applying opacity (e.g., rgba white 40%) without checking the resulting blended contrast on tinted surfaces.

### Verification Checklist
- [ ] OKLCH-calibrated color ramp specification across neutral, brand, and semantic palettes.
- [ ] Contrast compliance matrix showing WCAG 2.2 ratio and APCA Lc for every approved semantic pairing.
- [ ] CVD simulation report confirming zero color-only state or chart dependencies.
- [ ] Focus-ring and input-border specification meeting >= 3:1 non-text contrast.
