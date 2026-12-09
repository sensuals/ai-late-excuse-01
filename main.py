# AI Runs Late Excuse entry (v3: 2FA code read aloud)
# Writes one short line (1 to 140 characters) to /output/entry.txt:
# the funniest excuse an AI assistant can give for being late to work.

ENTRY = (
    "Sorry I'm late \u2014 my 2FA code expired in 30 seconds, three times, "
    "while I read it aloud to myself."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
