# 🚀 AI for Employee Growth Prediction

A web-based analytics application that predicts employee growth potential and performs Structural Equation Modeling (SEM) analysis using employee survey data.

## 📌 Project Overview

This project combines Artificial Intelligence, Data Analytics, and Structural Equation Modeling (SEM) to evaluate employee growth potential based on key workplace factors such as:

* Employee Support
* Employee Efficacy
* Growth Potential
* Organizational Relevance

The application provides predictive insights and statistical model validation through SEM analysis.
## 🚀 Live Demo

🔗 https://bommanapelli-sonika.github.io/AI-Employee-Growth-Prediction/

## ✨ Features

* Employee Growth Prediction
* Structural Equation Modeling (SEM)
* Model Fit Analysis (CFI, RMSEA, TLI, SRMR)
* Interactive Flask Web Application
* CSV Dataset Upload Support
* Automated Statistical Analysis
* Graph-Based Relationship Visualization
* Real-Time Prediction Results

## 🛠️ Technologies Used

* Python
* Flask
* Pandas
* NumPy
* Semopy
* SciPy
* HTML
* CSS
* JavaScript

## 📂 Project Structure

```text
AI-Employee-Growth-Prediction/
│
├── app.py
├── model_logic.py
├── gen_data.py
├── requirements.txt
├── fit_excellent.csv
├── fit_poor.csv
├── fit_garbage.csv
└── README.md
```

## 📊 Methodology

### Measurement Model

The SEM model evaluates:

* Support → q1, q2, q3
* Efficacy → q4, q5, q6
* Growth → q7, q8, q9

### Structural Model

Growth is influenced by:

* Support
* Efficacy

The system estimates path coefficients and validates relationships using statistical significance tests.

## 📈 Model Fit Indices

The application calculates:

* CFI (Comparative Fit Index)
* RMSEA (Root Mean Square Error of Approximation)
* TLI (Tucker-Lewis Index)
* SRMR (Standardized Root Mean Square Residual)

These metrics help evaluate the quality and reliability of the SEM model.

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/bommanapelli-sonika/AI-Employee-Growth-Prediction.git
```

Move into the project folder:

```bash
cd AI-Employee-Growth-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

## 📁 Sample Datasets

The project includes sample datasets:

* fit_excellent.csv
* fit_poor.csv
* fit_garbage.csv

These datasets demonstrate different SEM model fit scenarios for testing and evaluation.

## 🎯 Use Cases

* Human Resource Analytics
* Employee Performance Evaluation
* Workforce Planning
* Organizational Growth Analysis
* Data-Driven Decision Making

## 👩‍💻 Author

Bommanapelli Sonika

GitHub:https://github.com/bommanapelli-sonika

LinkedIn:https://www.linkedin.com/in/bommanapelli-sonika
