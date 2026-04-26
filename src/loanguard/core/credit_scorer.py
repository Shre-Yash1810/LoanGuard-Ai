"""
credit_scorer.py - Automated CIBIL calculation engine
Analyzes historical credit data to compute a synthetic CIBIL score (300-850)
"""

import pandas as pd

def calculate_cibil_score(report: dict) -> dict:
    """
    Calculates a credit score based on standard credit scoring weights:
    - Payment History: 35%
    - Amounts Owed (Utilization): 30%
    - Length of Credit History: 15%
    - Credit Mix & New Credit: 20%
    """
    
    # Base Score
    score = 300
    
    # 1. Payment History (Max 192.5 points)
    # 35% of (850-300) = 192.5
    total_payments = report["On_Time_Payments"] + report["Missed_Payments"]
    on_time_ratio = report["On_Time_Payments"] / max(total_payments, 1)
    payment_points = on_time_ratio * 192.5
    # Penalize heavily for missed payments in the last few months (simulated here)
    if report["Missed_Payments"] > 0:
        payment_points -= min(payment_points, report["Missed_Payments"] * 15)
    
    score += payment_points
    
    # 2. Utilization (Max 165 points)
    # 30% of (850-300) = 165
    util = report["Utilization_Rate"]
    if util <= 0.10:
        util_points = 165
    elif util <= 0.30:
        util_points = 140
    elif util <= 0.50:
        util_points = 100
    elif util <= 0.75:
        util_points = 50
    else:
        util_points = 10
    
    score += util_points
    
    # 3. Length of History (Max 82.5 points)
    # 15% of (850-300) = 82.5
    age_months = report["Account_Age_Months"]
    if age_months >= 120: # 10 years
        age_points = 82.5
    elif age_months >= 60: # 5 years
        age_points = 60
    elif age_months >= 24: # 2 years
        age_points = 30
    else:
        age_points = 10
        
    score += age_points
    
    # 4. New Credit / Inquiries (Max 110 points)
    # 20% of (850-300) = 110
    inquiries = report["Recent_Inquiries"]
    if inquiries == 0:
        inq_points = 110
    elif inquiries <= 2:
        inq_points = 80
    elif inquiries <= 5:
        inq_points = 40
    else:
        inq_points = 0
        
    score += inq_points
    
    final_score = int(min(850, max(300, score)))
    
    # Classification
    if final_score >= 750:
        level = "Excellent"
        color = "#22c55e"
    elif final_score >= 700:
        level = "Good"
        color = "#84cc16"
    elif final_score >= 650:
        level = "Average"
        color = "#f59e0b"
    else:
        level = "Poor"
        color = "#ef4444"
        
    return {
        "score": final_score,
        "level": level,
        "color": color,
        "breakdown": {
            "Payment History": int(payment_points),
            "Utilization": int(util_points),
            "History Length": int(age_points),
            "New Credit": int(inq_points)
        }
    }

def get_report_by_id(applicant_id: str, data_path: str = "data/past_credit_reports.csv"):
    try:
        df = pd.read_csv(data_path)
        report = df[df["Applicant_ID"] == applicant_id]
        if not report.empty:
            return report.iloc[0].to_dict()
    except Exception:
        pass
    return None
