matriz = []

# Leitura da matriz 3x3
for i in range(3):
    linha = []
    for j in range(3):
        valor = float(input(f"Digite o elemento [{i+1}][{j+1}]: "))
        linha.append(valor)
    matriz.append(linha)

print("\n--- Resultados ---")

soma_total = 0

# Processamento e exibição da soma de cada linha
for i in range(3):
    soma_linha = sum(matriz[i])
    soma_total += soma_linha
    print(f"Soma da linha {i+1}: {soma_linha}")

print(f"Soma total da matriz: {soma_total}")