# desafio de python

# O Desafio FizzBuzz
# Imagine que temos um número n. Temos que exibir uma representação em string de todos os números de 1 até n, mas existem algumas restrições:

# Se o número n for divisível por 3, imprimir "Fizz" ao invés do número.
# Se o número n for divisível por 5, imprimir "Buzz" ao invés do número.
# Se o número n for divisível por 3 e 5, imprimir "FizzBuzz" ao invés do número
# Em outras palavras, para múltiplos de três vamos imprimir "Fizz" em vez do número e para múltiplos de cinco vamos imprimir "Buzz". Para números que são múltiplos de três e cinco, imprimir "FizzBuzz".


n = 16

for x in range(0, n):
    if x % 3 == 0 and x % 5 == 0:
        print('FIZZBUZZ')
    elif x % 5 == 0:
        print('BUZZ')
    elif x % 3 == 0:
        print('FIZZ')
    else:
        print(x)