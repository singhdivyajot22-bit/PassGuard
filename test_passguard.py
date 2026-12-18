
import hashlib
import requests
from unittest.mock import Mock, patch

from passguard import (
    get_character_pool_size,
    estimate_entropy,
    check_password_breach,
    contains_common_password,
    detect_patterns,
    calculate_base_score,
    calculate_score,
    get_strength
)

common_passwords = ["password", "qwerty", "admin", "welcome"]

def test_character_pool():
    assert get_character_pool_size("hello") == 26

def test_character_pool_with_numbers():
    assert get_character_pool_size("hello123") == 36

def test_entropy():
    assert estimate_entropy("abcdefgh") == 37.6

def test_empty_password():
    assert estimate_entropy("") == 0

def test_common_password():
    assert contains_common_password("Password2024!", common_passwords)

def test_normal_password():
    assert not contains_common_password("BlueSky!9", common_passwords)

def test_sequence():
    assert "Predictable sequence" in detect_patterns("helloQWERTY")

def test_repeated_characters():
    assert "Repeated characters" in detect_patterns("helloooo")

def test_year():
    assert "Year pattern" in detect_patterns("hello2004!")

def test_base_score():
    assert calculate_base_score("Hello123") == 4

def test_pattern_score():
    assert calculate_score("Hello@12345", common_passwords) < 5

def test_common_and_year_score():
    assert calculate_score("Password2024!", common_passwords) == 3

def test_weak_strength():
    assert get_strength(2) == "Weak"

def test_medium_strength():
    assert get_strength(4) == "Medium"

def test_strong_strength():
    assert get_strength(5) == "Strong"

def test_breach_found():
    hash_value = hashlib.sha1("password".encode()).hexdigest().upper()
    prefix = hash_value[:5]
    suffix = hash_value[5:]

    mock_response = Mock()
    mock_response.text = suffix + ":123\n"

    with patch("passguard.requests.get", return_value=mock_response) as mock_get:
        assert check_password_breach("password") == 123
        mock_get.assert_called_once()

        sent_url = mock_get.call_args.args[0]
        assert sent_url == "https://api.pwnedpasswords.com/range/" + prefix
        assert hash_value not in sent_url

def test_breach_not_found():
    mock_response = Mock()
    mock_response.text = "00000000000000000000000000000000000:1\n"

    with patch("passguard.requests.get", return_value=mock_response):
        assert check_password_breach("password") == 0

def test_breach_timeout():
    with patch("passguard.requests.get", side_effect=requests.exceptions.Timeout):
        assert check_password_breach("password") is None

def test_breach_connection_error():
    with patch("passguard.requests.get", side_effect=requests.exceptions.ConnectionError):
        assert check_password_breach("password") is None
