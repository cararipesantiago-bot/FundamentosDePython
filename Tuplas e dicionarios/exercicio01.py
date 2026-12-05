# 1. Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.

coordenadas = (-23.6229, -46.5548)
latitude, longitude = coordenadas

print(f"latitude: {latitude}")
print(f"longitude: {longitude}")

# coordenadas[0] = -60.0000 # irá da erro por conta que a tupla é constante