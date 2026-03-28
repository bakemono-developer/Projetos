# programa básica de cálculo de médias
# autor: Matheus Sousa da Cruz

# Entrada

nome = input("Digite seu nome: ")
nota1 = float(input("Digite a nota do primeiro trabalho: "))
nota2 = float(input("Digite a nota do segundo trabalho: "))
media = (nota1 + nota2) / 2

print(f"Aluno: {nome}")
print(f"Média: {media:.2f}")

if media >= 6:
    print("Aprovado")
else:
    print("Reprovado")    