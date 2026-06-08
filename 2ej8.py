import random
num= random.randint(1,100)
for num in range(1,8):
    otnum= int(input("dime un numero para adivinar del 1 al 100"))
    tot= num- otnum
    if otnum==num:
        print("ganaste")
        if tot-num>=10 or tot-num<=10:
                print("caliente")
    else:
        print("frio")
print("ya no tienes mas oportnidades")