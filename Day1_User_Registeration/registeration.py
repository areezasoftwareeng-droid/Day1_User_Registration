# 📌 Project Name:

### *User Registration & Eligibility System*

### 🧩 Problem Statement (REAL-WORLD)

### ✅ FEATURES TO IMPLEMENT

# * Take:

#   * Full Name
#   * Age
#   * Email
# * Validate:

#   * Age must be *18+*
#   * Email must contain @ and .
#   * Name should not be empty
# * Print:

#   * “Registration Successful” OR
#   * Proper error message
print("\tUser Registeration and Eligibility System")

full_name = input("Enter your full name: ").strip()
age = int(input("Enter your age: "))
email = input("Enter your email: ").strip().lower()

print("\nUser Details")
print("Name: ", full_name )
print("Age: ", age )
print("Email: ", email)

if age >= 18 and "@" in email and "." in email and full_name != "":
    print("Registeration Successful")
else:
    print("Invalid Details")