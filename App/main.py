from fastapi import FastAPI, Depends, HTTPException, Request
from dotenv import load_dotenv
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded

from App.auth import get_current_user, create_token
from App.schemas import SectorResponse
from Services.search_service import fetch_sector_news
from Services.ai_service import analyze_sector
from utils.markdown_generator import generate_markdown

load_dotenv()

app = FastAPI(title="Trade Opportunities API")

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)


@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    raise HTTPException(status_code=429, detail="Rate limit exceeded")


@app.get("/token")
def get_token():
    return {"access_token": create_token({"user": "guest"})}


@app.get("/analyze/{sector}", response_model=SectorResponse)
@limiter.limit("5/minute")
async def analyze(sector: str, user=Depends(get_current_user)):
    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector name")

    news = await fetch_sector_news(sector)
    analysis = await analyze_sector(sector, news)
    markdown = generate_markdown(sector, analysis)

    return {
        "sector": sector,
        "report": markdown
    }
