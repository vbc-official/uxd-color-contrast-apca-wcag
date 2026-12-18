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
  "id": "278",
  "slug": "uxd-color-contrast-apca-wcag",
  "title": "Accessible Color Palettes Validated Against WCAG 2.2 and APCA",
  "description": "Builds and audits UI color palettes that satisfy WCAG 2.2 AA/AAA contrast ratios and APCA perceptual lightness contrast (Lc) across text, icons, borders, and focus indicators.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Brand Primary & Accent Colors",
      "detail": "Base hex/OKLCH values for primary, secondary, and semantic status hues."
    },
    {
      "field": "Compliance Target",
      "detail": "Required standard (WCAG 2.2 AA, WCAG 2.2 AAA, and/or APCA Lc targets)."
    },
    {
      "field": "Surface Modes",
      "detail": "All background surfaces (default canvas, elevated card, tinted banner, dark mode surfaces)."
    },
    {
      "field": "Component Inventory",
      "detail": "Text sizes/weights, icon buttons, form borders, badges, and focus rings."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Generate Perceptually Uniform Color Ramps",
      "actions": [
        "Build 10-to-12 step ramps (50-950) in OKLCH or LCH color space so equal step numbers share consistent perceived lightness across hues.",
        "Reserve mid-range steps (400-600) for accents/borders and extreme steps (50-100, 800-950) for high-contrast text and surfaces."
      ]
    },
    {
      "stepTitle": "Evaluate Every Foreground-Background Pair",
      "actions": [
        "Compute both WCAG 2.2 relative luminance ratio and APCA Lc score for all text, icon, and border tokens against their intended surfaces.",
        "Flag failing pairs such as white text on bright yellow/cyan/orange brand buttons or light gray placeholders."
      ]
    },
    {
      "stepTitle": "Calibrate Non-Text UI Components & Focus Rings",
      "actions": [
        "Ensure input borders, toggle tracks, and active icons achieve at least 3:1 contrast against adjacent backgrounds (WCAG 1.4.11).",
        "Design focus indicators with >= 3:1 contrast against both the element and surrounding canvas, using double-ring offsets when needed."
      ]
    },
    {
      "stepTitle": "Verify Color-Vision Deficiency (CVD) Resilience",
      "actions": [
        "Simulate deuteranopia, protanopia, and tritanopia across status badges, charts, and diff views.",
        "Add redundant shape, icon, or text cues wherever green/red or blue/purple distinctions carry meaning."
      ]
    },
    {
      "stepTitle": "Publish Contrast Matrix & Automated Guardrails",
      "actions": [
        "Document an approved pairing matrix (which text step can sit on which surface step) for designers and developers.",
        "Integrate automated contrast checks into Figma or CI token builds to block regressions."
      ]
    }
  ],
  "rules": [
    "WCAG 2.2 AA: >= 4.5:1 for normal text (< 18pt / 24px, or < 14pt / 18.67px bold); >= 3.0:1 for large text and non-text UI boundaries.",
    "WCAG 2.2 AAA: >= 7.0:1 for normal text; >= 4.5:1 for large text.",
    "APCA Targets: Lc >= 75 for body copy, Lc >= 60 for content text/headings, Lc >= 45 for large display/bold UI labels, Lc >= 30 for placeholders/icons."
  ],
  "pitfalls": [
    "Using pure white (#FFFFFF) text on vibrant brand greens, oranges, or yellows where WCAG passes marginally or fails badly.",
    "Making input borders #E5E7EB on #FFFFFF (approx. 1.25:1), leaving form fields invisible to low-vision users.",
    "Applying opacity (e.g., rgba white 40%) without checking the resulting blended contrast on tinted surfaces."
  ],
  "checklist": [
    "OKLCH-calibrated color ramp specification across neutral, brand, and semantic palettes.",
    "Contrast compliance matrix showing WCAG 2.2 ratio and APCA Lc for every approved semantic pairing.",
    "CVD simulation report confirming zero color-only state or chart dependencies.",
    "Focus-ring and input-border specification meeting >= 3:1 non-text contrast."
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
