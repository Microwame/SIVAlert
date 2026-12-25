from asyncio import Queue

from fastapi import UploadFile

from sivalert.Ollama.analisar import *

FALLBACK_RESPONSE: dict[str, bool | str] = {
    "didReply": False,
    "message": "No response from AI model.",
}


async def analyse_image(model: str, queue: Queue):  # Código temporário de teste
    while queue.qsize() > 0:
        file: UploadFile = await queue.get()
        result = (
            await analisar(
                modelo=model,
                imagem=await file.read(),
            )
            or FALLBACK_RESPONSE
        )
        if result != FALLBACK_RESPONSE:
            result = {"didReply": True, "message": result}
        queue.task_done()  # Marca a tarefa como concluída na fila
        with open("test.log", "a+") as log_file:
            log_file.write(f"Processed file: {file.filename}, Result: {result}\n")
