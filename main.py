from eje1 import *
from eje2 import *
from eje3 import *
from eje4 import *
from eje5 import *
from eje6 import *

producto= int(input("Que producto queres comprar? 1)Pendrive, 2)Funda, 3)Cargador, 4)Nada"))

if producto==1:
    precio=7500
    stock=7
elif producto==2:
    precio=3500
    stock=5
elif producto==3:
    precio= 9000
    stock= 10
else: 
    print("No compraste nada")

while producto != 4:

    cantidad= int(input("cuanta cantidad queres comprar?"))  

    if cantidad <= stock:
        distancia= float(input("Cuanta disancia en km recorriste?"))
        codigo= input("cual es tu codigo de descuento?")
        metodo= input("cual es tu metodo de pago")
        subtotal_productos= precio * cantidad
        monto_con_descuento= aplicar_cupon(subtotal_productos, codigo)
        monto_con_recargo= calcular_recargo(monto_con_descuento, metodo)
        costo_envio= calcular_envio(distancia)
        total_final= monto_con_recargo + costo_envio
        puntos_totales= calcular_puntos(total_final)
        mostrar_resumen(subtotal_productos, costo_envio, total_final, puntos_totales)
    else:
        print("No hay stock suficiente")
else: 
    print("No compraste nada")