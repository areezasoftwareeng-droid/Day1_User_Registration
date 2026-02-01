# Building a basic calculator 

# Taking two variables

# number1 = 10
# number2 = 3

# creating sums in a new variable

# sum = number1 + number2 # For adding
# difference = number1 - number2 # For subtraction
# product = number1 * number2 # For multiplication
# division = number1 / number2 # For division with decimal
# power = number1 ** number2 # For power
# modulus = number1 % number2 # For remainder
# division2 = number1 // number2 # For division without decimal

# Printing values

# print(" The sum of Number1 and Number2 is ", sum)
# print(" The difference of Number1 and Number2 is ", difference)
# print(" The product of Number1 and Number2 is ", product)
# print(" The division of Number1 and Number2 is ", division)
# print(" The power of Number1 and Number2 is ", power)
# print(" The modulus of Number1 and Number2 is ", modulus)
# print(" The division of Number1 and Number2 is ", division2)

# 🔹 Level 1 (Warm-up)

# 1. Take user name and age, then print:

#    > “Welcome Ali, you are eligible” (if age ≥ 18)

user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))

if (user_age >= 18):
    print(f"Welcome {user_name}, you are eligible")
else:
    print(f"Welcome {user_name}, but you are not eligible")

# 2. Convert a float to integer and print both

floating_number = 3.14
integer_number = int(floating_number)

print(floating_number)
print(integer_number)

# 3. Check if a number is even or odd

check_number = int(input("Enter a number: "))
if check_number % 2 == 0:
    print(check_number, "is an even number")
else:
    print(check_number, "is an odd number")

# 🔹 Level 2 (Real-world Logic)

# 4. Ask for email and check if it contains @ and .

email = input("Enter your email")

if ("@" in email and "." in email):
    print("Accurate mail")
else:
    print("Inaccurate mail type")

# 5. Take password input and check:

#    * Length ≥ 8

password = input("Enter password")

if(len(password) >= 8):
    print("Strong Password")
else:
    print("Error!!!")

# 6. Ask for marks and print grade:

#    * 90+ → A
#    * 80–89 → B
#    * Else → C

marks = int(input("Enter your marks: "))
if(marks < 0 and marks > 100):
    print("Please enter marks between 0 - 100")
elif(marks >= 90):
    print("A grade")
elif(marks >= 80):
    print("B grade")
else:
    print("C grade")

# 🔹 Level 3 (Internship-Level Thinking)

# 7. Ask for username, trim spaces, convert to lowercase

username = input("Enter your name :").strip().lower()
print(username)

# 8. Check if input is empty

if(username == ""):
    print("Username cannot be empty")
else:
    print("Welcome", username)

# 9. Compare two users’ ages and print who is older

user1_age = int(input("Enter user1's age: "))
user2_age = int(input("Enter user2's age: "))

if(user1_age > user2_age):
    print("User1 is older than user2")
elif(user1_age < user2_age):
    print("User2 is older than user1")
else:
    print("Equal Age")