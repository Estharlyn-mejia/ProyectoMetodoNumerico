from sympy import symbols, diff, factorial, sympify

x = symbols('x')


#Aqui se leeran los datos de entrada, la funcion, el punto c y el grado n del polinomio
def obtener_parametros():
    funcion = input("Ingrese la función f(x): ")
    f_expr = sympify(funcion)
    c = float(input("Ingrese el punto c: "))
    n = int(input("Ingrese el grado n del polinomio: "))
    return f_expr, c, n



def calcular_coeficientes(f_expr, c, n): #aqui se calcularan los coeficientes del polinomio de Taylor
    coeficientes = []
    derivada_actual = f_expr  # k = 0 -> la propia funcion

    for k in range(n + 1):
        # Evaluar la derivada k-esima en x = c
        valor_derivada = derivada_actual.subs(x, c)

        # Coeficiente = f^(k)(c) / k!
        coef = valor_derivada / factorial(k)
        coeficientes.append(coef)

        # Preparar la siguiente derivada para la proxima iteracion
        derivada_actual = diff(derivada_actual, x)

    return coeficientes

def construir_polinomio(coeficientes, c): #aqui se construira el polinomio de Taylor a partir de los coeficientes obtenidos
    polinomio = 0
    for grado, coeficiente in enumerate(coeficientes):
        polinomio += coeficiente * (x - c)**grado
    return polinomio



def mostrar_resultado(polinomio, c, n):#Aqui se mostrara el resultado final del polinomio de Taylor

        pass

# Main (esta completo, no hay que cambiar nada)

if __name__ == "__main__":
    # Paso 1
    f_expr, c, n = obtener_parametros()

    # Paso 2
    coefs = calcular_coeficientes(f_expr, c, n)

    # Paso 3
    polinomio = construir_polinomio(coefs, c)

    # Paso 4
    mostrar_resultado(polinomio, c, n)