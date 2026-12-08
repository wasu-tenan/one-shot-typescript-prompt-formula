#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

Stdlib only. Deterministic: the same entry text is written on every run.
Output directory: --output, else $MAKEFUN_OUTPUT_DIR, else /output.
"""

import argparse
import os
import sys

ENTRY = """You are a senior TypeScript engineer. Build [APP] in TypeScript 5 + [STACK], in one pass, no follow-ups.

WHAT: [FEATURES]. One repo, one entrypoint, complete and runnable.

RULES (non-negotiable):
- strict mode; no any, as any, @ts-ignore, @ts-expect-error, eslint-disable.
- Type every function, return, and boundary. Validate all external input at runtime (zod); fail with typed errors, never silent fallbacks.
- Every error path handled explicitly; no unhandled rejections, no TODOs, no stubs.

VERIFY (before you say done):
- Run npm run build, npm test, npm run lint. All green, zero warnings.
- Tests cover every public function, edge case, and error path.
- Report proof: the commands you ran, the test count, failures (0), and the lint result. Any failure: fix the cause, re-run the whole gate, never ship red.
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the prompt formula to entry.txt"
    )
    parser.add_argument(
        "--output",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
