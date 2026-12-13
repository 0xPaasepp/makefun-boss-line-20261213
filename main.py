"""One Line to Your Boss You'd Never Send.

Revision: clarified this summary; the printed line is unchanged.

Writes one single line -- the message typed, stared at, and deleted --
to /output/entry.txt and prints it to stdout.

The joke: the boss is impatient at the start and absent for the work,
so the employee is not staff at all, just the loading screen the boss
stares at while waiting. Two exact timestamps carry the specificity,
and the loading-screen reframe is the punchline.
"""

import os

LINE = (
    "Boss, you sent 'any update?' four minutes after assigning it, "
    "then 'nvm' three days after I solved it \u2014 I'm not your "
    "employee, I'm your loading screen."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
