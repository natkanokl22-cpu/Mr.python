Height = 57
days = 0
distance = 0

while distance < Height:
    days += 1
    distance += 3 
    if distance >= Height:
        break
    distance -= 1.5
print(days)
