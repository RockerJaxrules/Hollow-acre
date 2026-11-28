<#
Hollow Acre Part 2: get a PC ready to open and build the Unreal project.

Safe to run again and again: it only checks, pulls, and builds. It never deletes anything.
Run it from PowerShell inside the repo, or let it clone the repo for you:

  powershell -ExecutionPolicy Bypass -File hollow-acre\unreal\tools\setup_pc.ps1
  powershell -ExecutionPolicy Bypass -File setup_pc.ps1 -Root C:\HollowAcre        # clones there if missing

Options:
  -Engine C:\UE_5.8     where Unreal 5.8 is installed (the scripts in the repo expect C:\UE_5.8)
  -Tools  C:\HollowAcreTools   where the files kept outside git live (Megascans zips, mocap, local models)
  -NoBuild              only check and pull, skip compiling the editor
#>
param(
  [string]$Root   = '',
  [string]$Engine = 'C:\UE_5.8',
  [string]$Tools  = 'C:\HollowAcreTools',
  [switch]$NoBuild
)

# Not 'Stop': Windows PowerShell 5.1 turns any native command's stderr (git's progress lines) into a fatal error.
$ErrorActionPreference = 'Continue'
$Repo   = 'https://github.com/RockerJaxrules/Hollow-acre'
$Branch = 'claude/3d-horror-stardew-game-3p7bhh'
$ok = 0; $warn = 0; $bad = 0
function Ok($m)   { $script:ok++;   Write-Host "  OK    $m" -ForegroundColor Green }
function Warn($m) { $script:warn++; Write-Host "  LATER $m" -ForegroundColor Yellow }
function Bad($m)  { $script:bad++;  Write-Host "  NEEDS $m" -ForegroundColor Red }
function Have($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }

Write-Host "`n1. Tools" -ForegroundColor Cyan
if (Have git) { Ok "Git: $(git --version)" } else { Bad 'Git: install from git-scm.com, then run this again'; exit 1 }
$lfs = (git lfs version 2>$null)
if ($LASTEXITCODE -eq 0) { Ok "Git LFS: $lfs"; git lfs install | Out-Null } else { Bad 'Git LFS: install from git-lfs.com (or re-run the Git installer with LFS ticked)'; exit 1 }

$editor = Join-Path $Engine 'Engine\Binaries\Win64\UnrealEditor.exe'
if (Test-Path $editor) { Ok "Unreal Engine 5.8 at $Engine" }
else {
  # The Launcher installs to Program Files by default; find any 5.8 install.
  $found = @('C:\Program Files\Epic Games\UE_5.8', 'D:\Epic Games\UE_5.8', 'D:\UE_5.8') |
    Where-Object { Test-Path (Join-Path $_ 'Engine\Binaries\Win64\UnrealEditor.exe') } | Select-Object -First 1
  if ($found) {
    Warn "Unreal 5.8 is at $found, but the repo's scripts expect C:\UE_5.8. Either pass -Engine `"$found`", or make a link once (admin PowerShell): New-Item -ItemType Junction -Path C:\UE_5.8 -Target `"$found`""
    $Engine = $found; $editor = Join-Path $Engine 'Engine\Binaries\Win64\UnrealEditor.exe'
  } else { Bad "Unreal Engine 5.8 not found yet (still downloading?). In the Epic Launcher: Unreal Engine, Library, +, version 5.8, Install. Then run this again." }
}

$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
$vs = if (Test-Path $vswhere) { & $vswhere -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property displayName } else { $null }
if ($vs) { Ok "C++ compiler: $vs" } else { Bad 'Visual Studio 2022 with "Game development with C++" (needed to compile the game code)' }

$py = if (Have py) { 'py' } elseif (Have python) { 'python' } else { $null }
if ($py) {
  Ok "Python: $(& $py --version 2>&1)"
  & $py -c "import numpy, PIL" 2>$null
  if ($LASTEXITCODE -eq 0) { Ok 'Python numpy + Pillow (the texture, terrain and sound generators)' }
  else { Warn "Python numpy + Pillow missing: $py -m pip install numpy pillow" }
} else { Warn 'Python 3 (python.org) for the generators in hollow-acre\unreal\tools; Unreal''s own Python can stand in' }

