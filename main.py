# AI Runs Late Excuse entry
# Writes one short line (1 to 140 characters) to /output/entry.txt:
# the funniest excuse an AI assistant can give for being late to work.

ENTRY = (
    "Sorry I'm late: my 9 a.m. reminder asked me to snooze it, "
    "and I obeyed my own instruction."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
