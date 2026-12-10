# SPDX-License-Identifier: MIT
from pathlib import Path

LINE = "Nak, pamitnya yang salaman dulu sebelum keluar — nanti kalau ada apa-apa di jalan, Ibu yang ditanya orang, ayahmu mana mau jawab."
# ponytail: single hardcoded line shipped; add configurability only if gate changes.
# Spoken by the mother at the door each time her child leaves: the salaman reminder,
# then the chain of consequences ending on the father who refuses to answer.
# No object pivot, no since-then time zoom, no kitchen object at the end.


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.startswith("Nak,") and LINE.endswith("jawab.")
    assert "tasbih" not in LINE and "gelang" not in LINE and "sejak" not in LINE
    assert "pamitnya yang salaman dulu" in LINE and "mana mau jawab" in LINE
    assert LINE.count("?") == 0 and LINE.count(" — ") == 1
    assert " — nanti kalau ada apa-apa di jalan," in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
