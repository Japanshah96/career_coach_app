from fastapi import FastAPI
from routers import resume, jd, match, suggest, plan
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Career Coach API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)
app.include_router(resume.router)
app.include_router(jd.router)
app.include_router(match.router)
app.include_router(suggest.router)
app.include_router(plan.router)
