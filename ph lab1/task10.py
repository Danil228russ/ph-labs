while True:
    line = input().strip()
    if line == "":
        continue
    try:
        a = int(line)
    except:
        
        pass
    
    op = input().strip()
    
    if op == "x":
        print(a)
        break
    elif op == "!":
        if a >= 0:
            fact = 1
            for i in range(1, a + 1):
                fact *= i
            print(fact)
    else:
        b = int(input())
        if op == "+":
            print(a + b)
        elif op == "-":
            print(a - b)
        elif op == "*":
            print(a * b)
        elif op == "/":
            if b != 0:
                print(a // b)
        elif op == "%":
            if b != 0:
                print(a % b)