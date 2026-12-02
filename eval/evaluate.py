import argparse
import json
import sys
from pathlib import Path

from metrics import calculate_metrics

PROJECT_DIR = Path(__file__).resolve().parent.parent

def main():
    parser = argparse.ArgumentParser(
        description="Evaluate IT incident classification predictions."
    )

    parser.add_argument("--model", required=True)
    parser.add_argument("--prompt-version", required=True)
    parser.add_argument("--predictions", required=True)

    args = parser.parse_args()

    golden_path = PROJECT_DIR / "data" / "golden_set.json"
    predictions_path = Path(args.predictions)

    with open(golden_path, "r") as f:
        golden_data = json.load(f)

    with open(predictions_path, "r") as f:
        predictions = json.load(f)

    if isinstance(golden_data, dict):
        golden_data = golden_data.get(
            "incidents", golden_data.get("data", [])
        )

    if not isinstance(golden_data, list):
        raise ValueError("Golden Set must contain a list of incidents.")

    expected = {
        item["incident_id"]: item
        for item in golden_data
    }

    actual_category = []
    predicted_category = []

    actual_severity = []
    predicted_severity = []

    actual_routing = []
    predicted_routing = []

    for item in predictions:
        incident_id = item["incident_id"]

        if incident_id not in expected:
            raise ValueError(
                f"Unknown incident ID: {incident_id}"
            )

        truth = expected[incident_id]
        prediction = item["prediction"]

        actual_category.append(truth["expected_category"])
        predicted_category.append(prediction["category"])

        actual_severity.append(truth["expected_severity"])
        predicted_severity.append(prediction["severity"])

        actual_routing.append(truth["routing_team"])
        predicted_routing.append(prediction["routing_team"])

    if not predictions:
        raise ValueError("Prediction file is empty.")

    evaluated_ids = [item["incident_id"] for item in predictions]

    if len(evaluated_ids) != len(set(evaluated_ids)):
        raise ValueError("Duplicate incident IDs found in predictions.")


    results = {
        "model": args.model,
        "prompt_version": args.prompt_version,
        "dataset_size": len(predictions),
        "metrics": {
            "category": calculate_metrics(
                actual_category, predicted_category
            ),
            "severity": calculate_metrics(
                actual_severity, predicted_severity
            ),
            "routing_team": calculate_metrics(
                actual_routing, predicted_routing
            )
        }
    }

    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()