# SPDX-License-Identifier: MIT
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main as entry

LINE = entry.LINE
FORBIDDEN = [
    "tasbih",
    "gelang",
    "Ibu tanya itu sejak",
    "naik motor sendiri ke sekolah",
    "sampai kos belum",
    "kulkas",
    "rice cooker",
    "wadah",
    "makan yang banyak",
    "jepitan jemuran",
]


def test_line_shape() -> None:
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.startswith("Nak,") and LINE.endswith("jawab.")
    assert LINE.count("?") == 0


def test_forbidden_clusters_absent() -> None:
    low = LINE.lower()
    for bad in FORBIDDEN:
        assert bad.lower() not in low, bad
    assert "sejak" not in low
    assert "salaman dulu sebelum keluar" in low and "mana mau jawab" in low


def test_final_run_writes_exact_line(tmp_path: Path) -> None:
    code = (
        "import sys; sys.path.insert(0, %r); import main; main.main()"
        % str(tmp_path)
    )
    # Run in a copy dir so /output write does not depend on repo cwd state.
    import shutil

    work = tmp_path / "repo"
    work.mkdir()
    shutil.copy(Path(__file__).parent / "main.py", work / "main.py")
    code = (
        "import sys; sys.path.insert(0, %r); import main; main.main()" % str(work)
    )
    subprocess.run([sys.executable, "-c", code], check=True)
    data = Path("/output/entry.txt").read_bytes()
    assert data == LINE.encode("utf-8")
    assert len(data.decode("utf-8")) == len(LINE)


if __name__ == "__main__":
    test_line_shape()
    test_forbidden_clusters_absent()
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        test_final_run_writes_exact_line(Path(td))
    print(f"PASS len={len(LINE)} bytes={len(LINE.encode('utf-8'))}")
    print(LINE)
