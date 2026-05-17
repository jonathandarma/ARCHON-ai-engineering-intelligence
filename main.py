from fastapi import FastAPI
from routes.assistant import router as assistant_router
from routes.impact import router as impact_router

app = FastAPI(title="ARCHON API")

app.include_router(assistant_router)
app.include_router(impact_router)

@app.get("/")
def root():
    return {"message": "ARCHON backend running"}
