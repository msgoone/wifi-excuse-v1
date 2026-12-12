"""One-line excuse from the Wi-Fi router itself, written to /output/entry.txt."""

import os

LINE = (
    "47 devices, one blinking light, zero days off since 2019: "
    "I didn't drop you, I finally took lunch."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
