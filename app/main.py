from fastapi import FastAPI, Depends
from .routers import tasks
from .deps import get_db
from sqlalchemy import text

app = FastAPI()
app.include_router(tasks.router)

@app.get("/healthz")
def health(db=Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status":"ok"}
