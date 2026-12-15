import os

LINE = (
    "Bitcoin closes Friday, Dec 18 at $46,250: crowded shorts cover into "
    "quarterly expiry after the 5% flush to $44,800 held $43,900 support."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, one exact number, one reason.
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
