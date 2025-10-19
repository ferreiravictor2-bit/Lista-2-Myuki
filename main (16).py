Mes_numero = int(input("Digite o número do mês (1 a 12): "))

if Mes_numero == 1:
    nome_mes = "Janeiro"
elif Mes_numero == 2:
    nome_mes = "Fevereiro"
elif Mes_numero == 3:
    nome_mes = "Março"
elif Mes_numero == 4:
    nome_mes = "Abril"
elif Mes_numero == 5:
    nome_mes = "Maio"
elif Mes_numero == 6:
    nome_mes = "Junho"
elif Mes_numero == 7:
    nome_mes = "Julho"
elif Mes_numero == 8:
    nome_mes = "Agosto"
elif Mes_numero == 9:
    nome_mes = "Setembro"
elif Mes_numero == 10:
    nome_mes = "Outubro"
elif Mes_numero == 11:
    nome_mes = "Novembro"
elif Mes_numero == 12:
    nome_mes = "Dezembro"
else:
    nome_mes = "Número de mês inválido. Digite um valor entre 1 e 12."

print("O mês correspondente é:", nome_mes)