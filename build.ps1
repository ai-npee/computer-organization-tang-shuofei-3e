param([string]$OutputName = "计算机组成原理（第3版）.pdf")
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$latex = Join-Path $root "latex"
$dist = Join-Path $root "dist"
$work = Join-Path ([System.IO.Path]::GetTempPath()) ("tang3-build-" + [guid]::NewGuid().ToString("N"))
if ([IO.Path]::GetFileName($OutputName) -ne $OutputName) { throw "OutputName must be a file name" }
$missing = @(1..430 | Where-Object { -not (Test-Path -LiteralPath (Join-Path $latex ("pages/p{0:000}.tex" -f $_)) -PathType Leaf) })
if ($missing.Count) { throw "Missing printed pages: $($missing -join ', ')" }
New-Item -ItemType Directory -Path $dist,$work -Force | Out-Null
Push-Location $latex
try {
    for ($pass=1;$pass -le 2;$pass++) {
        & xelatex -interaction=nonstopmode -halt-on-error -file-line-error -recorder "-output-directory=$work" main.tex *> (Join-Path $work "pass$pass.txt")
        if ($LASTEXITCODE -ne 0) { throw "XeLaTeX pass $pass failed; see $work/main.log" }
    }
} finally { Pop-Location }
$log = Get-Content -LiteralPath (Join-Path $work 'main.log') -Raw -Encoding UTF8
if ($log -match 'Overfull \\[hv]box|Missing character:|There were undefined references|multiply defined|end occurred inside a group|Undefined control sequence|destination with the same identifier') { throw "TeX QA failed; see $work/main.log" }
& python (Join-Path $root "tools/audit-book.py") (Join-Path $work "main.pdf")
if ($LASTEXITCODE -ne 0) { throw "PDF audit failed; final PDF not replaced" }
Copy-Item -LiteralPath (Join-Path $work "main.audit.json") -Destination (Join-Path $root "docs/build-audit.json") -Force
Copy-Item -LiteralPath (Join-Path $work "main.pdf") -Destination (Join-Path $dist $OutputName) -Force
Write-Host "Build OK: $(Join-Path $dist $OutputName); temporary build: $work"
