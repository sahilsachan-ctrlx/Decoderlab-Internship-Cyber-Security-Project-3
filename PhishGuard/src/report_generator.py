import os


def generate_report(result):
    os.makedirs("reports", exist_ok=True)

    with open("reports/report.txt", "w", encoding="utf-8") as report:

        if "error" in result:
            report.write(result["error"])
            return

        report.write("PHISHING ANALYSIS REPORT\n")
        report.write("=" * 30 + "\n\n")

        report.write(f"Risk Score: {result['risk_score']}\n")
        report.write(f"Risk Level: {result['risk_level']}\n\n")

        report.write("Findings:\n")

        if result["findings"]:
            for item in result["findings"]:
                report.write(f"- {item}\n")
        else:
            report.write("No phishing indicators found.\n")
            