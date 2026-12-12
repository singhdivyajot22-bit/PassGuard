# About the Project

This is my password strength checker project for my Cybersecurity Internship.

I made this program using Python. It checks how strong a password is based on different rules and also looks for common passwords and patterns that can make a password easy to guess.

The main purpose of this project is to understand how password strength is checked and why using a strong password is important.

# What does it check?

The program checks whether the password:

- Has at least 8 characters.
- Contains a lowercase letter.
- Contains an uppercase letter.
- Has a number.
- Contains a special character.
- Contains a common password or word.
- Has predictable sequences like qwerty or 1234.
- Has repeated characters.
- Contains a year pattern like 2004.

It also calculates the estimated password entropy in bits.

For every basic condition that is satisfied, the password gets 1 point. Points are reduced if common words or predictable patterns are found.

At the end, the program shows a score out of 5 and tells whether the password is Weak, Medium or Strong.

I used Python's `getpass` module so that the password stays hidden while typing.

# What I used

- Python
- string module
- getpass module
- math module
- re module
- pathlib module
- pytest

# Files

- `passguard.py` - Main password checker program.
- `common.txt` - Contains a list of common passwords.
- `test_passguard.py` - Contains automated tests for the program.

# How to Run

- Open the project folder in the terminal.
- Run `python passguard.py`.
- Enter a password when asked.
- Check the entropy, warnings and score shown by the program.

* To run the automated tests, use:

`python -m pytest -v`

# What I learned

While making this project, I got to practise using Python functions, loops, conditions and modules. I also learned about password entropy, common password detection and how predictable patterns can make passwords easier to guess.

I also used pytest to write and run automated tests to check whether the different parts of my program were working correctly.