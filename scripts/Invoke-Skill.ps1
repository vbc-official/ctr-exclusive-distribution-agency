<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-exclusive-distribution-agency.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-exclusive-distribution-agency'
)

$ErrorActionPreference = 'Stop'
$SkillId = '108'
$SkillSlug = 'ctr-exclusive-distribution-agency'
$RepoUrl = 'https://github.com/vbc-official/ctr-exclusive-distribution-agency.git'

$RequiredInputs = @(
    @{ Field = 'Nhà cung cấp & Đại lý/NPP'; Detail = 'Thông tin pháp nhân, mô hình hợp tác (Mua đứt bán đoạn hay Đại lý hưởng hoa hồng).' },
    @{ Field = 'Phạm vi độc quyền'; Detail = 'Khu vực địa lý (tỉnh/thành/miền), kênh phân phối (GT/MT/TMĐT), danh mục SKU độc quyền.' },
    @{ Field = 'Cam kết doanh số (Target)'; Detail = 'Doanh số tối thiểu theo tháng/quý/năm để duy trì quyền độc quyền.' },
    @{ Field = 'Chính sách chiết khấu & Thưởng'; Detail = 'Bảng giá bán buôn, tỷ lệ chiết khấu thương mại, thưởng đạt KPI (Rebate), hỗ trợ marketing.' },
    @{ Field = 'Quy tắc chống lấn vùng & Chấm dứt'; Detail = 'Chế tài khi bán sai khu vực, xử lý hàng tồn kho khi chấm dứt hợp đồng.' }
)
$Checklist = @(
    'Hợp đồng Đại lý hoặc Nhà phân phối độc quyền phân tách đúng bản chất pháp lý.',
    'Phụ lục Phạm vi khu vực, Danh mục sản phẩm và Chỉ tiêu doanh số (KPI).',
    'Điều khoản chống bán lấn vùng, bảo vệ thương hiệu và điều kiện duy trì độc quyền.',
    'Cơ chế xử lý công nợ và hàng tồn kho khi chấm dứt hợp đồng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng đại lý và phân phối độc quyền theo khu vực'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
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
