
# Weather prediction using a probabilistic model

temperature = float(input("Enter temperature (°C): "))
humidity = float(input("Enter humidity (%): "))

# Calculate probabilities
rainy = (humidity / 100) * 0.7
sunny = (temperature / 50) * (1 - humidity / 100)
cloudy = 1 - rainy - sunny

# Normalize probabilities
total = rainy + sunny + cloudy

rainy = rainy / total
sunny = sunny / total
cloudy = cloudy / total

# Display probabilities
print("\nWeather Probabilities:")
print("Rainy:", round(rainy, 2))
print("Sunny:", round(sunny, 2))
print("Cloudy:", round(cloudy, 2))

# Predict weather
if rainy >= sunny and rainy >= cloudy:
    print("Predicted Weather: Rainy")
elif sunny >= cloudy:
    print("Predicted Weather: Sunny")
else:
    print("Predicted Weather: Cloudy")
