from ollama import chat
from pydantic import BaseModel

class Problema(BaseModel):
    Problema: bool
    Descrição: str

def analisar(model, imagem):
    chat = {
        "role": "user",
        "content": "Analisa esta imagem e responde em português.",
        "images": [imagem]
    }
    
    resposta = chat(
        model=model,
        messages=chat,
        stream=False,
        format=Problema.model_json_schema(),
    )

    texto = Problema.model_validate_json(resposta.message.content)

    return texto