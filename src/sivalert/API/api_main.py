from fastapi import FastAPI, HTTPException, Response, UploadFile, File, BackgroundTasks, Form
from fastapi.responses import JSONResponse
from asyncio import Queue
from sivalert.API.authentication import *
from sivalert.API.image_analysis import analyse_image

app: FastAPI = FastAPI()
image_queue: Queue[UploadFile] = Queue()
AI_MODEL: str = "qwen3-vl:2b"

@app.post("/image-upload")
async def file_upload(
    background_tasks: BackgroundTasks, # Permite a execução de tarefas em segundo plano
    api_key: str = Form(...), # Recebe a chave da API como um campo de formulário
    file: UploadFile = File(...), # Recebe o arquivo enviado como um campo de formulário
):
    if not file: # Verifica se o arquivo foi enviado
        raise HTTPException(
            status_code=400,
            detail="No file uploaded."
        )
        
    if not check_key(api_key):  # Verifica se a chave é válida
        raise HTTPException(
            status_code=403,
            detail="Please provide a valid API key."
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
    
    return JSONResponse(content={"status": "Success", "body": "File uploaded successfully."}, status_code=200)

@app.get("/health")
async def ping():
    return JSONResponse(content={"status": "Success", "body": "pong!"}, status_code=200)

@app.get("/dashboard")
async def webpage():
    with open("index.html", "r") as page:
        content = page.read()
    return Response(content=content, media_type="text/html")

@app.get("/")
async def redirect_to_dashboard():
    return Response(status_code=301, headers={"Location": "/dashboard"})

@app.get("/help")
async def api_docs():
    with open("docs.html", "r") as page:
        content = page.read()
    return Response(content=content, media_type="text/html")