
# PassGuard - Password Strength Checker

PassGuard is a Python-based password checker developed as part of my SkillMe Cybersecurity Internship.

# Features

- Checks password length and character types.
- Detects common passwords and predictable patterns.
- Identifies repeated characters and year patterns.
- Calculates estimated password entropy.
- Checks passwords against known breaches using the Have I Been Pwned API.
- Uses SHA-1 hashing and k-anonymity for privacy.
- Handles network errors and timeouts.
- Includes automated tests using pytest.

# Technologies Used

- Python
- hashlib
- requests
- getpass
- string
- math
- re
- pathlib
- pytest

# Project Files

- passguard.py - Main password checker
- common.txt - List of common passwords
- test_passguard.py - Automated tests
- README.md - Project information

# How to Run

Install the required libraries:

```bash
pip install requests pytest
```

Run the program:

```bash
python passguard.py
```

Run tests:

```bash
python -m pytest -v
```

# What I Learned

- Password strength checking
- Password entropy calculation
- SHA-1 hashing
- k-anonymity
- API requests using Python
- Handling network errors
- Mocking API requests in automated tests