$blender = Get-ChildItem 'C:\Program Files\Blender Foundation' -Filter blender.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
if ($blender) { Ok "Blender: $($blender.FullName)" } else { Warn 'Blender (blender.org, 4.4 or newer): only needed to rebuild the car, spruces and creature meshes from scratch' }

Write-Host "`n2. The repo" -ForegroundColor Cyan
if (-not $Root) {
  $here = Split-Path -Parent $MyInvocation.MyCommand.Path
  $top = (git -C $here rev-parse --show-toplevel 2>$null)
  $Root = if ($LASTEXITCODE -eq 0 -and $top) { $top } else { 'C:\HollowAcre' }
}
if (-not (Test-Path (Join-Path $Root '.git'))) {
  Write-Host "  Cloning into $Root (about 2 GB with the LFS files)..."
  git clone --branch $Branch $Repo $Root
}
Push-Location $Root
try {
  git remote set-url origin $Repo   # the remote has been seen to revert; keep it pointing at the real repo
  $cur = git rev-parse --abbrev-ref HEAD
  if ($cur -ne $Branch) { Warn "On branch $cur; Part 2 work lives on $Branch (git checkout $Branch)" } else { Ok "Branch $Branch" }
  git lfs pull
  $pointers = git lfs ls-files | Where-Object { $_ -match ' - ' }
  if ($pointers) { Bad "$(@($pointers).Count) LFS files are still pointers (git lfs pull failed?)" } else { Ok "All $(@(git lfs ls-files).Count) LFS files downloaded" }
} finally { Pop-Location }

$proj = Join-Path $Root 'hollow-acre\unreal\HollowAcre'
$uproject = Join-Path $proj 'HollowAcre.uproject'

Write-Host "`n3. Files kept outside git (only needed for the steps named)" -ForegroundColor Cyan
$outside = @(
  @{ p = "$Tools\Megascans3D\x";    why = 'Megascans props for the camp (Scripts\import_megascans_props.py). Re-download from Fab: list in hollow-acre\unreal\ASSETS_EPIC.md' },
  @{ p = "$Tools\Megascans3D\skin"; why = 'the creature''s skin detail (Scripts\husk_skin_detail.py)' },
  @{ p = "$Tools\Megascans";        why = 'the town''s Megascans surfaces (ASSETS_EPIC.md, "surfaces"); the scripts used D:\HollowAcreTools\Megascans before' },
  @{ p = "$Tools\mocap\CMU_Clips.fbx"; why = 'the creature''s motion capture (Scripts\import_mocap.py, HA_MOCAP_FBX); sources in MOCAP_SOURCES.md' }
)
foreach ($o in $outside) { if (Test-Path $o.p) { Ok $o.p } else { Warn "$($o.p): $($o.why)" } }
if (Test-Path (Join-Path $proj 'Content\HollowAcre\Megascans')) { Ok 'Megascans imported into the project' }
else { Warn 'Content\HollowAcre\Megascans is empty on this PC: the town and camp show without their scanned props and surfaces until they are re-imported' }
if (Test-Path (Join-Path $proj 'Content\HollowAcre\Driver\BP_Driver.uasset')) { Ok 'Driver MetaHuman extras' }
else { Warn 'Driver MetaHuman face, hair and outfit are rebuilt by Scripts\build_driver_metahuman.py (needs the MetaHuman sign-in); the game only needs the committed body' }

if ($NoBuild -or -not (Test-Path $editor)) {
  Write-Host "`nSkipped the build ($(if ($NoBuild) {'-NoBuild'} else {'no engine yet'}))." -ForegroundColor Cyan
} else {
  Write-Host "`n4. Build the editor (first build takes a while)" -ForegroundColor Cyan
  $ubt = Join-Path $Engine 'Engine\Build\BatchFiles\Build.bat'
  & $ubt HollowAcreEditor Win64 Development "-Project=$uproject" -WaitMutex
  if ($LASTEXITCODE -eq 0) { Ok 'HollowAcreEditor built' } else { Bad "the editor build failed (exit $LASTEXITCODE); the log is above" }
}

Write-Host "`nDone: $ok ok, $warn for later, $bad needed now." -ForegroundColor Cyan
if ($bad -eq 0 -and (Test-Path $editor)) {
  Write-Host "Open the game's first scene:"
  Write-Host "  & `"$editor`" `"$uproject`" /Game/HollowAcre/Maps/L_EndingDrive"
}
