# 🩺 Diabetes Risk Assessment Agent

An AI-powered web application that predicts whether a person is at risk of diabetes using Machine Learning. The project is built using Python, Streamlit, and a trained Random Forest model.

---

## 📌 Project Overview

The Diabetes Risk Assessment Agent predicts the likelihood of diabetes based on medical information such as:

- Pregnancies
- Glucose Level
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

The application provides an instant prediction to assist users in understanding their diabetes risk.

---

## 🚀 Features

- User-friendly Streamlit interface
- Machine Learning based prediction
- Fast and accurate results
- Easy to deploy
- Responsive web application

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib

---

## 📂 Project Structure

```
diabetes-risk-assessment-agent/
│
├── app.py
├── diabetes.csv
├── diabetes_model.pkl
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

Dataset used:

Pima Indians Diabetes Dataset

Features:

- Pregnancies
- Glucose
- BloodPressure
- SkinThickness
- Insulin
- BMI
- DiabetesPedigreeFunction
- Age

Target:

- Outcome
  - 0 = No Diabetes
  - 1 = Diabetes

---

## 🤖 Machine Learning Model

Algorithm Used:

- Random Forest Classifier

The trained model is saved as:

```
diabetes_model.pkl
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/diabetes-risk-assessment-agent.git
```

Move into the project folder

```bash
cd diabetes-risk-assessment-agent
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📷 Sample Prediction

Input:

- Glucose = 120
- BMI = 28
- Age = 35

Prediction:

```
Low Risk of Diabetes
```

---

## 📈 Future Improvements

- Add AI chatbot
- Add prediction confidence score
- Store prediction history
- Deploy on Streamlit Cloud
- Add user authentication

---

## 👨‍💻 Author

**Sudheer Gedela**

GitHub:
https://github.com/sudheergedela225

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.
