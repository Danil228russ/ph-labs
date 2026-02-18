n = int(input())
count = 1
row = 1
while count <= n:
    for i in range(row):
        if count <= n:
            print(count, end=" ")
            count += 1
    print()
    row += 1