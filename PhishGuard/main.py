from src.phishing_detector import analyze_email
from src.report_generator import generate_report


def main():
    file_path = input("Enter email file path: ")

    result = analyze_email(file_path)

    generate_report(result)

    print("\nAnalysis Complete.")
    print("Report saved in reports/report.txt")


if __name__ == "__main__":
    main()