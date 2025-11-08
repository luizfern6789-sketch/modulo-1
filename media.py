def calcular_media(*numeros):
    somar = sum (numeros)
    quantidade = len (numeros)
    media = somar / quantidade
    return media

print("media:", calcular_media(10,20,30))

def somar_3(x):
    return x + 3
    
somar = lambda x: x + 3

print("somar 3 a um numero", somar(5))
    