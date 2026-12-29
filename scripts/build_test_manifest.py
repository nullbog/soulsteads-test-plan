#!/usr/bin/env python3
"""Print the reviewed Markdown plan as JSON. Reject incomplete or stale concepts."""
import json
import sys

sys.dont_write_bytecode = True
from plan import manifest

if __name__ == "__main__":
    try:
        print(json.dumps(manifest(), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
