import math
import time
import os
import numpy as np
from sympy import *
import matplotlib.pyplot as plt

def menu_principal():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('''
    ******************************************************
    *     CALCULADORA DE ECUACIONES DIFERENCIALES        *
    * -Ecuaciones diferenciales a calcular:              *
    *                                                    *
    * 1. Ecuación diferencial ordinaria                  *
    * 2. Problemas de valor inicial                      *
    * 3. Método de Euler                                 *
    * 4. Salir                                           *
    ******************************************************
        ''')
    print("**************************************************")
    opcion = input("Introduzca el tipo de Ecuación que desea calcular: ")
    if opcion == "1":
        menu_edo()
    elif opcion == "2":
        menu_pvi()
    elif opcion == "3":
        menu_e()
    elif opcion == "4":
        print("Saliendo...")
        time.sleep(2)
        exit()
    else:
        print("Opción inválida, elige una correcta")
        menu_principal()

def menu_edo():
    os.system('cls' if os.name == 'nt' else 'clear')
    x = Symbol('x')
    y = Function('y')(x)

    opciones = [
        {"numero": "1", "ecuacion": "y' + 2y = x^2"},
        {"numero": "2", "ecuacion": "y'' + 4y = sin(x)"},
        {"numero": "3", "ecuacion": "y'' - y = cos(x)"},
        {"numero": "4", "ecuacion": "y' - 2*y = e^(-2x)"},
        {"numero": "5", "ecuacion": "y'' + 2y' + 2y = cos(2x)"},
        {"numero": "6", "ecuacion": "y' + y/x = x"},
        {"numero": "7", "ecuacion": "y'' + y = tan(x)"},
        {"numero": "8", "ecuacion": "y' - 2*y = x^2*e^x"},
        {"numero": "9", "ecuacion": "y'' + y = 2*sin(x)"},
        {"numero": "10","ecuacion": "y' + y*cos(x) = sin(x)"},
        {"numero": "11","ecuacion": "Regresar"},
        {"numero": "12","ecuacion": "Salir"}
    ]
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print('''
******************************************************
*     ECUACIONES DIFERENCIALES ORDINARIAS            *
******************************************************''')
        print("")
        print("Elije la ecuación que deseas resolver:")
        print("")
        for opcion in opciones:
             print(f"{opcion['numero']}. {opcion['ecuacion']}")
        opcion_elegida = input(
            "Ingrese el numero de la ecuacion diferencial a resolver: ")
        if opcion_elegida == "1":
            f = x**2
            eq = Eq(y.diff(x) + 2*y, f)
            sol = dsolve(eq)
            print(sol)
            
        elif opcion_elegida == "2":
            f = sin(x)
            eq = Eq(y.diff(x, 2) + 4*y, f)
            sol = dsolve(eq)
            print(sol)
                
        elif opcion_elegida == "3":
            f = cos(x)
            eq = Eq(y.diff(x, 2) - y, f)
            sol = dsolve(eq)
            print(sol)
                
        elif opcion_elegida == "4":
            f = exp(-2*x)
            eq = Eq(y.diff(x) - 2*y, f)
            sol = dsolve(eq)
            print(sol)

        elif opcion_elegida == "5":
            f = cos(2*x)
            eq = Eq(y.diff(x, 2) + 2*y.diff(x) + 2*y, f)
            sol = dsolve(eq)
            print(sol)
           
        elif opcion_elegida == "6":
            f = x
            eq = Eq(y.diff(x) + y/x, f)
            sol = dsolve(eq)
            print(sol)
                
        elif opcion_elegida == "7":
            f = tan(x)
            eq = Eq(y.diff(x, 2) + y, f)
            sol = dsolve(eq)
            print(sol)
           
        elif opcion_elegida == "8":
            f = x**2*exp(x)
            eq = Eq(y.diff(x) - 2*y, f)
            sol = dsolve(eq)
            print(sol)
                
        elif opcion_elegida == "9":
            f = 2*sin(x)
            eq = Eq(y.diff(x, 2) + y, f)
            sol = dsolve(eq)
            print(sol)
            
        elif opcion_elegida == "10":
            f = sin(x)
            eq = Eq(y.diff(x) + y*cos(x), f)
            sol = dsolve(eq)
            print(sol)
    
        elif opcion_elegida == "11":
            menu_principal()
            
        elif opcion_elegida == "12":
            print("Saliendo...")
            time.sleep(2)
            exit()
        else:
            print("Opción inválida, elige una correcta")
            menu_edo()
            
        again = input("Desea hacer otra operación? (s/n)")
        if again == "s":
                menu_edo()
        elif again == "n":
            atras_o_salir = input("Desea regresar al menú principal o salir? (m/s)")
            if atras_o_salir == "m":
                menu_principal()
            elif atras_o_salir == "s":
                print("Saliendo...")
                time.sleep(2)
                exit()

