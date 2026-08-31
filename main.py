import os 
os.system("cls")
es_valido = False



CONSULTA_MEDICA = 25000
URGENCIA = 45000
EXAMEN_MEDICO = 30000

nombre = input("ingrese su nombre")
edad = int(input("ingrese su edad"))
tipo_atencion = int(input("ingrese tipo de atencion medica 	1.)Consulta medica. 2.)Atencion de urgencia 3.)Examen medico."))

if tipo_atencion >= 1 and tipo_atencion <= 3:
    es_valido = True 

if  es_valido:
    
    print("vot bien !!")
    if tipo_atencion == 1:
        atencion_str = "Atencion programada"
        precio_atencion = CONSULTA_MEDICA
    elif tipo_atencion == 2:
        atencion_str = "Atencion prioritaria"
        precio_atencion = URGENCIA
        
    else:
        atencion_str = "Examen de diagnostico"
        precio_atencion = EXAMEN_MEDICO

    if edad < 12:
        descuento = 0.20
        clasificacion_edad = "Paciente pediátrico"
    elif edad >=12 and edad <= 64:
        descuento = 0
        clasificacion_edad = "Paciente adulto"
    else:
        descuento = 0.15
        clasificacion_edad = "Paciente adulto mayor"
    
    
    
    valor_descuento = precio_atencion * descuento
    valor_final = precio_atencion - valor_descuento
    
    print(f"---HOSPITAL---")
    print(f"paciente: {nombre}")
    print(f"edad: {edad}")
    print(f"tipo de atencion: {tipo_atencion}")
    print(f"Descuento: {valor_final}")
    print(f"Total a pagar: {valor_final}")
    print(f"Paciente desafio adicional: {clasificacion_edad}")
    print(f"{atencion_str}")
    
        
else:
    print("Tipo de atencion no valido")
    