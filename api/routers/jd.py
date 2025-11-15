from fastapi import APIRouter
from pydantic import BaseModel
from ..core.extract import extract_skills

router = APIRouter(prefix="/analyze/jd", tags=["jd"])

class JDIn(BaseModel):
    text: str

class JDOut(BaseModel):
    text: str
    skills_required: list[dict]
    skills_optional: list[dict] = []

@router.post("", response_model=JDOut)
async def analyze_jd(payload: JDIn):
    skills = extract_skills(payload.text)
    # naive split: first half required, second optional (replace with rules)
    mid = max(1, len(skills)//2)
    return {"text": payload.text, "skills_required": skills[:mid], "skills_optional": skills[mid:]}
