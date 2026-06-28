# Password Strength Checker — DecodeLabs Project 1

&gt; **Cyber Security Internship | Batch 2026**

A defensive logic tool that evaluates password strength based on entropy principles, string validation, and security best practices. Built as part of the DecodeLabs Industrial Training Kit.

---

## Overview

Passwords remain the weakest link in enterprise security — **81% of hacking-related breaches leverage weak or stolen passwords** (Verizon DBIR). This project implements a **zero-trust validation engine** that classifies passwords as STRONG, MODERATE, WEAK, or VERY WEAK before they ever reach a hashing function.

&gt; *"You cannot hash what is weak. Filter entropy before Argon2id."*  
&gt; — The Gatekeeper Rule

---

## Features

| Feature | Implementation |
|---------|---------------|
| **Length Verification** | Minimum 8 characters (exponential brute-force protection) |
| **Pattern Recognition** | Mandatory digits, uppercase, lowercase, and special characters |
| **Unicode Entropy Detection** | Identifies non-ASCII characters (143,000+ search space vs 95 ASCII) |
| **Common Password Blacklist** | Blocks known leaked passwords |
| **Security Hygiene** | No password echo, input sanitization, no manual loops |
| **Pythonic Efficiency** | Uses `any()` with short-circuit execution (C-optimized) |

---

## Installation & Usage

```bash
# Clone the repository
git clone https://github.com/iraj721/DecodeLabs-Project1.git

# Navigate and run
cd DecodeLabs-Project1
python password_strength_checker.py

## Example

```bash
$ python password_strength_checker.py

		Cyber Security Intern
		Project 1: Password Strength Checker

Key requirements for a strong password:
      1) At least 8 characters long
      2) At least 1 digit (0-9)
      3) At least 1 uppercase letter [A-Z]
      4) At least 1 lowercase letter [a-z]
      5) At least 1 special character

Enter your password: My$ecureP@ss1

Analyzing password strength...

Length (≥8 chars): Fulfilled
Digit [0-9]: Fulfilled
Uppercase [A-Z]: Fulfilled
Lowercase [a-z]: Fulfilled
Special character: Fulfilled

========================================
Your password strength score: 50/50
Result: STRONG
```

---

## Security Principles Applied

| Principle | Description |
|-----------|-------------|
| **The Zero Point Policy** | < 8 chars = immediate fail (exponential brute-force risk) |
| **Unicode Entropy** | Expands search space from 95 ASCII to 143,000+ Unicode characters |
| **The Gatekeeper Rule** | Validation must precede encryption |
| **Timing Attack Awareness** | Sequential checks acceptable here; production auth needs `hmac.compare_digest` |
| **String Immutability Trap** | Python strings persist in memory until garbage collection — minimize exposure |

---

## Scoring Rubric

| Score | Classification |
|-------|---------------|
| 50/50 | **STRONG** |
| 40/49 | **MODERATE** |
| 20/39 | **WEAK** |
| 0/19 | **VERY WEAK** (or common password detected) |

---

## Sample Outputs

**Strong Password**
```
Enter your password: Tr0ub4dor&3
Your password strength score: 50/50
Result: STRONG
```

**Common Password Blocked**
```
Enter your password: qwerty
WARNING: This is a commonly leaked password!
Your password strength score: 0/50
Result: VERY WEAK
```

**Unicode Bonus**
```
Enter your password: C0mpl€x!P@ss
Bonus: Unicode characters detected (higher entropy!)
Your password strength score: 50/50
Result: STRONG
```

---

## What I Learned

- **Entropy & Search Space** — Unicode exponentially increases brute-force complexity
- **Pythonic Patterns** — `any()` with generators vs verbose manual loops
- **Memory Security** — Python string immutability creates RAM scraping risks
- **Defense in Depth** — Validation must happen before hashing

---

License
This project is created for educational purposes as part of the DecodeLabs Cyber Security Internship Program.
