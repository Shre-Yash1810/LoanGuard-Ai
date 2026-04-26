# LoanGuard AI: Technical Documentation & Project Overview

LoanGuard AI is a production-grade **Loan Intelligence System** designed to automate and enhance the loan approval process using Machine Learning, multi-factor risk assessment, and fraud detection.

---

## 1. System Inputs (Applicant Profile)

The system collects several key data points from the applicant to drive its decision engine:

### 👤 Personal Data
*   **Age**: Used for age-loan mismatch detection and general profiling.
*   **Gender**: Used for fairness monitoring and demographic analytics.
*   **Employment Type**: Options include *Salaried, Self-Employed, Business Owner, Freelancer, Unemployed*.

### 💰 Financial Data
*   **Annual Income (₹)**: The primary measure of repayment capacity.
*   **Credit Score (CIBIL)**: A 300-850 range indicator of creditworthiness.
*   **Existing Loans**: Number of currently active loans (used to compute debt-to-income ratio).
*   **Loan Amount (₹)**: The principal amount requested.
*   **Loan Purpose**: *Home, Education, Vehicle, Business, Medical, or Personal*.

---

## 2. The Decision Pipeline (What Happens)

When an application is submitted, it passes through six distinct stages in the **Real-Time Decision Engine**:

### Stage 1: Validation
The system checks if all inputs are within logical bounds (e.g., age >= 18, positive income) to ensure data integrity before feeding it to ML models.

### Stage 2: ML Model Prediction
The application is processed by a trained Machine Learning model (Logistic Regression or Decision Tree).
*   **Logistic Regression**: Provides a smooth probability score (Approval Confidence).
*   **Decision Tree**: Offers a more rules-based classification.
*   **Output**: An "Approval Probability" (0.0 to 1.0).

### Stage 3: Risk Classification
A separate multi-factor risk engine computes a **Risk Score (0-100)** based on:
*   **Probability Contribution**: How low is the ML model's confidence?
*   **Credit Risk**: Based on the CIBIL score.
*   **Debt Risk**: Computed using the **Debt-to-Income Ratio**.
*   **Employment Risk**: Certain employment types (like Freelancing) carry higher weight.
*   **Output**: *Low, Medium, or High Risk*.

### Stage 4: Fraud Scan
The system scans for anomalies using heuristic rules:
*   **Income Inflation**: High income but very low credit score.
*   **Loan Stacking**: High number of existing loans + large new request.
*   **Over-Leverage**: Loan amount significantly exceeding annual income (e.g., > 20x).
*   **Output**: *Low, Medium, High, or Critical Fraud Risk*.

### Stage 5: Policy Decision (Business Guardrails)
The system applies final human-defined business logic on top of the AI's output:
*   **Automatic Rejection**: Even if the ML model approves, a **High Risk** score or a **High Fraud** score (>= 0.50) will trigger an automatic policy override to "Rejected".

### Stage 6: Explainer & Storage
*   **Explainability**: Uses feature contribution analysis to explain *why* the loan was approved or rejected (e.g., "High credit score supported approval").
*   **Storage**: Saves the application record for future portfolio analytics.

---

## 3. Project Architecture

The codebase is organized into modular layers:

*   📂 `app.py`: The Streamlit frontend and navigation logic.
*   📂 `src/loanguard/core/`:
    *   `model.py`: Handles ML model training and inference.
    *   `risk.py`: Logic for the risk engine and scoring.
    *   `fraud_detection.py`: Rule-based anomaly detection.
    *   `explain.py`: Generates human-readable summaries of decisions.
    *   `utils.py`: Data persistence and fairness metric computations.
*   📂 `models/`: Stores serialized `.pkl` files for models and scalers.
*   📂 `data/`: Contains the training dataset (`loan_dataset.csv`).

---

## 4. Advanced Features

*   **Scenario Simulator**: A "What-If" tool where officers can adjust sliders (e.g., increase income) to see how it affects the approval probability in real-time.
*   **Batch Processing**: Allows uploading a CSV of hundreds of applications for bulk decisioning.
*   **Analytics Dashboard**: Visualizes the loan portfolio, approval rates, and AI-generated insights.
*   **Fairness & Bias Monitoring**: Checks for algorithmic bias across Gender and Employment types to ensure ethical lending.
