from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import pandas as pd
import io
import httpx

app = FastAPI(title="XiricroStats API")

matches_db = []

@app.get("/")
def home():
    return {"message": "🚀 XiricroStats API está online!"}

@app.post("/upload-planilha")
async def upload_planilha(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        df = pd.read_excel(io.BytesIO(contents))
        dados = df.to_dict(orient="records")
        matches_db.extend(dados)
        return {"message": f"{len(dados)} partidas salvas com sucesso."}
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})

@app.get("/matches")
def listar_partidas():
    return {"matches": matches_db}

@app.get("/sofascore/{team}")
def sofascore_dados(team: str):
    try:
        url = f"https://api.sofascore.com/api/v1/team/{team}/events/last/0"
        r = httpx.get(url)
        return r.json()
    except Exception as e:
        return {"error": str(e)}
