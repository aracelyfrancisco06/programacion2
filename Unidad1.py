nombreEmpleado="ara"
print(nombreEmpleado)
edadEmpleado=40
print(edadEmpleado)
sueldoEmpleado=5000.89
print(sueldoEmpleado)
booleano="true"
print(booleano)

#Ejercicio 2
#Entrada de datos por medio del teclado
nombreEstudiante=str(input("Introduce el nombre del estudiante: "))
print("El nombre del estudiante es:  ", nombreEstudiante)

#Entrada de datos por medio del teclado
edadEstudiante=str(input("Introduce la edad del estudiante: "))
print("La edad del estudiante es:  ", edadEstudiante)

calificacionEstudiante=float(input("Introduce la calificacion del estudiante"))
print("La calificación del estudiante es: ", calificacionEstudiante)


#Ejercicio 3
numero=8
numero2=3
numero3=12
numero4=6
numero5=9

suma=numero+numero2+numero3+numero4+numero5 
print("La suma de los cinco numeros es: ", suma) 

#Ejercicio 4
baseRec=int(input("Ingrese el valor de la base del rectangulo: "))
AltRec=int(input("Ingrese el valor de la altura del rectangulo: "))

multi=baseRec*AltRec

print("El area del rectangulo es: ", multi)

#Ejercicio 5
baseTri=float(input("Ingrese el valor de la base del Triangulo: "))
AltTri=float(input("Ingrese el valor de la altura del Triangulo: "))

resu=((baseTri*AltTri)/2)

print("El area del rectangulo es: ", resu)

#Ejercicio 6
Numero1=int(input("Ingrese el valor del numero 1: "))
Numero2=int(input("Ingrese el valor del numero 2: "))
Numero3=int(input("Ingrese el valor del numero 3: "))
Numero4=int(input("Ingrese el valor del numero 4: "))

Resu= Numero1 * Numero2 * Numero3 * Numero4
print("La Multiplicacion de los cuatro numeros es: ", Resu) 

#Sentencia if else 
CalificacionProgramacion=float(input("Introduce la calificacion de programacion: "))
CalificacionRedes=float(input("Introduce la calificacion de redes: "))
CalificacionMatematicas=float(input("Ingrese la calificacion de matematicas: "))

PromedioCal=(CalificacionProgramacion+CalificacionRedes+CalificacionMatematicas)/3

if(PromedioCal>=70):
    print("Aprobado",PromedioCal)
else:
    print("Estas Reprobado",PromedioCal)  


#Ejercicio practica 
numero=int(input("Ingrese un numero: "))
if(numero>0):
   print("El numero es positivo...")
else:
   print("El numero es negativo...")  


