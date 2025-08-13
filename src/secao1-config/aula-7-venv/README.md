o python é ao contrário do js, a instalçaõa de libs ocorre de forma global sempre, por isso usamos o env.

https://www.freecodecamp.org/news/just-in-time-compilation-explained/
https://pythoniluminado.netlify.app/if-else
https://pypi.org/

O comando pip freeze é usado no Python para listar todos os pacotes instalados em um ambiente virtual, juntamente com suas versões, em um formato que pode ser usado para recriar esse ambiente em outro local ou em outro computador. Ele gera uma saída no formato de um arquivo requirements.txt, que lista cada pacote e sua versão correspondente. 


python -m venv <nome>
source <venv_name>/bin/activate
pip freeze > requirements.txt
pip install -r requirements

pq a ordem dos ifs influencia?

### ASSISTANT
Excelente pergunta! 👏 Essa é uma dúvida comum e super importante para dominar lógica de programação.

Vamos entender com calma:

### O que acontece com `if` / `elif` / `else`

Quando você usa uma sequência como essa:

```python
if condição1:
    # ação A
elif condição2:
    # ação B
elif condição3:
    # ação C
else:
    # ação D
```

O Python **avalia as condições de cima pra baixo**. Assim que ele encontra uma condição que seja **verdadeira**, ele executa o bloco correspondente e **ignora todos os demais**.

---

### Agora, no seu caso:

Você quer:

1. Mostrar `"FIZZBUZZ"` para números divisíveis por 3 **e** 5.  
2. Mostrar `"FIZZ"` se for divisível apenas por 3.  
3. Mostrar `"BUZZ"` se for divisível apenas por 5.  
4. Mostrar o número, caso não seja divisível por nenhum dos dois.

💡 **Se você testar primeiro o “divisível por 3”, ele já entra nesse `if` e nunca chega a verificar se é por 5 também**.

---

### Exemplo com erro na ordem:
```python
if x % 3 == 0:
    print("FIZZ")
elif x % 5 == 0:
    print("BUZZ")
elif x % 3 == 0 and x % 5 == 0:
    print("FIZZBUZZ")
```

Para `x = 15`, que é divisível por 3 e 5:
- O primeiro `if (x % 3 == 0)` é verdadeiro ⇒ imprime `"FIZZ"` e **não verifica mais nada**.

😬 Ou seja: você nunca chega ao `"FIZZBUZZ"`.

---

### Dica final:
Pense em qual condição é a **mais específica** ou mais "restritiva" (como ser divisível por 3 **e** 5) e coloque **essa no topo da cadeia de `if`**.

🔍 Isso garante que casos mais raros ou prioritários sejam tratados antes dos mais genéricos.

Continua nessa pegada investigativa, você está indo muito bem! 🙌