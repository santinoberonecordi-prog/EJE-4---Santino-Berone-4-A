caja= int(input("cuanto pesa tu caja?"))
cap=1500
while caja<=cap:
    otcaj= int(input("cuanto pesa tu caja?"))
    totcaj= caja + otcaj 
    if totcaj- cap>=cap:
        print("puedes seguir agregando peso")
    else:
        print("ya no hay mas espacio")