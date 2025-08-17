from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
# from backend.scoring import score_row
# from .scoring import score_row

app = FastAPI()

class Lead(BaseModel):
    company: str | None = None
    industry: str | None = None
    employees: int | None = None
    revenue_est: float | None = None
    city: str | None = None
    state: str | None = None
    linkedin_last_post_days: int | None = None
    email: str | None = None
    website_alive: bool | None = None

@app.get("/health")
def health(): return {"ok": True}

@app.post("/score")
def score(leads: List[Lead]):
    out = []
    for ld in leads:
        s, tier, why = score_row(ld.dict())
        out.append({**ld.dict(), "score": s, "tier": tier, "why": why})
    return {"items": out}
