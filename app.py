from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict',methods=['POST'])
def predict():
    study_hours=float(request.form["study_hours"])
    attendance = float(request.form["attendance"])
    previous_percentage = float(request.form["previous_percentage"])
    assignments= float(request.form["assignments"])
    sleep_hours = float(request.form["sleep_hours"])
    internet_usage = float(request.form["internet_usage"])

    student=pd.DataFrame([[
        study_hours,
        attendance,
        previous_percentage,
        assignments,
        sleep_hours,
        internet_usage,
    ]], columns=[
       "Study_Hours",
        "Attendance",
        "Previous_Percentage",
        "Assignments",
        "Sleep_Hours",
        "Internet_Usage"
    ]
    )

    prediction = model.predict(student)[0]

    if prediction >= 90:
        feedback = "Excellent! You may top the exam."
    elif prediction >= 70:
        feedback = "Good performance."
    elif prediction >= 33:
        feedback = "You may pass but need improvement."
    else:
        feedback = "High risk of failing."


    return render_template("result.html",
    prediction=round(prediction,2),
    feedback=feedback)

if __name__ == '__main__':
    app.run(debug=True)