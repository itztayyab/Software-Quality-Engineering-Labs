"""Lab 02 - Section 10: Challenge Exercise - Checkout Flow.

Source: STQA_Lab_Manual_02.pdf, pages 7-8.
Added Python worksheet for manual exploration; the source contains no code.

Run six checkout conditions as standard_user and record your observations.
This script opens the website but does not automate or verify the actions.
Real and hypothetical defect reports are recorded separately and labeled.
"""

import argparse
import csv
import json
import webbrowser
from datetime import datetime
from pathlib import Path


CONDITIONS = [
    ("CHK_01", "Leave all required checkout fields blank and select Continue.",
     "Required information should be requested before proceeding."),
    ("CHK_02", "Try unusual characters and very long text in name and postal-code fields.",
     "Compare behavior with agreed input rules; the manual supplies no exact length/character limits."),
    ("CHK_03", "Use the browser Back and Forward buttons between checkout steps.",
     "Check navigation and whether order/cart state remains consistent."),
    ("CHK_04", "Refresh the browser in the middle of checkout.",
     "Observe cart/form state and compare it with the intended persistence behavior."),
    ("CHK_05", "Compare the displayed item subtotal with the sum of individual item prices.",
     "Item subtotal equals the sum of item prices; compare tax and final total separately."),
    ("CHK_06", "Complete checkout once with one item and once with multiple items.",
     "The confirmed order summary matches the cart in both cases."),
]


def required(prompt):
    while True:
        answer = input(prompt + ": ").strip()
        if answer:
            return answer


def choose(prompt, choices):
    while True:
        answer = input(prompt + " (" + "/".join(choices) + "): ").strip()
        for value in choices:
            if answer.casefold() == value.casefold():
                return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template-only", action="store_true", help="Write an unexecuted CSV worksheet and stop")
    parser.add_argument("--no-browser", action="store_true", help="Do not open a browser automatically")
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parents[2] / "Output" / "results")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    output = args.output_dir / ("checkout_conditions_" + stamp + ".csv")
    records = [{"ID": item[0], "Condition": item[1], "Expected / Check": item[2],
                "Actual Result": "", "Status": "Not run", "Evidence": ""} for item in CONDITIONS]

    def save():
        with output.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)

    save()
    if args.template_only:
        print("Unexecuted worksheet:", output)
        return
    if not args.no_browser:
        webbrowser.open("https://www.saucedemo.com/")
    print("Log in as standard_user / secret_sauce and execute each condition manually.")
    print("Confirm uncertain requirements before labeling behavior a defect.")
    for record in records:
        print("\n" + record["ID"] + ": " + record["Condition"])
        print("Check:", record["Expected / Check"])
        record["Actual Result"] = required("Your actual observation")
        record["Status"] = choose("Result", ["Pass", "Fail", "Blocked", "Needs specification"])
        record["Evidence"] = input("Screenshot/log path, if captured: ").strip()
        save()
    print("\nThe manual allows at least 3 real OR hypothetical challenge defect reports.")
    print("Enter reports below; clearly choose Observed or Hypothetical. Leave title blank to finish.")
    reports = []
    report_path = args.output_dir / ("checkout_defect_reports_" + stamp + ".json")
    while True:
        title = input("Defect title: ").strip()
        if not title:
            break
        kind = choose("Evidence type", ["Observed", "Hypothetical"])
        report = {
            "Bug ID": f"CHK_BUG_{len(reports) + 1:02d}", "Title": title,
            "Evidence Type": kind,
            "Preconditions": required("Preconditions"),
            "Steps to Reproduce": required("Numbered reproduction steps"),
            "Expected Result": required("Expected behavior"),
            "Actual or Hypothesized Result": required("Observed result" if kind == "Observed" else "Hypothetical result (not executed)"),
            "Severity": choose("Severity", ["Critical", "Major", "Minor", "Trivial"]),
            "Priority": choose("Priority", ["High", "Medium", "Low"]),
            "Status": "New" if kind == "Observed" else "Hypothetical - not observed",
        }
        if kind == "Observed":
            report["Attachment"] = input("Actual evidence path: ").strip()
        reports.append(report)
        report_path.write_text(json.dumps(reports, indent=2), encoding="utf-8")
    print("Conditions:", output)
    if reports:
        print("Reports:", report_path)
    if len(reports) < 3:
        print("Fewer than 3 challenge defect reports were entered; that part remains to be completed.")


if __name__ == "__main__":
    main()
