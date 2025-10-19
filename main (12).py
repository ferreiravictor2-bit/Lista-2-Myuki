A = float(input("Digite o coeficiente A: "))
B = float(input("Digite o coeficiente B: "))
C = float(input("Digite o coeficiente C: "))

delta = B**2 - 4 * A * C

if delta >= 0:
    X1 = (-B + delta**0.5) / (2 * A)
    X2 = (-B - delta**0.5) / (2 * A)
    
    print("O Delta é:", delta)
    print("A primeira raiz (X1) é:", X1)
    print("A segunda raiz (X2) é:", X2)
else:
    print("O Delta é negativo (", delta, "). Não há raízes reais.")