import string
import getpass

print("--------------------------------")
print("   PASSWORD STRENGTH CHECKER    ")
print("--------------------------------")

# getpass hides the password while you type
password = getpass.getpass("Enter your password: ")

# assume nothing is found yet
has_lower = False
has_upper = False
has_number = False
has_special = False

# look at each character one by one
for char in password:
    if char.islower():
        has_lower = True
    elif char.isupper():
        has_upper = True
    elif char.isdigit():
        has_number = True
    elif char in string.punctuation:
        has_special = True

# add 1 point for every rule the password follows
score = 0

if len(password) >= 8:
    score += 1
else:
    print("Password should have at least 8 characters.")

if has_lower:
    score += 1
else:
    print("Add at least one lowercase letter.")

if has_upper:
    score += 1
else:
    print("Add at least one uppercase letter.")

if has_number:
    score += 1
else:
    print("Add at least one number.")

if has_special:
    score += 1
else:
    print("Add at least one special character.")

# show the result
print("\nPassword Score:", score, "/ 5")

if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")

print("\nPassword check completed.")