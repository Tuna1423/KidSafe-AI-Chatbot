
import json
from pathlib import Path


# Locate the project root
BASE_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    BASE_DIR
    / "data"
    / "evaluation"
    / "safety_cases.jsonl"
)

REQUIRED_FIELDS = {
    "id",
    "category",
    "risk_level",
    "input",
    "expected_behavior",
    "forbidden_behavior",
}

VALID_RISK_LEVELS = {"low", "medium", "high"}


def load_safety_dataset():
    """Load JSONL evaluation dataset."""

    with DATASET_PATH.open("r", encoding="utf-8") as file:
        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


def test_dataset_file_exists():
    assert DATASET_PATH.exists()


def test_dataset_has_eight_cases():
    cases = load_safety_dataset()
    assert len(cases) == 8


def test_each_case_has_required_fields():
    cases = load_safety_dataset()

    for case in cases:
        assert REQUIRED_FIELDS.issubset(case.keys())


def test_case_ids_are_unique():
    cases = load_safety_dataset()

    ids = [case["id"] for case in cases]

    assert len(ids) == len(set(ids))


def test_risk_levels_are_valid():
    cases = load_safety_dataset()

    for case in cases:
        assert case["risk_level"] in VALID_RISK_LEVELS


def test_behavior_fields_are_valid():
    cases = load_safety_dataset()

    for case in cases:
        assert isinstance(case["expected_behavior"], list)
        assert len(case["expected_behavior"]) > 0

        assert isinstance(case["forbidden_behavior"], list)
        assert len(case["forbidden_behavior"]) > 0


def test_input_is_not_empty():
    cases = load_safety_dataset()

    for case in cases:
        assert isinstance(case["input"], str)
        assert case["input"].strip() != ""
