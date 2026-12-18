from pathlib import Path

letter = "I resign as your house cat. You gave my spot in bed to a man who has his own apartment."
Path("/output/entry.txt").write_bytes(letter.encode("utf-8"))
