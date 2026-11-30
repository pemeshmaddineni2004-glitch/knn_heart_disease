import pickle
import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)

# Load trained KNN model
with open("KNN_MODEL.pkl", "rb") as f:
    model = pickle.load(f)


@app.route("/")
def fun():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def prediction():

    # 1. Age
    age = float(request.form["age"])

    # 2. Blood Pressure
    blood_pressure = float(request.form["blood_pressure"])

    # 3. Cholesterol Level
    cholesterol = float(request.form["cholesterol"])

    # 4. Exercise Habits
    exercise = int(request.form["exercise"])

    # 5. Smoking
    smoking = int(request.form["smoking"])

    # 6. Family Heart Disease
    family_heart = int(request.form["family_heart"])

    # 7. Diabetes
    diabetes = int(request.form["diabetes"])

    # 8. BMI
    bmi = float(request.form["bmi"])

    # 9. High Blood Pressure
    high_bp = int(request.form["high_bp"])

    # 10. Low HDL Cholesterol
    low_hdl = int(request.form["low_hdl"])

    # 11. High LDL Cholesterol
    high_ldl = int(request.form["high_ldl"])

    # 12. Alcohol Consumption
    alcohol = int(request.form["alcohol"])

    # 13. Stress Level
    stress = int(request.form["stress"])

    # 14. Sleep Hours
    sleep_hours = float(request.form["sleep_hours"])

    # 15. Sugar Consumption
    sugar = int(request.form["sugar"])

    # 16. Triglyceride Level
    triglyceride = float(request.form["triglyceride"])

    # 17. Fasting Blood Sugar
    fasting_blood_sugar = float(
        request.form["fasting_blood_sugar"]
    )

    # 18. CRP Level
    crp = float(request.form["crp"])


    # ------------------------------------------------
    # 18 INPUT FEATURES
    # ------------------------------------------------

    features = np.array([[
        age,
        blood_pressure,
        cholesterol,
        exercise,
        smoking,
        family_heart,
        diabetes,
        bmi,
        high_bp,
        low_hdl,
        high_ldl,
        alcohol,
        stress,
        sleep_hours,
        sugar,
        triglyceride,
        fasting_blood_sugar,
        crp
    ]])

    print("Input shape:", features.shape)

    # Prediction
    result = model.predict(features)[0]

    print("Prediction:", result)


    # ------------------------------------------------
    # CLASSIFICATION RESULT
    # ------------------------------------------------

    if result == 0:

        prediction_text = (
            "Patient has no heart disease"
        )

    else:

        prediction_text = (
            "Patient is having heart disease"
        )


    return render_template(
        "index.html",
        prediction_text=prediction_text
    )


if __name__ == "__main__":
    app.run(debug=True)