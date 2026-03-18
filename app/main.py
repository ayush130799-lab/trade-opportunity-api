from fastapi import FastAPI, Depends, Request
from app.data_fetcher import fetch_sector_news
from app.ai_analysis import generate_analysis
from fastapi.responses import PlainTextResponse
from fastapi import Depends
from app.auth import verify_api_key
from slowapi.middleware import SlowAPIMiddleware
from app.rate_limiter import limiter

app = FastAPI()
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.get("/")
def home():
    return {"message": "Trade Opportunities API running"}

@limiter.limit("5/minute")
@app.get("/analyze/{sector}")
async def analyze_sector(request: Request,sector: str, api_key: str = Depends(verify_api_key)):

    try:
        # Step 1: Fetch sector news
        news = fetch_sector_news(sector)

        # Step 2: Generate AI analysis
        report = generate_analysis(sector, news)

        return PlainTextResponse(report)

    except Exception as e:
        return {"error": str(e)}