num1= float(input("digame el primer numero del codigo"))
num2= float(input("digame el segundo numero del codigo"))
if num1>num2:
    totnum= num1*2 - num2/2
    print("el codigo de acceso es:", totnum)
else:
    totnum= num2*2 - num1/2
    print("el codigo de acceso es:", totnum)