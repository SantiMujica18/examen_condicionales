print("///////////////////////////////////////////////////////////////////")
print("El aporte debe de ser mayor a 120 mil y menor a 200 mil")
print("Trate de no exceder estos valores") 

activo1 = True
socio1 = int(input("Ingresar el monto a depositar en el primer mes: "))

print("///////////////////////////////////////////////////////////////////")

if socio1 >= 120 and socio1 <= 200:
    print("Aporte recibido correctamente")
else:
    print("Aporte no válido")
    socio1 = int(input("Corrija aporte: "))

    if socio1 >= 120 and socio1 <= 200:
        print(f"Aporte recibido correctamente {socio1}")
    else:
        print("Socio 1 retirado")
        activo1 = False

print("///////////////////////////////////////////////////////////////////")

if activo1:
    socio1_2 = int(input("Ingresar el monto a depositar en el segundo mes: "))

    if socio1_2 >= 120 and socio1_2 <= 200:
            print("Aporte recibido correctamente")
            if socio1_2 > socio1:
                    print(f"Aporte recibido correctamente incrementado {socio1_2}")
    else:
        print("Aporte no válido")
        socio1 = int(input("Corrija aporte: "))

        if socio1 >= 120 and socio1 <= 200:
            print(f"Aporte recibido correctamente {socio1_2}")
        else:
            print("Socio 1 retirado")
            activo1 = False

print("///////////////////////////////////////////////////////////////////")

if activo1:
    socio1_3 = int(input("Ingresar el monto a depositar en el tercer mes: "))

    if socio1_3 >= 120 and socio1_3 <= 200:
            print("Aporte recibido correctamente")
            if socio1_3 > socio1:
                    print(f"Aporte recibido correctamente incrementado {socio1_3}")
    else:
        print("Aporte no válido")
        socio1 = int(input("Corrija aporte: "))

        if socio1 >= 120 and socio1 <= 200:
            print(f"Aporte recibido correctamente {socio1_3}")
        else:
            print("Socio 1 retirado")
            activo1 = False

            
print("///////////////////////////////////////////////////////////////////")
print("Vamos con el segundo socio!!")
activo2 = True
socio2 = int(input("Ingresar el monto a depositar en el primer mes: "))

print("///////////////////////////////////////////////////////////////////")

if socio2 >= 120 and socio2 <= 200:
    print("Aporte recibido correctamente")
else:
    print("Aporte no válido")
    socio2 = int(input("Corrija aporte: "))

    if socio2 >= 120 and socio2 <= 200:
        print(f"Aporte recibido correctamente {socio2}")
    else:
        print("Socio 2 retirado")
        activo2 = False

print("///////////////////////////////////////////////////////////////////")

if activo2:
    socio2_2 = int(input("Ingresar el monto a depositar en el segundo mes: "))

    if socio2_2 >= 120 and socio2_2 <= 200:
            print("Aporte recibido correctamente")
            if socio2_2 > socio2:
                    print(f"Aporte recibido correctamente incrementado {socio2_2}")
    else:
        print("Aporte no válido")
        socio2 = int(input("Corrija aporte: "))

        if socio2 >= 120 and socio2 <= 200:
            print(f"Aporte recibido correctamente {socio2_2}")
        else:
            print("Socio 2 retirado")
            activo2 = False

print("///////////////////////////////////////////////////////////////////")

if activo2:
    socio2_3 = int(input("Ingresar el monto a depositar en el tercer mes: "))

    if socio2_3 >= 120 and socio2_3 <= 200:
            print("Aporte recibido correctamente")
            if socio2_3 > socio2:
                    print(f"Aporte recibido correctamente incrementado {socio2_3}")
    else:
        print("Aporte no válido")
        socio2 = int(input("Corrija aporte: "))

        if socio2 >= 120 and socio2 <= 200:
            print(f"Aporte recibido correctamente {socio2_3}")
        else:
            print("Socio 2 retirado")
            activo2 = False


print("///////////////////////////////////////////////////////////////////")
print("Vamos con el tercer socio!!")
activo3 = True
socio3 = int(input("Ingresar el monto a depositar en el primer mes: "))

print("///////////////////////////////////////////////////////////////////")

if socio3 >= 120 and socio3 <= 200:
    print("Aporte recibido correctamente")
else:
    print("Aporte no válido")
    socio3 = int(input("Corrija aporte: "))

    if socio3 >= 120 and socio3 <= 200:
        print(f"Aporte recibido correctamente {socio3}")
    else:
        print("Socio 3 retirado")
        activo3 = False

print("///////////////////////////////////////////////////////////////////")

if activo3:
    socio3_2 = int(input("Ingresar el monto a depositar en el segundo mes: "))

    if socio3_2 >= 120 and socio3_2 <= 200:
            print("Aporte recibido correctamente")
            if socio3_2 > socio3:
                    print(f"Aporte recibido correctamente incrementado {socio3_2}")
    else:
        print("Aporte no válido")
        socio3 = int(input("Corrija aporte: "))

        if socio3 >= 120 and socio3 <= 200:
            print(f"Aporte recibido correctamente {socio3_2}")
        else:
            print("Socio 3 retirado")
            activo3 = False

print("///////////////////////////////////////////////////////////////////")

if activo3:
    socio3_3 = int(input("Ingresar el monto a depositar en el tercer mes: "))

    if socio3_3 >= 120 and socio3_3 <= 200:
            print("Aporte recibido correctamente")
            if socio3_3 > socio3:
                    print(f"Aporte recibido correctamente incrementado {socio3_3}")
    else:
        print("Aporte no válido")
        socio3 = int(input("Corrija aporte: "))

        if socio3 >= 120 and socio3 <= 200:
            print(f"Aporte recibido correctamente {socio3_3}")
        else:
            print("Socio 3 retirado")
            activo3 = False


suma_socio1 = 0
suma_socio2 = 0 
suma_socio3 = 0

if activo1:
    suma_socio1 = socio1 + socio1_2 + socio1_3
    print(f"Lo que logro acomular en los meses fue {suma_socio1}")
else:
    total = socio1 * 0.90
    print(f"socio 1 esto es lo que le queda {total}") 

if activo2: 
    suma_socio2 = socio2 + socio2_2 + socio2_3
    print(f"Lo que logro acomular en los meses fue {suma_socio2}")

else: 
    tota2 = socio2 * 0.90
    print(f"socio 2 esto es lo que le queda {tota2}") 

if activo3: 
    suma_socio3 = socio3 + socio3_2 + socio3_3
    print(f"Lo que logro acomular en los meses fue {suma_socio3}")

else: 
    tota3 = socio3 * 0.90
    print(f"socio 3 esto es lo que le queda {tota3}") 