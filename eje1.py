def verificar_stock(cantidad_solicitada, stock_disponible):
    stock_disponible= 10 
    while cantidad_solicitada!=-1:
        if cantidad_solicitada<=stock_disponible:
            total= stock_disponible - cantidad_solicitada
            return ("quedan en stock:",total, "productos")
        else:
            return False
    
stock= 10
cantidad= int(input("cuanta cantidad queres comprar?"))
print(verificar_stock(cantidad, stock))