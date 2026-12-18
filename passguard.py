
import string
import getpass
import math
import re
import hashlib
import requests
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
    pool_size = get_character_pool_size(password)

    if pool_size == 0:
        return 0

    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

def check_password_breach(password):
    hash_value = hashlib.sha1(password.encode()).hexdigest().upper()

    prefix = hash_value[:5]
    suffix = hash_value[5:]

    url = "https://api.pwnedpasswords.com/range/" + prefix

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "PassGuard",
                "Add-Padding": "true"
            }
        )

        response.raise_for_status()

        for line in response.text.splitlines():
            parts = line.split(":")

            if len(parts) == 2 and parts[0] == suffix:
                return int(parts[1])

        return 0

    except requests.exceptions.Timeout:
        return None

    except requests.exceptions.RequestException:
        return None

def load_common_passwords():
    file_path = Path(__file__).with_name("common.txt")

    with open(file_path, "r") as file:
        return [line.strip().lower() for line in file if line.strip()]

def contains_common_password(password, common_passwords):
    password = password.lower()

    for common in common_passwords:
        if common in password:
            return True

    return False

def detect_patterns(password):
    patterns = []

    sequences = [
        "qwerty",
        "asdf",
        "zxcv",
        "1234",
        "4321",
        "abcd",
        "dcba"
    ]

    lower_password = password.lower()

    for sequence in sequences:
        if sequence in lower_password:
            patterns.append("Predictable sequence")
            break

    if re.search(r"(.)\1{3,}", password):
        patterns.append("Repeated characters")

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

    score -= len(detect_patterns(password))

    return max(score, 0)

def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def main():
    print("--------------------------------")
    print("PASSWORD STRENGTH CHECKER")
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

    breach_count = check_password_breach(password)

    print("\nPassword Score:", final_score, "/ 5")
    print("Password Strength:", get_strength(final_score))

    if breach_count is None:
        print("Breach check: Could not connect. Please try again later.")
    elif breach_count > 0:
        print("Breach warning: This password appeared", breach_count, "times in known breaches.")
    else:
        print("Breach check: No matches found in the breach database.")

    print("\nPassword check completed.")

if __name__ == "__main__":
    main()
