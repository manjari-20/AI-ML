
from sklearn.metrics import precision_score, recall_score, f1_score

# Loan applicant details
applicants = [
    [50000, 750],
    [30000, 600],
    [60000, 800],
    [25000, 550],
    [45000, 700],
    [35000, 650]
]

# Actual loan decisions
actual = [1, 0, 1, 0, 1, 0]

# Rule-based classification
predicted = []

for income, credit_score in applicants:
    if income >= 40000 and credit_score >= 700:
        predicted.append(1)
    else:
        predicted.append(0)

# Evaluate model
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

# Display results
print("Actual Decisions:", actual)
print("Predicted Decisions:", predicted)

print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1-Score:", round(f1, 2))
