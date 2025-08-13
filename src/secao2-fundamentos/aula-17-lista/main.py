
# ## 🚀 EXERCÍCIOS

# ### 🟢 Básico:

# 1. **Crie uma lista com 5 nomes.**
#    - Imprima o tamanho da lista.
#    - Imprima o primeiro e o último nome usando indexação.

filmes = list(('batman', 'superman', 'esquadrão suicida', 'interestelar', 'como se fosse a primeira vez'))

# 2. **Adicione um nome ao final da lista com `append` e outro no início usando `insert`.**
filmes.append('ps: eu te amo')
filmes.insert(0, 'amor e outras drogas')
#    - Depois, imprima a lista.

# 3. **Remova um nome específico da lista com `remove`.**
filmes.remove('como se fosse a primeira vez')
#    - Depois, limpe ela com `clear()`.
filmes.clear()


# ### 🟡 Intermediário:

# 4. **Peça para o usuário digitar 3 números e armazene cada um em uma lista.**
#    - Depois, multiplique essa lista por 2 e imprima.
#    - Em seguida, adicione dois novos números usando `extend`.
lista1 = []
lista2 = []
lista3 = []

lista1.extend(['antonio', 'teixeira'])


# 5. **Dada a lista abaixo, ordene os nomes em ordem alfabética:**

nomes = ['Carlos', 'ana', 'Marcio', 'Bianca']

# - Faça usando `sort()` (modifica a lista)
nomes.sort() # Sort é camel sensitive

# - Faça usando `sorted()` e guarde em uma nova lista
nomes2 = sorted(nomes)


# ---

# ### 🔴 Desafio:

# 6. **Invertendo uma lista manualmente:**
#    - Crie uma lista com 5 números.
#    - Percorra a lista de trás pra frente, armazenando os valores em uma nova lista invertida.
#    - Depois, imprima a nova lista.

animais = ["cachorro", "gato", "elefante"]
invertida = []
for a in range(-1, -len(animais) -1, -1):
    invertida.append(animais[a])


# 7. **Contar frequência:**
#    - Crie uma lista com os elementos:  
seq = ['a', 'b', 'a', 'c', 'b', 'a'] #ESSE AINDA NÃO SEI RESOLVER


# 8. **Crie uma lista chamada `compras` com 5 itens de supermercado e:
#    - Substitua o terceiro item por outro produto.
compras = ['arroz', 'feijão', 'bife', 'batata', 'salada']
compras[2] = 'carne'


# 2. **Percorra uma lista de números e imprima o dobro de cada número.**
numeros = [1, 2, 3, 4, 5]
for n in range(len(numeros)):
    n2 = numeros[n] * 2

# 3. **Verifique se o número 10 está dentro da lista abaixo:**
def check10():
    lista = [5, 7, 10, 15, 20]
    for i in range(len(lista)):
        if lista[i] == 10:
            print('está contido')
            break
    else:
        print('não está contido')

# ---

# ## 🟡 Nível Intermediário — Manipulação

# 4. **Remova todos os elementos de uma lista unicamente com métodos (sem usar `clear()` diretamente).**




# 6. **Crie duas listas de inteiros, concatene as duas, e ordene o resultado em ordem decrescente.**

a = [1, 3, 5]
b = [2, 4, 6]
c = a + b
c.sort(reverse=True)



# ## 🔴 Nível Desafio — Praticar lógica com listas


# 8. **Dada uma lista de números, crie nova lista com apenas os pares.**
def listaPares():
    pares = []
    numeros = [1,2,3,4,5,6,7,8,9,10]
    for n in range(len(numeros)):
        if numeros[n] % 2 == 0:
            pares.append(numeros[n])
    print(pares)


# 9. **Dada a lista abaixo, crie uma nova com os elementos únicos (sem repetições).**
def listaUnicos():
    original = [1,2,2,3,4,4,4,5,1]
    unicos = []
    for o in range(len(original)):
        if original[o] not in unicos:
            unicos.append(original[o])
    print('unicos', unicos)



# EXERCICIO FIBONACCI BCG
def fibo1():
    onde = int(input('qual indice deseja saber \n'))
    seq = [1, 1]

    for s in range(onde):
        valor = seq[s + 1] + seq[s]
        seq.append(valor)
    print(seq[onde])


# Crie um programa que recebe um número inteiro qualquer n e responde:

# Se n pertence à sequência de Fibonacci.
# E, se pertencer, em qual posição da sequência ele aparece (posição humana: 1º, 2º, etc.).

def fibo2():
    num = int(input('qual indice deseja saber \n'))
    seq = [1, 1]
    while num > seq[-1]:
        valor = seq[-1] + seq[-2]
        seq.append(valor)
    if num in seq:
        print(f'seu número está em {seq.index(num)}° da lista')
    else:
        print('seu número não está na sequencia de fibonacci')


def listaAosContrario():
    palin = input('digite aqui sua palavra \n') 
    aosContrario = []
    for p in range(-1, -len(palin)-1, -1):
        aosContrario.append(palin[p])
    aosContrario = ''.join(aosContrario)
    if palin == aosContrario:
        print('é palindromo')
    else:
        print('nn é porra nenhuma', aosContrario)
