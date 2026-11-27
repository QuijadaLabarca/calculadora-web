print("Mi primer juego en Python")
print("NEXUS-01")
temperatura = 25
print("Temperatura:", temperatura)


temperatura = 25
if temperatura > 20:
    print("Temperatura elevada")
nombre = input("¿como te llaman?")
print("Bienvenido", nombre)
numero1 = int(input("Ingresa el primer numero:"))
numero2 = int(input("Ingresa el segundo numero:"))
resultado =  numero1 / numero2
print("El resultado de la division es:",resultado ) 

numero1 = int(input("Ingresar primer numero:"))
numero2 = int(input("Ingresar segundo numero:"))
if numero2 !=0:
    resultado = numero1 / numero2
    print("Resultado:", resultado)
else:
    print("Error: No se puede dividir por cero")    

base = int(input("Ingresa la base:"))
exponente = int(input("Ingresar el exponente"))
resultado = base ** exponente
print("El resultado de la potencia es:", resultado)


print("NEXUS-01 - CALCULADORA")
print("1. Suma")
print("2. Resta")
print("3. Multiplicacion")
print("4. Division")

option = int(input("selecciona una operacion: "))

numero1 =float(input("Primer numero: "))
numero2 =float(input("Segundo numero: "))

if option ==1:
    resultado = numero1 + numero2
elif option ==2:
    resultado = numero1 - numero2 
elif option ==3:
    resultado = numero1 * numero2
elif option ==4:
    if numero2 !=0:
        resultado = numero1 /numero2
    else:
        resultado = "No se puede dividir por cero"
else:
    resultado = "Option no valid"       

print("Resultado:", resultado)


