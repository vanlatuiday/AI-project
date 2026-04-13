def calculate_basic_metrics(height_cm: float, weight_kg: float, age: int, gender: str):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)

    gender_lower = gender.strip().lower()

    if gender_lower == "male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    elif gender_lower == "female":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age

    tdee = bmr * 1.375

    if bmi < 18.5:
        body_status = "Thiếu cân"
    elif bmi < 25:
        body_status = "Bình thường"
    elif bmi < 30:
        body_status = "Thừa cân"
    else:
        body_status = "Béo phì"

    return {
        "bmi": round(bmi, 2),
        "bmr": round(bmr, 2),
        "tdee": round(tdee, 2),
        "body_status": body_status
    }
