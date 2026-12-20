"""Funniest excuse for missing a meeting.

Draft thinking: the excuse has to sound like something a real
employee would actually say to a boss, in one sentence of at
most 20 words. Blaming a calendar reminder is relatable, but
the twist is treating the reminder like a colleague: nodding
at it politely, then carrying on working. That small social
gesture toward a notification is the joke, and it admits the
fault instead of inventing an emergency.
"""

import os

# Final line: nod at the reminder like a colleague, keep working.
LINE = (
    "Sorry I missed it — my calendar reminder fired, I nodded "
    "at it like a colleague, and kept working."
)

MAX_WORDS = 20


def main() -> None:
    # One sentence, at most 20 words, single line.
    line = " ".join(LINE.split())
    words = line.replace("—", " ").split()
    assert 0 < len(words) <= MAX_WORDS, (
        f"line is {len(words)} words, limit {MAX_WORDS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(words)}/{MAX_WORDS} words: {line}")


if __name__ == "__main__":
    main()
