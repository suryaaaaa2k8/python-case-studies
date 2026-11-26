# Student Academic Risk Classification

students = [
    ("Aarav", 78, 88, 82),
    ("Diya", 35, 68, 42),
    ("Kiran", 52, 80, 45),
    ("Meera", 91, 95, 90),
    ("Rahul", 28, 62, 30),
    ("Ananya", 64, 72, 58)
]

print("STUDENT ACADEMIC RISK CLASSIFICATION")
print("-----------------------------------")

risk_count = 0
attention_count = 0
safe_count = 0

for name, marks, attendance, lab_score in students:

    risk_factors = []

    if marks < 40:
        risk_factors.append("Low Marks")

    if attendance < 75:
        risk_factors.append("Low Attendance")

    if lab_score < 50:
        risk_factors.append("Low Lab Score")

    if len(risk_factors) >= 2:
        category = "Academic Risk"
        risk_count += 1

    elif len(risk_factors) == 1:
        category = "Needs Attention"
        attention_count += 1

    else:
        category = "Safe"
        safe_count += 1

    factors = ", ".join(risk_factors) if risk_factors else "None"

    print(f"{name}: {category} | Risk Factors: {factors}")

print("\nSUMMARY")
print("-------")
print(f"Academic Risk: {risk_count}")
print(f"Needs Attention: {attention_count}")
print(f"Safe: {safe_count}")