piez=float(input("ingrese las medidas de las piezas"))
totalpi=0
while piez!=0:
    piez=float(input("ingrese las medidas de las piezas"))    
    if piez>=25 and piez<=30:
        totalpi=+ 1
        totnum = piez + piez
        prom= piez/piez
        print("el promedio es:", prom)
    else:
        totalpie= piez + piez
print("el total de las piezas es:", totalpi)
print("el total de las piezas no exactas es", totalpie, "cm")