@echo off
setlocal

rem Mantem igual ao SIVALERT_MODEL usado pela API
if "%SIVALERT_MODEL%"=="" set "SIVALERT_MODEL=qwen3-vl:2b"

pushd "%~dp0" || exit /b 1

where uv >nul 2>&1
if errorlevel 1 (
    where winget >nul 2>&1 || (
        echo Error: winget is required to install uv.
        popd
        exit /b 1
    )

    winget install --id astral-sh.uv --exact --accept-package-agreements --accept-source-agreements
    if errorlevel 1 (
        echo Error: uv installation failed.
        popd
        exit /b 1
    )

    where uv >nul 2>&1
    if errorlevel 1 (
        echo uv was installed but is not available in PATH. Restart your terminal and run this script again.
        popd
        exit /b 1
    )
)

uv sync
set "SETUP_ERROR=%ERRORLEVEL%"

rem Ollama e opcional: avisa, mas nao falha o setup.
where ollama >nul 2>&1
if errorlevel 1 (
    echo Aviso: Ollama nao encontrado. Instala em https://ollama.com/download
    echo Depois corre: ollama pull %SIVALERT_MODEL%
) else (
    ollama list >nul 2>&1
    if errorlevel 1 (
        echo Aviso: o servidor Ollama nao esta a responder. Abre a aplicacao Ollama
        echo e depois corre: ollama pull %SIVALERT_MODEL%
    ) else (
        echo A descarregar o modelo %SIVALERT_MODEL% ^(pode demorar^)...
        ollama pull %SIVALERT_MODEL%
        if errorlevel 1 echo Aviso: falha ao descarregar %SIVALERT_MODEL%. Corre "ollama pull %SIVALERT_MODEL%" manualmente.
    )
)

popd
exit /b %SETUP_ERROR%
