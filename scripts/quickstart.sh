#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="278"
SKILL_SLUG="uxd-color-contrast-apca-wcag"
REPO_URL="https://github.com/vbc-official/uxd-color-contrast-apca-wcag.git"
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
  printf '  - %s: %s\n' "Brand Primary & Accent Colors" "Base hex/OKLCH values for primary, secondary, and semantic status hues."
  printf '  - %s: %s\n' "Compliance Target" "Required standard (WCAG 2.2 AA, WCAG 2.2 AAA, and/or APCA Lc targets)."
  printf '  - %s: %s\n' "Surface Modes" "All background surfaces (default canvas, elevated card, tinted banner, dark mode surfaces)."
  printf '  - %s: %s\n' "Component Inventory" "Text sizes/weights, icon buttons, form borders, badges, and focus rings."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] OKLCH-calibrated color ramp specification across neutral, brand, and semantic palettes."
  printf '%s\n' "2. [ ] Contrast compliance matrix showing WCAG 2.2 ratio and APCA Lc for every approved semantic pairing."
  printf '%s\n' "3. [ ] CVD simulation report confirming zero color-only state or chart dependencies."
  printf '%s\n' "4. [ ] Focus-ring and input-border specification meeting >= 3:1 non-text contrast."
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
