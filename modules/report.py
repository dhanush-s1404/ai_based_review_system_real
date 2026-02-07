def generate_report(issues: dict, recommendations: list, code: str = "", language: str = "Python"):
    # ---------------- Scoring Logic ---------------- #
    score = 100
    score -= len(issues.get("errors", [])) * 25
    score -= len(issues.get("warnings", [])) * 10
    score -= len(issues.get("suggestions", [])) * 5
    score = max(score, 0)

    # ---------------- Report Object ---------------- #
    report = {
        "language": language,
        "score": score,

        "errors": issues.get("errors", []),
        "warnings": issues.get("warnings", []),
        "suggestions": issues.get("suggestions", []),

        "recommendations": recommendations,
        "code": code,

        "summary": {
            "error_count": len(issues.get("errors", [])),
            "warning_count": len(issues.get("warnings", [])),
            "suggestion_count": len(issues.get("suggestions", []))
        }
    }

    return report
