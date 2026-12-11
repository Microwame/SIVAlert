from fastapi import FastAPI, HTTPException, Response, UploadFile, File, BackgroundTasks
from sivalert.Ollama.analisar import analisar
from asyncio import Queue

app: FastAPI = FastAPI()
image_queue: Queue[UploadFile] = Queue()
AI_MODEL = "qwen3-vl:2b"

@app.post("/image-upload")
async def file_upload(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
):
    if not file:                                            # Verifica se o arquivo foi enviado
        raise HTTPException(
            status_code=400,
            detail="No file uploaded."
        )

    if file.content_type not in ["image/jpeg", "image/png"]: # Verifica se o tipo de arquivo é JPEG ou PNG
        raise HTTPException(
            status_code=415,
            detail="Invalid file type. Only JPEG and PNG are allowed."
        )

    if file.size is not None and file.size > 5 * 1024 * 1024:   # Limite 5 Megabytes
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the limit of 5 MB."
        )
        
    await image_queue.put(file) # Insere a foto na fila para processamento
    
    background_tasks.add_task(analyse_image, AI_MODEL, image_queue)   # Inicia o processamento da imagem em segundo plano
    
    return Response(content={"status": "Success", "body": "File uploaded successfully."}, media_type="application/json")

@app.get("/health")
async def ping():
    return Response(content={"status": "Success", "body": "pong!"}, media_type="application/json")

@app.get("/dashboard")
async def webpage():
    with open("index.html", "r") as f:
        content = f.read()
    return Response(content=content, media_type="text/html")

@app.get("/")
async def redirect_to_dashboard():
    return Response(status_code=301, headers={"Location": "/dashboard"})

@app.get("/help")
async def api_docs():
    with open("docs.html", "r") as f:
        content = f.read()
    return Response(content=content, media_type="text/html")

async def analyse_image(model: str, queue: Queue):
    while queue.qsize() > 0:
        file = await queue.get()
        result = await analisar(model, file)
        queue.task_done()
        with open("test.log", "a") as log_file:
            log_file.write(f"Processed file: {file.filename}, Result: {result}\n")