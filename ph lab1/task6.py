n = int(input())                    
a = n // 100                         
b = (n // 10) % 10                   
c = n % 10                           
max_digit = max(a, b, c)             
min_digit = min(a, b, c)             
mid_digit = a + b + c - max_digit - min_digit
if (max_digit + min_digit) / 2 == mid_digit:  
    print("Вы ввели красивое число")
else:
    print("Жаль, вы ввели обычное число")