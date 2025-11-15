from fastapi import APIRouter
from pydantic import BaseModel
from ..core.scorer import fit_score

router = APIRouter(prefix="/match", tags=["match"])

class Skill(BaseModel):
    id: str
    name: str

class ResumeObj(BaseModel):
    text: str
    skills: list[Skill]

class JDObj(BaseModel):
    text: str
    skills_required: list[Skill]
    skills_optional: list[Skill] = []

class MatchOut(BaseModel):
    fit_score: float
    gaps: dict
    explanation: str

@router.post("", response_model=MatchOut)
async def match(resume: ResumeObj, jd: JDObj):
    r_ids = {s.id for s in resume.skills}
    req_ids = [s.id for s in jd.skills_required]
    opt_ids = [s.id for s in jd.skills_optional]

    overlap = len(r_ids.intersection(req_ids+opt_ids)) / max(1, len(set(req_ids+opt_ids)))
    seniority = 0.5  # TODO: compute from verbs/years

    score = fit_score(resume.text, jd.text, overlap, seniority)
    critical_gaps = [sid for sid in req_ids if sid not in r_ids]
    optional_gaps = [sid for sid in opt_ids if sid not in r_ids]
    return {
        "fit_score": score,
        "gaps": {"critical": critical_gaps, "optional": optional_gaps},
        "explanation": "Weighted overlap+similarity+seniority."
    }
