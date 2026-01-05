# ===== Variables =====
username = "student"
correct_password = "python123"
score = 78
age = 17

# ===== User Input =====
entered_username = input("Enter username: ")
entered_password = input("Enter password: ")

# ===== Login Check (comparison + logical operators) =====
if entered_username == username and entered_password == correct_password:
    print("Login successful")
else:
    print("Login failed")

print("----------------------")

# ===== Pass / Fail Check (comparison + control flow) =====
if score >= 70:
    print("Score:", score, "- Status: Pass")
else:
    print("Score:", score, "- Status: Fail")

print("----------------------")

# ===== Grade Classification (if / elif / else) =====
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

print("----------------------")

# ===== Age Check =====
if age >= 18:
    print("Adult access granted")
else:
    print("Minor access only")

print("----------------------")

# ===== Arithmetic Operators =====
num1 = 10
num2 = 5

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)

print("----------------------")

# ===== Even or Odd Check =====
number = 12

if number % 2 == 0:
    print(number, "is Even")
else:
    print(number, "is Odd")