import os

LINE = (
    "Hi, I can't come in today \u2014 I swallowed my alarm clock's "
    "snooze button in my sleep and now I beep every nine minutes. "
    "Please don't put me on speaker."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
