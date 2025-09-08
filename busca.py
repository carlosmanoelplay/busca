# -*- coding: utf-8 -*-
import re
import time

def buscas_binaria(lista, valor_buscas):
   
   # Registre o tempo inicial
   

    inicio = 0
    fim = len(lista) - 1
     #inicia a busca binaria
    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista[meio] == valor_buscas:
            print('Achou!')
            return meio  # Retorna o índice onde o número foi encontrado
        elif lista[meio] < valor_buscas: # se o numero for menor, siginifica que o numero esta a direita
            inicio = meio + 1 # se for maior, siginifica que o numero esta a esquerda
        else:
            fim = meio - 1

    print("Número não encontrado.")
    return -1  # Retorna -1 se o número não for encontrado

inicio_tempo = time.perf_counter()
# Abrindo o arquivo e lendo o conteúdo
with open("dataset_ordenado_2048.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

# Convertendo os números do arquivo para uma lista de inteiros
numeros = [int(x) for x in re.findall(r'\d+', conteudo)]

# Número que você quer buscar
valor_buscas = 0

fim_tempo = time.perf_counter()
                
temp = fim_tempo - inicio_tempo 
print("Tempo de execucao: {} segundos".format(temp))

# Chama a função de busca binária
indice = buscas_binaria(numeros, valor_buscas)

# Verifica o índice retornado e imprime o resultado
if indice != -1:
    print("Elemento encontrado na posicao {}".format(indice))
else:
    print("Elemento não encontrado.")
