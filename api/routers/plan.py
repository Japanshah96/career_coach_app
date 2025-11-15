from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/plan/30day", tags=["plan"])

class PlanIn(BaseModel):
    gaps: list[str]
    role: str
    hours_per_day: int = 1

class PlanOut(BaseModel):
    days: list[dict]

@router.post("", response_model=PlanOut)
async def plan(inb: PlanIn):
    days=[]
    for d in range(1,31):
        phase = "Fundamentals" if d<=7 else ("Project" if d<=21 else "Polish")
        tasks=[f"{phase}: Study/practice {g}" for g in inb.gaps[:3]]
        days.append({"day": d, "tasks": tasks})
    return {"days": days}
