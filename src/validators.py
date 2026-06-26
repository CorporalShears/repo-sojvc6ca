import re
from datetime import datetime

from src.shared.validation import matches_pattern


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return matches_pattern(pattern, email)


def is_valid_url(url):
    pattern = r'^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$'
    return matches_pattern(pattern, url)


def is_valid_ip(ip):
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if len(part) > 1 and part[0] == '0':
                return False
        except ValueError:
            return False
    return True


def is_valid_phone(phone):
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    pattern = r'^\+?1?\d{10,15}$'
    return matches_pattern(pattern, cleaned)


def is_valid_date(date_str, fmt='%Y-%m-%d'):
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True


def is_valid_credit_card(number):
    digits = re.sub(r'[\s-]', '', number)
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def is_valid_hex_color(color):
    pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
    return matches_pattern(pattern, color)


def validate_range(value, min_val=None, max_val=None):
    if min_val is not None and value < min_val:
        return False
    if max_val is not None and value > max_val:
        return False
    return True
