import re
from datetime import date


def is_valid_name(name):
    """
    Name must not be empty and should only contain letters and spaces.
    Example: "John Doe" is valid, "John123" is not.
    """
    if not name or not name.strip():
        return False, "Name cannot be empty."
    
    if not re.match(r"^[A-Za-z\s'\-]+$", name):
        return False, "Name should only contain letters and spaces."
    
    return True, ""


def is_valid_dob(dob):
    """
    Date of birth cannot be today or a future date.
    dob is a Python date object (we get this from Streamlit date input).
    """
    from datetime import date
    age = (date.today() - dob).days // 365
    if age > 120:
        return False, "Please enter a valid date of birth."

    if dob is None:
        return False, "Date of birth is required."
    
    if dob >= date.today():
        return False, "Date of birth cannot be today or a future date."
    
    return True, ""


def is_valid_email(email):
    """
    Email must follow standard format like someone@example.com
    We use regex (regular expression) to check the pattern.
    """
    if not email or not email.strip():
        return False, "Email cannot be empty."
    
    # This pattern checks for text@text.text format
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    
    if not re.match(pattern, email):
        return False, "Please enter a valid email address."
    
    return True, ""


def is_valid_blood_value(value, field_name, min_val, max_val):
    """
    Blood test values must be numeric and within a realistic range.
    
    Normal ranges we use:
    - Glucose: 50 to 500 mg/dL
    - Haemoglobin: 3 to 25 g/dL
    - Cholesterol: 50 to 700 mg/dL
    """
    if value is None:
        return False, f"{field_name} cannot be empty."
    
    if value <= 0:
        return False, f"{field_name} must be greater than 0."
    
    if value < min_val or value > max_val:
        return False, f"{field_name} must be between {min_val} and {max_val}."
    
    return True, ""


def validate_all(name, dob, email, glucose, haemoglobin, cholesterol):
    """
    Runs all validations together.
    Returns a list of error messages.
    If the list is empty — all inputs are valid.
    """
    errors = []

    # Validate name
    valid, msg = is_valid_name(name)
    if not valid:
        errors.append(msg)

    # Validate date of birth
    valid, msg = is_valid_dob(dob)
    if not valid:
        errors.append(msg)

    # Validate email
    valid, msg = is_valid_email(email)
    if not valid:
        errors.append(msg)

    # Validate glucose (normal range 50–500)
    valid, msg = is_valid_blood_value(glucose, "Glucose", 50, 500)
    if not valid:
        errors.append(msg)

    # Validate haemoglobin (normal range 3–25)
    valid, msg = is_valid_blood_value(haemoglobin, "Haemoglobin", 3, 25)
    if not valid:
        errors.append(msg)

    # Validate cholesterol (normal range 50–700)
    valid, msg = is_valid_blood_value(cholesterol, "Cholesterol", 50, 700)
    if not valid:
        errors.append(msg)

    return errors