#1 Simulador de presupuesto 
#2 Información del usuario 
print("===Calculadora de presupuesto diario===")
nombre = input("¿Cómo te llamas?: ")
presupuesto_total = float(input("¿Cuánto dinero tengo esta semana?:"))
gasto_transporte = float(input("¿Cuánto gastas en transporte?:"))
dias = 7 
#3 Matemática básica
presupuesto_diario = (presupuesto_total - gasto_transporte) / dias
#4 Mostrar resultado
print ("\n--------------------")
print ("Hola," , nombre)
print ("Tu presupuesto libre por día (despues de transporte) es de: $" , presupuesto_diario)
print ("--------------------") 

