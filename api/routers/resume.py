from fastapi import APIRouter, UploadFile, File, Form
from pydantic import BaseModel
from ..core.extract import extract_skills
import io

router = APIRouter(prefix="/analyze/resume", tags=["resume"])

class ResumeOut(BaseModel):
    text: str
    skills: list[dict]
    years_exp: float | None = None

@router.post("", response_model=ResumeOut)
async def analyze_resume(file: UploadFile | None = File(None), text: str = Form(None)):
    if file:
        content = (await file.read()).decode(errors="ignore")
    else:
        content = text or ""
    skills = extract_skills(content)
    # TODO: add years_exp heuristic
    return {"text": content, "skills": skills, "years_exp": None}
