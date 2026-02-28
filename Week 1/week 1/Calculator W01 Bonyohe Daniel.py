import math

print("=====! CALCULATOR !=====")

op = input(
    "\nChoose an operation:\n"
    "Addition (S)\n"
    "Subtraction (D)\n"
    "Multiplication (M)\n"
    "Division (Q)\n"
    "Power (RP)\n"
    "Log base 10 (LOG)\n"
    "IN (LN)\n"
    "Square Root (SQRT)\n"
    "Sine (SIN)\n"
    "Cosine (COS)\n"
    "Tangent (TAN)\n"
    "Enter your choice: "
).upper()

# Operations that need TWO numbers
if op in ["S", "D", "M", "Q", "RP"]:
    fir = float(input("Enter first number: "))
    sec = float(input("Enter second number: "))

# Operations that need ONE number
elif op in ["LOG", "LN", "SQRT", "SIN", "COS", "TAN"]:
    fir = float(input("Enter the number: "))

# ----- OPERATIONS -----

if op == "S":
    print("Answer:", fir + sec)

elif op == "D":
    print("Answer:", fir - sec)

elif op == "M":
    print("Answer:", fir * sec)

elif op == "Q":
    if sec == 0:
        print("Error: Division by zero")
    else:
        print("Answer:", fir / sec)

elif op == "RP":
    print("Answer:", fir ** sec)

elif op == "LOG":
    if fir <= 0:
        print("Error: Logarithm undefined for non-positive numbers")
    else:
        print("Answer:", math.log10(fir))

elif op == "LN":
    if fir <= 0:
        print("Error: Natural log undefined for non-positive numbers")
    else:
        print("Answer:", math.log(fir))

elif op == "SQRT":
    if fir < 0:
        print("Error: Square root of negative number")
    else:
        print("Answer:", math.sqrt(fir))

elif op == "SIN":
    print("Answer:", math.sin(math.radians(fir)))

elif op == "COS":
    print("Answer:", math.cos(math.radians(fir)))

elif op == "TAN":
    print("Answer:", math.tan(math.radians(fir)))

else:
    print("Invalid operation")

print("\n===== END =====")
