"""Check the optional `profile` block of each subnet.json against schema.json.

Only `profile` is checked: the rest of schema.json predates this script and is
not enforced. On top of the schema, `updatedAt` may be at most one day ahead
of today in UTC (a contributor east of UTC may already be on the next day).

Usage:
  python validate_profiles.py [subnet.json ...]
      default: every data/<netuid>/subnet.json; exits 1 if any profile is invalid
  python validate_profiles.py --expect-invalid fixture.json ...
      exits 1 unless EVERY file given is invalid (CI uses it on tests/fixtures/invalid)
"""
import datetime
import glob
import json
import sys

from jsonschema import Draft7Validator


def profile_errors(validator, path):
    with open(path) as f:
        subnet = json.load(f)
    if "profile" not in subnet:
        return []
    profile = subnet["profile"]
    errors = []
    for error in sorted(validator.iter_errors(profile), key=lambda e: list(e.path)):
        where = "profile" + "".join(f"[{p!r}]" if isinstance(p, str) else f"[{p}]" for p in error.path)
        errors.append(f"{where}: {error.message}")
    updated = profile.get("updatedAt") if isinstance(profile, dict) else None
    if isinstance(updated, str):
        try:
            today = datetime.datetime.now(datetime.timezone.utc).date()
            if datetime.date.fromisoformat(updated) > today + datetime.timedelta(days=1):
                errors.append(f"profile['updatedAt']: {updated!r} is in the future")
        except ValueError:
            pass  # the schema's format check already reports it
    return errors


def main(args):
    expect_invalid = args[:1] == ["--expect-invalid"]
    paths = args[1:] if expect_invalid else args
    paths = paths or sorted(glob.glob("data/*/subnet.json"))
    schema = json.load(open("schema.json"))["properties"]["profile"]
    validator = Draft7Validator(schema, format_checker=Draft7Validator.FORMAT_CHECKER)

    if expect_invalid:
        passed = [path for path in paths if not profile_errors(validator, path)]
        for path in passed:
            print(f"{path}: expected to be invalid, but it passed")
        if passed:
            return 1
        print(f"all {len(paths)} invalid fixtures rejected")
        return 0

    failed = 0
    for path in paths:
        errors = profile_errors(validator, path)
        for error in errors:
            print(f"{path}: {error}")
        failed += bool(errors)
    if failed:
        print(f"{failed} invalid profile(s)")
        return 1
    print(f"profiles OK ({len(paths)} files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
