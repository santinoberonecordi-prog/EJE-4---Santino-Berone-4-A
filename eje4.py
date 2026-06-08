def calcular_recargo(monto_actual, metodo_pago):
    if metodo_pago == "tarjeta".lower():
        recargo= monto_actual * 0.10
        total= monto_actual + recargo
        return total
    elif metodo_pago == "efectivo".lower():
        descuento= monto_actual *0.15
        total= monto_actual - descuento
        return total
    elif metodo_pago == "transferencia".lower():
        total = monto_actual
        return total
    
