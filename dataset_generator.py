import random
import pandas as pd

rows = []

for _ in range(1000):

    # Marks
    math = random.randint(35, 100)
    science = random.randint(35, 100)
    biology = random.randint(35, 100)
    english = random.randint(35, 100)
    computer = random.randint(35, 100)

    # Interests
    tech = random.randint(0, 10)
    medical = random.randint(0, 10)
    business = random.randint(0, 10)
    creative = random.randint(0, 10)
    govt = random.randint(0, 10)

    # Aptitude
    logical = random.randint(0, 10)
    memory = random.randint(0, 10)
    communication = random.randint(0, 10)
    creativity = random.randint(0, 10)
    leadership = random.randint(0, 10)

    # Preferences
    financial = random.choice(["low", "medium", "high"])
    study = random.choice(["theory", "practical", "mixed"])
    stress = random.choice(["low", "medium", "high"])

    # Decision logic
    if math > 75 and science > 70 and tech >= 6:
        stream = "Science_PCM"
        career = "Engineering"
        scope = "High"
    elif biology > 70 and medical >= 6:
        stream = "Science_PCB"
        career = "Medical"
        scope = "High"
    elif communication >= 6 and business >= 6:
        stream = "Commerce"
        career = "Business"
        scope = "High"
    elif creativity >= 6 and creative >= 6:
        stream = "Arts"
        career = "Design"
        scope = "Medium"
    elif govt >= 6:
        stream = "Arts"
        career = "Civil_Services"
        scope = "Stable"
    else:
        stream = "Commerce"
        career = "General"
        scope = "Medium"

    rows.append([
        math, science, biology, english, computer,
        tech, medical, business, creative, govt,
        logical, memory, communication, creativity, leadership,
        financial, study, stress,
        stream, career, scope
    ])

columns = [
    "math","science","biology","english","computer",
    "interest_tech","interest_medical","interest_business",
    "interest_creative","interest_govt",
    "logical","memory","communication","creativity","leadership",
    "financial","study_pref","stress",
    "recommended_stream","career_area","future_scope"
]

df = pd.DataFrame(rows, columns=columns)
df.to_csv("career_guidance_10th.csv", index=False)

print("✅ Dataset created successfully")
