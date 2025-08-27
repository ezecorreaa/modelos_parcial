dni = int(input("Ingrese DNI (8 dígitos): "))
if dni < 10000000 or dni > 99999999:
    print("DNI inválido")
    exit()

tarjeta = int(input("Ingrese Tarjeta (16 dígitos): "))
if tarjeta < 1000000000000000 or tarjeta > 9999999999999999:
    print("Tarjeta inválida")
    exit()

# a) suma de dígitos del DNI
aux = dni
sumaDNI = 0
while aux > 0:
    sumaDNI += aux % 10
    aux //= 10

# b) suma de dígitos impares de la tarjeta (sacando los dos primeros)
aux = tarjeta % (10**14)   # saco los 2 primeros dígitos
sumaTarjeta = 0
pos = 1
while aux > 0:
    dig = aux % 10
    if pos % 2 != 0:   # solo posiciones impares
        sumaTarjeta += dig
    aux //= 10
    pos += 1

# c) cálculos
UD = dni % 10
SS = sumaDNI // 16
T = sumaTarjeta // 16
CVC = UD * SS * T

# d) Red de emisión
prefijo = tarjeta // (10**14)
if prefijo == 34 or prefijo == 37:
    red = "American Express"
elif 51 <= prefijo <= 55:
    red = "Mastercard"
elif prefijo == 43:
    red = "Visa"
else:
    red = "Desconocida"

print("DNI:", dni)
print("Tarjeta:", tarjeta)
print("a:", sumaDNI, "b:", sumaTarjeta)
print("UD:", UD, "SS:", SS, "T:", T)
print("CVC:", CVC)
print("Red:", red)
