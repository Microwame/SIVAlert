from ollama import AsyncClient
from pydantic import BaseModel


class Problema(BaseModel):
    Problema: bool
    Descrição: str


async def analisar(modelo: str, imagem: bytes) -> Problema | None:
    prompt = {
        "role": "user",
        "content": "Analisa esta imagem dizendo se é um alerta ou não e responde em portugues.",
        "images": [imagem]
    }

    async with AsyncClient(timeout=600) as client:
        resposta = await client.chat(
            model=modelo,
            messages=[prompt],
            stream=False,
            format=Problema.model_json_schema(),
            options={"max_tokens": 500},
        )

    conteudo = resposta.message.content
    if conteudo is None:
        return None

    texto = Problema.model_validate_json(conteudo)

    return texto