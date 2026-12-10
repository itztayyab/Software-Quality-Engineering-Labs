"""Lab 02 - Section 7: Defect Logging and Life Cycle Simulation.

Source: STQA_Lab_Manual_02.pdf, page 7; deliverables on page 8.
Python worksheet added for a manual exercise; no source Python code is given.

After exchanging reports with a partner yourself, use this script to record
triage, simulate one Fixed/Retest outcome, and calculate defect metrics. The
simulation is explicitly labeled and does not claim a real developer fixed a bug.
"""

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path


def choose(prompt, choices):
    while True:
        answer = input(prompt + " (" + "/".join(choices) + "): ").strip()
        for value in choices:
            if answer.casefold() == value.casefold():
                return value


def required(prompt):
    while True:
        value = input(prompt + ": ").strip()
        if value:
            return value


def main():
    results = Path(__file__).resolve().parents[2] / "Output" / "results"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Partner's defect-report CSV; defaults to latest local report")
    parser.add_argument("--output-dir", type=Path, default=results)
    args = parser.parse_args()
    source = args.input
    if source is None:
        candidates = list(results.glob("defect_reports_*.csv"))
        if not candidates:
            parser.error("Pass --input with a defect report CSV, or complete Task 4 first.")
        source = max(candidates, key=lambda path: path.stat().st_mtime)
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"Bug ID", "Severity"}.issubset(reader.fieldnames or []):
            parser.error("CSV must include Bug ID and Severity columns.")
        rows = [row for row in reader if row.get("Bug ID", "").strip()]
    if not rows:
        print("No defect rows found.")
        return
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / ("lifecycle_simulation_" + datetime.now().strftime("%Y%m%d_%H%M%S_%f") + ".json")
    major_critical = sum(row["Severity"].casefold() in {"major", "critical"} for row in rows)
    report = {"source": str(source), "simulated_lifecycle": True, "triage": [],
              "metrics": {"total_defects": len(rows), "major_or_critical": major_critical,
                          "major_or_critical_percent": round(100 * major_critical / len(rows), 2)}}

    def save():
        output.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("Record peer triage; exchange the reports with your partner separately.")
    for row in rows:
        print("\n" + row["Bug ID"] + ": " + row.get("Title", row.get("Actual Result", "")))
        decision = choose("Triage decision", ["Open", "Rejected", "Duplicate"])
        entry = {"bug_id": row["Bug ID"], "decision": decision,
                 "reason": required("One-sentence justification")}
        if decision == "Duplicate":
            entry["duplicate_of"] = required("Existing bug ID that describes the same defect")
        report["triage"].append(entry)
        save()
    open_ids = [item["bug_id"] for item in report["triage"] if item["decision"] == "Open"]
    if open_ids:
        print("\nSimulate a full cycle for one accepted defect.")
        bug_id = choose("Bug ID", open_ids)
        fixed_comment = required("Simulated developer Fixed comment")
        retest_evidence = required("Simulated retest steps and result")
        outcome = choose("Retest outcome", ["Closed", "Reopened"])
        report["simulation"] = {
            "bug_id": bug_id, "states": ["New", "Assigned", "Open", "Fixed", "Retest", outcome],
            "simulated_developer_comment": fixed_comment,
            "simulated_retest": retest_evidence,
            "next_state_if_reopened": "Open" if outcome == "Reopened" else None,
        }
        save()
    else:
        print("No defect was triaged Open, so no Fixed/Retest cycle was simulated.")
        print("Choose an accepted defect with your partner to complete that part of the lab.")
    print("\nMetrics:", json.dumps(report["metrics"], indent=2))
    print("Saved:", output)
    if len(rows) < 3:
        print("The submission asks for peer-triage notes for at least 3 defects.")


if __name__ == "__main__":
    main()
