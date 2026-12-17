import os

# Grandma's funniest one-liner: one incident, a precise count, a named
# victim, direct address to the grandchild, and a consequence close.
# 102 characters, inside the 120-character gate.
ENTRY = (
    "Darling, Father Mike ate 3 of your 'mints' at bingo "
    "and just blessed the organ because it's breathing."
)


def main():
    out = os.environ.get("OUTPUT") or os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
