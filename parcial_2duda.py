b= 0
while b== 0:
    cc= int(input("ingres cc: "))
    copia= cc
    cantidad_digitos= 0
    suma= 0
    while copia > 0:
        ultimo_digito= copia % 10
        cantidad_digitos= cantidad_digitos+1
        
        if cantidad_digitos % 2 == 0:
            ultimo_digito= ultimo_digito * 2
            if ultimo_digito > 9:
                ultimo_digito= ultimo_digito-9
        
        suma= suma+ ultimo_digito    
        
        copia= copia//10
    
        
    if cantidad_digitos == 16:
        if suma % 10 == 0:
            print("valido")
            b=1
        
        else:
            print("invalido")
    else:
        print("error no tiene 16 numeros")
            
        
    
    
    
    
       
            
                
    

    
    
    