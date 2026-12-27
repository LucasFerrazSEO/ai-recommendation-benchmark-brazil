"""Check every edition.json against the JSON Schema. Needs the jsonschema package."""
import json
import sys

from jsonschema import Draft202012Validator

import benchmark

schema = json.loads((benchmark.ROOT / "schema/edition.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
failed = False
for folder in benchmark.edition_dirs():
    document = json.loads((folder / "edition.json").read_text(encoding="utf-8"))
    problems = list(validator.iter_errors(document))
    print("%s %s" % ("FAIL" if problems else "OK  ", folder.name))
    for problem in problems:
        print("     - %s: %s" % ("/".join(map(str, problem.path)), problem.message))
    failed = failed or bool(problems)
sys.exit(1 if failed else 0)
