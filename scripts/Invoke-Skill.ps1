<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-hs-code-classification-tariff.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-hs-code-classification-tariff'
)

$ErrorActionPreference = 'Stop'
$SkillId = '251'
$SkillSlug = 'xnk-hs-code-classification-tariff'
$RepoUrl = 'https://github.com/vbc-official/xnk-hs-code-classification-tariff.git'

$RequiredInputs = @(
    @{ Field = 'Tên thương mại & tên kỹ thuật'; Detail = 'Tên gọi tiếng Anh/tiếng Việt, model, công dụng chính của sản phẩm.' },
    @{ Field = 'Thành phần & cấu tạo'; Detail = 'Tỷ lệ phần trăm nguyên vật liệu (nhựa, kim loại, dệt may, hóa chất...) hoặc sơ đồ nguyên lý hoạt động.' },
    @{ Field = 'Tài liệu kỹ thuật (Catalogue/MSDS)'; Detail = 'Thông số kỹ thuật, công suất, kích thước, trạng thái vật lý (lỏng, bột, nguyên chiếc hay CKD).' },
    @{ Field = 'Thị trường xuất xứ & đích đến'; Detail = 'Nước xuất khẩu/nhập khẩu để xác định hiệp định FTA áp dụng và loại C/O tương ứng.' }
)
$Checklist = @(
    'Phiếu phân tích mã HS Code 8 số kèm lập luận chi tiết theo từng quy tắc GRI.',
    'Bảng tổng hợp thuế suất (MFN, các FTA liên quan, VAT, thuế khác) cho mã HS đề xuất.',
    'Danh mục yêu cầu kiểm tra chuyên ngành và giấy phép đi kèm mã HS.',
    'Bộ hồ sơ kỹ thuật (Catalogue, MSDS, hình ảnh) lưu trữ phục vụ giải trình hải quan.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Phân loại mã HS Code và tra cứu biểu thuế xuất nhập khẩu ưu đãi'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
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
