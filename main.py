from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.schemas import DashboardRequest, DashboardResponse
from src.agent import generate_dashboard
from src.utils import parse_json
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Instant Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_ui():
    return FileResponse("static/index.html")

@app.post("/generate", response_model=DashboardResponse)
async def generate(req: DashboardRequest):
    try:
        parsed_json = parse_json(req.json_input)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    html_output = await generate_dashboard(parsed_json, req.prompt)
    return {"html": html_output}
