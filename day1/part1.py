from collections import Counter
from pathlib import Path
# read fiole
filePath = Path(__file__).parent / "input.txt"
with open(filePath, "r", encoding="utf-8") as file:
    content = file.read()
    cleaned = content.splitlines()
    top3 = Counter(cleaned).most_common(3)
    print(top3)
# loop 
# dictionary of nums: count
# if num not in dic, add to dic
# if num in dic, increment count

# sort dic

# return top 3 nums