"""Cat Ransom.

Writes the cat's out-of-office auto-reply (plus a trailing newline) to the
entry file the grader reads, then prints it. Every configured output target
is attempted on its own so one unwritable path cannot block the rest.
"""

import os

LINE = (
    "My owner is out until Sunday. I have hidden three hair ties, one sock, "
    "and your deadline; find the first two and I may consider the third."
)


def output_targets():
    targets = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if entry_out.endswith(".txt"):
            targets.append(entry_out)
        else:
            targets.append(os.path.join(entry_out, "entry.txt"))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    unique = []
    for path in targets:
        if path not in unique:
            unique.append(path)
    return unique


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-whitespace characters")
    payload = LINE + "\n"
    for path in output_targets():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload)
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
