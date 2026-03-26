from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Student CSV API",
    description="API to fetch and filter student data from CSV",
    version="1.0.0"
)

# Include routes
app.include_router(router)


# Health check (optional but recommended)
@app.get("/")
def home():
    return {"message": "API is running 🚀"}