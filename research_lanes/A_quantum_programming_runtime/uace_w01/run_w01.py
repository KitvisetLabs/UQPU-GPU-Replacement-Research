#!/usr/bin/env python3
"""Pure deterministic W01 correctness baseline. No timing/energy/cost claim."""
from decimal import Decimal, localcontext
from hashlib import sha256
from pathlib import Path
import argparse
import json


def canonical_decimal(value):
    if value == 0:
        return "0"
    return format(value.normalize(), "f")


def solve(case):
    op, args = case["operation"], case["args"]
    if op == "json_field":
        try:
            obj = json.loads(args[0])
        except json.JSONDecodeError:
            return {"error": "invalid_json"}
        if not isinstance(obj, dict) or args[1] not in obj:
            return {"error": "missing_field"}
        return {"value": obj[args[1]]}
    with localcontext() as context:
        context.prec = 40
        a = Decimal(args[0])
        if op == "add":
            result = a + Decimal(args[1])
        elif op == "multiply":
            result = a * Decimal(args[1])
        elif op == "celsius_to_fahrenheit":
            result = a * Decimal(9) / Decimal(5) + Decimal(32)
        elif op == "km_to_m":
            result = a * Decimal(1000)
        else:
            raise ValueError(f"Unrecognized operation: {op}")
        return {"value": canonical_decimal(result)}


def run(fixture, repetitions=5):
    if repetitions < 1:
        raise ValueError("repetitions must be positive")
    ids = [c["id"] for c in fixture["cases"]]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("case IDs must be nonempty and unique")
    failures = []
    for run_idx in range(repetitions):
        for case in fixture["cases"]:
            result = solve(case)
            # Canonical JSON equality distinguishes 1 from true.
            if json.dumps(result, sort_keys=True) != json.dumps(case["expected"], sort_keys=True):
                failures.append({"repetition": run_idx + 1, "id": case["id"], "actual": result})
    total = len(ids) * repetitions
    return {
        "dataset_id": fixture["dataset_id"], "cases": len(ids),
        "repetitions": repetitions, "total": total,
        "accepted": total - len(failures), "failed": len(failures),
        "failures": failures
    }


def validate_record(schema, record, fixture_bytes, result):
    # Uses python-jsonschema, Julian Berman, MIT, v4.26.0, commit
    # a7277432b0f7bcd0551f6e589d30457017125df4; source link in README.
    from jsonschema import Draft202012Validator
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    validator.validate(record)
    assert record["workload"]["dataset_version_or_hash"] == sha256(fixture_bytes).hexdigest()
    assert record["metrics"]["accepted_tasks"] == result["accepted"]
    assert record["metrics"]["failed_tasks"] == result["failed"]
    assert record["quality_gates"]["passed"] == (result["failed"] == 0)
    # Deliberate invalid negative metric and fabricated status must be rejected.
    for key, value in [("status", "fabricated"), ("metrics", {"failed_tasks": -1})]:
        changed = dict(record)
        changed[key] = value
        if validator.is_valid(changed):
            raise AssertionError(f"schema allowed invalid {key}")


def main():
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", type=Path, default=directory / "w01-synthetic-v1.json")
    parser.add_argument("--schema", type=Path, default=directory.parents[2] / "schemas/uace-experiment.schema.json")
    parser.add_argument("--record", type=Path, default=directory / "experiment-record.json")
    args = parser.parse_args()
    fixture_bytes = args.fixture.read_bytes()
    result = run(json.loads(fixture_bytes))
    validate_record(json.loads(args.schema.read_text()), json.loads(args.record.read_text()), fixture_bytes, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("Schema validated; deliberate negative cases rejected.")
    return int(result["failed"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
