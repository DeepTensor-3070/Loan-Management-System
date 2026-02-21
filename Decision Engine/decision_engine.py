def decision_engine(
        credit_score,
        fake_income_prob,
        fraud_prob
):
    resons = []

    if fraud_prob>0.75:
        return "REJECT" , ["High Fraud Risk"],None
    if fake_income_prob>0.75:
        return "REJECT" , ["Fake Income Detected"],None

    if fraud_prob>0.45:
        resons.append("Moderate fraud risk")
    if fake_income_prob>0.45:
        resons.append("Income needs verification")
    
    if credit_score<650:
        resons.append("Borderline credit score")
    
    if resons:
        return "MANUAL_REVIEW" , resons,None
    
    if credit_score>=800:
        rate = 9
    elif credit_score >= 750:
        rate = 10.5
    elif credit_score >= 700:
        rate = 12
    else:
        rate = 14

    return "APPROVE" , ["Low Risk"], rate

decision, reasons, rate = decision_engine(
    credit_score=720,
    fake_income_prob=0.32,
    fraud_prob=0.21
)

print(decision)
print(reasons)
print(rate)
