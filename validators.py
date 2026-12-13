from datetime import datetime


def required_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def positive_int(value, field_name="Quantity"):
    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a whole number.")

    if number <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return number


def non_negative_int(value, field_name="Quantity"):
    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a whole number.")

    if number < 0:
        raise ValueError(f"{field_name} cannot be negative.")

    return number


def positive_float(value, field_name="Amount"):
    try:
        number = float(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a valid number.")

    if number <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return round(number, 2)


def valid_date(value, field_name="Date"):
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise ValueError(f"{field_name} must use YYYY-MM-DD format.")
