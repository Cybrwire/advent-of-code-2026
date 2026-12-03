from collections import Counter
from pathlib import Path

filePath = Path(__file__).parent / "input.txt"

with open(filePath, "r", encoding="utf-8") as file:
    content = file.read()
    cleaned = content.splitlines()
    last3    = Counter(cleaned).most_common()[-3:]
    print(last3)
