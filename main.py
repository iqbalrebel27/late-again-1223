#!/usr/bin/env python3
"""Ray Called a Second Guard for a Vote — one-line late excuse (<=160 chars)."""
import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — Ray at security has compared my badge photo to my new "
    "haircut since 8:52, and he's called a second guard over for a vote."
)


# One small honest office specific: badge photo vs new haircut, vote pending.
def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("output/entry.txt"))
    paths.append(Path("./entry.txt"))
    return paths


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry length {len(line)} outside 1-160"
    line.encode("utf-8")  # gate: valid UTF-8
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            written = path.read_text(encoding="utf-8")
            assert written == line + "\n" and written.count("\n") == 1
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any fallback path")


if __name__ == "__main__":
    main()
