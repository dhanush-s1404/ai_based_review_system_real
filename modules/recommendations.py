def generate_recommendations(issues: dict):
    recommendations = []

    # ---------------- Errors ---------------- #
    for err in issues.get("errors", []):
        title = err["title"].lower()

        if "syntax" in title:
            recommendations.append({
                "title": "Fix Syntax Errors",
                "message": "Review your code carefully and correct all syntax errors before execution."
            })

        if "eval" in title or "exec" in title:
            recommendations.append({
                "title": "Remove Dangerous Functions",
                "message": "Replace eval() or exec() with safer alternatives like conditionals or mappings."
            })

    # ---------------- Warnings ---------------- #
    for warn in issues.get("warnings", []):
        title = warn["title"].lower()

        if "password" in title:
            recommendations.append({
                "title": "Secure Credentials",
                "message": "Move sensitive data to environment variables or configuration files."
            })

        if "large file" in title:
            recommendations.append({
                "title": "Improve Code Modularity",
                "message": "Split your code into smaller modules to improve readability and maintenance."
            })

        if "comment" in title:
            recommendations.append({
                "title": "Add Meaningful Comments",
                "message": "Explain complex logic using comments or docstrings."
            })

    # ---------------- Suggestions ---------------- #
    for sug in issues.get("suggestions", []):
        title = sug["title"].lower()

        if "output" in title:
            recommendations.append({
                "title": "Use Logging",
                "message": "Consider using Python’s logging module instead of print() for production code."
            })

        if "functions" in title:
            recommendations.append({
                "title": "Refactor Into Functions",
                "message": "Encapsulate repeated logic into reusable functions."
            })

        if "classes" in title:
            recommendations.append({
                "title": "Apply Object-Oriented Design",
                "message": "Use classes when managing related data and behavior together."
            })

        if "short" in title:
            recommendations.append({
                "title": "Expand Code Logic",
                "message": "Add meaningful logic so the reviewer can provide better insights."
            })

    # ---------------- Remove Duplicates ---------------- #
    unique = []
    seen = set()
    for r in recommendations:
        key = (r["title"], r["message"])
        if key not in seen:
            seen.add(key)
            unique.append(r)

    return unique
