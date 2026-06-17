import re


PHISHING_KEYWORDS = [
    "urgent",
    "verify",
    "password",
    "click here",
    "limited time",
    "suspended",
    "update account",
    "login immediately",
    "confirm identity",
    "bank details",
]


def analyze_email(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().lower()

    except FileNotFoundError:
        return {
            "error": "File not found."
        }

    findings = []

    risk_score = 0

    for keyword in PHISHING_KEYWORDS:
        if keyword in content:
            findings.append(f"Suspicious keyword detected: '{keyword}'")
            risk_score += 10

    urls = re.findall(r'https?://[^\s]+', content)

    suspicious_urls = []

    for url in urls:
        if "@" in url or len(url) > 50:
            suspicious_urls.append(url)
            findings.append(f"Suspicious URL detected: {url}")
            risk_score += 20

    if risk_score >= 50:
        risk_level = "HIGH"
    elif risk_score >= 20:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "findings": findings,
        "risk_score": risk_score,
        "risk_level": risk_level,
    }