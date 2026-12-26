"""Inspect recorded CICIDS2017 results and try the simulator's alert policy offline."""

import argparse
import json
import re
from pathlib import Path

NOTEBOOK = Path(__file__).parent / "cyber_security_soc.ipynb"


def read_run(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    log = "\n".join(
        "".join(output.get("text", ""))
        for cell in notebook["cells"] for output in cell.get("outputs", [])
    )
    models = []
    for line in log.splitlines():
        if re.match(r"^\s*(LightGBM|Random Forest|CatBoost|XGBoost)\s+0?\d\.", line):
            name, *values = line.rsplit(None, 9)
            models.append((name.strip(), float(values[4]), float(values[8])))

    def value(field):
        match = re.search(rf"{field}\s*:\s*([\d.,]+)", log)
        if not match:
            raise ValueError(f"Missing {field} in the saved output.")
        return match[1].replace(",", "")

    if len(models) != 4:
        raise ValueError("The notebook needs its saved four-model comparison table.")
    flows = int(value("Total Flows Analyzed"))
    alerts = int(value("Total Alerts Generated"))
    threshold = float(value("Optimal Threshold"))
    return models, flows, alerts, threshold


def classify(score, threshold):
    if score < threshold:
        return "No alert"
    if score >= 0.90:
        return "Critical"
    if score >= 0.75:
        return "High"
    if score >= 0.55:
        return "Medium"
    return "Low"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", type=float, nargs="+", default=[0.5, 0.84, 0.96],
                        help="One or more example attack probabilities, from 0 to 1.")
    args = parser.parse_args()
    if any(not 0 <= p <= 1 for p in args.score):
        parser.error("Each score must be between 0 and 1.")
    try:
        models, flows, alerts, threshold = read_run(NOTEBOOK)
    except (OSError, ValueError, KeyError, IndexError) as error:
        parser.error(str(error))

    print("Saved run | Test set used in model selection")
    print(f"{'Model':<18} {'Test F1':>8} {'Elapsed':>11}")
    for name, f1, seconds in models:
        print(f"{name:<18} {f1:8.4f} {seconds:9.1f} s")
    print(f"\nRecorded simulation: {alerts:,} alerts from {flows:,} flows.")
    print(f"Example scores | using the displayed cutoff rounded to {threshold:.3f}")
    for score in args.score:
        print(f"{score:7.3f}  {classify(score, threshold)}")


if __name__ == "__main__":
    main()
