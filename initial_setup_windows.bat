@echo off
setlocal

pushd "%~dp0" || exit /b 1

where uv >nul 2>&1
if errorlevel 1 (
    where winget >nul 2>&1 || (
        echo Error: winget is required to install uv.
        exit /b 1
    )

    winget install --id astral-sh.uv --exact --accept-package-agreements --accept-source-agreements
    if errorlevel 1 (
        echo Error: uv installation failed.
        exit /b 1
    )

    where uv >nul 2>&1
    if errorlevel 1 (
        echo uv was installed but is not available in PATH. Restart your terminal and run this script again.
        exit /b 1
    )
)

uv sync
set "UV_ERROR=%ERRORLEVEL%"
popd
exit /b %UV_ERROR%