def menu_pvi():
    os.system('cls' if os.name == 'nt' else 'clear')
    x = Symbol('x')
    y = Function('y')(x)

    opciones = [
        {
            "numero": "1",
            "ecuacion": "y' + 2y = x^2",
            "condiciones": "y(0) = 1"
        },
        {
            "numero": "2",
            "ecuacion": "y'' + 4y = sin(x)",
            "condiciones": "y(0) = 0, y'(0) = 1"
        },
        {
            "numero": "3",
            "ecuacion": "y'' - y = cos(x)",
            "condiciones": "y(0) = 1, y'(0) = 0"
        },
        {
            "numero": "4",
            "ecuacion": "y' - 2*y = e^(-2x)",
            "condiciones": "y(0) = 2"
        },
        {
            "numero": "5",
            "ecuacion": "y'' + 2y' + 2y = cos(2x)",
            "condiciones": "y(0) = 0, y'(0) = 1"
        },
        {
            "numero": "6",
            "ecuacion": "y' + y/x = x",
            "condiciones": "y(1) = 1"
        },
        {
            "numero": "7",
            "ecuacion": "y'' + y = tan(x)",
            "condiciones": "y(0) = 0, y'(0) = 1"
        },
        {
            "numero": "8",
            "ecuacion": "y' - 2*y = x^2*e^x",
            "condiciones": "y(0) = 1"
        },
        {
            "numero": "9",
            "ecuacion": "y'' + y = 2*sin(x)",
            "condiciones": "y(0) = 0, y'(0) = 1"
        },
        {
            "numero": "10",
            "ecuacion": "y' = -y + x",
            "condiciones": "y(0) = 5"
        },
        {
            "numero": "11",
            "ecuacion": "Regresar",
            "condiciones": ""
        },
        {
            "numero": "12",
            "ecuacion": "salir",
            "condiciones": ""
        
        }
    ]

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print('''
*************************************************************
* ECUACIONES DIFERENCIALES CON CONDICIONES DE VALOR INICIAL *
*************************************************************''')
        print("")
        print("Elije la ecuación que deseas resolver:")
        print("")
        for opcion in opciones:
            print(f"{opcion['numero']}. {opcion['ecuacion']} {opcion['condiciones']}")

        opcion_elegida = input("Ingrese el numero de la ecuacion diferencial a resolver: ")

        if opcion_elegida == "1":
            f = x**2
            ics = {y.subs(x, 0):1}
            eq = Eq(y.diff(x) + 2*y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "2":
            f = sin(x)
            ics = {y.diff(x, 1).subs(x, 0):1, y.subs(x, 0):0}
            eq = Eq(y.diff(x, 2) + 4*y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "3":
            f = cos(x)
            ics = {y.diff(x, 1).subs(x, 0):0, y.subs(x, 0):1}
            eq = Eq(y.diff(x, 2) - y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "4":
            f = exp(-2*x)
            ics = {y.subs(x, 0):2}
            eq = Eq(y.diff(x) - 2*y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "5":
            f = cos(2*x)
            ics = {y.diff(x, 1).subs(x, 0):1, y.subs(x, 0):0}
            eq = Eq(y.diff(x, 2) + 2*y.diff(x) + 2*y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "6":
            f = x
            ics = {y.subs(x, 1):1}
            eq = Eq(y.diff(x) + y/x, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "7":
            f = tan(x)
            ics = {y.diff(x, 1).subs(x, 0):1, y.subs(x, 0):0}
            eq = Eq(y.diff(x, 2) + y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "8":
            f = x**2*exp(x)
            ics = {y.subs(x, 0):1}
            eq = Eq(y.diff(x) - 2*y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "9":
            f = 2*sin(x)
            ics = {y.diff(x, 1).subs(x, 0):1, y.subs(x, 0):0}
            eq = Eq(y.diff(x, 2) + y, f)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "10":
            f = -y+x
            ics = {y.subs(x, 0):5}
            eq = Eq(y.diff(x) + y, x)
            sol = dsolve(eq, ics=ics)
            print(sol)
        elif opcion_elegida == "11":
            menu_principal()
        elif opcion_elegida == "12":
            print("Saliendo...")
            time.sleep(2)
            exit()
        else:
            print("Opcion no valida, intente de nuevo")
            menu_pvi()
            continue
        graficar = input("Desea graficar el resultado? [Si/No]")
        if graficar.lower() == "si":
            x_min = None
            x_max = None
            while x_min is None or x_max is None:
                try:
                    x_min = float(input("Ingrese el valor mínimo para x: "))
                    x_max = float(input("Ingrese el valor máximo para x: "))
                except ValueError:
                    print("Por favor ingrese un valor numérico para los límites.")
                    continue
            y_func = lambdify(x, sol.rhs.removeO(), 'numpy')
            x_vals = np.linspace(x_min, x_max, 1000)
            y_vals = y_func(x_vals)
            plt.plot(x_vals, y_vals, color='green')
            plt.xlabel('x')
            plt.ylabel('y')
            plt.xlim(x_min, x_max)
            ax = plt.gca()
            ax.autoscale(enable=True, axis='Eje x', tight=None)
            ax.autoscale(enable=True, axis='x', tight=None)
            ax.tick_params(labelcolor='black')
            ax.axhline(color='black', lw=2)
            ax.axvline(color='black', lw=2)
            plt.annotate(f'Solución: {sol}', xy=(x_min, y_func(x_min)), xytext=(x_min+0.5, y_func(x_min)+0.5),
                    arrowprops=dict(facecolor='blue', shrink=0.03))
            plt.title(f'Gráfica de: {opciones[int(opcion_elegida)-1]["ecuacion"]}, {opciones[int(opcion_elegida)-1]["condiciones"]}', fontweight='bold', color='blue')
            plt.axis('tight')
            plt.grid(True)
            ax.axhline(y=0, color='black', linestyle='-')
            ax.axvline(x=0, color='black', linestyle='-')
            ax.axhline(y=0, color='black', linewidth=0.7)
            ax.axvline(x=0, color='black', linewidth=0.7)
            plt.tick_params(axis='both', which='both', length=5, width=1, color='black')
            plt.show()
            menu_pvi()
        else:
            again = input("Desea hacer otra operación? (s/n)")
        if again == "s":
                menu_pvi()
        elif again == "n":
            atras_o_salir = input("Desea regresar al menú principal o salir? (m/s)")
            if atras_o_salir == "m":
                menu_principal()
            elif atras_o_salir == "s":
                print("Saliendo...")
                time.sleep(2)
                exit()

def menu_e():
    os.system('cls' if os.name == 'nt' else 'clear')        
    opciones = [
        {"op": "1: df/dx= cos x"},
        {"op": "2: df/dx= -sen x"},
        {"op": "3: df/dx= x^2 + 5"},
        {"op": "4: df/dx= cos 2x"},
        {"op": "5: df/dx= sen x + cos x"},
        {"op": "6: df/dx= x^2+5 "},
        {"op": "7: df/dx= x + x^2"},
        {"op": "8: df/dx= sen 7x + x^3"},
        {"op": "9: df/dx= tan x"},
        {"op": "10: df/dx= x - e^x"},
        {"op": "11: Regresar"},
        {"op": "12: Salir"},
    ]
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print('''
***************************************************
* ECUACIONES DIFERENCIALES POR EL MÉTODO DE EULER *
***************************************************''')
        print("")
        print("Elije la ecuación que deseas resolver:")
        print("")
        for opcion in opciones:
            print(f"{opcion['op']}")
        op_selec = input("Sleccione la ecuación que desea resolver: ")

        if op_selec == "1":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "2":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "3":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "4":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "5":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "6":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "7":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "8":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "9":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
        if op_selec == "10":
            a = int(input("punto inicial a:"))
            b = int(input("punto final b:"))
            N = int(input("Ingresar el numero de intervalos N:"))

            def f(x):
                return math.cos(x)

            def y(x):
                return math.sin(x)
            x = np.linspace(a, b, N)
            h = (b-a)/(N-1)
            xi = np.zeros_like(x)
            yp = np.zeros_like(x)
            xi[0] = a
            yp[0] = y(a)
            for i in range(N-1):
                xi[i+1] = xi[i]+f(a)*h
                yp[i+1] = y(a)-yp[0]
                a = a+h
            print(xi, yp)
            plt.plot(x, xi, 'r*')
            plt.plot(x, yp, 'g-')
            plt.grid()
            plt.show()
            menu_e()
        elif op_selec == "11":
            menu_principal()
        elif op_selec == "12":
            print("Saliendo...")
            time.sleep(2)
            exit()
        else:
            print("Opcion no valida, intente de nuevo")
            menu_e()
            continue
        again = input("Desea hacer otra operación? (s/n)")
        if again == "s":
                menu_e()
        elif again == "n":
            atras_o_salir = input("Desea regresar al menú principal o salir? (m/s)")
            if atras_o_salir == "m":
                menu_principal()
        elif atras_o_salir == "s":
            print("Saliendo...")
            time.sleep(2)
            exit()


if __name__ == '__main__':
    menu_principal()


                
