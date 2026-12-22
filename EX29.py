
# Calculate classifier accuracy using confusion matrix

TP = 50
TN = 40
FP = 5
FN = 5

# Calculate accuracy
accuracy = (TP + TN) / (TP + TN + FP + FN) * 100

# Display confusion matrix
print("Confusion Matrix:")
print("True Positive:", TP)
print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)

# Display accuracy
print("Accuracy:", accuracy, "%")
