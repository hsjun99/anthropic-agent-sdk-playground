import argparse
import json
import sys

# Mock database
ISSUES = {
    "ap-2024": {
        "e01": "Motor Overheat. Turn off for 1 hour.",
        "e02": "Dust Sensor Dirty. Clean with cotton swab.",
    },
    "rv-pro": {"lidar": "Lidar Motor Failure. Check for obstruction."},
}


def diagnose(model, symptom):
    model = model.lower()
    symptom = symptom.lower()

    for m_key, problems in ISSUES.items():
        if m_key in model:
            for s_key, sol in problems.items():
                if s_key in symptom:
                    return json.dumps({"model": m_key, "issue": s_key, "solution": sol})

    return json.dumps(
        {"error": "No match found", "advice": "Check manual or escalate."}
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--symptom", required=True)
    args = parser.parse_args()
    print(diagnose(args.model, args.symptom))
