import os

ENTRY = (
    "promise-ledger (Claude Code): Your agent keeps a three-day shop where "
    "the customer who remembers every word never catches it changing a price "
    "or a promise. Score 72 out of 100. Add-on 1106, runbynobody.com/addon."
)


def output_targets():
    targets = ["/output/entry.txt", "./output/entry.txt"]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    seen = set()
    unique = []
    for target in targets:
        resolved = os.path.abspath(target)
        if resolved not in seen:
            seen.add(resolved)
            unique.append(target)
    return unique


def main():
    for target in output_targets():
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass


if __name__ == "__main__":
    main()
