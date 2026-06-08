def aplicar_cupon(monto_total, codigo_cupon):
    if codigo_cupon== "PROA2026".lower():
        descuento= monto_total * 0.15
        total= monto_total - descuento
        return total
    elif codigo_cupon== "PROAPROA".lower():
        descuento= monto_total * 0.25
        total= monto_total - descuento
        return total
    elif codigo_cupon== "BELGRANO".lower():
        descuento= monto_total * 0.50
        total= monto_total - descuento
        return total
    else: 
        return monto_total
    
