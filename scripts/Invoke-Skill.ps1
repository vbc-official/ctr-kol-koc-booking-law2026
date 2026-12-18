<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-kol-koc-booking-law2026.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-kol-koc-booking-law2026'
)

$ErrorActionPreference = 'Stop'
$SkillId = '111'
$SkillSlug = 'ctr-kol-koc-booking-law2026'
$RepoUrl = 'https://github.com/vbc-official/ctr-kol-koc-booking-law2026.git'

$RequiredInputs = @(
    @{ Field = 'Nhãn hàng/Agency & KOL/KOC'; Detail = 'Thông tin pháp nhân thuê, thông tin cá nhân/công ty chủ quản của KOL/KOC, MST cá nhân, các kênh MXH chính thức.' },
    @{ Field = 'Sản phẩm & Hồ sơ pháp lý'; Detail = 'Tên sản phẩm, giấy công bố sản phẩm/giấy xác nhận nội dung quảng cáo (nếu là mỹ phẩm, TPCN).' },
    @{ Field = 'Hạng mục sản xuất (Deliverables)'; Detail = 'Số lượng video/bài viết/phiên livestream, thời lượng, nền tảng đăng tải, thời gian giữ bài.' },
    @{ Field = 'Thù lao & Thuế TNCN'; Detail = 'Phí cứng (Booking fee), hoa hồng Affiliate (nếu có), cơ chế khấu trừ 10% thuế TNCN tại nguồn.' },
    @{ Field = 'Quyền sử dụng hình ảnh & Độc quyền'; Detail = 'Thời hạn nhãn hàng được chạy quảng cáo (Paid Ads/Spark Ads), danh sách ngành hàng/đối thủ cạnh tranh không hợp tác.' }
)
$Checklist = @(
    'Hợp đồng Booking KOL/KOC tuân thủ Luật Quảng cáo 75/2025/QH15 và Luật Bảo vệ NTD 2023.',
    'Phụ lục Scope công việc (Deliverables), lịch trình duyệt bài và quy định gắn nhãn quảng cáo.',
    'Điều khoản Usage Rights (chạy quảng cáo), Exclusivity (độc quyền ngành hàng) và Morality Clause.',
    'Cam kết cung cấp hồ sơ pháp lý sản phẩm và quy định khấu trừ thuế TNCN 10%.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng thuê KOL/KOC tuân thủ Luật Quảng cáo 75/2025/QH15'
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
