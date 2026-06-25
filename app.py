import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="Diabetes Risk Assessment Agent")

st.title("🩺 Diabetes Risk Assessment Agent")

st.write("Enter the patient's details below.")

model = None
model_error = None
try:
    with open("diabetes_model.pkl", "rb") as model_file:
        model = pickle.load(model_file)
except Exception as exc:
    model_error = str(exc)
    st.error("Could not load the diabetes model. Please check that diabetes_model.pkl is valid.")
    st.write("Error details:")
    st.code(model_error)

if model is not None:
    pregnancies = st.number_input("Pregnancies", 0, 20)
    glucose = st.number_input("Glucose", 0, 300)
    blood_pressure = st.number_input("Blood Pressure", 0, 200)
    skin_thickness = st.number_input("Skin Thickness", 0, 100)
    insulin = st.number_input("Insulin", 0, 900)
    bmi = st.number_input("BMI", 0.0, 70.0)
    dpf = st.number_input("Diabetes Pedigree Function", 0.0, 3.0)
    age = st.number_input("Age", 1, 120)

    if st.button("Assess Risk"):
        data = np.array([[pregnancies,
                          glucose,
                          blood_pressure,
                          skin_thickness,
                          insulin,
                          bmi,
                          dpf,
                          age]])

        prediction = model.predict(data)

        if prediction[0] == 1:
            st.error("⚠️ High Risk of Diabetes")

            st.subheader("Recommendations")
            st.write("• Consult a doctor.")
            st.write("• Monitor blood sugar regularly.")
            st.write("• Exercise regularly.")
            st.write("• Follow a healthy diet.")
        else:
            st.success("✅ Low Risk of Diabetes")

            st.subheader("Recommendations")
            st.write("• Maintain a healthy lifestyle.")
            st.write("• Exercise regularly.")
            st.write("• Eat a balanced diet.")