import threading
import time
def multiplicar_matrizes(matriz_a, matriz_b):
    linhas_a, colunas_a = len(matriz_a), len(matriz_a[0])
    linhas_b, colunas_b = len(matriz_b), len(matriz_b[0])

    # Validação de compatibilidade de dimensões
    if colunas_a != linhas_b:
        raise ValueError("O número de colunas de matriz_a deve ser igual ao número de linhas de matriz_b")

    # Inicializando a matriz resultado com zeros
    matriz_resultado = [[0] * colunas_b for _ in range(linhas_a)]

    # Realizando a multiplicação
    for i in range(linhas_a):
        for j in range(colunas_b):
            for k in range(colunas_a):
                matriz_resultado[i][j] += matriz_a[i][k] * matriz_b[k][j]

    return matriz_resultado



def multiplicar_linha(matriz_a, matriz_b, matriz_resultado, linha):
    linhas_a, colunas_a = len(matriz_a), len(matriz_a[0])
    linhas_b, colunas_b = len(matriz_b), len(matriz_b[0])

    for coluna in range(colunas_b):
        matriz_resultado[linha][coluna] = sum(matriz_a[linha][k] * matriz_b[k][coluna] for k in range(colunas_a))

def multiplicar_matrizes_em_paralelo(matriz_a, matriz_b):
    linhas_a, colunas_a = len(matriz_a), len(matriz_a[0])
    linhas_b, colunas_b = len(matriz_b), len(matriz_b[0])

    # Verificação de compatibilidade das dimensões
    if colunas_a != linhas_b:
        raise ValueError("O número de colunas de matriz_a deve ser igual ao número de linhas de matriz_b")

    # Inicialização da matriz de resultado com zeros
    matriz_resultado = [[0] * colunas_b for _ in range(linhas_a)]
    threads = []

    # Criando e iniciando as threads para cada linha da matriz
    for linha in range(linhas_a):
        thread = threading.Thread(target=multiplicar_linha, args=(matriz_a, matriz_b, matriz_resultado, linha))
        threads.append(thread)
        thread.start()

    # Aguardando todas as threads terminarem
    for thread in threads:
        thread.join()

    return matriz_resultado

# Matrizes de exemplo para teste
matriz_a = [[1, 2], [3, 4]]
matriz_b = [[5, 6], [7, 8]]

# Teste com multiplicação sequencial
tempo_inicial = time.time()
multiplicar_matrizes(matriz_a, matriz_b)
print(f"Tempo sequencial: {time.time() - tempo_inicial:.6f} segundos")

# Teste com multiplicação paralela
tempo_inicial = time.time()
multiplicar_matrizes_em_paralelo(matriz_a, matriz_b)
print(f"Tempo paralelo: {time.time() - tempo_inicial:.6f} segundos")