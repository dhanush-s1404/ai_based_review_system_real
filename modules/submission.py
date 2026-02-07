def get_submitted_code(request, max_length: int = 10000):
    """
    Safely extract and validate submitted code from the request.
    """
    code = request.form.get("code", "")

    # Remove leading/trailing whitespace
    code = code.strip()

    # Validation checks
    if not code:
        return None, "No code submitted."

    if len(code) > max_length:
        return None, f"Code exceeds maximum length ({max_length} characters)."

    return code, None
