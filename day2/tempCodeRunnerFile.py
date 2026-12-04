for target in newInput:
    if target != "\n":
        if wp[target] == curr:
            totalDistance += 6
        else:
            if wp[target] > curr:
                totalDistance += (wp[target] - curr)
            elif wp[target] < curr: 
                totalDistance += (wp[target] - curr) + 6
  