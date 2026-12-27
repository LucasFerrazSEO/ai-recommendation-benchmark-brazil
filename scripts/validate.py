"""Validate every edition, or only the folders given.

Usage: python scripts/validate.py [editions/2026-10-05-insurance-brokers ...]
"""
import sys

import benchmark


def main(arguments):
    folders = arguments or benchmark.edition_dirs()
    failed = False
    for folder in folders:
        errors = benchmark.validate_edition(folder)
        print("%s %s" % ("FAIL" if errors else "OK  ", folder))
        for error in errors:
            print("     - " + error)
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
