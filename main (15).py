A = int(input("Digite o primeiro número inteiro: "))
B = int(input("Digite o segundo número inteiro: "))

print("Números divisíveis por 4 ou por 5:")

if A % 4 == 0 or A % 5 == 0:
    print(A)

if B % 4 == 0 or B % 5 == 0:
    print(B)