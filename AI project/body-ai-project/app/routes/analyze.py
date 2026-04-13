from fastapi import APIRouter, File, Form, UploadFile, HTTPException
from app.services.body_metrics import calculate_basic_metrics
from app.services.pose_extractor import extract_pose_features
from app.services.recommendation_engine import generate_recommendations

router = APIRouter(prefix="/analyze", tags=["Analyze"])


@router.post("/")
async def analyze_body(
    image: UploadFile = File(...),
    height_cm: float = Form(...),
    weight_kg: float = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    goal: str = Form(...)
):
    if not image.content_type or not image.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File phải là ảnh")

    image_bytes = await image.read()

    basic_metrics = calculate_basic_metrics(
        height_cm=height_cm,
        weight_kg=weight_kg,
        age=age,
        gender=gender
    )

    pose_features = extract_pose_features(image_bytes)

    recommendations = generate_recommendations(
        basic_metrics=basic_metrics,
        pose_features=pose_features,
        goal=goal
    )

    return {
        "basic_metrics": basic_metrics,
        "pose_features": pose_features,
        "recommendations": recommendations,
        "warning": "Kết quả chỉ mang tính tham khảo, không thay thế tư vấn y khoa."
    }
