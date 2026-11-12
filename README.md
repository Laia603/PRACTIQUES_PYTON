[calculadora.py](https://github.com/user-attachments/files/34740810/calculadora.py)

import math

def suma():
    a = float(input("Primer nombre: "))
    b = float(input("Segon nombre: "))
    print("Resultat:", a + b)

def resta():
    a = float(input("Primer nombre: "))
    b = float(input("Segon nombre: "))
    print("Resultat:", a - b)

def multiplicacio():
    a = float(input("Primer nombre: "))
    b = float(input("Segon nombre: "))
    print("Resultat:", a * b)

def divisio():
    a = float(input("Dividend: "))
    b = float(input("Divisor: "))

    if b == 0:
        print("Error: No es pot dividir per zero.")
    else:
        print("Resultat:", a / b)

def sinus():
    angle = float(input("Angle en graus: "))
    resultat = math.sin(math.radians(angle))
    print("sin(", angle, ") =", resultat)

def cosinus():
    angle = float(input("Angle en graus: "))
    resultat = math.cos(math.radians(angle))
    print("cos(", angle, ") =", resultat)

def tangent():
    angle = float(input("Angle en graus: "))
    resultat = math.tan(math.radians(angle))
    print("tan(", angle, ") =", resultat)

def pitagores():
    print("Calcul de la hipotenusa")
    catet1 = float(input("Catet 1: "))
    catet2 = float(input("Catet 2: "))

    hipotenusa = math.sqrt(catet1**2 + catet2**2)
    print("Hipotenusa =", hipotenusa)

def teorema_sinus():
    costat1 = float(input("Costat conegut: "))
    angle1 = float(input("Angle oposat (graus): "))
    angle2 = float(input("Nou angle (graus): "))

    costat2 = costat1 * math.sin(math.radians(angle2)) / math.sin(math.radians(angle1))
    print("Costat desconegut =", costat2)

def teorema_cosinus():
    a = float(input("Costat a: "))
    b = float(input("Costat b: "))
    angle = float(input("Angle entre els costats (graus): "))

    c = math.sqrt(
        a**2 + b**2 -
        2 * a * b * math.cos(math.radians(angle))
    )

    print("Tercer costat =", c)

def primer_grau():
    print("Equació de la forma ax + b = 0")

    a = float(input("a = "))
    b = float(input("b = "))

    if a == 0:
        if b == 0:
            print("Infinites solucions.")
        else:
            print("No té solució.")
    else:
        x = -b / a
        print("x =", x)

def segon_grau():
    print("Equació de la forma ax² + bx + c = 0")

    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))

    if a == 0:
        print("No és una equació de segon grau.")

        resposta = input("Vols resoldre aquesta equació de primer grau? (s/n): ").lower()

        if resposta == "s":
            if b == 0:
                if c == 0:
                    print("Infinites solucions.")
                else:
                    print("No té solució.")
            else:
                x = -c / b
                print("x =", x)

        return

    delta = b**2 - 4*a*c

    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)

        print("Dues solucions reals:")
        print("x1 =", x1)
        print("x2 =", x2)

    elif delta == 0:
        x = -b / (2*a)

        print("Una sola solució:")
        print("x =", x)

    else:
        part_real = -b / (2*a)
        part_imaginaria = math.sqrt(-delta) / (2*a)

        print("Solucions complexes:")
        print(f"x1 = {part_real} + {part_imaginaria}i")
        print(f"x2 = {part_real} - {part_imaginaria}i")

while True:
    print("\nBenvingut/benvinguda a la calculadora de Laia")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicació")
    print("4. Divisió")
    print("5. Sinus")
    print("6. Cosinus")
    print("7. Tangent")
    print("8. Pitàgores")
    print("9. Teorema del sinus")
    print("10. Teorema del cosinus")
    print("11. Equació de primer grau")
    print("12. Equació de segon grau")
    print("0. Sortir")

    opcio = input("Escull una opció: ")

    if opcio == "1":
        suma()
    elif opcio == "2":
        resta()
    elif opcio == "3":
        multiplicacio()
    elif opcio == "4":
        divisio()
    elif opcio == "5":
        sinus()
    elif opcio == "6":
        cosinus()
    elif opcio == "7":
        tangent()
    elif opcio == "8":
        pitagores()
    elif opcio == "9":
        teorema_sinus()
    elif opcio == "10":
        teorema_cosinus()
    elif opcio == "11":
        primer_grau()
    elif opcio == "12":
        segon_grau()
    elif opcio == "0":
        print("Fins aviat!")
        break
    else:
        print("Opció no vàlida.")
