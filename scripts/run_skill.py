#!/usr/bin/env python3
"""Python runner and input validator for uxd-color-contrast-apca-wcag."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
