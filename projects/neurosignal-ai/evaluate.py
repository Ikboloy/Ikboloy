"""Print reproducible synthetic-only model evaluation as JSON."""
import json
from core import train_and_evaluate

if __name__ == "__main__":
    _, report = train_and_evaluate()
    print(json.dumps(report, indent=2))
