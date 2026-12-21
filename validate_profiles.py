"""Check the optional `profile` block of each subnet.json against schema.json.

Only `profile` is checked: the rest of schema.json predates this script and is
not enforced. Usage: python validate_profiles.py [subnet.json ...]
(default: every data/<netuid>/subnet.json). Exits 1 if any profile is invalid.
"""
import glob
import json
import sys

from jsonschema import Draft7Validator


def main(paths):
    schema = json.load(open("schema.json"))["properties"]["profile"]
    validator = Draft7Validator(schema)
    failed = 0
    for path in paths:
        with open(path) as f:
            subnet = json.load(f)
        if "profile" not in subnet:
            continue
        errors = sorted(validator.iter_errors(subnet["profile"]), key=lambda e: list(e.path))
        for error in errors:
            where = "profile" + "".join(f"[{p!r}]" if isinstance(p, str) else f"[{p}]" for p in error.path)
            print(f"{path}: {where}: {error.message}")
        failed += bool(errors)
    if failed:
        print(f"{failed} invalid profile(s)")
        return 1
    print(f"profiles OK ({len(paths)} files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or sorted(glob.glob("data/*/subnet.json"))))
