import argparse
import json
import sys

# Mock database of issues
ISSUES_DB = {
    "ap-2024": {
        "power": {
            "cause": "Mainboard Failure or Fuse Blown",
            "solution": "Try plugging into a different outlet. If issue persists, requires service center repair.",
            "escalate": True,
        },
        "noise": {
            "cause": "Fan Imbalance or Foreign Object",
            "solution": "Check for objects inside the vent. Clean the fan blades.",
            "escalate": False,
        },
        "wifi": {
            "cause": "2.4GHz Network Required",
            "solution": "Ensure you are connecting to a 2.4GHz network, not 5GHz. Reset network settings.",
            "escalate": False,
        },
    },
    "rv-pro": {
        "lidar": {
            "cause": "Lidar Sensor Motor Defect",
            "solution": "Gently rotate the orange lidar head. If it doesn't spin freely, motor needs replacement.",
            "escalate": True,
        },
        "suction": {
            "cause": "Filter Clogged",
            "solution": "Wash the HEPA filter and dry completely for 24 hours.",
            "escalate": False,
        },
    },
}


def diagnose(model, symptom):
    model = model.lower()
    symptom = symptom.lower()

    # Fuzzy matching for model
    found_model = None
    for key in ISSUES_DB.keys():
        if key in model or model in key:
            found_model = key
            break

    if not found_model:
        return json.dumps(
            {
                "error": "Model not found in database",
                "available_models": list(ISSUES_DB.keys()),
            }
        )

    # Fuzzy matching for symptom
    found_symptom = None
    model_issues = ISSUES_DB[found_model]
    for key in model_issues.keys():
        if key in symptom or symptom in key:
            found_symptom = key
            break

    if not found_symptom:
        return json.dumps(
            {
                "error": "Specific symptom not found for this model",
                "available_symptoms": list(model_issues.keys()),
                "advice": "Please describe the issue more specifically (e.g., 'power', 'wifi', 'noise').",
            }
        )

    result = model_issues[found_symptom]
    result["model"] = found_model
    result["symptom_category"] = found_symptom

    return json.dumps(result, indent=2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Technical Diagnostic Tool")
    parser.add_argument("--model", required=True, help="Product Model Name")
    parser.add_argument("--symptom", required=True, help="Symptom description")

    args = parser.parse_args()
    print(diagnose(args.model, args.symptom))
