def calcular_envio(distancia_km):
    costo=2000
    if distancia_km >=0 and distancia_km <=5:
        return costo
    elif distancia_km >5:
        totalkm= distancia_km - 5 
        total= totalkm * 500
        return total + costo
    
distancia= int(input("Cuanta disancia en km recorriste?"))