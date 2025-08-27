total_llamadas = 0
total_FS = 0
total_FH = 0
total_FC = 0
total_C = 0
total_I = 0

bandera = 0

while bandera == 0:
    operador = input("Ingrese operador (O1, O2, O3): ")
    tipo_falla = input("Ingrese tipo de falla (FS, FH, FC): ")
    origen = input("Ingrese origen (C o I): ")

    total_llamadas += 1

    if tipo_falla == "FS":
        total_FS += 1
    elif tipo_falla == "FH":
        total_FH += 1
    else:
        total_FC += 1

    if origen == "C":
        total_C += 1
    else:
        total_I += 1

    respuesta = input("Desea ingresar otra llamada? (S/N): ")
    if respuesta.upper() == "N":
        bandera = 1

print("Cantidad total de llamadas:", total_llamadas)
print("FS:", total_FS, " FH:", total_FH, " FC:", total_FC)

print("FS:", total_FS * 100 / total_llamadas, "%")
print("FH:", total_FH * 100 / total_llamadas, "%")
print("FC:", total_FC * 100 / total_llamadas, "%")

print("C:", total_C, " I:", total_I)
print("C:", total_C * 100 / total_llamadas, "%")
print("I:", total_I * 100 / total_llamadas, "%")
