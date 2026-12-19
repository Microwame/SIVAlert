# SIVAlert

Sistema Inteligente de Vigilância e Alerta

## API

### Instalação

Começa por clonar o repositório e entrar na pasta:

```bash
git clone https://github.com/Microwame/SIVAlert.git
cd SIVAlert
```

Depois escolhe **uma** das opções: instalação automática ou manual.

#### Opção A: Instalação automática

Executa o script correspondente ao teu sistema operativo.

##### **Windows (PowerShell)**

```powershell
.\initial_setup_windows.bat
```

##### **macOS/Linux**

```bash
chmod +x initial_setup_mac_linux.sh
./initial_setup_mac_linux.sh
```

#### Opção B: Instalação manual

1. Instala o [Python 3.15](https://www.python.org/downloads/).

2. Instala o [uv](https://docs.astral.sh/uv/):

    **Windows (PowerShell)**

    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    **macOS/Linux**

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

3. Fecha e volta a abrir o terminal, regressa à pasta do projeto e instala as dependências:

    ```bash
    uv sync
    ```

### Iniciar o servidor

```bash
uv run src/sivalert/API/start.py
```

O servidor usa a porta HTTP predefinida (80).

| Página | Endereço |
| --- | --- |
| Painel | <http://127.0.0.1/dashboard> |
| Documentação | <http://127.0.0.1/help> |
