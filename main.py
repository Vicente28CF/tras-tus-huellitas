from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="Tras tus Huellitas API")


@app.get("/", include_in_schema=False)
def pagina_principal():
    return FileResponse(Path(__file__).parent / "frontend" / "index.html")
