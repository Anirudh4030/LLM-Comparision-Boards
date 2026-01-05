import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from models import PromptRequest
from Services.openai_service import call_openai
from Services.gemini_service import call_gemini
from Services.claude_service import call_claude

app = FastAPI()

# Mount static files so `/static/*` serves the `Frontend/static/` directory
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "Frontend" / "static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def serve_index():
    index_file = Path(__file__).parent / "Frontend" / "index.html"
    return FileResponse(index_file)
@app.post("/compare")
async def compare_llms(data: PromptRequest):
    prompt=data.prompt

    
    results = await asyncio.gather(
        call_openai(prompt),
        call_gemini(prompt),
        call_claude(prompt)
    )
    return {
        "openai": results[0],
        "gemini": results[1],
        "claude": results[2]
    }