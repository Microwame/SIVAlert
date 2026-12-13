# SIVAlert

 Sistema Inteligente de Vigilância e Alerta

## API

### Como iniciar a API

1. Instale o python 3.15 em <https://python.org/downloads>

2. Instale o uv com este comando no MacOS/Linux:

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    na powershell:

    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

3. Abre a pasta na shell e faz este comando para descarregar os pacotes:

    ```bash
    uv sync
    ```

4. Inicia o servidor iniciando o script "start.py":

    ```bash
    uv run src/sivalert/API/start.py
    ```

O servidor irá iniciar na porta padrão de http (80)  
Para ir ao painel vá a <http://127.0.0.1/dashboard>  
Documentação estará em <http://127.0.0.1/help>
