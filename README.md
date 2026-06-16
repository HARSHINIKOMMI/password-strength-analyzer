# Password Strength Analyzer

## Description
This project evaluates the strength of a user-entered password based on length, complexity, and uniqueness.

## Features
- Checks password length
- Detects uppercase and lowercase letters
- Detects numbers and special characters
- Identifies common weak passwords
- Provides suggestions for stronger passwords
- Uses SHA-256 hashing to prevent password reuse

## Technologies Used
- Python
- Regular Expressions (re)
- Hashlib

## How to Run

1. Download the project.
2. Open a terminal in the project folder.
3. Run:

```bash
python password_strength_analyzer.py
```

## Example

Input:
```
hello123
```

Output:
```
Strength: Medium

Suggestions:
- Add uppercase letters.
- Add special characters.
```

## Learning Outcomes
- Password security principles
- Password strength evaluation
- Cryptographic hashing with SHA-256
- Secure password storage concepts
