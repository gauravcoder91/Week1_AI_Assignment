# Task 3: Python for AI - Variables, Data Types, User Input, Operators

# ---- Part A: Variables & Data Types ----
model_name = "SimpleAI"      # str
version = 1.0                # float
epochs = 10                  # int
is_trained = True            # bool
features = ["marks", "attendance"]            # list
student = {"name": "Ravi", "marks": 72}       # dict
print("=== Part A: Variables & Data Types ===")
for v in (model_name, version, epochs, is_trained, features, student):
    print(v, "->", type(v).__name__)

# ---- Part B: Pass/Fail Predictor (User Input + Operators) ----
print("\n=== Part B: Pass/Fail Predictor ===")
marks = float(input("Enter your marks (0-100): "))
if marks >= 40:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")

# ---- Part C: Temperature Conversion for Weather AI ----
print("\n=== Part C: Weather AI - Temperature Converter ===")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
kelvin = celsius + 273.15
print(f"{celsius} C = {fahrenheit:.1f} F = {kelvin:.2f} K")
if celsius > 35:
    print("AI Alert: Heat warning!")
elif celsius < 10:
    print("AI Alert: Cold weather!")
else:
    print("AI Alert: Pleasant weather.")

# ---- Part D: Age Eligibility Checker ----
print("\n=== Part D: Age Eligibility Checker ===")
age = int(input("Enter your age: "))
print("Eligible to vote   :", age >= 18)
print("Eligible to drive  :", 18 <= age <= 65)

# ---- Part E: Operators Demo ----
print("\n=== Part E: Operators ===")
a, b = 17, 5
print("Arithmetic:", a + b, a - b, a * b, round(a / b, 2), a // b, a % b, a ** 2)
print("Comparison:", a > b, a == b, a != b)
print("Logical   :", (a > 10 and b < 10), (a < 10 or b < 10), not (a > b))
