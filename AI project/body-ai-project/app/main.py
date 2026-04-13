from fastapi import FastAPI
from app.routes.analyze import router as analyze_router

app = FastAPI(
    title="Body AI Project",
    description="AI hỗ trợ phân tích vóc dáng từ ảnh và chỉ số cá nhân",
    version="1.0.0"
)

app.include_router(analyze_router)


@app.get("/")
def root():
    return {"message": "Body AI API is running"}
