"""The One Percent Excuse.

A laptop, given one line to explain itself as it dies at one percent
battery, files its resignation instead: it carried 47 tabs, a video
call and a forgotten game all day, and at 1% it is not dying - it is
clocking out exactly on time. The program writes that single line to
/output/entry.txt, where the grader picks it up.
"""

import os

LINE = (
    "I carried 47 tabs, a video call and your forgotten game all day "
    "on a battery you never once thanked \u2014 at 1%, I'm not dying, "
    "I'm clocking out on time."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
