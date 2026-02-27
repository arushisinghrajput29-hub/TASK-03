import re

password = input("Enter password: ")


if len(password) < 8:
    print("Weak Password ❌")
elif not re.search("[0-9]", password):
    print("Weak Password ❌ (Add at least one number)")
elif not re.search("[A-Z]", password):
    print("Weak Password ❌ (Add at least one uppercase letter)")
elif not re.search("[!@#$%^&*]", password):
    print("Weak Password ❌ (Add at least one special character)")
else:
    print("Strong Password ✅")