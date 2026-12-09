from fastapi import FastAPI, HTTPException, Response, UploadFile, File
from sivalert.Ollama.analisar import analisar

app = FastAPI()

@app.post("/image-upload")
async def file_upload(file: UploadFile = File(...)):
    if not file:                    # Verifica se o arquivo foi enviado
        raise HTTPException(
            status_code=400,
            detail="No file uploaded."
        )

    if file.content_type not in ["image/jpeg", "image/png"]: # Verifica se o tipo de arquivo é JPEG ou PNG
        raise HTTPException(
            status_code=415,
            detail="Invalid file type. Only JPEG and PNG are allowed."
        )

    if file.size is not None and file.size > 5 * 1024 * 1024:               # Limite 5 Megabytes
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the limit of 5 MB."
        )

    resposta_da_llm = await analisar(
        modelo="qwen3-vl:2b",
        imagem=await file.read(),
    )

    if resposta_da_llm is None:
        return {
            "didReply": False,
            "response": "None",
        }

    return {
        "didReply": True,
        "response": resposta_da_llm,
    }

@app.get("/health")
async def ping():
    return Response(content={"status": "online"}, media_type="application/json")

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