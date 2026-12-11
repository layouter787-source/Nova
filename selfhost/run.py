#!/usr/bin/env python3
"""Run a Nova program through the interpreter written in Nova itself."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MODULES = (
    ROOT / "selfhost" / "lexer.nv",
    ROOT / "selfhost" / "parser.nv",
    ROOT / "selfhost" / "interpreter.nv",
)
BOOTSTRAP = ROOT / "interpreter" / "nova.py"


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: python selfhost/run.py <program.nv>", file=sys.stderr)
        return 2

    target = Path(args[0]).expanduser().resolve()
    try:
        parts = [path.read_text(encoding="utf-8") for path in MODULES]
    except OSError as exc:
        print("Cannot read self-hosting source: {}".format(exc), file=sys.stderr)
        return 1

    driver = "src = read_file({})\ninterpret(src)\n".format(
        json.dumps(str(target), ensure_ascii=False)
    )
    bundle = "\n\n".join(parts + [driver])

    with tempfile.TemporaryDirectory(prefix="nova-selfhost-") as temp_dir:
        bundle_path = Path(temp_dir) / "nova_interpreter.nv"
        bundle_path.write_text(bundle, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(BOOTSTRAP), str(bundle_path)],
            cwd=str(ROOT),
            check=False,
        )
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())