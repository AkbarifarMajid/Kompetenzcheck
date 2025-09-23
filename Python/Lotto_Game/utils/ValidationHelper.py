import re
from datetime import datetime, date
from urllib.parse import urlparse


class ValidationHelper:
    # ---------- Base Methods ----------

    @staticmethod
    def is_string_not_empty(input: str) -> bool:
        """Check that string is not null/empty/whitespace."""
        return bool(input and input.strip())

    @staticmethod
    def is_string_length_between(input: str, min_length: int, max_length: int) -> bool:
        """Check that string length is between min and max."""
        if input is None:
            return False
        return min_length <= len(input.strip()) <= max_length

    @staticmethod
    def is_alphabetic(input: str) -> bool:
        """Check that string has only letters (unicode aware)."""
        return bool(input and input.strip() and input.isalpha())

    @staticmethod
    def is_alphanumeric(input: str) -> bool:
        """Check that string has only letters and digits."""
        return bool(input and re.fullmatch(r'[\p{L}\d]+', input, re.UNICODE))

    @staticmethod
    def is_numeric(input: str) -> bool:
        """Check that string has only digits."""
        return bool(input and re.fullmatch(r'\d+', input))

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Basic email validation."""
        return bool(email and re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email.strip(), re.IGNORECASE))

    @staticmethod
    def is_valid_phone_number(phone: str) -> bool:
        """Check phone number (10–20 digits, optional +, space or -)."""
        return bool(phone and re.fullmatch(r'\+?[0-9\s\-]{10,20}', phone.strip()))

    @staticmethod
    def is_valid_street(value: str) -> bool:
        """Check valid street name (letters, digits, ., -, ', /)."""
        return bool(value and re.fullmatch(r"[\w\d\s\.\-'/]{2,100}", value.strip(), re.UNICODE))

    @staticmethod
    def is_valid_city(value: str) -> bool:
        """Check valid city name (letters + space + . - ')."""
        return bool(value and re.fullmatch(r"[\p{L}\s\.\-']{2,100}", value.strip(), re.UNICODE))

    @staticmethod
    def is_valid_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
        """Check valid date string by format (default yyyy-MM-dd)."""
        try:
            datetime.strptime(date_str.strip(), fmt)
            return True
        except Exception:
            return False

    @staticmethod
    def is_non_negative_decimal(value: float) -> bool:
        """Check decimal >= 0."""
        try:
            return value >= 0
        except Exception:
            return False

    @staticmethod
    def is_in_range(value, min_val, max_val) -> bool:
        """Check value between min and max (inclusive)."""
        return value is not None and min_val <= value <= max_val

    @staticmethod
    def matches_regex(input: str, pattern: str) -> bool:
        """Check input against custom regex pattern."""
        return bool(input and re.fullmatch(pattern, input.strip()))

    # ---------- Special Methods ----------

    @staticmethod
    def is_valid_user_name(user_name: str) -> bool:
        """Username: 3–40 chars, alphanumeric only."""
        return ValidationHelper.is_string_length_between(user_name, 3, 40) and \
               ValidationHelper.is_alphanumeric(user_name)

    @staticmethod
    def is_valid_first_name(first_name: str) -> bool:
        """First name: 2–50 letters only."""
        return ValidationHelper.is_string_length_between(first_name, 2, 50) and \
               ValidationHelper.is_alphabetic(first_name)

    @staticmethod
    def is_valid_last_name(last_name: str) -> bool:
        """Last name: 2–50 letters only."""
        return ValidationHelper.is_string_length_between(last_name, 2, 50) and \
               ValidationHelper.is_alphabetic(last_name)

    @staticmethod
    def is_valid_full_name(full_name: str) -> bool:
        """Full name: 2–100 letters + spaces only."""
        return bool(full_name and
                    ValidationHelper.is_string_length_between(full_name, 2, 100) and
                    re.fullmatch(r'[\p{L} ]+', full_name.strip(), re.UNICODE))

    @staticmethod
    def is_valid_birth_date(birth_date: date) -> bool:
        """Birthdate not in the future and not older than 120 years."""
        today = date.today()
        min_date = today.replace(year=today.year - 120)
        return min_date <= birth_date <= today

    @staticmethod
    def is_valid_salary(salary: float) -> bool:
        """Salary between 0 and 1,000,000,000."""
        try:
            return 0 <= salary <= 1_000_000_000
        except Exception:
            return False

    @staticmethod
    def is_valid_isbn(isbn: str) -> bool:
        """Check ISBN-10 or ISBN-13."""
        if not isbn:
            return False
        cleaned = isbn.replace("-", "").strip()
        return bool(re.fullmatch(r"(97(8|9))?\d{9}(\d|X)", cleaned, re.IGNORECASE))

    @staticmethod
    def is_valid_license_plate(plate: str) -> bool:
        """Simple license plate (e.g. 12A345)."""
        return bool(plate and re.fullmatch(r"\d{2}[A-Z]{1}\d{3}", plate.strip().upper()))

    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Check valid absolute URL."""
        try:
            result = urlparse(url.strip())
            return all([result.scheme, result.netloc])
        except Exception:
            return False

    @staticmethod
    def is_valid_password(password: str) -> bool:
        """Password >=8 chars, at least 1 uppercase and 1 digit."""
        if not password or len(password) < 8:
            return False
        if not re.search(r"[A-Z]", password):
            return False
        if not re.search(r"\d", password):
            return False
        return True


