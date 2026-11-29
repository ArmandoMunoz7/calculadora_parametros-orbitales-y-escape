import math
import os
import time

def calc_parametros(masa, radio, altura):
    G = 6.67430e-11
    r_orbtot = radio + altura
    p_orbital = 2 * math.pi * math.sqrt((r_orbtot ** 3) / (G * masa))
    vel_esc = math.sqrt ((2 * G * masa) / radio)
    return(p_orbital, vel_esc)

while True:

    os.system('cls')

    print("============ PARAMETRO ORBITAL Y DE ESCAPE ===========")
    print("\n-------------- MENU --------------")
    print("1. TIERRA\n2. MARTE\n3. JUPITER\n4. SOL\n5. PERSONALIZADO\n6. SALIR")
    print("------------------------------------------------------")

    while True:
        try:
            select = int(input("\nSELECCIONA UNA OPCION DEL MENU: "))
            if select <= 0:
                print("INGRESA UN NUMERO MAYOR A 0. INTENTA NUEVAMENTE")
                continue
            else:
                break
        except ValueError:
            print("INGRESA UN NUMERO VALIDO DEL MENU. INTENTA NUEVAMENTE")

    match select:

        case 1:
            print("\n* TIERRA:\n\nDATOS:\nMASA: 5.972e24 KG\nRADIO: 6.371e6 M")
            masa = 5.972e24
            radio = 6.371e6
            while True:
                try:
                    altura = float(input("ALTURA DEL OBJETO EN METROS: "))
                    if altura <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            segundos, m_s = calc_parametros(masa, radio, altura)

            print("------------------------------------------------------")
            print(f"\nPERIODO ORBITAL: {segundos:,.2f} SEGUNDOS O {segundos / 60:,.2f} MINUTOS")
            print(f"\nVELOCIDAD DE ESCAPE: {m_s:,.2f} M/S O {m_s * 3.6:,.2f} KM/H")
            input()

        case 2:
            print("\n* MARTE:\n\nDATOS:\nMASA: 6.4171e23 KG\nRADIO: 3.3895e6 M")
            masa = 6.4171e23
            radio = 3.3895e6
            while True:
                try:
                    altura = float(input("ALTURA DEL OBJETO EN METROS: "))
                    if altura <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            segundos, m_s = calc_parametros(masa, radio, altura)

            print("------------------------------------------------------")
            print(f"\nPERIODO ORBITAL: {segundos:,.2f} SEGUNDOS O {segundos / 60:,.2f} MINUTOS")
            print(f"\nVELOCIDAD DE ESCAPE: {m_s:,.2f} M/S O {m_s * 3.6:,.2f} KM/H")
            input()

        case 3:
            print("\n* JUPITER:\n\nDATOS:\nMASA: 1.898e27 KG\nRADIO: 6.9911e7 M")
            masa = 1.898e27
            radio = 6.9911e7
            while True:
                try:
                    altura = float(input("ALTURA DEL OBJETO EN METROS: "))
                    if altura <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            segundos, m_s = calc_parametros(masa, radio, altura)

            print("------------------------------------------------------")
            print(f"\nPERIODO ORBITAL: {segundos:,.2f} SEGUNDOS O {segundos / 60:,.2f} MINUTOS")
            print(f"\nVELOCIDAD DE ESCAPE: {m_s:,.2f} M/S O {m_s * 3.6:,.2f} KM/H")
            input()

        case 4:
            print("\n* SOL:\n\nDATOS:\nMASA: 1.989e30 KG\nRADIO: 6.9634e8 M")
            masa = 1.989e30
            radio = 6.9634e8
            while True:
                try:
                    altura = float(input("ALTURA DEL OBJETO EN METROS: "))
                    if altura <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            segundos, m_s = calc_parametros(masa, radio, altura)

            print("------------------------------------------------------")
            print(f"\nPERIODO ORBITAL: {segundos:,.2f} SEGUNDOS O {segundos / 60:,.2f} MINUTOS")
            print(f"\nVELOCIDAD DE ESCAPE: {m_s:,.2f} M/S O {m_s * 3.6:,.2f} KM/H")
            input()

        case 5:
            print("\n* PERSONALIZADO:\n\nINGRESA LOS DATOS QUE SE SOLICITAN:")
            nombre = input("\nNOMBRE: ")
            while True:
                try:
                    masa = float(input(f"\nMASA DE {nombre} EN KG: "))
                    if masa <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            while True:
                try:
                    radio = float(input(f"\nRADIO DE {nombre} EN METROS: "))
                    if radio <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            while True:
                try:
                    altura = float(input("\nALTURA DEL OBJETO EN METROS: "))
                    if altura <= 0:
                        print("INGRESA UN DATO MAYOR A 0.")
                        continue
                    else:
                        break
                except ValueError:
                    print("INGRESA UN DATO NUMERICO CORRECTO.")

            segundos, m_s = calc_parametros(masa, radio, altura)

            print("------------------------------------------------------")
            print(f"\nPERIODO ORBITAL: {segundos:,.2f} SEGUNDOS O {segundos / 60:,.2f} MINUTOS")
            print(f"\nVELOCIDAD DE ESCAPE: {m_s:,.2f} M/S O {m_s * 3.6:,.2f} KM/H")
            input()

        case 6:
            print("CERRANDO EL SISTEMA...\nSISTEMA CERRADO CON EXITO")
            break

        case _:
            print("SELECCIONE UNA OPCION VALIDA DEL MENU")
            time.sleep(2)