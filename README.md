# ❤️ Heart Disease Prediction using Machine Learning

A Machine Learning web application that predicts whether a patient is likely to have **heart disease** based on various health-related parameters.

The model is built using **K-Nearest Neighbors (KNN)** and deployed as a web application using **Flask**.

## 🚀 Project Overview

This project takes patient health information such as age, blood pressure, cholesterol, BMI, exercise habits, smoking habits, diabetes, and other medical parameters as input.

The trained Machine Learning model processes these inputs and predicts:

- ✅ No Heart Disease
- ❤️ Heart Disease

## 🛠️ Technologies Used

- **Python**
- **NumPy**
- **Pandas**
- **Scikit-learn**
- **Flask**
- **HTML**
- **CSS**
- **Pickle**
- **K-Nearest Neighbors (KNN)**

## 📊 Machine Learning Model

The project uses a **KNeighborsClassifier** from Scikit-learn.

The model is trained using preprocessed patient health data.

Categorical features are converted into numerical values before training.

### Categorical Encoding

| Feature | Values |
|---|---|
| Exercise Habits | Low = 0, Medium = 1, High = 2 |
| Smoking | No = 0, Yes = 1 |
| Family Heart Disease | No = 0, Yes = 1 |
| Diabetes | No = 0, Yes = 1 |
| High Blood Pressure | No = 0, Yes = 1 |
| Alcohol Consumption | Low = 0, Medium = 1, High = 2 |
| Low HDL Cholesterol | No = 0, Yes = 1 |
| High LDL Cholesterol | No = 0, Yes = 1 |
| Stress Level | Low = 0, Medium = 1, High = 2 |
| Sugar Consumption | Low = 0, Medium = 1, High = 2 |

## 🔢 Input Features

The Flask application uses 18 input features:

1. Age
2. Blood Pressure
3. Cholesterol Level
4. Exercise Habits
5. Smoking
6. Family Heart Disease
7. Diabetes
8. BMI
9. High Blood Pressure
10. Low HDL Cholesterol
11. High LDL Cholesterol
12. Alcohol Consumption
13. Stress Level
14. Sleep Hours
15. Sugar Consumption
16. Triglyceride Level
17. Fasting Blood Sugar
18. CRP Level

**Gender is not used as an input feature in the final model.**

## 📁 Project Structure

```text
Heart-Disease-Prediction/
│
├── app.py
├── HEART_MODEL.pkl
├── heart_disease.csv
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Heart-Disease-Prediction
```

### 3. Install required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Flask application

```bash
python app.py
```

### 5. Open in browser

```text
http://127.0.0.1:5000/
```

## 🧠 Prediction Flow

```text
User enters health information
          ↓
      Flask App
          ↓
Input preprocessing
          ↓
   KNN ML Model
          ↓
     Prediction
       ↙     ↘
No Heart    Heart
Disease     Disease
```

## 🎯 Project Objective

The main objective of this project is to demonstrate how Machine Learning can be integrated with a Flask web application to create a simple health prediction system.

This project is developed for **educational and learning purposes** and should not be used as a substitute for professional medical diagnosis.

## 🔮 Future Improvements

- Improve model accuracy
- Add multiple Machine Learning algorithms
- Compare model performance
- Add model accuracy and evaluation metrics
- Improve UI/UX
- Deploy the application online
- Add prediction probability
- Add proper input validation

## 👨‍💻 Author

**Maddineni Pemesh**

B.Tech EEE | Aspiring Data Analyst

### ⭐ If you find this project useful

Consider giving this repository a ⭐ on GitHub!
