first = [3, 1, 4, 7, 12, 3, 8]

index = 0

for i in range(len(first)-1):
    for j in range(len(first)-1):
        if first[j] > first[j+1]:
            first[j], first[j+1] = first[j+1], first[j]
            

print(first)