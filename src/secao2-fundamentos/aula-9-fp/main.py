# uso do fstring

def nomes():
    primeiroNome = input("Digite o nome:\n")
    segundoNome = input("Digite o sobrenome:\n")

    nomeFormatado = f'{segundoNome}, {primeiroNome}'
    print(nomeFormatado)


# inverta a ordem das palavras em uma string fornecida:
# poderia fazer isso usando o split e o join, mas quis fazer usando lógica

def inverterComSplit():
    nome = input('Digite aqui o nome que irei inverter\n')
    separado = list(nome) #posso usar o split aqui tmb, mas ele quebra frases em listas.
    textoInvertido = ''.join(separado[::-1])
    print(textoInvertido)

def inverterConcatenando():
    #forma concatenada
    invertido = ''
    nome = input('Digite aqui o nome que irei inverter\n')
    for n in range(len(nome) - 1, -1, -1): #preciso transformar o nome em numero inteiro por conta dos parâmetros do range -> range(início, fim_exclusivo, passo)
        invertido += nome[n]
         #aqui posso ter duas abordagens para inverter, lista e adicionar elementos ou concatenação
    print(invertido)

def inverterComLista():
    invertido = []
    nome = input('Digite aqui o nome que irei inverter\n')
    for n in range(len(nome) - 1, -1, -1):
        invertido.append(nome[n])
    lista = ''.join(invertido)
    print(lista)


# checar se uma palavra é palindromo
def checarPalindromo():
    invertido = []
    nome = input('Digite aqui o nome que irei inverter\n')
    for n in range(len(nome) - 1, -1, -1):
        invertido.append(nome[n])
    lista = ''.join(invertido)
    if nome == lista:
        print('sim, é palindromo')
    else:
        print('não é palindromo')
