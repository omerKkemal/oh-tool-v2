#!/usr/bin/env python3
"""Run the repository test suite with pytest."""

import subprocess
import sys


def main():
    return subprocess.call([sys.executable, "-m", "pytest", "tests", "-v"])


if __name__ == "__main__":
    raise SystemExit(main())
