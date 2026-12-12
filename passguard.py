import string
import getpass
import math
import re
from pathlib import Path

def get_character_pool_size(password):
    pool_size = 0
    if any(char.islower() for char in password):
        pool_size += 26
    if any(char.isupper() for char in password):
        pool_size += 26
    if any(char.isdigit() for char in password):
        pool_size += 10
    if any(char in string.punctuation for char in password):
        pool_size += len(string.punctuation)

    return pool_size

def estimate_entropy(password):
    if password == "":
        return 0
    pool_size = get_character_pool_size(password)
    if pool_size == 0:
        return 0

    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

def load_common_passwords():
    file_path = Path(__file__).with_name("common.txt")
    with open(file_path, "r", encoding="utf-8") as file:
        common_passwords = []
        for line in file:
            word = line.strip().lower()
            if word != "":
                common_passwords.append(word)
    return common_passwords

def contains_common_password(password, common_passwords):
    password = password.lower()
    for word in common_passwords:
        if word in password:
            return True
    return False

def detect_patterns(password):
    patterns = []
    password = password.lower()
    sequences = ["qwerty", "asdf", "zxcv", "1234", "4321", "abcd", "dcba"]

    for sequence in sequences:
        if sequence in password:
            patterns.append("Predictable sequence")
            break

    for i in range(len(password) - 3):
        part = password[i:i + 4]
        if len(set(part)) == 1:
            patterns.append("Repeated characters")
            break

    if re.search(r"(19|20)\d{2}", password):
        patterns.append("Year pattern")

    return patterns

def calculate_base_score(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(char.islower() for char in password):
        score += 1
    if any(char.isupper() for char in password):
        score += 1
    if any(char.isdigit() for char in password):
        score += 1
    if any(char in string.punctuation for char in password):
        score += 1

    return score

def calculate_score(password, common_passwords):
    score = calculate_base_score(password)
    if contains_common_password(password, common_passwords):
        score -= 1

    patterns = detect_patterns(password)
    score -= len(patterns)

    if score < 0:
        score = 0
    return score

def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def main():
    print("--------------------------------")
    print("   PASSWORD STRENGTH CHECKER    ")
    print("--------------------------------")

    password = getpass.getpass("Enter your password: ")
    common_passwords = load_common_passwords()

    entropy = estimate_entropy(password)
    common_found = contains_common_password(password, common_passwords)
    patterns = detect_patterns(password)
    final_score = calculate_score(password, common_passwords)

    print("\nEstimated Entropy:", entropy, "bits")

    if common_found:
        print("Warning: Password contains a common password or word.")

    for pattern in patterns:
        print("Warning:", pattern, "detected.")

    print("\nPassword Score:", final_score, "/ 5")
    print("Password Strength:", get_strength(final_score))
    print("\nPassword check completed.")

if __name__ == "__main__":
    main()