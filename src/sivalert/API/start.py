import os

from dotenv import load_dotenv
from uvicorn import Config, Server

load_dotenv()  # tem de vir antes dos os.getenv

config = Config(
    "sivalert.API.api_main:app",
    host=os.getenv("SIVALERT_HOST", "0.0.0.0"),
    port=int(os.getenv("SIVALERT_PORT", "80")),
    log_level=os.getenv("SIVALERT_LOG_LEVEL", "info"),
)
server = Server(config)
server.run()
