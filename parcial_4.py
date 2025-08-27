cant_cajones= int(input("ingrese cantidad de cajones, ingrese 0 si no lleva cajones, : "))
color_mueble= int(input("ingrese color, 1:blanco, 2: oscuro, 3: claro, : "))
tipo_mueble= int(input("ingrese tipo de mueble, 1:alacena, 2:bajomesada, :"))
cant_metros= float(input("ingrese cantidad de metros lineales: "))

if cant_cajones <=4:
    precio= cant_cajones*12500
    if color_mueble== 1:
        precio= precio * 15 /100
    elif color_mueble==2:
        precio= precio * 0.05
    if tipo_mueble== 1:
        precio= precio+50000
    elif tipo_mueble==2:
        precio= precio+100000
    precio_metros= cant_metros*6300
    precio= precio + precio_metros

if cant_cajones > 4 and cant_cajones<=10:
    precio= cant_cajones*10100
    if color_mueble== 1:
        precio= precio - (precio*0.15 /100)
    elif color_mueble==2:
        precio= precio * 0.05
    if tipo_mueble== 1:
        precio= precio+50000
    elif tipo_mueble==2:
        precio= precio+100000
    precio_metros= cant_metros*6300
    precio= precio + precio_metros
    

if cant_cajones >10:
    precio= cant_cajones*8200
    if color_mueble== 1:
        precio= precio * 15 /100
    elif color_mueble==2:
        precio= precio * 0.05
    if tipo_mueble== 1:
        precio= precio+50000
    elif tipo_mueble==2:
        precio= precio+100000
    precio_metros= cant_metros*6300
    precio= precio + precio_metros
    
tiempo= cant_cajones*2.5


if tipo_mueble==1:
    tiempo= tiempo+24
elif tipo_mueble==2:
    tiempo= tiempo+ 40
    
tiempo_metro_lineal= cant_metros*2

tiempo= tiempo+ tiempo_metro_lineal

print(precio,tiempo)


    

    