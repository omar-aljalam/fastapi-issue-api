from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
from fastapi import FastAPI

app = FastAPI()

app.middleware("http")(timing_middleware)
app.include_router(issues_router)