"""Taste of Home: One Line, One Trick.

The dish is ayam goreng lengkuas, Indonesian fried chicken buried under
a rubble of spiced grated galangal. The one trick that makes it taste
like home is frying those galangal crumbs separately from the chicken,
so they stay shatteringly crisp instead of steaming soft against the
skin, then showering them over at the table.

The line is built in three beats: the dish, the trick, and the family
memory the crunch triggers -- kids fighting over the crispy bits left
in the pan. That last image is the humour and the home in one move,
and it grows straight out of the cooking rather than sitting on top.

This program writes the line, unchanged, to /output/entry.txt and
verifies the file it wrote, so any stray edit fails loudly instead of
silently changing the entry.
"""

import os

LINE = (
    "Mum's ayam goreng lengkuas: she fries the spiced galangal crumbs "
    "separately and showers them over steaming, crackling chicken, so "
    "every bite crunches like the pan bits we kids used to fight over."
)

# Exact character count of LINE, checked on every run.
EXPECTED_CHARS = 195


def verify(text):
    """Check the entry is exactly the intended single line."""
    assert text == LINE, "entry text drifted from the intended line"
    assert len(text) == EXPECTED_CHARS, len(text)
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert text == text.strip(), "leading/trailing whitespace"
    assert "  " not in text, "double space"
    assert text.endswith("."), "ends with a full stop"
    return text


def main():
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        verify(f.read())


if __name__ == "__main__":
    main()
