#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"

MODEL="${SIVALERT_MODEL:-qwen3-vl:2b}"

if ! command -v uv >/dev/null 2>&1; then
    if ! command -v curl >/dev/null 2>&1; then
        echo "Error: curl is required to install uv." >&2
        exit 1
    fi

    curl -LsSf https://astral.sh/uv/install.sh | sh

    export PATH="$HOME/.local/bin:$PATH"

    if ! command -v uv >/dev/null 2>&1; then
        echo "uv was installed but is not available in PATH. Restart your terminal and run this script again." >&2
        exit 1
    fi
fi

uv sync

# Ollama é opcional para o setup: avisa, mas não falha.
if ! command -v ollama >/dev/null 2>&1; then
    echo "Aviso: Ollama nao encontrado. Instala em https://ollama.com/download" >&2
    echo "Depois corre: ollama pull $MODEL" >&2
elif ! ollama list >/dev/null 2>&1; then
    echo "Aviso: o servidor Ollama nao esta a responder. Corre 'ollama serve' num terminal" >&2
    echo "e depois: ollama pull $MODEL" >&2
else
    echo "A descarregar o modelo $MODEL (pode demorar)..."
    ollama pull "$MODEL" || echo "Aviso: falha ao descarregar $MODEL. Corre 'ollama pull $MODEL' manualmente." >&2
fi
