<#
.SYNOPSIS
    Create a minimal Jekyll blog post in _posts/ and open it in the default editor.
.EXAMPLE
    .\new-post.ps1 "Quick Thoughts on Xojo"
    .\new-post.ps1 "My Note" -Category Tech
    .\new-post.ps1 "Silent Draft" -NoOpen
#>
param(
    [Parameter(Position = 0)]
    [string]$Title,

    [string]$Category = "",

    [switch]$NoOpen
)

function Open-PostFile([string]$Path) {
    $editor = if ($env:VISUAL) { $env:VISUAL } elseif ($env:EDITOR) { $env:EDITOR } else { "" }
    if ($editor) {
        & $editor $Path
    } else {
        Invoke-Item $Path
    }
}

if (-not $Title) {
    $Title = Read-Host "Post title"
}
$Title = $Title.Trim()
if (-not $Title) {
    Write-Error "Title cannot be empty."
    exit 1
}

$date = Get-Date -Format "yyyy-MM-dd"
$slug = ($Title.ToLowerInvariant() -replace '[^a-z0-9\s-]', '' -replace '\s+', '-' -replace '-+', '-').Trim('-')
if (-not $slug) { $slug = "post" }

$postsDir = Join-Path $PSScriptRoot "_posts"
$filePath = Join-Path $postsDir "$date-$slug.md"

if (Test-Path $filePath) {
    Write-Warning "Already exists: $filePath"
    if (-not $NoOpen) { Open-PostFile $filePath }
    exit 0
}

$escapedTitle = $Title.Replace('"', '\"')
$lines = @(
    "---"
    "title: `"$escapedTitle`""
)
if ($Category.Trim()) {
    $lines += "categories: [$($Category.Trim())]"
}
$lines += @(
    "---"
    ""
    ""
)

Set-Content -Path $filePath -Value ($lines -join "`r`n") -Encoding UTF8
Write-Host "Created: $filePath"

if (-not $NoOpen) {
    Open-PostFile $filePath
}
