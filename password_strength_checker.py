import string

print("\n\t\tCyber Security Intern")
print("\t\tProject 1: Password Strength Checker\n")

print("""Key requirements for a strong password:
      1) At least 8 characters long
      2) At least 1 digit (0-9)
      3) At least 1 uppercase letter [A-Z]
      4) At least 1 lowercase letter [a-z]
      5) At least 1 special character\n""")

pwd = input("Enter your password: ").strip()

if not pwd:
    print("Password cannot be empty!")
    exit()

print("\nAnalyzing password strength...\n")

score = 0

# Check for commonly leaked passwords
COMMON_PASSWORDS = {"password", "123456", "qwerty", "admin", "letmein", "password123", "abc123", "welcome"}
if pwd.lower() in COMMON_PASSWORDS:
    print("WARNING: This is a commonly leaked password!")
    score = 0
else:
    checks = {
        "Length (≥8 chars)": (len(pwd) >= 8, 10),
        "Digit [0-9]": (any(c.isdigit() for c in pwd), 10),
        "Uppercase [A-Z]": (any(c.isupper() for c in pwd), 10),
        "Lowercase [a-z]": (any(c.islower() for c in pwd), 10),
        "Special character": (any(c in string.punctuation for c in pwd), 10),
    }

    for requirement, (passed, points) in checks.items():
        status = "Fulfilled" if passed else "Not fulfilled"
        if passed:
            score += points
        print(f"{requirement}: {status}")

    # Unicode entropy bonus
    if any(ord(c) > 127 for c in pwd):
        print("Bonus: Unicode characters detected (higher entropy!)")

print(f"\n{'='*40}")
print(f"Your password strength score: {score}/50")

if score == 50:
    print("Result: STRONG")
elif score >= 40:
    print("Result: MODERATE")
elif score >= 20:
    print("Result: WEAK")
else:
    print("Result: VERY WEAK")

print() 