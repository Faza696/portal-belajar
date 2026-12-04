[CmdletBinding()]
param(
    [Parameter(Mandatory, Position = 0)]
    [ValidateSet('install', 'dev', 'build', 'lint', 'code', 'extensions', 'copy-extensions')]
    [string]$Action
)

$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
if ([IO.Path]::GetPathRoot($project) -ne 'D:\') {
    throw 'Jalankan skrip ini dari salinan portal-belajar di drive D.'
}

$toolsRoot = Join-Path $project '.dev-d'
$profileRoot = Join-Path $toolsRoot 'vscode'
$extensions = Join-Path $profileRoot 'extensions'
$environment = @{
    TEMP = Join-Path $toolsRoot 'tmp'
    TMP = Join-Path $toolsRoot 'tmp'
    npm_config_cache = Join-Path $toolsRoot 'npm-cache'
    npm_config_prefix = Join-Path $toolsRoot 'npm-global'
    npm_config_userconfig = Join-Path $toolsRoot 'npmrc'
    npm_config_update_notifier = 'false'
    npm_config_offline = 'true'
    NEXT_TELEMETRY_DISABLED = '1'
}

if ($Action -in 'code', 'extensions') {
    $environment.APPDATA = Join-Path $profileRoot 'appdata'
    $environment.LOCALAPPDATA = Join-Path $profileRoot 'localappdata'
    $environment.VSCODE_CRASH_REPORTER_DIRECTORY = Join-Path $profileRoot 'crash'
}

$previous = @{}
Push-Location $project
try {
    New-Item -ItemType Directory -Force -Path $environment.TEMP, $environment.npm_config_cache, $environment.npm_config_prefix | Out-Null
    foreach ($name in $environment.Keys) {
        $previous[$name] = [Environment]::GetEnvironmentVariable($name, 'Process')
        [Environment]::SetEnvironmentVariable($name, $environment[$name], 'Process')
    }

    switch ($Action) {
        'install' {
            $existingCache = 'D:\npm-cache\_cacache'
            if (Test-Path -LiteralPath $existingCache) {
                & robocopy.exe $existingCache (Join-Path $environment.npm_config_cache '_cacache') /E /XJ /NFL /NDL /NJH /NJS /NP
                if ($LASTEXITCODE -gt 7) { throw "Penyalinan cache npm gagal (kode $LASTEXITCODE)." }
            }
            npm.cmd install --offline --ignore-scripts --no-audit --no-fund
            if ($LASTEXITCODE -ne 0) { throw "npm install gagal (kode $LASTEXITCODE)." }
        }
        { $_ -in 'dev', 'build', 'lint' } {
            npm.cmd run $Action
            if ($LASTEXITCODE -ne 0) { throw "npm run $Action gagal (kode $LASTEXITCODE)." }
        }
        'copy-extensions' {
            $source = Join-Path $env:USERPROFILE '.vscode\extensions'
            $localExtensions = @(
                'ms-python.debugpy-2026.6.0-win32-x64'
                'ms-python.python-2026.10.0-win32-x64'
                'ms-python.vscode-pylance-2025.10.4'
                'ms-python.vscode-python-envs-1.20.1-win32-x64'
            )
            foreach ($name in $localExtensions) {
                $sourcePath = Join-Path $source $name
                if (-not (Test-Path -LiteralPath (Join-Path $sourcePath 'package.json'))) {
                    throw "Ekstensi lokal tidak ditemukan: $name"
                }
                & robocopy.exe $sourcePath (Join-Path $extensions $name) /E /XJ /NFL /NDL /NJH /NJS /NP
                if ($LASTEXITCODE -gt 7) { throw "Penyalinan ekstensi $name gagal (kode $LASTEXITCODE)." }
            }
        }
        { $_ -in 'code', 'extensions' } {
            $code = Join-Path $env:USERPROFILE 'AppData\Local\Programs\Microsoft VS Code\bin\code.cmd'
            if (-not (Test-Path -LiteralPath $code)) {
                throw 'CLI VS Code tidak ditemukan di instalasi pengguna.'
            }
            $userData = Join-Path $profileRoot 'user-data'
            New-Item -ItemType Directory -Force -Path $userData, $extensions, $environment.APPDATA, $environment.LOCALAPPDATA, $environment.VSCODE_CRASH_REPORTER_DIRECTORY | Out-Null
            $codeArguments = @('--user-data-dir', $userData, '--extensions-dir', $extensions, '--disable-telemetry')
            if ($Action -eq 'extensions') { $codeArguments += @('--list-extensions', '--show-versions') }
            else { $codeArguments += @('--new-window', $project) }
            & $code @codeArguments
            if ($LASTEXITCODE -ne 0) { throw "CLI VS Code gagal (kode $LASTEXITCODE)." }
        }
    }
}
finally {
    foreach ($name in $previous.Keys) {
        [Environment]::SetEnvironmentVariable($name, $previous[$name], 'Process')
    }
    Pop-Location
}
