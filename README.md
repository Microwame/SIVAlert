# SIVAlert

 Sistema Inteligente de Vigilância e Alerta

## API

### Setup inicial

#### Setup automático

- Clona o repositório e executa o script, com base no teu sistema operativo, `initial_setup_windows.bat` para windows e `initial_setup_mac_linux.sh` para MacOS/Linux

    ```bash
        git clone https://github.com/Microwame/SIVAlert.git
        cd SIVAlert
        ./<ficheiro de setup>
    ```

#### Setup manual

1. Instale o python 3.15 em <https://python.org/downloads>

2. Instale o uv com este comando:

    MacOS/Linux:

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    Windows:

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
