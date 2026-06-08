num=float(input("decime un numero"))
if num % 2==1:
    numant=  num-1, num-3, num-5
    numpost= num + 2, num+ 4, num+6
    print("los numeros anteriores impares son:", numant)
    print("los numeros posteriores pares son:", numpost)
else:   
    numpos= num+1, num+3, num+5
    numant= num -2, num-4,num-6
    print("los numeros anteriores pares son:", numant)
    print("los numeros posteriores impares son:", numpos)
