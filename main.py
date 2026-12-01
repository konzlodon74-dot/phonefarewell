# Phone farewell — last words at 1% battery (single line, gate-checked)
LINE = "Tell autocorrect it finally ducking won — and bury me with my 47 unread tabs."

def main():
    assert "\n" not in LINE and "\r" not in LINE, "must be single line"
    assert 1 <= len(LINE) <= 200, "must be 1..200 characters"
    assert LINE.strip(), "must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()
