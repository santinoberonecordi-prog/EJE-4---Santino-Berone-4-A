num=int(input("ingresa un numero"))
for i in range(1,num):
    if num % 3 and num % 5:
        print("fizzbuzz")
    elif num % 3:
        print("fizz")
    else:
        print(i)