# Calculadora básica
# Funciones para las operaciones aritméticas 

print("Calculadora")
def suma():
 num1 = float(input("Número 1: "))
 num2 = float(input("Número 2: "))
 print(f"{num1} + {num2} = {num1 + num2}")
def resta():
 num1 = float(input("Número 1: "))
 num2 = float(input("Número 2: "))
 print(f"{num1} - {num2} = {num1 - num2}")
def multiplicacion():
 num1 = float(input("Número 1: "))
 num2 = float(input("Número 2: "))
 print(f"{num1} * {num2} = {num1 * num2}")
def division():
 num1 = float(input("Número 1: "))
 num2 = float(input("Número 2: "))
 if num2 != 0:
  print(f"{num1} / {num2} = {num1 / num2}")
 else:
  print("Error: División por cero")
# menú de la calculadora
while True:
 print ("1. Suma")
 print("2. Resta")
 print("3. Multiplicación")
 print("4. División")
 print("5. Salir")
 opcion = input("Elige una opción: ")
 if opcion == "1":
  suma()
 elif opcion == "2":
  resta()
 elif opcion == "3":
  multiplicacion()
 elif opcion == "4":
  division()
 elif opcion == "5":
  print("Hasta luego!")
  break # final del programa 
 else:
  print("Opción inválida")