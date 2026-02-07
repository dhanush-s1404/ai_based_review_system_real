import re

def analyze_code(code: str, language: str = "Unknown") -> dict:
    errors = []
    warnings = []
    suggestions = []

    lines = code.splitlines()

    # ---------- BASIC CHECKS ----------
    if not code.strip():
        errors.append({
            "title": "Empty Code",
            "message": "No code was submitted for analysis."
        })
        return build_report(language, 0, errors, warnings, suggestions, code)

    # ---------- COMMON ERRORS ----------
    if "print(" in code and language.lower() == "python":
        for i, line in enumerate(lines, start=1):
            if "print(" in line and not line.strip().endswith(")"):
                errors.append({
                    "title": "Syntax Error",
                    "message": f"Possible missing ')' in print statement at line {i}."
                })

    if re.search(r"\bvar\b", code) and language.lower() == "python":
        errors.append({
            "title": "Invalid Keyword",
            "message": "`var` is not a valid keyword in Python."
        })

    # ---------- WARNINGS ----------
    if len(lines) > 300:
        warnings.append({
            "title": "Large File",
            "message": "The submitted code is very large. Consider splitting it into modules."
        })

    if "TODO" in code or "FIXME" in code:
        warnings.append({
            "title": "Unfinished Code",
            "message": "The code contains TODO or FIXME comments."
        })

    # ---------- STYLE & BEST PRACTICES ----------
    if language.lower() == "python":
        if "global " in code:
            suggestions.append({
                "title": "Avoid Globals",
                "message": "Avoid using global variables. Use function parameters instead."
            })

        if not re.search(r"def\s+\w+\(", code):
            suggestions.append({
                "title": "No Functions Found",
                "message": "Consider using functions to improve readability and reuse."
            })

        if re.search(r"except:", code):
            suggestions.append({
                "title": "Broad Exception",
                "message": "Avoid bare except clauses. Catch specific exceptions instead."
            })

    # ---------- SECURITY ----------
    if "eval(" in code:
        warnings.append({
            "title": "Security Risk",
            "message": "`eval()` can be dangerous. Avoid using it with untrusted input."
        })

    # ---------- SCORING ----------
    score = calculate_score(errors, warnings)

    return build_report(language, score, errors, warnings, suggestions, code)


# ---------- HELPERS ----------
def calculate_score(errors, warnings):
    score = 100
    score -= len(errors) * 20
    score -= len(warnings) * 10
    return max(score, 0)


def build_report(language, score, errors, warnings, suggestions, code):
    return {
        "language": language,
        "score": score,
        "errors": errors,
        "warnings": warnings,
        "suggestions": suggestions,
        "code": code
    }
