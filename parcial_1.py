dni= int(input("ingrese dni: "))

u_d_dni= dni % 10

numero1= u_d_dni % 10 - 1
numero2= u_d_dni % 10 - 2
numero3= u_d_dni % 10 + 1
numero4= u_d_dni % 10 + 2

if numero1 >= 10:
    numero1= numero1 - 10
elif numero1 <= -1:
    numero1 + 10
    
if numero2 >= 10:
    numero2= numero2 - 10
elif numero2 <= -1:
    numero2= numero2 + 10
    
if numero3 >= 10:
    numero3= numero3 - 10
elif numero3 <= -1:
    numero3= numero3 + 10

if numero4>= 10:
    numero4= numero4 - 10
elif numero4 <= -1:
    numero4= numero4 + 10

if u_d_dni % 2 != 0:
    print (u_d_dni, numero1, numero2, numero3, numero4)
elif u_d_dni % 2 == 0:
    print (numero1,numero2,u_d_dni,numero3,numero4)
elif u_d_dni == 0:
    print (numero1, numero2, numero3, numero4, u_d_dni)


eleccion= int(input("elija un numero: "))

if eleccion == u_d_dni:
    print ("ok")
else:
    print("error")
    