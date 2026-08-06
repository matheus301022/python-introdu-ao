notas = []

for i in range(6):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

maior_nota = max(notas)
menor_nota = min(notas)
media = sum(notas) / len(notas)

# Conta quantas notas são estritamente maiores que a média
acima_da_media = 0
for nota in notas:
    if nota > media:
        acima_da_media += 1

print(f"\nMaior nota: {maior_nota}")
print(f"Menor nota: {menor_nota}")
print(f"Média da turma: {media:.2f}")
print(f"Quantidade de notas acima da média: {acima_da_media}")