<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-color-contrast-apca-wcag.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-color-contrast-apca-wcag'
)

$ErrorActionPreference = 'Stop'
$SkillId = '278'
$SkillSlug = 'uxd-color-contrast-apca-wcag'
$RepoUrl = 'https://github.com/vbc-official/uxd-color-contrast-apca-wcag.git'

$RequiredInputs = @(
    @{ Field = 'Brand Primary & Accent Colors'; Detail = 'Base hex/OKLCH values for primary, secondary, and semantic status hues.' },
    @{ Field = 'Compliance Target'; Detail = 'Required standard (WCAG 2.2 AA, WCAG 2.2 AAA, and/or APCA Lc targets).' },
    @{ Field = 'Surface Modes'; Detail = 'All background surfaces (default canvas, elevated card, tinted banner, dark mode surfaces).' },
    @{ Field = 'Component Inventory'; Detail = 'Text sizes/weights, icon buttons, form borders, badges, and focus rings.' }
)
$Checklist = @(
    'OKLCH-calibrated color ramp specification across neutral, brand, and semantic palettes.',
    'Contrast compliance matrix showing WCAG 2.2 ratio and APCA Lc for every approved semantic pairing.',
    'CVD simulation report confirming zero color-only state or chart dependencies.',
    'Focus-ring and input-border specification meeting >= 3:1 non-text contrast.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Accessible Color Palettes Validated Against WCAG 2.2 and APCA'
            Category = 'UI/UX & Design Systems'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
