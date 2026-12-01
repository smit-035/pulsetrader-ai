from fastapi import FastAPI
from app.routes.market_routes import router as market_router
from app.routes.trend_routes import router as trend_router
from app.routes.predict import router as predict_router
from app.scheduler import start_scheduler

app = FastAPI(
    title="Market Trend Analysis API",
    version="1.0.0"
)

@app.on_event("startup")
def startup_event():
    start_scheduler()

app.include_router(market_router, prefix="/api")
app.include_router(trend_router, prefix="/api")
app.include_router(predict_router, prefix="/api")

