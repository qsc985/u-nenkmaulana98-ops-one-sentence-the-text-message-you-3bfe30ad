"""Write one unsent text message to /output/entry.txt.

Pure Python 3 standard library, no network. Falls back to ./entry.txt
when /output is not writable (for example, when run locally).
"""

import os

SENTENCE = (
    "I'm sorry I let your last call go to voicemail over something "
    "stupid, Dad, I'd give anything to hear you ask if I'd eaten yet "
    "just one more time."
)


def main():
    targets = []
    if os.path.isdir("/output"):
        targets.append(os.path.join("/output", "entry.txt"))
    targets.append("entry.txt")
    for path in targets:
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(SENTENCE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
