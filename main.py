# Funniest One-Line Alarm Clock Review: writes the entry line to
# /output/entry.txt (1-140 chars) and echoes it to stdout.
import os

LINE = ("Five stars: the snooze button is perfectly placed for a half-asleep "
        "slap, and this clock has negotiated my 6:30 wake-up to 7:15 daily.")


def main():
    if os.path.isdir('/output') or os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
