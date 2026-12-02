sign = input("write a parenthesis: ").strip()
counter = 0
is_balanced = True  

for i in sign:
    
    if counter < 0:
        break

    
    if i == "(":
        counter += 1
    elif i == ")":
        counter -= 1


if counter < 0 or counter != 0:
    print("Not balanced")
else:
    print("Balanced")