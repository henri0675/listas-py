# === LISTAS ===

"""Listas são coleções de itens que armazenam vários valores (strings, valores). 
Além disso, listas são mutáveis"""

lista = ["São Paulo", "Corinthans", "Palmeiras"]
print(lista[0])  # O número 0 determina a posição do primeiro item da lista
# Output: São Paulo


# MÉTODOS DE LISTAS

# 1- APPEND (Adiciona um elemento ao final da lista)

lista = [1, 2, 3]
lista.append(4)
print(lista)
# Output: [1, 2, 3, 4]


# 2- INSERT (Insere um elemento em uma posição específica)

lista = [1, 2, 3]
lista.insert(1, "a")
print(lista)
# Output: [1, "a", 2, 3]


# 3- REMOVE (Remove a primeira ocorrência de um elemento)

lista = [1, 2, 3, 2]
lista.remove(2)
print(lista)
# Output: [1, 3, 2]


# 4- POP (Remove e retorna o elemento na posição específica. 
# Se nenhum índice for específicado, remove o último elemento)

lista = [1, 2, 3]
elemento = lista.pop(1)
print(elemento) # Output: 2
print(lista)  #Output: [1, 3]


# 5- EXTEND (Adiciona todos os elementos de uma lista(ou qualquer iterável) ao final da lista atual)

lista = [1, 2, 3]
lista.extend([4, 5])
print(lista)  # Output: [1, 2, 3, 4, 5]


# 6- INDEX (Retorna o índice da primeira ocorrência de um elemento)

lista = [1, 2, 3, 2]
indice = lista.index(2)
print(indice)  # Output: 1


# 7- COUNT (Retorna o número de ocorrências de um elemento na lista)

lista = [1, 2, 3, 2]
contagem = lista.count(2)
print(contagem)   # Output: 2


# 8- SORT (Ordena os elementos da lista em ordem crescente)

lista = [3, 1, 2]
lista.sort()
print(lista)  # Output: [1, 2, 3]


# 9- REVERSE (Inverte a ordem dos elementos na lista)

lista = [1, 2, 3]
lista.reverse()
print(lista)  # Output: [3, 2, 1]


# 10- CLEAR (Remove todos os elementos da lista)

lista = [1, 2, 3]
lista.clear()
print(lista)  # Output: []
