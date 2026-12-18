from pathlib import Path

letter = "I hereby resign as your house cat. I bit your hand to stop the petting. You sent in the other one."
Path("/output/entry.txt").write_bytes(letter.encode("utf-8"))
