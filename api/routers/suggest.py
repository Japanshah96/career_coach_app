from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/suggest/bullets", tags=["suggest"])

class BulletsIn(BaseModel):
    role: str
    achievements: list[str] = []

class BulletsOut(BaseModel):
    bullets: list[str]

@router.post("", response_model=BulletsOut)
async def bullets(inb: BulletsIn):
    # Simple templating; replace later with LLM or pattern lib
    outs = [f"Led {a} which resulted in measurable impact (↑ performance, ↓ cost)." for a in inb.achievements[:5]]
    return {"bullets": outs}
