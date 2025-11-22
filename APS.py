import random
import datetime
import time
import matplotlib.pyplot as plt
import sys
import numpy as np
from scipy.optimize import curve_fit

# Aumentar o limite de recursão para evitar o erro no Quick Sort


sys.setrecursionlimit(10000)

def gerar_datas_aleatorias(qtd):
    datas = []
    for _ in range(qtd):
        ano = random.randint(2020, 2025)
        mes = random.randint(1, 12)
        dia = random.randint(1, 28)
        hora = random.randint(0, 23)
        minuto = random.randint(0, 59)
        segundo = random.randint(0, 59)
        datas.append(f"{ano}-{mes:02d}-{dia:02d} {hora:02d}:{minuto:02d}:{segundo:02d}")
    return datas

def gerar_datas_ordenadas(qtd, ordem='crescente'):
    data_base = datetime.datetime(2020, 1, 1, 0, 0, 0)
    datas = []
    for i in range(qtd):
        if ordem == 'crescente':
            nova_data = data_base + datetime.timedelta(hours=i)
        else:  # decrescente
            nova_data = data_base - datetime.timedelta(hours=i)
        datas.append(nova_data.strftime("%Y-%m-%d %H:%M:%S"))
    return datas

def comparar_datas(data1, data2):
    d1 = datetime.datetime.strptime(data1, "%Y-%m-%d %H:%M:%S")
    d2 = datetime.datetime.strptime(data2, "%Y-%m-%d %H:%M:%S")
    return d1 < d2

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if not comparar_datas(lista[j], lista[j + 1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                trocou = True
        if not trocou:
            break
    return lista

def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    return merge(esquerda, direita)

def merge(esquerda, direita):
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if comparar_datas(esquerda[i], direita[j]):
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado += esquerda[i:]
    resultado += direita[j:]
    return resultado

def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[len(lista) // 2]
    menores = [x for x in lista if comparar_datas(x, pivo)]
    iguais = [x for x in lista if x == pivo]
    maiores = [x for x in lista if not comparar_datas(x, pivo) and x != pivo]
    return quick_sort(menores) + iguais + quick_sort(maiores)

def quick_sort_iterativo(lista):
    if len(lista) <= 1:
        return lista
    
    pilha = [(0, len(lista) - 1)]
    resultado = lista.copy()
    
    while pilha:
        inicio, fim = pilha.pop()
        if inicio >= fim:
            continue
            
        pivo = resultado[inicio]
        esquerda = inicio + 1
        direita = fim
        
        while esquerda <= direita:
            while esquerda <= direita and comparar_datas(resultado[esquerda], pivo):
                esquerda += 1
            while esquerda <= direita and not comparar_datas(resultado[direita], pivo):
                direita -= 1
            if esquerda <= direita:
                resultado[esquerda], resultado[direita] = resultado[direita], resultado[esquerda]
                esquerda += 1
                direita -= 1
        
        resultado[inicio], resultado[direita] = resultado[direita], resultado[inicio]
        
        if (direita - inicio) < (fim - esquerda):
            pilha.append((inicio, direita - 1))
            pilha.append((esquerda, fim))
        else:
            pilha.append((esquerda, fim))
            pilha.append((inicio, direita - 1))
    
    return resultado

def medir_tempo(func, lista):
    tempos = []
    for _ in range(3):
        copia = lista.copy()
        inicio = time.time()
        func(copia)
        fim = time.time()
        tempos.append(fim - inicio)
    return sum(tempos) / len(tempos)

# Funções para curve_fit
def linear(x, a, b):
    return a * x + b

def quadratic(x, a, b, c):
    return a * x**2 + b * x + c

def loglinear(x, a, b):
    return a * x * np.log(x) + b

def nlogn(x, a, b):
    return a * x * np.log(x) + b

# TESTE PRINCIPAL ORIGINAL
tamanhos = [100, 500, 1000, 2000]
resultados = {"Bubble Sort": [], "Merge Sort": [], "Quick Sort": []}

print("Iniciando teste principal...")
for n in tamanhos:
    dados = gerar_datas_aleatorias(n)
    print(f"Testando com {n} elementos...")

    resultados["Bubble Sort"].append(medir_tempo(bubble_sort, dados))
    resultados["Merge Sort"].append(medir_tempo(merge_sort, dados))
    resultados["Quick Sort"].append(medir_tempo(quick_sort, dados))

# Gráfico comparativo geral
plt.figure(figsize=(10, 6))
for algoritmo, tempos in resultados.items():
    plt.plot(tamanhos, tempos, marker='o', label=algoritmo, linewidth=2)

plt.title("Comparação de Tempo de Execução - Algoritmos de Ordenação")
plt.xlabel("Quantidade de dados")
plt.ylabel("Tempo médio (s)")
plt.legend(loc='lower right')
plt.grid(True)
plt.yscale('log')
plt.show()

# Análise detalhada do Bubble Sort
print("Iniciando análise do Bubble Sort...")
resultados_bubble = {"Melhor Caso": [], "Pior Caso": []}

for n in tamanhos:
    print(f"Analisando Bubble Sort com {n} elementos...")
    
    # Melhor caso: lista já ordenada
    dados_melhor = gerar_datas_ordenadas(n, 'crescente')
    resultados_bubble["Melhor Caso"].append(medir_tempo(bubble_sort, dados_melhor))
    
    # Pior caso: lista ordenada de forma decrescente
    dados_pior = gerar_datas_ordenadas(n, 'decrescente')
    resultados_bubble["Pior Caso"].append(medir_tempo(bubble_sort, dados_pior))

# Gráfico do Bubble Sort com curve_fit
plt.figure(figsize=(10, 6))

# Converter para arrays numpy para curve_fit
x_data = np.array(tamanhos)

# Melhor caso - linear
y_melhor = np.array(resultados_bubble["Melhor Caso"])
popt_melhor, _ = curve_fit(linear, x_data, y_melhor)
x_fit = np.linspace(min(tamanhos), max(tamanhos), 100)
y_fit_melhor = linear(x_fit, *popt_melhor)

# Pior caso - quadrático
y_pior = np.array(resultados_bubble["Pior Caso"])
popt_pior, _ = curve_fit(quadratic, x_data, y_pior)
y_fit_pior = quadratic(x_fit, *popt_pior)

plt.plot(tamanhos, resultados_bubble["Melhor Caso"], marker='o', label='Melhor Caso (dados)', linewidth=2)
plt.plot(x_fit, y_fit_melhor, '--', label=f'Melhor Fit: y = {popt_melhor[0]:.3e}·N + {popt_melhor[1]:.3e}', linewidth=1)

plt.plot(tamanhos, resultados_bubble["Pior Caso"], marker='^', label='Pior Caso (dados)', linewidth=2)
plt.plot(x_fit, y_fit_pior, '--', label=f'Pior Fit: y = {popt_pior[0]:.3e}·N² + {popt_pior[1]:.3e}·N + {popt_pior[2]:.3e}', linewidth=1)

plt.title("Bubble Sort - Análise de Casos")
plt.xlabel("Quantidade de dados")
plt.ylabel("Tempo médio (s)")
plt.legend(loc='lower right')
plt.grid(True)
plt.yscale('log')
plt.show()

# Análise detalhada do Merge Sort
print("Iniciando análise do Merge Sort...")
resultados_merge = {"Melhor Caso": [], "Pior Caso": []}

for n in tamanhos:
    print(f"Analisando Merge Sort com {n} elementos...")
    
    # Melhor caso: lista já ordenada
    dados_melhor = gerar_datas_ordenadas(n, 'crescente')
    resultados_merge["Melhor Caso"].append(medir_tempo(merge_sort, dados_melhor))
    
    # Pior caso: lista ordenada de forma decrescente
    dados_pior = gerar_datas_ordenadas(n, 'decrescente')
    resultados_merge["Pior Caso"].append(medir_tempo(merge_sort, dados_pior))

# Gráfico do Merge Sort com curve_fit
plt.figure(figsize=(10, 6))

# Todos os casos do Merge Sort seguem O(n log n)
y_melhor_merge = np.array(resultados_merge["Melhor Caso"])
y_pior_merge = np.array(resultados_merge["Pior Caso"])

# Ajuste para O(n log n)
popt_melhor_merge, _ = curve_fit(nlogn, x_data, y_melhor_merge)
popt_pior_merge, _ = curve_fit(nlogn, x_data, y_pior_merge)

y_fit_melhor_merge = nlogn(x_fit, *popt_melhor_merge)
y_fit_pior_merge = nlogn(x_fit, *popt_pior_merge)

plt.plot(tamanhos, resultados_merge["Melhor Caso"], marker='o', label='Melhor Caso (dados)', linewidth=2)
plt.plot(x_fit, y_fit_melhor_merge, '--', label=f'Melhor Fit: y = {popt_melhor_merge[0]:.3e}·N·log(N) + {popt_melhor_merge[1]:.3e}', linewidth=1)

plt.plot(tamanhos, resultados_merge["Pior Caso"], marker='^', label='Pior Caso (dados)', linewidth=2)
plt.plot(x_fit, y_fit_pior_merge, '--', label=f'Pior Fit: y = {popt_pior_merge[0]:.3e}·N·log(N) + {popt_pior_merge[1]:.3e}', linewidth=1)

plt.title("Merge Sort - Análise de Casos")
plt.xlabel("Quantidade de dados")
plt.ylabel("Tempo médio (s)")
plt.legend(loc='lower right')
plt.grid(True)
plt.yscale('log')
plt.show()

# Análise detalhada do Quick Sort
print("Iniciando análise do Quick Sort...")
resultados_quick = {"Melhor Caso": [], "Pior Caso": []}

for n in tamanhos:
    print(f"Analisando Quick Sort com {n} elementos...")
    
    # Melhor caso: lista aleatória (com pivô do meio)
    dados_melhor = gerar_datas_aleatorias(n)
    resultados_quick["Melhor Caso"].append(medir_tempo(quick_sort, dados_melhor))
    
    # Pior caso: lista ordenada (usamos a versão iterativa para evitar recursão)
    dados_pior = gerar_datas_ordenadas(n, 'crescente')
    resultados_quick["Pior Caso"].append(medir_tempo(quick_sort_iterativo, dados_pior))

# Gráfico do Quick Sort com curve_fit
plt.figure(figsize=(10, 6))

y_melhor_quick = np.array(resultados_quick["Melhor Caso"])
y_pior_quick = np.array(resultados_quick["Pior Caso"])

# Melhor caso - O(n log n)
popt_melhor_quick, _ = curve_fit(nlogn, x_data, y_melhor_quick)

# Pior caso - O(n²)
popt_pior_quick, _ = curve_fit(quadratic, x_data, y_pior_quick)

y_fit_melhor_quick = nlogn(x_fit, *popt_melhor_quick)
y_fit_pior_quick = quadratic(x_fit, *popt_pior_quick)

plt.plot(tamanhos, resultados_quick["Melhor Caso"], marker='o', label='Melhor Caso (dados)', linewidth=2)
plt.plot(x_fit, y_fit_melhor_quick, '--', label=f'Melhor Fit: y = {popt_melhor_quick[0]:.3e}·N·log(N) + {popt_melhor_quick[1]:.3e}', linewidth=1)

plt.plot(tamanhos, resultados_quick["Pior Caso"], marker='^', label='Pior Caso (dados)', linewidth=2)
plt.plot(x_fit, y_fit_pior_quick, '--', label=f'Pior Fit: y = {popt_pior_quick[0]:.3e}·N² + {popt_pior_quick[1]:.3e}·N + {popt_pior_quick[2]:.3e}', linewidth=1)

plt.title("Quick Sort - Análise de Casos")
plt.xlabel("Quantidade de dados")
plt.ylabel("Tempo médio (s)")
plt.legend(loc='lower right')
plt.grid(True)
plt.yscale('log')
plt.show()

print("Todos os testes foram concluídos e gráficos gerados!")