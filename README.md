## About the Project

This is my Week 1 project for my Cybersecurity Internship.

I made a simple password strength checker using Python. It takes a password from the user and checks how strong it is based on a few basic rules.

The main purpose of this project is to understand how passwords are checked and why using a strong password is important.

## What does it check?

The program checks whether the password:

- Has at least 8 characters.
- Contains a lowercase letter.
- Contains an uppercase letter.
- Has a number.
- Contains a special character.

For every condition that is satisfied, the password gets 1 point. At the end, the program shows a score out of 5 and tells whether the password is Weak, Medium or Strong.

It also tells the user what is missing from their password.

I used Python's `getpass` module so that the password stays hidden while typing.

## What I used
- Python
- string module
- getpass module

## How to Run

1. Open the project folder in the terminal.
2. Run `python passguard.py`.
3. Enter a password when asked.
4. Check the score and suggestions shown by the program.

## What I learned

While making this project, I got to practise using loops, if-else conditions and Python modules. I also understood how different password rules can be used to check password strength.