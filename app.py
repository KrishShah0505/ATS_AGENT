from fastapi import FastAPI, UploadFile, File, Form
import json

from parser import parse_resume
from groq_agent import ats_score, enhance_resume
from template import build_latex
from generator import generate_files
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles


app = FastAPI()
@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html", encoding="utf-8") as f:
        return f.read()



@app.post("/build-resume")
async def build_resume(
    resume: UploadFile = File(None),
    manual_data: str = Form(None)
):

    # STEP 1 — Input
    if resume:
        content = await resume.read()
        data = parse_resume(resume.filename, content)

    elif manual_data:
        data = json.loads(manual_data)

    else:
        return {"error": "No input provided"}

    # STEP 2 — ATS Score (via Groq)
    initial_score = ats_score(data)

    # STEP 3 — AI Enhancement
    enhanced = enhance_resume(data)

    # STEP 4 — ATS Score again
    final_score = ats_score(enhanced)

    # STEP 5 — Template
    latex = build_latex(enhanced)

    # STEP 6 — Generate files
    files = generate_files(latex, enhanced)

    return {
        "initial_score": initial_score,
        "final_score": final_score,
        "enhanced": enhanced,
        "files": files
    }
