from pathlib import Path

# read file
filePath = Path(__file__).parent / "input.txt"
with open(filePath, "r", encoding="utf-8") as file:
    c = file.read() # commands in robot program

# waypoint(wp) order
wp   = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}
curr = wp["r"]
totalDistance = 0
newInput = ""


for i in c:
    if i == "r":
        newInput += i

for j in reversed(wp):
    if j == "r":
        continue
    for k in c:
        if j == k:
            newInput += k

for target in newInput:
    if target != "\n":
        if wp[target] == curr:
            totalDistance += 6
        else:
            if wp[target] > curr:
                totalDistance += (wp[target] - curr)
            elif wp[target] < curr: 
                totalDistance += (wp[target] - curr) + 6
            curr = wp[target]


print(totalDistance)
