num = int(input())           
d1 = num // 1000                       
d2 = (num // 100) % 10                 
d3 = (num // 10) % 10                   
d4 = num % 10                           
min1 = min(d1, d2, d3, d4)
max1 = max(d1, d2, d3, d4)

if d1 != min1 and d1 != max1:
    mid1 = d1
elif d2 != min1 and d2 != max1:
    mid1 = d2
elif d3 != min1 and d3 != max1:
    mid1 = d3
else:
    mid1 = d4


if d1 != min1 and d1 != max1 and d1 != mid1:
    mid2 = d1
elif d2 != min1 and d2 != max1 and d2 != mid1:
    mid2 = d2
elif d3 != min1 and d3 != max1 and d3 != mid1:
    mid2 = d3
else:
    mid2 = d4

if min1 != 0:                        
    result = min1 * 1000 + mid1 * 100 + mid2 * 10 + max1
else:                                   
   
    if mid1 < mid2:
        first = mid1
        second = min1
        third = mid2
    else:
        first = mid2
        second = min1
        third = mid1
    result = first * 1000 + second * 100 + third * 10 + max1

print(result)