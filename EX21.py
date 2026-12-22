# Program to handle uncertain reasoning
# Assign confidence factors to different rules
rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Headache": 0.6
}

# Calculate combined confidence
confidence = 1

for factor in rules.values():
    confidence = confidence * factor

# Display results
print("Rule-Based Reasoning:")
for condition, factor in rules.items():
    print(condition, ":", factor)

print("Final Confidence Score:", round(confidence, 3))

if confidence >= 0.5:
    print("Conclusion: High Confidence")
else:
    print("Conclusion: Low Confidence")
