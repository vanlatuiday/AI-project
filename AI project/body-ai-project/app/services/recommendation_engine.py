def generate_recommendations(basic_metrics: dict, pose_features: dict, goal: str):
    recommendations = []

    bmi = basic_metrics.get("bmi", 0)
    body_status = basic_metrics.get("body_status", "")
    shoulder_slope = pose_features.get("shoulder_slope", 0) if pose_features else 0

    recommendations.append(f"Tình trạng cơ bản hiện tại: {body_status}")

    if bmi < 18.5:
        recommendations.append("Nên tăng cường dinh dưỡng hợp lý và bổ sung bài tập tăng cơ nhẹ.")
    elif bmi < 25:
        recommendations.append("Nên duy trì chế độ ăn cân bằng và vận động đều đặn.")
    elif bmi < 30:
        recommendations.append("Nên kiểm soát khẩu phần ăn và tăng cường hoạt động thể chất.")
    else:
        recommendations.append("Nên tham khảo chuyên gia để có lộ trình kiểm soát cân nặng phù hợp.")

    if shoulder_slope > 0.03:
        recommendations.append("Phát hiện vai có dấu hiệu lệch nhẹ, nên bổ sung bài tập cải thiện tư thế.")

    goal_lower = goal.strip().lower()
    if goal_lower == "giam can":
        recommendations.append("Ưu tiên thâm hụt calo nhẹ và duy trì cardio mức vừa.")
    elif goal_lower == "giu dang":
        recommendations.append("Nên duy trì mức calo gần TDEE và tập luyện đều.")
    elif goal_lower == "tang can":
        recommendations.append("Nên tăng calo hợp lý và ưu tiên bài tập kháng lực.")

    return recommendations
