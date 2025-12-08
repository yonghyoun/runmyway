import json
import uvicorn
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import Security
from fastapi.security.api_key import APIKeyHeader
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Rum My Way")

# static 폴더 서빙
app.mount("/static", StaticFiles(directory="static"), name="static")

# templates 폴더 등록
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_index(request: Request):
    print('check')
    return templates.TemplateResponse("runmyway.html", {"request": request})


@app.get("/distance_check", response_class=HTMLResponse)
async def read_index(request: Request):
    print('check')
    return templates.TemplateResponse("distance_check.html", {"request": request})



if __name__ == '__main__':
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=9999,
        reload=True  # Flask debug=True 와 같은 역할
    )