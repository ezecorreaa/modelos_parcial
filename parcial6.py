# Entrada
sexo = input("Ingrese sexo (M/F): ")
dni = int(input("Ingrese DNI (8 dígitos): "))

# Encabezado
if sexo == "M":
    encabezado = 20
else:
    encabezado = 27

# CUIT sin dígito verificador
cuit_sin_verificador = encabezado * 100000000 + dni

# Factores fijos
factores = [5,4,3,2,7,6,5,4,3,2]

# Cálculo de la suma ponderada
suma = 0
aux = cuit_sin_verificador
for i in range(9, -1, -1):   # 10 dígitos
    digito = aux % 10
    suma += digito * factores[i]
    aux //= 10

# Dígito verificador
resto = suma % 11
if resto == 0:
    verificador = 0
else:
    verificador = 11 - resto

# CUIT completo
cuit = cuit_sin_verificador * 10 + verificador
print("El CUIT es:", cuit)
