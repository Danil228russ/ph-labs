heights = []
while True:
    s = input()
    if s == "!":
        break
    h = int(s)
    if 150 <= h <= 190:
        heights.append(h)

print(len(heights))
if heights:
    print(min(heights), max(heights))