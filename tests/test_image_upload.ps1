$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $repoRoot

$envPath = Join-Path $repoRoot ".env"
if (-not (Test-Path $envPath)) {
    throw "Missing .env file at $envPath"
}

$keyLine = Get-Content $envPath | Where-Object { $_ -match '^\s*TEST_API_KEY\s*=' } | Select-Object -First 1
if (-not $keyLine) {
    throw "TEST_API_KEY is not set in $envPath"
}
$apiKey = ($keyLine -replace '^\s*TEST_API_KEY\s*=\s*', '').Trim().Trim('"').Trim("'")
if (-not $apiKey) {
    throw "TEST_API_KEY is empty in $envPath"
}

$server = $null
try {
    $server = Start-Process -FilePath "uv" `
        -ArgumentList @("run", "python", "-m", "src.sivalert.API.start_api") `
        -WorkingDirectory $repoRoot `
        -PassThru

    $deadline = (Get-Date).AddSeconds(30)
    $ready = $false
    while ((Get-Date) -lt $deadline) {
        if ($server.HasExited) {
            throw "The API server exited before becoming ready."
        }
        try {
            Invoke-WebRequest -Uri "http://localhost/health" -TimeoutSec 2 | Out-Null
            $ready = $true
            break
        }
        catch {
            Start-Sleep -Milliseconds 500
        }
    }
    if (-not $ready) {
        throw "The API server did not become ready within 30 seconds."
    }

    & curl.exe -X POST "http://localhost/image-upload" `
        -F "api_key=$apiKey" `
        -F "file=@tests/test_image.jpg"
    if ($LASTEXITCODE -ne 0) {
        throw "curl.exe failed with exit code $LASTEXITCODE"
    }
}
finally {
    if ($server -and -not $server.HasExited) {
        & taskkill.exe /PID $server.Id /T /F | Out-Null
    }
}
