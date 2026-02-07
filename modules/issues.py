def detect_issues(analysis: dict, code: str):
    issues = {
        "errors": [],
        "warnings": [],
        "suggestions": []
    }

    # ---------------- Errors ---------------- #
    if analysis.get("syntax_error"):
        issues["errors"].append({
            "title": "Syntax Error",
            "message": "Your code contains syntax errors and cannot be executed."
        })

    if analysis.get("eval_used"):
        issues["errors"].append({
            "title": "Unsafe eval() Usage",
            "message": "Use of eval() is dangerous and can lead to code injection."
        })

    if analysis.get("exec_used"):
        issues["errors"].append({
            "title": "Unsafe exec() Usage",
            "message": "exec() can execute arbitrary code and is a security risk."
        })

    # ---------------- Warnings ---------------- #
    if analysis.get("hardcoded_password"):
        issues["warnings"].append({
            "title": "Hardcoded Password",
            "message": "Storing passwords directly in code is insecure."
        })

    if analysis.get("too_many_lines"):
        issues["warnings"].append({
            "title": "Large File",
            "message": "File is very large. Consider splitting into smaller modules."
        })

    if analysis.get("comment_ratio", 0) < 5:
        issues["warnings"].append({
            "title": "Low Comment Coverage",
            "message": "Add comments to improve code readability."
        })

    # ---------------- Suggestions ---------------- #
    if not analysis.get("print_used"):
        issues["suggestions"].append({
            "title": "No Output Statements",
            "message": "Consider using print() or logging to show output."
        })

    if not analysis.get("has_functions"):
        issues["suggestions"].append({
            "title": "No Functions Found",
            "message": "Wrap logic inside functions for better structure."
        })

    if not analysis.get("has_classes"):
        issues["suggestions"].append({
            "title": "No Classes Found",
            "message": "Consider using classes if the project grows larger."
        })

    if analysis.get("line_count", 0) < 10:
        issues["suggestions"].append({
            "title": "Very Short Code",
            "message": "The submitted code is too short for a meaningful review."
        })

    return issues
