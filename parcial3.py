monto_solicitado= int(input("ingrese monto del prestamo: "))
cantidad_de_cuotas= int(input("ingrese cantidad: "))

if monto_solicitado > 1000:
    cuota=1
    if cantidad_de_cuotas ==6:
        capital= monto_solicitado
        
        while cuota<=6:
            
            amortizacion= monto_solicitado/cantidad_de_cuotas
            interes= capital * 10 / 100
            valor_cuota= amortizacion+interes
            
            print(f"el valor de la cuota es:{valor_cuota} ")
            
            capital= capital - amortizacion
            
           
            cuota+= 1
    elif cantidad_de_cuotas==12:
        
        while cuota<=12:
            amortizacion= monto_solicitado/cantidad_de_cuotas
            capital= monto_solicitado - amortizacion
            interes= capital * 15 / 100
            valor_cuota= amortizacion+interes

            print(f"el valor de la cuota es:{valor_cuota} ")
            cuota+= 1

        
    elif cantidad_de_cuotas==24:
        
        while cuota<=24:
            amortizacion= monto_solicitado/cantidad_de_cuotas
            capital= monto_solicitado - amortizacion
            interes= capital * 15 / 100
            valor_cuota= amortizacion+interes

            print(f"el valor de la cuota es:{valor_cuota} ")
            cuota+= 1 
    
else:
    print("error")
    
    

        

        
        
    
   
        