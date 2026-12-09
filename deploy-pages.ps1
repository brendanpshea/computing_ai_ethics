<#
.SYNOPSIS
  Publish the static site to the gh-pages branch as a single force-pushed commit.

.DESCRIPTION
  `main` stays source-only: the rendered chapters are gitignored. This script
  renders them with Quarto (each chapters/NN_name.qmd becomes a textbook page
  and a reveal.js slide deck), then copies the site (index.html, the rendered
  chapters and their support files, html/ for the quizzes, images/) into a
  throwaway staging repo and force-pushes it to the `gh-pages` branch. Because
  gh-pages is overwritten each run, it never accumulates history.

  Requires Quarto 1.6 or later on PATH (https://quarto.org). Diagrams are
  committed as SVG, so nothing else is needed to build.

  One-time GitHub setup: Settings -> Pages -> Build and deployment ->
  Source = "Deploy from a branch", Branch = gh-pages, folder = / (root).

.PARAMETER SkipBuild
  Publish the chapters already rendered in chapters/ instead of rendering them first.

.EXAMPLE
  .\deploy-pages.ps1
.EXAMPLE
  .\deploy-pages.ps1 -SkipBuild
#>
param([switch]$SkipBuild)

# git writes progress and normalization warnings to stderr; under 'Stop',
# PowerShell 5.1 turns that into a terminating error. Use 'Continue' and gate
# on $LASTEXITCODE instead. Critical cmdlets get explicit -ErrorAction Stop.
$ErrorActionPreference = 'Continue'
$root = $PSScriptRoot

function Assert-LastExit([string]$what) {
    if ($LASTEXITCODE -ne 0) { throw "$what failed (exit $LASTEXITCODE)" }
}

if (-not $SkipBuild) {
    if (-not (Get-Command quarto -ErrorAction SilentlyContinue)) {
        throw "Quarto is not on PATH. Install it from https://quarto.org, or pass -SkipBuild."
    }
    Push-Location (Join-Path $root 'chapters')
    try { quarto render; Assert-LastExit 'quarto render' } finally { Pop-Location }
}

# Sanity: every chapter source must have both rendered views before we publish.
$chapterDir = Join-Path $root 'chapters'
$sources = Get-ChildItem $chapterDir -Filter '*.qmd' | Where-Object { $_.Name -match '^\d\d_' }
$missing = foreach ($q in $sources) {
    foreach ($view in @("$($q.BaseName).html", "$($q.BaseName)-slides.html")) {
        if (-not (Test-Path (Join-Path $chapterDir $view))) { $view }
    }
}
if ($missing) { throw "Not rendered: $($missing -join ', '). Render first (drop -SkipBuild)." }

$remote = (git -C $root remote get-url origin).Trim()
if (-not $remote) { throw "No 'origin' remote configured." }

# Everything the published pages reference. html/ carries the quizzes with
# their css/js and quiz-data/; chapters load ../images/... so images/ must sit
# at the site root. From chapters/ only the rendered pages and what they load
# at runtime are published (shared libraries, fonts, title backgrounds); the
# .qmd sources, diagram sources and prompts stay on main.
$include = @('index.html', 'html', 'images')
$chapterAssets = @('site_libs', 'theme\fonts', 'theme\titles')

$staging = Join-Path ([IO.Path]::GetTempPath()) ("ghpages_" + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force $staging -ErrorAction Stop | Out-Null
try {
    foreach ($item in $include) {
        $src = Join-Path $root $item
        if (Test-Path $src) { Copy-Item $src -Destination $staging -Recurse -Force -ErrorAction Stop }
        else { Write-Warning "site asset not found, skipping: $item" }
    }
    $stagedChapters = Join-Path $staging 'chapters'
    New-Item -ItemType Directory -Force $stagedChapters -ErrorAction Stop | Out-Null
    Copy-Item (Join-Path $chapterDir '*.html') -Destination $stagedChapters -Force -ErrorAction Stop
    foreach ($asset in $chapterAssets) {
        $dest = Join-Path $stagedChapters (Split-Path $asset -Parent)
        New-Item -ItemType Directory -Force $dest -ErrorAction Stop | Out-Null
        Copy-Item (Join-Path $chapterDir $asset) -Destination $dest -Recurse -Force -ErrorAction Stop
    }
    # Disable Jekyll so files/folders (incl. any leading-underscore names) serve verbatim.
    Set-Content -Path (Join-Path $staging '.nojekyll') -Value '' -NoNewline -ErrorAction Stop

    Push-Location $staging
    try {
        git init -q;                    Assert-LastExit 'git init'
        git checkout -q -b gh-pages;    Assert-LastExit 'git checkout'
        # Commit bytes as-is and skip line-ending normalization warnings.
        git config core.autocrlf false; Assert-LastExit 'git config autocrlf'
        git config core.safecrlf false; Assert-LastExit 'git config safecrlf'
        # Fetch the remote gh-pages tip so push pack-negotiation can skip every
        # blob the remote already has (unchanged images and libraries). Without
        # this, the fresh repo re-uploads the whole ~60 MB site each deploy.
        # Tolerate failure: on the very first deploy the branch doesn't exist.
        git fetch -q $remote gh-pages 2>$null
        if ($LASTEXITCODE -ne 0) { Write-Host "(no existing gh-pages on remote -- full upload)" -ForegroundColor DarkGray }
        git add -A;                     Assert-LastExit 'git add'
        $stamp = Get-Date -Format 'yyyy-MM-dd HH:mm'
        git -c user.name=site-deploy -c user.email=site-deploy@localhost commit -q -m "Deploy site $stamp"
        Assert-LastExit 'git commit'
        Write-Host "Force-pushing gh-pages -> $remote ..." -ForegroundColor Cyan
        git push -q --force $remote gh-pages
        Assert-LastExit 'git push'
    } finally {
        Pop-Location
    }
    Write-Host "Published gh-pages ($($sources.Count) chapters)." -ForegroundColor Green
    Write-Host "First time only: set Pages source to the gh-pages branch (/ root) in repo Settings." -ForegroundColor Yellow
}
finally {
    Remove-Item -Recurse -Force $staging -ErrorAction SilentlyContinue
}
