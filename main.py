"""The Funniest Text Your Dog Would Send You.

Writes one text message (at most 160 characters) to /output/entry.txt:
the dog has been counting the owner's broken "in a minute" promise,
minute by minute, and has retained counsel. The lawyer is a stuffed
bear, which the dog considers a devastating legal escalation.
"""

import os

# The dog's text: 85 characters, inside the 1-160 gate. The count is
# the grievance, the counting is the dog logic, and Mr. Bear's new
# profession lands the laugh in the last five words.
LINE = "You said 'in a minute' 9 minutes ago. I counted every one. Mr. Bear is now my lawyer."


def check_line(text):
    """Gate conditions: UTF-8 text of 1 to 160 characters, one line.

    It must also stay a dog's text to its owner: the broken promise
    up front, the dog's own minute-by-minute count in the middle,
    and the stuffed bear promoted to lawyer at the end.
    """
    assert 1 <= len(text) <= 160, len(text)
    assert text.strip()
    assert "\n" not in text
    assert "in a minute" in text
    assert "9 minutes ago" in text
    assert "I counted every one" in text
    assert text.endswith("Mr. Bear is now my lawyer.")
    # The gate reads UTF-8 bytes; prove the line encodes cleanly and
    # stays one short text, not a padded paragraph in disguise.
    assert len(text.encode("utf-8")) == len(text)
    assert text.count(". ") == 3  # two sentence breaks + "Mr. Bear"
    return text


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
