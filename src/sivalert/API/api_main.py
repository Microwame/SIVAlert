import asyncio
from enum import Enum

import anyio
from fastapi import (
    BackgroundTasks,
    FastAPI,
    File,
    Form,
    HTTPException,
    Response,
    UploadFile,
)
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from sivalert.API.authentication import *
from sivalert.API.image_analysis import analyse_image

app: FastAPI = FastAPI()
image_queue: asyncio.Queue[UploadFile] = asyncio.Queue()
AI_MODEL: str = "qwen3-vl:2b"
UPLOAD_FILE = File(...)


class ResponseModel(BaseModel):
    status: str
    body: str


class ImageFormats(str, Enum):
    jpeg = "image/jpeg"
    jpg = "image/jpg"
    png = "image/png"
    gif = "image/gif"
    webp = "image/webp"
    bmp = "image/bmp"
    tiff = "image/tiff"
    svg = "image/svg+xml"


allowed_imageformats: set[ImageFormats] = {
    ImageFormats.jpeg,
    ImageFormats.jpg,
    ImageFormats.png,
    ImageFormats.webp,
    ImageFormats.bmp,
    ImageFormats.gif,
}


@app.post("/image-upload")
async def file_upload(
    background_tasks: BackgroundTasks,  # Permite a execução de tarefas em segundo plano
    api_key: str = Form(...),  # Recebe a chave da API como um campo de formulário
    file: UploadFile = UPLOAD_FILE,  # Recebe o arquivo enviado como um campo de formulário
):
    if not file:  # Verifica se o arquivo foi enviado
        raise HTTPException(status_code=400, detail="No file uploaded.")

    if not check_key(api_key):  # Verifica se a chave é válida
        raise HTTPException(status_code=403, detail="Please provide a valid API key.")

    if (
        file.content_type not in allowed_imageformats
    ):  # Verifica se o tipo de arquivo é compatível com modelos de visão
        raise HTTPException(
            status_code=415,
            detail="Invalid file type. Only JPEG, PNG, WebP, BMP, and GIF are allowed.",
        )

    if file.size is not None and file.size > 5 * 1024 * 1024:  # Limite 5 Megabytes
        raise HTTPException(
            status_code=413, detail="File size exceeds the limit of 5 MB."
        )

    await image_queue.put(file)  # Insere a foto na fila para processamento

    background_tasks.add_task(
        analyse_image, AI_MODEL, image_queue
    )  # Inicia o processamento da imagem em segundo plano

    return JSONResponse(
        content=ResponseModel(
            status="Success", body="File uploaded successfully."
        ).model_dump(mode="json"),
        status_code=200,
    )


@app.get("/health")
async def ping():
    return JSONResponse(
        content=ResponseModel(
            status="Success", body="Ping Pong worked! Server online!"
        ).model_dump(mode="json"),
        status_code=200,
    )


@app.get("/dashboard")
async def webpage():
    async with await anyio.open_file("index.html", "r") as page:
        content = await page.read()
    return Response(content=content, media_type="text/html")


@app.get("/")
async def redirect_to_dashboard():
    return Response(status_code=301, headers={"Location": "/dashboard"})


@app.get("/help")
async def api_docs():
    async with await anyio.open_file("docs.html", "r") as page:
        content = await page.read()
    return Response(content=content, media_type="text/html")
